"""Verify the public reference archive, replay its 50 routes, and print a summary."""
from pathlib import Path
import hashlib
import json
import sys
import tempfile
import zipfile

sys.dont_write_bytecode = True
HOME = Path(__file__).resolve().parent
PACKAGE = HOME / "Kelen-Video-Handbook.zip"
DIGEST = "e1945c18f39f4e54a247fb902cf411358310a8de6a5ddee32068b69bcbb67441"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def main():
    check(hashlib.sha256(PACKAGE.read_bytes()).hexdigest() == DIGEST,
          "Archive differs from the public edition checked by this script.")
    with tempfile.TemporaryDirectory() as temp:
        with zipfile.ZipFile(PACKAGE) as package:
            check(package.testzip() is None, "Archive integrity check failed")
            file_count = len(package.namelist())
            package.extractall(temp)
        root = Path(temp) / "Kelen-Video-Handbook"
        sys.path.insert(0, str(root / "10_检索工具"))
        import predict_route as routes
        import session_route as sessions
        import semantic_route as semantics
        import visual_route as visuals
        visuals.validate_registry()
        semantics.registry()
        player = (root / "参考放映室.html").read_bytes()
        if (HOME / "index.html").is_file():
            check((HOME / "index.html").read_bytes() == player, "Player editions differ")
        keys = [key[3:] for key in routes.EXAMPLES] + list(routes.ANIM["charts"])
        check(len(set(keys)) == 50, "Unexpected number of studies")
        for key in keys:
            ctx = json.loads((root / "example.json").read_text(encoding="utf-8"))
            shot = ctx["shots"][0]
            shot.pop("motion_ids")
            if key.startswith("S"):
                shot.update(style_ids=[key], artifact="static")
            elif key.startswith("U"):
                shot.update(ui_ids=[key])
            elif key.startswith("M"):
                shot.update(motion_ids=[key])
            else:
                shot.update(motion_ids=["M13"], chart_ids=[key])
            result, state = sessions.make_plan(ctx, "public-check")
            packet, _ = sessions.read_layers(ctx, "public-check", state,
                                              result["snapshot_digest"], sessions.LAYER_KEYS)
            check(packet["pending_count"] == 0, "Unread content for " + key)
            rows = state["plan"]["asset_manifest"]
            row = next(x for x in rows if x.get("study_target") == "参考放映室.html#" + key)
            check(("sc." + key + "=").encode() in player, "Missing scene " + key)
            frame = (root / row["study_frame_path"]).read_bytes()
            check(hashlib.sha256(frame).hexdigest() == row["study_frame_sha256"], key)
            check(0 <= row["study_focus_frame"] < 96, "Frame out of range " + key)
        print(f"{file_count} files, {len(keys)} studies checked. No media rendered by this script.")


if __name__ == "__main__":
    main()

