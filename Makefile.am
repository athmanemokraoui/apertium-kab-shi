LANG1=kab
LANG2=shi
PREFIX1=$(LANG1)-$(LANG2)
PREFIX2=$(LANG2)-$(LANG1)

TARGETS_COMMON = \
	$(PREFIX1).autobil.bin \
	$(PREFIX2).autobil.bin \
	$(PREFIX1).t1x.bin \
	$(PREFIX2).t1x.bin

$(PREFIX1).autobil.bin: $(BASENAME).$(PREFIX1).dix
	lt-comp lr $< $@

$(PREFIX2).autobil.bin: $(BASENAME).$(PREFIX1).dix
	lt-comp rl $< $@

$(PREFIX1).t1x.bin: $(BASENAME).$(PREFIX1).t1x
	apertium-validate-transfer $<
	apertium-preprocess-transfer $< $@

$(PREFIX2).t1x.bin: $(BASENAME).$(PREFIX2).t1x
	apertium-validate-transfer $<
	apertium-preprocess-transfer $< $@

all-local: $(TARGETS_COMMON)
	apertium-validate-modes modes.xml
	apertium-gen-modes modes.xml

CLEANFILES = $(TARGETS_COMMON)
clean-local:
	rm -rf modes

EXTRA_DIST = \
	$(BASENAME).$(PREFIX1).dix \
	$(BASENAME).$(PREFIX1).t1x \
	$(BASENAME).$(PREFIX2).t1x \
	modes.xml

BASENAME=apertium-$(PREFIX1)
