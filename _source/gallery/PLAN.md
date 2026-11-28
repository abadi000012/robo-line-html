# Category gallery plan (started 28 Nov 2026)

Goal (Abadi): every category page gets a gallery section at the end with at least 10 REAL photos of the
products in that category, from suppliers, Alibaba, 1688, Google, customers. Each photo must be the exact
same model as one of the models listed on that page. Nothing generated, nothing that only looks similar.

## Rules
1. Exact model only. A photo counts only if the machine matches a listed model: same body shape, door/window
   layout, screen position and size, top sign/canopy, number of lockers. Different colour wrap or a customer's
   own logo on the same body is fine. Same category but another body is NOT.
2. Real photos only: factory photos, installed-site photos, customer photos, videos frames. No renders, no
   AI images (a render has the same scene pasted in, e.g. the snowy lake scenes).
3. No supplier names, shop names, phone numbers, websites or logos visible. Remove with Canva only
   (Canva MCP, separate layers, delete text/logo layers). If Canva cannot remove it, do not use the photo.
4. Nothing showing 1688 or Alibaba marks, ever.
5. Record the source of every photo in `gallery/sources.csv` (never shown on the site): category, model,
   file, where it came from (supplier folder / listing id / URL), exact-model check, logo cleaned yes/no.
6. Minimum 10 per category page; if a category has several models, spread the photos across them.
   If fewer than 10 exact-model real photos exist, the page shows what is verified and the tracker says how many
   are missing: we ask the supplier for more instead of filling with look-alikes.

## Steps per category
1. Inventory: photos already on the site + supplier folder files (Sourcing Library/machines/Vending Machines/<NN category>/).
2. Listing photos: the supplier's own listing (1688 or Alibaba) gallery + description images of that model.
3. Same model elsewhere: Alibaba/1688 search by the model code and by photo (main product only, cropped),
   the same factory's other listings, Google Images / Lens with the model code, customer posts.
4. Contact sheet, judge by eye against the listed model. Keep only exact matches. Reject duplicates.
5. Logos: Canva cleanup, export 1200 px.
6. Add to `src/content/gallery.py`, `python3 _source/build.py`, check the page, commit, push.
7. If under 10: message the supplier (1688/WeChat, short warm message) for more real photos and videos.

## Order (most photos available first)
1 flower (452 supplier files), 2 cotton candy (32), 3 ice cream, 4 burger, 5 smoothie, 6 pizza, 7 hot food,
8 drinks and snacks, 9 ice, 10 cupcake, 11 perfume, 12 nail, 13 helmet cleaning, 14 golf, 15 protein shake,
16 orange juice. Reverse vending has no model page yet.

## Tracker: see gallery/TRACKER.md
