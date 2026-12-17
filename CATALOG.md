# 目录与验签 · Catalog verification

[简体中文](README.md)　·　[English](README.en.md)

- [index-v2.json](index-v2.json) 包含已审核的技能和插件、目录修订号、有效期、撤销清单和签名。[index.json](index.json) 保留给第一版工作站。
- [publisher.pub](publisher.pub) 是 Ed25519 签名公钥。请从可信工作站或维护者独立获取公钥并核对，不能只信任下载目录时附带的公钥。
- 维护者可将可信公钥放入环境变量 `FIELDMIND_HUB_PUBLIC_KEY`，在装有 cryptography 的 Python 环境运行 `python verify.py`，核对签名、条目摘要与撤销清单。
- 新目录只在内容变化时重新签名，没有固定到期日。首次同步后，运行中的新版工作站约每 6 小时检查一次撤销，新安装会先联网复查。离线期间已安装的扩展可继续使用，但可能错过撤销。旧版 index.json 已冻结，仍有原来的到期日，请升级工作站。
- 发现问题时请反馈工具名称、版本编号及虚构复现输入。签名不能证明科研结论准确。

The [current index](index-v2.json) carries reviewed releases, a revision number, revocations and an Ed25519 signature. It is signed on change and has no fixed expiry. After initial sync, running workstations check for revocations about every six hours and before a new community install. Offline installations can miss revocations. The [legacy index](index.json) is frozen and retains its original expiry. Please upgrade.

Obtain the trusted publisher key independently, compare it with [publisher.pub](publisher.pub), set `FIELDMIND_HUB_PUBLIC_KEY`, then run `python verify.py` with cryptography installed. A valid signature does not establish scientific accuracy. Report the tool name, version and a synthetic reproducer if you spot a problem.
