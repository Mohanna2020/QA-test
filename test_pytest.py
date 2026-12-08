# import pytest
# @pytest.fixture()
# def prints():
#     print("connecting to api...")
#     yield print("api connected")
#     print("Disconnect api")
#
# def test_prints(prints):
#     print("perfect")
#-------------------------------------
# import pytest
# @pytest.fixture()
# def vspheres():
#     print("installing dlp agent")
#     yield
#     print("End")
#
# @pytest.mark.vsphere
# def test_vsphere(vspheres):
#     assert vspheres is None
# ----------------------------------------------------
#
# import pytest
#
# @pytest.mark.parametrize(
#     "os_name,expected",
#     [
#         ("windows 10",True),
#         ("windows 11",True),
#         ("unknown",False)
#     ]
# )
# def test_os(os_name,expected):
#     result= os_name != "unknown"
#     assert result==expected
#--------------------------------------------------------------
# import pytest
# @pytest.mark.parametrize(
#     "o_s , level , status",
#     [
#         ("windows 10", "Admin", "connected"),
#         ("windows 10", "Admin", "Disconnected"),
#         ("windows 11", "Admin", "connected"),
#         ("windows 11", "Admin", "Disconnected"),
#         ("windows 10", "Standard", "connected"),
#         ("windows 10", "Standard", "Disconnected"),
#         ("windows 11", "Standard", "connected"),
#         ("windows 11", "Standard", "Disconnected"),
#     ]
# )
# def test_unknown(o_s,level,status):
#     accept=(
#         o_s in ["windows 10" , "windows 11"] and level=="Admin"
#     )
#     assert accept is not None
#-----------------------------------------------------------------------




