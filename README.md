# Jasmine Goodsaid — GTM engineering portfolio

## Open and deploy
Open index.html in the website folder, or serve the folder with any static host. Upload the **contents of website/** to the existing hosting root. No build step or dependencies are needed. Existing colors, logo, layout, responsive navigation, career history and speaking links have been retained. Canonicals and sitemap are configured for https://www.jagoodsaid.com/.

## Content
The portfolio foregrounds GTM engineering, CRM and lead delivery, LLM workflow evaluation, API scripts, attribution, monitoring and technical operations. Readable case studies separate implemented professional projects from the explicitly labeled proposed outbound design. Project illustrations are conceptual, not screenshots or results. The public resume is a targeted version based on supplied experience; verify date/title conflicts with your employment history before publishing.

## Privacy
This is a clean deployment copy. Unlinked original MOV files and the client onboarding PDF are not included to avoid publishing unreviewed company/client data. The original supplied archive remains unchanged. Only the portfolio's public branding, site code and targeted PDF are needed. No company records or raw transcripts are included.

## Maintenance
Edit HTML or CSS directly. To regenerate canonical metadata after moving domains: python3 configure-seo.py https://www.example.com/. Update project metadata in that utility when editing case pages. Review external links and contact information before upload.

## Field Notes blog (weekly)
Posts live in `posts/` as Markdown (`YYYY-MM-DD-slug.md` with title, date, description and tags front matter). Run `python3 build-blog.py` to regenerate `blog/` (post pages, index, RSS feed), the homepage "Writing" cards and the blog URLs in `sitemap.xml`, then commit and upload as usual.

Posts dated in the future stay queued and are not published until you rebuild on or after their date, so you can write several weeks ahead and rebuild weekly. `python3 build-blog.py --preview` builds queued posts for local review only; run the normal build again before deploying. If you run `configure-seo.py`, run `build-blog.py` afterwards.
