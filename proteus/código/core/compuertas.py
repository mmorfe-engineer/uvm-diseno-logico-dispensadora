"""Red estructural de puertas de dos entradas (NOT/AND/OR) y registros por flanco.
Las funciones se evalúan desde nodos conectados, no mediante atajos de indexación.
Modelo lógico ideal sin tiempos de propagación, rebotes ni validación eléctrica.
"""
from collections import Counter
from dataclasses import dataclass

class Circuito:
    def __init__(self):
        self.gates = []
        self.inputs = []
        self.outputs = {}
        self.secciones = {}
        self.seccion = 'General'
        self.count = 0

    def inp(self, name):
        assert name not in self.inputs
        self.inputs.append(name)
        return name

    def gate(self, kind, *signals, name=None):
        assert kind in ('NOT','AND','OR')
        assert len(signals) == (1 if kind=='NOT' else 2)
        self.count += 1
        nid = name or f'g{self.count:03d}'
        assert nid not in self.inputs and all(g['id']!=nid for g in self.gates)
        self.gates.append({'id':nid, 'kind':kind, 'in':list(signals),'section':self.seccion})
        return nid

    def NOT(self, a): return self.gate('NOT',a)
    def AND(self,a,b): return self.gate('AND',a,b)
    def OR(self,a,b): return self.gate('OR',a,b)
    def reduce(self,kind, signals):
        signals=list(signals)
        assert signals
        while len(signals)>1:
            signals = [self.gate(kind,signals[i],signals[i+1]) if i+1<len(signals) else signals[i] for i in range(0,len(signals),2)]
        return signals[0]

    def name(self,alias,signal):
        self.outputs[alias]=signal
        return signal

    def eval(self, values):
        assert set(values)==set(self.inputs), (sorted(set(values)^set(self.inputs)))
        vals={k:int(v) for k,v in values.items()}
        assert all(x in (0,1) for x in vals.values())
        for g in self.gates:
            x=[vals[k] for k in g['in']]
            vals[g['id']] = (1-x[0]) if g['kind']=='NOT' else (x[0]&x[1] if g['kind']=='AND' else x[0]|x[1])
        return {'outputs':{k:vals[s] for k,s in self.outputs.items()}, 'nodes':vals}


