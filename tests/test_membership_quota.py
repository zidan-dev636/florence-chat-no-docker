from concurrent.futures import ThreadPoolExecutor
from core.auth import AuthManager


def test_membership_quota(tmp_path):
    path = str(tmp_path / 'auth.json')
    mgr = AuthManager(path)
    assert mgr.setup('rootuser', 'password123')
    assert mgr.create_user('member', 'password123')
    assert mgr.membership_info('member')['message_limit'] == 50
    assert not mgr.set_membership('member', 'premium', 0, 'member')
    assert mgr.set_membership_defaults(2, 5, False, 'rootuser')
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda _: mgr.reserve_message_quota('member'), range(10)))
    assert sum(results) == 2
    mgr = AuthManager(path)
    assert not mgr.reserve_message_quota('member')
    assert mgr.set_membership('member', 'premium', 0, 'rootuser')
    assert mgr.reserve_message_quota('member')
    assert mgr.membership_info('member')['remaining'] is None
    assert mgr.set_membership_defaults(1, 4, True, 'rootuser')
    assert mgr.membership_info('member')['message_limit'] == 4
    assert mgr.reserve_message_quota('member')
    assert not mgr.reserve_message_quota('member')
    assert mgr.reserve_message_quota('rootuser')
