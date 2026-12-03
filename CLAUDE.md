# testRepo

Instructions for coding agents working in this repository (maintained in OperaIQ).

## Stack

FastAPI (Python): Typed Python HTTP API.

## Project rules

- Design system: light theme; fonts Open Sans (headings) and Open Sans (body); colours primary #15803d, background #f7faf7, text #14281d, accent #ca8a04, surface #e8f1ea; medium corner radius. Define these once as theme tokens and use them everywhere; do not hard-code other colours or fonts.
- have generous spacing between components

## Working agreement

- Build one OperaIQ action at a time on its own branch and open a pull request.
- Keep to the routes named in the action's spec so OperaIQ can recognise the action as built.
- Run the project's tests before pushing.
