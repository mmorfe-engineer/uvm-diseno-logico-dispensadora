#!/usr/bin/env python3
"""Ejemplos reproducibles del modelo booleano ideal para el manual de la dispensadora.
Ejecutar desde 'codigo/': python ejecutar_ejemplos.py [--csv RUTA]
No se presentan como evidencia de Proteus ni de un prototipo electromecánico.
"""
import argparse, csv, sys
from core.compuertas import Dispensadora

def b(i=None):return [int(i==k) for k in range(8)]
def d(stock=255):return [int(stock>>k&1) for k in range(8)]
rows=[]
def registrar(escenario,etapa,disp,estado=None):
 s=disp.state
 if estado is None:
  # tick monitor neutral to avoid changing state? Avoid; print state directly.
  out='estado posterior'
 else:out=','.join(str(i) for i,x in enumerate(estado['salidas']) if x) or 'ninguna'
 rows.append({'escenario':escenario,'etapa':etapa,'CRED':s.credito,'RUN':s.run,'R':s.direccion,'MON_ANT':s.moneda_prev,'Y_activas':out})

def Venta3():
 p=Dispensadora(); registrar('Venta 3','Reposo',p)
 r=p.tick(b(),d(),mon=1);registrar('Venta 3','Moneda (CLK)',p,r)
 r=p.tick(b(),d(),mon=0);registrar('Venta 3','Soltar moneda (CLK)',p,r)
 r=p.tick(b(3),d(),mon=0);registrar('Venta 3','Pulsar S3 (CLK)',p,r)
 assert r['salidas']==b(3)
 r=p.tick(b(),d(),fin=1);registrar('Venta 3','FIN (CLK)',p,r)
 assert r['credito']==0 and not any(r['salidas'])

def SinCredito():
 p=Dispensadora();r=p.tick(b(2),d());registrar('Sin crédito','S2 sin moneda',p,r)
 assert not any(r['salidas'])

def Agotado():
 p=Dispensadora();p.tick(b(),d(),mon=1);p.tick(b(),d(),mon=0)
 r=p.tick(b(4),d(255^(1<<4)));registrar('Agotado','S4 sin existencia',p,r)
 assert r['run']==0
 r=p.tick(b(2),d(255^(1<<4)));registrar('Agotado','S2 disponible',p,r)
 assert r['salidas']==b(2)

def Prioridad():
 p=Dispensadora();p.tick(b(),d(),mon=1);p.tick(b(),d(),mon=0)
 B=b(); B[1]=B[5]=1;r=p.tick(B,d());registrar('Prioridad','S1 + S5',p,r)
 assert r['codigo']==5 and r['salidas']==b(5)

def Reset():
 p=Dispensadora();p.tick(b(),d(),mon=1);registrar('RESET sostenido','Moneda',p)
 r=p.tick(b(),d(),mon=1,reset=1);registrar('RESET sostenido','RESET con MON 1',p,r)
 r=p.tick(b(),d(),mon=1);registrar('RESET sostenido','Soltar RESET, MON sigue 1',p,r)
 assert r['credito']==0
 p.tick(b(),d(),mon=0);r=p.tick(b(),d(),mon=1);registrar('RESET sostenido','Nuevo flanco de moneda',p,r)
 assert r['credito']==1

def OchoCanales():
 for i in range(8):
  p=Dispensadora();p.tick(b(),d(),mon=1);p.tick(b(),d(),mon=0)
  r=p.tick(b(i),d());registrar('Ocho canales','S'+str(i),p,r)
  assert r['salidas']==b(i)

if __name__=='__main__':
 pa=argparse.ArgumentParser();pa.add_argument('--csv');ar=pa.parse_args()
 for fn in (Venta3,SinCredito,Agotado,Prioridad,Reset,OchoCanales):fn()
 cols=['escenario','etapa','CRED','RUN','R','MON_ANT','Y_activas']
 if ar.csv:
  with open(ar.csv,'w',encoding='utf-8-sig',newline='') as f:
   w=csv.DictWriter(f,fieldnames=cols,delimiter=';');w.writeheader();w.writerows(rows)
 print('EJEMPLOS DEL MODELO BOOLEANO IDEAL · Todos los criterios de ejemplo coinciden')
 for r in rows:print(f"{r['escenario']:<16} | {r['etapa']:<33} | CRED={r['CRED']} RUN={r['RUN']} R={r['R']} Y={r['Y_activas']}")
