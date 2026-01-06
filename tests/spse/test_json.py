from spse.json import *

def test_load_json(mocker):
    fake_data = b'{"foo": "bar"}'
    mocker.patch("urllib.request.urlopen", mocker.mock_open(read_data=fake_data))

    x = load_json("http://example.com")
    assert x == {"foo": "bar"}
    