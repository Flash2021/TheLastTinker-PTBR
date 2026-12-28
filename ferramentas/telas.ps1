Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing @'
using System;using System.Text;using System.Drawing;using System.Collections.Generic;using System.Runtime.InteropServices;
public class W{ public delegate bool P(IntPtr h,IntPtr l);
[DllImport("user32.dll")]public static extern bool EnumWindows(P p,IntPtr l);[DllImport("user32.dll")]public static extern bool EnumChildWindows(IntPtr h,P p,IntPtr l);
[DllImport("user32.dll",CharSet=CharSet.Unicode)]public static extern int GetClassName(IntPtr h,StringBuilder s,int n);[DllImport("user32.dll",CharSet=CharSet.Unicode)]public static extern int GetWindowText(IntPtr h,StringBuilder s,int n);
[DllImport("user32.dll")]public static extern bool IsWindowVisible(IntPtr h);[DllImport("user32.dll")]public static extern bool PostMessage(IntPtr h,uint m,IntPtr a,IntPtr b);
[DllImport("user32.dll")]public static extern bool PrintWindow(IntPtr h,IntPtr dc,uint f);[DllImport("user32.dll")]public static extern bool GetWindowRect(IntPtr h,out R r);public struct R{public int l,t,r,b;}
static string C(IntPtr h){var s=new StringBuilder(200);GetClassName(h,s,200);return s.ToString();} static string T(IntPtr h){var s=new StringBuilder(200);GetWindowText(h,s,200);return s.ToString();}
public static IntPtr Win(){IntPtr r=IntPtr.Zero;EnumWindows((h,l)=>{if(IsWindowVisible(h)&&C(h)=="TWizardForm"&&T(h).Contains("Tinker")){r=h;return false;}return true;},IntPtr.Zero);return r;}
public static string Click(IntPtr w,string[] n){string r="";EnumChildWindows(w,(h,l)=>{string t=T(h).Replace("&","");if(IsWindowVisible(h)&&C(h).Contains("Button")&&Array.Exists(n,x=>t.StartsWith(x))){PostMessage(h,0xF5,IntPtr.Zero,IntPtr.Zero);r=t;return false;}return true;},IntPtr.Zero);return r;}
public static void Shot(IntPtr h,string f){R r;GetWindowRect(h,out r);var b=new Bitmap(r.r-r.l,r.b-r.t);var g=Graphics.FromImage(b);var d=g.GetHdc();PrintWindow(h,d,2);g.ReleaseHdc(d);b.Save(f);}}
'@
New-Item -ItemType Directory -Force "$PSScriptRoot\..\analise\telas" | Out-Null
$b=(Resolve-Path "$PSScriptRoot\..").Path; $p=Start-Process "$b\instalador\saida\teste.exe" "/DIR=`"$b\teste_inst\jogo`"" -PassThru
$w=[IntPtr]::Zero; for($i=0;$i -lt 40 -and $w -eq [IntPtr]::Zero;$i++){Start-Sleep -m 300;$w=[W]::Win()}
for($n=1;$n -le 5;$n++){ Start-Sleep -m 1800; [W]::Shot($w,"$b\analise\telas\tela$n.png"); if($n -lt 5){ [W]::Click($w,@('Avan','Instalar')); if($n -eq 3){Start-Sleep 25} } }
$p.Kill(); "fechou"
