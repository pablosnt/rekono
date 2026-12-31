# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Integration with ScanMalware to know if the websites of the identified hosts were seen serving phishing or malware (https://github.com/pablosnt/rekono/pull/433)

## [2.0.1] - 2026-12-06

### Changed

- Update link to the new Kali Linux package [rekono](https://www.kali.org/tools/rekono/) (https://github.com/pablosnt/rekono/issues/409)
- Replace the support email address linked in the UI footer by `support@rekono.dev` (https://github.com/pablosnt/rekono/issues/425)
- Upgrade `Python` version used by the Docker images to `3.14` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade required `Python` version to `3.11.5` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `Valkey` Docker image version to `9-trixie` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `nginx` Docker image version to `1.31-alpine-slim` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `pnpm` version to `12.21.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `django-filter` version to `26.2` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `django-rq` version to `4.2.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `django-taggit` version to `7.0.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `rq` version to `3.0.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `cryptography` version to `50.0.2` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `markdown` version to `3.11.4` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `psycopg` version to `3.3.9` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `pycryptodome` version to `4.6.0` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `pyotp` version to `2.12.2` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `pyyaml` version to `6.0.4` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `@nuxt/ui` version to `4.13.1` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `vue` version to `3.5.46` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `pinia` version to `4.1.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `@pinia/nuxt` version to `1.0.3` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `@tiptap/*` packages version to `3.35.0` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `@unovis/ts` and `@unovis/vue` version to `1.8.1` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `shiki` version to `4.6.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `react` and `react-dom` version to `19.3.1` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `react-email` version to `6.11.17` (https://github.com/pablosnt/rekono/pull/424)

### Fixed

- Pin Rekono logo loaded on email templates to the current latest `main` commit (https://github.com/pablosnt/rekono/issues/408)
- Update icon for DefectDojo integration (https://github.com/pablosnt/rekono/issues/412)
- Deduplicate vulnerabilities by CVE, or by name and description when there is no CVE, only within the same technology or port (https://github.com/pablosnt/rekono/issues/413)
- Deduplicate exploits by Exploit-DB ID, or by reference when there is no Exploit-DB ID, only within the same vulnerability or technology (https://github.com/pablosnt/rekono/issues/413)
- Keep the order of the paths and CVEs reported by JoomScan and ssh-audit, so the same results always produce the same findings (https://github.com/pablosnt/rekono/issues/413)
- Prevent failures on GitHub advisories without CVSS or EPSS data (https://github.com/pablosnt/rekono/issues/423)
- Require name and secret in the authentication form when the authentication type isn't `None` (https://github.com/pablosnt/rekono/issues/422)
- Stop the loading state of the submit button when the creation of a project or a target port fails (https://github.com/pablosnt/rekono/issues/422)
- Validate the whole path value in the UI, and not only its beginning (https://github.com/pablosnt/rekono/issues/422)
- Allow `blob:` images in the Content Security Policy, used by the file preview of the wordlist upload (https://github.com/pablosnt/rekono/issues/422)
- Prevent uncaught errors on logout and on the session refresh when the authentication tokens aren't valid anymore (https://github.com/pablosnt/rekono/issues/422)
- Show the current year in the copyright footer of the PDF reports (https://github.com/pablosnt/rekono/issues/422)
- Update icons for JoomScan tool and NVD NIST integration (https://github.com/pablosnt/rekono/issues/422)

### Security

- Upgrade `certifi` version to `2026.11.20` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `Django` version to `5.2.20` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `djangorestframework` version to `3.18.3` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `gunicorn` version to `27.0.1` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `pyjwt` version to `2.15.1` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `tornado` version to `6.6.1` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `xhtml2pdf` version to `0.2.29` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `anyio` version to `4.16.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `pillow` version to `13.0.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `pypdf` version to `7.2.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `soupsieve` version to `4.1.1` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `svglib` version to `2.5.0` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `urllib3` version to `2.8.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `nuxt` version to `4.7.0` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `@nuxt/nitro-server` version to `4.7.0` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `@nuxt/schema` version to `4.7.0` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `@nuxt/vite-builder` version to `4.7.0` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `@vue/server-renderer` version to `3.5.46` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `@tiptap/core` version to `3.35.0` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `brace-expansion` version to `5.1.0` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `cross-spawn` version to `7.1.2` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `devalue` version to `6.0.4` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `engine.io` version to `6.6.13` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `esbuild` version to `0.28.2` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `fast-uri` version to `3.1.9` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `glob` version to `14.0.6` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `js-yaml` version to `5.5.0` (https://github.com/pablosnt/rekono/pull/420)
- Upgrade `maplibre-gl` version to `6.19.0` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `minimatch` version to `11.0.10` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `node-forge` version to `1.4.4` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `postcss-selector-parser` version to `7.2.1` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `serialize-javascript` version to `7.1.4` (https://github.com/pablosnt/rekono/pull/417)
- Upgrade `seroval` version to `1.8.2` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `tar` version to `8.0.2` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `terser` version to `5.51.4` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `undici` version to `8.13.1` (https://github.com/pablosnt/rekono/pull/424)
- Upgrade `vite` version to `8.4.0` (https://github.com/pablosnt/rekono/pull/424)


## [2.0.0] - 2026-08-22

### Added

- Brand new user interface, rebuilt from scratch with `Nuxt` (https://github.com/pablosnt/rekono/issues/298)
- Optimization and restructuring of the backend from scratch, to make it simpler, faster and safer (https://github.com/pablosnt/rekono/issues/222)
- Triage of the findings as true positive, false positive or won't fix, with a comment to explain the decision (https://github.com/pablosnt/rekono/issues/283)
- Mark findings as fixed manually or automatically when the executions that used to detect them stop reporting them (https://github.com/pablosnt/rekono/issues/284)
- Generation of reports in PDF, JSON or XML with the findings matching the user's criteria (https://github.com/pablosnt/rekono/issues/273)
- Customization of the HTML template used to generate the PDF reports (https://github.com/pablosnt/rekono/issues/273)
- Alerting system that notifies each alert's subscribers when a finding matches the alert's criteria (https://github.com/pablosnt/rekono/issues/301)
- Pentesting notes linkable to the rest of Rekono entities with a rich text editor that supports code blocks, tables, task lists and images (https://github.com/pablosnt/rekono/issues/267)
- Integration with VirusTotal to get the reputation, the malicious analysis and the WHOIS information of the identified hosts (https://github.com/pablosnt/rekono/issues/354)
- Integration with HackTricks to link the identified assets with related wiki resources (https://github.com/pablosnt/rekono/issues/271)
- Integration with CVE Crowd to identify which detected CVEs are trending on social media (https://github.com/pablosnt/rekono/issues/301)
- Enrichment of the vulnerabilities with the CVSS score and vector, the EPSS score and percentile, the CWEs and the remediation of their CVE (https://github.com/pablosnt/rekono/issues/369)
- Integration with EPSS FIRST to enrich the vulnerabilities with the EPSS score and percentile of their CVE (https://github.com/pablosnt/rekono/issues/369)
- Integration with VulnCheck NVD++ to enrich the vulnerabilities with the data of their CVE (https://github.com/pablosnt/rekono/issues/369)
- Integration with GitHub Security Advisories to enrich the vulnerabilities with the data of their CVE (https://github.com/pablosnt/rekono/issues/369)
- Integration with Open Source Vulnerabilities to enrich the vulnerabilities with the data of their CVE (https://github.com/pablosnt/rekono/issues/369)
- Integration with EU Vulnerability Database to enrich the vulnerabilities with the data of their CVE (https://github.com/pablosnt/rekono/issues/369)
- Selection of the CVE provider based on the quality of the information provided (https://github.com/pablosnt/rekono/issues/369)
- New monitor job that keeps the vulnerabilities with CVE up to date and cleans the stale executions (https://github.com/pablosnt/rekono/issues/222)
- Support for NVD NIST API keys, which increase the rate limits and speed up the enrichment of the vulnerabilities (https://github.com/pablosnt/rekono/issues/325)
- Defect-Dojo imports can reimport the scans and close the findings that are not detected anymore (https://github.com/pablosnt/rekono/issues/363)
- Get the domain and the geolocation of every host discovered (https://github.com/pablosnt/rekono/issues/337)
- Customization of the HTTP headers sent by the tools, for the whole instance, for one user or for one target (https://github.com/pablosnt/rekono/issues/297)
- Customization of the proxies used during executions, configurable for HTTP, HTTPS, FTP and all the protocols (https://github.com/pablosnt/rekono/pull/265)
- Path in the target ports to limit the scope of the executions (https://github.com/pablosnt/rekono/issues/222)
- Download of the original reports generated by the tools (https://github.com/pablosnt/rekono/pull/264)
- Visualization of the commands executed by each execution (https://github.com/pablosnt/rekono/pull/380)
- Detection of the hacking tools installed in the system and their versions (https://github.com/pablosnt/rekono/pull/357)
- Finding pages with the finding metadata, its exposure window and its related findings (https://github.com/pablosnt/rekono/issues/298)
- Metrics pages with more KPIs and stats (https://github.com/pablosnt/rekono/issues/298)
- Creation of findings from user-provided data, like targets, target ports or input technologies, in order to keep the relationships between findings consistent (https://github.com/pablosnt/rekono/issues/340)
- Light and dark themes (https://github.com/pablosnt/rekono/issues/298)
- Users can change their email address (https://github.com/pablosnt/rekono/pull/299)
- Administrators can check the status and the stats of the queues (https://github.com/pablosnt/rekono/pull/266)
- Administrators can enable and disable integrations (https://github.com/pablosnt/rekono/issues/269)
- Follow the redirections when calculating the URLs to be scanned, so the tools are executed against the final location (https://github.com/pablosnt/rekono/pull/380)
- New default wordlists for CMS, APIs, GraphQL and specific services (https://github.com/pablosnt/rekono/issues/371)
- Official Docker images published in Docker Hub for `linux/amd64` and `linux/arm64` (https://github.com/pablosnt/rekono/issues/345)

### Changed

- Upgrade `PostgreSQL` version from `14` to `18`, migrating the data of Rekono 1.x automatically in Docker deployments (https://github.com/pablosnt/rekono/issues/386)
- Upgrade required `Python` version to `3.11` (https://github.com/pablosnt/rekono/issues/222)
- The SMTP configuration is stored in the database, so it is removed from the configuration file and from the `RKN_EMAIL_*` environment variables (https://github.com/pablosnt/rekono/issues/222)
- Replace `Redis` by `Valkey` (https://github.com/pablosnt/rekono/issues/373)
- Upgrade required `Dirsearch` version to `0.5.0` (https://github.com/pablosnt/rekono/issues/393)
- Run `EmailHarvester` from its source code, instead of the outdated Kali Linux package (https://github.com/pablosnt/rekono/pull/380)
- New logo and favicon (https://github.com/pablosnt/rekono/issues/298)
- New email templates based on `react-email` for the notifications sent through SMTP (https://github.com/pablosnt/rekono/issues/375)
- Send emails using new threads instead of the `emails-queue` Redis queue (https://github.com/pablosnt/rekono/issues/222)
- Input technologies and vulnerabilities are provided when a scan is created, instead of being saved in the target (https://github.com/pablosnt/rekono/issues/323)
- The `address` field of the hosts is renamed to `ip` (https://github.com/pablosnt/rekono/issues/222)
- Replace the `/api/system/` endpoint by `/api/settings/` and one endpoint for each integration (https://github.com/pablosnt/rekono/issues/269)
- Tool arguments are defined per configuration, so only the inputs that each configuration really needs are requested (https://github.com/pablosnt/rekono/issues/360)
- Backend and frontend Docker images are based on distroless images, so they are smaller and ship less software than the Rekono 1.x ones (https://github.com/pablosnt/rekono/issues/345)
- TLS certificates of the Docker deployment are kept in a volume, instead of the `docker/nginx/tls` directory (https://github.com/pablosnt/rekono/issues/345)
- Executions store the Defect-Dojo test that they create, instead of just knowing that they were imported (https://github.com/pablosnt/rekono/issues/363)
- The Telegram bot creates the authentication of a target port within the `/newport` command (https://github.com/pablosnt/rekono/issues/222)
- The Telegram bot asks for the wordlists, technologies and vulnerabilities that each scan needs (https://github.com/pablosnt/rekono/issues/323)
- The Telegram bot asks for the target port to be scanned (https://github.com/pablosnt/rekono/pull/380)
- The Telegram notifications link to the scans in the user interface (https://github.com/pablosnt/rekono/pull/380)
- Default processes updated with the new tool configurations (https://github.com/pablosnt/rekono/issues/360)
- Rename the `tasks-queue`, `executions-queue` and `findings-queue` queues to `tasks`, `executions` and `findings` (https://github.com/pablosnt/rekono/issues/277)
- Use `uv` to manage the backend dependencies and to run the Rekono commands (https://github.com/pablosnt/rekono/issues/342)
- Use `pnpm` to manage the frontend dependencies (https://github.com/pablosnt/rekono/issues/298)
- Upgrade `Django` version to `5.2.17` (https://github.com/pablosnt/rekono/issues/222)
- Upgrade `djangorestframework` version to `3.18.0` (https://github.com/pablosnt/rekono/issues/222)
- Upgrade `djangorestframework-simplejwt` version to `5.5.1` (https://github.com/pablosnt/rekono/issues/222)
- Upgrade `django-filter` version to `26.1` (https://github.com/pablosnt/rekono/issues/222)
- Upgrade `django-rq` version to `4.1.1` (https://github.com/pablosnt/rekono/issues/222)
- Upgrade `django-taggit` version to `6.1.0` (https://github.com/pablosnt/rekono/issues/222)
- Upgrade `drf-spectacular` version to `0.30.0` (https://github.com/pablosnt/rekono/issues/222)
- Upgrade `rq` version to `2.10.0` (https://github.com/pablosnt/rekono/issues/222)
- Upgrade `python-telegram-bot` version to `22.8` (https://github.com/pablosnt/rekono/issues/222)
- Upgrade `requests` version to `2.34.2` (https://github.com/pablosnt/rekono/pull/389)
- Upgrade `pycryptodome` version to `3.23.0` (https://github.com/pablosnt/rekono/pull/389)
- Upgrade `pyjwt` version to `2.13.0` (https://github.com/pablosnt/rekono/pull/389)
- Upgrade `pyyaml` version to `6.0.3` (https://github.com/pablosnt/rekono/pull/389)
- Upgrade `tornado` version to `6.5.8` (https://github.com/pablosnt/rekono/pull/389)
- Upgrade `python-magic` version to `0.4.27` (https://github.com/pablosnt/rekono/issues/222)
- Replace `psycopg2` by `psycopg` version `3.3.4` (https://github.com/pablosnt/rekono/pull/389)
- Replace `Vue` 2 by `Vue` 3 and `Nuxt` 4 (https://github.com/pablosnt/rekono/issues/298)
- Replace `BootstrapVue` by `Nuxt UI` (https://github.com/pablosnt/rekono/issues/298)
- Replace `Chart.js` by `Unovis` to draw the charts (https://github.com/pablosnt/rekono/issues/298)

### Deprecated

- Automatic migration of data from Rekono 1.x to 2.x will be removed in the short term (https://github.com/pablosnt/rekono/issues/386)
- Tool configurations that don't work anymore are marked as deprecated, so they can't be used in new scans but the old executions keep their history (https://github.com/pablosnt/rekono/issues/360)

### Removed

- Remove Rekono Desktop, both the `Electron` applications and the Debian package, so Rekono is deployed with Docker or from source (https://github.com/pablosnt/rekono/pull/385)
- Remove support for Rekono deployments under a specific web path with `rootpath`, since the NGINX configuration, frontend and backend URLs are enough (https://github.com/pablosnt/rekono/pull/299)
- Remove deprecated settings (https://github.com/pablosnt/rekono/issues/222)
- Remove tasks status, because the status of a scan comes from its executions (https://github.com/pablosnt/rekono/issues/222)
- Remove `scheduled_in` from the scans, as it is covered by `scheduled_at` (https://github.com/pablosnt/rekono/issues/304)
- Remove findings fields `first_seen`, `last_seen`, `detected_by` and `is_active` that are replaced by their executions, triage and fixed status (https://github.com/pablosnt/rekono/issues/283)
- Remove the `enable` and `disable` operations over the findings, replaced by the triage and the fixed status (https://github.com/pablosnt/rekono/issues/283)
- Remove steps priority (https://github.com/pablosnt/rekono/issues/222)
- Remove the `/newauth`, `/newtechnology` and `/newvulnerability` commands from the Telegram bot, since these values are requested when they are needed (https://github.com/pablosnt/rekono/issues/323)
- Remove support for the `EmailFinder` tool, since it has been archived by its author (https://github.com/pablosnt/rekono/pull/380)
- Remove the `Endpoints list for Dirsearch`, `WebLogic` and `WebSphere` default wordlists, whose files are not provided anymore (https://github.com/pablosnt/rekono/issues/386)

### Fixed

- Verify and fix all the tool parsers to support the latest report formats, keeping the support for the previous ones (https://github.com/pablosnt/rekono/issues/339)
- Fix the tool commands, and improve the output that the executions generate (https://github.com/pablosnt/rekono/pull/351)
- Fix `Schedule` and `Repeat` sections of the scan form (https://github.com/pablosnt/rekono/issues/219)
- Fix the creation of multiple engagements in Defect-Dojo to import scans from the same target (https://github.com/pablosnt/rekono/issues/222)
- Fix the Defect-Dojo scan types used for each tool, so the findings are imported as expected (https://github.com/pablosnt/rekono/issues/363)
- Remove the duplicated API field used to sort the data (https://github.com/pablosnt/rekono/issues/222)

### Security

- User sessions are kept in `HttpOnly` cookies instead of the browser storage, and refreshed silently (https://github.com/pablosnt/rekono/pull/365)
- Multi-Factor Authentication (MFA) via authenticator apps or email (https://github.com/pablosnt/rekono/issues/303)
- Administrators decide what can be scanned and what can't, with a denylist of targets, patterns and IP networks (https://github.com/pablosnt/rekono/issues/222)
- Management of multiple personal API tokens with expiration dates (https://github.com/pablosnt/rekono/issues/222)
- New configuration property to enable the encryption of sensitive data like Defect-Dojo API keys, Telegram tokens or authentication credentials when stored in the database (https://github.com/pablosnt/rekono/issues/222)
- New management commands to create, rotate and remove the encryption key (https://github.com/pablosnt/rekono/issues/222)
- Credentials and internal details are masked or removed from the execution commands, outputs and reports (https://github.com/pablosnt/rekono/issues/288)
- Close user sessions and unlink the Telegram bot when the user's password changes (https://github.com/pablosnt/rekono/issues/222)
- New endpoints to manage Content Security Policy reports sent via the `report-to` and `report-uri` directives (https://github.com/pablosnt/rekono/pull/362)
- Docker images run with unprivileged users and without new privileges (https://github.com/pablosnt/rekono/issues/345)


## [1.6.7] - 2025-04-21

### Fixed

- Upgrade `psycopg2` version to `2.9.10` (https://github.com/pablosnt/rekono/issues/330)


## [1.6.6] - 2024-04-25

### Fixed

- Incompatibility issue between data from PostgreSQL 16.x and PostgreSQL 15.x in Rekono Desktop (https://github.com/pablosnt/rekono/issues/310)


## [1.6.5] - 2024-03-29

### Fixed

- Upgrade NVD NIST API version to 2.0 after [decommissioning of version 1.0](https://nvd.nist.gov/general/news/api-20-announcements) (https://github.com/pablosnt/rekono/issues/287)

### Security

- Upgrade `Django` version to `3.2.25` (https://github.com/pablosnt/rekono/issues/286)
- Upgrade `pycryptodome` version to `3.19.1` (https://github.com/pablosnt/rekono/issues/286)
- Upgrade `axios` version to `0.28.0` (https://github.com/pablosnt/rekono/issues/286)


## [1.6.4] - 2023-11-07

### Security

- Upgrade `Django` version to `3.2.23` (https://github.com/pablosnt/rekono/issues/252)


## [1.6.3] - 2023-07-25

### Fixed

- Upgrade `pyyaml` version to `6.0.1` (https://github.com/pablosnt/rekono/issues/240)


## [1.6.2] - 2023-07-08

### Security

- Upgrade `Django` version to `3.2.20` (https://github.com/pablosnt/rekono/issues/233)


## [1.6.1] - 2023-05-31

### Security

- Upgrade `requests` version to `2.31.0` (https://github.com/pablosnt/rekono/issues/224)
- Pin `tornado` version to `6.3.2` (https://github.com/pablosnt/rekono/issues/223)


## [1.6.0] - 2023-05-07

### Added

- Link to Rekono Bot in profile page when it is configured (https://github.com/pablosnt/rekono/issues/198)
- New standalone desktop app that can be installed using a DEB package (https://github.com/pablosnt/rekono/issues/203)

### Fixed

- Allow some special characters in authentication username values (https://github.com/pablosnt/rekono/issues/192)
- Allow some special characters in authentication credential values (https://github.com/pablosnt/rekono/issues/194)
- Fix warnings showed when access API documentation (https://github.com/pablosnt/rekono/issues/201)
- Increase Redis queues timeout to prevent failures in large tasks (https://github.com/pablosnt/rekono/issues/206)

### Security

- Remove `X-XSS-Protection` header as it could introduce other vulnerabilities (https://github.com/pablosnt/rekono/issues/195)
- Upgrade `Django` version to `3.2.19` (https://github.com/pablosnt/rekono/issues/209)


## [1.5.1] - 2023-03-10

### Fixed

- Error during `executions-worker` build in Docker (https://github.com/pablosnt/rekono/issues/184)
- Error during database migration in Docker (https://github.com/pablosnt/rekono/issues/183)


## [1.5.0] - 2023-03-08

### Added

- New Rekono Desktop applications for Linux, MacOS and Windows (https://github.com/pablosnt/rekono/pull/131)
- Support for Rekono deployments under specific web path via configuration (https://github.com/pablosnt/rekono/issues/161)
- Support for TLS customization in Docker environments (https://github.com/pablosnt/rekono/issues/156)

### Fixed

- Unexpected error during Metasploit execution due to bad quote management (https://github.com/pablosnt/rekono/issues/172)
- Allow SMTP configuration in Docker environments via configuration file (https://github.com/pablosnt/rekono/issues/158)
- Change wordlists endpoint from `/api/resources/wordlists/` to `/api/wordlists/` (https://github.com/pablosnt/rekono/issues/151)
- Increase logos quality and improve user experience in login page for some browsers (https://github.com/pablosnt/rekono/issues/133)

### Security

- Upgrade `node` Docker image version to `19.6.1-alpine` (https://github.com/pablosnt/rekono/issues/163)
- Fix some low risk issues reported by `Semgrep` (https://github.com/pablosnt/rekono/issues/140)


## [1.4.3] - 2023-02-23

### Fixed

- Replace `kalilinux/kali-rolling` by `kalilinux/kali-last-release` as base Docker image (https://github.com/pablosnt/rekono/issues/167)


## [1.4.2] - 2023-02-16

### Fixed

- Prevent overriding of user data with default data after execute `migrate` command (https://github.com/pablosnt/rekono/issues/149)


## [1.4.1] - 2023-02-15

### Fixed

- Upgrade `node-ipc` to version `9.2.6` to fix incompatibilities with `Node 19` (https://github.com/pablosnt/rekono/issues/138)
- Upgrade `psycopg2` to version `2.9.5` to fix incompatibilities with `Python 3.11` (https://github.com/pablosnt/rekono/issues/142)

### Security

- Upgrade `Django` to version `3.2.18` (https://github.com/pablosnt/rekono/issues/143)


## [1.4.0] - 2023-01-11

### Added

- Support for authenticated scans using different authentication types (https://github.com/pablosnt/rekono/pull/95)
- Replace `TargetTechnology` and `TargetVulnerability` entities by `InputTechnology` and `InputVulnerability` entities (https://github.com/pablosnt/rekono/pull/97)
- New popup for the management of target details: target ports, authentication, input technologies and vulnerabilities (https://github.com/pablosnt/rekono/pull/97)
- Support for `Nuclei` tool (https://github.com/pablosnt/rekono/pull/100)
- Support for `Spring4Shell Scan` tool (https://github.com/pablosnt/rekono/pull/102)
- Support for `Gobuster` tool (https://github.com/pablosnt/rekono/pull/106)
- New default wordlists (https://github.com/pablosnt/rekono/pull/109)
- Save default wordlists `size` after database migration (https://github.com/pablosnt/rekono/pull/109)
- Save the reason of skipped executions in `output_plain` field (https://github.com/pablosnt/rekono/pull/121)

### Changed

- Remove `TargetEndpoint` entity because they are useless for all tools (https://github.com/pablosnt/rekono/pull/92)
- Optimize API handlers to reduce duplicated code (https://github.com/pablosnt/rekono/pull/96)
- Remove password wordlists because they are useless for all tools (https://github.com/pablosnt/rekono/pull/101)
- Replace `cisagov/log4j-scanner` tool by `fullhunt/log4j-scan` (https://github.com/pablosnt/rekono/pull/103)
- Move `stage` parameter from `Tool` entity to `Configuration` to allow configurations of the same tool to belong to different stages (https://github.com/pablosnt/rekono/pull/108)
- Improve favourities filters on web interface (https://github.com/pablosnt/rekono/pull/110)
- Upgrade `requests` to version `2.28.1` (https://github.com/pablosnt/rekono/pull/114)

### Fixed

- Deploy Telegram bot automatically after configuring the Telegram token (https://github.com/pablosnt/rekono/pull/93)
- Allow the creation of tasks without specific wordlist from the Telegram bot (https://github.com/pablosnt/rekono/pull/98)
- Only apply input parameters for tool executions (https://github.com/pablosnt/rekono/pull/99)
- Filter host inputs by distinct address type to prevent errors in tool configurations (https://github.com/pablosnt/rekono/pull/107)
- Fix icon size and resolution to improve user experience on web interface (https://github.com/pablosnt/rekono/pull/111)
- Configure `CMSeeK` to don't ask user about anything (https://github.com/pablosnt/rekono/pull/115)
- Fix usage of specific environment variables for tool executions (https://github.com/pablosnt/rekono/pull/119) 

### Security

- Validate target addresses to prevent scannings of the internal Rekono infrastructure (https://github.com/pablosnt/rekono/pull/94)
- Upgrade `setuptools` to version `65.6.3` (https://github.com/pablosnt/rekono/pull/105)


## [1.3.0] - 2022-11-19

### Added

- Popup to manage the target ports details (https://github.com/pablosnt/rekono/pull/87)
- Improve user experience while the findings are obtained via API Rest (https://github.com/pablosnt/rekono/pull/88)

### Security

- Upgrade `node` Docker image version to `19.0.1-alpine` (https://github.com/pablosnt/rekono/pull/85)
- Upgrade `djangorestframework-simplejwt` version to `5.2.2` (https://github.com/pablosnt/rekono/pull/84)


## [1.2.0] - 2022-11-01

### Added

- `Settings` page to configure Defect-Dojo, Telegram and security properties (https://github.com/pablosnt/rekono/pull/71)

### Fixed

- Docker environment deployment using privileged users (https://github.com/pablosnt/rekono/pull/71)
- Optimize the frontend build in Docker environment (https://github.com/pablosnt/rekono/pull/72) 

### Security

- Use `sessionStorage` to store access and refresh tokens in the frontend (https://github.com/pablosnt/rekono/pull/74)
- Upgrade `node` Docker image version to `18.9.1-alpine` (https://github.com/pablosnt/rekono/pull/72)


## [1.1.0] - 2022-10-16

### Added

- Create multiple targets at the same time (https://github.com/pablosnt/rekono/pull/49)
- Execute tasks against multiple targets at the same time (https://github.com/pablosnt/rekono/pull/55)
- Show executions duration in task page (https://github.com/pablosnt/rekono/pull/54)

### Fixed

- Show Defect-Dojo fields only when it is configured (https://github.com/pablosnt/rekono/pull/53)

### Changed

- Upgrade `axios` version to `0.27.2` (https://github.com/pablosnt/rekono/pull/62)
- Upgrade `vue-router` version to `3.6.5` (https://github.com/pablosnt/rekono/pull/61)
- Upgrade `core-js` version to `3.25.2` (https://github.com/pablosnt/rekono/pull/60)
- Upgrade `vue` version to `2.7.10` (https://github.com/pablosnt/rekono/pull/59)
- Upgrade `sass` version to `1.55.0` (https://github.com/pablosnt/rekono/pull/58)

### Security

- Upgrade `Django` version to `3.2.16` (https://github.com/pablosnt/rekono/pull/50)


## [1.0.1] - 2022-09-20

### Fixed

- Retry requests to Defect-Dojo API after unexpected errors (https://github.com/pablosnt/rekono/pull/39)
- Retry requests to NVD NIST API to avoid blocks by the API rate limit and after unexpected errors (https://github.com/pablosnt/rekono/pull/39)
- Save unique exploits based on its `reference` instead of `edb_id` (https://github.com/pablosnt/rekono/pull/30)
- Prevent unexpected errors parsing malformed Sslscan reports (https://github.com/pablosnt/rekono/pull/27)

### Changed

- Optimize calculation of executions from previous findings to make process executions faster (https://github.com/pablosnt/rekono/pull/27)
- Allow parentheses in text values like names and descriptions (https://github.com/pablosnt/rekono/pull/29)

### Security

- Upgrade `nginx` Docker image version to `1.22-alpine` (https://github.com/pablosnt/rekono/pull/25/files)
- Upgrade `node` Docker image version to `18.6.0-alpine` (https://github.com/pablosnt/rekono/pull/25/files)
- Upgrade `python-libnmap` version to `0.7.3` (https://github.com/pablosnt/rekono/pull/31)


## [1.0.0] - 2022-08-19

### Added

- Execution of `hacking tools`
- Execution of `pentesting processes` combining different hacking tools automatically
- Execution of `scheduled tasks`
- Search of projects and processes by `tags`
- `Like` features for tools, processes and wordlists
- `Defect-Dojo integration` to import findings from Rekono
- `User notifications` by email and Telegram
- Management of `Projects`, `Targets`, `Wordlist` and `Users`
- Execution of tools and processes from `Telegram Bot`
- Initial `web UI`
