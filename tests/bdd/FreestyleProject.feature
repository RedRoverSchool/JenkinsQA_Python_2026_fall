Feature: Freestyle job

  Scenario: Create job
    When Go to NewJob
    And Type job name "test name"
    And Select job type "FreestyleProject" and click OK
    And Save config and go to Freestyle job
    Then Freestyle job name is "test name"

  Scenario: Edit job
    When Click Freestyle job "test name"
    And Click Freestyle configure
    And Type Freestyle job description as "test description"
    And Save config and go to Freestyle job
    Then Job description is "test description"

  Scenario Outline: Add new job
    When Go to NewJob
    And Type job name "<job_name>"
    And Select job type "<job_type>" and click OK
    And Go to Home page
    Then Job with name "<job_name>" is exists

  Examples:
    | job_name         | job_type            |
    | Freestyle name   | FreestyleProject    |
    | Folder name      | Folder              |

  Scenario: Rename Project Name
    When Freestyle project exists
    And Go to Home page
    And Click Rename in the project menu for "FreestyleProject"
    And Rename the project to "FreestyleProjectSuper"
    And Go to Home page
    Then "FreestyleProjectSuper" project is displayed
