# SPECIES — Sustainable Species in the Arctic

A static research website using the project's supplied Drive materials. It includes six case pages, a contributor directory, field notes with integrated media and an About page while retaining the original Arctic visual design. See `CONTENT-REVIEW.md` for sources and outstanding editorial questions.

## Production deployment

The production website is https://multispeciesarctic.com/. Deploy by pushing this repository to `origin/main` (GitHub Pages, repository root). Preserve `CNAME` and `.nojekyll`; see `GITHUB-PAGES.md`. The older ChatGPT Site is a separate preview and is not the production deployment target.

## Content maintenance

Edit `data/species.json`, then run `python build-species.py` and `python check-species.py`. The latter checks local links, fragments, image alternative text and remaining placeholders across the 25 pages. The homepage's existing layout is retained by the generator.

The complete supplied Drive collection is available at `resources.html`, with seven full-text source pages, original document downloads and all thirteen supplied photographs/diagrams. The build also regenerates the local file-to-page record in `DRIVE-CONTENT-RECORD.md`; see that file for provenance, image credits, checksums and maintenance instructions.

Use the bundled Python runtime with Pillow and pypdf to run `prepare-species-assets.py` when regenerating web images from the supplied originals. Credits are stored alongside the editorial content.

## Design references

| Reference | Useful pattern | Application here |
| --- | --- | --- |
| [Stanford Ethnography Lab](https://ethnographylab.stanford.edu/projects) | Research organized by clear themes and questions | Project areas provide an easy route into future findings |
| [Kiriwina](https://kiriwinaproject.org/) | Field research made accessible through visual storytelling | Environmental observation sits alongside lived experience |
| [Goldsmiths Centre for Visual Anthropology](https://www.gold.ac.uk/visual-anthropology/research/) | Film and photography treated as research material | Photographs and research media embedded in each field note |
| [NSIDC](https://nsidc.org/home) | Strong Arctic imagery and direct routes to research | A landscape-led hero with clear content pathways |

The fourth navigation item is **Field Notes**, intended for methods, field observations, and questions that emerge during the work.

## Files

- `index.html`: static page content
- `styles.css`: core styles
- `layout.css`: full-width four-panel glass navigation and English typography adjustments
- `assets/arctic-laser-hero.png`: conceptual image generated with the built-in image generation tool; it is not a photograph of a real field site

To preview locally, run `node preview-server.mjs` in this directory and open `http://127.0.0.1:8000`.




## Arctic map

Run `node generate-map.mjs` followed by `python build-species.py` to regenerate the country geometry and six species pins. `map_content.py` maintains representative geographic anchors and the separate button positions joined by leader lines. Muskoxen includes Kangerlussuaq and Zackenberg. These points describe research settings, not species ranges or precise field sites. Country geometry uses Natural Earth 1:50m Admin 0 (public domain): https://www.naturalearthdata.com/downloads/50m-cultural-vectors/. Greenland is labelled as part of the Kingdom of Denmark. `map.css` and `map.js` provide country highlighting, fading labels, and species navigation.

The map magnifies the Greenland–Fennoscandia research sector by 2.15× within the circular frame. The focus is (450, 360) in the original polar projection; both country geometry and geographic anchors apply this same transform. Offscreen country polygons are omitted and species buttons use separate, spaced display positions.

Map buttons use real animal photographs. Lapland cattle uses the Drive-supplied Luke / Annu Puurunen image. The other five map photographs are illustrative species images from Wikimedia Commons. Authors, source pages, licenses, and resize/display changes are recorded in `assets/map-photos/sources.json` and credited in each map popup. `PHOTO_FRAMING` in `map_content.py` controls the circular photo composition using CSS.

Field Notes combines note text, relevant photos or diagrams, image credits, and source downloads in each article. Edit each story’s `media` and `downloads` in `data/species.json`; there is no separate media directory page. Contributor portraits remain in The Team and the source library.
