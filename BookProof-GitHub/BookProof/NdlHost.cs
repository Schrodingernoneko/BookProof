using System;
using System.IO;
using System.Runtime.InteropServices;
class NdlHost {
 [DllImport("kernel32.dll",CharSet=CharSet.Unicode,SetLastError=true)] static extern IntPtr LoadLibraryW(string name);
 [DllImport("kernel32.dll",CharSet=CharSet.Ansi,ExactSpelling=true)] static extern IntPtr GetProcAddress(IntPtr h,string name);
 [UnmanagedFunctionPointer(CallingConvention.Cdecl)] delegate int PyMain(int n, [MarshalAs(UnmanagedType.LPArray,ArraySubType=UnmanagedType.LPWStr)]string[] args);
 static int Main(string[] a){
 string home=Path.GetFullPath(a[0]),src=Path.Combine(home,"app","src");
 Environment.SetEnvironmentVariable("PYTHONHOME",home);
 Environment.SetEnvironmentVariable("PYTHONPATH",String.Join(";",new[]{src,Path.Combine(home,"site-packages"),Path.Combine(home,"Lib"),Path.Combine(home,"DLLs")}));
 Environment.SetEnvironmentVariable("PYTHONUTF8","1");
 Environment.SetEnvironmentVariable("PATH",home+";"+Environment.GetEnvironmentVariable("PATH"));
 var h=LoadLibraryW(Path.Combine(home,"python313.dll"));
 if(h==IntPtr.Zero)throw new System.ComponentModel.Win32Exception();
 var main=(PyMain)Marshal.GetDelegateForFunctionPointer(GetProcAddress(h,"Py_Main"),typeof(PyMain));
 var args=new string[a.Length+4];args[0]=Path.Combine(home,"python.exe");args[1]="-B";args[2]="-S";args[3]="-s";args[4]="-P";
 Array.Copy(a,1,args,5,a.Length-1);
 return main(args.Length,args);
 }
}
