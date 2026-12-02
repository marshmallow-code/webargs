from webargs.testing import CommonTestCase


class TestPyramidParser(CommonTestCase):
    def create_app(self):
        from .apps.pyramid_app import create_app

        return create_app()

    def test_use_args_with_callable_view(self, testapp):
        assert testapp.get("/echo_callable?value=42").json == {"value": 42}

    def test_parse_matchdict(self, testapp):
        assert testapp.get("/echo_matchdict/42").json == {"mymatch": 42}

    # regression test for https://github.com/marshmallow-code/webargs/issues/1120
    def test_unknown_json_charset_returns_400(self, testapp):
        res = testapp.post(
            "/echo_json",
            b'{"name": "Steve"}',
            headers={"Content-Type": "application/json; charset=not-a-charset"},
            expect_errors=True,
        )
        assert res.status_code == 400
        assert res.json == {"json": ["Invalid JSON body."]}
