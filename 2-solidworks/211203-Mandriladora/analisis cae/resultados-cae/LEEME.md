# Resultados CAE carcasa (estudio 2, 27-11-2026)
Imagenes enviadas por Json para el informe, en este orden: Von Mises, desplazamiento (URES), strain (ESTRN), malla.
- Von Mises max 2,612 N/mm2 (limite elastico 275 MPa mostrado en el grafico; Al 6061-T6). Maximo en el borde superior, zona de sujecion.
- Desplazamiento max 0,001027 mm (zona inferior, lejos de la sujecion).
- Strain equivalente max 0,0000259 (zona del asiento Ø110 lateral).
- Malla: tetraedrica con refinado en agujeros; sin detalle de tamano (preguntar a Json: tamano, nro de elementos).
Pendiente: confirmar que caso es (opcional Ff=763 N u otro), sujeciones y contacto de junta.

# Barra 15-1026 Ø35 x 1000 (27-11-2026, 16:21)
Orden de las imagenes: Von Mises, URES, ESTRN, malla. Datos de Json: Von Mises max 77,731 MPa en p1 (limite 414); URES max 1000,00610 mm (min 999,99384) entre p1 y p3; strain max 0,0002437 cerca de p3.
ATENCION: URES ~1000 mm = movimiento de cuerpo rigido axial (axial libre en los apoyos), no "desplazamiento por el torque". Para el informe NO citar 0,0061 como flecha: re-graficar la componente transversal (UY/UZ en la direccion de Fc) o fijar el axial en un apoyo y repetir. Estimacion a mano (viga biapoyada, sin chavetero ni agujeros): d = F L^3/(48 E I) = 0,70 mm con F=508 N, L=1000, E=205 GPa.
