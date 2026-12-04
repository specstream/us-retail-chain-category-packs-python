# US retail chain category packs, Python lookup

5,000 US store locations of 96 rival chains in seven categories buyers work together: dollar and discount stores, auto repair and oil change shops, coffee chains, fast food restaurants, pharmacies, grocery stores and self storage facilities. The rows cover all 50 states, Washington DC and Puerto Rico and 2,783 cities. Each row gives the chain, street address, city, state and ZIP code, the chain's Wikidata ID, how many US locations the chain has and how many it has in that state, and the link to the location's own page on the chain's store locator.

Suppliers, landlords, franchise developers and field sales teams use it to see which rival chains share a city, where one chain leads, and which towns a rival holds while a chain has none.

## Run it

Python 3.9 or newer, standard library only:

```
git clone https://github.com/specstream/us-retail-chain-category-packs-python
cd us-retail-chain-category-packs-python
python3 chain_territory.py categories
python3 chain_territory.py density --state TX --category Coffee
python3 chain_territory.py gaps --chain "Dollar General" --rival "Dollar Tree" --state GA
python3 chain_territory.py zip 303
python3 chain_territory.py chain Valvoline --state OH
```

`density` counts locations by city in one state, with how many chains share each city and which one leads. `gaps` lists the cities where the rival has a location and the chain has none in the file. `zip` lists every location whose ZIP code starts with the digits given. `chain` lists one chain's locations.

The data file is `data/us_multi_chain_retail_auto_qsr_locations_2026.csv`; the same file is on [Hugging Face](https://huggingface.co/datasets/SpecStreamAI/us-multi-chain-retail-auto-qsr-locations-2026) and [Kaggle](https://www.kaggle.com/datasets/specstream/us-multi-chain-retail-auto-qsr-locations-2026).

## Files

| File | Rows | Format |
|:---|:---|:---|
| `data/us_multi_chain_retail_auto_qsr_locations_2026.csv` | 5,000 | UTF 8 CSV with a header row |

## Columns

| Column | What it holds |
|:---|:---|
| `chain` | Chain name as its locator gives it |
| `category` | One of the seven category packs |
| `address` | Street address |
| `city` | City |
| `state` | Two letter state code |
| `zip` | Five digit ZIP code |
| `chain_wikidata_id` | The chain's Wikidata item |
| `chain_us_locations` | The chain's US locations in the full read |
| `chain_locations_in_state` | The chain's locations in this row's state in the full read |
| `store_locator_url` | The location's page on the chain's own store locator |
| `read_date` | The date the locations were read |

## Categories

| Category | Rows in this file | Chains | US locations in the full packs |
|:---|:---|:---|:---|
| Auto repair and oil change | 715 | 19 | 16,058 |
| Coffee | 714 | 10 | 31,600 |
| Dollar and discount | 715 | 5 | 39,600 |
| Fast food | 714 | 27 | 95,932 |
| Grocery | 714 | 14 | 9,900 |
| Pharmacy | 714 | 12 | 14,716 |
| Self storage | 714 | 9 | 11,227 |

## Chains with the most rows

| Chain | Rows |
|:---|:---|
| Walgreens | 382 |
| Starbucks | 364 |
| Dollar General | 352 |
| Extra Space Storage | 282 |
| Walmart | 258 |
| Dunkin' | 238 |
| Public Storage | 213 |
| Aldi | 199 |
| Dollar Tree | 187 |
| Family Dollar | 129 |

## States with the most rows

| State | Rows |
|:---|:---|
| TX | 479 |
| CA | 439 |
| FL | 389 |
| IL | 222 |
| NY | 204 |
| OH | 187 |
| GA | 185 |
| NC | 184 |
| PA | 159 |
| MI | 148 |

## How it was built

The locations come from All the Places, which reads each chain's own store locator; this file uses its run of November 14, 2026, read on November 19, 2026. A chain is in a pack only where its locator gives its whole US network. Each category holds about 714 rows, drawn across every state in proportion to the category's locations, with at least two rows a state where the category is present. Repeated addresses and places that are not a business are left out. The file holds no phone number, email address or person's name: every row is a chain location.

## The full data on SpecStream

- [Retail chain location packs](https://specstream.ai/data/retail-chain-packs): every location of each pack, nationally and by state, ready to download
- [Store locations of 1,296 US chains](https://specstream.ai/data/store-locations), by brand, state and category
- [Global store locations finder](https://specstream.ai/tools/global-store-locations-finder)
- [SpecStream compared with ScrapeHero](https://specstream.ai/alternatives/scrapehero)

## Licence and source

The code is MIT licensed. The data file is published under CC BY 4.0 by SpecStream. Source: All the Places (CC0 1.0), read from each chain's own store locator. Chain names are the trademarks of their owners, who do not endorse this file. Cite it as: SpecStream (2026), US Multi Chain Retail, Auto and QSR Locations 2026.
