"""Conversor de Netlist JSON a EDIF 2.0.0 para Proteus ISIS.

Genera un archivo EDIF compatible con la documentación oficial de Labcenter:
https://www.labcenter.com/documentation/mergedProjects/Importer/EDIF/Importing_EDIF_Files.htm

El formato EDIF es un estándar de intercambio electrónico (Electronic Design Interchange Format).
Proteus soporta EDIF para importar diseños de esquemas.

Nota: La compatibilidad real depende de:
- Disponibilidad de librerías de símbolos en Proteus
- Versión específica de Proteus
- Configuración del entorno
"""

import json
from datetime import datetime
import hashlib
import os


def generar_edif_desde_netlist(netlist_path, output_edif_path):
    """Convierte netlist JSON a archivo EDIF 2.0.0.
    
    Args:
        netlist_path: Ruta al archivo netlist_155_compuertas.json
        output_edif_path: Ruta de salida para el archivo .edf
    """
    
    # Cargar netlist
    with open(netlist_path, 'r', encoding='utf-8') as f:
        netlist = json.load(f)
    
    version = netlist.get('version', 'UVM-2026C')
    description = netlist.get('description', 'Dispensadora UVM - 155 Compuertas')
    inputs = netlist.get('inputs', [])
    gates = netlist.get('gates', [])
    
    # Generar timestamp
    timestamp = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
    
    # Mapa de tipos de compuertas a symbols de Proteus
    # Proteus usa librerías específicas, aquí usamos nombres genéricos compatibles
    gate_symbol_map = {
        'AND': '74HCT08',  # AND de 2 entradas (usando 74HCT08 - Quad 2-input AND)
        'OR': '74HCT32',   # OR de 2 entradas (usando 74HCT32 - Quad 2-input OR)
        'NOT': '74HCT04',  # NOT (usando 74HCT04 - Hex inverter)
    }
    
    # Generar Instancia EDIF
    edif_lines = []
    
    # Cabecera EDIF
    edif_lines.append(f"(edif UVM_DISPENSADORA_2026C")
    edif_lines.append(f"  (edifVersion 2 0 0)")
    edif_lines.append(f"  (edifLevel 0)")
    edif_lines.append(f"  (keywordMap (keywordLevel 0))")
    edif_lines.append(f"  (status")
    edif_lines.append(f"    (written")
    edif_lines.append(f"      (timeStamp {timestamp})")
    edif_lines.append(f"      (program \"UVM-EDIF-Converter\" (version \"1.0\"))")
    edif_lines.append(f"    )")
    edif_lines.append(f"  )")
    edif_lines.append(f"  (comment \"{description} - {version}\")")
    edif_lines.append(f"  (library WORK")
    edif_lines.append(f"    (cell UVM_DISPENSADORA")
    edif_lines.append(f"      (cellType PCB)")
    edif_lines.append(f"      (view SYMBOL")
    edif_lines.append(f"        (viewType NETLIST)")
    edif_lines.append(f"        (interface")
    
    # Definir puertos de entrada
    for input_name in inputs:
        edif_lines.append(f"          (port {input_name} (direction IN))")
    
    # Definir puertos de salida (de las salidas del circuito)
    # Obtener todas las salidas únicas de las compuertas
    all_outputs = set()
    for gate in gates:
        all_outputs.add(gate['id'])
    
    # Las salidas del circuito son las que aparecen en el netlist como outputs
    # o las que no son entradas y no son consumidas por otras compuertas
    outputs = netlist.get('outputs', [])
    for output_name in outputs:
        edif_lines.append(f"          (port {output_name} (direction OUT))")
    
    edif_lines.append(f"        )")
    edif_lines.append(f"        (contents")
    
    # Instanciar compuertas
    for i, gate in enumerate(gates):
        gate_id = gate['id']
        gate_type = gate['kind']
        gate_inputs = gate['in']
        gate_symbol = gate_symbol_map.get(gate_type, gate_type)
        
        # Cada compuerta es una instancia
        edif_lines.append(f"          (instance {gate_id}")
        edif_lines.append(f"            (viewRef SYMBOL (cellRef {gate_symbol} (libraryRef TTL)))")
        
        # Conectar entradas
        for j, input_signal in enumerate(gate_inputs):
            edif_lines.append(f"            (portRef A{j+1} (instanceRef {input_signal}))")
        
        # Conectar salida
        edif_lines.append(f"            (portRef Y (instanceRef {gate_id}))")
        edif_lines.append(f"          )")
    
    edif_lines.append(f"        )")
    edif_lines.append(f"      )")
    edif_lines.append(f"    )")
    edif_lines.append(f"  )")
    
    # Librería TTL con símbolos
    edif_lines.append(f"  (library TTL")
    
    # Definir símbolo 74HCT08 (AND)
    edif_lines.append(f"    (cell 74HCT08 (cellType PCB)")
    edif_lines.append(f"      (view SYMBOL")
    edif_lines.append(f"        (viewType NETLIST)")
    edif_lines.append(f"        (interface")
    for i in range(1, 5):
        edif_lines.append(f"          (port A{i} (direction IN))")
        edif_lines.append(f"          (port B{i} (direction IN))")
        edif_lines.append(f"          (port Y{i} (direction OUT))")
    edif_lines.append(f"        )")
    edif_lines.append(f"      )")
    edif_lines.append(f"    )")
    
    # Definir símbolo 74HCT32 (OR)
    edif_lines.append(f"    (cell 74HCT32 (cellType PCB)")
    edif_lines.append(f"      (view SYMBOL")
    edif_lines.append(f"        (viewType NETLIST)")
    edif_lines.append(f"        (interface")
    for i in range(1, 5):
        edif_lines.append(f"          (port A{i} (direction IN))")
        edif_lines.append(f"          (port B{i} (direction IN))")
        edif_lines.append(f"          (port Y{i} (direction OUT))")
    edif_lines.append(f"        )")
    edif_lines.append(f"      )")
    edif_lines.append(f"    )")
    
    # Definir símbolo 74HCT04 (NOT)
    edif_lines.append(f"    (cell 74HCT04 (cellType PCB)")
    edif_lines.append(f"      (view SYMBOL")
    edif_lines.append(f"        (viewType NETLIST)")
    edif_lines.append(f"        (interface")
    for i in range(1, 7):
        edif_lines.append(f"          (port A{i} (direction IN))")
        edif_lines.append(f"          (port Y{i} (direction OUT))")
    edif_lines.append(f"        )")
    edif_lines.append(f"      )")
    edif_lines.append(f"    )")
    
    edif_lines.append(f"  )")
    edif_lines.append(f"  (design UVM_DISPENSADORA")
    edif_lines.append(f"    (cellRef UVM_DISPENSADORA (libraryRef WORK))")
    edif_lines.append(f"    (property partNumber (string \"UVM-2026C-DISPENSADORA\"))")
    edif_lines.append(f"  )")
    edif_lines.append(f")")
    
    # Guardar archivo EDIF
    edif_content = '\n'.join(edif_lines) + '\n'
    
    with open(output_edif_path, 'w', encoding='utf-8') as f:
        f.write(edif_content)
    
    # Generar checksum
    with open(output_edif_path, 'rb') as f:
        file_hash = hashlib.sha256(f.read()).hexdigest()
    
    return {
        'status': 'SUCCESS',
        'gates': len(gates),
        'inputs': len(inputs),
        'outputs': len(outputs),
        'edif_path': output_edif_path,
        'sha256': file_hash,
        'file_size': os.path.getsize(output_edif_path),
        'timestamp': timestamp
    }