def construir():
    c=Circuito()
    c.seccion='Entradas'
    S=[c.inp('S'+str(i)) for i in range(8)]
    D=[c.inp('D'+str(i)) for i in range(8)]
    cred=c.inp('CRED'); run=c.inp('RUN'); fin=c.inp('FIN'); rst=c.inp('RESET')
    coin=c.inp('MON'); prev=c.inp('MON_ANT')
    R=[c.inp('R'+str(i)) for i in range(3)]
    data=c.inp('DATA')

    c.seccion='Codificador 8:3 de prioridad'
    higher=[None]*8
    higher[7]=None
    # higher[i] = OR(S[i+1]...S[7]); cada función representa un cable de prioridad
    for i in range(6,-1,-1):
        higher[i]=S[i+1] if i==6 else c.OR(S[i+1],higher[i+1])
    P=[c.AND(S[i],c.NOT(higher[i])) if i<7 else S[7] for i in range(8)]
    gs=c.OR(S[0],higher[0])
    A2=c.reduce('OR',P[4:8]); A1=c.reduce('OR',[P[i] for i in (2,3,6,7)])
    A0=c.reduce('OR',[P[i] for i in (1,3,5,7)])
    c.name('GS',gs); c.name('A2',A2); c.name('A1',A1); c.name('A0',A0)
    for i,p in enumerate(P):c.name(f'P{i}',p)

    c.seccion='Decodificador y minterminos compartidos'
    not_A=[c.NOT(a) for a in (A0,A1,A2)]
    # dirección A2:A1:A0; para cada i, tres literales, dos puertas AND
    minterms=[]
    for i in range(8):
        bits=[(A0 if i&1 else not_A[0]),(A1 if i&2 else not_A[1]),(A2 if i&4 else not_A[2])]
        m=c.AND(c.AND(bits[0],bits[1]),bits[2]); minterms.append(m)
        c.name('M'+str(i),m)

    c.seccion='Multiplexor 8:1 de disponibilidad'
    branches=[c.AND(D[i],minterms[i]) for i in range(8)]
    raw_mux=c.reduce('OR',branches)
    disp=c.AND(raw_mux,gs)
    c.name('DISP_SEL',disp)

    c.seccion='Decodificador 3:8 con habilitación'
    for i,m in enumerate(minterms):c.name('DEC'+str(i),c.AND(gs,m))

    c.seccion='Control secuencial: lógica de estado próximo'
    not_run=c.NOT(run); not_fin=c.NOT(fin); not_rst=c.NOT(rst)
    idle=c.AND(not_run,c.AND(not_fin,not_rst))
    autor=c.AND(c.AND(cred,disp),idle)
    # flanco de moneda; MON_ANT se muestrea siempre, incluso durante RESET
    coin_rise=c.AND(coin,c.NOT(prev))
    safe_set=c.AND(coin_rise,idle)
    # reset/fin tienen precedencia; no se genera el estado prohibido de un SR NOR
    retain=c.AND(c.OR(cred,safe_set),c.AND(not_fin,not_rst))
    run_next=c.AND(c.OR(run,autor),c.AND(not_fin,not_rst))
    c.name('AUTORIZACION',autor);c.name('MONEDA_FLANCO',coin_rise)
    c.name('SET_CRED_SEGURO',safe_set);c.name('CRED_SIG',retain)
    c.name('RUN_SIG',run_next);c.name('MON_ANT_SIG',coin)
    # Retiene dirección al empezar; se borra con reset maestro
    for i,a in enumerate((A0,A1,A2)):
        newbit=c.OR(c.AND(autor,a),c.AND(c.NOT(autor),R[i]))
        c.name('R'+str(i)+'_SIG',c.AND(not_rst,newbit))

    c.seccion='Demultiplexor 1:8 por compuertas'
    # Segundo decoder: minterminos de dirección MEMORIZADA R2:R1:R0
    nR=[c.NOT(x) for x in R]
    rm=[]
    for i in range(8):
        bits=[R[b] if i>>b&1 else nR[b] for b in range(3)]
        rm.append(c.AND(c.AND(bits[0],bits[1]),bits[2]))
    for i,m in enumerate(rm):
        c.name('DEMUX'+str(i),c.AND(m,data))
        # Salida para motor = data AND mintermino AND (NOT FIN) AND (NOT RESET)
        c.name('SALIDA'+str(i),c.AND(c.AND(m,run),c.AND(not_fin,not_rst)))
    c.name('DATA_EN',data)
    return c

RED=construir()

@dataclass
class Estado:
    credito:int=0
    run:int=0
    direccion:int=0
    moneda_prev:int=0

class Dispensadora:
    def __init__(self):self.state=Estado()
    def tick(self,buttons,stock,mon=0,fin=0,reset=0):
        assert len(buttons)==len(stock)==8
        s=self.state
        v={**{'S'+str(i):buttons[i] for i in range(8)},**{'D'+str(i):stock[i] for i in range(8)},
           'CRED':s.credito,'RUN':s.run,'FIN':fin,'RESET':reset,'MON':mon,'MON_ANT':s.moneda_prev,
           'R0':s.direccion&1,'R1':(s.direccion>>1)&1,'R2':(s.direccion>>2)&1,'DATA':s.run}
        r=RED.eval(v)['outputs']
        self.state=Estado(r['CRED_SIG'],r['RUN_SIG'],r['R0_SIG']+2*r['R1_SIG']+4*r['R2_SIG'],r['MON_ANT_SIG'])
        # salidas posteriores a flanco, sin atajos de indexación: segunda evaluación física de puertas
        v.update({'CRED':self.state.credito,'RUN':self.state.run,'R0':self.state.direccion&1,
                  'R1':(self.state.direccion>>1)&1,'R2':(self.state.direccion>>2)&1,'MON_ANT':self.state.moneda_prev,'DATA':self.state.run})
        o=RED.eval(v)['outputs']
        return {'estado':self.state, 'salidas':[o['SALIDA'+str(i)] for i in range(8)],
                'credito':self.state.credito, 'run':self.state.run, 'direccion':self.state.direccion,
                'gs':o['GS'],'disponible':o['DISP_SEL'],'codigo':4*o['A2']+2*o['A1']+o['A0']}

if __name__=='__main__':
    c=RED
    print('Puertas:',len(c.gates),'tipos',dict(Counter(g['kind'] for g in c.gates)))
