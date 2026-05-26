PLUGIN_NAME := sharebird-competitive-audit
VERSION := $(shell python3 -c "import json; print(json.load(open('.claude-plugin/plugin.json'))['version'])")
DIST_DIR := dist
ARTIFACT := $(DIST_DIR)/$(PLUGIN_NAME)-v$(VERSION).zip

.PHONY: help validate plugin install clean smoke smoke-all

help:
	@echo "Targets:"
	@echo "  make validate       Validate plugin.json + SKILL.md + bundled files"
	@echo "  make plugin         Build $(ARTIFACT)"
	@echo "  make install        Symlink the skill into ~/.claude/skills/ for local use"
	@echo "  make smoke          Run fill_competitive_audit.py with a sample payload"
	@echo "  make smoke-all      Alias for `make smoke` (single smoke test in this plugin)"
	@echo "  make clean          Remove dist/"

validate:
	@python3 -c "import json; json.load(open('.claude-plugin/plugin.json')); print('plugin.json OK')"
	@test -f skills/$(PLUGIN_NAME)/SKILL.md && echo "SKILL.md OK" || (echo "MISSING skills/$(PLUGIN_NAME)/SKILL.md"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/templates/competitive-audit-blank.xlsx && echo "competitive-audit-blank.xlsx OK" || (echo "MISSING blank template"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/references/rubric.md && echo "rubric.md OK" || (echo "MISSING rubric"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/references/extraction-guide.md && echo "extraction-guide.md OK" || (echo "MISSING extraction-guide"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/scripts/fill_competitive_audit.py && echo "fill_competitive_audit.py OK" || (echo "MISSING fill_competitive_audit.py"; exit 1)
	@test -f skills/$(PLUGIN_NAME)/scripts/ingest_inputs.py && echo "ingest_inputs.py OK" || (echo "MISSING ingest_inputs.py"; exit 1)

plugin: validate
	@mkdir -p $(DIST_DIR)
	@rm -f $(ARTIFACT)
	@zip -r $(ARTIFACT) .claude-plugin skills LICENSE README.md CHANGELOG.md examples \
		-x "*.DS_Store" -x "*__pycache__*" -x "*.pyc" -x "dist/*" >/dev/null
	@echo "Built $(ARTIFACT)"

install:
	@mkdir -p $$HOME/.claude/skills
	@ln -snf "$$(pwd)/skills/$(PLUGIN_NAME)" $$HOME/.claude/skills/$(PLUGIN_NAME)
	@echo "Linked $$HOME/.claude/skills/$(PLUGIN_NAME) -> $$(pwd)/skills/$(PLUGIN_NAME)"

smoke:
	@python3 scripts/smoke_fill_competitive_audit.py

smoke-all: smoke

clean:
	rm -rf $(DIST_DIR)
