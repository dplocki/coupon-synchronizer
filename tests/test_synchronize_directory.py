from conftest import AppEnvironment, create_coupon_name, generate_random_string


def test_single_file_synchronize(env: AppEnvironment):
    coupon_name = generate_random_string()

    entry_base = env.add_coupon_files([
        create_coupon_name(name=coupon_name, value=200),
    ])

    given_input = env.add_input_files([
        create_coupon_name(name=coupon_name, value=150),
    ])

    env.run()

    assert env.input_files() == []
    assert env.coupons_files() != entry_base
    assert env.coupons_files() == given_input
