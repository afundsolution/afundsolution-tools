import afundsolution_tools


def test_package_has_version():
    assert isinstance(afundsolution_tools.__version__, str)
    assert afundsolution_tools.__version__
