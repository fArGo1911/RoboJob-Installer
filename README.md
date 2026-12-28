# RoboJob for Windows

Find relevant jobs, understand why they fit, prepare your CV and cover letter, and keep track of your applications. This is the official public download and support page for RoboJob.

**[Download RoboJob for Windows (latest published release)](https://github.com/fArGo1911/RoboJob-Installer/releases/latest)**

Free app · Windows 10 or 11 · Your CV stays on your PC · Optional paid search and AI

## What's new / Changelog

**1.2.1 — upcoming update (draft, 28 December 2026).** I'm preparing the compiled Windows package, clearer installation guidance and fixes for manual job captures and optional paid searches. These changes remain subject to the final release checks. [Read the draft 1.2.1 release notes](docs/RELEASE-NOTES-1.2.1.md).

**RoboJob 1.2.0** — Job Finder became RoboJob, with a clearer search and application journey, improved multilingual matching, broader source choices and a simpler setup. Existing CVs, searches and application history are kept through an update.

**1.2.0 remains the published version.** The [release page](https://github.com/fArGo1911/RoboJob-Installer/releases/latest) lists the installers that you can download today.

[Full Windows release notes and version history](https://github.com/fArGo1911/RoboJob-Installer/releases)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/hero-dark.png">
  <img alt="RoboJob dashboard" src="docs/screenshots/robojob-1.2.0/hero-light.png" width="880">
</picture>

## Why I built RoboJob

I'm a solo developer based in Stockholm, and I'm currently looking for a job myself. I tried a number of job-search tools and couldn't find one that worked the way I wanted. I wanted a single place to search different websites, sort through jobs and keep track of my applications. So I started building RoboJob.

My ambition is to make it useful for anyone looking for work, wherever they live and whatever their profession. Whether you're looking for your first job, changing careers or looking for a different level of responsibility, I want RoboJob to help you find opportunities that suit you.

RoboJob has become genuinely useful in my own search. This is the first project I've made publicly available, and I hope it helps other people too. I'm still improving it as I use it, and I welcome your feedback.

## What RoboJob does

- **Find more jobs.** Search national job sites, employer career pages and other standard sources. Add paid LinkedIn, Indeed and Glassdoor via [RoboJob Search on Apify](https://apify.com/fargo/job-finder-search) when you choose. Source and country coverage varies.
- **Search across languages.** Match roles across supported languages and read available translations.
- **Understand the match.** See which jobs best match your search, why they match and what your CV shows.
- **Prepare and apply.** Tailor your CV and cover letter from your own experience and keep control of what you send.
- **Track your progress.** Manage applications, interviews and reminders, with optional read-only email assistance. Email presets include Gmail, iCloud Mail, Yahoo Mail, Fastmail and Zoho Mail, plus compatible IMAP accounts.
- **Choose your AI.** Search and tracking work without generative AI. Use local AI through Ollama or LM Studio, or choose Claude, OpenAI, Gemini, Grok, Mistral, OpenRouter or a compatible custom service using your own account.
- **Keep control of your data.** Your CV is stored on your own PC, alongside your history and settings. If you choose cloud assistance, relevant CV excerpts are sent only with your explicit consent. You choose paid and cloud actions.

- **Make room for other developers.** You can add trusted local Python plugins for your own job sources. If you have a paid job-search Actor and want to offer it through RoboJob, [contact me first](https://github.com/fArGo1911/RoboJob-Installer/issues/new?template=connect-actor.yml) to discuss a partnership.

## Search quality

I test RoboJob's matching across professions, countries and languages. These results come from a fixed sample of **440 job advert and search combinations across 19 countries**, using previously saved adverts and a local job-title matching model. I use this sample again to check how well suitable jobs are retained and whether irrelevant jobs rise to the top.

| Measure | 1.2.0 — 27 Dec 2026, title-only (50fcf8ed) | 1.2.0 — 28 Dec 2026, strict matching (19d4115b) |
| --- | ---: | ---: |
| Suitable jobs kept, including extra results to review | 83.3% (150/180) | 81.7% (147/180) |
| Jobs rated Good or better that were suitable | 93.9% | 94.8% |
| Suitable jobs among the first 20 regular results | 80.5% (128/159) | 81.17% (125/154) |
| Suitable jobs among the first 20 including extra results, earlier measurement | 65.8% | — |
| Unrelated roles rated Good or better | 1.3% (2/156) | 1.3% (2/156) |
| Wrong-country jobs shown in this sample | 0% | 0% |
| Results rated below Good (needing extra review) | 56.6% | 56.4% |

The earlier measurement used job titles without a CV. The strict matching check also compares matching with and without a CV. Both ran offline with saved adverts and no generative AI or paid searches. The two procedures differ, so each column describes its own snapshot. The newer measurement was performed on the protected 1.2.0 development build before its final release checks.

The strict targets of keeping at least 95% of suitable jobs, reaching 85% relevance among the first 20 regular results and having zero unrelated roles rated Good were missed. The newer check also recorded 0 wrong-country results in 24 separate location tests and 0 suitable jobs lost in its no-CV comparison. Live availability, speed, the number of jobs a site can find, and how well the app matches your own CV are assessed separately. I continue to work on those as well.

## Get started

1. Download the ZIP attached to the [latest published Windows release](https://github.com/fArGo1911/RoboJob-Installer/releases/latest). The published 1.2.0 file is `RoboJob-1.2.0.zip`. The planned 1.2.1 file will be `RoboJob-1.2.1.zip` after publication.
2. Extract the ZIP and run `Install.bat`. The installer shows what it needs and creates a RoboJob shortcut.
3. Open RoboJob from your desktop or Start menu. Add your CV if you wish.
4. Choose a role, place and country, then start your first standard search. You can connect paid search or AI later.

[Installation, downloads and privacy](docs/INSTALLATION.md) · [All features](docs/FEATURES.md) · [Countries and job sites](docs/COUNTRIES.md) · [For developers](docs/DEVELOPERS.md) · [RoboJob Search on Apify](https://apify.com/fargo/job-finder-search)

## A look at RoboJob

### Find more jobs in one search

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/feature-04-sources-dark.png">
  <img alt="Job boards, employer career pages and optional paid sites in one search" src="docs/screenshots/robojob-1.2.0/feature-04-sources-light.png" width="880">
</picture>

### Search across languages

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/feature-07-language-dark.png">
  <img alt="Search across supported languages" src="docs/screenshots/robojob-1.2.0/feature-07-language-light.png" width="773">
</picture>

### Understand why a job fits

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/feature-01-scores-dark.png">
  <img alt="See match scores and clear reasons" src="docs/screenshots/robojob-1.2.0/feature-01-scores-light.png" width="880">
</picture>

### From search to application to follow-up

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/feature-03-followup-dark.png">
  <img alt="Track applications, interviews and reminders" src="docs/screenshots/robojob-1.2.0/feature-03-followup-light.png" width="880">
</picture>

### Tailor your CV using your own experience

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/feature-02-cv-dark.png">
  <img alt="Prepare a tailored CV using your own experience" src="docs/screenshots/robojob-1.2.0/feature-02-cv-light.png" width="560">
</picture>

### Your choice of AI

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/feature-05-ai-dark.png">
  <img alt="Choose local AI, cloud AI or no AI" src="docs/screenshots/robojob-1.2.0/feature-05-ai-light.png" width="880">
</picture>

### Free search, with optional paid sites

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/feature-09-paid-dark.png">
  <img alt="Choose paid sites and confirm cost" src="docs/screenshots/robojob-1.2.0/feature-09-paid-light.png" width="260">
</picture>

### Private by design

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/feature-06-private-dark.png">
  <img alt="Control your personal data and backups" src="docs/screenshots/robojob-1.2.0/feature-06-private-light.png" width="880">
</picture>

### Extend RoboJob with plugins

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/robojob-1.2.0/feature-08-plugins-dark.png">
  <img alt="Configure trusted source plugins" src="docs/screenshots/robojob-1.2.0/feature-08-plugins-light.png" width="880">
</picture>

Screenshots show the app with example jobs and personal details. The Swedish translation is an illustrative example.

## Feedback and updates

Open **Menu → About → Check for updates** in RoboJob to see whether a newer version is available. You can also download the [latest installer](https://github.com/fArGo1911/RoboJob-Installer/releases/latest).

[Open an issue](https://github.com/fArGo1911/RoboJob-Installer/issues) with your question or suggestion. Issues are public; leave out private details and credentials.

RoboJob is free for personal and other permitted noncommercial use. See the [licence](LICENSE) and the terms supplied with your downloaded release. If you want to use RoboJob commercially, redistribute it or modify the application, please contact me. Paid searches and cloud AI use your own service accounts, with your choice of when to spend money. Manual paid searches ask you to confirm an estimate. You can separately authorize scheduled paid searches within agreed limits. For commercial use of the RoboJob Search Actor, contact the developer.
