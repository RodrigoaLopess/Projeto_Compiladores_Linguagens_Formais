.PHONY: test run
test:
	python run_tests.py
run:
	python main.py "(a|b)*c" ababac --alfabeto abc --comparar 4
