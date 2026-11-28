# 211203-15-1022 R00 CarcasaAvance (partida A/B) + 211203-15-1011 R00 BridaMotorAvance

Creado el 26-11-2026 (Claude, a pedido de Mauri). Archivos:

| Archivo | Para qué |
|---|---|
| `...--Presentacion.step` | Parte A + Parte B + brida del motor, **con colores** (azul RAL 5015 las carcasas, aluminio natural la brida), en posición del 211203-30-1004 R01 |
| `...--ParteA.step`, `...--ParteB.step`, `211203-15-1011-R00--BridaMotorAvance.step` | Las mismas piezas por separado (con color) |
| `...--vistas.png` | Imagen de presentación (exterior, corte con piezas internas, juntas A y B) |
| `carcasa_avance.py` | Generador paramétrico (CadQuery). Fuente única de las cotas |
| `verificar_avance.py`, `verificacion_avance.txt` | Interferencias contra las piezas reales del 1004 |
| `espesores_avance.py` | Espesor local de pared (trazado de rayos) |
| `211203-15-1022-R00--CarcasaAvance--Variables.txt` | Variables para SolidWorks (si se rehace nativa) |

## Cómo está hecha
- Plano de junta z = -25 (contiene el eje del sinfín y el plano medio de la corona). **Parte A** = lado de la tuerca KM1 (cierra el eje de la corona). **Parte B** = lado de salida del husillo (agujero D28).
- Envuelve: sinfín 1014 con 2 × 6000-2RS y tapas 1016, corona 1015 con eje 1017, 7201, MB1, KM1, retén, acople MJC25 (morro cilíndrico) y se une por la brida 1011 al motor Leadshine. El husillo largo queda fuera (sale por la cara B).
- Pared 8 mm nominal, R3 de fundición (mismo criterio que la carcasa del giro 1005, aluminio fundido); medido: mínimo local 5,1 mm en las orejas de junta.
- 7 orejas de junta M5, 4 M5 por tapa (rosca en la carcasa), 4 M5 del motor (rosca en el morro).

## Supuestos (confirmar)
1. Material aluminio fundido / color RAL 5015 por ESPECIFICACION-MODULOS §4 (no hay otro criterio en el proyecto).
2. Brida 1011: se mantuvo 65 x 65 x 8, rebaje D38,1 x 1,5 y cuadro 47,14, pero el paso central pasó de D26 a **D32** (el cubo del acople mide D25,4 y rozaba). Ya no usa la tapa 1020: se une al morro con los mismos 4 M5 del motor.
3. El motor se orientó con su brida cuadrada alineada a los ejes y el conector hacia -Y. En el 1004 R01 está girado 9,7°: hay que girarlo (concéntrico) para ensamblar.
4. Retén del eje 1017 (16x28x7) sigue PENDIENTE; la pista exterior del 7201 del lado de la tuerca se retiene con un escalón D28 en z = -7 (la arandela MB1 D25 pasa).
5. Sin patas/orejas de fijación a la máquina (no hay dato de dónde se monta) ni pasadores de centrado de la junta.
6. Hay una banda de ~2 mm de pared bajo la cara de apoyo de cada tapa 1016 (entre esa cara y la cavidad de la corona); a revisar con la fundición.
