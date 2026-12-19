#!/usr/bin/env python3
"""
Builds SinoScout™ V4.0 master data layer:
  - data/categories.json       (30 upgraded existing pages with rich unique GEO/SEO content)
  - data/us-china-hts-2026.json (60 total verified Dec 2026 US-China SKUs)
  - data/us-china-hts-2026.csv  (60-SKU CSV dataset)
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)

FX_DEFAULT = 6.71
UPDATED_DATE = "2026-12-19"

# ---------------------------------------------------------------------------
# 30 EXISTING PAGES (preserving exact slugs, original keywords, belts, prices)
# All tariff stacks updated to Dec 2026 USITC law:
#   - 9903.05.31 = +12.5% China Sec 301 Forced Labor (U.S. Note 52, eff. July 24, 2026)
#   - 9903.05.86 = Note 52(b) exemption from 9903.05.31 (e.g. 8517.62.00)
#   - 9903.82.09 = +25% Section 232 metals Annex I-B (eff. April/June 2026)
#   - 9903.05.90 = Note 52(f) exemption from 9903.05.31 for covered Sec 232 goods
# ---------------------------------------------------------------------------

PAGES = [
    {
        "slug": "1688-smart-watch-fitness-tracker-hts-8517-tariff-guide",
        "kind": "category",
        "category": "Electronics & Wearables",
        "productName": "Smart Ring & BLE Fitness Wearable",
        "shortTitle": "Smart Ring HS Code 8517.62: 2026 US Tariff Calculator",
        "h1": "Smart Ring HS Code (HTS 8517.62.00) & 2026 Landed Cost Calculator",
        "metaDescription": "Smart ring US HTS 8517.62.00 pays 7.5% total China duty in Dec 2026 (9903.05.86 exempt from +12.5%). Compare Shenzhen ¥85 EXW vs. 31% jewelry trap.",
        "hts": "8517.62.00",
        "htsLabel": "Machines for reception/transmission of voice, images or other data (BLE wearables)",
        "mfnBasePct": 0.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 0.0,
        "forcedLaborCode": "9903.05.86 (Exempt)",
        "forcedLaborNote": "Under U.S. Note 52(b) / heading 9903.05.86, network & wireless transceiver apparatus in 8517.62.00 is explicitly exempt from the +12.5% July 24, 2026 forced-labor surcharge (9903.05.31). Use the stress-test toggle to simulate a +12.5% CBP reclassification risk.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "stressTestExtraPct": 12.5,
        "stressTestLabel": "Simulate Non-Exempt 9903.05.31 (+12.5%)",
        "rmb": 85.0,
        "wt": 0.22,
        "ship": 5.8,
        "ali": 33.0,
        "retail": 79.0,
        "belt": "Shenzhen Bao'an & Nanshan, Guangdong (深圳智能穿戴与智能戒指方案产业带)",
        "kw": "智能健康戒指 心率睡眠监测手表 私模源头工厂",
        "answerFirstSummary": "In December 2026, Bluetooth smart rings and BLE health wearables imported from China into the United States classify under HTS 8517.62.00 and pay a 7.5% combined duty: 0.0% Column 1 MFN base plus 7.5% Section 301 List 4A (9903.88.15). Heading 8517.62.00 qualifies for the U.S. Note 52(b) exemption (9903.05.86) from the 12.5% July 24, 2026 forced-labor tariff (9903.05.31)—saving 23.5 percentage points versus imitation jewelry code 7117.19.90 (31.0%).",
        "tariffArbitrage": {
            "headline": "23.5% Duty Gap: BLE Biometric Telemetry (8517.62) vs. Jewelry (7117.19)",
            "body": "Brokers occasionally mis-declare metallic smart rings as stainless fashion rings under 7117.19.90 when the commercial invoice lacks BLE radio specs. That mistake raises duty from 7.5% to 31.0% (11.0% MFN + 7.5% List 4A + 12.5% 9903.05.31). Even a basic pedometer without data transmission can land in 9031 or 9102. Always print the Bluetooth 5.x chipset, PPG sensor model, and mobile app sync function directly on the invoice description so CBP sustains 8517.62.00 plus 9903.05.86.",
            "rows": [
                ["BLE Smart Ring w/ App Telemetry", "8517.62.00", "0.0% + 7.5% (List 4A) + 0.0% (9903.05.86)", "7.5%"],
                ["Reclassification / Non-Exempt Risk", "8517.62.00*", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Misclassified as Fashion Ring", "7117.19.90", "11.0% + 7.5% + 12.5% (9903.05.31)", "31.0%"]
            ]
        },
        "complianceChecklist": [
            "FCC Part 15 Subpart C (2.4 GHz BLE) certification & unique FCC ID engraved on inner band or charging case.",
            "UN38.3 lithium-polymer cell test summary, 1.2m drop report, and current MSDS sheet required by air DDP forwarders.",
            "Avoid FDA medical claims (do not advertise sleep apnea diagnosis, ECG treatment, or blood glucose monitoring) to stay under general wellness enforcement discretion.",
            "Confirm charging dock uses Qi/USB-C 5V safety protections; request CE/RoHS/UL 2054 or IEC 62133 battery documentation from the solution house."
        ],
        "factoryVettingTraps": [
            "PCBA scheme houses (方案公司) in Nanshan often pose as mold factories: demand photos of SMT placement lines and CNC titanium potting fixtures on live WeChat video.",
            "Clarify whether the mobile app (e.g., QRing / JYouPro / custom SDK) charges annual SaaS licensing fees or shares biometric user data on mainland China servers.",
            "Inspect waterproof potting grade—cheap rings claim IP68 but fail 5ATM hot-shower testing due to resin shrinkage around the optical PPG window.",
            "Order a full sizing kit (US 6–13) early because Bao'an suppliers sell outer shells in 200-piece MOQs per size unless sharing public molds."
        ],
        "faqs": [
            ["What is the smart ring HS code and US China tariff in December 2026?", "Bluetooth smart rings classify under HTS 8517.62.00. For Chinese-origin units in December 2026, the rate is 0.0% base MFN plus 7.5% Section 301 List 4A (9903.88.15) = 7.5% total. Code 8517.62.00 is explicitly listed on U.S. Note 52(b) heading 9903.05.86, exempting it from the +12.5% forced-labor tariff (9903.05.31)."],
            ["Is a smart ring cheaper to clear than smartwatches or jewelry?", "Yes. Imitation jewelry under HTS 7117.19.90 faces 31.0% total duty from China (11.0% MFN + 7.5% List 4A + 12.5% 9903.05.31). Properly documenting wireless BLE telemetry on your commercial invoice keeps a smart ring at 7.5%—saving 23.5% on declared customs value."],
            ["What is a realistic 1688 EXW factory price for a titanium smart ring?", "Verified Shenzhen Bao'an OEM factories quote ¥75–¥115 RMB ($11.18–$17.14 USD at 6.71 FX) for private-mold stainless or PVD-titanium rings with charging case and BLE 5.2 heart-rate/SpO2 sensors at 200–500 unit MOQs. Listings below ¥45 usually recycle inaccurate single-LED chips."],
            ["Can smart rings still ship duty-free via De Minimis Section 321?", "No. Global Section 321 De Minimis duty-free entry was suspended on August 29, 2025. Every US-bound smart ring batch—including DTC dropshipping parcels—must clear with HTS classification, duties, and CBP compliance documentation."]
        ],
        "relatedSlugs": [
            "1688-bluetooth-earbuds-audio-hts-8518-tariff-calculator",
            "1688-magsafe-phone-case-charger-hts-8504-sourcing",
            "1688-car-dashcam-auto-accessories-hts-8525-calculator",
            "1688-jewelry-stainless-steel-ring-hts-7117-sourcing",
            "1688-factory-verification-guide",
            "china-section-301-tariff-hts-calculator"
        ]
    },
    {
        "slug": "1688-sunglasses-blue-light-glasses-hts-9004-calculator",
        "kind": "category",
        "category": "Apparel & Eyewear",
        "productName": "Polarized TR90 Sunglasses & Blue Light Glasses",
        "shortTitle": "Sunglasses HS Code 9004.10: 2026 US Duty Calculator",
        "h1": "Sunglasses HS Code (HTS 9004.10.00) & 2026 China Tariff Calculator",
        "metaDescription": "US sunglasses HTS 9004.10.00 jumped from 9.5% to 22.0% from China after July 24, 2026 (9903.05.31 +12.5%). Model Duqiao 1688 EXW + FDA drop-ball costs.",
        "hts": "9004.10.00",
        "htsLabel": "Spectacles, goggles and the like: Sunglasses",
        "mfnBasePct": 2.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Sunglasses are NOT listed under U.S. Note 52(b) exemptions. Since July 24, 2026, Chinese-origin units stack +12.5% under heading 9903.05.31 on top of the 2.0% MFN base and 7.5% Section 301 List 4A—totaling 22.0%.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 12.5,
        "wt": 0.15,
        "ship": 5.8,
        "ali": 6.9,
        "retail": 24.99,
        "belt": "Duqiao (Linhai, Zhejiang) & Wenzhou Ouhai Eyewear Belt (浙江临海杜桥/温州瓯海眼镜产业带)",
        "kw": "TR90偏光太阳镜 防蓝光平光镜 跨境专供 杜桥源头工厂",
        "answerFirstSummary": "As of December 2026, sunglasses imported from China into the US classify under HTS 9004.10.00 and pay 22.0% combined duty: 2.0% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% Section 301 forced-labor surcharge (9903.05.31, effective July 24, 2026). Legacy calculators still quoting 9.5% understate landed duty by 12.5 percentage points per unit.",
        "tariffArbitrage": {
            "headline": "Sunglasses (9004.10 = 22.0%) vs. Non-Tinted Blue Light Frames (9004.90 = 22.5%)",
            "body": "Tinted sun lenses and clear blue-light blocking glasses sit only 0.5% apart in 2026 US duty (22.0% vs. 22.5%), yet mislabeling protective safety goggles or reading glasses triggers different FDA device classes. Watch out for rigid metal hinges or cases shipped separately: a PU clamshell case packed independently clears under HTS 4202.32/4202.92 at 37.6%+ instead of traveling with the eyewear under General Rule of Interpretation 5(a).",
            "rows": [
                ["Polarized / UV400 Sunglasses", "9004.10.00", "2.0% + 7.5% + 12.5% (9903.05.31)", "22.0%"],
                ["Clear Blue Light Glasses", "9004.90.00", "2.5% + 7.5% + 12.5% (9903.05.31)", "22.5%"],
                ["Standalone PU Eyewear Case", "4202.32.91", "17.6% + 7.5% + 12.5% (9903.05.31)", "37.6%"]
            ]
        },
        "complianceChecklist": [
            "FDA 21 CFR 801.410 Impact Resistance (Drop-Ball Test) certificate required for every non-prescription sunglass SKU entering US customs.",
            "FDA Establishment Registration & Medical Device Listing (Product Code HQY for sunglasses) linked to your Chinese factory and US importer.",
            "ANSI Z80.3 / UV400 spectral transmittance verification sheet if making polarized, driving, or 100% UVA/UVB claims on Amazon or TikTok Shop.",
            "Permanent country-of-origin temple stamp ('Made in China') compliant with CBP 19 CFR Part 134, plus CE EN ISO 12312-1 if cross-listing to EU."
        ],
        "factoryVettingTraps": [
            "Duqiao excels at sub-¥15 injection-molded TR90 and PC frames; Wenzhou Ouhai dominates mid-to-high-end acetate and titanium frames. Mismatched geography signals a reseller.",
            "Many 1688 sellers market 'TAC Polarized' lenses that use thin unbonded film which delaminates in summer car heat—request boiling-water peel check videos and 1.1mm polarized card tests.",
            "Verify FDA Accession / Drop-Ball lab PDFs actually name your supplier's legal entity; trading companies reuse expired third-party PDFs with altered headers.",
            "Confirm logo pad-printing vs. laser-etching minimums: true mold plants accept custom temple logos at 300–500 pcs using blank inventory."
        ],
        "faqs": [
            ["Why did US sunglasses duty jump from 9.5% to 22.0% in 2026?", "Effective July 24, 2026, USTR implemented heading 9903.05.31 (+12.5% Section 301 forced-labor surcharge) on Chinese-origin merchandise. Stacked onto HTS 9004.10.00's 2.0% MFN base and 7.5% List 4A duty, total Chinese sunglasses duty rose from 9.5% to 22.0%."],
            ["What is the HS code for clear blue light blocking glasses?", "Non-prescription blue light glasses without shaded sun lenses classify under HTS 9004.90.00.90, carrying a 2.5% MFN base + 7.5% List 4A + 12.5% 9903.05.31 = 22.5% total China duty in December 2026."],
            ["Do sunglasses imported from China require FDA clearance?", "Yes. Even $3 fashion sunglasses are regulated as Class I medical devices by the FDA. Importers need an active factory FDA registration, device listing, and 21 CFR 801.410 Drop-Ball impact-resistance test report before shipment."],
            ["Does bundling a sunglass case change the HTS tariff?", "When a case is specifically fitted for the sunglasses and sold together at retail, CBP normally classifies both together under 9004.10.00 per GRI 5(a). Importing spare cases in separate cartons subjects them to chapter 4202 bag duties (up to 37.6%+)."]
        ],
        "relatedSlugs": [
            "1688-jewelry-stainless-steel-ring-hts-7117-sourcing",
            "1688-beauty-jade-roller-gua-sha-hts-7116-tariff-guide",
            "1688-false-eyelashes-cosmetic-brushes-hts-9603-sourcing",
            "1688-travel-backpack-cosmetic-bag-hts-4202-tariff-guide",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-pet-products-dog-collar-hts-4201-tariff-calculator",
        "kind": "category",
        "category": "Pet Supplies",
        "productName": "Tactical Dog Collar & No-Pull Pet Harness",
        "shortTitle": "Dog Collar HS Code 4201.00: 2026 US Tariff Calculator",
        "h1": "Dog Collar HS Code (HTS 4201.00.30) & 2026 Landed Cost Calculator",
        "metaDescription": "Dog collars & harnesses (HTS 4201.00.30) pay 22.4% China duty in Dec 2026 (2.4% + 7.5% + 12.5% 9903.05.31). Vet Pingyang 1688 factories & margins.",
        "hts": "4201.00.30",
        "htsLabel": "Saddlery and harness for any animal, including leads and collars (dog leashes, collars, harnesses)",
        "mfnBasePct": 2.4,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Pet collars, leashes, and harnesses in heading 4201 are fully subject to China's +12.5% July 24, 2026 forced-labor surcharge (9903.05.31), bringing total US duty to 22.4%.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 22.0,
        "wt": 0.35,
        "ship": 5.8,
        "ali": 10.8,
        "retail": 27.99,
        "belt": "Pingyang (Wenzhou, Zhejiang) & Yiwu Pet Gear Belt (浙江平阳/义乌宠物牵引带与项圈产业带)",
        "kw": "战术狗项圈 防爆冲宠物胸背带 平阳源头工厂",
        "answerFirstSummary": "In December 2026, dog collars, leashes, and no-pull pet harnesses imported from China classify under US HTS 4201.00.30 (cotton/nylon/leather animal harness gear) and carry a 22.4% combined tariff: 2.4% MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor duty (9903.05.31, effective July 24, 2026). Legacy 9.9% calculators omit the entire July 2026 layer.",
        "tariffArbitrage": {
            "headline": "Never Misclassify Dog Harnesses as Apparel (6114/6211) or Bags (4202)",
            "body": "Saddlery heading 4201.00.30 (22.4% total duty) covers collars, harnesses, and leashes of ANY material—nylon webbing, neoprene, PU, or leather. Yet sellers adding small poop-bag pouches or fleece sweater wraps sometimes receive 4202.92 (37.6%) or synthetic apparel quotes (35%+). Keep the primary SKU billed as animal restraint harness/collar and verify D-ring pull rating separately from textile accessories.",
            "rows": [
                ["Nylon/Tactical Dog Collar & Harness", "4201.00.30", "2.4% + 7.5% + 12.5% (9903.05.31)", "22.4%"],
                ["Dog Leash w/ Metal Snap Hook", "4201.00.30", "2.4% + 7.5% + 12.5% (9903.05.31)", "22.4%"],
                ["Poop-Bag Dispenser Pouch (Solo)", "4202.92.91", "17.6% + 7.5% + 12.5% (9903.05.31)", "37.6%"]
            ]
        },
        "complianceChecklist": [
            "Hardware pull-force tensile test (target ≥ 200 kgf for medium/large breed aluminum cobra buckles and welded stainless D-rings).",
            "CPSIA / California Prop 65 lead & phthalate screening on PVC patches, reflective heat-transfer ink, and painted zinc-alloy clips.",
            "Colorfastness rubbing test (ISO 105-X12) on bright red/orange nylon webbing to stop bleeding onto light-colored dog coats and return claims.",
            "Permanent sewn care/origin label ('Made in China') plus clear choking-hazard warning if adding detachable AirTag silicone holders."
        ],
        "factoryVettingTraps": [
            "Pingyang (Wenzhou) owns vertical webbing looms, bar-tack sewing lines, and plastic buckle molds; Guangzhou pet shops on 1688 often trade Pingyang stock with 30% markup.",
            "Check stitch pattern closely: real tactical plants use X-box bar-tack reinforcement (打枣机) with bonded nylon 6.6 thread—never single straight lockstitches.",
            "Weak zinc-alloy swivel snaps are the #1 source of 1-star Amazon reviews and liability claims; insist on matte black zinc-free stainless steel or aviation 7075 aluminum buckles.",
            "Ask for packaging compression dims: bulky padded harnesses spike volumetric Air DDP weight unless vacuum-flattened in polybags."
        ],
        "faqs": [
            ["What is the exact dog collar HS code for US imports?", "Dog collars, dog leashes, muzzles, and no-pull pet harnesses fall under US HTS 4201.00.30 (saddlery and harness for any animal). This applies whether the collar is made from nylon webbing, tactical cordura, neoprene, biothane, or leather."],
            ["How much is the US import tariff on dog collars from China in 2026?", "As of December 2026, HTS 4201.00.30 from China pays 22.4% total duty: 2.4% base MFN rate + 7.5% Section 301 List 4A (9903.88.15) + 12.5% Section 301 forced-labor duty (9903.05.31, effective July 24, 2026), before MPF/HMF customs fees."],
            ["Does adding an Apple AirTag holder or GPS collar shell change the HTS code?", "A passive silicone or leather AirTag pocket sewn onto a nylon collar normally stays classified under 4201.00.30 because its primary commercial function is restraining a pet. Electronic GPS tracker collars containing cellular/BLE transceivers move into Chapter 85 (e.g., 8517 or 8526)."],
            ["What factory city in China makes real 1688 tactical dog collars?", "Pingyang County (Wenzhou, Zhejiang) is China's top direct manufacturing belt for pet harnesses, webbing collars, and leashes. Verify '针织/织带/缝制/生产' in the 1688 business license scope and look for bar-tack machine workshop videos."]
        ],
        "relatedSlugs": [
            "1688-pet-grooming-vacuum-appliance-hts-8509-calculator",
            "1688-travel-backpack-cosmetic-bag-hts-4202-tariff-guide",
            "1688-camping-tent-outdoor-gear-hts-6306-tariff-calculator",
            "1688-microfiber-cleaning-cloth-towel-hts-6307-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-travel-backpack-cosmetic-bag-hts-4202-tariff-guide",
        "kind": "category",
        "category": "Travel & Bags",
        "productName": "Travel Backpack, Cosmetic Bag & Packing Cubes",
        "shortTitle": "Backpack HS Code 4202.92: 2026 US Tariff Calculator",
        "h1": "Backpack & Bag HS Code (HTS 4202.92.31) 2026 Tariff Calculator",
        "metaDescription": "Travel backpacks & textile bags (HTS 4202.92.31) pay 37.6% China duty in Dec 2026 (17.6% + 7.5% + 12.5%). Model Quanzhou/Baigou 1688 landed margins.",
        "hts": "4202.92.31",
        "htsLabel": "Travel, sports and similar bags with outer surface of man-made fiber textile materials",
        "mfnBasePct": 17.6,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Man-made fiber bags in 4202.92 carry one of the steepest 2026 stacked rates: 17.6% base MFN + 7.5% List 4A + 12.5% forced-labor surcharge (9903.05.31) = 37.6% total duty. (Certain 4202.92 List 3 codes hit 55.1%!)",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 18.0,
        "wt": 0.28,
        "ship": 5.8,
        "ali": 10.5,
        "retail": 26.99,
        "belt": "Quanzhou (Fujian), Baigou (Hebei) & Huadu Shiling (泉州/河北白沟/广州狮岭箱包产业带)",
        "kw": "旅行压缩收纳袋 大容量洗漱化妆包 源头工厂",
        "answerFirstSummary": "In December 2026, nylon or polyester travel backpacks and man-made textile cosmetic bags imported from China classify under HTS 4202.92.31 and face a 37.6% combined US tariff: 17.6% MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor surcharge (9903.05.31). Check exact outer-surface fabric composition, because cotton canvas or PVC sheeting shifts List 3 exposure up to 55.1%.",
        "tariffArbitrage": {
            "headline": "Outer-Surface Material Shifts Duty Between 37.6% and 55.1%",
            "body": "CBP classifies bags strictly by the material covering the OUTER surface. A polyester compression cube under 4202.92.31 clears at 37.6% total duty. Swap the outer shell to molded PU/PVC sheeting (4202.92.45) and it can jump to 20.0% MFN + 25.0% List 3 + 12.5% 9903.05.31 = 57.5%! Document exact GSM denier fabric (e.g., 420D ripstop nylon vs. PU-coated leatherette) on supplier tech packs and commercial invoices before booking ocean freight.",
            "rows": [
                ["Nylon/Polyester Travel Backpack", "4202.92.31", "17.6% + 7.5% + 12.5% (9903.05.31)", "37.6%"],
                ["Molded Plastic/Sheeting Toiletry Bag", "4202.92.45", "20.0% + 25.0% (List 3) + 12.5%", "57.5%"],
                ["Cotton Canvas Tote / Pouch", "4202.92.15", "6.3% + 25.0% (List 3) + 12.5%", "43.8%"]
            ]
        },
        "complianceChecklist": [
            "Textile Fiber Products Identification Act label listing exact fiber percentages (e.g., 'Shell: 100% Nylon; Lining: 100% Polyester') and RN number.",
            "California Prop 65 phthalate/lead testing on TPU waterproof windows, zipper pulls, and faux-leather trim panels.",
            "Zipper cycle fatigue test (≥ 5,000 open/close passes) on compression packing cubes—burst dual-zippers drive over 60% of FBA returns.",
            "Molded foam/box volumetric optimization: ship backpacks flat-compressed inside master cartons to cut ocean CBM and Air DDP volumetric fees."
        ],
        "factoryVettingTraps": [
            "Regional specialty matters: Baigou (Hebei) wins budget PU totes & luggage under ¥25; Quanzhou dominates technical ripstop backpacks & packing cubes; Guangzhou Shiling wins luxury hardware cosmetic cases.",
            "Check zipper brand on quotes—unbranded #5 nylon coils split under compression load; specify YKK, SBS, or SAB heavy-gauge zippers directly in your RMB RFQ.",
            "Watch fabric GSM downgrade bait: samples arrive in crisp 600D Oxford, mass production substitutes flimsy 210D unless you cut and weigh a swatch square (g/m²) on pre-shipment AQL.",
            "True sewing plants own automated template cutters (激光裁床) and computerized bar-tackers; small Shiling showrooms broker jobs out to home workshops."
        ],
        "faqs": [
            ["What is the US tariff on backpacks from China in December 2026?", "Synthetic textile travel backpacks under HTS 4202.92.31 pay 37.6% combined US duty from China: 17.6% Column 1 MFN + 7.5% Section 301 List 4A (9903.88.15) + 12.5% forced-labor duty (9903.05.31, effective July 24, 2026)."],
            ["Why is PU leather or PVC cosmetic bag duty even higher than nylon?", "Bags with an outer surface of sheeting of plastics (PU/PVC) under subheading 4202.92.45 often carry a 20.0% MFN rate plus 25.0% Section 301 List 3 plus 12.5% 9903.05.31—exceeding 55% total duty versus 37.6% for man-made textile exteriors."],
            ["Are packing cubes classified the same as travel backpacks?", "Yes. CBP treats zippered mesh/nylon compression packing cubes as travel organizers in subheading 4202.92.31 (37.6% China duty in Dec 2026) when constructed from man-made textile fabrics."],
            ["How do importers absorb a 37.6% bag tariff and keep healthy Amazon margins?", "Source directly from Quanzhou or Baigou factories at ¥14–¥25 EXW ($2.09–$3.73), vacuum-compress cartons for Matson Sea DDP ($2.20/kg vs. $5.80/kg Air), and bundle 5-piece sets to lift AOV above $29 while diluting flat FBA pick-and-pack fees."]
        ],
        "relatedSlugs": [
            "1688-camping-tent-outdoor-gear-hts-6306-tariff-calculator",
            "1688-yoga-activewear-leggings-hts-6104-sourcing-guide",
            "1688-pet-products-dog-collar-hts-4201-tariff-calculator",
            "1688-custom-packaging-gift-boxes-hts-4819-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-to-amazon-fba-calculator"
        ]
    },
    {
        "slug": "1688-stainless-steel-tumbler-hts-7323-sourcing",
        "kind": "category",
        "category": "Kitchen & Drinkware",
        "productName": "40oz Insulated Stainless Steel Tumbler",
        "shortTitle": "Stainless Tumbler HS 7323.93: 2026 Sec 232 Calculator",
        "h1": "40oz Stainless Tumbler HTS 7323.93 & Sec 232 Tariff Calculator (2026)",
        "metaDescription": "Steel tumblers (HTS 7323.93.00) pay 27.0% China duty in Dec 2026: 2.0% MFN + 25% Sec 232 (9903.82.09), exempt from 9903.05.31 via 9903.05.90. Run math.",
        "hts": "7323.93.00",
        "htsLabel": "Table, kitchen or other household articles of stainless steel (excl. vacuum flask 9617)",
        "mfnBasePct": 2.0,
        "sec301ListPct": 0.0,
        "sec301ListCode": "List 4B (0% / Excluded)",
        "forcedLaborPct": 0.0,
        "forcedLaborCode": "9903.05.90 (Sec 232 Carve-Out)",
        "forcedLaborNote": "CRITICAL 2026 RULE: Under U.S. Note 52(f) / heading 9903.05.90, stainless steel articles subject to Section 232 Annex I-B (9903.82.09, +25% full customs value) are EXEMPT from the +12.5% forced-labor duty (9903.05.31). Total = 27.0%, NOT 39.5%!",
        "sec232Pct": 25.0,
        "sec232Code": "9903.82.09 (Sec 232 Annex I-B)",
        "rmb": 28.0,
        "wt": 0.55,
        "ship": 2.2,
        "ali": 14.5,
        "retail": 38.0,
        "belt": "Yongkang, Zhejiang Drinkware Cluster (浙江永康不锈钢真空杯壶产业带)",
        "kw": "磁吸支架保温杯 40oz车载不锈钢吸管杯 永康源头工厂",
        "answerFirstSummary": "In December 2026, stainless steel kitchenware and non-vacuum tumblers under HTS 7323.93.00 from China pay 27.0% total US duty: 2.0% Column 1 MFN plus 25.0% Section 232 steel derivative tariff (9903.82.09, full customs value). Crucially, U.S. Note 52(f) heading 9903.05.90 exempts Section 232-covered goods from the additional 12.5% 9903.05.31 duty—preventing illegal 39.5% double-stacking.",
        "tariffArbitrage": {
            "headline": "7323.93.00 (Sec 232 = 27.0%) vs. Vacuum Flask 9617.00.10 (27.2% w/ 9903.05.31)",
            "body": "Double-wall vacuum-insulated 40oz bottles with lids are frequently classified under HTS 9617.00.10 (vacuum flasks ≤ 1L), which pays 7.2% MFN + 7.5% List 4A + 12.5% 9903.05.31 = 27.2% (NOT Sec 232). Single-wall or open-mouth stainless tumblers in 7323.93.00 pay 2.0% MFN + 25.0% Sec 232 (9903.82.09) + 0.0% (9903.05.90 exempt) = 27.0%. Notice the rates are nearly identical—yet steel country-of-origin mill certs matter strictly for 7323.93!",
            "rows": [
                ["Stainless Steel Tumbler / Kitchenware", "7323.93.00", "2.0% + 25.0% (9903.82.09) + 0% (9903.05.90)", "27.0%"],
                ["Vacuum Insulated Flask (≤ 1 Liter)", "9617.00.10", "7.2% + 7.5% (List 4A) + 12.5% (9903.05.31)", "27.2%"],
                ["Common Mistake: Double-Stacking", "WRONG", "2.0% + 25.0% + 12.5% (Overpaid!)", "39.5%"]
            ]
        },
        "complianceChecklist": [
            "FDA 21 CFR 177.2600 (silicone gaskets/straw seals) & 177.1520 (PP/Tritan lids) food-contact extraction certificates.",
            "California Prop 65 lead-free vacuum solder verification—many legacy insulated cups seal the bottom vacuum dot with a lead solder bead!",
            "304 (18/8) vs. 201 stainless steel XRF alloy verification report so inner liners do not rust with acidic coffee or lemon water.",
            "Section 232 mill melt-and-pour declaration on commercial invoice for CBP entry summaries claiming 9903.82.09 and 9903.05.90."
        ],
        "factoryVettingTraps": [
            "Yongkang (Zhejiang) produces ~70% of global insulated steel cups; any Yiwu trading shop quoting ¥35+ is marking up Yongkang plants by 25–40%.",
            "Check powder-coat curing line & laser logo booth: dishwasher-safe coating requires high-temp curing tunnels and ASTM D3359 cross-hatch adhesion testing.",
            "Verify bottom lead-free glass/tin sealing bead (无铅封口) visually on disassembled cutaways—lead-dot recalls have wiped out entire US drinkware brands.",
            "For MagSafe phone-mount lid variants, test magnet pull strength in kgf and patent-clear the hinge mechanism before cutting custom silicone molds."
        ],
        "faqs": [
            ["Do stainless steel tumblers pay BOTH 25% Section 232 and 12.5% 9903.05.31?", "No. Under U.S. Note 52(f) and Chapter 99 heading 9903.05.90, products already subject to covered Section 232 metal duties (such as 9903.82.09 at 25%) are exempt from the July 24, 2026 forced-labor surcharge (9903.05.31). Your HTS 7323.93.00 total is 27.0%, not 39.5%."],
            ["What is the difference between HTS 7323.93.00 and 9617.00.10 for 40oz tumblers?", "CBP classifies double-wall vacuum-sealed vessels with fitted insulating closures under 9617.00.10 (7.2% MFN + 7.5% List 4A + 12.5% 9903.05.31 = 27.2%), while non-vacuum stainless vessels/tableware fall under 7323.93.00 (2.0% + 25.0% Sec 232 = 27.0%). Confirm with a broker based on product construction."],
            ["Why did Section 232 increase on steel drinkware in 2026?", "Following Proclamation 10896 and Proclamation 11032 (updated June 2026), heading 9903.82.09 applies a 25% ad valorem Section 232 duty to the FULL customs value of listed derivative steel, aluminum, and copper articles—regardless of steel weight share."],
            ["Can I avoid the 25% Section 232 duty by sourcing 304 tumblers from Vietnam?", "Section 232 applies by article, not strictly China origin, unless the derivative uses US-melted-and-poured steel. Switching origins does not automatically eliminate 9903.82.09—making 1688 Yongkang EXW efficiency even more critical."]
        ],
        "relatedSlugs": [
            "section-232-9903-82-09-vs-9903-05-90-exemption",
            "1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage",
            "1688-portable-espresso-coffee-maker-hts-8516-sourcing",
            "1688-ceramic-coffee-mug-tableware-hts-6912-tariff-guide",
            "1688-silicone-kitchenware-hts-3924-tariff-guide",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-yoga-activewear-leggings-hts-6104-sourcing-guide",
        "kind": "category",
        "category": "Apparel & Eyewear",
        "productName": "Seamless Gym Sets & Yoga Leggings",
        "shortTitle": "Yoga Leggings HS 6104.63: 2026 US Tariff Calculator",
        "h1": "Yoga Leggings & Activewear HTS 6104.63 Tariff Calculator (2026)",
        "metaDescription": "Synthetic leggings (HTS 6104.63.20) carry 48.2% China duty in Dec 2026 (28.2% + 7.5% + 12.5% 9903.05.31). Compare Yiwu/Quanzhou EXW & margins.",
        "hts": "6104.63.20",
        "htsLabel": "Women's knitted or crocheted trousers/leggings of synthetic fibers",
        "mfnBasePct": 28.2,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "High-duty apparel alert: Synthetic knitted leggings in 6104.63.20 stack 28.2% MFN + 7.5% List 4A + 12.5% 9903.05.31 = 48.2% total US duty from China.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 27.0,
        "wt": 0.28,
        "ship": 2.2,
        "ali": 13.5,
        "retail": 42.0,
        "belt": "Yiwu / Jinhua & Quanzhou Santoni Knitting Belt (义乌/泉州无缝针织产业带)",
        "kw": "无缝瑜伽裤 裸感蜜桃臀健身套装 源头工厂 来样定制",
        "answerFirstSummary": "In December 2026, synthetic nylon/spandex yoga leggings and seamless gym pants imported from China classify under HTS 6104.63.20 and carry a 48.2% combined US tariff: 28.2% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% Section 301 forced-labor surcharge (9903.05.31, effective July 24, 2026). Cotton-rich blends drop to ~36.2% combined duty.",
        "tariffArbitrage": {
            "headline": "Fiber-Blend Engineering: Synthetic (48.2%) vs. Cotton-Dominant (34.9%)",
            "body": "Apparel duty rates pivot on the fiber with the HIGHEST weight percentage (usually >50%). A 78% nylon / 22% spandex legging falls in synthetic 6104.63.20 at 48.2% total duty. Reformulating lounge sets to 60% combed cotton / 35% polyester / 5% elastane shifts classification to HTS 6104.62.20 (14.9% MFN + 7.5% + 12.5% = 34.9%)—a 13.3% duty reduction per unit! Note that sports bras sold together are priced separately on invoices (6212.10).",
            "rows": [
                ["Nylon/Spandex Seamless Leggings", "6104.63.20", "28.2% + 7.5% + 12.5% (9903.05.31)", "48.2%"],
                ["Cotton-Rich (>50% Cotton) Leggings", "6104.62.20", "14.9% + 7.5% + 12.5% (9903.05.31)", "34.9%"],
                ["High-Support Seamless Sports Bra", "6212.10.90", "16.9% + 7.5% + 12.5% (9903.05.31)", "36.9%"]
            ]
        },
        "complianceChecklist": [
            "Mandatory FTC Textile Labeling Act sewn tag (exact fiber % by weight, RN#, wash care symbols, and 'Made in China').",
            "UFLPA (Uyghur Forced Labor Prevention Act) risk screening: if using cotton-dominant blends, demand non-Xinjiang yarn traceability invoices & origin docs before shipment.",
            "Squat-proof GSM verification (260–310 GSM nylon 6.6 / Lycra) and ASTM D4966 pilling test to cut size/sheerness returns below 8%.",
            "Individual frosted zipper polybag with suffocation warning text if shipping to Amazon FBA."
        ],
        "factoryVettingTraps": [
            "Only plants running Italian Santoni SM8-TOP2 seamless circular knitting cylinders produce true seamless waistbands; check machine nameplate photos on live video.",
            "Yiwu stock-lot wholesalers sell irregular dye-lot seconds with inconsistent XS–XL stretch—always order graded size-set golden samples.",
            "Confirm customs invoicing splits 2-piece gym sets into itemized top (6212.10) and bottom (6104.63) unit values—bundle-only invoices trigger CBP valuation holds.",
            "Ask for dry/wet colorfastness checks on black, navy, and sage neon dyes before depositing 30%."
        ],
        "faqs": [
            ["What is the US tariff rate on Chinese yoga leggings in 2026?", "Synthetic knitted yoga leggings (nylon/polyester/spandex) classify under HTS 6104.63.20 and pay 48.2% combined duty from China as of December 2026: 28.2% MFN base + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31)."],
            ["How can activewear brands legally reduce the 48.2% legging tariff?", "Use a cotton-dominant blend (>50% cotton by weight) to move into HTS 6104.62.20 (34.9% total), provided your yarn carries documented non-Xinjiang traceability for UFLPA compliance. Selling 2-piece sets with itemized bra/top values also prevents applying 48.2% to the lower-duty top."],
            ["What is the real 1688 factory cost for seamless gym sets?", "Direct Yiwu and Quanzhou Santoni knitting mills quote ¥22–¥32 RMB ($3.28–$4.77 USD) for leggings alone, or ¥42–¥58 RMB for a matching 2-piece seamless set at 200–300 units per color."],
            ["Does China activewear still qualify for De Minimis under $800?", "No. Section 321 De Minimis duty-free entry ended globally on August 29, 2025. Direct-to-consumer TikTok/Shopify apparel orders from China must pay full 48.2% duty and MPF via formal or informal customs clearance."]
        ],
        "relatedSlugs": [
            "1688-travel-backpack-cosmetic-bag-hts-4202-tariff-guide",
            "1688-microfiber-cleaning-cloth-towel-hts-6307-calculator",
            "1688-camping-tent-outdoor-gear-hts-6306-tariff-calculator",
            "1688-pickleball-paddle-sports-hts-9506-sourcing-guide",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-to-amazon-fba-calculator"
        ]
    },
    {
        "slug": "1688-silicone-kitchenware-hts-3924-tariff-guide",
        "kind": "category",
        "category": "Kitchen & Drinkware",
        "productName": "Platinum Silicone Kitchenware & Drying Mats",
        "shortTitle": "Silicone Kitchenware HS 3924.10: 2026 Tariff Tool",
        "h1": "Silicone Kitchenware HTS 3924.10.40 & 2026 Tariff Calculator",
        "metaDescription": "Silicone kitchenware (HTS 3924.10.40) pays 23.4% China duty in Dec 2026 (3.4% + 7.5% + 12.5% 9903.05.31). Vet Yangjiang/Dongguan 1688 mold plants.",
        "hts": "3924.10.40",
        "htsLabel": "Tableware and kitchenware of plastics (incl. platinum-cured silicone)",
        "mfnBasePct": 3.4,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Plastic and silicone kitchenware under 3924.10.40 carries the full +12.5% July 24, 2026 forced-labor surcharge (9903.05.31), bringing total China duty to 23.4%.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 11.5,
        "wt": 0.38,
        "ship": 2.2,
        "ali": 8.5,
        "retail": 19.99,
        "belt": "Yangjiang & Dongguan Silicone Cluster (广东阳江/东莞食品级硅胶餐厨具产业带)",
        "kw": "食品级铂金硅胶沥水垫 空气炸锅硅胶烤盘 源头工厂",
        "answerFirstSummary": "In December 2026, silicone kitchenware—including air fryer liners, spatulas, ice molds, and dish drying mats—imported from China classifies under HTS 3924.10.40 and carries a 23.4% combined US tariff: 3.4% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% Section 301 forced-labor duty (9903.05.31, effective July 24, 2026).",
        "tariffArbitrage": {
            "headline": "Watch Utensil Sets With Stainless Cores (7323 = 27.0% Sec 232) vs. Pure Silicone (23.4%)",
            "body": "All-silicone drying mats and air fryer baskets clear cleanly at 23.4% under 3924.10.40. Adding heavy stainless-steel tongs, whisks, or metal-handled spatulas inside a kitchen set triggers essential-character review under 7323.93.00 (27.0% incl. Sec 232) or 8215 tableware sets. Keep food-grade silicone mats separate from steel-core utensils when shipping high-volume replenishment SKUs.",
            "rows": [
                ["Pure Silicone Air Fryer Liner / Mat", "3924.10.40", "3.4% + 7.5% + 12.5% (9903.05.31)", "23.4%"],
                ["Silicone Baking Mold (Ovenware)", "3924.10.40", "3.4% + 7.5% + 12.5% (9903.05.31)", "23.4%"],
                ["Stainless Tongs / Metal Utensil", "7323.93.00", "2.0% + 25.0% (Sec 232) + 0% (9903.05.90)", "27.0%"]
            ]
        },
        "complianceChecklist": [
            "FDA 21 CFR 177.2600 rubber/silicone extraction test report (both distilled water and 50% ethanol reflux) from SGS/Intertek/TUV.",
            "German LFGB certification (optional upgrade) if selling into EU/UK or positioning as premium odorless platinum-cured silicone.",
            "Heat-resistance test certificate (230°C / 446°F for 4 hours) for air fryer liners and baking sheets to avoid warping/melting complaints.",
            "Pinch test verification on sample arrival: true platinum-cured silicone stays clear/colored when twisted hard; peroxide-filled cheap silicone turns chalky white."
        ],
        "factoryVettingTraps": [
            "Dongguan and Yangjiang dominate food-grade compression molding (油压硫化成型); Yiwu resellers often hide non-food-grade industrial scrap silicone diluted with white silica filler.",
            "Ask whether molds use solid platinum curing agents (铂金硫化) vs. cheap peroxide agents that emit pungent chemical odors during first oven heating.",
            "Confirm secondary oven post-curing (二次硫化 4 hours @ 200°C)—factories cutting this corner ship sticky, smelly air fryer liners that fail Amazon QC reviews.",
            "Inspect mold parting lines on fluted mats; thin flash flaps tear during customer washing unless trimmed by cryogenic or manual de-flashing."
        ],
        "faqs": [
            ["What is the US tariff on silicone kitchenware from China in 2026?", "Silicone air fryer liners, dish drying mats, spatulas, and ice cube trays fall under HTS 3924.10.40 and pay 23.4% total China duty as of December 2026 (3.4% MFN + 7.5% List 4A + 12.5% 9903.05.31)."],
            ["How do I check if a 1688 factory uses real food-grade platinum silicone?", "Run the physical pinch test: twist a thick wall tightly—if it turns milky white, it contains cheap silica filler rather than pure silicone. Also demand an FDA 21 CFR 177.2600 lab test PDF showing the factory's exact legal name and verify the certificate number online."],
            ["Are baby silicone plates taxed at the same rate as adult kitchenware?", "Yes—both classify under HTS 3924.10.40 (23.4% total China duty), but baby feeding products additionally require mandatory CPSC Children's Product Certificate (CPC) and ASTM F963/CPSIA third-party lab testing."],
            ["Does Matson Sea DDP beat Air DDP for silicone drying mats?", "Yes. At 0.35–0.50 kg per unit, switching from Air DDP ($5.80/kg) to Matson Sea DDP ($2.20/kg) saves $1.26–$1.80 per unit—usually offsetting the entire July 2026 tariff increase."]
        ],
        "relatedSlugs": [
            "1688-baby-silicone-feeding-set-hts-3924-sourcing",
            "1688-ceramic-coffee-mug-tableware-hts-6912-tariff-guide",
            "1688-stainless-steel-tumbler-hts-7323-sourcing",
            "1688-portable-espresso-coffee-maker-hts-8516-sourcing",
            "1688-acrylic-desk-organizer-hts-3926-sourcing",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-baby-silicone-feeding-set-hts-3924-sourcing",
        "kind": "category",
        "category": "Baby & Toys",
        "productName": "Baby Silicone Suction Feeding Set (CPC)",
        "shortTitle": "Baby Silicone Set HS 3924.10: 2026 Tariff & CPC Tool",
        "h1": "Baby Silicone Feeding Set HTS 3924.10 & CPC Compliance Calculator",
        "metaDescription": "Baby silicone feeding sets (HTS 3924.10.40) pay 23.4% China duty in Dec 2026 + mandatory CPC/ASTM F963. Model Dongguan 1688 EXW and lab amortization.",
        "hts": "3924.10.40",
        "htsLabel": "Plastic/silicone tableware for infant & toddler feeding (requires CPC)",
        "mfnBasePct": 3.4,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Infant tableware under 3924.10.40 pays 23.4% total China duty (3.4% MFN + 7.5% List 4A + 12.5% 9903.05.31). Remember to amortize ~$600–$1,200 CPC lab testing across starter batch size.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 19.5,
        "wt": 0.42,
        "ship": 2.2,
        "ali": 11.2,
        "retail": 29.99,
        "belt": "Dongguan & Shenzhen Maternal/Infant Silicone Belt (东莞/深圳母婴硅胶制品产业带)",
        "kw": "食品级铂金硅胶辅食碗 宝宝吸盘餐盘围兜套装 东莞源头工厂",
        "answerFirstSummary": "In December 2026, baby silicone suction plates, bibs, and spoon sets imported from China classify under HTS 3924.10.40 and carry a 23.4% combined US tariff (3.4% MFN + 7.5% List 4A + 12.5% 9903.05.31). Beyond duties, US sellers MUST pass CPSC-accepted third-party CPSIA/ASTM F963 testing and issue a Children's Product Certificate (CPC) before Amazon allows live listings.",
        "tariffArbitrage": {
            "headline": "Bundled Wood + Silicone Spoons Stay 3924.10 Unless Sold as Separate Cutlery",
            "body": "A 6-piece feeding box combining a silicone suction plate, bowl, bib, straw cup, and beechwood-handle spoon normally clears as a tabletop set under 3924.10.40 (23.4%). Watch out if packing silicone pacifiers (3926.90.99 / 4014) or teethers classified as toys (9503.00 = 20.0%)—mixing pacifier clips triggers separate CPSC 16 CFR 1511 small-parts and cord-length recalls.",
            "rows": [
                ["Silicone Suction Plate/Bowl/Bib Set", "3924.10.40", "3.4% + 7.5% + 12.5% (9903.05.31)", "23.4%"],
                ["Silicone Teething Toy (Standalone)", "9503.00.00", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Stainless Toddler Cutlery Set", "8215.20.00", "Varying + 25% (List 3) + 12.5%", "37.5%+"]
            ]
        },
        "complianceChecklist": [
            "Mandatory CPSC-accepted lab report covering CPSIA Lead (<100 ppm substrate / <90 ppm coating), Phthalates (8 regulated types <0.1%), and ASTM F963 physical/mechanical safety.",
            "Children's Product Certificate (CPC) drafted by the US importer listing exact batch tracking code, testing lab ID, and manufacturing date/city.",
            "FDA 21 CFR 177.2600 food-contact safety report for every colored pigment masterbatch—test each distinct color SKU, not just ivory!",
            "Permanent CPSIA tracking label molded into the underside of the suction plate & printed on retail box (15 U.S.C. § 2063(a)(5))."
        ],
        "factoryVettingTraps": [
            "Many 1688 listings share one factory's FDA certificate for natural clear silicone—Amazon strictly rejects certificates that fail to match your brand SKU, color, and importer name.",
            "Check suction-base release tab thickness: cheap molds collapse flat and fail to adhere to highchair trays, driving 25%+ refund rates.",
            "If adding beechwood-handled spoons, require food-safe beeswax/unfinished food-grade wood with zero lacquer flake risk and pull-force testing on the wood-silicone joint.",
            "Inspect packaging: dust-magnet matte silicone picks up cardboard lint instantly unless wrapped in anti-static frosted zip bags."
        ],
        "faqs": [
            ["What is the US tariff on baby silicone feeding sets from China in 2026?", "Silicone suction plates, bowls, bibs, and sippy cups classify under HTS 3924.10.40 and carry 23.4% total duty from China in December 2026 (3.4% MFN + 7.5% List 4A + 12.5% 9903.05.31)."],
            ["Can I sell on Amazon US using my 1688 supplier's CPC certificate?", "No. Under US law and Amazon policy, the US importer of record or domestic brand owner must issue the CPC referencing CPSC-accepted third-party lab testing on the exact SKU and colors being sold."],
            ["How much does CPC testing cost per baby silicone color?", "Expect $500–$1,100 per base material/shape group at CPSC-accredited labs in Shenzhen/Dongguan (SGS, Intertek, STC, Eurofins). Grouping neutral earth-tone pigment sets in one test plan significantly lowers cost per unit."],
            ["What is the difference between HTS 3924.10 and silicone teether HTS 9503.00?", "Feeding plates, bibs, and training cups belong in 3924.10.40 (23.4%), whereas infant rattle/teething toys fall under 9503.00.00 (20.0% China duty in Dec 2026 after 9903.05.31)."]
        ],
        "relatedSlugs": [
            "1688-silicone-kitchenware-hts-3924-tariff-guide",
            "1688-wooden-montessori-toys-hts-9503-tariff-calculator",
            "1688-plush-toys-stuffed-animals-hts-9503-sourcing",
            "1688-bamboo-home-storage-organizer-hts-4420-sourcing",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-portable-espresso-coffee-maker-hts-8516-sourcing",
        "kind": "category",
        "category": "Coffee & Small Appliances",
        "productName": "Portable USB-C Electric Espresso Maker",
        "shortTitle": "Portable Espresso HS 8516.71: 2026 Tariff Calculator",
        "h1": "Portable Espresso Maker HTS 8516.71.00 Tariff Calculator (2026)",
        "metaDescription": "Portable electric espresso makers (HTS 8516.71.00) pay 23.7% China duty in Dec 2026 (3.7% + 7.5% + 12.5%). Compare Shunde EXW & UL/UN38.3 costs.",
        "hts": "8516.71.00",
        "htsLabel": "Electrothermic domestic coffee or tea makers",
        "mfnBasePct": 3.7,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Electrothermic coffee makers (8516.71.00) are subject to the July 24, 2026 forced-labor surcharge (+12.5%, 9903.05.31), bringing total China duty to 23.7%.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 88.0,
        "wt": 0.75,
        "ship": 2.2,
        "ali": 31.0,
        "retail": 64.0,
        "belt": "Shunde, Foshan Small Appliance Capital (广东佛山顺德小家电产业带)",
        "kw": "便携式意式咖啡机 车载电动源头厂家",
        "answerFirstSummary": "In December 2026, portable USB-C electric espresso makers with built-in water heaters imported from China classify under HTS 8516.71.00 and pay 23.7% combined US duty: 3.7% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor duty (9903.05.31). Cold-water pump-only versions without heaters shift to HTS 8424/8413 or 8509.",
        "tariffArbitrage": {
            "headline": "Heated Espresso Maker (8516.71 = 23.7%) vs. Electric Grinder (8509.40 = 16.7%)",
            "body": "If building a portable coffee bundle, note that an electric burr grinder under 8509.40.00 (List 4B = 0%) pays only 16.7% total China duty, while a heated espresso maker pays 23.7% and a manual hand grinder under 8210.00.00 pays 41.2%! Never ship a manual grinder and espresso maker under a single vague 'coffee kit' invoice line—itemize each SKU accurately.",
            "rows": [
                ["USB-C Heated Espresso Maker", "8516.71.00", "3.7% + 7.5% + 12.5% (9903.05.31)", "23.7%"],
                ["Electric Burr Coffee Grinder", "8509.40.00", "4.2% + 0.0% (List 4B) + 12.5%", "16.7%"],
                ["Manual Hand Coffee Grinder", "8210.00.00", "3.7% + 25.0% (List 3) + 12.5%", "41.2%"]
            ]
        },
        "complianceChecklist": [
            "UN38.3 lithium-ion battery report (typically 3×18650 / 7,500mAh cells) + current MSDS for DG ocean/air booking.",
            "UL 1082 / ETL safety compliance for household electric coffee makers & thermal-cutoff dry-boil protection.",
            "FCC Part 15 Subpart B (unintentional radiator) declaration for PWM heating controller PCB.",
            "FDA food-contact testing (LFGB/FDA 21 CFR) for 304 steel boiler, silicone O-rings, and Tritan water reservoir."
        ],
        "factoryVettingTraps": [
            "Shunde (Foshan) & Ningbo Cixi house China's true injection-plus-pump appliance makers; Shenzhen trading shops resell Shunde units with ¥25–¥40 markup.",
            "Verify real extraction pressure on a pressure gauge video (15–20 bar rated pump vs. real 9–12 bar extraction curve)—cheap pumps choke on fine espresso grinds.",
            "Check heating speed claim: true 3×18650 packs boil 60ml cold water in 3–5 minutes for ~4 shots; single-cell ¥55 knockoffs only keep warm water hot.",
            "Confirm spare silicone O-ring gaskets and Nespresso/ground adapter baskets are packed in the box to slash 90-day Amazon defects."
        ],
        "faqs": [
            ["What is the US tariff on portable espresso makers from China in 2026?", "Electrothermic coffee makers (with internal heating elements) classify under HTS 8516.71.00 and pay 23.7% combined US duty from China in December 2026 (3.7% MFN + 7.5% List 4A + 12.5% 9903.05.31)."],
            ["Is sea freight better than air DDP for battery-powered espresso makers?", "Yes. Because 7,500mAh lithium packs carry DG air-freight surcharges ($7.50–$9.50/kg), DG Matson Sea DDP ($2.40–$2.90/kg) cuts landed freight by ~$3.50–$4.80 per 0.75 kg unit."],
            ["Does a portable espresso maker need UL certification for Amazon US?", "Yes—Amazon frequently flags heated kitchen appliances for UL 1082 or equivalent NRTL (ETL/CSA) test reports before unlocking FBA replenishment. Confirm your Shunde factory holds an active report rather than an expired CB draft."],
            ["Which Chinese city produces genuine 1688 portable coffee makers?", "Shunde District in Foshan (Guangdong) and Cixi (Zhejiang) lead China's small kitchen appliance manufacturing. Filter 1688 for '生产/研发/注塑' license terms and verify internal assembly-line pressure testing."]
        ],
        "relatedSlugs": [
            "1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage",
            "1688-ceramic-coffee-mug-tableware-hts-6912-tariff-guide",
            "1688-stainless-steel-tumbler-hts-7323-sourcing",
            "1688-pet-grooming-vacuum-appliance-hts-8509-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-ceramic-coffee-mug-tableware-hts-6912-tariff-guide",
        "kind": "category",
        "category": "Kitchen & Drinkware",
        "productName": "Ceramic Coffee Mug & Matcha Bowl Set",
        "shortTitle": "Ceramic Mug HS 6912.00: 2026 US Tariff Calculator",
        "h1": "Ceramic Coffee Mug & Matcha Set HTS 6912.00 Tariff Calculator (2026)",
        "metaDescription": "Ceramic mugs & matcha sets (HTS 6912.00.44 / .48) pay 22.3%–30.0% China duty in Dec 2026 incl. 9903.05.31. Model Chaozhou/Dehua 1688 landed costs.",
        "hts": "6912.00.44",
        "htsLabel": "Ceramic tableware/kitchenware other than porcelain (stoneware mugs & bowls)",
        "mfnBasePct": 10.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Ceramic stoneware mugs (6912.00.44) stack 10.0% MFN + 7.5% List 4A + 12.5% 9903.05.31 = 30.0%. Note: porcelain/china alternatives under 6911.10 or 6912.00.48.10 carry lower MFN rates (e.g. 9.8% / 22.3% total on List 4B!).",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 17.0,
        "wt": 0.62,
        "ship": 2.2,
        "ali": 9.2,
        "retail": 29.99,
        "belt": "Chaozhou (Guangdong) & Dehua (Fujian) Ceramic Capital (广东潮州/福建德化陶瓷产业带)",
        "kw": "创意手捏陶瓷马克杯 日式抹茶碗套装 潮州源头工厂",
        "answerFirstSummary": "In December 2026, stoneware coffee mugs imported from China classify under HTS 6912.00.44 and pay 30.0% combined US duty: 10.0% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor surcharge (9903.05.31). By contrast, Dehua porcelain-style matcha sets classified under HTS 6912.00.48.10 (List 4B 0%) pay 22.3% total—a 7.7% rate difference.",
        "tariffArbitrage": {
            "headline": "Stoneware 6912.00.44 (30.0%) vs. 6912.00.48.10 Matcha Sets (22.3%)",
            "body": "US ceramic duty depends heavily on water absorption % (vitreous china/porcelain vs. earthenware/stoneware), piece count, and whether the set is sold for a fixed retail value threshold. Standard mugs under 6912.00.44 pay 10.0% + 7.5% + 12.5% = 30.0%. Matcha bowl sets (chawan + bamboo whisk) verified under 6912.00.48.10 enjoy 0% legacy Sec 301 List 4B and total 22.3% (9.8% MFN + 12.5% 9903.05.31).",
            "rows": [
                ["Stoneware Coffee Mug", "6912.00.44", "10.0% + 7.5% + 12.5% (9903.05.31)", "30.0%"],
                ["Dehua Ceramic Matcha Bowl Set", "6912.00.48.10", "9.8% + 0.0% (List 4B) + 12.5%", "22.3%"],
                ["Decorative Porcelain Figurine", "6913.10.50", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"]
            ]
        },
        "complianceChecklist": [
            "FDA CPG 7117.06 (Cadmium) & 7117.07 (Lead) leach testing for glazed interior surfaces—critical for matte reactive glazes and red/yellow rim paints.",
            "California Prop 65 lip-and-rim leach limit compliance (<0.5 ppm lead), especially on vintage speckled mugs.",
            "ISTA-3A 1.2-meter corner drop packaging certification: molded EPE foam or double-corrugated honeycomb sleeves cut Amazon breakage from 11% to <1%.",
            "Microwave & dishwasher thermal-shock test confirmation (avoid gold electroplated rims if advertising microwave-safe!)."
        ],
        "factoryVettingTraps": [
            "Chaozhou (Guangdong) dominates high-volume hotel/coffee mugs; Dehua (Fujian) wins white-porcelain tea and matcha gift sets; Jingdezhen excels at small-batch artistic glazes.",
            "Verify kiln-firing temperature (≥1,250°C stoneware vs. low-fire earthenware) because under-fired glazes craze and leak moisture into microwave cracks.",
            "Always factor inner EPE foam carton dimensions—protective ceramic boxes inflate ocean CBM by 35–50% if left unnested.",
            "Request glaze-batch photos before full firing; reactive kiln glazes shift color noticeably between summer humidity and winter runs."
        ],
        "faqs": [
            ["What is the US tariff on ceramic coffee mugs from China in 2026?", "Stoneware coffee mugs under HTS 6912.00.44 pay 30.0% combined duty from China as of December 2026 (10.0% MFN + 7.5% List 4A + 12.5% 9903.05.31)."],
            ["How does a Dehua ceramic matcha set pay 7.7% less duty?", "Eligible ceramic tableware lines under HTS 6912.00.48.10 carry a 9.8% MFN base and sit on Section 301 List 4B (0% legacy tariff), paying only the +12.5% 9903.05.31 surcharge = 22.3% total."],
            ["Do ceramic mugs imported from China need FDA testing?", "Yes. FDA actively inspects ceramicware glazes for leachable lead and cadmium under CPG 7117.06/7117.07. Never import brightly colored or matte artisan glazes without a current SGS/Intertek heavy-metal leach report."],
            ["Why is sea freight mandatory for ceramic mugs?", "At 0.55–0.75 kg packed weight per mug, Air DDP ($5.80/kg) adds ~$3.60+ per mug. Ocean Matson/LCL DDP ($2.20/kg) drops unit freight to ~$1.36, keeping landed cost viable under $30 retail."]
        ],
        "relatedSlugs": [
            "1688-portable-espresso-coffee-maker-hts-8516-sourcing",
            "1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage",
            "1688-stainless-steel-tumbler-hts-7323-sourcing",
            "1688-silicone-kitchenware-hts-3924-tariff-guide",
            "1688-custom-packaging-gift-boxes-hts-4819-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-magsafe-phone-case-charger-hts-8504-sourcing",
        "kind": "category",
        "category": "Electronics & Wearables",
        "productName": "MagSafe 3-in-1 Charger & Qi2 Wireless Stand",
        "shortTitle": "MagSafe Charger HS 8504.40: 2026 Tariff Calculator",
        "h1": "MagSafe Charger HTS 8504.40.85 & 2026 China Tariff Calculator",
        "metaDescription": "Wireless chargers & static converters (HTS 8504.40.85) pay 37.5% China duty in Dec 2026 (0% + 25% List 3 + 12.5%). Compare Shenzhen Qi2 EXW costs.",
        "hts": "8504.40.85",
        "htsLabel": "Static converters (wireless charging pads, Qi2/MagSafe & GaN USB-C adapters)",
        "mfnBasePct": 0.0,
        "sec301ListPct": 25.0,
        "sec301ListCode": "9903.88.03 (List 3)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Verify exact 10-digit subheading! Per CBP/HTS Hero Dec 2026 filings, 8504.40.85 pays 37.5% (0% + 25% List 3 + 12.5% 9903.05.31) unless an explicit Note 52(b) / 9903.05.86 telecom static-converter exemption is confirmed by your customs broker.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "stressTestExtraPct": -12.5,
        "stressTestLabel": "Apply Potential 9903.05.86 Exemption (-12.5%)",
        "rmb": 32.0,
        "wt": 0.22,
        "ship": 5.8,
        "ali": 13.8,
        "retail": 29.99,
        "belt": "Shenzhen Bao'an & Dongguan 3C Magnetic Cluster (深圳宝安/东莞3C磁吸产业带)",
        "kw": "三合一折叠磁吸无线充 Qi2认证 磁吸手机壳 深圳源头工厂",
        "answerFirstSummary": "In December 2026, MagSafe/Qi2 wireless chargers and GaN USB-C power adapters imported from China classify under HTS 8504.40.85 and face up to 37.5% combined US duty: 0.0% MFN base, 25.0% Section 301 List 3 (9903.88.03), and 12.5% forced-labor duty (9903.05.31). Confirm with your broker whether specific telecom/ADP power supplies qualify for U.S. Note 52(b) relief under 9903.05.86 (25.0%).",
        "tariffArbitrage": {
            "headline": "Separate Phone Cases (3926.90) From Wireless Chargers (8504.40 = 37.5%)",
            "body": "A polycarbonate/TPU MagSafe phone case with passive N52 magnets is NOT an electrical converter—it belongs in Chapter 39 (3926.90.99, 5.3% MFN + 7.5% List 4A + 12.5% 9903.05.31 = 25.3%), saving 12.2% vs. 8504.40.85 (37.5%). Also note that bundled USB-C charging cables shipped separately may trigger April 2026 Section 232 copper derivative review.",
            "rows": [
                ["Qi2 / 3-in-1 Wireless Charger", "8504.40.85", "0.0% + 25.0% (List 3) + 12.5%", "37.5%"],
                ["Same Charger (If 9903.05.86 Applies)", "8504.40.85*", "0.0% + 25.0% + 0.0% (Broker Verify)", "25.0%"],
                ["Passive MagSafe Phone Case (TPU/PC)", "3926.90.99", "5.3% + 7.5% + 12.5% (9903.05.31)", "25.3%"]
            ]
        },
        "complianceChecklist": [
            "FCC Part 18 (inductive wireless power transfer) & Part 15 Subpart B test reports—Amazon routinely suspends uncertified Qi chargers.",
            "Official WPC Qi2 Member Certificate check (search the Wireless Power Consortium database by exact model number) before printing 'Qi2 Certified' on boxes.",
            "UL 62368-1 thermal/short-circuit protection report and FOD (Foreign Object Detection) coil verification to stop coin-overheating fires.",
            "Confirm trademark safety: never print Apple 'MagSafe' or MFi logos without licensing—use 'Magnetic Wireless Charger (Compatible with MagSafe)' wording."
        ],
        "factoryVettingTraps": [
            "Fake 'Qi2' listings dominate 1688: suppliers put '支持Qi2' in titles for 7.5W legacy coils that overheat iPhones—demand live WPC ID screenshot and 15W thermal camera video.",
            "True Bao'an factories cast aluminum housings and wind copper coils in-house; Huaqiangbei stalls simply box 3rd-party PCBA boards and disappear after RMA failures.",
            "Check magnet array grade (N52 vs. N35): weak N35 rings drop phones off nightstand stands and trigger immediate 1-star returns.",
            "Ask if wall PD 30W adapter is included in the ¥32 quote—most factories quote USB-C cable only, adding ¥11–¥16 if you need a UL-listed brick."
        ],
        "faqs": [
            ["What is the US tariff on MagSafe wireless chargers from China in Dec 2026?", "Static converters and wireless charging stands under HTS 8504.40.85 carry 0.0% MFN base + 25.0% Section 301 List 3 + 12.5% forced-labor duty (9903.05.31) = 37.5% total in standard filings. Ask a licensed broker to verify eligibility under Note 52(b) / 9903.05.86 for ADP/telecom-dedicated models."],
            ["How are passive MagSafe phone cases taxed vs. chargers?", "Plastic/silicone MagSafe phone cases without charging circuitry classify under HTS 3926.90.99 (~25.3% total China duty in Dec 2026), 12.2% lower than powered wireless charging stands."],
            ["What FCC compliance rule applies to wireless chargers?", "Inductive wireless power transfer pads fall under FCC Part 18 (ISM equipment) plus RF exposure rules. Obtain the formal lab report and FCC ID / SDoC from your Shenzhen factory before booking Air DDP."],
            ["Why does a real 15W Qi2 charger cost ¥45–¥68 on 1688 instead of ¥18?", "Official WPC Qi2 MPP modules require licensed security authentication chips, N52 magnet rings, and multi-layer shielding PCBs. Listings under ¥25 are almost always uncertified 5W–7.5W coils."]
        ],
        "relatedSlugs": [
            "1688-smart-watch-fitness-tracker-hts-8517-tariff-guide",
            "1688-bluetooth-earbuds-audio-hts-8518-tariff-calculator",
            "1688-car-dashcam-auto-accessories-hts-8525-calculator",
            "1688-led-neon-sign-lighting-hts-9405-tariff-guide",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-pet-grooming-vacuum-appliance-hts-8509-calculator",
        "kind": "category",
        "category": "Pet Supplies",
        "productName": "Pet Grooming Vacuum & Electric Scrubber",
        "shortTitle": "Pet Grooming Vacuum HS 8509.80: 2026 Duty Calculator",
        "h1": "Pet Grooming Vacuum HTS 8509.80.50 & 2026 Tariff Calculator",
        "metaDescription": "Motorized pet grooming vacuums (HTS 8509.80.50) pay 41.4% China duty in Dec 2026 (3.9% + 25% List 3 + 12.5%). Model Suzhou/Cixi 1688 landed profit.",
        "hts": "8509.80.50",
        "htsLabel": "Other electromechanical domestic appliances with self-contained electric motor",
        "mfnBasePct": 3.9,
        "sec301ListPct": 25.0,
        "sec301ListCode": "9903.88.03 (List 3)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Electromechanical home/pet appliances under 8509.80.50 carry List 3 (25%) plus the July 24, 2026 forced-labor tariff (+12.5%, 9903.05.31)—hitting 41.4% total duty from China.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 145.0,
        "wt": 2.1,
        "ship": 2.2,
        "ali": 46.0,
        "retail": 89.0,
        "belt": "Suzhou & Cixi Vacuum Appliance Cluster (苏州/慈溪清洁小家电产业带)",
        "kw": "宠物吸毛器理发一体机 电动清洁刷 超级工厂",
        "answerFirstSummary": "In December 2026, motorized pet grooming vacuums and electric spin scrubbers imported from China classify under HTS 8509.80.50 and pay 41.4% combined US duty: 3.9% Column 1 MFN base, 25.0% Section 301 List 3 (9903.88.03), and 12.5% forced-labor duty (9903.05.31). Compare carefully against HTS 8508.11 vacuum cleaners (12.5% total!) if suction is the sole primary function.",
        "tariffArbitrage": {
            "headline": "28.9% Swing: Vacuum Cleaner (8508.11 = 12.5%?) vs. Multi-Tool 8509.80 (41.4%)",
            "body": "Traditional standalone dry vacuum cleaners ≤1,500W classify under HTS 8508.11.00 (0% MFN + List 4B 0% + 12.5% 9903.05.31 = 12.5% total—verify current CBP ruling!). However, adding powered hair clippers, deshedding blades, and nail grinders shifts multi-tool kits into 8509.80.50 (41.4%). Never guess—seek a CBP Binding Ruling before paying 41.4% on containers of pure vacuum units.",
            "rows": [
                ["Pet Grooming Vacuum + Clipper Kit", "8509.80.50", "3.9% + 25.0% (List 3) + 12.5%", "41.4%"],
                ["Electric Food/Coffee Grinder", "8509.40.00", "4.2% + 0.0% (List 4B) + 12.5%", "16.7%"],
                ["Standalone Vacuum ≤1500W (Ruling)", "8508.11.00", "0.0% + 0.0% (List 4B) + 12.5%", "12.5%"]
            ]
        },
        "complianceChecklist": [
            "UL 1017 / ETL household vacuum cleaner electrical safety listing for 120V/60Hz North American NEMA 1-15P plug units.",
            "Noise decibel test certificate (target ≤ 55–60 dB at Eco mode)—dogs bolt if motor whine exceeds 72 dB.",
            "HEPA H13 replacement filter availability & spare blade pack included for recurring Amazon Subscribe & Save revenue.",
            "Patent clearance screening against Neakasa / Oneisall design patents before ordering color-matched retail cartons."
        ],
        "factoryVettingTraps": [
            "Suzhou (Jiangsu) houses China's largest vacuum motor plants (e.g., OEM hubs exporting to major US brands); Cixi (Ningbo) wins mid-range spin scrubbers and mini vacs.",
            "Check actual motor specs: brushed aluminum-coil motors overheat and smell like burning insulation after 20 minutes—insist on copper-wound or BLDC brushless motors.",
            "Verify clipper head battery vs. wired power design: cordless detachable clippers add UN38.3 DG ocean freight paperwork.",
            "Watch volumetric weight! A 2.1 kg box with hollow hose packaging can bill as 4.2 kg volumetric unless hose coils neatly inside the dustbin cavity."
        ],
        "faqs": [
            ["What is the US China tariff on pet grooming vacuums in 2026?", "Multi-attachment pet grooming vacuums under HTS 8509.80.50 carry 41.4% combined China duty as of December 2026: 3.9% MFN base + 25.0% Section 301 List 3 + 12.5% forced-labor duty (9903.05.31)."],
            ["Could a pet vacuum qualify for lower duty under HTS 8508.11?", "Possibly if it is strictly a vacuum cleaner without powered clipping heads. HTS 8508.11.00 carries 0% MFN and List 4B (0% legacy 301), leaving only 12.5% under 9903.05.31. Always obtain a licensed broker opinion or CBP Binding Ruling before declaring 8508."],
            ["How much margin remains at $89 retail after a 41.4% tariff?", "At ¥145 EXW ($21.61 USD), 41.4% duty adds $8.95/unit, and sea DDP adds ~$5.19/unit (total landed ~$35.75). After $11.37 channel/FBA fees, you clear ~$41.88/unit—proof that Matson Sea DDP is essential on heavy appliances."],
            ["What certifications do 120V pet vacuums need for Amazon US?", "Expect Amazon to require NRTL safety testing (UL 1017 or ETL equivalent), FCC Part 15B EMC reports, and proper 120V/60Hz plug markings."]
        ],
        "relatedSlugs": [
            "1688-pet-products-dog-collar-hts-4201-tariff-calculator",
            "1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage",
            "1688-portable-espresso-coffee-maker-hts-8516-sourcing",
            "china-section-301-tariff-hts-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-acrylic-desk-organizer-hts-3926-sourcing",
        "kind": "category",
        "category": "Home & Organization",
        "productName": "Acrylic Desk & Magnetic Makeup Organizer",
        "shortTitle": "Acrylic Organizer HS 3926.10: 2026 Tariff Calculator",
        "h1": "Acrylic Desk Organizer HTS 3926.10.00 & 2026 Tariff Calculator",
        "metaDescription": "Acrylic office & desk organizers (HTS 3926.10.00) pay 23.9% China duty in Dec 2026 (3.9% + 7.5% + 12.5%). Vet Ningbo/Yiwu PMMA injection plants.",
        "hts": "3926.10.00",
        "htsLabel": "Office or school supplies of plastics (desk organizers, pen holders, acrylic trays)",
        "mfnBasePct": 3.9,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Plastic/acrylic office organizers under 3926.10.00 stack 3.9% MFN + 7.5% List 4A + 12.5% forced-labor surcharge (9903.05.31) = 23.9% total China duty.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 24.0,
        "wt": 0.45,
        "ship": 2.2,
        "ali": 11.5,
        "retail": 36.0,
        "belt": "Ningbo & Yiwu Injection Molding Belt (浙江宁波/义乌亚克力与注塑收纳产业带)",
        "kw": "磁吸桌面收纳盒 亚克力化妆品收纳 源头工厂",
        "answerFirstSummary": "In December 2026, clear acrylic desk organizers, magnetic modular storage boxes, and office supply caddies imported from China classify under HTS 3926.10.00 and pay 23.9% combined US duty: 3.9% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor duty (9903.05.31). Makeup-only bedroom organizers may shift to 3926.90.99 (25.3%).",
        "tariffArbitrage": {
            "headline": "Office Organizer (3926.10 = 23.9%) vs. General Plastic (3926.90.99 = 25.3%)",
            "body": "Desktop supply holders explicitly designed for pens, documents, or stationery qualify under 3926.10.00 (23.9%). General household plastic articles (e.g., bathroom vanity trays) fall in 3926.90.99 (5.3% MFN + 7.5% + 12.5% = 25.3%), while standalone plastic vanity boxes with hinged latches sometimes fall in 3923.10 (23.0%). Keep commercial invoice wording tied to the true end-use design.",
            "rows": [
                ["Acrylic Office Desk Organizer", "3926.10.00", "3.9% + 7.5% + 12.5% (9903.05.31)", "23.9%"],
                ["Plastic Storage Box / Display Case", "3923.10.90", "3.0% + 7.5% + 12.5% (9903.05.31)", "23.0%"],
                ["General Plastic Makeup Organizer", "3926.90.99", "5.3% + 7.5% + 12.5% (9903.05.31)", "25.3%"]
            ]
        },
        "complianceChecklist": [
            "Drop-corner shatter test (ISTA-1A/3A): PMMA acrylic cracks easily on rigid corners unless cushioned with 15mm EPS foam.",
            "Virgin PMMA vs. recycled PS yellowing check: demand optical-clarity material sheet declaration so clear trays do not turn cloudy green.",
            "Strong peel-away protective film check—verify dust-free assembly rooms to avoid micro-scratches visible under studio lighting.",
            "Magnetic drawer safety warning if using detached small neodymium discs in rooms with children."
        ],
        "factoryVettingTraps": [
            "Ningbo Cixi & Yuyao hold massive vertical injection molding plants (200T–600T presses); Guangdong Shenzhen acrylic shops laser-cut glued sheets that crack along seams.",
            "Notice price gaps between PS (polystyrene, brittle, ¥11–¥16) and true PMMA acrylic (crystal clear, ¥22–¥32)—always compare weight in grams and drop-test before scaling.",
            "Nested stackable sets slash ocean freight CBM by 40% compared to pre-assembled drawer towers.",
            "Inspect glue-free ultrasonic welds vs. manual solvent gluing—manual glue leaves hazy vapor marks inside corners."
        ],
        "faqs": [
            ["What is the US tariff on acrylic desk organizers from China in 2026?", "Office/desk organizers under HTS 3926.10.00 pay 23.9% total US duty from China as of December 2026: 3.9% MFN base + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31)."],
            ["Is acrylic makeup storage taxed differently than desk storage?", "Yes. Non-office plastic household organizers often classify under HTS 3926.90.99 at 25.3% total duty (5.3% MFN + 7.5% List 4A + 12.5% 9903.05.31)—just 1.4% higher than 3926.10.00."],
            ["How do I tell cheap PS plastic from true acrylic (PMMA)?", "True acrylic is denser, resists hairline scratches, does not flex milky white, and produces crisp crystal edges. Ask the factory for exact raw resin grade (PMMA vs. GPPS) in the RMB proforma invoice."],
            ["What freight mode works best for bulky clear organizers?", "Always use Matson Sea DDP ($2.20/kg) with nested protective foam packs. Hollow acrylic cubes suffer punishing volumetric air weights ($6–$9/unit on Air DDP)."]
        ],
        "relatedSlugs": [
            "1688-bamboo-home-storage-organizer-hts-4420-sourcing",
            "1688-custom-packaging-gift-boxes-hts-4819-calculator",
            "1688-silicone-kitchenware-hts-3924-tariff-guide",
            "1688-to-amazon-fba-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-bamboo-home-storage-organizer-hts-4420-sourcing",
        "kind": "category",
        "category": "Home & Organization",
        "productName": "Moso Bamboo Drawer Organizer & Wrap Dispenser",
        "shortTitle": "Bamboo Organizer HS 4420.90: 2026 Tariff Calculator",
        "h1": "Bamboo Drawer Organizer HTS 4420.90.80 & 2026 Tariff Calculator",
        "metaDescription": "Moso bamboo organizers (HTS 4420.90.80) pay 23.2% China duty in Dec 2026 (3.2% + 7.5% + 12.5% 9903.05.31). Check USDA Lacey Act & Anji 1688 pricing.",
        "hts": "4420.90.80",
        "htsLabel": "Caskets, cases, cutlery boxes & wooden/bamboo household organizers",
        "mfnBasePct": 3.2,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Bamboo household organizers and cutlery caddies in 4420.90.80 stack 3.2% MFN + 7.5% List 4A + 12.5% 9903.05.31 = 23.2% total China duty. Verify non-Section-232 wood scope (proclamation 9903.76).",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 31.0,
        "wt": 1.15,
        "ship": 2.2,
        "ali": 14.9,
        "retail": 41.99,
        "belt": "Anji (Zhejiang) & Nanping (Fujian) Bamboo Belt (浙江安吉/福建南平楠竹家居产业带)",
        "kw": "楠竹抽屉收纳盒 厨房保鲜膜切割盒 源头工厂",
        "answerFirstSummary": "In December 2026, Moso bamboo drawer organizers and kitchen foil/wrap dispensers imported from China classify under HTS 4420.90.80 and pay 23.2% combined US duty: 3.2% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor duty (9903.05.31). Check USDA Lacey Act Phase VII declaration rules before clearing bamboo/wood shipments.",
        "tariffArbitrage": {
            "headline": "Bamboo Organizers (4420.90 = 23.2%) vs. Kitchen Tableware (4419.12 = 23.2%)",
            "body": "Cutting boards and kitchenware in 4419.12/19 sit near identical duty levels, yet metal slide-cutters or stainless-steel foil dispenser blades packaged inside bamboo boxes should not outweigh the wood body. Confirm your broker monitors Chapter 99 Section 232 wood proclamations (9903.76 series) for lumber/furniture changes separate from bamboo grass.",
            "rows": [
                ["Bamboo Drawer / Wrap Organizer", "4420.90.80", "3.2% + 7.5% + 12.5% (9903.05.31)", "23.2%"],
                ["Bamboo Cutting Board (4419.11)", "4419.11.00", "3.2% + 7.5% + 12.5% (9903.05.31)", "23.2%"],
                ["Acrylic Modular Organizer", "3926.10.00", "3.9% + 7.5% + 12.5% (9903.05.31)", "23.9%"]
            ]
        },
        "complianceChecklist": [
            "USDA APHIS Lacey Act declaration (botanical name Phyllostachys edulis for Moso bamboo, harvest country China) if covered by Phase VII enforcement.",
            "Moisture-content QC spec (8%–12% kiln-dried) plus anti-mold silica desiccant pouches inside polybags for 28-day ocean container transit.",
            "FDA food-contact / food-safe mineral-oil finish report for any bamboo touching utensils, spices, or bread.",
            "CARB Phase 2 / EPA TSCA Title VI formaldehyde-emission compliance if using MDF bottom panels inside bamboo frames."
        ],
        "factoryVettingTraps": [
            "Anji (Zhejiang) & Jian'ou/Nanping (Fujian) sit directly inside China's Moso bamboo forests; Yiwu listings resell with ¥6–¥12 markups.",
            "Verify bottom base material! Many '100% bamboo' ¥22 organizers actually glue thin 3mm MDF paper-laminate bottoms that swell and warp in kitchens.",
            "Check sliding-blade durability on foil/plastic-wrap boxes—cheap exposed steel strips slice customer fingers and cause instant Amazon safety takedowns.",
            "Require carton moisture meters (<12%) during pre-shipment inspection to stop mold outbreaks inside humid LA/Savannah ports."
        ],
        "faqs": [
            ["What is the US tariff on bamboo drawer organizers from China in 2026?", "Moso bamboo organizers and kitchen foil dispensers under HTS 4420.90.80 pay 23.2% total China duty in December 2026: 3.2% MFN + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31)."],
            ["Is Moso bamboo considered wood under Lacey Act declarations?", "Yes. Check current APHIS Lacey Act Phase VII schedules with your customs broker and record botanical name 'Phyllostachys edulis' and harvest origin 'CN' on your entry documentation."],
            ["How do I stop bamboo organizers from molding during ocean shipping?", "Specify kiln-dried 8%–12% moisture content, heat-sealed inner polybags with 5g–10g silica gel packets, and anti-mold food-safe bamboo oil treatment—plus inspect container roof integrity before loading."],
            ["Why is the bottom panel critical when vetting 1688 bamboo plants?", "Lower-cost factories sneak thin bamboo-veneer MDF boards onto drawer bases to shave ¥4 per unit. Confirm solid laminated bamboo ply on cut-section photos."]
        ],
        "relatedSlugs": [
            "1688-acrylic-desk-organizer-hts-3926-sourcing",
            "1688-wooden-montessori-toys-hts-9503-tariff-calculator",
            "1688-silicone-kitchenware-hts-3924-tariff-guide",
            "1688-ceramic-coffee-mug-tableware-hts-6912-tariff-guide",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-led-neon-sign-lighting-hts-9405-tariff-guide",
        "kind": "category",
        "category": "Home & Lighting",
        "productName": "LED Neon Sign & Motion Sensor Closet Light",
        "shortTitle": "LED Neon Sign HS 9405.42: 2026 US Tariff Calculator",
        "h1": "LED Neon Sign & Closet Light HTS 9405.42 Tariff Calculator (2026)",
        "metaDescription": "LED neon signs & under-cabinet lights (HTS 9405.42.80) pay 22.7%–40.2% China duty in Dec 2026 depending on List 3/4A. Vet Zhongshan Guzhen plants.",
        "hts": "9405.42.80",
        "htsLabel": "Other electric luminaires designed solely for LED light sources",
        "mfnBasePct": 2.7,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A / verify List 3)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "LED luminaires in 9405.42.80 add +12.5% forced-labor duty (9903.05.31) = 22.7% on List 4A sublines. Stress-test +17.5% (40.2%) if your SKU lands on a 25% List 3 metal-housing luminaire line (9405.42.60).",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "stressTestExtraPct": 17.5,
        "stressTestLabel": "Test List 3 Metal Housing Rate (40.2%)",
        "rmb": 38.0,
        "wt": 0.65,
        "ship": 2.2,
        "ali": 18.5,
        "retail": 49.0,
        "belt": "Zhongshan Guzhen & Shenzhen LED Belt (中山古镇/深圳LED灯饰照明产业带)",
        "kw": "LED柔性霓虹灯牌 磁吸感应橱柜灯 源头工厂",
        "answerFirstSummary": "In December 2026, USB-C/12V flexible silicone LED neon signs and motion-sensor cabinet lights under HTS 9405.42.80 (non-base-metal housing) pay 22.7% total China duty: 2.7% MFN + 7.5% List 4A + 12.5% 9903.05.31. Note: base-metal aluminum housings (9405.42.60) can jump to 40.2% (25% List 3) or face aluminum derivative scrutiny.",
        "tariffArbitrage": {
            "headline": "Acrylic Backing (9405.42.80 = 22.7%) vs. Metal Housing (9405.42.60 = 40.2%)",
            "body": "Acrylic-backed silicone flex neon signs and plastic sensor bars sit lower than heavy base-metal fixtures. Illuminated commercial advertising signs specifically can also map to 9405.61.60 (5.3% MFN + 25% List 3 + 12.5% = 42.8%). Always specify decorative ambient lighting vs. illuminated storefront signage accurately with your broker.",
            "rows": [
                ["Acrylic/Plastic LED Luminaire", "9405.42.80", "2.7% + 7.5% + 12.5% (9903.05.31)", "22.7%"],
                ["Aluminum Base-Metal LED Bar", "9405.42.60", "2.7% + 25.0% (List 3) + 12.5%", "40.2%"],
                ["Commercial Illuminated Sign", "9405.61.60", "5.3% + 25.0% (List 3) + 12.5%", "42.8%"]
            ]
        },
        "complianceChecklist": [
            "UL 1310 / UL 62368-1 Class 2 power adapter certification for 12V wall plugs (Amazon blocks uncertified 110V AC adapters immediately).",
            "FCC Part 15B EMC & UN38.3/MSDS lithium battery documents if shipping rechargeable motion-sensor closet light bars.",
            "100% aging burn-in test (8 hours continuous at 40°C) to catch cold solder joints & dead silicone neon LED segments.",
            "Check silicone flex tube anti-yellowing grade—cheap PVC tubing browns within 4 months of UV exposure."
        ],
        "factoryVettingTraps": [
            "Zhongshan Guzhen produces 70%+ of China's lighting fixtures; Shenzhen Bao'an excels at slim rechargeable sensor strips. Verify soldering ovens and integrating spheres on video.",
            "Confirm 5mm–8mm cast acrylic backing thickness for neon signs—thin 3mm extruded sheets snap diagonally inside courier boxes.",
            "Inspect waterproof rating separately for indoor USB (IP20) vs. outdoor patio signs (IP65 potted ends).",
            "Check dimmer/remote IR interference and confirm CR2025 coin-cell child-safety screw locks under Reese's Law (CPSC 16 CFR Part 1263)!"
        ],
        "faqs": [
            ["What is the US tariff on LED neon signs from China in 2026?", "Non-metal LED neon signs and plastic luminaires under HTS 9405.42.80 pay 22.7% total China duty in December 2026 (2.7% MFN + 7.5% List 4A + 12.5% 9903.05.31). Metal-backed lights (9405.42.60) and commercial illuminated signs (9405.61) hit 40%–43%."],
            ["Does Reese's Law affect LED light remote controls?", "Yes! Any remote containing a button/coin-cell battery (like CR2025/CR2032) sold in the US must comply with CPSC Reese's Law (16 CFR Part 1263): screw-secured compartments, choking warnings, and a GCC certificate."],
            ["Why do cheap 1688 neon signs break during US shipping?", "Resellers cut costs with brittle 3mm GPPS backing instead of 5mm–6mm cast acrylic and skimp on corner foam guards. Specify 5mm+ cast acrylic + double-wall kraft box."],
            ["Is Zhongshan Guzhen cheaper than Shenzhen for LED lights?", "Yes for decorative neon, chandeliers, and wall sconces (10%–20% cheaper). Shenzhen wins for compact smart-sensor PCBA rechargeable cabinet lights."]
        ],
        "relatedSlugs": [
            "1688-magsafe-phone-case-charger-hts-8504-sourcing",
            "1688-acrylic-desk-organizer-hts-3926-sourcing",
            "1688-smart-watch-fitness-tracker-hts-8517-tariff-guide",
            "1688-car-dashcam-auto-accessories-hts-8525-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-bluetooth-earbuds-audio-hts-8518-tariff-calculator",
        "kind": "category",
        "category": "Electronics & Wearables",
        "productName": "Open-Ear Bluetooth Audio & OWS Earbuds",
        "shortTitle": "Bluetooth Earbuds HS 8518.30: 2026 Tariff Calculator",
        "h1": "Bluetooth Earbuds HTS 8518.30.20 & 2026 China Tariff Calculator",
        "metaDescription": "Open-ear Bluetooth earbuds (HTS 8518.30.20) pay 20.0% China duty in Dec 2026 (0% + 7.5% + 12.5% 9903.05.31). Vet Shenzhen/Dongguan acoustic OEMs.",
        "hts": "8518.30.20",
        "htsLabel": "Headphones and earphones, whether or not combined with a microphone",
        "mfnBasePct": 0.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Unlike 8517.62.00 smart rings, headphones/earbuds in 8518.30.20 are NOT on the Note 52(b) exemption list—they pay 0.0% MFN + 7.5% List 4A + 12.5% 9903.05.31 = 20.0% total duty from China.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 36.0,
        "wt": 0.25,
        "ship": 5.8,
        "ali": 14.5,
        "retail": 42.99,
        "belt": "Shenzhen & Dongguan Acoustic OEM Belt (深圳/东莞开放式声学与TWS耳机产业带)",
        "kw": "不入耳蓝牙耳机 骨传导耳机 私模源头工厂",
        "answerFirstSummary": "In December 2026, TWS and open-ear (OWS) Bluetooth earbuds imported from China classify under HTS 8518.30.20 and pay 20.0% combined US duty: 0.0% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor duty (9903.05.31). Unlike smart rings (8517.62.00), audio headphones are NOT exempt under heading 9903.05.86.",
        "tariffArbitrage": {
            "headline": "Audio Headphones (8518.30 = 20.0%) vs. Bluetooth Speakers (8518.21 = 20.0%)",
            "body": "Both headphones and single-enclosure loudspeakers enter Free at Column 1 MFN and pay 20.0% combined from China. Watch out for standalone USB-C wireless charging cases sold without earbuds: those convert into static converters under 8504.40.85 (37.5%). Always ship spare cases as warranty replacements cleanly itemized or paired with headsets.",
            "rows": [
                ["OWS / TWS Bluetooth Earbuds", "8518.30.20", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Portable Single Bluetooth Speaker", "8518.21.00", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Replacement Charging Case Only", "8504.40.85", "0.0% + 25.0% (List 3) + 12.5%", "37.5%"]
            ]
        },
        "complianceChecklist": [
            "FCC Part 15C ID registration + RF exposure evaluation for left/right Bluetooth radios (Bluetooth 5.3/5.4).",
            "Bluetooth SIG Declaration ID (QDID) if printing the Bluetooth wordmark or logo on packaging or Amazon listing images.",
            "UN38.3 lithium-ion battery report + 1.2m drop test + MSDS for BOTH the charging case cell and earbud button cells.",
            "Trade-dress screening: never imitate AirPods/Shokz curved stem silhouettes—CBP seizes lookalike TWS housings aggressively."
        ],
        "factoryVettingTraps": [
            "Real acoustic OEMs in Dongguan Songshan Lake & Shenzhen Bao'an own anechoic frequency-response chambers (消音室); trading stalls buy white-label JieLi chip stock.",
            "Confirm Bluetooth SoC brand: Jerry/JieLi (杰理 ¥18–¥28) suffers mic dropouts on iOS calls; Bluetrum/BES/Qualcomm chips (中科蓝讯/恒玄) double call clarity.",
            "Check directional sound-leakage claims on open-ear OWS models—true air-conduction drivers cancel leakage at 60% volume; cheap units buzz like mini speakers.",
            "Ask for IPX5 sweat-resistance nano-coating proof on workout SKUs to curb 60-day dead-bud warranty claims."
        ],
        "faqs": [
            ["What is the US tariff on Bluetooth earbuds from China in Dec 2026?", "Headphones, TWS, bone-conduction, and OWS open-ear earbuds under HTS 8518.30.20 pay 20.0% total US duty from China: 0.0% MFN base + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31)."],
            ["Are Bluetooth earbuds exempt under 9903.05.86 like smart rings?", "No. U.S. Note 52(b) / 9903.05.86 covers wireless data transceivers like 8517.62.00, NOT audio transducers in 8518.30.20. Budget the full 20.0% rate."],
            ["Do I need a Bluetooth SIG license to sell private-label earbuds?", "If you display the word 'Bluetooth' or the Bluetooth logo on the box/product, Bluetooth SIG requires a Declaration ID (usually your OEM can register or share a QDID reference)."],
            ["What separates a ¥22 white-label earbud from a ¥48 OEM unit?", "SoC chipset stability (BES/Bluetrum vs. generic JieLi), ENC dual-mic call cancellation, lithium cell cycle life, and sealed acoustic chamber tuning."]
        ],
        "relatedSlugs": [
            "1688-smart-watch-fitness-tracker-hts-8517-tariff-guide",
            "1688-magsafe-phone-case-charger-hts-8504-sourcing",
            "1688-car-dashcam-auto-accessories-hts-8525-calculator",
            "1688-led-neon-sign-lighting-hts-9405-tariff-guide",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-wooden-montessori-toys-hts-9503-tariff-calculator",
        "kind": "category",
        "category": "Baby & Toys",
        "productName": "Wooden Montessori Toys & Busy Boards",
        "shortTitle": "Wooden Toys HS 9503.00: 2026 Tariff & CPC Calculator",
        "h1": "Wooden Montessori Toys HTS 9503.00 Tariff Calculator (2026)",
        "metaDescription": "Wooden Montessori toys (HTS 9503.00.00) pay 20.0% China duty in Dec 2026 (0% MFN + 7.5% List 4A + 12.5% 9903.05.31) + CPC/ASTM F963. Model Yunhe EXW.",
        "hts": "9503.00.00",
        "htsLabel": "Toys, scale models & puzzles (wooden Montessori, busy boards, blocks)",
        "mfnBasePct": 0.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Toys in 9503.00.00 enjoy 0% base MFN duty, yet still stack 7.5% List 4A + 12.5% July 24, 2026 forced-labor duty (9903.05.31) = 20.0% total China tariff.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 26.0,
        "wt": 0.68,
        "ship": 2.2,
        "ali": 12.9,
        "retail": 34.99,
        "belt": "Yunhe (Lishui, Zhejiang) China Wooden Toy City (浙江丽水云和木制玩具产业带)",
        "kw": "蒙特梭利早教木制玩具 忙碌板 榉木水性漆 云和源头工厂",
        "answerFirstSummary": "In December 2026, wooden Montessori toys, busy boards, and educational puzzles imported from China classify under HTS 9503.00.00 and pay 20.0% combined US duty: 0.0% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor surcharge (9903.05.31). Mandatory CPSC CPC, ASTM F963-23, and small-parts cylinder testing apply.",
        "tariffArbitrage": {
            "headline": "Toy Classification (9503 = 20.0%) vs. Decorative Wood (4420 = 23.2%)",
            "body": "Educational puzzles, stacking rainbows, and toddler busy boards earn duty-free 0% MFN under 9503.00.00 (20.0% total). Adult desk fidgets or wooden keepsake chests can land in 4420.90 (23.2%) without toy design intent. Note: busy boards featuring latches, gears, or LED switches must also satisfy CPSIA battery/button-cell rules (Reese's Law if coin-celled!).",
            "rows": [
                ["Wooden Montessori Toy / Puzzle", "9503.00.00", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Weighted Plush Educational Toy", "9503.00.00", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Wooden Keepsake / Storage Box", "4420.90.80", "3.2% + 7.5% + 12.5% (9903.05.31)", "23.2%"]
            ]
        },
        "complianceChecklist": [
            "Updated ASTM F963-23 + CPSIA third-party lab testing covering heavy metals in ALL water-based paint colors, torque/tension, and drop tests.",
            "CPSC Small Parts Cylinder (16 CFR 1501) test if marketed for ages under 3 years—detachable wooden pegs or bells trigger immediate recalls.",
            "Mandatory CPC certificate issued by the US importer + permanent tracking code stamp on toy and retail box.",
            "USDA Lacey Act botanical wood disclosure (e.g., European Beech Fagus sylvatica or Birch) if covered by Phase VII wood product lists."
        ],
        "factoryVettingTraps": [
            "Yunhe County (Zhejiang) manufactures over 50% of China's export wooden toys; inland resellers on 1688 simply relabel Yunhe factory boxes.",
            "Inspect timber choice: solid kiln-dried beechwood (实木榉木) resists splintering; cheap poplar plywood peels along laser-cut busy-board edges.",
            "Confirm non-toxic water-based matte paint (水性环保漆) rather than glossy nitrocellulose paint that flakes during toddler teething.",
            "Verify corner-radius sanding specs (R2mm minimum rounded edges) during pre-shipment AQL so splinters never hurt reviews."
        ],
        "faqs": [
            ["What is the US tariff on wooden Montessori toys from China in 2026?", "HTS 9503.00.00 carries 0.0% base MFN duty, 7.5% Section 301 List 4A (9903.88.15), and 12.5% Section 301 forced-labor duty (9903.05.31)—totaling 20.0% combined duty in December 2026."],
            ["What tests are mandatory to sell wooden toys on Amazon US?", "You must upload a Children's Product Certificate (CPC) backed by CPSC-accepted lab reports under ASTM F963-23 (including heavy-metal soluble limits on every paint color), CPSIA lead/phthalates, and small-parts testing for ages <3."],
            ["Can busy boards contain screws, bells, or button-cell LED switches?", "Only if permanently locked against 15 lbf pull / 4 in-lb torque tests and compliant with Reese's Law (for coin cells). Avoid coin-cell lights entirely—use AA battery boxes with captive screws."],
            ["What city in China is the best 1688 source for wooden toys?", "Yunhe County in Lishui, Zhejiang (云和木制玩具城) is China's top direct cluster. Search for EN71/ASTM-experienced export plants listing '木制玩具生产/加工' on their license."]
        ],
        "relatedSlugs": [
            "1688-plush-toys-stuffed-animals-hts-9503-sourcing",
            "1688-baby-silicone-feeding-set-hts-3924-sourcing",
            "1688-bamboo-home-storage-organizer-hts-4420-sourcing",
            "1688-custom-packaging-gift-boxes-hts-4819-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-plush-toys-stuffed-animals-hts-9503-sourcing",
        "kind": "category",
        "category": "Baby & Toys",
        "productName": "Weighted Plushies & Custom Stuffed Animals",
        "shortTitle": "Plush Toys HS 9503.00: 2026 Tariff & CPC Calculator",
        "h1": "Weighted Plush & Stuffed Toy HTS 9503.00 Tariff Calculator (2026)",
        "metaDescription": "Stuffed plush toys (HTS 9503.00.00) pay 20.0% China duty in Dec 2026 (0% + 7.5% + 12.5% 9903.05.31). Model Yangzhou 1688 EXW & vacuum shipping.",
        "hts": "9503.00.00",
        "htsLabel": "Stuffed toys representing animals or non-human creatures (weighted & standard plush)",
        "mfnBasePct": 0.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Stuffed plush toys carry 0% base MFN duty plus 7.5% List 4A plus 12.5% forced-labor duty (9903.05.31) = 20.0% total US duty from China.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 18.5,
        "wt": 0.45,
        "ship": 2.2,
        "ali": 9.8,
        "retail": 29.99,
        "belt": "Yangzhou (Jiangsu) & Qingdao Plush Cluster (江苏扬州毛绒玩具产业带)",
        "kw": "加重安抚毛绒玩具 真空压缩公仔 来图打样 扬州源头工厂",
        "answerFirstSummary": "In December 2026, stuffed plush animals and weighted anxiety plushies imported from China classify under HTS 9503.00.00 and pay 20.0% combined US duty: 0.0% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor surcharge (9903.05.31). Vacuum compression cuts ocean freight CBM by up to 68%.",
        "tariffArbitrage": {
            "headline": "Toy Plush (9503 = 20.0%) vs. Decorative Throw Pillow (9404.90 = 26.0%–38.5%)",
            "body": "Shape and marketing determine duty! Animal-shaped plushies clearly fall in 9503.00.00 (20.0% total). Square/cylindrical weighted cushions without creature features can fall under 9404.90.10/20 pillows (6% MFN + 7.5% + 12.5% = 26.0%+). Confirm creature-form construction and keep invoices consistent with product imagery.",
            "rows": [
                ["Weighted Stuffed Animal Plush", "9503.00.00", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Square Throw Pillow / Cushion", "9404.90.20", "6.0% + 7.5% + 12.5% (9903.05.31)", "26.0%"],
                ["Heat-Pad Microwavable Plush*", "9503 / 3824", "Check grain/lavender phytosanitary", "20.0%+"]
            ]
        },
        "complianceChecklist": [
            "Mandatory CPC + ASTM F963-23 flammability, seam-strength pull test, and small-parts certification (embroidered eyes vastly safer than plastic safety eyes for ages <3).",
            "State-level stuffed bedding/toy law tags (PA, OH, MA 'Stuffed Toy Registration' numbers) detailing '100% New Polyester Fiber / Glass Micro-Beads'.",
            "Verify weighted filler beads are food-grade glass microbeads inside double-stitched inner pouches—never unwashed sand, grain, or metal pellets.",
            "Avoid USDA APHIS agricultural quarantine issues: do NOT fill plushies with flaxseed, wheat, or dried lavender unless cleared for import."
        ],
        "factoryVettingTraps": [
            "Yangzhou (Jiangsu) is China's undisputed plush capital; Shenzhen/Yiwu middlemen mark up Yangzhou wholesale runs by 30–50%.",
            "Watch fabric GSM & stuffing rebound after vacuum-packing: hold vacuum-compressed samples sealed 14 days, then verify full loft recovery within 24 hours of opening.",
            "Check stitch density (≥ 10 stitches/inch) along leg joints—weighted glass beads burst weak seams inside shipping cartons.",
            "Require metal-detector needle inspection pass logs (检针机记录) before sealing every export carton!"
        ],
        "faqs": [
            ["What is the US tariff on stuffed plush toys from China in 2026?", "HTS 9503.00.00 pays 0.0% MFN base + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31) = 20.0% combined US duty from China in December 2026."],
            ["How much freight does vacuum compression save on plushies?", "Standard puffed plushies ship mostly air. Vacuum-compressing into flat polybags shrinks carton volume by 55%–68%, cutting Matson Sea DDP and FBA inbound placement fees dramatically."],
            ["What are the PA / OH / MA stuffed toy law label rules?", "Pennsylvania, Ohio, and Massachusetts require manufacturers/importers of filled plush toys to register and print the registration number + filling composition (e.g., 'All New Material: Polyester Fiber, Glass Beads') on the sewn tag."],
            ["Can I use plastic safety eyes on baby plushies?", "Embroidered eyes are strongly recommended for ages 0–3 to avoid failing CPSC 15 lbf pull-force small-parts testing during third-party CPC certification."]
        ],
        "relatedSlugs": [
            "1688-wooden-montessori-toys-hts-9503-tariff-calculator",
            "1688-baby-silicone-feeding-set-hts-3924-sourcing",
            "1688-microfiber-cleaning-cloth-towel-hts-6307-calculator",
            "1688-custom-packaging-gift-boxes-hts-4819-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-microfiber-cleaning-cloth-towel-hts-6307-calculator",
        "kind": "category",
        "category": "Auto & Cleaning",
        "productName": "1200GSM Microfiber Car Drying Towels",
        "shortTitle": "Microfiber Towel HS 6307.10: 2026 Tariff Calculator",
        "h1": "Microfiber Drying Towel HTS 6307.10.20 Tariff Calculator (2026)",
        "metaDescription": "Microfiber car drying towels (HTS 6307.10.20) pay 24.1% China duty in Dec 2026 (4.1% + 7.5% + 12.5% 9903.05.31). Vet Gaoyang/Changshu 1688 mills.",
        "hts": "6307.10.20",
        "htsLabel": "Floorcloths, dishcloths, dusters and similar cleaning cloths (microfiber)",
        "mfnBasePct": 4.1,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Made-up cleaning cloths in 6307.10.20 pay 4.1% MFN + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31) = 24.1% total China tariff.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 9.8,
        "wt": 0.36,
        "ship": 2.2,
        "ali": 6.5,
        "retail": 21.99,
        "belt": "Gaoyang (Hebei) & Changshu (Jiangsu) Textile Towel Belt (河北高阳/江苏常熟毛巾产业带)",
        "kw": "1200GSM双面辫子收水毛巾 汽车擦车巾 高阳源头工厂",
        "answerFirstSummary": "In December 2026, twisted-loop microfiber car drying towels and household cleaning cloths imported from China classify under HTS 6307.10.20 and pay 24.1% combined US duty: 4.1% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor surcharge (9903.05.31). Ensure edge stitching avoids bath-towel classification (6302.60/93).",
        "tariffArbitrage": {
            "headline": "Cleaning Cloths (6307.10.20 = 24.1%) vs. Bath/Gym Towels (6302.93 = 29.6%)",
            "body": "Exact commercial function saves 5.5% in duty: automotive detailing towels, dishcloths, and floor dusters qualify under 6307.10.20 (24.1%). Marketed as personal bath or gym body towels, polyester terry goods shift to HTS 6302.93.20 (9.6% MFN + 7.5% + 12.5% = 29.6%). Confirm non-scratch edgeless ultrasonic cuts and exact automotive labeling on retail sleeves.",
            "rows": [
                ["Microfiber Auto Drying Towel", "6307.10.20", "4.1% + 7.5% + 12.5% (9903.05.31)", "24.1%"],
                ["Polyester Gym / Bath Towel", "6302.93.20", "9.6% + 7.5% + 12.5% (9903.05.31)", "29.6%"],
                ["3D Memory Foam Eye Mask", "6307.90.98", "7.0% + 7.5% + 12.5% (9903.05.31)", "27.0%"]
            ]
        },
        "complianceChecklist": [
            "FTC Textile Fiber Labeling Act printed insert/sewn tag (e.g., '80% Polyester / 20% Polyamide', 'Made in China', wash without fabric softener).",
            "Actual GSM gram-weight verification on a digital scale (weight ÷ area in m²)—factories frequently quote 1200GSM when shipping 900GSM!",
            "AATCC 165 colorfastness wet-crocking test on dark grey, navy, and black towels to prevent dye bleeding onto clearcoat or beige leather.",
            "Lint-free & swirl-free scratch test using blank CD disc / glossy black acrylic panel."
        ],
        "factoryVettingTraps": [
            "Gaoyang (Hebei) dominates low-cost twisted-loop bulk weaving; Changshu (Jiangsu) & Jinjiang win ultra-plush 70/30 South-Korean-style split microfiber.",
            "Check polyamide (nylon) ratio: 80/20 or 70/30 blends absorb 5× faster and feel buttery soft; 100% polyester smears water streaks across glass.",
            "Verify edgeless suede-bound borders vs. stiff nylon overlock threads that scratch ceramic-coated sports cars.",
            "Watch carton compression: double-layer vacuum bales fit 2.5× more towels per sea cubic meter."
        ],
        "faqs": [
            ["What is the US tariff on microfiber car drying towels from China in 2026?", "Microfiber cleaning and car drying cloths under HTS 6307.10.20 pay 24.1% combined US duty from China in December 2026: 4.1% MFN base + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31)."],
            ["How do I verify a 1200GSM claim from a 1688 towel mill?", "Weigh one towel (excluding hangtag/bag) in grams and divide by (length_m × width_m). A 60cm × 90cm (0.54 m²) true 1200GSM towel must weigh ~648 grams—anything under 550g is under-spec."],
            ["What is the difference between 80/20 and 100% polyester microfiber?", "Polyamide (nylon, the '20' or '30') creates capillary water absorption and softness. Cheap 100% polyester towels push water around windshields instead of lifting it."],
            ["Are microfiber bath towels taxed higher than car towels?", "Yes. Toilet/bath/gym towels of man-made fibers typically fall in HTS 6302.93.20 (9.6% MFN + 7.5% + 12.5% = 29.6%), 5.5% higher than cleaning cloths under 6307.10.20."]
        ],
        "relatedSlugs": [
            "1688-car-dashcam-auto-accessories-hts-8525-calculator",
            "1688-yoga-activewear-leggings-hts-6104-sourcing-guide",
            "1688-pet-products-dog-collar-hts-4201-tariff-calculator",
            "1688-camping-tent-outdoor-gear-hts-6306-tariff-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-beauty-jade-roller-gua-sha-hts-7116-tariff-guide",
        "kind": "category",
        "category": "Beauty & Personal Care",
        "productName": "Rose Quartz Gua Sha & Stainless Cryo Globes",
        "shortTitle": "Gua Sha HS 7116.20: 2026 US Tariff Calculator",
        "h1": "Gua Sha & Jade Roller HTS 7116.20 Tariff Calculator (2026)",
        "metaDescription": "Natural stone Gua Sha & rollers (HTS 7116.20.40) pay 26.5% China duty in Dec 2026 (6.5% + 7.5% + 12.5% 9903.05.31). Vet Donghai/Huiyang plants.",
        "hts": "7116.20.40",
        "htsLabel": "Articles of semiprecious stones (quartz, jade, aventurine facial tools)",
        "mfnBasePct": 6.5,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Semiprecious stone facial tools (7116.20.40) pay 6.5% MFN + 7.5% List 4A + 12.5% 9903.05.31 = 26.5% total China duty. Stainless-steel Gua Sha blades fall under metal Chapter 73/82 (check Sec 232).",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 15.0,
        "wt": 0.28,
        "ship": 2.2,
        "ali": 7.9,
        "retail": 28.99,
        "belt": "Donghai (Jiangsu) & Huizhou Boluo Crystal Belt (江苏东海水晶/广东博罗玉石加工带)",
        "kw": "天然粉晶刮痧板 不锈钢冰波球 源头工厂 礼盒定制",
        "answerFirstSummary": "In December 2026, natural rose quartz, jade, and obsidian Gua Sha scrapers imported from China classify under HTS 7116.20.40 and pay 26.5% combined US duty: 6.5% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor surcharge (9903.05.31). Never bundle stainless cryo globes without checking Chapter 73/Sec 232 rules.",
        "tariffArbitrage": {
            "headline": "Natural Stone (7116.20 = 26.5%) vs. Resin/Glass Imitations (3926 / 7013)",
            "body": "Genuine semiprecious stone tools clear under 7116.20.40 (26.5%). Dyed glass cryo globes filled with antifreeze gel fall under Chapter 70 glassware (7013.99 / 7020), while molded acrylic/resin Gua Sha scrapers move to 3926.90.99 (25.3%). Note FTC Truth-in-Advertising risk: calling dyed resin 'Xiuyan Jade' triggers heavy FTC/Amazon suspensions.",
            "rows": [
                ["Natural Rose Quartz / Bian Stone", "7116.20.40", "6.5% + 7.5% + 12.5% (9903.05.31)", "26.5%"],
                ["Resin/Plastic Gua Sha Scraper", "3926.90.99", "5.3% + 7.5% + 12.5% (9903.05.31)", "25.3%"],
                ["Stainless Cryo Ball / Roller (304)", "7323.93 / 7326", "Verify Sec 232 9903.82.09 (+25%)", "25%–28%"]
            ]
        },
        "complianceChecklist": [
            "Geological authenticity lab certificate (NGTC / CMA) verifying natural stone mineral composition vs. glass/epoxy resin.",
            "Prop 65 / nickel-release test on zinc-alloy roller brackets, plus stainless-steel cryo globe liquid SDS (non-toxic propylene glycol + distilled water).",
            "FDA wellness claim check: avoid 'medical lymphatic drainage treatment' or 'cures TMJ/migraines' claims on Amazon A+ content.",
            "Molded EVA foam insert inside magnetic gift box to eliminate cracked heart-shaped stone corners during parcel delivery."
        ],
        "factoryVettingTraps": [
            "Donghai County (Lianyungang, Jiangsu) & Huizhou Boluo (Guangdong) run direct stone-cutting and water-tumbler polishing shops.",
            "Watch dyed Xiuyan serpentine or glass passed off as Brazilian Rose Quartz—genuine quartz stays cold in hand and exhibits natural wispy inclusions.",
            "Roller bracket squeaks and snapped pins cause the highest return rates; request silent white-silicone axle bushings (静音硅胶套).",
            "Confirm cryo globe weld seams withstand -18°C freezer cycling overnight without splitting or leaking blue gel."
        ],
        "faqs": [
            ["What is the US tariff on Gua Sha tools from China in 2026?", "Natural semiprecious stone Gua Sha scrapers and jade rollers classify under HTS 7116.20.40 and pay 26.5% total China duty in December 2026: 6.5% MFN + 7.5% List 4A + 12.5% 9903.05.31."],
            ["How can I verify my 1688 supplier ships real stone instead of glass?", "Ask for a scratch test (quartz scratches ordinary glass) and CMA/NGTC gemological test sheet, and hold the stone against your cheek—natural stone stays noticeably cool longer than resin."],
            ["Are glass cryo facial globes regulated as hazmat?", "Standard distilled-water + propylene-glycol antifreeze globes are non-hazardous, though forwarders always request an MSDS sheet confirming zero flammable alcohol content."],
            ["Does packaging in a custom magnetic gift box change the duty?", "Retail fitted presentation boxes classify with the stone tool under GRI 5(a) (26.5%), whereas empty rigid gift boxes imported separately pay HTS 4819.20.00 (37.5%)."]
        ],
        "relatedSlugs": [
            "1688-false-eyelashes-cosmetic-brushes-hts-9603-sourcing",
            "1688-jewelry-stainless-steel-ring-hts-7117-sourcing",
            "1688-custom-packaging-gift-boxes-hts-4819-calculator",
            "1688-sunglasses-blue-light-glasses-hts-9004-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-false-eyelashes-cosmetic-brushes-hts-9603-sourcing",
        "kind": "category",
        "category": "Beauty & Personal Care",
        "productName": "DIY Cluster Lashes & Cosmetic Brush Sets",
        "shortTitle": "Cluster Lashes HS 9603.30: 2026 Tariff Calculator",
        "h1": "DIY Cluster Lashes & Brushes HTS 9603.30 Tariff Calculator (2026)",
        "metaDescription": "Cosmetic brushes (HTS 9603.30.60) pay 20.0% China duty in Dec 2026 (0% + 7.5% + 12.5%). Compare vs. false eyelashes (6704.19 = 20.0%) from Pingdu.",
        "hts": "9603.30.60",
        "htsLabel": "Artists', writing & cosmetic brushes valued over 10¢ each",
        "mfnBasePct": 0.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Both cosmetic brushes (9603.30.60) and synthetic false eyelashes (6704.19.00) pay 0.0% MFN + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31) = 20.0% combined from China.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 14.0,
        "wt": 0.16,
        "ship": 5.8,
        "ali": 6.8,
        "retail": 24.99,
        "belt": "Pingdu (Qingdao, Shandong) Lash Capital & Cangzhou Brushes (山东平度假睫毛/河北沧州化妆刷)",
        "kw": "分段式假睫毛 懒人三部曲套装 平度源头工厂",
        "answerFirstSummary": "In December 2026, cosmetic brush sets (valued >10¢ each) under HTS 9603.30.60 and synthetic false eyelashes under HTS 6704.19.00 imported from China both pay 20.0% combined US duty: 0.0% MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor surcharge (9903.05.31). Kits including lash bond/seal glue trigger FDA MoCRA compliance.",
        "tariffArbitrage": {
            "headline": "Duty Is Equal (20.0%), But Lash Glue Triggers FDA MoCRA & Hazmat Shipping",
            "body": "Cluster lashes (6704.19.00) and brush sets (9603.30.60) both enjoy 0% MFN. The costly pitfall is adhesive! Shipping cyanoacrylate bond-and-seal tubes inside DIY kits triggers FDA MoCRA cosmetic facility registration, ingredient INCI labeling, and DG air-freight inspection delays. Keep adhesive SDS/MSDS files airtight or fulfill liquids domestically.",
            "rows": [
                ["Cosmetic Brushes (>10¢ each)", "9603.30.60", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Synthetic False Eyelashes", "6704.19.00", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Lash Bond & Seal Adhesive (Solo)", "3506.10.50", "2.1% + 25.0% (List 3) + 12.5%", "39.6%"]
            ]
        },
        "complianceChecklist": [
            "FDA MoCRA (Modernization of Cosmetics Regulation Act) listing & facility registration if selling lash bond, seal, or remover liquids.",
            "Full INCI ingredient list, lot code, and cruelty-free/synthetic fiber disclosure ('PBT Korean Silk Fiber') on outer retail carton.",
            "MSDS + non-flammable declaration for air DDP forwarders whenever DIY kits contain liquid bond/seal tubes.",
            "Hypoallergenic formaldehyde-free / latex-free test certificate for lash adhesive to protect against severe eye-irritation claims."
        ],
        "factoryVettingTraps": [
            "Pingdu (Qingdao, Shandong) makes ~70% of the world's false eyelashes; Cangzhou (Hebei) dominates synthetic makeup brushes—verify exact city registration.",
            "Check curl retention after hot-water steam test: cheap PBT fibers drop from D-curl to flat within 48 hours in humid climates.",
            "Inspect band thickness on cluster lashes: thin 0.05mm black cotton bands bend seamlessly under natural lashes; stiff plastic strips poke eyelids.",
            "Order fresh adhesive production dates (<3 months)—cyanoacrylate bond thickens and turns milky after 6–9 months sitting in 1688 warehouses."
        ],
        "faqs": [
            ["What is the US tariff on false eyelashes and makeup brushes in 2026?", "Both synthetic false eyelashes (HTS 6704.19.00) and cosmetic brushes >10¢ each (HTS 9603.30.60) pay 20.0% combined US duty from China in December 2026: 0.0% MFN + 7.5% List 4A + 12.5% 9903.05.31."],
            ["Do DIY lash cluster kits need FDA MoCRA registration?", "Lashes alone are generally exempt unless paired with bond/seal/remover cosmetics. Once cosmetic adhesive liquids are bundled in the kit, MoCRA cosmetic product listing, facility registration, and INCI labeling apply."],
            ["How much more duty does standalone lash glue pay?", "Prepared retail adhesives under HTS 3506.10.50 face 2.1% MFN + 25.0% Section 301 List 3 + 12.5% 9903.05.31 = 39.6% total duty—nearly double the 20.0% lash tray rate."],
            ["Where are real 1688 lash and brush factories located?", "Source DIY cluster lashes in Pingdu (Shandong) and synthetic makeup brushes in Cangzhou (Hebei). Cross-check '加工/制造' in the supplier's business license."]
        ],
        "relatedSlugs": [
            "1688-beauty-jade-roller-gua-sha-hts-7116-tariff-guide",
            "1688-jewelry-stainless-steel-ring-hts-7117-sourcing",
            "1688-sunglasses-blue-light-glasses-hts-9004-calculator",
            "1688-custom-packaging-gift-boxes-hts-4819-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-camping-tent-outdoor-gear-hts-6306-tariff-calculator",
        "kind": "category",
        "category": "Sports & Outdoors",
        "productName": "Pop-Up Automatic Camping Tent",
        "shortTitle": "Camping Tent HS 6306.22: 2026 US Tariff Calculator",
        "h1": "Camping Tent HTS 6306.22.90 & 2026 China Tariff Calculator",
        "metaDescription": "Synthetic camping tents (HTS 6306.22.90) pay 28.8% China duty in Dec 2026 (8.8% + 7.5% + 12.5% 9903.05.31). Vet Zhejiang/Xiamen outdoor factories.",
        "hts": "6306.22.90",
        "htsLabel": "Tents of synthetic fibers (other than backpacking tents ≤ 2.95 kg)",
        "mfnBasePct": 8.8,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Pop-up and family synthetic tents (6306.22.90) stack 8.8% MFN + 7.5% List 4A + 12.5% forced-labor surcharge (9903.05.31) = 28.8% total duty. Backpacking tents under 6306.22.10 enter 0% MFN (20.0% total!).",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "stressTestExtraPct": -8.8,
        "stressTestLabel": "Test Backpacking Tent Rule 6306.22.10 (20.0%)",
        "rmb": 68.0,
        "wt": 2.1,
        "ship": 2.2,
        "ali": 29.5,
        "retail": 69.99,
        "belt": "Xiamen (Fujian) & Ningbo/Jinhua Outdoor Cluster (浙江金华/宁波/厦门户外帐篷产业带)",
        "kw": "全自动液压缩杆帐篷 210D涂银黑胶防晒 户外源头工厂",
        "answerFirstSummary": "In December 2026, pop-up and family synthetic camping tents imported from China classify under HTS 6306.22.90 and pay 28.8% combined US duty: 8.8% MFN base, 7.5% List 4A (9903.88.15), and 12.5% forced-labor duty (9903.05.31). Qualified ultralight backpacking tents meeting 6306.22.10 dimensions save 8.8% (20.0% total!).",
        "tariffArbitrage": {
            "headline": "8.8% Duty Engineering: Standard Tent (28.8%) vs. Backpacking 6306.22.10 (20.0%)",
            "body": "USITC grants 0% Column 1 MFN duty under 6306.22.10 ONLY if a synthetic tent meets three strict criteria: designed for 1–2 persons, packed floor area ≤ 4 m², AND packed weight ≤ 2.95 kg (6.5 lb) including poles/stakes/carry bag (check exact CBP definition of carry-size/pole specs!). Family 4-person hydraulic tents remain in 6306.22.90 at 28.8%.",
            "rows": [
                ["Pop-Up / Family Tent (4–6 Person)", "6306.22.90", "8.8% + 7.5% + 12.5% (9903.05.31)", "28.8%"],
                ["Backpacking Tent (Meets 6306.22.10)", "6306.22.10", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["Sun Shelter / Beach Canopy", "6306.22.90", "8.8% + 7.5% + 12.5% (9903.05.31)", "28.8%"]
            ]
        },
        "complianceChecklist": [
            "CPAI-84 flame-retardant compliance test certificate (mandatory for tent sale in California, Massachusetts, Michigan, NY, and Amazon US!).",
            "State-mandated sewn CPAI-84 flammability warning label ('KEEP ALL FLAME AND HEAT SOURCES AWAY FROM THIS TENT FABRIC').",
            "Hydrostatic head waterproof test (PU2000mm–PU3000mm) plus seam-taped corner welds on rainfly roofs.",
            "Verify PFAS-free water-repellent (C0 DWR) coating—California & New York strictly restrict PFAS-treated outdoor textiles!"
        ],
        "factoryVettingTraps": [
            "Yongkang/Jinhua (Zhejiang) dominates pop-up automatic beach/camping shelters; Xiamen (Fujian) leads technical alpine backpacking tents.",
            "Inspect spring-pole hub material: automatic hydraulic tents using recycled plastic joints snap on the third folding cycle—demand fiberglass 8.5mm+ poles and nylon-PA66 hinges.",
            "Request 210D black-vinyl coated (黑胶) sun-blocking swatch check vs. thin 170T silver-coated polyester that peels in desert UV.",
            "Confirm carry-bag zipper weight and packed length stays under Amazon standard-oversize thresholds to avoid $15+ FBA surcharge jumps."
        ],
        "faqs": [
            ["What is the US tariff on camping tents from China in 2026?", "Standard synthetic tents under HTS 6306.22.90 pay 28.8% total duty from China as of December 2026: 8.8% MFN + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31)."],
            ["How do backpacking tents drop from 28.8% to 20.0% duty?", "HTS 6306.22.10 offers 0% MFN base for qualifying compact backpacking tents (meeting strict size, capacity, and weight limits verified by a broker), leaving 7.5% List 4A + 12.5% 9903.05.31 = 20.0% total."],
            ["Is CPAI-84 flame-retardant testing mandatory for US tents?", "Yes. Seven+ US states and Amazon US mandate CPAI-84 flame-resistance reports and permanently sewn campfire warning labels on camping tents."],
            ["Do California PFAS bans affect Chinese waterproof tents?", "Yes. Since 2025, California and New York prohibit intentionally added PFAS in most outdoor apparel/gear finishes. Demand C0 PFAS-free DWR certification from your 1688 fabric supplier."]
        ],
        "relatedSlugs": [
            "1688-travel-backpack-cosmetic-bag-hts-4202-tariff-guide",
            "1688-pickleball-paddle-sports-hts-9506-sourcing-guide",
            "1688-yoga-activewear-leggings-hts-6104-sourcing-guide",
            "1688-microfiber-cleaning-cloth-towel-hts-6307-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-pickleball-paddle-sports-hts-9506-sourcing-guide",
        "kind": "category",
        "category": "Sports & Outdoors",
        "productName": "T700 Raw Carbon Pickleball Paddle",
        "shortTitle": "Pickleball Paddle HS 9506.59: 2026 Tariff Calculator",
        "h1": "Pickleball Paddle HTS 9506.59.80 & 2026 Tariff Calculator",
        "metaDescription": "T700 carbon pickleball paddles (HTS 9506.59.80) pay 24.0% China duty in Dec 2026 (4.0% + 7.5% + 12.5%). Compare Huizhou/Xiamen OEM EXW costs.",
        "hts": "9506.59.80",
        "htsLabel": "Lawn-tennis, badminton or similar rackets & sports paddles (excl. strung rackets)",
        "mfnBasePct": 4.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Carbon fiber pickleball paddles under 9506.59.80 pay 4.0% MFN + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31) = 24.0% combined duty from China.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 78.0,
        "wt": 0.48,
        "ship": 2.2,
        "ali": 32.0,
        "retail": 79.99,
        "belt": "Huizhou & Xiamen Carbon Composite Cluster (广东惠州/福建厦门碳纤维球拍产业带)",
        "kw": "T700碳纤维匹克球拍 热压一体成型 USAPA源头工厂",
        "answerFirstSummary": "In December 2026, T700 raw carbon fiber pickleball paddles imported from China classify under HTS 9506.59.80 and pay 24.0% combined US duty: 4.0% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor surcharge (9903.05.31). Fabric resistance bands under 9506.91.00.30 carry 24.6% total.",
        "tariffArbitrage": {
            "headline": "Solo Paddles (9506.59 = 24.0%) vs. Gift Sets With Bags (Check 4202 Split)",
            "body": "Raw carbon paddles and polypropylene honeycomb rackets clear at 24.0% under 9506.59.80, and standalone plastic perforated pickleballs sit under 9506.69/9506.99. Warning: if bundling paddles with bulky nylon sling bags, itemize bag cost clearly—customs officers can apply 4202.92.31 (37.6%) if a high-value backpack dominates the shipment!",
            "rows": [
                ["T700 Thermoformed Carbon Paddle", "9506.59.80", "4.0% + 7.5% + 12.5% (9903.05.31)", "24.0%"],
                ["Fabric Resistance Booty Bands", "9506.91.00.30", "4.6% + 7.5% + 12.5% (9903.05.31)", "24.6%"],
                ["Standalone Pickleball Sling Bag", "4202.92.31", "17.6% + 7.5% + 12.5% (9903.05.31)", "37.6%"]
            ]
        },
        "complianceChecklist": [
            "USA Pickleball (USAPA) surface roughness (<30 µm / <40 µm Rz), deflection (PBCoR), and gloss testing if marketing 'Tournament Approved'.",
            "Note: never print 'USAPA Approved' on retail paddles until your exact brand mold pays the official USA Pickleball testing fee!",
            "Handle snap-resistance & unibody edge-foam delamination checks (freeze-thaw cycling prevents rattling cores).",
            "California Prop 65 screening on polyurethane tacky overgrips and UV-printed epoxy logos."
        ],
        "factoryVettingTraps": [
            "Huizhou (Guangdong), Xiamen (Fujian), and Dongguan build real hot-press thermoformed Gen-2/Gen-3 paddles; Yiwu stalls only screen-print cheap fiberglass blanks.",
            "Confirm genuine Toray T700 peel-ply raw carbon layup (not spray-on grit over painted fiberglass!)—spray grit washes smooth after 10 games.",
            "Verify 16mm polypropylene honeycomb density (6mm vs. 8mm cell size) and perimeter foam injection—cheap Gen-1 cold-pressed handles snap during slams.",
            "Ask for MOQ flexibility: top Huizhou OEMs accept 100-paddle custom UV-printed runs using open-mold thermoformed silhouettes."
        ],
        "faqs": [
            ["What is the US tariff on pickleball paddles from China in 2026?", "T700 carbon fiber and fiberglass pickleball paddles under HTS 9506.59.80 pay 24.0% combined US duty from China in December 2026 (4.0% MFN + 7.5% List 4A + 12.5% 9903.05.31)."],
            ["How much does a real thermoformed T700 carbon paddle cost on 1688?", "Direct Huizhou/Xiamen OEMs quote ¥65–¥115 RMB ($9.69–$17.14 USD at 6.71 FX) for unibody foam-injected 16mm T700 raw carbon paddles at 100–300 unit MOQs. Listings below ¥35 are fiberglass cold-pressed beginner blanks."],
            ["Can I print 'USAPA Approved' using my Chinese factory's test report?", "No. USA Pickleball approval is tied to your specific brand name and model registration—using another factory's logo approval breaches trademark and tournament rules."],
            ["What is the tariff on gym resistance bands under HTS 9506.91?", "Exercise equipment and fabric booty bands under HTS 9506.91.00.30 pay 4.6% MFN + 7.5% List 4A + 12.5% 9903.05.31 = 24.6% combined US duty from China."]
        ],
        "relatedSlugs": [
            "1688-yoga-activewear-leggings-hts-6104-sourcing-guide",
            "1688-camping-tent-outdoor-gear-hts-6306-tariff-calculator",
            "1688-travel-backpack-cosmetic-bag-hts-4202-tariff-guide",
            "1688-stainless-steel-tumbler-hts-7323-sourcing",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-car-dashcam-auto-accessories-hts-8525-calculator",
        "kind": "category",
        "category": "Auto & Cleaning",
        "productName": "4K Car Dashcam & Wireless CarPlay Screen",
        "shortTitle": "Car Dashcam HS 8525.89: 2026 US Tariff Calculator",
        "h1": "4K Car Dashcam HTS 8525.89.40 & 2026 China Tariff Calculator",
        "metaDescription": "Car dashcams (HTS 8525.89.40) pay 20.0% China duty in Dec 2026 (0% + 7.5% + 12.5% 9903.05.31). Vet Shenzhen Bao'an/Longhua camera OEMs.",
        "hts": "8525.89.40",
        "htsLabel": "Digital cameras & television cameras (car dashcams & action cams)",
        "mfnBasePct": 0.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Digital cameras/dashcams in 8525.89.40 pay 0.0% MFN + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31) = 20.0% total duty from China.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 92.0,
        "wt": 0.58,
        "ship": 5.8,
        "ali": 34.0,
        "retail": 74.99,
        "belt": "Shenzhen Bao'an & Longhua Auto Electronics Belt (深圳宝安/龙华车载电子产业带)",
        "kw": "4K隐藏式行车记录仪 无线CarPlay车载屏 深圳源头工厂",
        "answerFirstSummary": "In December 2026, 4K car dashcams imported from China classify under HTS 8525.89.40 and pay 20.0% combined US duty: 0.0% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor duty (9903.05.31). Separate wireless CarPlay touchscreens (no camera) land in 8528.59 or 8527 and must be declared separately.",
        "tariffArbitrage": {
            "headline": "Dashcam (8525.89 = 20.0%) vs. Portable CarPlay Display (8528.59 = 20.0%–37.5%)",
            "body": "Pure camera recorders enjoy duty-free MFN (20.0% all-in with Sec 301 + 9903.05.31). Watch out if bundling a separate 12V-to-5V USB cigarette hardwire kit or external GPS mount—unneeded copper cables or static converters billed separately risk 37.5% (8504.40) or April 2026 Sec 232 copper cable scrutiny.",
            "rows": [
                ["4K Car Dashcam (Front + Rear)", "8525.89.40", "0.0% + 7.5% + 12.5% (9903.05.31)", "20.0%"],
                ["MicroSD Card (Bundled Separately)", "8523.51.00", "0.0% + 0% + 0% (9903.05.86!)", "0.0%"],
                ["Standalone 12V Cigarette Adapter", "8504.40.85", "0.0% + 25.0% (List 3) + 12.5%", "37.5%"]
            ]
        },
        "complianceChecklist": [
            "FCC Part 15C ID certification for built-in 2.4/5 GHz Wi-Fi (and Bluetooth on CarPlay combo screens).",
            "Choose SUPERCAPACITOR (超级电容) over lithium-ion batteries for summer parked-car safety—avoids swelling/fire risks AND bypasses UN38.3 DG shipping surcharges!",
            "Check true optical sensor (Sony IMX415 / STARVIS 2 IMX678) vs. interpolated 4K DSP upscale chips—night license-plate readability drives 80% of Amazon reviews.",
            "Trademark rule: verify Apple CarPlay / Android Auto MFi & compatibility phrasing ('Compatible with Wireless CarPlay')."
        ],
        "factoryVettingTraps": [
            "Shenzhen Longhua & Bao'an house genuine Novatek/SigmaStar dashcam board makers; Huaqiangbei stalls re-flash cheap ¥45 1080p boards claiming 'True 4K'.",
            "Inspect high-temp chamber testing (-20°C to +70°C): hot Texas/Arizona windshields melt soft ABS lens mounts, permanently blurring footage after 2 weeks.",
            "Test actual Wi-Fi mobile app (Viidure / RoadCam) crash rates on iOS 19/20 before committing to 500-unit private-box printing.",
            "Confirm 3M VHB heat-resistant mounting tape + electrostatic windshield film are included so customers can install without damaging tint."
        ],
        "faqs": [
            ["What is the US tariff on 4K car dashcams from China in 2026?", "Car dashcams under HTS 8525.89.40 pay 20.0% total US duty from China as of December 2026: 0.0% MFN base + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31)."],
            ["Why should US dashcams use supercapacitors instead of lithium batteries?", "Windshield temperatures hit 75°C+ in US summers, causing lithium batteries to swell or rupture. Supercapacitors handle extreme heat safely AND eliminate UN38.3 hazmat air-freight surcharges."],
            ["Is a bundled MicroSD card duty-free in December 2026?", "Yes—flash memory cards under HTS 8523.51.00 carry 0% MFN and are explicitly listed on heading 9903.05.86 (U.S. Note 52(b) exemption from 9903.05.31) when itemized accurately."],
            ["How do I spot fake '4K' dashcams on 1688?", "Demand the exact sensor model (e.g., Sony IMX415 / GC4653) and main SoC (Novatek NT96565 / SigmaStar), plus unedited raw .MP4 night-driving footage checked at 100% zoom for license plates."]
        ],
        "relatedSlugs": [
            "1688-smart-watch-fitness-tracker-hts-8517-tariff-guide",
            "1688-magsafe-phone-case-charger-hts-8504-sourcing",
            "1688-bluetooth-earbuds-audio-hts-8518-tariff-calculator",
            "1688-microfiber-cleaning-cloth-towel-hts-6307-calculator",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-jewelry-stainless-steel-ring-hts-7117-sourcing",
        "kind": "category",
        "category": "Apparel & Eyewear",
        "productName": "PVD 18K Gold Waterproof 316L Jewelry",
        "shortTitle": "Jewelry HS 7117.19: 2026 US Tariff Calculator",
        "h1": "Waterproof Jewelry HTS 7117.19.90 & 2026 Tariff Calculator",
        "metaDescription": "Stainless/PVD fashion jewelry (HTS 7117.19.90) pays 31.0% China duty in Dec 2026 (11.0% + 7.5% + 12.5%). Compare Dongguan EXW vs. 7.5% smart ring.",
        "hts": "7117.19.90",
        "htsLabel": "Imitation jewelry of base metal, whether or not plated with precious metal",
        "mfnBasePct": 11.0,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Imitation base-metal jewelry carries an 11.0% MFN base plus 7.5% List 4A plus 12.5% forced-labor duty (9903.05.31) = 31.0% combined duty from China.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 8.5,
        "wt": 0.08,
        "ship": 5.8,
        "ali": 4.9,
        "retail": 24.0,
        "belt": "Dongguan Chang'an & Yiwu Jewelry Belt (广东东莞长安/义乌不锈钢饰品产业带)",
        "kw": "316L钛钢不掉色饰品 炉内真金电镀18K 东莞源头工厂",
        "answerFirstSummary": "In December 2026, waterproof 18K PVD gold-plated 316L stainless steel rings, necklaces, and earrings imported from China classify under HTS 7117.19.90 and pay 31.0% combined US duty: 11.0% Column 1 MFN base, 7.5% Section 301 List 4A (9903.88.15), and 12.5% forced-labor surcharge (9903.05.31).",
        "tariffArbitrage": {
            "headline": "316L Fashion Jewelry (31.0%) vs. Solid Gold/Silver (7113) & Smart Rings (7.5%)",
            "body": "Imitation stainless jewelry carries one of the lowest EXW unit costs (¥6–¥12) and tiny 0.08 kg air weights, keeping margins above 60% even at 31.0% tariff. Compare against solid sterling silver 7113.11 (5%–13.5% MFN + 7.5% + 12.5%) and BLE smart rings 8517.62.00 (7.5% total—save 23.5% by never declaring smart rings as 7117!).",
            "rows": [
                ["316L Stainless PVD Fashion Ring", "7117.19.90", "11.0% + 7.5% + 12.5% (9903.05.31)", "31.0%"],
                ["Imitation Jewelry (Val ≤ 20¢/doz)", "7117.19.15", "15.0% + 7.5% + 12.5%", "35.0%"],
                ["BLE Smart Ring (Health Telemetry)", "8517.62.00", "0.0% + 7.5% + 0% (9903.05.86)", "7.5%"]
            ]
        },
        "complianceChecklist": [
            "California Prop 65 & ASTM F2923 (if kids) / ASTM F2999 (adult jewelry) cadmium, lead, and nickel-release limits (EN 1811 ≤ 0.5 µg/cm²/week).",
            "FTC Jewelry Guides compliance: accurately state '18K Gold PVD over 316L Stainless Steel'—never claim 'Solid Gold' or '18K Vermeil' on stainless base.",
            "Salt-spray / artificial sweat immersion report (48–72 hr ASTM B117) verifying 'waterproof / tarnish-free' ad claims.",
            "Velvet pouch / tarnish-proof card packaging to prevent scratched mirror polish inside mailers."
        ],
        "factoryVettingTraps": [
            "Dongguan Chang'an houses true vacuum PVD ion-plating furnaces (真空炉内电镀); Yiwu wholesale listings often sell cheap water-plated alloy (水镀合金) that turns skin green in 5 days.",
            "Verify alloy stamp (316L / 304) using a magnet/acid spot check—low-grade 201 steel rusts in swimming pools.",
            "Check plating thickness in microns (≥0.03–0.05 µm real 18K PVD gold vacuum layer) and ask for real furnace batch photos.",
            "Consolidate mixed ring sizes (US 5–10) at low 30–50 pcs/size on open stock designs while focusing custom logos on pouch cards."
        ],
        "faqs": [
            ["What is the US tariff on stainless steel fashion jewelry from China in 2026?", "PVD-plated 316L stainless steel rings, bracelets, and necklaces classify under HTS 7117.19.90 and pay 31.0% combined US duty from China in December 2026: 11.0% MFN + 7.5% List 4A + 12.5% forced-labor duty (9903.05.31)."],
            ["How do I confirm my 1688 supplier uses real PVD vacuum gold plating?", "Ask for a 48-hour artificial-sweat / salt-spray report and inspect workshop photos for cylindrical stainless PVD vacuum chambers—water-electroplated alloy turns brassy after weeks of shower wear."],
            ["What safety tests are required for jewelry sold in California/Amazon US?", "Test for lead, cadmium, and nickel release (California Prop 65 / ASTM F2999 for adult jewelry, ASTM F2923 for children's). Cadmium is heavily enforced at US ports."],
            ["Why does jewelry stay ultra-profitable despite a 31% duty?", "At ¥8.50 EXW ($1.27 USD), 31% duty is only $0.39 per piece, and 0.08 kg air freight is ~$0.46—total landed cost stays under $2.70 against $24–$32 retail."]
        ],
        "relatedSlugs": [
            "1688-smart-watch-fitness-tracker-hts-8517-tariff-guide",
            "1688-sunglasses-blue-light-glasses-hts-9004-calculator",
            "1688-beauty-jade-roller-gua-sha-hts-7116-tariff-guide",
            "1688-false-eyelashes-cosmetic-brushes-hts-9603-sourcing",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    {
        "slug": "1688-custom-packaging-gift-boxes-hts-4819-calculator",
        "kind": "category",
        "category": "Packaging & Paper",
        "productName": "Custom Magnetic Folding Gift Boxes",
        "shortTitle": "Gift Boxes HS 4819.20: 2026 US Tariff Calculator",
        "h1": "Magnetic Gift Box HTS 4819.20.00 & 2026 Tariff Calculator",
        "metaDescription": "Folding paperboard/magnetic gift boxes (HTS 4819.20.00) pay 37.5% China duty in Dec 2026 (0% + 25% List 3 + 12.5%). Compare Yiwu/Shenzhen print plants.",
        "hts": "4819.20.00",
        "htsLabel": "Folding cartons, boxes and cases, of non-corrugated paper or paperboard",
        "mfnBasePct": 0.0,
        "sec301ListPct": 25.0,
        "sec301ListCode": "9903.88.03 (List 3)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Paperboard gift boxes and folding cartons carry 0.0% MFN + 25.0% Section 301 List 3 + 12.5% forced-labor duty (9903.05.31) = 37.5% total duty when imported empty from China.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 4.2,
        "wt": 0.14,
        "ship": 2.2,
        "ali": 2.4,
        "retail": 15.0,
        "belt": "Shenzhen, Dongguan & Wenzhou Longgang Print Hub (深圳/东莞/温州龙港印刷包装带)",
        "kw": "折叠磁吸礼盒 烫金飞机盒定制 源头印刷厂",
        "answerFirstSummary": "In December 2026, empty folding paperboard and magnetic-closure gift boxes imported from China classify under HTS 4819.20.00 and pay 37.5% combined US duty: 0.0% MFN base, 25.0% Section 301 List 3 (9903.88.03), and 12.5% forced-labor surcharge (9903.05.31). Remember: corrugated mailer boxes (4819.10) also pay 37.5%, so flat-packing is vital.",
        "tariffArbitrage": {
            "headline": "Ship Empty Boxes Inside China vs. Standalone Empty Imports (37.5%)",
            "body": "When your 1688 print plant ships flat boxes domestically to your product factory (e.g., for candles, watches, or Gua Sha) so products arrive packed inside fitted retail boxes, GRI 5(a) classifies the box at the PRODUCT's duty rate (often 20%–26.5%) instead of paying 37.5% standalone—AND saves double domestic freight!",
            "rows": [
                ["Empty Folding / Magnetic Gift Box", "4819.20.00", "0.0% + 25.0% (List 3) + 12.5%", "37.5%"],
                ["Empty Corrugated Mailer Box", "4819.10.00", "0.0% + 25.0% (List 3) + 12.5%", "37.5%"],
                ["Printed Rigid Box Filled w/ Product", "GRI 5(a)", "Taxed at main product HTS rate!", "Varies"]
            ]
        },
        "complianceChecklist": [
            "FSC chain-of-custody verification if claiming 'FSC-Certified Sustainable Recycled Paperboard' on Shopify/Amazon.",
            "California Prop 65 / soy-ink compliance statement and heavy-metal ink test if box contacts food or kids' toys.",
            "Crush/edge-compression test (ECT 32+) for corrugated mailers and corner-guard reinforcement for matte black rigid lids.",
            "Print mandatory 'Made in China' country-of-origin statement clearly on bottom panel for CBP inspection."
        ],
        "factoryVettingTraps": [
            "Wenzhou Longgang and Dongguan Humen own Heidelberg offset presses & automatic V-groove box makers; middlemen mark up plate-making fees by ¥1,000+.",
            "Confirm greyboard thickness (1200gsm vs. flimsy 800gsm): thin lids warp concave after humid ocean voyages.",
            "Check magnet closure adhesive peel strength & corner 3M tape release liner—weak peel strips pop open during warehouse fulfillment.",
            "Always request a flat-fold sample mailed inside a kraft envelope before paying for full foil-stamp dies (烫金版)."
        ],
        "faqs": [
            ["What is the US tariff on empty magnetic gift boxes from China in 2026?", "Non-corrugated folding paperboard and magnetic gift boxes under HTS 4819.20.00 pay 37.5% combined US duty from China in December 2026: 0.0% MFN base + 25.0% Section 301 List 3 + 12.5% forced-labor duty (9903.05.31)."],
            ["Is it cheaper to pack products in China rather than importing empty boxes?", "Usually yes! Under GRI 5(a), fitted retail boxes imported holding their product clear at the product's duty rate (often 20%–26.5%) instead of 37.5% standalone, while saving ocean CBM and US kitting labor."],
            ["How much cheaper are flat-fold magnetic boxes to ship than rigid boxes?", "Collapsible magnetic boxes ship completely flat, cutting sea-freight CBM by 70%–80% compared to rigid two-piece shoulder boxes."],
            ["What MOQ do real 1688 box printing plants require?", "Blank unprinted magnetic boxes ship from stock at 50–100 pcs; custom CMYK offset or gold foil stamping starts at 500–1,000 pcs to amortize printing plates."]
        ],
        "relatedSlugs": [
            "1688-beauty-jade-roller-gua-sha-hts-7116-tariff-guide",
            "1688-jewelry-stainless-steel-ring-hts-7117-sourcing",
            "1688-ceramic-coffee-mug-tableware-hts-6912-tariff-guide",
            "1688-plush-toys-stuffed-animals-hts-9503-sourcing",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-to-amazon-fba-calculator"
        ]
    },
    {
        "slug": "1688-gardening-tools-planter-pots-hts-8201-sourcing-guide",
        "kind": "category",
        "category": "Garden & Hardware",
        "productName": "SK5 Pruning Shears & Garden Hand Tools",
        "shortTitle": "Pruning Shears HS 8201.50: 2026 Tariff Calculator",
        "h1": "Pruning Shears HTS 8201.50.00 & 2026 China Tariff Calculator",
        "metaDescription": "Garden secateurs/pruning shears (HTS 8201.50.00) pay 39.3% China duty in Dec 2026 (1.8% + 25% List 3 + 12.5%). Compare Yangjiang/Yongkang 1688 EXW.",
        "hts": "8201.50.00",
        "htsLabel": "Secateurs and similar one-handed pruners and shears (incl. poultry shears)",
        "mfnBasePct": 1.8,
        "sec301ListPct": 25.0,
        "sec301ListCode": "9903.88.03 (List 3)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Steel hand pruning shears in 8201.50.00 carry 1.8% MFN + 25.0% List 3 + 12.5% forced-labor duty (9903.05.31) = 39.3% total duty. Verify whether specific Chapter 82 lines trigger Section 232 (if covered by 9903.82, 9903.05.90 would waive the 12.5%).",
        "sec232Pct": 0.0,
        "sec232Code": "Check 9903.82 Annex",
        "rmb": 19.0,
        "wt": 0.48,
        "ship": 2.2,
        "ali": 9.9,
        "retail": 27.99,
        "belt": "Yangjiang (Guangdong) & Yongkang (Zhejiang) Hardware Belt (广东阳江/浙江永康五金园艺带)",
        "kw": "SK5果树修枝剪 不锈钢园艺工具套装 阳江源头工厂",
        "answerFirstSummary": "In December 2026, one-handed SK5 carbon-steel pruning shears (secateurs) imported from China classify under HTS 8201.50.00 and pay 39.3% combined US duty: 1.8% Column 1 MFN (specific rate eq. 1¢ each + 2.8% ad val. approx.), 25.0% Section 301 List 3 (9903.88.03), and 12.5% forced-labor duty (9903.05.31). Confirm Sec 232 scope on stainless sets.",
        "tariffArbitrage": {
            "headline": "Specific + Ad Valorem Base Duties + Check Ceramic/Plastic Planter Alternatives",
            "body": "Many Chapter 82 garden tools carry compound base duties (e.g., 1¢/each + 2.8% on 8201.50.00) plus 25% List 3 plus 12.5% 9903.05.31 (~39.3% total). Pairing shears with terracotta or self-watering PP plastic planters (3926.90 = 25.3%) dilutes total duty if itemized accurately. Always verify whether forged steel blades trigger an Annex I-B 9903.82 review before declaring 9903.05.90.",
            "rows": [
                ["SK5 One-Handed Pruning Shears", "8201.50.00", "1.8%* + 25.0% (List 3) + 12.5%", "39.3%"],
                ["Manual Hand Trowel / Shovel", "8201.10.00", "0.0% + 25.0% (List 3) + 12.5%", "37.5%"],
                ["Self-Watering Plastic Planter Pot", "3926.90.99", "5.3% + 7.5% + 12.5% (9903.05.31)", "25.3%"]
            ]
        },
        "complianceChecklist": [
            "HRC 54–58 Rockwell hardness blade test certificate confirming real heat-treated SK5 carbon steel (avoids chipped edges on 20mm oak branches).",
            "Salt-spray rust test (≥24 hr neutral salt spray) on Teflon/chrome-plated blades + stainless return coil spring.",
            "California Prop 65 phthalate testing on soft PVC/TPR dipped handles (common violation on low-cost yellow/red grip coatings!).",
            "Safe thumb-lock shipping blister card compliant with retail hanging pegs and preventing blade cuts during warehouse pick/pack."
        ],
        "factoryVettingTraps": [
            "Yangjiang (Guangdong) produces China's finest forged blades; Yongkang (Zhejiang) excels at stamped gardening combo sets.",
            "Verify blade thickness (≥3.5mm–4mm forged SK5) and bypass anvil clearance—thin 2.2mm stamped blades twist and chew green stems instead of slicing cleanly.",
            "Check replacement spring design: volute coiled steel springs last 10× longer than thin wire torsion springs that pop out mid-season.",
            "Ask for anti-rust VCI paper wrap inside bulk master cartons to eliminate orange rust spots on arrival after 30 days at sea."
        ],
        "faqs": [
            ["What is the US tariff on pruning shears from China in 2026?", "Secateurs and one-handed pruning shears under HTS 8201.50.00 pay ~39.3% total US duty from China in December 2026 (~1.8% effective base rate + 25.0% Section 301 List 3 + 12.5% 9903.05.31)."],
            ["Does SK5 steel guarantee quality on 1688?", "Not without heat-treatment proof! Confirm blades hit HRC 54–58 hardness and include Teflon non-stick coating; fake 'SK5' listings stamp soft mild steel that dulls after 50 cuts."],
            ["Are garden hand trowels lower duty than pruning shears?", "Spades and shovels under HTS 8201.10.00 enter Free at Column 1 MFN, paying 25.0% List 3 + 12.5% 9903.05.31 = 37.5% total duty (about 1.8% less than shears)."],
            ["Can gardening shears ship via Air DDP?", "Non-powered garden shears aren't hazmat, but steel weight (0.45–0.60 kg) makes Matson Sea DDP ($2.20/kg) save ~$1.70 per pair over Air DDP."]
        ],
        "relatedSlugs": [
            "section-232-9903-82-09-vs-9903-05-90-exemption",
            "1688-stainless-steel-tumbler-hts-7323-sourcing",
            "1688-camping-tent-outdoor-gear-hts-6306-tariff-calculator",
            "1688-bamboo-home-storage-organizer-hts-4420-sourcing",
            "hts-9903-05-31-china-tariff-calculator",
            "1688-factory-verification-guide"
        ]
    },
    # --- 3 CORE HUB / TOOL PAGES (preserving exact slugs!) ---
    {
        "slug": "1688-factory-verification-guide",
        "kind": "verifier",
        "category": "Core Tools",
        "productName": "1688 True Factory Verification & Middleman Filter",
        "shortTitle": "1688 Factory Verifier: Spot Trading Middlemen (2026)",
        "h1": "1688 True Factory Verifier & Middleman Score Calculator (2026)",
        "metaDescription": "Score any 1688.com supplier 0–100 pts in 10 seconds. Check 经营范围 (生产/加工), Bull Head badges, repurchase rate & 2026 landed cost duties free.",
        "hts": "3926.10.00",
        "htsLabel": "Multi-category sourcing verifier (benchmark calc uses 3926.10.00 = 23.9%)",
        "mfnBasePct": 3.9,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Interactive margin calculator below defaults to sample category HTS 3926.10.00 (23.9% Dec 2026 China duty). Adjust duty % freely for any HTS code or check the 60-SKU table.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 25.0,
        "wt": 0.45,
        "ship": 2.2,
        "ali": 11.8,
        "retail": 36.0,
        "belt": "Tier-1 Verified China Industrial Clusters (源头产业带直采)",
        "kw": "源头工厂 生产加工 超级工厂",
        "answerFirstSummary": "To verify a real Chinese factory on 1688.com in 30 seconds, open the supplier's Business License (工商执照 / 经营范围) and confirm it contains 生产 (Production), 制造 (Manufacturing), or 加工 (Processing)—not solely 批发/贸易/电子商务 (Trading). Combine Bull Head/Super Factory badges, ≥28% 30-day repurchase rate (回头率), ≥2,000 m² plant area, and industrial-belt match.",
        "tariffArbitrage": {
            "headline": "Why Filtering Trading Middlemen Saves 25%–45% EXW—Beating Tariff Hikes",
            "body": "After the July 24, 2026 forced-labor surcharge (9903.05.31, +12.5%), buyers can no longer afford hidden domestic markups. A 1688 trading company adds 20%–35% on top of factory EXW, AND US customs charges your 20%–48% duty percentage on that INFLATED declared price—compounding the overpayment on every container.",
            "rows": [
                ["Direct 1688 Source Factory (EXW)", "¥25.00 ($3.73)", "23.9% Duty = $0.89", "True Base Cost"],
                ["1688 Trading Reseller (+35% Markup)", "¥33.75 ($5.03)", "23.9% Duty = $1.20", "+$1.61/unit Lost"],
                ["Alibaba/AliExpress English Reseller", "$11.80", "Hidden markup + broker fees", "+$8.07/unit Lost"]
            ]
        },
        "complianceChecklist": [
            "Cross-check the 18-digit Unified Social Credit Code (统一社会信用代码) on GSXT (gsxt.gov.cn) for active operating status & zero abnormal-address flags.",
            "Demand industrial utility bills or live WeChat floor video showing tooling presses, injection machines, or SMT lines—never polished showroom photos.",
            "Verify export readiness separately: many real domestic factories list 'exports: false' yet happily accept domestic RMB orders via your freight forwarder.",
            "Remember CBP's January 5, 2027 Foreign Importer of Record rule: DDP forwarders acting as foreign IOR must be CTPAT-validated (or use a CTPAT-validated broker)."
        ],
        "factoryVettingTraps": [
            "The 'Super Flagship' trap: slick English banners and huge SKU counts (500+ unrelated products) almost always signal an e-commerce trading agency.",
            "The 'Yiwu Residential' trap: industrial goods like BLDC motors or stainless drinkware registered inside apartment suites or generic Yiwu trading plazas are resellers.",
            "Repurchase rate manipulation: verify ≥25%–35% repeat B2B rate alongside multi-year store age (≥4 years) and real buyer photo reviews.",
            "Certificate forgery: always verify SGS/Intertek/TUV certificate numbers directly on the issuing lab's public verification portal—never trust cropped screenshots."
        ],
        "faqs": [
            ["What 4 Chinese words prove a 1688 supplier is a real factory?", "Look inside the supplier's Business License scope (经营范围) for 生产 (Production), 制造 (Manufacturing), 加工 (Processing), or 研发 (R&D). If the license only lists 批发 (Wholesale), 贸易 (Trading), 零售 (Retail), or 电子商务 (E-commerce), treat them as a middleman."],
            ["What is a good 1688 repurchase rate (回头率)?", "Healthy B2B direct factories typically show a 30-day repurchase rate of 25%–55%+. Rates below 15% suggest one-off retail dropshippers rather than repeat wholesale buyers."],
            ["Is a 1688 Bull Head (牛头实力商家) badge always a real manufacturer?", "No—实力商家 can be bought by large wholesalers as well as plants. Always pair the badge with business license manufacturing words, 2,000+ m² audited plant area, focused SKU catalog (1–2 core mold lines), and cluster city match."],
            ["How do tariffs interact with 1688 factory markups in 2026?", "US import duties (like 23.9%–48.2% post-July 24, 2026) multiply directly against your declared commercial invoice value. Cutting a 30% reseller markup saves BOTH the product cost AND 30% of your customs duty bill."]
        ],
        "relatedSlugs": [
            "1688-to-amazon-fba-calculator",
            "china-section-301-tariff-hts-calculator",
            "2026-us-china-tariff-stacking-table",
            "hts-9903-05-31-china-tariff-calculator",
            "sample-dossier",
            "1688-smart-watch-fitness-tracker-hts-8517-tariff-guide"
        ]
    },
    {
        "slug": "1688-to-amazon-fba-calculator",
        "kind": "tool",
        "category": "Core Tools",
        "productName": "1688 to Amazon FBA & TikTok Shop Landed Cost Engine",
        "shortTitle": "1688 to Amazon FBA Landed Cost Calculator (2026)",
        "h1": "1688 to Amazon FBA & TikTok Shop Landed Cost Calculator (2026)",
        "metaDescription": "Convert 1688 RMB EXW quotes to true US FBA/TikTok landed cost with Dec 2026 FX (6.71), Matson/Air DDP, 9903.05.31 duty & MPF/HMF fees. Free tool.",
        "hts": "3926.10.00",
        "htsLabel": "Universal 1688 RMB → US Doorstep & FBA Margin Simulator (sample 3926.10.00)",
        "mfnBasePct": 3.9,
        "sec301ListPct": 7.5,
        "sec301ListCode": "9903.88.15 (List 4A)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Pre-loaded with benchmark HTS 3926.10.00 (23.9% Dec 2026 duty). Switch to any custom rate, toggle Pre-July-24 baseline, and enable MPF/HMF (+0.47%) for exact landed math.",
        "sec232Pct": 0.0,
        "sec232Code": "N/A",
        "rmb": 24.0,
        "wt": 0.45,
        "ship": 2.2,
        "ali": 11.5,
        "retail": 36.0,
        "belt": "Any China Industrial Belt via Yiwu / Shenzhen 3PL Consolidation",
        "kw": "跨境专供 亚马逊FBA源头工厂",
        "answerFirstSummary": "True 1688-to-Amazon FBA landed cost in December 2026 equals: (EXW RMB ÷ 6.71 FX) + China inland & 3PL FNSKU prep ($0.45–$0.75/unit) + Air/Matson DDP freight ($2.20–$5.80/kg) + stacked US customs duty (MFN + Sec 301 List + 12.5% 9903.05.31 or Sec 232) + MPF/HMF (~0.47%). Multiply net margin only after referral and fulfillment fees.",
        "tariffArbitrage": {
            "headline": "Why Matson Sea DDP ($2.20/kg) Beats Air DDP ($5.80/kg) After July 2026",
            "body": "The +12.5% July 2026 tariff layer compressed impulse-item margins by $0.60–$3.50/unit. Moving replenishments from Air DDP ($5.80/kg) to Matson Express Sea DDP ($2.20/kg, ~12–16 days port-to-port) recovers $1.62 per 0.45 kg unit—frequently neutralizing the entire forced-labor tariff hike.",
            "rows": [
                ["Matson Fast Sea DDP (14–18 days)", "$2.20 / kg", "+0.125% Ocean HMF + 0.3464% MPF", "Best Margin"],
                ["Standard Air DDP (7–10 days)", "$5.80 / kg", "+0.3464% MPF (No HMF)", "Test Launches"],
                ["Express Courier (DHL/FedEx 4–6 days)", "$9.50 / kg", "High volumetric penalty", "Samples Only"]
            ]
        },
        "complianceChecklist": [
            "Factor official US Customs fees on formal entries (> $2,500 value): MPF = 0.3464% (min/max capped Oct 1 annually) + Ocean HMF = 0.125%.",
            "Prepare for CBP's January 5, 2027 Foreign Importer of Record rule: verify DDP forwarders operate with a CTPAT-validated US broker.",
            "Add realistic 3PL domestic FNSKU labeling, polybag warning, and inspection fees ($0.40–$0.75/unit) rather than assuming free factory prep.",
            "Check volumetric weight formula: L×W×H (cm) ÷ 6000 (Air) or ÷ 5000 (Express); never budget purely on dead scale weight."
        ],
        "factoryVettingTraps": [
            "Compare RMB EXW vs. FOB Ningbo/Shenzhen carefully: small 200-unit orders are cheaper EXW + forwarder pickup than inflated factory FOB markups.",
            "Ask factories for master carton dimensions & gross weight in advance so your forwarder quotes exact chargeable kg before deposit.",
            "Always pay initial 1688 RMB orders via Alipay/1688 Trade Protection or vetted sourcing agent—never wire USD to personal HK bank accounts.",
            "Budget 2%–3% defect/return reserve on TikTok Shop US and Amazon FBA launch forecasts."
        ],
        "faqs": [
            ["What is the USD/CNY exchange rate used for 1688 calculations in Dec 2026?", "SinoScout V4.0 defaults to 6.71 CNY per USD (December 2026 market spot). Edit the FX rate anytime to model forward-contract hedging or bank wire spreads."],
            ["Are Section 321 De Minimis parcels still duty-free in 2026?", "No. Global De Minimis duty-free exemption ($800 threshold) was suspended on August 29, 2025. Every US-bound shipment must budget full HTS + Section 301 + 9903.05.31 duties."],
            ["What are MPF and HMF customs fees on ocean shipments?", "Merchandise Processing Fee (MPF) is 0.3464% of entered value on formal entries (subject to CBP annual min/max caps updated October 1), and Harbor Maintenance Fee (HMF) is 0.125% on ocean vessel cargo only—roughly 0.47% combined."],
            ["How much cheaper is 1688 direct vs. AliExpress for Amazon FBA?", "Across 30+ tracked categories, direct 1688 EXW sourcing lowers product base cost by 35%–62% compared to English-facing AliExpress resellers—saving $2,000–$8,000 per 200-unit batch."]
        ],
        "relatedSlugs": [
            "1688-factory-verification-guide",
            "china-section-301-tariff-hts-calculator",
            "2026-us-china-tariff-stacking-table",
            "hts-9903-05-31-china-tariff-calculator",
            "sample-dossier",
            "directory"
        ]
    },
    {
        "slug": "china-section-301-tariff-hts-calculator",
        "kind": "tool",
        "category": "Core Tools",
        "productName": "China Section 301, 9903.05.31 & Sec 232 Calculator",
        "shortTitle": "China Section 301 Tariff Calculator (Dec 2026 Law)",
        "h1": "China Section 301 Tariff & HTS Stacking Calculator (Dec 2026)",
        "metaDescription": "Free 2026 China tariff calculator with MFN + Sec 301 List 1–4A + 9903.05.31 (+12.5%) + Sec 232 (9903.82.09) & 9903.05.86/.90 exemptions + MPF/HMF.",
        "hts": "8509.80.50",
        "htsLabel": "Full Chapter 99 Stack Simulator (defaults to 8509.80.50 = 41.4% List 3 + 9903.05.31)",
        "mfnBasePct": 3.9,
        "sec301ListPct": 25.0,
        "sec301ListCode": "9903.88.03 (List 3)",
        "forcedLaborPct": 12.5,
        "forcedLaborCode": "9903.05.31",
        "forcedLaborNote": "Models full December 2026 US-China stacking law: Base MFN + Legacy Sec 301 (List 1–3 = 25%, List 4A = 7.5%, List 4B = 0%) + Forced Labor Sec 301 (9903.05.31 = 12.5% eff. July 24, 2026) OR Sec 232 Annex I-B (9903.82.09 = 25% with 9903.05.90 exemption).",
        "sec232Pct": 0.0,
        "sec232Code": "Optional Sec 232",
        "rmb": 65.0,
        "wt": 0.85,
        "ship": 2.2,
        "ali": 26.0,
        "retail": 59.99,
        "belt": "All China Export Ports (Shenzhen, Ningbo, Shanghai, Qingdao)",
        "kw": "美规认证 跨境出口源头工厂",
        "answerFirstSummary": "In December 2026, US-China tariffs stack additively on entered customs value—never compounding on top of each other: Column 1 MFN + 2018 Section 301 List (25% Lists 1–3, 7.5% List 4A, or 0% List 4B) + 12.5% Section 301 Forced Labor (9903.05.31, effective July 24, 2026). Key exemptions: 9903.05.86 (Note 52(b) tech lines) and 9903.05.90 (covered Sec 232 metal goods).",
        "tariffArbitrage": {
            "headline": "Three Biggest 2026 China Tariff Calculation Errors Made by Online Tools",
            "body": "1) Using pre-July-24 rates missing 9903.05.31 (+12.5%). 2) Blindly double-stacking +12.5% on top of Section 232 metal goods (violating 9903.05.90). 3) Applying duties to CIF shipping instead of customs transaction value (EXW/FOB separable freight). Always verify every Chapter 99 code against USITC Rev 22 and CBP CSMS 69326983.",
            "rows": [
                ["Standard List 4A Good (e.g. 9004.10)", "9903.88.15 + 9903.05.31", "MFN + 7.5% + 12.5%", "MFN + 20.0%"],
                ["Standard List 3 Good (e.g. 8509.80)", "9903.88.03 + 9903.05.31", "MFN + 25.0% + 12.5%", "MFN + 37.5%"],
                ["Sec 232 Metal Good (e.g. 7323.93)", "9903.82.09 + 9903.05.90", "MFN + 25.0% + 0.0% (Exempt)", "MFN + 25.0%"]
            ]
        },
        "complianceChecklist": [
            "Audit every Chinese-origin entry filed on or after July 24, 2026 to confirm heading 9903.05.31 (or valid 9903.05.85–.92 exemption) appears on CBP Form 7501.",
            "Never confuse 9903.05.31 (China 12.5% Forced Labor) with 9903.05.01 (Brazil 25%) or expired February–July 2026 Section 122 temporary surcharges.",
            "Separate identifiable international freight and insurance from goods value on commercial invoices so duties charge on FOB/EXW transaction value, not CIF.",
            "Prepare for January 5, 2027 CBP interim final rule requiring validated CTPAT status for foreign Importers of Record handling DDP entries."
        ],
        "factoryVettingTraps": [
            "Transshipment warning: routing Chinese-origin products through Vietnam (12.5%) or Thailand (12.5%) without substantial transformation still pays full Chinese Section 301 rates plus CBP fraud penalties.",
            "Check actual 10-digit HTS classifications with a licensed broker—tiny component differences (e.g. electric vs. manual coffee grinder) flip duty by 24.5%!",
            "Avoid under-declared 'sample value' DDP schemes; CBP audits e-commerce consignees retroactively for up to 5 years.",
            "Download our free 60-SKU CSV/JSON dataset to benchmark your entire product catalog before signing Q1 2027 factory deposits."
        ],
        "faqs": [
            ["Do US-China Section 301 tariffs stack additively or compound?", "They stack additively on the declared customs value of the goods—never multiplied together. Example: a $10,000 shipment with 2% MFN + 7.5% List 4A + 12.5% 9903.05.31 owes $200 + $750 + $1,250 = $2,200 (22.0% total)."],
            ["Is the temporary Section 122 tariff still active in December 2026?", "No. The 10% temporary Section 122 surcharge (Feb 24 – July 24, 2026) expired on July 24, 2026 and was immediately replaced by USTR's Section 301 Forced Labor tariff action (heading 9903.05.31 = 12.5% on China)."],
            ["Which Chinese products are exempt from 9903.05.31 (+12.5%)?", "Key exemptions under U.S. Note 52 include heading 9903.05.86 (Note 52(b) items such as 8517.62.00 smart rings/networking, 8471 computers, 8517.13 smartphones, 8523.51 flash cards) and heading 9903.05.90 (covered Section 232 steel, aluminum, copper, vehicles, wood, and semiconductors)."],
            ["What is the deadline for foreign Importer of Record CTPAT rules?", "Per CBP's interim final rule taking effect January 5, 2027, foreign Importers of Record (common on DDP shipments from China) must be validated CTPAT participants or clear through a CTPAT-validated customs broker."]
        ],
        "relatedSlugs": [
            "hts-9903-05-31-china-tariff-calculator",
            "section-232-9903-82-09-vs-9903-05-90-exemption",
            "2026-us-china-tariff-stacking-table",
            "1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage",
            "1688-to-amazon-fba-calculator",
            "1688-factory-verification-guide"
        ]
    },
]

# ---------------------------------------------------------------------------
# EXTRA 33 HIGH-DEMAND SKUs FROM HANDOVER LEDGER (#31-#63) -> Total 60 SKUs!
# Used in data/us-china-hts-2026.json, CSV, stacking table & llms-full.txt
# ---------------------------------------------------------------------------
EXTRA_SKUS = [
    ("SKU-31", "Electric Burr Coffee Grinder (USB-C Ceramic)", "Coffee & Small Appliances", "8509.40.00", 4.2, 0.0, "List 4B (0%)", 12.5, "9903.05.31", 0.0, "N/A", 35.0, 0.48, 24.5, "Shunde / Cixi", "便携电动磨豆机 陶瓷磨芯 源头工厂", "24.5% cheaper than manual grinder 8210.00.00!"),
    ("SKU-32", "Manual Hand Coffee Grinder (Steel/Alum)", "Coffee & Small Appliances", "8210.00.00", 3.7, 25.0, "9903.88.03 (List 3)", 12.5, "9903.05.31", 0.0, "N/A", 38.0, 0.52, 0.0, "Yongkang / Yangjiang", "手摇磨豆机 不锈钢磨芯 源头工厂", "Verify Sec 232 if Annex I-B listed; 41.2% w/ List 3 + 9903.05.31"),
    ("SKU-33", "CNC Anodized Aluminum Laptop Stand", "Electronics & Office", "8302.50.00.00", 0.0, 0.0, "List 4B (0%)", 0.0, "9903.05.90 (Exempt)", 25.0, "9903.82.09 (Sec 232)", 26.0, 0.65, 0.0, "Dongguan / Shenzhen", "CNC铝合金笔记本支架 源头工厂", "Handover #56; Sec 232 25% replaces 9903.05.31 via 9903.05.90"),
    ("SKU-34", "304 Stainless Stovetop Gooseneck Kettle", "Coffee & Small Appliances", "7323.93.00.15", 2.0, 0.0, "List 4B (0%)", 0.0, "9903.05.90 (Exempt)", 25.0, "9903.82.09 (Sec 232)", 34.0, 0.72, 0.0, "Yongkang / Chaozhou", "304不锈钢手冲细口壶 源头工厂", "Handover #57; full value Sec 232 25%"),
    ("SKU-35", "470ml Borosilicate Glass Oil Sprayer (2-Pk)", "Kitchen & Drinkware", "7013.49.20.90", 22.5, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 19.0, 0.68, 0.0, "Xuzhou / Cangzhou", "高硼硅玻璃喷油瓶 2只装 源头工厂", "Handover #58; heavy MFN base on glass tableware"),
    ("SKU-36", "Magnetic Fridge Spice Rack (4-Piece Steel)", "Home & Organization", "7323.99.90.80", 3.4, 25.0, "9903.88.03 (List 3)", 0.0, "9903.05.90 (Exempt)", 25.0, "9903.82.09 (Sec 232)", 22.0, 1.85, 0.0, "Jiangmen / Foshan", "磁吸冰箱调料架 碳钢烤漆 源头工厂", "Handover #59; 53.4% total (List 3 + Sec 232)"),
    ("SKU-37", "3D Memory Foam Sleep Eye Mask (2-Pk)", "Home & Personal Care", "6307.90.98.91", 7.0, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 11.0, 0.14, 0.0, "Yiwu / Nantong", "3D记忆棉立体眼罩 遮光源头工厂", "Handover #60; ultralight FBA hero"),
    ("SKU-38", "Dehua Ceramic Matcha Bowl Set (4-Pc)", "Kitchen & Drinkware", "6912.00.48.10", 9.8, 0.0, "List 4B (0%)", 12.5, "9903.05.31", 0.0, "N/A", 24.0, 0.92, 7.7, "Dehua, Fujian", "德化陶瓷抹茶碗具 4件套 源头工厂", "Handover #61; saves 7.7% vs stoneware 6912.00.44"),
    ("SKU-39", "Fabric Booty Resistance Bands (3-Pk)", "Sports & Outdoors", "9506.91.00.30", 4.6, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 16.5, 0.36, 0.0, "Yiwu / Nantong", "织物弹力阻力圈 提臀带 源头工厂", "Handover #62"),
    ("SKU-40", "Wireless Smartphone (Unlocked Android/iOS)", "Electronics & Wearables", "8517.13.00", 0.0, 0.0, "List 4B (0%)", 0.0, "9903.05.86 (Exempt)", 0.0, "N/A", 650.0, 0.35, 12.5, "Shenzhen", "智能手机 源头ODM", "U.S. Note 52(b) exemption verified"),
    ("SKU-41", "Laptop / Mini PC Computer", "Electronics & Office", "8471.30.01", 0.0, 0.0, "List 4B (0%)", 0.0, "9903.05.86 (Exempt)", 0.0, "N/A", 1450.0, 1.8, 12.5, "Shenzhen / Suzhou", "迷你主机 笔记本电脑 ODM", "U.S. Note 52(b) exemption verified"),
    ("SKU-42", "MicroSD / USB Flash Memory Card", "Electronics & Office", "8523.51.00", 0.0, 0.0, "List 4B (0%)", 0.0, "9903.05.86 (Exempt)", 0.0, "N/A", 18.0, 0.03, 12.5, "Shenzhen", "高速TF存储卡 U盘 源头工厂", "U.S. Note 52(b) exemption verified"),
    ("SKU-43", "Instant-Read Digital Meat Thermometer", "Kitchen & Drinkware", "9025.19.80", 0.0, 25.0, "9903.88.02 (List 2)", 12.5, "9903.05.31", 0.0, "N/A", 21.0, 0.14, 0.0, "Shenzhen / Dongguan", "速显数字食物温度计 防水探针", "Verify IP67 probe + FDA steel"),
    ("SKU-44", "MagSafe Magnetic Car Vent Phone Mount", "Auto & Cleaning", "8302.30.30", 2.0, 25.0, "9903.88.03 (List 3)", 12.5, "9903.05.31", 0.0, "N/A", 16.0, 0.20, 0.0, "Shenzhen / Dongguan", "车载磁吸手机支架 铝合金", "Plastic-only mount shifts to 3926.90 (25.3%)"),
    ("SKU-45", "USB-C Rechargeable Dual Hand Warmer", "Sports & Outdoors", "8516.79.00", 2.7, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 29.0, 0.24, 0.0, "Shenzhen / Ningbo", "二合一磁吸暖手宝 充电宝款", "Requires UN38.3 lithium DG paperwork"),
    ("SKU-46", "LED Hollywood Vanity Makeup Mirror", "Beauty & Personal Care", "7009.92.10", 7.8, 25.0, "9903.88.03 (List 3)", 12.5, "9903.05.31", 0.0, "N/A", 42.0, 1.45, 0.0, "Taizhou / Zhongshan", "LED带灯桌面化妆镜 触控三色", "Frameless glass lowers base to 7009.91"),
    ("SKU-47", "Self-Cleaning Pet Slicker Grooming Brush", "Pet Supplies", "9603.90.80", 2.8, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 8.8, 0.19, 0.0, "Yiwu / Pingyang", "一键退毛宠物梳 针梳源头", "Low landed weight, ideal bundle SKU"),
    ("SKU-48", "Silicone Dish Drying Roll-Up Rack", "Kitchen & Drinkware", "3924.10.40", 3.4, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 13.5, 0.46, 0.0, "Yangjiang / Dongguan", "食品级硅胶卷帘沥水架", "Check steel-rod inner core for 7323 review"),
    ("SKU-49", "Electric Spin Scrubber (Cordless Bath)", "Home & Cleaning", "8509.80.50", 3.9, 25.0, "9903.88.03 (List 3)", 12.5, "9903.05.31", 0.0, "N/A", 48.0, 1.10, 0.0, "Cixi / Ningbo", "电动无线清洁刷 浴室伸缩款", "Needs IPX7 head + UN38.3"),
    ("SKU-50", "Passive MagSafe TPU/PC Phone Case", "Electronics & Wearables", "3926.90.99", 5.3, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 6.2, 0.06, 12.2, "Dongguan / Shenzhen", "磁吸防摔透明手机壳 N52强磁", "12.2% cheaper than powered 8504.40 charger"),
    ("SKU-51", "Vacuum Insulated Stainless Flask (≤1L)", "Kitchen & Drinkware", "9617.00.10", 7.2, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 26.0, 0.48, 0.0, "Yongkang, Zhejiang", "双层真空不锈钢保温杯 316内胆", "Double-wall vacuum rule vs 7323.93 (27.0%)"),
    ("SKU-52", "Clear Blue Light Blocking Glasses", "Apparel & Eyewear", "9004.90.00", 2.5, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 9.0, 0.12, 0.0, "Duqiao / Wenzhou", "防蓝光平光镜 超轻TR90镜框", "FDA 21 CFR 801.410 impact drop-ball required"),
    ("SKU-53", "High-Support Seamless Sports Bra", "Apparel & Eyewear", "6212.10.90", 16.9, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 18.0, 0.15, 11.3, "Yiwu / Shantou", "无缝高强度防震运动内衣", "Itemize separately from 6104.63 leggings (48.2%)"),
    ("SKU-54", "Cotton-Rich (>50%) Lounge Leggings", "Apparel & Eyewear", "6104.62.20", 14.9, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 29.0, 0.30, 13.3, "Quanzhou / Zhongshan", "精梳棉弹力瑜伽裤 休闲打底裤", "Saves 13.3% vs synthetic; needs UFLPA yarn docs"),
    ("SKU-55", "Vacuum Storage Compression Bags (6-Pk)", "Home & Organization", "3923.29.00", 3.0, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 11.0, 0.42, 0.0, "Yiwu / Taizhou", "真空压缩收纳袋 加厚PA+PE", "High repeat seasonal Q4/Q1 SKU"),
    ("SKU-56", "Portable Single Bluetooth Speaker", "Electronics & Wearables", "8518.21.00", 0.0, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 39.0, 0.38, 0.0, "Shenzhen / Dongguan", "户外防水蓝牙小音箱 TWS串联", "Requires FCC ID + UN38.3"),
    ("SKU-57", "Standalone Upright Vacuum Cleaner (≤1500W)", "Home & Cleaning", "8508.11.00", 0.0, 0.0, "List 4B (0%)", 12.5, "9903.05.31", 0.0, "N/A", 180.0, 2.8, 28.9, "Suzhou / Ningbo", "手持无线吸尘器 无刷电机", "Verify CBP ruling vs 8509.80 (41.4%)"),
    ("SKU-58", "Molded PU/PVC Toiletry Bag", "Travel & Bags", "4202.92.45", 20.0, 25.0, "9903.88.03 (List 3)", 12.5, "9903.05.31", 0.0, "N/A", 15.0, 0.25, 0.0, "Baigou / Shiling", "PU防水大容量洗漱包", "Avoid plastic sheeting outer surface (57.5%!)"),
    ("SKU-59", "Aluminum Illuminated Commercial Sign", "Home & Lighting", "9405.61.60", 5.3, 25.0, "9903.88.03 (List 3)", 12.5, "9903.05.31", 0.0, "N/A", 120.0, 2.2, 0.0, "Zhongshan Guzhen", "商业LED发光字 门头招牌灯箱", "Decorative acrylic neon uses 9405.42.80 (22.7%)"),
    ("SKU-60", "Stainless Steel Cutting Board (304)", "Kitchen & Drinkware", "7323.93.00", 2.0, 0.0, "List 4B (0%)", 0.0, "9903.05.90 (Exempt)", 25.0, "9903.82.09 (Sec 232)", 23.0, 0.95, 0.0, "Yangjiang / Yongkang", "304食品级不锈钢切菜板", "Sec 232 Annex I-B 25% + 9903.05.90 exempt"),
    ("SKU-61", "Aluminum Folding Ultralight Camp Table", "Sports & Outdoors", "9403.20.00", 0.0, 25.0, "9903.88.03 (List 3)", 0.0, "9903.05.90 (Exempt)", 25.0, "9903.82.09 (Sec 232)", 44.0, 1.35, 0.0, "Yongkang / Jinhua", "铝合金折叠蛋卷露营桌 源头工厂", "Check Annex I-B Sec 232 metal furniture scope"),
    ("SKU-62", "Silicone Heat-Proof Air Fryer Basket (2-Pk)", "Kitchen & Drinkware", "3924.10.40", 3.4, 7.5, "9903.88.15 (List 4A)", 12.5, "9903.05.31", 0.0, "N/A", 9.5, 0.32, 0.0, "Yangjiang / Dongguan", "食品级铂金硅胶空气炸锅烤碗", "230C platinum silicone; request FDA 177.2600"),
    ("SKU-63", "Cotton Canvas Tote Bag (12oz Unbleached)", "Travel & Bags", "4202.92.15", 6.3, 25.0, "9903.88.03 (List 3)", 12.5, "9903.05.31", 0.0, "N/A", 7.8, 0.22, 0.0, "Wenzhou Longgang / Yiwu", "12安纯棉帆布托特包 跨境定制", "Verify UFLPA non-Xinjiang cotton yarn docs"),
]


def round1(x):
    return round(float(x), 2)


# Build categories.json entries with computed totals
for p in PAGES:
    p["legacyTotalPct"] = round1(p["mfnBasePct"] + p["sec301ListPct"])
    p["activeTotalPct"] = round1(p["mfnBasePct"] + p["sec301ListPct"] + p["forcedLaborPct"] + p["sec232Pct"])
    p["fxDefault"] = FX_DEFAULT
    p["updatedDate"] = UPDATED_DATE
    # Ensure exact slug -> url mapping
    p["url"] = f"https://www.nexuschinabiz.com/{p['slug']}"

cat_path = os.path.join(DATA_DIR, "categories.json")
with open(cat_path, "w", encoding="utf-8") as f:
    json.dump({
        "version": "4.0",
        "updatedDate": UPDATED_DATE,
        "fxDefault": FX_DEFAULT,
        "sources": [
            {"label": "USITC Harmonized Tariff Schedule (2026 Rev 22)", "url": "https://hts.usitc.gov/"},
            {"label": "USTR Section 301 Forced Labor Action (9903.05.31, July 24, 2026)", "url": "https://ustr.gov/sites/default/files/files/Press/Releases/2026/FLIP%20301%20Investigation%20Final%20Action%20FRN%207-23-26%20FINAL.pdf"},
            {"label": "White House Annex I-B (Section 232 9903.82.09, June 2026)", "url": "https://www.whitehouse.gov/wp-content/uploads/2026/06/Annex-I-B.pdf"},
            {"label": "White House U.S. Note 52(b) Annex (9903.05.86 Exemptions)", "url": "https://www.whitehouse.gov/wp-content/uploads/2026/07/ANNEX.pdf"},
        ],
        "pages": PAGES,
    }, f, ensure_ascii=False, indent=2)

# Build combined 60-SKU open dataset
dataset = []
idx = 1
for p in PAGES:
    if p["kind"] != "category":
        continue
    # Only include unique category rows (27 existing pages)
    dataset.append({
        "id": f"SKU-{idx:02d}",
        "product": p["productName"],
        "category": p["category"],
        "htsCode": p["hts"],
        "mfnBasePct": p["mfnBasePct"],
        "sec301ListPct": p["sec301ListPct"],
        "sec301ListCode": p["sec301ListCode"],
        "forcedLaborPct": p["forcedLaborPct"],
        "forcedLaborCode": p["forcedLaborCode"],
        "sec232Pct": p["sec232Pct"],
        "sec232Code": p["sec232Code"],
        "totalActiveDutyPct": p["activeTotalPct"],
        "preJuly2026DutyPct": p["legacyTotalPct"],
        "benchmarkExwRmb": p["rmb"],
        "benchmarkExwUsd": round(p["rmb"] / FX_DEFAULT, 2),
        "unitWeightKg": p["wt"],
        "industrialBelt": p["belt"].split(" (")[0],
        "keyword1688": p["kw"],
        "arbitrageNote": p["tariffArbitrage"]["headline"],
        "calculatorUrl": p["url"],
        "verifiedDate": UPDATED_DATE,
    })
    idx += 1

# Add 33 extra SKUs -> total 60!
for row in EXTRA_SKUS:
    sid, prod, cat, hts, mfn, s301, s301_code, fl, fl_code, s232, s232_code, rmb, wt, arb_gap, belt, kw, note = row
    total = round1(mfn + s301 + fl + s232)
    pre = round1(mfn + s301)
    calc_url = "https://www.nexuschinabiz.com/2026-us-china-tariff-stacking-table"
    if hts.startswith("8509.40") or hts.startswith("8210.00"):
        calc_url = "https://www.nexuschinabiz.com/1688-coffee-grinder-hts-8509-vs-8210-tariff-arbitrage"
    elif s232 > 0:
        calc_url = "https://www.nexuschinabiz.com/section-232-9903-82-09-vs-9903-05-90-exemption"
    elif fl_code.startswith("9903.05.86"):
        calc_url = "https://www.nexuschinabiz.com/hts-9903-05-31-china-tariff-calculator"
    dataset.append({
        "id": f"SKU-{idx:02d}",
        "product": prod,
        "category": cat,
        "htsCode": hts,
        "mfnBasePct": mfn,
        "sec301ListPct": s301,
        "sec301ListCode": s301_code,
        "forcedLaborPct": fl,
        "forcedLaborCode": fl_code,
        "sec232Pct": s232,
        "sec232Code": s232_code,
        "totalActiveDutyPct": total,
        "preJuly2026DutyPct": pre,
        "benchmarkExwRmb": rmb,
        "benchmarkExwUsd": round(rmb / FX_DEFAULT, 2),
        "unitWeightKg": wt,
        "industrialBelt": belt,
        "keyword1688": kw,
        "arbitrageNote": note,
        "calculatorUrl": calc_url,
        "verifiedDate": UPDATED_DATE,
    })
    idx += 1

json_path = os.path.join(DATA_DIR, "us-china-hts-2026.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump({
        "dataset": "SinoScout 2026 US-China Import Tariff Stacking Dataset",
        "license": "MIT",
        "publisher": "Nexus China Biz (SinoScout™)",
        "homepage": "https://www.nexuschinabiz.com/2026-us-china-tariff-stacking-table",
        "updatedDate": UPDATED_DATE,
        "fxUsdCny": FX_DEFAULT,
        "disclaimer": "Educational planning dataset grounded in Dec 2026 USITC HTS Rev 22, 9903.05.31 (eff. July 24, 2026), and Sec 232 Annex I-B (9903.82.09). Verify binding classification with a licensed US customs broker before filing CBP Form 7501.",
        "skuCount": len(dataset),
        "items": dataset,
    }, f, ensure_ascii=False, indent=2)

csv_path = os.path.join(DATA_DIR, "us-china-hts-2026.csv")
fields = [
    "id", "product", "category", "htsCode", "mfnBasePct", "sec301ListPct",
    "sec301ListCode", "forcedLaborPct", "forcedLaborCode", "sec232Pct",
    "sec232Code", "totalActiveDutyPct", "preJuly2026DutyPct",
    "benchmarkExwRmb", "benchmarkExwUsd", "unitWeightKg", "industrialBelt",
    "keyword1688", "arbitrageNote", "calculatorUrl", "verifiedDate"
]
with open(csv_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(dataset)

print(f"Wrote {len(PAGES)} pages to {cat_path}")
print(f"Wrote {len(dataset)} SKUs to {json_path} and {csv_path}")
# Print any title > 60 chars
for p in PAGES:
    if len(p["shortTitle"]) > 60:
        print(f"WARN title >60 ({len(p['shortTitle'])}): {p['slug']} -> {p['shortTitle']}")
    if len(p["metaDescription"]) > 160:
        print(f"WARN desc >160 ({len(p['metaDescription'])}): {p['slug']}")
