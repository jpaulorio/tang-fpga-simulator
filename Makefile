PYTHON ?= python3
LAB_FLAGS ?=

.PHONY: help test test-workspace test-examples example-07 example-08 example-09
help:
	@echo "Use make simulate-<target> for the browser simulator, or make test for the virtual lab checks."
	@$(PYTHON) -c 'from lab.simulator import TARGETS; print("Targets:", " ".join(TARGETS))'
	@echo "Standalone chapter examples: make example-07, example-08, or example-09"

simulate-%:
	$(PYTHON) -m lab serve $* $(LAB_FLAGS)

test:
	$(PYTHON) tests/acceptance.py $(LAB_FLAGS)

test-workspace:
	$(PYTHON) tests/workspace.py $(LAB_FLAGS)

test-examples:
	$(PYTHON) tests/examples.py $(LAB_FLAGS)

example-07:
	PATH="$(CURDIR)/.toolchain/cc65/bin:$$PATH" $(MAKE) -C upstream/07-what-a-processor-really-does check

example-08:
	PATH="$(CURDIR)/.toolchain/cc65/bin:$(CURDIR)/.toolchain/iverilog/bin:$$PATH" $(MAKE) -C upstream/08-memory-the-bus-and-the-first-fetch test

example-09:
	PATH="$(CURDIR)/.toolchain/cc65/bin:$(CURDIR)/.toolchain/iverilog/bin:$$PATH" $(MAKE) -C upstream/09-the-alu test
