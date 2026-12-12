Add-Type @"
using System;
using System.Runtime.InteropServices;
public class W32 {
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, int flags, int extra);
}
"@
$u = Get-Process Unity | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $u) { Write-Output "no unity window"; exit 1 }
$code = Get-Process Code -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
[W32]::keybd_event(0x12,0,0,0); [W32]::keybd_event(0x12,0,2,0)
[W32]::SetForegroundWindow($u.MainWindowHandle) | Out-Null
Start-Sleep -Milliseconds 1500
if ($code) { [W32]::keybd_event(0x12,0,0,0); [W32]::keybd_event(0x12,0,2,0); [W32]::SetForegroundWindow($code.MainWindowHandle) | Out-Null }
Write-Output "focused $($u.Id)"
