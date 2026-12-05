"""pyopenjtalk 名義の shim モジュール。

エンジン（voicevox_engine fork）は `import pyopenjtalk` で
extract_fullcontext / create_user_dict / set_user_dict / unset_user_dict を
使う。実体は coeirocore_rs.openjtalk（openjtalk-rs の PyO3 公開）なので、
このモジュールが pyopenjtalk の名前で実体を転送する。

このファイルを coeiro-bridge 直下に置くのは import 順序対策である。
エンジン起動時は coeirocore の import より先に pyopenjtalk が import される
ため、coeirocore/__init__.py での sys.modules 登録だけでは差し替えが
間に合わない。PYTHONPATH に coeiro-bridge が含まれる構成では、
`import pyopenjtalk` は sys.path 解決でこのファイルを（site-packages の
本物より先に）拾うため、順序に依存せず差し替えが成立する。

カバー範囲はエンジンが実際に使う4関数のみ。g2p と tts は openjtalk-rs に
無いため、呼ぶと NotImplementedError を出す明示的な stub を置く
（どちらも合成の実行経路では使われない。g2p は test_user_dict.py、
tts は dev/core/mock.py の import のみ）。
"""

import coeirocore_rs.openjtalk as _openjtalk

extract_fullcontext = _openjtalk.extract_fullcontext
create_user_dict = _openjtalk.create_user_dict
set_user_dict = _openjtalk.set_user_dict
unset_user_dict = _openjtalk.unset_user_dict


def g2p(*args, **kwargs):
    raise NotImplementedError(
        "g2p は coeirocore_rs.openjtalk では提供されていません"
    )


def tts(*args, **kwargs):
    raise NotImplementedError(
        "tts は coeirocore_rs.openjtalk では提供されていません"
    )
