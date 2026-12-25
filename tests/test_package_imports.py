def test_main_package_imports():

    import aerospace_ml

    assert aerospace_ml is not None


def test_subpackages_import():

    import aerospace_ml.models
    import aerospace_ml.preprocessing
    import aerospace_ml.evaluation
    import aerospace_ml.visualisation

    assert aerospace_ml.models is not None
    assert aerospace_ml.preprocessing is not None
    assert aerospace_ml.evaluation is not None
    assert aerospace_ml.visualisation is not None