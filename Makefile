PYTHON ?= python3
CAS ?= cas_0

# Liste des cas : tous les dossiers de fich_cas_test qui contiennent un param.py
LISTE_CAS := $(patsubst fich_cas_test/%/param.py,%,$(wildcard fich_cas_test/*/param.py))

.PHONY: run all test clean $(LISTE_CAS)

# make : lance le cas par défaut (cas_0)
run: $(CAS)

# make <cas> : lance le cas demandé (ex : make cas_Romeo)
# PYTHONPATH=. permet à ode_mc.py de trouver le param.py du dossier du cas
$(LISTE_CAS):
	@cd fich_cas_test/$@ && PYTHONPATH=. $(PYTHON) ../../ode_mc.py && $(PYTHON) ../../plot.py 
	
# make all : lance toute la base de non régression (BNR)
all: test

# Lance les cas tests avec le script BNR.py
test:
	@cd fich_cas_test && PYTHONPATH=. $(PYTHON) BNR.py

# Supprime les fichiers générés
clean:
	@rm -f fich_cas_test/*/rez.txt fich_cas_test/*/gnu.plot
	@rm -rf __pycache__ fich_cas_test/*/__pycache__
