def test_empty_input_directory_no_changes(env):
    env.run()

    assert env.input_files() == []
    assert env.coupons_files() == []
