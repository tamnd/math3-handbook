# Security

This repository holds the text of the handbook, the figure programs and the code examples. It has no server code and no secrets.

## Report a problem

If you find a security problem, for example a figure program or a code example that runs unsafe code, or a file that contains a secret, do not open a public issue. Report it in private to the owner of the repository (tamnd on GitHub), with the "Report a vulnerability" button on the Security tab when it is there. Give the file, the commit and the steps to see the problem.

We answer within seven days and fix a confirmed problem in the next patch release.

## Scope

The tools that read this repository (the builder `mhb`, the figure package and the templates) are in tamnd/math3-agent. Report a problem in the tools there.

An error in the mathematics is not a security problem: open an issue with the label `doubt` or use the "Fix" template.
