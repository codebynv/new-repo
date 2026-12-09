"""Unit tests for Phase 1 modules (01-Basics through 04-Strings)."""

import pytest


def test_basics_variables_and_operators(load_mod):
    mod_vars = load_mod("01-Python-Basics/01_variables_and_data_types.py")
    assert mod_vars.safe_parse_int("  -19 ") == -19
    assert mod_vars.safe_parse_int("3.14") is None
    assert mod_vars.safe_parse_float("nan") is None
    assert mod_vars.safe_parse_float("-inf") is None
    with pytest.raises(ValueError):
        mod_vars.format_profile("   ", 20, 8.0, True)

    mod_ops = load_mod("01-Python-Basics/02_operators_and_expressions.py")
    assert mod_ops.safe_divide(9, 0) is None
    assert mod_ops.bitwise_flags_demo(True, True, False) == 6
    with pytest.raises(ValueError):
        mod_ops.has_permission(-1, 1)


def test_unit_converter_edge_cases(load_mod):
    conv = load_mod("01-Python-Basics/03_unit_converter_cli.py")
    assert round(conv.convert_temperature(0.0, "C", "K"), 2) == 273.15
    assert round(conv.convert_length(1.0, "mi", "km"), 3) == 1.609
    assert round(conv.convert_mass(1.0, "lb", "g"), 2) == 453.59

    with pytest.raises(ValueError):
        conv.convert_temperature(float("nan"), "C", "F")
    with pytest.raises(ValueError):
        conv.convert_length(float("inf"), "m", "km")
    with pytest.raises(TypeError):
        conv.convert_temperature(True, "C", "F")


def test_conditionals_and_match_case(load_mod):
    clf = load_mod("02-Conditional-Statements/01_number_classifier_and_leap_year.py")
    assert clf.classify_number(0) == ("zero", "even")
    assert clf.is_leap_year(2000) is True
    assert clf.is_leap_year(1900) is False
    with pytest.raises(TypeError):
        clf.classify_number(True)
    with pytest.raises(ValueError):
        clf.is_leap_year(0)

    tax = load_mod("02-Conditional-Statements/02_grading_and_tax_calculator.py")
    assert tax.evaluate_grade(100) == ("A", 4.0, "Excellent")
    assert tax.calculate_progressive_tax(50_000) == 5_000.0
    with pytest.raises(ValueError):
        tax.evaluate_grade(float("nan"))
    with pytest.raises(ValueError):
        tax.calculate_progressive_tax(float("inf"))

    router = load_mod("02-Conditional-Statements/03_match_case_command_router.py")
    assert router.route_command(["mul", "3", "4"]) == "Result: 12.0"
    assert router.route_command(["div", "5", "0"]) == "Error: division by zero"
    assert router.route_command(["add", "x", "1"]).startswith("Error: invalid")


def test_loops_and_sequences(load_mod):
    pat = load_mod("03-Loops/01_multiplication_and_patterns.py")
    assert len(pat.multiplication_table(3, upto=4)) == 4
    assert pat.centered_pyramid(2) == [" *", "***"]
    with pytest.raises(ValueError):
        pat.hollow_rectangle(1, 3)

    seq = load_mod("03-Loops/02_prime_and_number_sequences.py")
    assert seq.sieve_primes(1) == []
    assert seq.is_armstrong(153) is True
    assert seq.fibonacci_sequence(0) == []
    with pytest.raises(TypeError):
        seq.sieve_primes(True)
    with pytest.raises(TypeError):
        seq.fibonacci_sequence(True)

    collatz = load_mod("03-Loops/03_collatz_and_guessing_simulation.py")
    assert collatz.collatz_sequence(1) == [1]
    assert collatz.simulate_binary_guess(1, 1, 100)[0] == 1
    with pytest.raises(ValueError):
        collatz.simulate_binary_guess(101, 1, 100)


def test_strings_processing(load_mod):
    fmt = load_mod("04-Strings/01_string_slicing_and_formatting.py")
    assert fmt.to_slug("Hello, Python World!!") == "hello-python-world"
    assert fmt.mask_sensitive_tail("secret", visible_chars=0) == "******"
    with pytest.raises(TypeError):
        fmt.mask_sensitive_tail("secret", visible_chars=True)

    cipher = load_mod("04-Strings/02_palindrome_anagram_and_cipher.py")
    assert cipher.caesar_cipher("xyzXYZ!", 2) == "zabZAB!"
    assert cipher.are_anagrams("Dormitory", "Dirty room") is True

    parser = load_mod("04-Strings/03_log_parser_and_text_validator.py")
    assert parser.evaluate_password("Abcdef1!")[0] == "Strong"
    assert parser.parse_log_line("[2026-06-25 10:00:00] INFO api: ok")["level"] == "INFO"
    assert parser.parse_log_line("invalid line") is None
