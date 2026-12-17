# 目录与验签 · Catalog verification

[简体中文](README.md)　·　[English](README.en.md)

- [index-v2.json](index-v2.json) 包含已审核的技能和插件、目录修订号、有效期、撤销清单和签名。[index.json](index.json) 保留给第一版工作站。
- [publisher.pub](publisher.pub) 是 Ed25519 签名公钥。请从可信工作站或维护者独立获取公钥并核对，不能只信任下载目录时附带的公钥。
- 维护者可将可信公钥放入环境变量 `FIELDMIND_HUB_PUBLIC_KEY`，在装有 cryptography 的 Python 环境运行 `python verify.py`。校验覆盖签名、条目摘要及有效期。
- 签名快照 7 天后失效，请维护者每天检查并重新签发。发现问题时请反馈工具名称、版本编号及虚构复现输入。签名不能证明科研结论准确。

The [current index](index-v2.json) carries reviewed releases, a revision number, expiration time, revocations and an Ed25519 signature. The [legacy index](index.json) supports older clients. Obtain the trusted publisher key independently, compare it with [publisher.pub](publisher.pub), set `FIELDMIND_HUB_PUBLIC_KEY`, then run `python verify.py` with cryptography installed. The script checks the signature, content hashes and expiry. Snapshots expire after seven days. Maintainers should check and renew them daily. A valid signature does not establish scientific accuracy. Report the tool name, version and a synthetic reproducer if you spot a problem.
