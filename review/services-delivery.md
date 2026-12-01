# DH Construction Services review

The static website contains 13 pages. The Services directory is at `services/All_services.html`. The dropdown on the 11 editable pages contains All Services followed by the categories below. Homepage and About retain the approved navigation and assets.

| Service | File | Illustrated sub-services |
|---|---|---:|
| Construction | `services/Buliding_Construction.html` | 8 |
| Office Infrastructure | `services/Infrastructure.html` | 8 |
| Renovation | `services/Building_rennovation.html` | 8 |
| Interior Design | `services/interior_designs.html` | 8 |
| Carpentry | `services/Carpentry.html` | 7 |
| Partitions | `services/Glass.html` | 8 |
| Vinyl Flooring | `services/Vinyl_Flooring.html` | 9 |
| Painting & Finishing | `services/falseceling.html` | 9 |

## Implementation

The directory links directly to each service. The detail pages include approved scopes, work sequences, planning questions, related services and enquiries. Existing page-specific tools include the painting estimator, glass/gypsum comparison, gallery filters, image viewers and FAQ accordions. Existing anchors are listed in `review/services-baseline.json` and checked in the test suite.

Carpentry records the item and approximate dimensions. Vinyl Flooring records the intended system, area, existing substrate and use. The eight service forms and the existing Home and Contact forms use the same consent-based WhatsApp handoff. Visitors review the draft and press Send in WhatsApp.

Edit `data/service-catalogue.json` for catalogue content and run `python tools/render_shared.py` to update the marked regions. The shared renderer skips both frozen pages. Service-specific original sections can be edited directly in their HTML. The static files in this ZIP can be served without Python.

## Image inventory

Eight category lead images also serve as the detail heroes. The directory has its own design-studio image. There are 65 individual scope images and eight interior material studies. Each of these 82 compositions has two local WebP sizes, making 164 image files. See `review/service-images.txt` for every filename and depicted subject. The new images are representative AI-generated visuals. They are kept apart from the inherited project and gallery photographs.

The legacy reference galleries on service pages contain 34 externally hosted image placements. An availability notice is provided on image-host failure. The source host returned HTTP 403 from the review environment. The calculator retains its existing logic and displays its rates as illustrative. Confirm current rates before using them for quotations.

## Frozen files

| Approved source and delivered file | Matching SHA-256 |
|---|---|
| `about/about.html` | `d2c2a82b7201c0202fc96f397f9e24bb1769ff3697fb700deaf23309a243bdc4` |
| `index.html` | `3e03d117a844e4c6aa47a4cd3ed4ea297aaca6203d70e4edae7634618586b50f` |

## Verification

- Nine automated source, navigation, image and preservation tests passed. Internal link checks resolved 483 links, including 114 fragment links.
- Chromium passed 143 page/viewport checks across the 13 pages at 320–1920 px, including tablet and landscape profiles. It exercised 41 existing FAQ controls, 16 filter choices, 60 viewers and 10 estimator choices.
- The nine Services pages passed 450 image decode checks over five viewport widths. The browser recorded zero uncaught JavaScript errors and zero failed local responses in those checks.
- Keyboard, touch, focus restoration, responsive navigation and reduced-motion checks passed. An additional stress check opened and closed gallery images by keyboard 98 consecutive times.
- Enquiry tests exercised ten forms and 68 fields, including validation, consent, draft contents, blocked-popup fallback and duplicate submission prevention. Three guided assistant profiles passed. No test sent a WhatsApp message.
- Automated accessibility scans at 375 and 1440 px reported zero rule violations on the editable pages. The frozen About footer retained one pre-existing heading-order finding at each width.
- The extracted website was tested under a local server. The final ZIP was CRC-checked and its files compared with the tested payload. All baseline asset files match byte-for-byte.
