# Add your own job sources to RoboJob

RoboJob supports two extension routes. A local Python plugin adds job adverts from a site or feed you are authorized to read. A compatible Apify Actor is a separately hosted paid source. Both return adverts to RoboJob's normal search and ranking flow.

## Partner with RoboJob

Do you have a paid job-search Actor that you want RoboJob users to select in the app? [Get in touch](https://github.com/fArGo1911/RoboJob-Installer/issues/new?template=connect-actor.yml). We agree the integration, pricing and revenue share privately before I approve and publish a connector. Please include the Actor's input, output, countries, access conditions and cost. The form is public, so leave out private details and credentials. See [RoboJob Search on Apify](job-finder-search.md) for the existing paid-search integration. Commercial Actor partnerships require an agreement with me.

For a compatible new Actor, design its input to accept `query`, `location`, `country`, `postedWithinDays` and `maxItems`, and return one dataset item per advert using the required fields in [Returned adverts](#returned-adverts). Honor the requested country, date period and result limit. Supply a five-advert sample with full available advert text, stable identifiers and a description of its pricing. If your Actor uses different field names or search inputs, include the mapping in your proposal so its compatibility can be checked before users enable paid runs.

### What happens next

1. Send me your Actor's Store link, supported job sites and countries, pricing, input and output examples, and the limits of the service. Start with a synthetic sample.
2. We'll agree the commercial arrangement privately. Passing the technical checks is part of the approval process.
3. I'll provide the offline partner test kit, map your Actor to RoboJob's connector interface, check search quality and country coverage, and test the actual paid run with a small agreed limit. We'll check duplicate results, timeouts, cancellation and charging as well.
4. After approval, I'll publish the integration through RoboJob's paid search settings, with the price visible before users run it. You retain your own Actor and Store listing.
5. Let me know before changing the approved Actor build, pricing, input or output. We can test the updated version before making it available.

You can start by using the advert format below. The exact billing arrangement and integration route will be agreed before publication. Please use your own test account and synthetic adverts for development.

## Install a local plugin

RoboJob 1.2 supports this Python plugin interface. Plugins are optional and off by default. They are intended for trusted local job sources. Contact me before developing a commercial integration, including a paid Actor accessed through a plugin.

1. Open **Settings > Search sources**, switch to **Advanced**, and find **Your own sources (plugins)**.
2. Select **Open the folder** to open the current profile's plugin folder. Put one trusted `.py` file directly inside it. The application reads the file's metadata without executing it.
3. Return to RoboJob and revisit the page to list the plugin. Read its declared countries and safety warning. Select its switch and confirm **Switch it on** only if you trust the code.
4. Run a standard search for a role and place supported by the plugin. Its adverts join the normal results and go through RoboJob's matching and duplicate checks. The plugin panel shows the last outcome; open **Statistics** for a failed run's details.
5. To disable it, turn the switch off. Editing or replacing the file automatically requires fresh approval. Removing the plugin's file from the folder removes it from the list; your saved jobs are retained.

## Write your own plugin

Use one UTF-8 Python file, up to 1 MB. Give it a unique literal name and a literal list of two-letter country codes, and define the five-argument search function. For example:

```python
NAME = "My job board"
MARKETS = ["gb", "ie"]

def search(query, location, country, posted_within_days, max_items):
    # Read a source you are authorized to access, then return its adverts.
    return []
```

| Argument | Meaning |
| --- | --- |
| `query` | Search terms supplied by RoboJob, which may include title variations in the target market. |
| `location` | Requested place text. It can be empty, for example for a country-wide search. |
| `country` | Uppercase ISO two-letter country code such as `GB`, or an empty string when unresolved. Honor known countries in your `MARKETS` declaration. |
| `posted_within_days` | Requested posting age in days, or `None` when no limit is supplied. |
| `max_items` | Positive result limit. Return at most this many adverts; an empty search returns `[]`. |

Handle empty and unknown inputs without inventing a location or filtering criterion. Use the source's supported search parameters, timeouts and pagination. Avoid collecting candidate information or private recruiter contact details. Respect rate limits, access conditions and the source's terms. Never embed someone else's credentials in the plugin file.

### Returned adverts

Return a list of dictionaries. Each advert needs all eight required string fields:

| Field | Meaning |
| --- | --- |
| `title` | The job title as shown in the advert. |
| `hiringOrganization` | Employer or recruiting agency. |
| `jobLocation` | Location as stated by the source. |
| `url` | Public original advert URL, starting with `https://` or `http://`. |
| `description` | Full advert text when accessible. Use an empty string when unavailable, and keep the field present. |
| `datePosted` | Source posting date in ISO 8601 format, for example `2026-11-20`. Do not invent dates. |
| `identifier` | Stable, unique source advert identifier, used to identify duplicate jobs. |
| `source` | Name of the actual job site or feed. |

Optional fields, when supported by the source, include `applyUrl`, `addressCountry`, `inLanguage`, `employmentType`, `jobLocationType`, `baseSalary`, `validThrough`, `occupationalCategory` and `isAgency`. Use established [Schema.org JobPosting](https://schema.org/JobPosting) names; omit facts the source does not supply. `baseSalary` is an object containing the currency, the stated amount or range and its pay period. For remote adverts, `jobLocationType` can be `TELECOMMUTE`. RoboJob validates returned fields, removes invalid or duplicate identifiers, and reports what it kept. Each run has a 120-second default limit and caps of 500 adverts and 5 MB of results.

### Try the working example

[Download the example plugin](examples/example_plugin.py) and the [plugin checker](examples/check_plugin.py). The example returns two invented adverts without contacting any website. Its names, dates and addresses are demonstration data, not current job openings.

The checker uses the installed RoboJob application's actual plugin runner and advert validator. It runs one trusted plugin with invented search input, prints which hosts were reached and how many adverts passed, and does not enable the plugin or save job results. Use the installed Python and program folder shown in **Menu > About**. For the standard installation, open PowerShell in the folder containing the two downloaded files:

```powershell
$app = Join-Path $env:LOCALAPPDATA 'Programs\Job Finder\app'
# For a new graphical Setup.exe installation, use Programs\JobFinder\app instead.
& "$app\.venv\Scripts\python.exe" .\check_plugin.py --app $app .\example_plugin.py --country GB --days 60 --max-items 5
```

Expected output for the example is two accepted adverts, zero refused adverts, no hosts contacted and `RESULT: ok`. This checks the connector format and actual plugin execution. A successful format check does not establish that a real provider returns relevant, current or complete jobs; test those separately using a small search.

For a custom installation, set `$app` to its actual program folder. Authors can use the checker against their own trusted plugin and provide their own permitted source queries. The checker and example are for the documented RoboJob 1.2 interface.

## Plugin safety

A plugin is an ordinary Python program running with your Windows user's permissions. RoboJob starts it in a separate process, passes only the five search values, and omits the profile and credentials from the input. It checks the file hash at every activation and stops timed-out plugin processes. Connection hosts observed by the runner are logged.

This process isolation does not constitute a security sandbox. A plugin can read local files or use the network like other programs running with your permissions, and the host log cannot prevent every possible network action. Enable only code you trust. Do not run a downloaded plugin just to see what it does. Plugin authors should document the sources contacted, dependencies, limits, and any separate costs or access requirements.

## Licence and support

The licence shipped with the RoboJob application governs that release. The next distribution uses [PolyForm Strict License 1.0.0](../LICENSE) for first-party application code. Authors retain responsibility for the licence of their own independently written plugins and for respecting the job sources they access. For separate permission for commercial use, redistribution or modification of RoboJob itself, contact the developer. If reporting a plugin issue, share the plugin or a synthetic sample only when you have permission to publish it. Public issues must not contain credentials or personal data.

[Installation, downloads and privacy](INSTALLATION.md) · [Back to the main page](../README.md)
