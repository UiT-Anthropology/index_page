# SPECIES content integration

The site is generated from `data/species.json` using `python build-species.py`.
`prepare-species-assets.py` needs Pillow and pypdf and creates web copies from the
supplied originals and the six-page Luke PDF. Original media and the PDF are retained.

## Sources

- SPECIES Website Main Content.docx: identity, questions, approach, case material,
  detailed cases, and the proposal's contributor list.
- SPECIES_WP3_May_2026_aoa_fvb_aoa.docx: modelling aims, field sites and collaborators.
- SPECIES WP 3 information for website.zip: two profiles and portraits, project
  update and working conceptual diagram. Mac metadata was excluded.
- website_update_2026Sep_Florian.docx: two edited Finland field stories. References
  to missing images and unverified legal, health and monetary claims were omitted.
- website_update_LUKE_202609.pdf: research summary, five biographies and portraits,
  three cattle photos with original photographer credits, two dated activities.
- Heidi_winter_bigger.jpeg and Seal skins.JPG: portrait and materials photograph.

## Editorial points still requiring project input

- The main overview and WP3-specific contribution name different combinations of
  collaborators. Profiles preserve source-specific contributions without asserting
  that a collaborator has left the project or assigning an unconfirmed leadership role.
- Niels Martin Schmidt is named in the project overview but not the supplied WP3
  collaborator list. Confirm the current roster with the project lead.
- Confirm Nuccio Mazzullo's name spelling: the field report uses “Mazullo”. The
  site follows the main overview's “Mazzullo”.
- Two fieldwork contributors have no institution specified in the supplied text;
  no institution was guessed. Remaining portrait gaps use initials.
- Most photographs named in the Finland field report are absent from the folder.
  The hides image is not labelled as a particular location or as a photograph of
  the events in the articles. Its photographer is not specified in the source.
- Official project/institution logos, funding acknowledgement, and video/audio
  materials were not supplied in the original Drive set. The current homepage
  includes institution logos obtained separately; their sources are recorded in
  `assets/partners/sources.json`. No funding acknowledgement is inferred.
- Modelling and the conservation toolkit are described as work in development.
  This release does not fabricate a runnable model, datasets or published results.
- The homepage's existing conceptual illustration is retained, with descriptive
  alternative text distinguishing it from a field photograph.

## Structure and verification

The static output has a homepage, About, case directory, six case pages, a
contributor directory, field-notes index with integrated photos and research materials and six note pages.
Regions, contributors, notes and media can be filtered without hiding content from
visitors with JavaScript disabled. Cases, contributors, media and notes cross-link.
The existing shared header and homepage scroll animation are retained.

## Case study photographs

The six case-card covers are maintained separately from editorial figures in
`data/species.json` (`cardPhoto`). The homepage and Case Studies directory share
these covers. The Finncattle cover is the project-supplied Annu Puurunen photograph
from the Luke September 2026 PDF. No suitable live-animal photographs of the other
five species were found in the accessible SPECIES Drive folders. Their covers use
real photographs from Wikimedia Commons, saved locally as WebP. Each card credits
its photographer and links to the original and the applicable license. These are
illustrative species photographs, not necessarily photographs from SPECIES fieldwork.
