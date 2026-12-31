from conftest import create_coupon_name


def test_empty_input_directory_no_changes(env):
    env.run()

    assert env.input_files() == []
    assert env.coupons_files() == []


def test_empty_input_directory_not_empty_base_no_changes(env):
    entry_base = env.add_coupon_files([
        create_coupon_name(),
        create_coupon_name(),
        create_coupon_name(),
    ])

    env.run()

    assert env.input_files() == []
    assert env.coupons_files() == entry_base
