# Public Source Verification Evidence

All checks were conducted on **December 13, 2026** against live publisher domains, `ads.txt` / `app-ads.txt`, `sellers.json`, Google Play Store listings, and official help documentation.

> **Important Note on Availability:** An `ads.txt` or `app-ads.txt` entry confirms that a publisher authorizes a given SSP/exchange account to sell its inventory; it does **not** guarantee that active, purchasable curated deal inventory is available or priced at the listed floor through SpendOptix or DV360.

---

## 1. Row 6: `bhaskar.com` (Listed: Web, Web/mWeb, Display, 31.5M, ₹60, Marathi)

- **Programmatic Status:** Sold programmatically (`ads.txt` live at `https://www.bhaskar.com/ads.txt`, HTTP 200).
- **Verified `ads.txt` Breakdown:** 927 non-comment lines (**238 `DIRECT`**, **689 `RESELLER`**).
  - Sample `DIRECT` entries observed:
    - `google.com, pub-3985955077200088, DIRECT, f08c47fec0942fa0`
    - `rubiconproject.com, 9144, DIRECT, 0bfd66d529a55807`
    - `pubmatic.com, 69363, DIRECT, 5d62403b186f2ace`
    - `appnexus.com, 8209, DIRECT`
    - `teads.tv, 10948, DIRECT, 15a9c44f6d26cbe1`
- **Verified `sellers.json` Cross-Check:**
  - `https://rubiconproject.com/sellers.json` entry for `seller_id: "9144"` resolves to:
    `{"seller_id":"9144","name":"DB Corp Ltd - Digital Division","domain":"dainikbhaskar.com","seller_type":"PUBLISHER"}`
- **What the Original Row Gets Wrong:**
  - **Language is incorrect:** Listed as `Marathi`, whereas `https://www.bhaskar.com/` has `<html lang="hi">` and title *"Hindi News; Latest Hindi News, Breaking Hindi News Live, Hindi Samachar (हिंदी समाचार), Hindi News Paper Today - Dainik Bhaskar"*. DB Corp's Marathi portal is `divyamarathi.bhaskar.com`.
  - **Device conflation:** `Web/mWeb` does not separate desktop web from mobile web.
- **Unconfirmed / Cannot Verify Publicly:** `reach_m` (31.5M), `floor_cpm_inr` (₹60), and SpendOptix/DV360 deal availability.
- **Sources (Accessed 2026-12-13):**
  - `https://www.bhaskar.com/`
  - `https://www.bhaskar.com/ads.txt`
  - `https://rubiconproject.com/sellers.json`

---

## 2. Row 13: `Way2News - Short News App` (Listed: Mobile OTT, "App, OTT", Video, 10M, ₹60, "Telugu, Tamil, + Hindi")

- **Programmatic Status:** Sold programmatically (`app-ads.txt` live at `https://www.way2news.com/app-ads.txt`, HTTP 200).
- **Verified `app-ads.txt` Breakdown:** 7,996 non-comment lines (**1,176 `DIRECT`**, **6,820 `RESELLER`** — heavy reseller bloat).
  - Sample `DIRECT` entries observed:
    - `google.com, pub-1131643905879398, DIRECT, f08c47fec0942fa0` (among multiple `google.com` direct publisher IDs)
    - `applovin.com, 1cd9627557b1a5c1cb9dafcfd311eb20, DIRECT`
- **Verified App Store Listing:**
  - `https://www.way2news.com/` links to Google Play ID `sun.way2sms.hyd.com`.
  - `https://play.google.com/store/apps/details?id=sun.way2sms.hyd.com&hl=en&gl=IN` title: **"Way2News Daily News App - Apps on Google Play"** (short/hyperlocal news app, not an OTT streaming service). The listing mentions **Telugu, Tamil, Hindi, Kannada, Malayalam, Marathi, Bengali, Gujarati, and English**.
