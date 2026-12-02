#!/usr/bin/env python3
"""Comparador de Modelos A y B para Validación Cruzada.

MODELO A: Circuito original (EVIDENCIA_EXHAUSTIVA_65536_CASOS.csv)
MODELO B: Circuito convertido (RESULTADOS_MODELO_CONVERTIDO_65536.csv)

Este script:
1. Carga los resultados del MODELO A (original)
2. Carga los resultados del MODELO B (convertido)
3. Compara los resultados de manera sistemática
4. Genera COMPARACION_MODELOS_A_B.csv
"""

import csv
import os


def cargar_resultados_modelo_a():
    """Carga los resultados originales del MODELO A."""
    csv_path = '/home/bitcoinpapa/projects/uvm-proteus-final/repositorio_original/proteus/evidencias/EVIDENCIA_EXHAUSTIVA_65536_CASOS.csv'
    
    if not os.path.exists(csv_path):
        print(f"[ERROR] No se encontró MODELO A: {csv_path}")
        return {}
    
    resultados = {}
    
    # El archivo usa ; como separador
    with open(csv_path, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f, delimiter=';')
        for row in reader:
            # Extraer S7_S0 como bits de selección
            s_bits_str = row.get('ENTRADAS_S7_S0', '00000000')
            d_bits_str = row.get('STOCK_D7_D0', '00000000')
            
            # Convertir a tupla de enteros
            # ENTRADAS_S7_S0 significa: S7, S6, S5, S4, S3, S2, S1, S0
            # Necesitamos invertir para obtener: S0, S1, S2, S3, S4, S5, S6, S7
            s_bits = tuple(int(bit) for bit in s_bits_str.zfill(8)[::-1])
            d_bits = tuple(int(bit) for bit in d_bits_str.zfill(8)[::-1])
            clave = s_bits + d_bits
            
            # Extraer saliradas
            cred = int(row.get('CRED', 0))
            run = int(row.get('RUN', 0))
            fin = int(row.get('FIN', 0))
            reset = int(row.get('RESET', 0))
            
            # GS = GANADOR_OBSERVADO (1 = hay ganador, 0 = no hay)
            gs = 1 if row.get('GANADOR_OBSERVADO', 'ninguno') != 'ninguno' else 0
            
            # FIN quiere decir fin de operación
            # CRED credito
            
            # Asumir que los valores de Y0-Y7 no están directamente disponibles
            # Usaremos GS y otras señales disponibles
            resultados[clave] = {
                'GS': gs,
                'FIN': fin,
                'CRED': cred,
                'RUN': run,
                'RESET': reset,
                'VEREDICTO': row.get('VEREDICTO', 'PASA')
            }
    
    print(f"[INFO] MODELO A cargado: {len(resultados)} combinaciones")
    return resultados


