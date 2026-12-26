import subprocess,runpy
api=int(subprocess.check_output(['adb','shell','getprop','ro.build.version.sdk']))
runpy.run_path('Android/'+('compat' if api==26 else 'extended')+'.py')
