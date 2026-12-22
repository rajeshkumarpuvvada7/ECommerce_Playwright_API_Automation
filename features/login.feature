Feature: User Login

  As a registered user
  I want to login to the application
  So that I can access my account

  Background:
    Given the user is on the login page

  Scenario: Successful login with valid credentials
    When the user enters valid credentials
    And the user clicks the login button
    Then the user should be logged in successfully

  Scenario: Login with invalid credentials
    When the user enters invalid credentials
    And the user clicks the login button
    Then an error message should be displayed

  Scenario: Logout from the application
    Given the user is logged in successfully
    When the user clicks the logout button
    Then the user should be redirected to the login page