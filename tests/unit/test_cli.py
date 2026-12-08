import json

from typer.testing import CliRunner

from agentops_hq.cli import app


def test_cli(tmp_path, request_data):
    runner = CliRunner()
    db = str(tmp_path / "demo.sqlite")

    def run(*args):
        res = runner.invoke(app, args)
        assert res.exit_code == 0, res.output
        return res.output

    run("demo", db, "--days", "2", "--agents", "2")
    run("tick", db, "1704300000")
    run("verify", db)
    assert "agent-000" in run("replay", db, "agent-000")
    assert json.loads(run("report", db))["agents"]
    out = tmp_path / "report.md"
    run("report", db, "--md", "--output", str(out))
    assert "Chain head" in out.read_text()
    assert runner.invoke(app, ["demo", db]).exit_code == 1
    req = tmp_path / "request.json"
    req.write_text(json.dumps(request_data | {"risk": "high"}))
    origin = run("onboard", db, str(req), "1704300000").strip()
    run("decide", db, "alpha", origin, "operator", "reviewed", "1704300001")
    assert (
        runner.invoke(
            app,
            [
                "credit",
                db,
                "alpha",
                "100",
                "1704300100",
                "operator",
                "credit",
                "1704300001",
            ],
        ).exit_code
        == 1
    )
    assert runner.invoke(app, ["report", db, "--output", db]).exit_code == 1
    assert runner.invoke(app, ["verify", str(tmp_path / "missing")]).exit_code != 0
