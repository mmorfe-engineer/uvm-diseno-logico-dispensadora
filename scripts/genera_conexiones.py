#!/usr/bin/env python3
"""Expande el diseño físico a contactos numerados y lista de materiales."""
import csv
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "circuits"
V, G = "+5V", "GND"
# Cada lista enumera los terminales desde 1, vista superior de la hoja técnica.
parts = {}


def add(ref, part, pins, size=None):
    if ref in parts:
        raise ValueError(f"Referencia repetida: {ref}")
    if size and len(pins) != size:
        raise ValueError(f"{ref}: se esperaban {size} patillas")
    parts[ref] = part, [v if v is not None else f"NC_{ref}_{i}"
                        for i, v in enumerate(pins, 1)]


def two(ref, part, a, b):
    add(ref, part, [a, b])


quad = [(1, 2, 3), (4, 5, 6), (9, 10, 8), (12, 13, 11)]
hex_inv = [(1, 2), (3, 4), (5, 6), (9, 8), (11, 10), (13, 12)]
units = defaultdict(list)


def gate(part, *nets):
    units[part].append(nets)
    return nets[-1]


def inv(a, out):
    return gate("CD74HCT14", a, out)


def both(a, b, out):
    return gate("74HCT08", a, b, out)


def either(a, b, out):
    return gate("74HCT32", a, b, out)


def octal(ref, channels, reset="RESET_N"):
    d_leads = [3, 4, 7, 8, 13, 14, 17, 18]
    q_leads = [2, 5, 6, 9, 12, 15, 16, 19]
    pins = [None] * 20
    pins[0], pins[9], pins[10], pins[19] = reset, G, "CLK", V
    for i, (dp, qp) in enumerate(zip(d_leads, q_leads)):
        d, q = channels[i] if i < len(channels) else (G, None)
        pins[dp-1], pins[qp-1] = d, q
    add(ref, "CD74HCT273", pins)


# Terminales de bancada y alimentación. Las referencias SWK discrepan de las B
# únicamente en la convención de polaridad, resuelta tras la sincronización.
add("J1", "Bornes lógica regulada", [V, G])
add("J2", "Bornes motor 6 V limitados", ["+6V", G])
two("F1", "Fusible T 0,5 A DC", "+6V", "VM_FUSED")
two("S0", "Seccionador manual de potencia", "VM_FUSED", "VM")
two("CVM", "470 uF 16 V", "VM", G)
two("CVL", "47 uF 10 V", V, G)
# MCP130-475I/SN, SOIC-8. DS11184D, p. 1.
add("U1", "MCP130-475I/SN", ["RAW_RESET_N", V, None, G, None, None, None, None])
two("SR", "Pulsador reset NA", "RAW_RESET_N", G)
octal("U2", [(V, "RST_STEP"), ("RST_STEP", "RESET_N")], "RAW_RESET_N")
# Astable. Cclk a masa, RA a DIS, RB desde DIS al nodo 2/6.
add("U3", "TLC555", [G, "TIM_CAP", "CLK", V, "TIM_CTL", "TIM_CAP", "TIM_DIS", V])
two("RA", "10 kΩ 1%", V, "TIM_DIS")
two("RB", "66,5 kΩ 1%", "TIM_DIS", "TIM_CAP")
two("CT", "100 nF película 5%", "TIM_CAP", G)
two("CC", "10 nF", "TIM_CTL", G)

keys = [f"K{i}" for i in range(8)]
stock = [f"D{i}" for i in range(8)]
for group, names in enumerate([keys, stock, ["MON", "FIN"]]):
    for name in names:
        # Contacto seco NA. SW a masa activa su entrada de inventario o evento.
        two("S"+name, "Contacto seco NA", "SW_"+name, G)
        two("RP"+name, "10 kΩ 1%", V, "SW_"+name)
        two("RS"+name, "22 kΩ 1%", "SW_"+name, "RC_"+name)
        two("C"+name, "1 uF 10%", "RC_"+name, G)
        inv("RC_"+name, "F_"+name)
    octal(f"U{4+group*2}", [("F_"+n, "META_"+n) for n in names])
    channels = [("META_"+n, n) for n in names]
    if group == 2:
        channels += [("MON", "MON_PREV"), (V, "W1"), ("W1", "W2"), ("W2", "READY")]
    octal(f"U{5+group*2}", channels)
for i in range(8):
    inv(f"K{i}", f"B{i}")
add("U10", "SN74LS148", ["B4","B5","B6","B7",G,"A2_N","A1_N",G,
                        "A0_N","B0","B1","B2","B3","GS_N","EO_N",V], 16)
for i in range(3):
    inv(f"A{i}_N", f"A{i}")
inv("GS_N", "SEL_VAL")
add("U11", "SN74LS151", ["D3","D2","D1","D0","DISP_SEL",None,G,G,
                        "A2","A1","A0","D7","D6","D5","D4",V], 16)
add("U12", "SN74LS74A", ["RESET_N","CRED_D","CLK",V,"CRED","CRED_N",G,
                         None,"LOCK","RESET_N","CLK","LOCK_D",V,V], 14)
