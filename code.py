def sort(width, height, length, mass):
    # Calculate volume
    volume = width * height * length

    # Determine bulky condition
    bulky = False
    if volume >= 1000000 or width >= 150 or height >= 150 or length >= 150:
        bulky = True

    # Determine heavy condition
    heavy = False
    if mass >= 20:
        heavy = True

    # Decision logic
    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"


def run_tests():
    tests = [
        # STANDARD cases
        ((50, 40, 30, 10), "STANDARD"),
        ((50, 40, 149.99, 19.9), "STANDARD"), # just below bulky/heavy thresholds
        # SPECIAL (bulky only)
        ((200, 50, 50, 10), "SPECIAL"),   # one dimension >= 150
        ((100, 100, 100, 10), "SPECIAL"), # volume = 1,000,000 exactly
        # SPECIAL (heavy only)
        ((50, 50, 50, 20), "SPECIAL"),    # mass = 20
        # REJECTED (both bulky and heavy)
        ((200, 200, 200, 25), "REJECTED"), # massive and heavy
        ((150, 100, 100, 20), "REJECTED"), # boundary bulky + boundary heavy
    ]
    
    for i, (args, expected) in enumerate(tests, 1):
        result = sort(*args)
        assert result == expected, f"Test {i} failed: got {result}, expected {expected}"
    print("All tests passed!")

# Run validation
run_tests()