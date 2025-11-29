
Feature: Reports, invoices and home page

  @reports
  Scenario: Verify the Reports page
    Given I am logged in
    When I open the Reports page
    Then I should see the Reports section

  @invoices
  Scenario: Verify the Invoices page
    Given I am logged in
    When I open the Invoices page
    Then I should see the Invoices section

  @home
  Scenario: Verify the Home page
    Given I am logged in
    When I open the Home page
    Then I should see the Home dashboard