- **What the Original Row Gets Wrong:**
  - **Platform & Environment misclassified:** Listed as `Mobile OTT` and `"App, OTT"`; it is a mobile short-news `App`, not OTT.
  - **Potential duplicate or separate placement with Row 12:** Row 12 (`Way2News`, `App`, `Display`, `13.5M`, `₹60`, `Telugu`) and Row 13 (`Way2News - Short News App`, `Mobile OTT`, `Video`, `10M`, `₹60`, `"Telugu, Tamil, + Hindi"`) may be duplicate feeds or separate placements (Display vs. Video) and require verification.
  - **Language syntax & deal scope:** Uses non-standard `+ Hindi` notation. While Google Play lists 9 supported languages (Telugu, Tamil, Hindi, Kannada, Malayalam, Marathi, Bengali, Gujarati, English), not every supported app language can be assumed available within a particular advertising deal.
- **Unconfirmed / Cannot Verify Publicly:** Whether SpendOptix has a distinct Video deal (Row 13) vs. Display deal (Row 12), exact `reach_m` (10M vs. 13.5M, period/source/overlap unknown), `floor_cpm_inr` (₹60), and active DV360 deal availability.
- **Sources (Accessed 2026-12-13):**
  - `https://www.way2news.com/`
  - `https://www.way2news.com/app-ads.txt`
  - `https://play.google.com/store/apps/details?id=sun.way2sms.hyd.com&hl=en&gl=IN`

---

## 3. Row 5: `Netflix` (Listed: CTV, CTV, Video, 30M, ₹650, "Hindi, English")

- **Programmatic Status:** `https://www.netflix.com/ads.txt` returns HTTP 200 (100 bytes), declaring **only** itself:
  - `netflix.com, 1, DIRECT`
  - `OWNERDOMAIN=netflix.com`
  - No third-party SSPs or resellers are listed in `ads.txt`; Netflix sells programmatically via its own ad tech stack and direct DSP integrations (such as DV360 and The Trade Desk) in markets where its ad-supported tier is active.
- **Verified Market Availability:**
  - Netflix's Help Center (*Ads on Netflix*, `https://help.netflix.com/en/node/126831`) lists the 12 countries where the "Standard with ads" plan is available: Australia, Brazil, Canada, France, Germany, Italy, Japan, Mexico, South Korea, Spain, United Kingdom, and United States. **Netflix's standard ad-supported plan is unavailable in India** (as opposed to claiming no advertising of any kind exists, e.g., global live events or sponsorships).
- **What the Original Row Gets Wrong:**
  - **Standard ad-tier unavailable in India:** Listing 30M reach, `"Hindi, English"`, and ₹650 floor CPM in an Indian planner console implies Indian Netflix CTV ad-tier inventory is routinely purchasable in DV360, when Netflix's standard ad-supported plan is not available in India.
- **Unconfirmed / Cannot Verify Publicly:** How the 30M reach or ₹650 CPM figure was estimated (reach period/source unknown; likely extrapolated from global benchmarks or non-ad subscriber estimates).
- **Sources (Accessed 2026-12-13):**
  - `https://www.netflix.com/ads.txt`
  - `https://help.netflix.com/en/node/126831` (via search summary, accessed 2026-12-13)
  - `https://ir.netflix.net/ir-overview/top-investor-questions/`

---

## Additional Spot Checks Referenced in Audit
- **`whatsapp.com` (Row 4):** `https://www.whatsapp.com/` returns HTTP 200, while `https://www.whatsapp.com/ads.txt` fails/closes connection (no `ads.txt` file found). Based on public Meta documentation, WhatsApp placements (Status/Channels) are managed within Meta's own ecosystem rather than open-web programmatic display.
- **`ndtv.in` (Row 10):** `https://www.ndtv.in/ads.txt` returns HTTP 200 (898 non-comment lines, including `google.com, pub-7641565019577886, DIRECT`). NDTV.in is NDTV India's Hindi news portal, confirming `English` in Row 10 is wrong (though `ads.txt` alone does not confirm active SpendOptix/DV360 deal availability).
- **`sarkariresult.com` (Row 16):** `https://sarkariresult.com/ads.txt` returns HTTP 200 (1,031 non-comment lines, including `MANAGERDOMAIN=vdo.ai`, `google.com, pub-9222595088627935, direct`), showing authorized programmatic sellers; however, as an exam/job-alert site, its fit with curated premium deal positioning requires buyer approval.
