# Contributing

This catalogue is a set of structured records in `data/catalog/`. The README, the province pages and `site/catalog.json` are generated from them, so **never edit `README.md` or `docs/` by hand**.

## What belongs here

- **Public data from Canadian governments and public institutions**: federal, provincial, territorial, municipal and regional governments, Indigenous governments and organisations, Crown corporations, regulators and statistical agencies.
- **Portals, APIs, bulk downloads and high-value datasets.** For a single dataset, show it is widely used, for example by its download or view count on its own portal, or by being the authoritative source for its subject.
- **Not open, but public?** Still welcome. Use `licence: terms-of-use` or `restricted` and explain the conditions in `openness_note`. Indigenous data governed by OCAP® or similar principles must be labelled as such.

- **Help people find it.** If people would search for a source with words its name and description don't use, add them as `keywords`. For example, every live traffic camera source carries `keywords: [traffic cameras, caméras de circulation]`, so a search for "cameras" lists those sources first.

Out of scope: commercial data products, scraped mirrors, and copies of a dataset already listed at its original publisher. Add the copy's URL to the original's `also_listed_at` instead.

Geospatial records indexed by [GEO.ca](https://geo.ca/home/) usually share their ID with open.canada.ca. List them at open.canada.ca (with a `source` block) and add the GEO.ca record page, `https://app.geo.ca/en-ca/map-browser/record/<id>`, to `also_listed_at`. `scripts/harvest.py` measures coverage against GEO.ca's 100 most-viewed records.

## Adding an entry

1. Pick the file for the jurisdiction: `federal.yaml`, `on.yaml` (provincial), `on-municipal.yaml` (cities and regions), and so on.
2. Add a record. The smallest useful record for a dataset that lives in a CKAN, Socrata or OpenDataSoft catalogue:

   ```yaml
   - id: toronto-dinesafe            # lowercase slug, unique
     description: DineSafe food premises inspections with infractions and outcomes.   # one line, under 200 characters
     url: https://open.toronto.ca/dataset/dinesafe/
     type: dataset                   # portal | dataset | api | bulk
     jurisdiction: {level: municipal, region: 'ON', place: Toronto}
     subjects: [health_and_safety]   # Government of Canada subject codes, primary first (data/vocab/subjects.yaml)
     auth: none                      # none | free-key | account | application
     source: {platform: ckan, endpoint: https://ckan0.cf.opendata.inter.prod-toronto.ca/api/3/action, id: dinesafe}
   ```

   Then run `python scripts/enrich.py`. It reads the publisher's catalogue record and fills `name`, `name_fr`, `publisher`, `licence`, `formats`, `frequency` and `metadata_modified`.

   For sources without a catalogue record, such as APIs and statistics pages, write those fields yourself. Licence IDs are in `data/vocab/licences.yaml` and frequency codes in `data/vocab/frequencies.yaml`.

3. For a **portal**, add a `harvest` block so coverage can be measured from its API:

   ```yaml
   harvest: {platform: ckan, endpoint: https://data.ontario.ca/api/3/action, fq: "access_level:open"}
   ```

4. Run the checks:

   ```sh
   pip install -r requirements.txt
   python scripts/check_links.py   # writes `verified` on every entry
   python scripts/build.py         # validates, then regenerates README and docs
   ```

`build.py` fails if a record breaks the schema, uses an unknown code, lacks a `place` for a municipal entry, leaves a non-open licence unexplained, or duplicates another entry's URL.

## Writing descriptions

One line saying what the data *is* and what it is useful for, with the real unit of observation: "Building permits issued since 2017 with project value, type and address", not "Great dataset about buildings". No marketing words, and no restating the publisher's name.

## Pull requests

The `Validate pull request` workflow runs the schema checks and an independent lychee check of every URL you added or changed. Sites that refuse automated clients (HTTP 403/429) are accepted but flagged ⊘ in the README.
