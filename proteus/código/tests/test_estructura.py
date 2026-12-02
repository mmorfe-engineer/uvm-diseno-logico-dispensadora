"""Pruebas ejecutables de la red conectada AND/OR/NOT y de estados.
Estos ensayos son un diseño metodológico propio: no son 14 pruebas textuales del pliego.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from core.compuertas import RED, Dispensadora

BASE={k:0 for k in RED.inputs}

def e(**k):return RED.eval({**BASE,**k})['outputs']

def sels(mask):return {'S'+str(i):(mask>>i)&1 for i in range(8)}

def stock(mask):return {'D'+str(i):(mask>>i)&1 for i in range(8)}

def test_red_valida_topologia():
    known=set(RED.inputs)
    assert len(known)==len(RED.inputs)
    for g in RED.gates:
        assert all(p in known for p in g['in']),g
        assert len(g['in'])==(1 if g['kind']=='NOT' else 2)
        known.add(g['id'])
    assert all(n in known for n in RED.outputs.values())
    assert len(RED.gates)>100

def test_prioridad_256_patrones():
    for m in range(256):
        o=e(**sels(m))
        assert o['GS']==int(m!=0)
        if m:
            expect=m.bit_length()-1
            assert o['A0']+2*o['A1']+4*o['A2']==expect,(m,o)
            assert sum(o['P'+str(i)] for i in range(8))==1
            assert o['P'+str(expect)]==1
        else: assert all(o['P'+str(i)]==0 for i in range(8))

def test_mux_2048_patrones():
    for idx in range(8):
        for m in range(256):
            o=e(**sels(1<<idx),**stock(m))
            assert o['DISP_SEL']==(m>>idx)&1,(idx,m)

def test_dec_demux_8x2():
    for idx in range(8):
        ss=sels(1<<idx)
        for data in (0,1):
            args={**ss,'DATA':data,'R0':idx&1,'R1':(idx>>1)&1,'R2':(idx>>2)&1}
            o=e(**args)
            assert [o['DEC'+str(i)] for i in range(8)]==[int(i==idx) for i in range(8)]
            assert [o['DEMUX'+str(i)] for i in range(8)]==[int(data==1 and i==idx) for i in range(8)]

def test_sin_credito_ni_stock():
    for idx in range(8):
        a=e(**{**sels(1<<idx),**stock(255),'CRED':0})
        assert a['AUTORIZACION']==0
        b=e(**{**sels(1<<idx),**stock(255^(1<<idx)),'CRED':1})
        assert b['AUTORIZACION']==0

def test_despacho_ocho_canales():
    for idx in range(8):
        d=Dispensadora()
        d.tick([0]*8,[1]*8,mon=0)
        d.tick([0]*8,[1]*8,mon=1)
        d.tick([0]*8,[1]*8,mon=0)
        res=d.tick([int(i==idx) for i in range(8)],[1]*8)
        assert res['run']==1 and res['direccion']==idx
        assert res['salidas']==[int(i==idx) for i in range(8)]
        # perturbación en botonera no cambia canal
        r2=d.tick([int(i!=(idx+1)%8) for i in range(8)],[0]*8)
        assert r2['salidas']==res['salidas']
        end=d.tick([0]*8,[1]*8,fin=1)
        assert end['run']==0 and end['credito']==0 and sum(end['salidas'])==0
        blocked=d.tick([int(i==idx) for i in range(8)],[1]*8)
        assert not blocked['run']

def test_reset_con_moneda_sostenida_no_recarga():
    d=Dispensadora()
    d.tick([0]*8,[1]*8,mon=1)
    assert d.state.credito==1
    d.tick([0]*8,[1]*8,mon=1,reset=1)
    assert d.state.credito==0
    d.tick([0]*8,[1]*8,mon=1,reset=0)
    assert d.state.credito==0
    d.tick([0]*8,[1]*8,mon=0)
    d.tick([0]*8,[1]*8,mon=1)
    assert d.state.credito==1

def test_coin_fin_simultaneos_reset_prioritario():
    d=Dispensadora()
    r=d.tick([0]*8,[1]*8,mon=1,fin=1)
    assert r['credito']==0 and r['run']==0
    r=d.tick([0]*8,[1]*8,mon=1)
    assert r['credito']==0

def test_reset_prioridad_en_arranque():
    for idx in range(8):
        d=Dispensadora()
        d.tick([0]*8,[1]*8,mon=1)
        res=d.tick([int(i==idx) for i in range(8)],[1]*8,reset=1,mon=1)
        assert res['run']==res['credito']==0
        assert sum(res['salidas'])==0

def test_salida_motor_inhibida_por_fin_reset():
    for idx in range(8):
        for ctrl in ('FIN','RESET'):
            o=e(**{'R0':idx&1,'R1':idx>>1&1,'R2':idx>>2&1,'RUN':1,ctrl:1})
            assert sum(o['SALIDA'+str(i)] for i in range(8))==0

def test_digital_escenarios_65536():
    # Cobertura exhaustiva del espacio S0..7 x D0..7 del modelo combinacional
    for mask in range(256):
        winner=mask.bit_length()-1
        sel=sels(mask)
        for dmask in range(256):
            o=e(**{**sel,**stock(dmask),'CRED':1})
            expected=int(winner>=0 and bool(dmask&(1<<winner)))
            assert o['DISP_SEL']==expected
            assert o['AUTORIZACION']==expected
