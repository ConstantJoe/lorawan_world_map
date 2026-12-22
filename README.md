# lorawan_world_map

Data for an interactive map of LoRaWAN regions and regulations by country.

- `static/countries_data.json`: the values for each country. Separate multiple values with a comma, e.g. `"EU868, AS923-3"`. Use `TBD` if the value is not known. Areas on the map without an entry, such as military bases and reefs, show as "No data".
- `static/layers.json`: the fields to show, in order. A field with `values` is a map layer, and each value needs a colour. To use one colour for any value, give a single value of `*` with a `label`. `no_data_label` replaces the "No data" text for a layer. A field without `values` is only shown in the details for a country. `hover` lists extra fields to show when hovering over a country on that layer.
- `static/countries_simplified.geojson`: country borders from [Natural Earth](https://www.naturalearthdata.com/), simplified for use on a web page. `ADMIN` matches the names in `countries_data.json`. The full-detail borders (24 MB) are in the git history. To regenerate the simplified file from them:

```
git show b319956:static/countries.geojson > countries.geojson
npx mapshaper countries.geojson -simplify 6% keep-shapes -filter-fields ADMIN -o precision=0.001 static/countries_simplified.geojson
```

## Sources

- `lorawan_region`, `frequency_band` and `lora_alliance_certification`: Table 1 of [RP002-1.0.5 LoRaWAN Regional Parameters](https://resources.lora-alliance.org/technical-specifications/rp002-1-0-5-lorawan-regional-parameters) by the LoRa Alliance. EU433, CN779 and their frequency bands are left out, and so are the extra channel plans in the table's notes. Indian Ocean Territories uses the values for Christmas Island and the Cocos Islands. Cayman Islands, Kosovo, Northern Cyprus and Somaliland are not in the table, so they are `No` for certified devices.
- `iot_cybersecurity_regulations`: [Panorama of IoT Cyber Security Regulations across the World](https://github.com/cetome/panorama) by [cetome](https://cetome.com/panorama), version of 28 September 2026. Values are its short names (`shortname`) for each regulation, policy or law, whether mandatory or voluntary, with commas removed. US state laws have the state in brackets, and laws that are not in force are marked. Countries that are not listed are `TBD`. EU regulations are applied to all EU member states, Aland and Saint Martin.
- `hazloc_cert_required`: the main certification scheme for equipment used in explosive atmospheres. This is compiled from several sources, so check the local rules. `UL` and `C-UL` stand for a mark from any laboratory recognised in the USA (NRTL) or Canada (SCC). `IECEx` means that IECEx certificates are accepted, not that they are the only option. A country with its own mandatory scheme shows that scheme, even if IECEx reports can support an application. Countries without a clear source are `TBD`.
  - ATEX: [European Commission ATEX guidelines, January 2026](https://www.thuba.com/media/productdescriptions/ATEX-2014-34-EU-Guidelines-6th-Edition-January-2026.pdf)
  - Great Britain: [GOV.UK guidance](https://www.gov.uk/government/publications/equipment-and-protective-systems-intended-for-use-in-potentially-explosive-atmospheres-regulations-2016)
  - USA, Canada, China, India, Japan, Australia, New Zealand, Brazil, South Korea and the Eurasian Economic Union: [Ex Certification by Country](https://exknowledge.com/pages/ex-certification-schemes.html)
  - Israel, Singapore and South Africa: [Pepperl+Fuchs, Worldwide Explosion Protection Rules and Regulations](https://files.pepperl-fuchs.com/webcat/navi/productInfo/doct/tdoct7088__eng.pdf)
  - Saudi Arabia: [Bureau Veritas](https://verigates.bureauveritas.com/news/saleem-saudi-arabia-addition-new-products)
  - United Arab Emirates: [Intertek, ECAS-Ex](https://www.intertek.com/hazardous-locations/ecas/)
  - Taiwan: [World Compliance](https://worldcompliances.com/taiwan-ex.html)
  - Hong Kong: [EMSD Code of Practice, 2025](https://www.emsd.gov.hk/filemanager/en/content_443/COP_E_2025.pdf), section 15D (names IEC 60079, the standard behind IECEx)
  - Colombia: [RETIE, Resolution 40117 of 2024](https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_minminas_40117_2024.htm), section 3.28.6.4 (names IECEx "or similar" for mines)
  - Iran and Malaysia: [IECEx certification bodies](https://www.iecex.com/who-we-are/excbs/)
  - Qatar, Kuwait, Oman and Bahrain: [Ex Knowledge, standards by country](https://exknowledge.com/pages/standards.html)
  - Nigeria, Egypt and Indonesia: [ByteSnap, ATEX vs IECEx](https://www.bytesnap.com/news-blog/atex-vs-iecex/)
- `rf_testing_required` and `label_requirements`: [IB-Lenhardt type approval](https://ib-lenhardt.com/type-approval), December 2026. These are the "In-Country Testing" and "Product Label Required" fields on each country's page. Fields that a page leaves out are `TBD`. For EU member states, Aland and Saint Martin, missing fields come from the [EU page](https://ib-lenhardt.com/type-approval/eu-re-d).
