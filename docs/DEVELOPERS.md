# For developers

## Connect your Actor

Do you have an Apify Actor that finds jobs? [Ask to have it included in RoboJob](https://github.com/fArGo1911/RoboJob-Installer/issues/new?template=connect-actor.yml). Include its documented input, output, countries, access conditions and cost. The form is public, so leave out private details and credentials.

## Add a job site using a plugin

RoboJob 1.2.0 can search using a Python plugin stored in the `plugins/` folder of your profile. Add it from Settings → Search sources in Advanced mode. The Python file needs:

- **`NAME`.** A literal text name, unique among your installed plugins.
- **`MARKETS`.** A literal list of two-letter country codes the plugin searches.
- **`search(query, location, country, posted_within_days, max_items)`.** Returns a list of adverts, respecting the supplied countries, date filter and result limit.

Each advert is a dictionary containing `title`, `hiringOrganization`, `jobLocation`, `url`, `description`, `datePosted`, `identifier` and `source`. Provide full advert text when accessible; leave `description` empty if unavailable. Keep each identifier unique, supply the original public advert URL and use an ISO date. Optional fields include application URL, country, language, employment type, pay and closing date when supplied by the source.

Plugins start off and run only after the person explicitly enables the current file. RoboJob asks again if the file changes. Use trusted code and respect the source's terms and access conditions. Plugins execute Python with the permissions of the Windows user.

## Use the paid search from code

The RoboJob Search Actor is available through the Apify API using its published input. See [RoboJob Search on Apify](job-finder-search.md).

## Licence

RoboJob is under the [PolyForm Noncommercial License 1.0.0](../LICENSE).

[Back to the main page](../README.md)
