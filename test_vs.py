# import platform
# import pytest
#
# def test_platform():
#     os_name=platform.system()
#     os_build=platform.architecture()
#     print(os_build)
#     print(type(os_build))
#     e1=os_build[0]
#     print(e1)
#     assert e1=='64bit'
#-----------------------------------------------------------
# import psutil
# import pytest
# import platform
#
# def test_memory():
#     ram=psutil.virtual_memory()
#     print("ram",ram)
#     print("total ram",ram.total)
#     print("available",ram.available)
#     cpu=psutil.cpu_percent(interval=1)
#     disk=psutil.disk_usage("C:\\")
#
#     print("cpu",cpu)
#     print("disk",disk)
#     assert ram.total>=4*(1024**3)
#----------------------------------------------------------------------

