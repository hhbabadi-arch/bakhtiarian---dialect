search-index: $(shell test -f data/lexicon-quinquelingual.json && echo data/lexicon-quinquelingual.json) \
              data/glossary.json data/folklore.json data/locations.json
	@mkdir -p dist/site
	node scripts/build-search-index.mjs
search-index: $(shell test -f data/lexicon-quinquelingual.json && echo data/lexicon-quinquelingual.json) \
              data/glossary.json data/folklore.json data/locations.json
	@mkdir -p dist/site
	node scripts/build-search-index.mjs
EPUB := $(DIST_DIR)/bakhtiari.epub
COVER := $(SRC_DIR)/cover.jpg

# ---------- EPUB (Pandoc) ----------
epub: $(EPUB)

$(EPUB): $(MD) $(CSS) $(COVER)
	@mkdir -p $(DIST_DIR)
	pandoc $(MD) \
	  -o $(EPUB) \
	  --toc --toc-depth=2 \
	  --css=$(CSS) \
	  --epub-cover-image=$(COVER) \
	  --epub-title-page=true \
	  --split-level=1 \
	  --metadata title="فرهنگ جامع گویش بختیاری" \
	  --metadata author="[تیم پروژه]" \
	  --metadata lang=fa \
	  --metadata dir=rtl
	@echo "✓ EPUB → $(EPUB)"

all: pdf html epub
