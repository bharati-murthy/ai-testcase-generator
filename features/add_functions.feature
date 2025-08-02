Feature: Addition utility
  As a developer
  I want to ensure the add function behaves correctly
  So that basic arithmetic and edge conditions are validated

  Scenario: Adding two positive integers
    Given the function "def add(a, b): return a + b"
    When I call add with 2 and 3
    Then the result should be 5

  Scenario: Adding negative and positive
    Given the function "def add(a, b): return a + b"
    When I call add with -1 and 4
    Then the result should be 3

  Scenario: Adding zero
    Given the function "def add(a, b): return a + b"
    When I call add with 0 and 7
    Then the result should be 7
