# Chuyển DWG sang DXF bằng accoreconsole (AutoCAD chạy ngầm, không mở cửa sổ).
# Dùng: powershell -ExecutionPolicy Bypass -File dwg_sang_dxf.ps1 -Dwg "D:\tam\KC.dwg" [-GioiHanPhut 10]
# Chỉ chạy trên BẢN SAO. DXF ra cùng thư mục, cùng tên. DXF cùng tên đã có thì dừng, không ghi đè.
param([Parameter(Mandatory=$true)][string]$Dwg, [int]$GioiHanPhut = 10)
$ErrorActionPreference = 'Stop'
$Dwg = (Resolve-Path -LiteralPath $Dwg).Path
$exe = Get-ChildItem 'C:\Program Files\Autodesk\AutoCAD 20*\accoreconsole.exe' | Sort-Object FullName -Descending | Select-Object -First 1
if (-not $exe) { Write-Output 'LOI: khong thay accoreconsole.exe'; exit 1 }
$dxf = [IO.Path]::ChangeExtension($Dwg, '.dxf')
if (Test-Path -LiteralPath $dxf) { Write-Output "DUNG: da co $dxf"; exit 1 }

# Làm trong thư mục tạm tên không dấu, vì script .scr không đọc được đường dẫn có dấu
$tam = Join-Path $env:TEMP ('dxf_' + [guid]::NewGuid().ToString('N').Substring(0,8))
New-Item -ItemType Directory $tam | Out-Null
Copy-Item -LiteralPath $Dwg "$tam\v.dwg"
"FILEDIA`r`n0`r`nDXFOUT`r`n$tam\v.dxf`r`nV`r`n2018`r`n16`r`nQUIT`r`nY`r`n" | Out-File "$tam\v.scr" -Encoding ascii
$p = Start-Process $exe.FullName -ArgumentList "/i `"$tam\v.dwg`" /s `"$tam\v.scr`" /l en-US" -PassThru -WindowStyle Hidden -RedirectStandardOutput "$tam\v.log"
if (-not $p.WaitForExit($GioiHanPhut * 60000)) { $p.Kill(); Write-Output "LOI: qua $GioiHanPhut phut. Xem $tam\v.log"; exit 1 }
if (-not (Test-Path "$tam\v.dxf")) { Write-Output "LOI: khong ra DXF. Xem $tam\v.log"; exit 1 }
Copy-Item "$tam\v.dxf" -Destination $dxf
Write-Output ("DAT: {0} ({1:N1} MB)" -f $dxf, ((Get-Item -LiteralPath $dxf).Length / 1MB))
