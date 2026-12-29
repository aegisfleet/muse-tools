"""x_thread の syndication 署名計算の固定ベクトルテスト（オフライン）。

期待値は JavaScript（Node）で react-tweet PR #229 の getSignature / getToken を
そのまま実行して得たもの。Python移植がJSの数値変換の癖まで一致していることを固定する。
"""

import importlib.util
import unittest
from pathlib import Path

HELPER = (
    Path(__file__).resolve().parent.parent
    / "connectors"
    / "custom.x_thread"
    / "bin"
    / "x_thread.py"
)

spec = importlib.util.spec_from_file_location("x_thread", HELPER)
x_thread = importlib.util.module_from_spec(spec)
spec.loader.exec_module(x_thread)

VECTORS = {
    "2135307103975973044": (
        "56c9jloxhy",
        {
            "isvl8t": "2qnr6d8txove",
            "x1ivzu": "22c8mxh421v8",
            "3yu84k": "5wdi82nvbc2b",
            "apfd5g": "jpz2898qpevq",
            "dj5on3": "50l68davq3av",
            "ekr62s": "cst038ybb7ib",
        },
    ),
    "2135985035035771005": (
        "56ee7s6ozj4",
        {
            "pkx21e": "o4tzg480ie5p",
            "fykidg": "2xsh8dx0nbz5",
            "nh3d8u": "8a8g8vy7nydd",
            "mhti40": "ecwzgc8rgq1n",
            "742a9o": "i8f825okovj5",
        },
    ),
    "2082663972772479395": (
        "51qvquz4mdz",
        {
            "pyq6w5": "l489jzjbkh2l",
            "l76xqi": "608rps4rjo7f",
            "4cfi18": "2t6l87vrhscv",
            "smikly": "133s867sx1hy",
            "o9f1en": "2d9d2k8dzq3q",
            "qgbi1s": "1ua8o83lwcsj",
            "qczb9i": "1l58qr66mj9m",
            "li7e8o": "iask48sp29z6",
        },
    ),
    "20": (
        "6dq1a2xwd93",
        {
            "ze8mfk": "k88uky2gg23",
            "j1ghe1": "l489jzjbkh2l",
            "pyx60j": "68a70akmheav",
            "cs3zr6": "p84s16ahxl7f",
            "fakayn": "21k8d1xsh8oz",
            "04bfdv": "268jflo5t1gs",
            "vntql1": "2f8yq440qrk8",
        },
    ),
}


class SignatureTest(unittest.TestCase):
    def test_token_and_signature_match_js(self):
        for post_id, (token, signature) in VECTORS.items():
            with self.subTest(post_id=post_id):
                self.assertEqual(x_thread._syndication_token(post_id), token)
                self.assertEqual(x_thread._syndication_signature(post_id), signature)

    def test_status_target(self):
        self.assertEqual(
            x_thread.status_target("https://x.com/someone/status/2135985035035771005?s=20"),
            ("someone", "2135985035035771005"),
        )
        self.assertEqual(x_thread.status_target("20"), (None, "20"))
        self.assertEqual(x_thread.status_target("12345678901234567890123456"), None)
        self.assertEqual(x_thread.status_target("not a url"), None)


if __name__ == "__main__":
    unittest.main()
