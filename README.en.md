[简体中文](README.md)　/　**English**　·　[Join our QQ group · 2157087385](#suggest-a-feature-on-qq)

**[Download the R14 Android preview (APK, 1.56 GB)](https://github.com/XuzheYang2Doc/FieldMind-Hub/releases/download/v2.0.0-r14-studio-preview/fieldmind-v2.0.0-r14-studio-preview-arm64.apk)** · [Installation and checksum](https://github.com/XuzheYang2Doc/FieldMind-Hub/releases/tag/v2.0.0-r14-studio-preview)

![FieldMind, from a spoken request to a tool others can use](guide-en.svg)

# FieldMind | An assistant for field trials

One hand holds the rice plant upright. The other holds the ruler. Who writes down 80 cm?

I'm a graduate student in smart agriculture. I've spent five rice seasons out in the sun. The question I dread most tends to come up hours later, back in the lab. “Did we miss that plot?”

In the field, a missing measurement might take a minute to check. Find the gap that evening while matching photos to a spreadsheet and it can cost another trip. Some growth stages won't wait for you to come back.

That's why I started FieldMind. **I want to save you even one minute in the field.**

FieldMind pairs an Android app with a workstation. The phone keeps plots, measurements and photos together. Back in the lab, the workstation can process images and analyse observations across visits. This repository is FieldMind Hub, where you can share a tool you've made or tell us what you wish someone would build.

[Android recording](#a-visit-to-plot-a1) · [Workstation demos](#make-a-tool-for-your-own-trial) · [What comes next](#what-id-like-to-build-next) · [Request a feature](https://github.com/XuzheYang2Doc/FieldMind-Hub/issues/new?title=%5BField%20request%5D%20)

> **First run**　Use an ARM64 phone running Android 8.0 or later with at least 6 GB of free space. Install the APK, create a demo task and try plots A1 to A12. Export your records before updating. This build has passed build and signature checks. An on-device upgrade test is pending.
>
> Field recording works on the phone alone. Image analysis, Hub installation and tool development require a paired workstation, currently in private preview. Browse [four community extensions](index-v2.json) here. We will open-source the relevant code after submitting the paper, regardless of the decision.

## A visit to plot A1

<a href="https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/phone.mp4"><img src="phone.gif" alt="Recording height and growth stage, then checking plot A1 on Android" width="235" align="right"></a>

Today's job is to measure plant height, record growth stage and photograph any diseased leaves along the way.

Before leaving, import your Excel plot map on the phone. Set height in centimetres and use the growth stages your group has agreed on. At A1, you can put the phone to work.

> “Set the plant height of A1 to eighty centimetres.”  
> “Set the growth stage of A1 to booting.”  
> “Show me the records for A1.”

Both values come back together. Ask for a photo of A1 and confirm the shot. The original image stays with that plot. You won't need to guess when you took it as you scroll through your camera roll.

The phone handles common recording commands, speech recognition and readback locally. You can keep collecting without a workstation connection and switch to typing when the wind picks up. Check progress at the end of the row while it's still easy to go back.

[Watch the 24-second clip](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/phone.mp4) · Earlier Android build on a Xiaomi 14. Demonstration plots and prerecorded commands with text submission. The clip is edited, sped up and muted.

<br clear="right">

## A few familiar field problems

### The labels were switched. What happens to the photos?

Two rows into a survey, you realise someone swapped the labels for A1 and A2. The photos and measurements belong where they were taken. You need to swap the identifiers. A map drawn with the plots in the wrong positions calls for a different correction. Each plot should move with its records.

The app handles these as two separate requests and shows the proposed change before you confirm. If you dictate a wrong value, you can undo the latest assistant edit. An intervening edit stops the undo from overwriting a newer observation.

### How much of this leaf is affected?

Send a selected image to the paired workstation. With the segmentation models configured, you can examine separate leaf and lesion masks, overlay them on the original and calculate the fraction of leaf pixels covered by lesions.

I'd look at the overlay first. Did the mask cut off the tip? Did it pick up part of the leaf behind it? A percentage fits neatly into a spreadsheet. Two months later, when someone asks where it came from, you'll want the picture.

### Both lines finished at 20% disease severity. Did they have the same season?

Here's a small example you can check by hand. Two lines were scored seven days apart.

| Line | Day 0 | Day 7 | Day 14 | Area under the disease progress curve |
| --- | ---: | ---: | ---: | ---: |
| A | 2% | 8% | 20% | 133 %·days |
| B | 2% | 14% | 20% | 175 %·days |

The last scores are identical. The middle visit shows that disease progressed earlier in B. The workstation calculates AUDPC using the actual intervals between visits. We ran these synthetic numbers through the current implementation. Remove the middle score and it reports an incomplete series, leaving the area blank.

### Every week somebody has to clean up the same notes

Your notes say “B03 reshoot the underside”, “A07 lodging”, then “B03 reshoot the underside” again. Before heading home you need a list of places to revisit. You could ask for this.

> Make a reshoot list. Read one note per line, keep lines marked “reshoot”, drop exact duplicates and keep the order I walked the plots.

Here, walking order means input order. Next week you might need to photograph both sides of a leaf. Ask the tool to group requests by plot and keep every distinct view. You can compare the new draft with the original.

## Make a tool for your own trial

| Turn field notes into a reshoot list | Flag unusual growth |
| --- | --- |
| [![Building a reshoot plugin](studio.gif)](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/studio.mp4) | [![Installing a growth alert Skill](field.gif)](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/field.mp4) |
| [Build a plugin · 22 seconds](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/studio.mp4) | [Install and test a Skill · 22 seconds](https://raw.githubusercontent.com/XuzheYang2Doc/FieldMind-Hub/main/field.mp4) |

Both clips show the R14 workstation preview with synthetic data and bilingual captions. Model and compute waits have been condensed.

If you have the preview, open the Hub and search for **生长突变预警**, the growth alert Skill. It sorts measurements by week within each line and compares successive valid heights. Growth from 80 to 100 cm triggers an alert. Growth from 80 to 96 cm is exactly 20% and doesn't. Watch the interval if a week is missing.

The other three tools check duplicate and missing height records, calculate mean and median panicle length, and organise inspection notes by plot. Installing them from the app or workstation requires no GitHub account.

A Skill can carry a field protocol, decisions and instructions for checking the result. A plugin can compute on tables, text or structured data. Choose a local model or approve a request to Qwen. Generated programs run on synthetic examples in a workstation container without network access. Try a few records with known answers before trusting the output.

Preview users can export a submission file for maintainer review. A public in-app submission service is still in preparation. Keep credentials, personal information and unpublished observations on your own devices.

## What I'd like to build next

**Catch omissions while you're still in the row.** Today you can check progress, look up a plot or run checks on a pasted table. I'd like the app to compare today's survey plan with what you've collected and mark missing photographs, empty fields and suspicious units on the map. If you're in row eight, start with row eight.

**Let a field crew split up for the afternoon.** One person measures height, another takes photos, a third scores disease. Let them work offline on separate phones and bring everything back to one map. When two people change the same value, show both observations so they can decide together.

**Make it easier to hand a trial to the next student.** I'd like a method to travel with its fields, examples, calculation rules and version history. Someone should be able to submit it in the app, get feedback and update it, and another lab should be able to adapt it in a few sentences.

Those are the problems on my list. The slowest part of your day might be something quite different.

## Suggest a feature on QQ

<a href="qq-group.png"><img src="qq-group.png" alt="FieldMind QQ group invitation, group ID 2157087385" width="210" align="right"></a>

Join the **FieldMind QQ group, 2157087385**. Scan the code with QQ or search for the group number. Click the image to open the full-size code.

No GitHub account or formal proposal needed. Tell us what happened in the field. A question like this is a good place to start.

> “We measure five plants per plot. Could the app warn me when I tap Next if I’ve recorded only four?”

Share your column headings, a few invented rows and the result you'd like to see. We'd be happy to build the feature with you and hear how it works on your next field visit.

If you've made a Skill or a plugin, bring it along and find someone to test it. Remove personal details, credentials and unpublished data before sharing screenshots or files.

<br clear="right">

## Come work with us

**Studying agriculture?** [Tell us what you need](https://github.com/XuzheYang2Doc/FieldMind-Hub/issues/new?title=%5BField%20request%5D%20). What crop do you work on? How do you score it? Which step takes too long? A couple of invented inputs and the output you want are enough. We'd be happy to help build it. No coding experience needed.

**Studying computer science?** If on-device speech, offline sync, image analysis or plugin security interests you, [let's talk](https://github.com/XuzheYang2Doc/FieldMind-Hub/issues/new?title=%5BCollaboration%5D%20). Our paper is in progress. We hope to welcome collaborators who contribute substantially to the research, development, validation and writing as co-authors. We'll discuss authorship together based on contributions and the venue's requirements.

The links above open GitHub Issues. You're equally welcome to join the conversation on QQ.

Here's hoping we all get to go home a little earlier next rice season.

[Catalog and verification](CATALOG.md)　/　[简体中文](README.md)
