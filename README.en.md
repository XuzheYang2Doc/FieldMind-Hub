[简体中文](README.md)　·　**English**

![FieldMind workflow from describing a need to sharing a tested tool](guide-en.svg)

# FieldMind · For everyone still out in the field

I'm a graduate student in smart agriculture. I've spent five rice seasons working under the sun.

A minute feels short at a desk. At noon in a rice paddy, when you have to walk back along the bund, bend down to find the right plot and check a photo you might have missed, a minute can feel very long.

I built FieldMind with one small hope. **I want to save you even one minute in the field.**

A reminder about one missing photo before you pack up could save you a trip back tomorrow. Share that little tool and next season it might save someone else a trip, too.

[Watch the demos](#two-short-demos) · [Request a feature](https://github.com/XuzheYang2Doc/FieldMind-Hub/issues/new?title=%5BField%20request%5D%20) · [Join the project](https://github.com/XuzheYang2Doc/FieldMind-Hub/issues/new?title=%5BCollaboration%5D%20) · [Public catalog](index-v2.json)

## In the field on Android

<a href="https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/phone.mp4"><img src="phone.gif" alt="Recording and retrieving plot A1 on a Xiaomi 14" width="240" align="right"></a>

**Sometimes even a free hand is hard to come by.** Here are three things you can do on a phone before leaving the plot.

1. Record plant height for A1 as 80 cm.
2. Update the growth stage to booting.
3. Ask for the records for A1 and check both entries.

[Watch the portrait MP4 · 24 seconds](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/phone.mp4)

Recorded on a Xiaomi 14 with an earlier Android build, using demonstration plots and prerecorded commands with text submission. The clip is edited, sped up and muted. It shows field recording. See the workstation demos below for the newer community features.

<br clear="right">

## Two short demos

| Build a plugin in your own words | Install a Skill from the community |
| --- | --- |
| [![Create a reshoot checklist](studio.gif)](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/studio.mp4) | [![Install a growth alert](field.gif)](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/field.mp4) |
| [HD video · 22 seconds](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/studio.mp4) | [HD video · 22 seconds](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/field.mp4) |
| Pull reshoot requests from field notes, remove duplicates and keep the original order. | One line grew by 25%, another by exactly 20%. Which is flagged by a strict 20% cutoff? |

These captioned clips show the R14 workstation preview running on synthetic data. Waiting times are condensed. Click a preview to open or download the MP4.

## Four tools to try

| Search for | What it does | What to check |
| --- | --- | --- |
| 巡查记录归档 | Groups and deduplicates notes by plot. | Keyword matches also catch negations such as “no lodging”. |
| 生长突变预警 | Compares successive valid heights for each line, sorted by week. | Skipping missing weeks can lengthen the interval. |
| 株高质检 | Flags duplicates and missing values. | Check the plot, visit and replicate identifiers. |
| 穗长统计 | Computes mean and median panicle length. | Keep units consistent. Repeated rows count. |

If you have preview access, open FieldMind Hub on your phone or workstation, sync the catalog, try a sample, then confirm installation. No GitHub account is needed to install a tool. You can build tools for tables, text or structured data. The workstation requests permission before sending a development request to Qwen. Running generated programs requires Docker.

**The public release currently covers the catalog and demos.** The full client and platform source are still private. Online submissions are pending deployment. Preview users can export a file for maintainer review. Keep personal information, credentials and unpublished data out of public posts.

## Come work with us

**Studying agriculture?** You can contribute without writing code. Tell us what you did in the field, which step took too long and what you wanted to see at the end. Two or three invented rows are enough. We'd be happy to help build the tool with you.

**Studying computer science?** Help us keep records intact through an afternoon offline, spot a missing plot among thousands of photos, or make a shared plugin safer to run. Start with a question, a test case or a field trial.

Our paper is in progress. We welcome collaborators who want to shape the methods, build and evaluate the platform, and work on the manuscript. We hope to invite those who make substantial research contributions, participate in the paper and take responsibility for the work to join as co-authors. We will discuss authorship together based on contributions and the venue's requirements.

**We will open-source the relevant code after we submit the paper, regardless of the decision.**

The request and collaboration links currently use GitHub Issues, which requires a GitHub account. You can also ask a project member you know to pass along a request. Please use synthetic examples in public.

---

[Catalog and verification](CATALOG.md) · [简体中文](README.md)