add("U13", "CD74HCT157", ["INICIO","R0","A0","DR0","R1","A1","DR1",G,
                           "DR2","A2","R2",None,G,G,G,V], 16)
octal("U14", [("DR0","R0"),("DR1","R1"),("DR2","R2"),("INICIO","LOAD"),
              ("RUN_D","RUN"),("FAULT_D","FAULT")])
for i in range(2):
    add(f"U{15+i}", "SN74LS163A",
        ["RUN","CLK",G,G,G,G,V,G,V,"RCO_LOW" if i else V,
         f"T{4*i+3}",f"T{4*i+2}",f"T{4*i+1}",f"T{4*i}",
         "TC" if i else "RCO_LOW",V], 16)
add("U17", "SN74LS138", ["R0","R1","R2",G,G,"RUN","Y7_N",G,
          "Y6_N","Y5_N","Y4_N","Y3_N","Y2_N","Y1_N","Y0_N",V], 16)

# Ecuaciones de excitación. No se usa una señal combinacional como reloj.
either("LOAD","RUN","OCUPADO")
either("LOCK","FAULT","INHIB")
either("OCUPADO","INHIB","RESERVADO")
inv("RESERVADO","LIBRE")
inv("FIN","FIN_N")
both("LIBRE","FIN_N","BASE_LIBRE")
both("BASE_LIBRE","CRED","PREP")
both("SEL_VAL","DISP_SEL","PEDIDO")
both("PREP","PEDIDO","INICIO")
inv("MON_PREV","MON_PREV_N")
both("MON","MON_PREV_N","FLANCO_MON")
both("BASE_LIBRE","CRED_N","ACEPTA_MON")
both("FLANCO_MON","ACEPTA_MON","NUEVO")
both("LOAD","FIN","PREMATURO")
both("RUN","TC","VENCIDO")
either("PREMATURO","VENCIDO","TRIP")
either("FAULT","TRIP","FAULT_D")
inv("VENCIDO","VENCIDO_N")
both("RUN","FIN","FIN_RUN")
both("FIN_RUN","VENCIDO_N","DONE")
either("DONE","TRIP","RESET_CRED")
inv("RESET_CRED","CONSERVA")
either("CRED","NUEVO","CRED_PROP")
both("CRED_PROP","CONSERVA","CRED_D")
both("OCUPADO","FIN_N","CONTINUA")
both("CONTINUA","VENCIDO_N","RUN_D")
inv("READY","FRIO")
either("SEL_VAL","MON","USO")
either("FIN","FRIO","NO_ARMAR")
either("USO","NO_ARMAR","RETENER")
both("LOCK","RETENER","ESPERA")
either("DONE","ESPERA","LOCK_D")

for i in range(8):
    inv(f"Y{i}_N", f"CMD{i}")
    two(f"RG{i}", "1,2 kΩ 1%", f"CMD{i}", f"GATE{i}")
    two(f"RGS{i}", "100 kΩ 1%", f"GATE{i}", G)
    add(f"Q{i}", "AO3400A", [f"GATE{i}",G,f"DRAIN{i}"])
    two(f"SL{i}", "Fin de carrera NC, 1 A DC mínimo", "VM", f"MPLUS{i}")
    two(f"M{i}", "Pololu 1094 LP 6 V", f"MPLUS{i}", f"DRAIN{i}")
    two(f"DF{i}", "1N5819 (1=A, 2=K anillado)", f"DRAIN{i}", f"MPLUS{i}")
    two(f"CM{i}", "100 nF cerámico motor", f"MPLUS{i}", f"DRAIN{i}")

# Indicadores con LED rojo de alta eficiencia y corriente reducida.
for name in ["CRED", "RUN", "FAULT"]:
    inv(name, "LED_"+name+"_N")
    two("RL"+name, "2,2 kΩ 1%", V, "AN_"+name)
    two("L"+name, "LED rojo (1=A, 2=K)", "AN_"+name, "LED_"+name+"_N")

next_chip = 18
for part, gates in units.items():
    pattern = hex_inv if part == "CD74HCT14" else quad
    for offset in range(0, len(gates), len(pattern)):
        pins = [None] * 14
        pins[6], pins[13] = G, V
        for i, group in enumerate(pattern):
            if offset+i < len(gates):
                nets = gates[offset+i]
            else:
                nets = [G] * (len(group)-1) + [None]
            for n, pin in zip(nets, group):
                pins[pin-1] = n
        add(f"U{next_chip}", part, pins)
        next_chip += 1
for ref in list(parts):
    if ref.startswith("U"):
        two("CB"+ref[1:], "100 nF desacoplo CI", V, G)

with (BASE/"NETLIST.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ref","part","pin","net"])
    for ref,(part,pins) in parts.items():
        w.writerows((ref,part,i,n) for i,n in enumerate(pins,1))
with (BASE/"BOM.csv").open("w", newline="") as f:
    groups = defaultdict(list)
    for ref,(part,_) in parts.items():
        groups[part].append(ref)
    w = csv.writer(f)
    w.writerow(["componente","cantidad","referencias"])
    w.writerows((part,len(refs)," ".join(refs)) for part,refs in groups.items())
print(f"{len(parts)} componentes con {sum(len(p) for _,p in parts.values())} terminales; {next_chip-1} CI.")
