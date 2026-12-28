# RoboJob Search: the details

Search LinkedIn, Indeed and Glassdoor together. The [free RoboJob app](https://github.com/fArGo1911/RoboJob-Installer/releases/latest) ranks jobs against the search criteria and shows CV evidence separately on Windows.

![RoboJob job source choices](screenshots/robojob-1.2.0/feature-04-sources-dark.png)

## The boards

- **LinkedIn:** public job pages with the full text. Jobs link to the LinkedIn advert, not the employer's.
- **Indeed:** the employer's own apply link. Salary only when the employer states it.
- **Glassdoor:** on by default; filter by employer rating, company size or quick apply.
- **EURES** (31 European countries) and **Arbetsförmedlingen** (Sweden): official job portals, with apply links and towns on nearly every advert.

## Every setting

Only a job title and a country are needed.

| Setting | What it does | Example |
|---|---|---|
| **What job are you looking for?** (`keywords`) | One search per line, results merged. | nurse |
| **Town or region** (`location`) | Empty = the whole country. | Stockholm |
| **Countries** (`countries`) | One or more. A board that does not cover one leaves it out and says so. | Sweden, Germany |
| **Job boards** (`sources`) | Which boards to search. | LinkedIn, Indeed |
| **Follow a company on LinkedIn** (`linkedinCompanies`) | LinkedIn only. A company's page address, number or name, one per line; you get its open jobs with the full advert. With no job words, only these companies are searched; with job words, the usual search is done as well. | Randstad |
| **Read known jobs** (`linkedinJobIds`) | LinkedIn only. Job IDs to read in full. Normal charges apply to unique jobs delivered. A run startup charge may still apply. | 4012345678 |
| **Skip known jobs** (`excludeLinkedInIds`) | LinkedIn only. Skip these IDs without a result charge. A run startup charge may still apply. | 4012345678 |
| **Date posted** (`datePosted`) | Only adverts from this period. | Last week |
| **Job type** (`jobTypes`) | Empty = every type; adverts with no type are kept. | Full-time |
| **Distance** (`radiusKm`) | Kilometres from the town. | 25 |
| **Remote jobs only** (`remoteOnly`) | Only adverts that say remote. | on |
| **Experience level** (`experienceLevels`) | LinkedIn only. | Senior |
| **Fewer than 10 applicants** (`under10Applicants`) | LinkedIn only. | on |
| **Employer rating at least** (`minRating`) | Glassdoor only. | 4 |
| **Quick apply only** (`easyApply`) | LinkedIn and Glassdoor. | on |
| **Company size** (`companySize`) | Glassdoor only. | 51 to 200 |
| **Maximum jobs** (`maxResults`) | The most unique jobs you get and pay for. | 100 |
| **Leave out titles with these words** (`excludeTitleWords`) | Dropped before you pay. | intern |
| **Leave out these employers** (`excludeCompanies`) | Dropped before you pay. | Example Staffing Ltd |
| **Must-have words** (`mustHaveWords`) | Absent from title and text: dropped, unpaid. | telecom |
| **Job title match** (`titleMatch`) | Best fits first; mismatches dropped, unpaid. | balanced |
| **Maximum jobs read per board** (`maxResultsPerSource`) | Read per board before duplicates go; balanced title match reads up to twice this. | 200 |

## What you get

One list, the same fields from every board:

```json
{
  "title": "Registered Nurse, Emergency",
  "company": "Mercy Valley Health",
  "location": "Austin, TX",
  "country": "US",
  "postedAt": "2026-11-28",
  "jobType": "Full-time",
  "url": "https://www.linkedin.com/jobs/view/...",
  "alsoFoundOn": ["indeed"]
}
```

Also `applyUrl`, `descriptionText`, `seniority`, `salaryMin`, `salaryMax`, `salaryText` and more. A field is `null` when the board does not give it; nothing is guessed. Every search saves a summary: each board's result and how many duplicates were removed.

**Duplicates:** two adverts are one job only when they come from different boards and the title, employer, country, town and the opening of the text all match.

Charges cover unique delivered vacancies and search startup. Apify’s platform costs are included. See the **Pricing** tab on Apify for current rates.

## Countries supported

The Apify input offers these configured country and territory choices. Actual vacancy availability and access can vary by source and location.

| Source | Choices |
|---|---:|
| LinkedIn | 250 |
| Indeed | 62 |
| Glassdoor | 20 |
| EURES | 31 European countries |
| JobTech | Sweden |

**Glassdoor on Apify** covers Argentina, Australia, Austria, Belgium, Brazil, Canada, France, Germany, Hong Kong, India, Ireland, Italy, Mexico, Netherlands, New Zealand, Singapore, Spain, Switzerland, United Kingdom and United States.

The RoboJob desktop app also includes standard sources and user-added sources. Settings → Search sources shows which are available for the countries in your search. Job-site availability, access and employer vacancies change over time.

## Limits

- LinkedIn's own filters are asked of LinkedIn, which has been changing which it honours: check the first results.
- Glassdoor salary estimates are labelled.
- A partly blocked search still finishes; the summary says which boards were blocked.
- It reads public job adverts only and never logs in to any site.

## For developers

Have a job search service of your own? See the [public developer guidance](DEVELOPERS.md) and use the [Connect your Actor form](https://github.com/fArGo1911/RoboJob-Installer/issues/new?template=connect-actor.yml).

## RoboJob, the app

![RoboJob search results and job evidence](screenshots/robojob-1.2.0/feature-01-scores-dark.png)

**RoboJob** is a private job search on your own Windows PC. You decide, and you do the sending.

- **Understand the match.** Review search reasons and CV evidence, save, put aside or reject, and undo.
- **Prepare CVs and cover letters** using your own experience. Keep several CVs, review the result and decide what to send.
- **Follow-ups:** application stages, interview dates, notes, reminders and progress statistics. Optional read-only email connections identify employer replies.
- **Add your own job search sites:** compatible employer career pages, feeds and trusted plugins, subject to availability and access.
- **Standard sources** work without the paid service. Connect your own Apify account for optional paid searches. Manual paid searches ask you to confirm an estimate. You can separately authorize scheduled paid searches within agreed limits.
- **Private.** Your CV and history are stored on your PC. If you choose cloud assistance, relevant CV excerpts are sent only with your explicit consent. RoboJob never logs in to LinkedIn as you and never applies for you.

![RoboJob CV preparation](screenshots/robojob-1.2.0/feature-02-cv-dark.png)

Titles: modified ESCO (European Commission) and O*NET 31.0 (USDOL/ETA, CC BY 4.0); towns: modified GeoNames (CC BY 4.0). No endorsement is implied.