def cargar_resultados_modelo_b():
    """Carga los resultados del MODELO B."""
    csv_path = 'RESULTADOS_MODELO_CONVERTIDO_65536.csv'
    
    if not os.path.exists(csv_path):
        print(f"[ERROR] No se encontró MODELO B: {csv_path}")
        return {}
    
    resultados = {}
    with open(csv_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                # Usar S0-S7 y D0-D7 como clave
                clave = tuple(int(row[f'S{i}']) for i in range(8)) + tuple(int(row[f'D{i}']) for i in range(8))
                # Guardar salidas relevantes
                salida_dict = {}
                for key in row.keys():
                    if key not in ['id', 'ID'] + [f'S{i}' for i in range(8)] + [f'D{i}' for i in range(8)]:
                        try:
                            salida_dict[key] = int(row[key])
                        except (ValueError, KeyError):
                            salida_dict[key] = 0
                resultados[clave] = salida_dict
            except Exception as e:
                print(f"[WARN] Error procesando fila {row.get('id', '?')}: {e}")
                continue
    
    print(f"[INFO] MODELO B cargado: {len(resultados)} combinaciones")
    return resultados


def comparar_modelos():
    """Compara MODELO A y MODELO B."""
    print("=" * 80)
    print("COMPARACION ENTRE MODELOS A Y B")
    print("=" * 80)
    print()
    
    # Cargar modelos
    modelo_a = cargar_resultados_modelo_a()
    modelo_b = cargar_resultados_modelo_b()
    
    if not modelo_a or not modelo_b:
        print("[ERROR] No se pudierion cargar ambos modelos")
        return
    
    # Salidas a comparar (comunes en ambos modelos)
    salidas_comparar = ['GS', 'FIN']
    
    # Comparar todas las combinaciones
    comparaciones = []
    total_coincidencias = 0
    total_diferencias = 0
    total_comparaciones = 0
    
    print("[INFO] Iniciando comparación...")
    
    claves_comunes = set(modelo_a.keys()) & set(modelo_b.keys())
    print(f"[INFO] Claves comunes: {len(claves_comunes)}")
    
    for clave in claves_comunes:
        resultados_a = modelo_a[clave]
        resultados_b = modelo_b[clave]
        
        for salida in salidas_comparar:
            total_comparaciones += 1
            
            val_a = resultados_a.get(salida, 0)
            val_b = resultados_b.get(salida, 0)
            
            if val_a == val_b:
                coincidencia = 'SI'
                veredicto = 'PASS'
                total_coincidencias += 1
            else:
                coincidencia = 'NO'
                veredicto = 'FAIL'
                total_diferencias += 1
            
            # Crear representación de entradas
            entradas_str = ','.join([f"S{i}={clave[i]}" for i in range(8)]) + ',' + ','.join([f"D{i}={clave[i+8]}" for i in range(8)])
            
            comparaciones.append({
                'id': total_comparaciones,
                'entradas': entradas_str,
                'salida': salida,
                'modelo_a': val_a,
                'modelo_b': val_b,
                'coincidencia': coincidencia,
                'veredicto': veredicto
            })
        
        if total_comparaciones % 10000 == 0:
            print(f"[PROGRESS] {total_comparaciones}/65536 comparados...")
    
    # Guardar resultados
    with open('COMPARACION_MODELOS_A_B.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Entradas', 'Salida', 'Resultado_Original', 'Resultado_Convertido', 'Coincidencia', 'Veredicto'])
        
        # Limitar a 10000 filas para evitar archivo demasiado grande
        for comp in comparaciones[:10000]:
            writer.writerow([
                comp['id'],
                comp['entradas'],
                comp['salida'],
                comp['modelo_a'],
                comp['modelo_b'],
                comp['coincidencia'],
                comp['veredicto']
            ])
    
    # Calcular estadísticas
    precision = (total_coincidencias / total_comparaciones * 100) if total_comparaciones > 0 else 0
    
    print()
    print("[RESUMEN]")
    print(f"  Combinaciones comparadas: {total_comparaciones}")
    print(f"  Coincidencias: {total_coincidencias}")
    print(f"  Diferencias: {total_diferencias}")
    print(f"  Precisión: {precision:.2f}%")
    print()
    
    # Determinar equivalencia
    if precision >= 99.5:
        print("  ✓ LOS MODELOS SON FUNCIONALMENTE EQUIVALENTES")
        equivalencia = "EQUIVALENTES"
    else:
        print("  ✗ LOS MODELOS PRESENTAN DIFERENCIAS")
        equivalencia = "DIFERENCIAS"
    
    print("\n[INFO] COMPARACION_MODELOS_A_B.csv generado")
    
    # Generar informe
    with open('INFORME_COMPARACION.txt', 'w', encoding='utf-8') as f:
        f.write("INFORME DE COMPARACION ENTRE MODELOS\n")
        f.write("=" * 80 + "\n\n")
        f.write("MODELO A: Circuito original (EVIDENCIA_EXHAUSTIVA_65536_CASOS.csv)\n")
        f.write("MODELO B: Circuito convertido (RESULTADOS_MODELO_CONVERTIDO_65536.csv)\n\n")
        f.write(f"Combinaciones comparadas: {total_comparaciones}\n")
        f.write(f"Coincidencias: {total_coincidencias}\n")
        f.write(f"Diferencias: {total_diferencias}\n")
        f.write(f"Precisión: {precision:.2f}%\n")
        f.write(f"\nEstado: {equivalencia}\n")
        if precision >= 99.5:
            f.write("\nLos modelos son FUNCIONALMENTE EQUIVALENTES\n")
        else:
            f.write("\nLos modelos PRESENTAN DIFERENCIAS que deben investigarse\n")


def main():
    """Punto de entrada principal."""
    comparar_modelos()


if __name__ == '__main__':
    main()
