# 211203-15-1027 R00 CarroAvance (portatuerca): empuja la barra con la tuerca del husillo Tr16x4. PARAMETRICO: configuracion D_BAR = 35 o 50.
# Marco: el de la carcasa del giro 1005 (eje de la barra paralelo a X en y=100, z=109; la barra sale por +X).
# SUPUESTOS marcados: E_HUS (distancia entre ejes), carrera, guia, medidas del collar D50 (MSP-50 no descargado).
import cadquery as cq
YB, ZB = 100.0, 109.0
CFG = {
    35: dict(rod=("51107", 35.0, 52.0, 12.0), col=("MSP-35-F", 35.0, 57.0, 15.0)),   # medidas de catalogo (McMaster / Ruland)
    50: dict(rod=("51110", 50.0, 70.0, 14.0), col=("MSP-50 (supuesto)", 50.0, 76.0, 18.0)),  # collar D50: SUPUESTO
}
E_HUS = 200.0       # distancia eje barra - eje husillo (DATO de Mauri, husillo arriba de la barra)
X0 = 170.0          # SUPUESTO: cara del carro del lado del giro (X de la barra)
T_CAR = 30.0        # espesor del carro (PROPUESTA)
# Anti-giro: lo hace el propio husillo (fijo, 200 mm sobre la barra): el carro no puede pivotar sobre la barra (decision de Mauri 27-11)

def cylx(y, z, r, x0, x1, f=0.0):
    w = cq.Workplane("YZ").workplane(offset=x0).center(y, z).circle(r).extrude(x1 - x0)
    return w.edges().fillet(f) if f else w
def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))

NUT_HOLES = [(0.0, 19.0), (0.0, -19.0), (16.45, 9.5), (16.45, -9.5), (-16.45, 9.5), (-16.45, -9.5)]   # 6 x D6 en D38 (medido en el STEP de la tuerca Accu 385959)
def build(d_bar=35):
    c = CFG[d_bar]
    _, bd, bD, bH = c["rod"]
    _, cd, cD, cW = c["col"]
    hh = bD / 2 + 10                              # medio alto del carro bajo la barra
    wz = max(2 * hh, 76.0)                        # ancho en Z
    yt = YB + E_HUS                               # eje del husillo
    car = box(X0, X0 + T_CAR, YB - hh, yt + 30, ZB - wz / 2, ZB + wz / 2).edges().fillet(3)
    # ventana de aligeramiento entre el cubo de la barra y el cubo de la tuerca (quedan dos largueros)
    car = car.cut(box(X0 - 1, X0 + T_CAR + 1, YB + hh + 12, yt - 36, ZB - wz / 2 + 14, ZB + wz / 2 - 14).edges("|X").fillet(6))
    car = car.cut(cylx(YB, ZB, bd / 2 + 0.5, X0 - 1, X0 + T_CAR + 1))                     # paso de la barra
    car = car.cut(cylx(YB, ZB, bD / 2 + 0.2, X0 - 1, X0 + bH))                             # alojamiento del axial (por la cara del giro)
    car = car.cut(cylx(yt, ZB, 10.0, X0 - 1, X0 + T_CAR + 1))                              # paso del husillo (D16 + holgura)
    for (xs, ys) in NUT_HOLES:                                                            # 6 M5 de la brida de la tuerca (broca D4,2 x 12, desde la cara exterior)
        car = car.cut(cylx(yt + ys, ZB + xs, 2.1, X0 + T_CAR - 12, X0 + T_CAR + 1))
    rod = cylx(YB, ZB, bD / 2, X0, X0 + bH).cut(cylx(YB, ZB, bd / 2, X0 - 1, X0 + bH + 1)) # axial
    col1 = cylx(YB, ZB, cD / 2, X0 - cW, X0, 1.0).cut(cylx(YB, ZB, cd / 2, X0 - cW - 1, X0 + 1))   # collar lado giro
    col2 = cylx(YB, ZB, cD / 2, X0 + T_CAR, X0 + T_CAR + cW, 1.0).cut(cylx(YB, ZB, cd / 2, X0 + T_CAR - 1, X0 + T_CAR + cW + 1))  # collar lado exterior
    return dict(carro=car, axial=rod, collar1=col1, collar2=col2, yt=yt)
