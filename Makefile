PYTHON ?= python3
CAS ?= cas_0

.PHONY: run test clean

# Lance un cas test (par défaut cas_0 ; autre cas : make run CAS=cas_1)
# PYTHONPATH=. permet à ode_mc.py de trouver le param.py du dossier du cas
run:
	cd fich_cas_test/$(CAS) && PYTHONPATH=. $(PYTHON) ../../ode_mc.py

# Lance les cas tests avec le script BNR.py
test:
	cd fich_cas_test && PYTHONPATH=. $(PYTHON) BNR.py

# Supprime les fichiers générés
clean:
	rm -f fich_cas_test/*/rez.txt fich_cas_test/*/gnu.plot
	rm -rf __pycache__ fich_cas_test/*/__pycache__
