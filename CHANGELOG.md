# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
### Changed
### Removed

## [v0.2.4] - 2026-12-16

### Added
- LICENSE file (BSD-3-Clause) and SPDX headers
### Changed
- Replace the human_bytes helper taken from Stack Overflow with an own
  implementation
### Removed

## [v0.2.2] - 2023-07-28

### Changed

* Update example line to show `mirror_type`

## [v0.2.1]

### Changed

* Switch from GeoDNS to `_http._tcp.pkg.all` which also returns the local mirrors
* Update documentation

## [v0.2.0] - 2021-12-24

### Added

* Timeout switch
* Verbose switch
* `CHANGELOG.md` file

### Changed

* Switch from external cURL to pycurl
* Display human-readable formatting of bytes, using metric (powers of 1000) representation
* Display only one decimal for bytes representation
* Code refactoring
* Installation is using `entry_points` instead of `scripts`

### Removed

* Dependency to external cURL binary

## [v0.1.2] - 2020-12-09

### Added

* Add an option to display serializable output

## [v0.1.1] - 2020-11-29

### Added

* Initial version