def generar_netlist_isis(netlist_path, output_netlist_path):
    """Genera un archivo de netlist en formato ISIS (Proteus native).
    
    Formato: Componente, Designador, Pines, Conexiones
    
    Este formato es más directo para Proteus ISIS.
    """
    with open(netlist_path, 'r', encoding='utf-8') as f:
        netlist = json.load(f)
    
    inputs = netlist.get('inputs', [])
    gates = netlist.get('gates', [])
    
    lines = []
    lines.append(f"# Proteus ISIS Netlist for UVM Dispensadora")
    lines.append(f"# Generated: {datetime.utcnow().isoformat()}")
    lines.append(f"# Total Gates: {len(gates)}")
    lines.append(f"# Inputs: {len(inputs)}")
    lines.append(f"#")
    lines.append(f"# Format: Component,Reference,Package,Value,Pins")
    lines.append(f"#")
    
    # Asignar referencias a compuertas
    and_count = 1
    or_count = 1
    not_count = 1
    
    component_map = {}
    
    for gate in gates:
        gate_id = gate['id']
        gate_type = gate['kind']
        gate_inputs = gate['in']
        
        if gate_type == 'AND':
            ref = f"U{and_count:03d}"
            and_count += 1
            component_map[gate_id] = f"74HCT08,{ref},DIP14,74HCT08"
        elif gate_type == 'OR':
            ref = f"U{or_count:03d}"
            or_count += 1
            component_map[gate_id] = f"74HCT32,{ref},DIP14,74HCT32"
        elif gate_type == 'NOT':
            ref = f"U{not_count:03d}"
            not_count += 1
            component_map[gate_id] = f"74HCT04,{ref},DIP14,74HCT04"
    
    # Escribir componentes
    lines.append(f"# Components")
    for gate_id, comp_info in component_map.items():
        lines.append(comp_info)
    
    lines.append(f"#")
    lines.append(f"# Connections")
    lines.append(f"# Format: NetName,Component1/Pin,Component2/Pin,...")
    lines.append(f"#")
    
    # Generar conexiones
    for i, gate in enumerate(gates):
        gate_id = gate['id']
        gate_type = gate['kind']
        gate_inputs = gate['in']
        
        if gate_id in component_map:
            comp_info = component_map[gate_id]
            parts = comp_info.split(',')
            ref = parts[1]
            
            # Determinar pines de entrada
            if gate_type == 'AND':
                pin1 = '1'  # A1
                pin2 = '2'  # B1
                pin_out = '3'  # Y1
            elif gate_type == 'OR':
                pin1 = '1'  # A1
                pin2 = '2'  # B1
                pin_out = '3'  # Y1
            elif gate_type == 'NOT':
                pin1 = '1'  # A1
                pin_out = '2'  # Y1
                pin2 = None
            
            net_name = f"NET_{gate_id}"
            conn_parts = [f"{ref}/{pin_out}"]
            
            for j, input_signal in enumerate(gate_inputs):
                if input_signal in component_map:
                    # Es una compuerta
                    input_comp = component_map[input_signal]
                    input_parts = input_comp.split(',')
                    input_ref = input_parts[1]
                    # Para simplificar, usamos Y1 como salida
                    conn_parts.append(f"{input_ref}/3")
                elif input_signal in inputs:
                    # Es una entrada
                    conn_parts.append(f"{input_signal}")
                else:
                    # Es una salida de otra compuerta
                    conn_parts.append(f"{input_signal}")
            
            lines.append(f"{net_name},{' '.join(conn_parts)}")
    
    # Guardar netlist
    netlist_content = '\n'.join(lines) + '\n'
    
    with open(output_netlist_path, 'w', encoding='utf-8') as f:
        f.write(netlist_content)
    
    with open(output_netlist_path, 'rb') as f:
        file_hash = hashlib.sha256(f.read()).hexdigest()
    
    return {
        'status': 'SUCCESS',
        'netlist_path': output_netlist_path,
        'sha256': file_hash,
        'file_size': os.path.getsize(output_netlist_path),
        'components': len(component_map)
    }


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("Uso: python3 conversor_edif.py <netlist.json> [--edif] [--netlist]")
        print("Ejemplo: python3 conversor_edif.py netlist_155_compuertas.json")
        sys.exit(1)
    
    netlist_path = sys.argv[1]
    
    # Generar EDIF
    edif_result = generar_edif_desde_netlist(
        netlist_path,
        'UVM_DISPENSADORA_2026C.edf'
    )
    print(f"EDIF generado: {edif_result}")
    
    # Generar Netlist ISIS
    netlist_result = generar_netlist_isis(
        netlist_path,
        'UVM_DISPENSADORA_2026C.net'
    )
    print(f"Netlist ISIS generada: {netlist_result}")
    
    # Generar informe
    print(f"\n=== INFORME DE CONVERSIÓN ===")
    print(f"Netlist: {netlist_path}")
    print(f"EDIF: {edif_result['edif_path']} ({edif_result['file_size']} bytes)")
    print(f"Netlist ISIS: {netlist_result['netlist_path']} ({netlist_result['file_size']} bytes)")
    print(f"Compuertas: {edif_result['gates']}")
    print(f"Entradas: {edif_result['inputs']}")
    print(f"Salidas: {edif_result['outputs']}")
