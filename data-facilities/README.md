# Marine Data Facility Catalog

This directory catalogs marine data facilities and discovery resources, including targets for future profiles. Existing profiles are linked in the tables below. Each profile should help people and agents understand the resource's scope, authoritative role, identifiers, access methods, limitations, and relationships to other facilities.

Create new profiles from the [facility page template](../templates/data-facility-profile-template.md).

## Editing the catalog

The canonical list is [catalog.json](catalog.json). Edit its records, then run `python3 scripts/catalog.py` from the repository root to regenerate the two tables below. Commit the JSON and generated README together. Text outside the marked table sections remains editable by hand.

A facility can have a catalog record before it has a profile. Use a stable `id` and set `profile_path` to `null` until a real profile exists. See [CONTRIBUTING.md](../CONTRIBUTING.md#editing-catalog-records) for fields, examples, and the automatic table-update pull request workflow. The [website instructions](../site/README.md) explain the searchable view and local preview.

## Profile status

- **Draft:** Incomplete or under active development.
- **Community-contributed:** Useful guidance that has not yet been reviewed by a representative of the described facility.
- **Facility-reviewed:** Reviewed by a named representative of the described facility on the date recorded in the profile.
- **Cluster-tested:** Tested against documented use cases by the ESIP Marine Data Cluster. This status is not a certification or blanket endorsement of the facility or its services.

A profile may be both facility-reviewed and cluster-tested. Status describes the profile and its review history, not the overall quality or maturity of the data facility.

## Marine Data Facilities

This is a working list of potential contributors and facilities to document. Inclusion does not imply participation, review, or endorsement.

Entries may represent a facility, a particular collection within a facility, or a distributed data system; descriptions identify the intended scope. Profile status refers to progress documenting the resource, not its operational availability. Link existing profiles in the Profile status column so that each facility appears once in this table.

GO-SHIP relationships noted below follow its [Data Directory](https://go-ship.org/DataDirect.html), checked on 2026-12-10. Being listed there identifies a data-specific access route; it does not by itself establish exclusive holdings or archival responsibility.

<!-- catalog:facility:start -->

| Facility | Official website | Description | Profile status |
|---|---|---|---|
| CCHDO — CLIVAR and Carbon Hydrographic Data Office | [CCHDO](<https://cchdo.ucsd.edu/>) | Public ship-based CTD and bottle hydrographic data, including repeat hydrography. Listed by GO-SHIP for CTD and bottle data. | [Draft profile](<cchdo.md>); reviewer and review cadence TBD |
| SAMOS — Shipboard Automated Meteorological and Oceanographic System | [SAMOS](<https://samos.coaps.fsu.edu/html/>) | Marine meteorological and near-surface oceanographic observations from research vessels and select voluntary observing ships. | Profile needed |
| NCEI — Ocean Carbon and Acidification Data System (OCADS) | [OCADS](<https://www.ncei.noaa.gov/products/ocean-carbon-acidification-data-system>) | Ocean carbon and acidification data. Listed by GO-SHIP for carbon data. | Profile needed |
| Joint Archive for Shipboard ADCP (JASADCP), University of Hawaiʻi | [CLIVAR collection](<http://ilikai.soest.hawaii.edu/sadcp/clivar.html>); [data inventory](<http://ilikai.soest.hawaii.edu/sadcp/main_inv.html>) | Shipboard acoustic Doppler current profiler observations. Listed by GO-SHIP for shipboard ADCP (S-ADCP) data. | Profile needed; access links to verify during drafting |
| University of Hawaiʻi Currents Group — lowered ADCP data | [LADCP data](<http://currents.soest.hawaii.edu/clivar/ladcp>) | Lowered acoustic Doppler current profiler observations. Listed by GO-SHIP for lowered ADCP (L-ADCP) data. | Profile needed; access links to verify during drafting |
| Research Vessel Surface Meteorology Data Center (RVSMDC), COAPS/FSU | [CLIVAR collection](<http://www.coaps.fsu.edu/RVSMDC/CLIVAR/>); [data access](<http://www.coaps.fsu.edu/RVSMDC/html/data.shtml>) | Research-vessel surface meteorological data. Listed by GO-SHIP for surface meteorology; coordinate profile scope with SAMOS at COAPS/FSU. | Profile needed; access links to verify during drafting |
| GOSUD — Global Ocean Surface Underway Data Project | [GOSUD](<http://www.gosud.org/>); [IODE resource description](<https://catalogue.odis.org/view/352>) | Surface underway ocean observations. Listed by GO-SHIP for underway data. | Profile needed; access links to verify during drafting |
| R2R — Rolling Deck to Repository | [R2R](<https://www.rvdata.us/>) | Manages research-vessel underway data, provides cruise documentation and quality assessments, and submits data to long-term archives. | Skill pilot completed; as reported to the Cluster; profile to add |
| NCEI — Marine Trackline Geophysical Data | [Collection and access tools](<https://www.ncei.noaa.gov/products/marine-trackline-geophysical-data>) | NCEI collection of cruise-based bathymetry, gravity, magnetics, and other marine geophysical observations. | Profile needed; scope is this collection within NCEI |
| OBIS-USA — Ocean Biodiversity Information System USA | [USGS overview](<https://www.usgs.gov/ocean-biodiversity-information-system-usa>); [data publishing service](<https://ipt-obis.gbif.us/>) | Integrates and publishes marine biological observations from U.S. waters or U.S.-funded research for the international OBIS network. | Profile needed |
| BCO-DMO — Biological and Chemical Oceanography Data Management Office | [BCO-DMO](<https://www.bco-dmo.org/>) | Curates and publishes oceanographic research data and supports contributors throughout the data life cycle. | Profile needed |
| EDI — Environmental Data Initiative | [EDI](<https://www.edirepository.org/>) | Archives and publishes ecological and environmental research data, including marine datasets and contributions from LTER sites. | Profile needed |
| SeaBASS — SeaWiFS Bio-optical Archive and Storage System | [SeaBASS](<https://seabass.gsfc.nasa.gov/>) | NASA archive of in situ oceanographic and atmospheric observations, including bio-optical measurements used in satellite validation. | Profile needed |
| MVCO — Martha's Vineyard Coastal Observatory | [MVCO](<https://mvco.whoi.edu/>); [historical data](<https://mvco.whoi.edu/data/data-history/>) | WHOI coastal observatory providing oceanographic and meteorological observations near Martha's Vineyard, Massachusetts. | Profile needed |
| BODC — British Oceanographic Data Centre | [BODC](<https://www.bodc.ac.uk/>) | UK marine data center providing oceanographic holdings, a cruise inventory, and vocabulary services. | Profile needed; describe related services within the profile |
| MGDS — Marine Geoscience Data System | [MGDS](<https://www.marine-geo.org/>); [scope and related systems](<https://www.marine-geo.org/about/overview.php>) | Marine geoscience data system with multiple research collections, including Antarctic and Southern Ocean data. | Profile needed; explain collection scope and relationships with R2R and USAP-DC |
| JAMSTEC — Japan Agency for Marine-Earth Science and Technology | [Databases and data services](<https://www.jamstec.go.jp/e/database/>) | Provides marine observations, samples, imagery, and other research resources through multiple systems, including the DARWIN cruise data and sample system. | Profile needed; provisional facility-wide scope, with DARWIN as an initial focus |
| JMA — Oceanographic and Marine Meteorological Observations | [Ocean observations and data](<https://www.data.jma.go.jp/kaiyou/db/vessel_obs/data-report/html/index_e.html>) | Japan Meteorological Agency research-vessel and buoy observations in the western North Pacific and seas adjacent to Japan. | Profile needed; scope is the ocean observation data service |
| PANGAEA — Data Publisher for Earth & Environmental Science | [PANGAEA](<https://www.pangaea.de/>) | Archives, publishes, and distributes georeferenced Earth and environmental research data, including marine data; hosted in Germany by AWI and MARUM. | Profile needed |
| U.S. IOOS — Integrated Ocean Observing System | [IOOS](<https://ioos.noaa.gov/>); [data access overview](<https://ioos.noaa.gov/data/access-ioos-data/>) | Distributed observing system whose data are provided through Data Assembly Centers, Regional Associations, and national access services. | Scope needed; identify specific facilities and services to profile |
| IOOS Regional Associations | [Regional Associations](<https://ioos.noaa.gov/about/regional-associations/>) | Regional observing networks and their data facilities serving U.S. coastal waters and the Great Lakes. | Profile needed; individual associations to identify |
| OOI — Ocean Observatories Initiative | [OOI](<https://oceanobservatories.org/>); [data access guide](<https://oceanobservatories.org/data-access/>) | Sustained ocean observations from instrumented arrays, including moorings, gliders, and cabled infrastructure; access options include Data Explorer, cruise data, and raw data. | Profile needed |
| Argo data system — DACs and GDACs | [Argo data system](<https://argo.ucsd.edu/organization/argo-data-system/>); [GDAC access](<https://argo.ucsd.edu/data/data-from-gdacs/>) | Distributed system for processing, quality control, and dissemination of profiling-float data through Data Assembly Centers and Global Data Assembly Centers. | Profile needed; provisional system-wide scope, with center roles to explain in the profile |
| U.S. Argo Data Assembly Center — NOAA AOML | [AOML Argo](<https://www.aoml.noaa.gov/argo/>) | Processes, quality-controls, and distributes U.S. Argo float data into the international Argo data system. | Profile needed |
| OceanSITES data system | [OceanSITES GDAC at NDBC](<https://dods.ndbc.noaa.gov/oceansites/>) | Data from an international network of sustained open-ocean time-series stations, distributed through Global Data Assembly Centers. | Profile needed; provisional system-wide scope, with center roles to explain in the profile |

<!-- catalog:facility:end -->

## Inventories, Catalogs, and Discovery Services

These resources help users discover data, cruises, or facilities and may index holdings across multiple data facilities without holding the data themselves. Descriptions should explain what each resource indexes and how it connects users to the underlying facilities. Inclusion does not imply participation, review, or endorsement.

Link existing profiles in the Profile status column as they are added.

<!-- catalog:discovery:start -->

| Resource | Official website | Description | Profile status |
|---|---|---|---|
| OBIS — Ocean Biodiversity Information System | [OBIS](<https://obis.org/>); [API](<https://api.obis.org/>) | Global marine biodiversity aggregation and discovery service providing access to observations from a network of nodes, including OBIS-USA. | Profile needed; distinguish the global service from individual nodes |
| ODIS Catalogue of Sources — IOC Ocean Data and Information System | [Catalogue](<https://catalogue.odis.org/>); [search](<https://catalogue.odis.org/search>); [search and API help](<https://catalogue.odis.org/help>) | Ocean-specific directory of data systems, catalogs, products, and other information resources. Records describe source type, themes, geographic scope, and available machine interfaces; verify current capabilities with the source itself. | Profile needed; focus on resource-type filtering, interpreting records, and distinguishing the Catalogue from broader ODIS services |
| re3data — Registry of Research Data Repositories | [re3data](<https://www.re3data.org/>); [about and search features](<https://www.re3data.org/about>); [official API](<https://www.re3data.org/api/doc/>) | Global registry for discovering data facilities across disciplines. Search and filter repository records, then verify relevant holdings and access methods with the facility itself. Provides structured metadata through an official API. | Profile needed; focus on narrowing searches and interpreting registry records |
| NOAA OneStop | [OneStop](<https://data.noaa.gov/onestop/>); [official overview](<https://www.ncei.noaa.gov/resources/metadata/usage>) | Searches NOAA's metadata catalog across disciplines and connects users to collections, granules, and their data access paths. | Profile needed |
| OAE Data Commons — OAE Data Search | [OAE Data Commons](<https://oaedata.org/>); [official overview](<https://www.carbontosea.org/2026/10/06/oae-data-commons/>); [OAE Data Protocol](<https://www.carbontosea.org/oae-data-protocol/1-0-0/>) | Registry of ocean alkalinity enhancement projects and datasets, with discovery and access-request workflows. The associated OAE Data Protocol describes data-management guidance rather than the registry itself. | Profile needed |
| NCEI Hypoxia Watch Map Viewer | [Product page, map, and tutorial](<https://www.ncei.noaa.gov/products/gulf-america-hypoxia-watch>) | Map-based discovery and download of bottom dissolved oxygen observations and hypoxia products from NOAA's summer groundfish surveys. A collection-specific access tool, rather than a separate archive. | Profile needed |
| IOOS National Data Portal | [Official access overview](<https://ioos.noaa.gov/data/access-ioos-data/>) | National discovery entry point for IOOS observations and products from distributed providers. | Profile needed; coordinate with IOOS facility scope |

<!-- catalog:discovery:end -->
