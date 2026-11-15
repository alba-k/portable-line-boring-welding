# ActualizarVariables
# Va en la carpeta raiz 211203-Mandriladora. Lee el maestro y la configuracion,
# y deja un txt de variables al lado de cada pieza, en su propia carpeta.
# Solo se edita el maestro. Los txt de las piezas se actualizan cada vez y quedan como solo lectura.
# Las lineas propias de cada pieza (cotas D1@..., variables que no estan en el maestro) se conservan.
$ErrorActionPreference = 'Stop'
$dir     = [IO.Directory]::GetCurrentDirectory()
$maestro = Join-Path $dir '211203-30-1008-R00--UnidadDeGiro--VariablesMaestro.txt'
$config  = Join-Path $dir '211203-30-1008-R00--UnidadDeGiro--VariablesPartes.txt'

function Fallar($msg) {
  Write-Host ''
  Write-Host "ERROR: $msg" -ForegroundColor Red
  Write-Host 'No se cambio ningun archivo.' -ForegroundColor Red
  Read-Host 'Presiona Enter para cerrar'
  exit 1
}

if (-not (Test-Path -LiteralPath $maestro)) { Fallar "No se encuentra el maestro: $maestro" }
if (-not (Test-Path -LiteralPath $config))  { Fallar "No se encuentra la configuracion: $config" }

# 1. Leer y revisar el maestro
$orden = New-Object System.Collections.Generic.List[string]
$linea = @{}
$deps  = @{}
$n = 0
foreach ($l in [IO.File]::ReadAllLines($maestro)) {
  $n++
  if ($l.Trim() -eq '') { continue }
  if ($l -match '[^\x00-\x7F]') { Fallar "Linea ${n} del maestro tiene tildes o simbolos: $l" }
  if ($l -notmatch '^"(\w+)"\s*=\s*([^'']+?)\s*''(.*)$') { Fallar "Linea ${n} del maestro no tiene el formato  ""Nombre"" = valor 'comentario :  $l" }
  $nom  = $Matches[1]
  $expr = $Matches[2]
  if ($linea.ContainsKey($nom)) { Fallar "Variable repetida en el maestro: $nom (linea ${n})" }
  $orden.Add($nom)
  $linea[$nom] = $l
  $deps[$nom] = @([regex]::Matches($expr, '"(\w+)"') | ForEach-Object { $_.Groups[1].Value })
}
foreach ($nom in $orden) {
  foreach ($d in $deps[$nom]) {
    if (-not $linea.ContainsKey($d)) { Fallar "La variable $nom usa $d, que no existe en el maestro" }
  }
}

# 2. Preparar cada pieza (todavia sin escribir nada)
$trabajos = New-Object System.Collections.Generic.List[object]
$n = 0
foreach ($l in [IO.File]::ReadAllLines($config)) {
  $n++
  $t = $l.Trim()
  if ($t -eq '' -or $t.StartsWith('#')) { continue }
  $p = $t.Split([char]'=', 2)
  if ($p.Count -ne 2) { Fallar "Linea ${n} de la configuracion no tiene '=': $l" }
  $pieza  = $p[0].Trim()
  $raices = New-Object System.Collections.Generic.List[string]
  foreach ($tok in $p[1].Split([char]',')) {
    $tok = $tok.Trim()
    if ($tok -eq '') { continue }
    if ($tok -cmatch '^[A-Z]{3}$') {
      $hits = @($orden | Where-Object { @($_.Split([char]'_') | Select-Object -First 2) -ccontains $tok })
      if ($hits.Count -eq 0) { Fallar "Linea ${n} de la configuracion: no hay variables del elemento $tok" }
      foreach ($h in $hits) { $raices.Add($h) }
    } else {
      if (-not $linea.ContainsKey($tok)) { Fallar "Linea ${n} de la configuracion: la variable $tok no existe en el maestro" }
      $raices.Add($tok)
    }
  }
  $sel  = @{}
  $pila = New-Object System.Collections.Generic.Stack[string]
  foreach ($r in $raices) { $pila.Push($r) }
  while ($pila.Count -gt 0) {
    $k = $pila.Pop()
    if ($sel.ContainsKey($k)) { continue }
    $sel[$k] = $true
    foreach ($d in $deps[$k]) { $pila.Push($d) }
  }
  $archivo = Join-Path $dir ($pieza + '--Variables.txt')
  $carpeta = Split-Path -Parent $archivo
  if (-not (Test-Path -LiteralPath $carpeta)) { Fallar "Linea ${n} de la configuracion: no existe la carpeta $carpeta" }
  # Conservar lo propio de la pieza: si el txt ya existe, se mantiene su orden y sus lineas
  # que no estan en el maestro (cotas D1@..., variables propias). Las del maestro se actualizan.
  $salida = New-Object System.Collections.Generic.List[string]
  $puestas = @{}
  $propias = 0
  if (Test-Path -LiteralPath $archivo) {
    foreach ($e in [IO.File]::ReadAllLines($archivo)) {
      if ($e.Trim() -eq '') { continue }
      if ($e -match '^\s*"([^"]+)"') {
        $k = $Matches[1]
        if ($linea.ContainsKey($k)) {
          if ($sel.ContainsKey($k) -and -not $puestas.ContainsKey($k)) { $salida.Add($linea[$k]); $puestas[$k] = $true }
        } else { $salida.Add($e); $propias++ }
      } else { $salida.Add($e); $propias++ }
    }
  }
  foreach ($k in $orden) {
    if ($sel.ContainsKey($k) -and -not $puestas.ContainsKey($k)) { $salida.Add($linea[$k]); $puestas[$k] = $true }
  }
  $trabajos.Add(@{ Archivo = $archivo; Texto = (($salida -join "`r`n") + "`r`n"); Cant = $salida.Count; Propias = $propias })
}
if ($trabajos.Count -eq 0) { Fallar 'La configuracion no tiene ninguna pieza' }

# 3. Escribir (solo si todo lo anterior salio bien)
foreach ($w in $trabajos) {
  if (Test-Path -LiteralPath $w.Archivo) { (Get-Item -LiteralPath $w.Archivo).IsReadOnly = $false }
  [IO.File]::WriteAllText($w.Archivo, $w.Texto, [Text.Encoding]::ASCII)
  (Get-Item -LiteralPath $w.Archivo).IsReadOnly = $true
  Write-Host ('{0,3} lineas ({1} propias de la pieza)  ->  {2}' -f $w.Cant, $w.Propias, $w.Archivo.Substring($dir.Length + 1))
}
Write-Host ''
Write-Host ("Listo: {0} archivos actualizados desde el maestro ({1} variables)." -f $trabajos.Count, $orden.Count) -ForegroundColor Green
Read-Host 'Presiona Enter para cerrar'
