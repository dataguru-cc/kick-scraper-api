# Kick Scraper API

Scrape Kick with a JSON API. This repo has working Python examples for DataGuru's Kick scraper APIs: Kick Category Directory, Kick Stream Details and Kick Streamer Profile.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Kick APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Kick Category Directory](#kick-category-directory) | Scrape top live channels, viewer counts, and tags for a specific category on Kick. | $0.0006 | [https://dataguru.cc/apis/kick-category/](https://dataguru.cc/apis/kick-category/) |
| [Kick Stream Details](#kick-stream-details) | Scrape live stream status, current viewer count, stream title, category, and playback details on Kick. | $0.0006 | [https://dataguru.cc/apis/kick-stream/](https://dataguru.cc/apis/kick-stream/) |
| [Kick Streamer Profile](#kick-streamer-profile) | Scrape Kick streamer profile including bio, follower count, verified badge, avatar, and social links. | $0.0006 | [https://dataguru.cc/apis/kick-profile/](https://dataguru.cc/apis/kick-profile/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/kick-scraper-api.git
cd kick-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py kick-category
```

## Examples

Every example covers all 3 Kick APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O kick.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Kick Category Directory

Scrape top live channels, viewer counts, and tags for a specific category on Kick.

- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/category`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/kick-category/
- Documentation: https://dataguru.cc/documentation/kick-category/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category_slug` | string | yes | Category slug as in URL, e.g. grand-theft-auto-v, just-chatting |

**Response fields:** `category`, `scraped_at`, `live_streams_count`, `total_viewers`, `streams`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kick/category" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_slug": "grand-theft-auto-v"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "category": {
    "id": "8",
    "name": "Grand Theft Auto V (GTA)",
    "slug": "grand-theft-auto-v",
    "url": "https://kick.com/category/grand-theft-auto-v",
    "banner": "https://files.kick.com/images/subcategories/8/banner/conversion/dfc3bcf9-6dd1-4f88-bdac-066f17b7d14d-banner.webp",
    "description": "Grand Theft Auto V is a vast open world game set in Los Santos, a sprawling sun-soaked metropolis struggling to stay afloat in an era of economic uncertainty and cheap reality TV. The game blends storytelling and gameplay in new ways as players repeatedly jump in and out of the lives of the game’s three lead characters, playing all sides of the game’s interwoven story.",
    "tags": [
      "Shooter",
      "Action",
      "Open World"
    ],
    "followers_count": 5143138
  },
  "scraped_at": "2026-12-15T13:09:07.335816+00:00",
  "live_streams_count": 24,
  "total_viewers": 84672,
  "streams": [
    {
      "rank": 1,
      "stream_id": "01a276de-9b70-7019-8f7e-69333a7172b4",
      "title": "خرطوم العريس لايف",
      "username": "3mr",
      "broadcaster_name": "3mr",
      "viewers": 19647,
      "started_at": "2026-12-14T23:23:50Z",
      "language": "ar",
      "tags": [],
      "stream_url": "https://kick.com/3mr",
      "thumbnail": "https://web.kick.com/api/v1/channels/29513073/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/30555929/profile_image/conversion/be0532d2-d280-44fa-b51f-156475152724-medium.webp"
    },
    {
      "rank": 2,
      "stream_id": "01a2795d-cc40-7da9-bc98-ebccfa796de5",
      "title": "เมืองลุกเป็นไฟ !!",
      "username": "lazenxd",
      "broadcaster_name": "LAZENXD",
      "viewers": 8761,
      "started_at": "2026-12-15T11:02:00Z",
      "language": "th",
      "tags": [],
      "stream_url": "https://kick.com/lazenxd",
      "thumbnail": "https://web.kick.com/api/v1/channels/119089770/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/120340753/profile_image/conversion/c1afbfb0-6dfe-4e4b-8de6-e3f48d5c4083-medium.webp"
    },
    {
      "rank": 3,
      "stream_id": "01a27900-6a00-79c2-992a-ee13453427de",
      "title": "!MT | IAA | ابو عكفة",
      "username": "majah92",
      "broadcaster_name": "Majah92",
      "viewers": 8126,
      "started_at": "2026-12-15T09:20:00Z",
      "language": "ar",
      "tags": [],
      "stream_url": "https://kick.com/majah92",
      "thumbnail": "https://web.kick.com/api/v1/channels/5811840/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/5904315/profile_image/conversion/0fcd35cb-5aa0-4577-b709-b971aa617083-medium.webp"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kick Category Directory",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Kick Stream Details

Scrape live stream status, current viewer count, stream title, category, and playback details on Kick.

- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/stream`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/kick-stream/
- Documentation: https://dataguru.cc/documentation/kick-stream/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `username` | string | no | Kick channel username or omit to browse top active streams |

**Response fields:** `is_live`, `username`, `name`, `message`, `stream`, `broadcaster`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kick/stream" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "live_streams_tracked": 24,
  "total_viewers_tracked": 283586,
  "streams": [
    {
      "rank": 1,
      "stream_id": "01a279ca-3628-7e60-9a2c-ad6bc1455c51",
      "username": "korekore_ch",
      "name": "korekore_ch",
      "title": "【コレコレ】KICK闇ニュース！相談やSNSトラブル解決【ミラー、録画禁止】",
      "game": "Just Chatting",
      "game_slug": "just-chatting",
      "viewers": 41524,
      "started_at": "2026-12-15T13:00:25Z",
      "language": "ja",
      "tags": [],
      "stream_url": "https://kick.com/korekore_ch",
      "thumbnail": "https://web.kick.com/api/v1/channels/57035257/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/58166499/profile_image/conversion/e0edc160-d87e-40aa-b0e6-555b08583d3e-medium.webp"
    },
    {
      "rank": 2,
      "stream_id": "01a279ab-d4d0-7212-b095-be2412057fa4",
      "username": "absi",
      "name": "Absi",
      "title": "الى عجلون 🔥",
      "game": "IRL",
      "game_slug": "irl",
      "viewers": 27055,
      "started_at": "2026-12-15T12:27:14Z",
      "language": "ar",
      "tags": [],
      "stream_url": "https://kick.com/absi",
      "thumbnail": "https://web.kick.com/api/v1/channels/26869410/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/27894320/profile_image/conversion/9220a82c-b079-4970-ab0e-9818108e2a5f-medium.webp"
    },
    {
      "rank": 3,
      "stream_id": "01a2736c-34e8-7bb7-9068-f0dbc062f354",
      "username": "maherco",
      "name": "Maherco",
      "title": "مكملين معكم لنهاية السنة | سابثون🔥",
      "game": "EA Sports FC 27",
      "game_slug": "ea-sports-fc-27",
      "viewers": 22769,
      "started_at": "2026-12-14T07:20:01Z",
      "language": "ar",
      "tags": [],
      "stream_url": "https://kick.com/maherco",
      "thumbnail": "https://web.kick.com/api/v1/channels/11853347/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/12616473/profile_image/conversion/57bd5508-12ed-4108-a2b4-337833ed1c8c-medium.webp"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kick Stream Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Kick Streamer Profile

Scrape Kick streamer profile including bio, follower count, verified badge, avatar, and social links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/profile`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/kick-profile/
- Documentation: https://dataguru.cc/documentation/kick-profile/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `username` | string | yes | Kick channel username or URL, e.g. xqc |

**Response fields:** `id`, `username`, `name`, `profile_url`, `profile_photo`, `banner`, `bio`, `followers`, `following`, `is_verified`, `is_banned`, `subscription_enabled`, `chatroom_id`, `is_live`, `stream`, `social_links`, `external_links`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kick/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "xqc"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "id": "668",
  "username": "xqc",
  "name": "xQc",
  "profile_url": "https://kick.com/xqc",
  "profile_photo": "https://files.kick.com/images/user/676/profile_image/conversion/931b4e8f-5445-427c-bd82-b473530390cc-fullsize.webp",
  "banner": "https://files.kick.com/images/channel/668/banner_image/conversion/6fcf7418-df00-460b-9467-1fa95b8eb981-fullsize.jpg",
  "bio": "THE BEST AT ABSOLUTELY EVERYTHING. THE JUICER. LEADER OF THE JUICERS.",
  "followers": 1998420,
  "following": null,
  "is_verified": true,
  "is_banned": false,
  "subscription_enabled": true,
  "chatroom_id": 668,
  "is_live": false,
  "stream": null,
  "social_links": [
    {
      "platform": "twitter",
      "url": "https://twitter.com/xqc"
    },
    {
      "platform": "instagram",
      "url": "https://instagram.com/xqcow1/"
    },
    {
      "platform": "youtube",
      "url": "https://youtube.com/channel/UCmDTrq0LNgPodDOFZiSbsww"
    }
  ],
  "external_links": [
    "https://twitter.com/xqc",
    "https://instagram.com/xqcow1/",
    "https://youtube.com/channel/UCmDTrq0LNgPodDOFZiSbsww",
    "https://discord.gg/xqcow"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kick Streamer Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
