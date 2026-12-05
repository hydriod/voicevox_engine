"""coeirocore 名義の橋渡しパッケージ。

エンジン（voicevox_engine fork）は `coeirocore.coeiro_manager` /
`coeirocore.query_manager` を import する。実体は coeirocore_rs なので、
サブモジュールを sys.modules へ別名登録して転送する。
"""

import sys as _sys

import coeirocore_rs.coeiro_manager as _coeiro_manager
import coeirocore_rs.model as _model
import coeirocore_rs.query_manager as _query_manager

_sys.modules[__name__ + ".coeiro_manager"] = _coeiro_manager
_sys.modules[__name__ + ".query_manager"] = _query_manager
_sys.modules[__name__ + ".model"] = _model

coeiro_manager = _coeiro_manager
query_manager = _query_manager
model = _model

# pyopenjtalk の差し替え（coeiro-bridge/pyopenjtalk.py の shim）を先行して
# ロードしておく。実体は coeirocore_rs.openjtalk で、import された時点で
# sys.modules["pyopenjtalk"] へ shim が登録される。
# 本来の差し替え経路は PYTHONPATH 解決による pyopenjtalk.py であり、
# これは coeirocore 経由で読み込まれた場合の保険。
try:
    import pyopenjtalk as _pyopenjtalk_shim  # noqa: F401
except ImportError:
    pass
