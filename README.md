# Offline Education Quiz App

## Research Problem
In Afghanistan, girls cannot continue their education after grade 6 due to school restrictions, and internet access is also limited in many regions. This makes it difficult for them to use online learning platforms. Therefore, this project aims to provide a simple offline educational tool that allows self-study and self-assessment without requiring internet access or physical educational place 
## Motivation 
The motivation for this project comes from the educational challenges faced by students who do not have consistent access to schools, learning environments, or internet connectivity. This makes continuous learning difficult despite their willingness to study. The aim of this project is to provide an offline, simple, and accessible learning tool that supports self-study and self-assessment without external dependencies.
## Control flow 
The application uses a QStackedWidget to manage multiple pages. Navigation between pages is controlled through button click events that change the current index. On the final page, user inputs are collected and processed when the submit button is pressed. The system evaluates the answers, calculates the score, and displays the result dynamically on the interface.
## Implementation strategy
The system was developed using a UI-first approach with Qt Designer to create a multi-page interface. The UI was then converted into Python code using PySide6 tools. Navigation between pages was implemented using stacked widget index control. The quiz logic was added using event-driven programming, where user inputs are evaluated upon submission and results are displayed dynamically.