---
title: Install
---

A proof on paper is checked by its reader. In this book, a program checks the proof. This section says what kind of program it is, what you install, and how to get from nothing to a first file that Lean accepts.

::: definition def:ide-proof-assistant (Proof assistant) {lean="none: a proof assistant is the system itself, not an object inside it"}
A **proof assistant** is a computer program that checks proofs written in a formal language. Each definition, statement and proof is written in a language with exact rules. The program checks each step of each proof against the rules of a logic, down to the axioms. While you write, it shows what is left to prove.
:::

The program does not find most proofs for you. You give the ideas, and it checks that the ideas make a proof.

Lean 4 is the proof assistant of this book [@demoura2021]. It is also a programming language, and most of Lean is written in Lean. A file of Lean can hold definitions, statements, proofs and programs, and Lean reads all of them in the same way. Chapter 2 shows why a proof and a program can be the same kind of thing.

## The parts that you install

Lean comes in parts, each with its own job. @fig:ide-toolchain shows them as layers, each of which stands on the one below.

- `elan` installs versions of Lean and chooses the right one for each project. You install elan once. It keeps several versions side by side.
- The toolchain is one version of Lean. It holds the program `lean`, which checks a file, and the program `lake`, which builds a project of many files. A toolchain has a name such as `leanprover/lean4:v4.36.0`.
- Mathlib is the library of mathematics for Lean [@mathlib2020]. It is not part of Lean. Each project that uses it gets its own copy, of a version that the project names.
- Your project is a folder with your own files, and two small files that name the versions of Lean and Mathlib.

::: figure fig:ide-toolchain {fig=f4-ide-toolchain width=1.0}
The four layers under a Lean project. From the bottom: elan, which installs and chooses toolchains; the toolchain, with Lean and Lake; Mathlib; and your project. On the right is the file that fixes the version of each layer. The versions are those that this book uses.
:::

On top of these parts sits the editor. Lean works best with VS Code and its extension "Lean 4". The extension starts Lean in the background, sends it your file each time you type, and shows the replies: errors under the code, and the state of the proof in a separate pane.

## Install on your computer

The steps below follow the official instructions of the Lean project. Look at `lean-lang.org/install` for changes before you start.

1. Install VS Code from `code.visualstudio.com`.
2. In VS Code, open the view "Extensions", search for "Lean 4", and install the extension of the publisher `leanprover` (its id is `leanprover.lean4`).
3. The extension opens a setup guide. Follow it. It installs elan, and elan installs a toolchain.

If you prefer to install elan by hand, the command on Linux and macOS is the one below. On Windows, the manual page of the install instructions gives a command for PowerShell.

```text
curl https://elan.lean-lang.org/elan-init.sh -sSf | sh
```

After the install, a new terminal knows the commands `elan`, `lean` and `lake`. Check this with `lean --version`, which prints the version of the default toolchain.

## A project with Mathlib

Lean without a library knows the natural numbers, lists and logic, but not the real numbers, groups or vector spaces. For those you need Mathlib, and Mathlib needs a project. The official way to make one is the command below, in the folder where the project should go.

```text
lake +leanprover-community/mathlib4:lean-toolchain new my_project math
cd my_project
lake exe cache get
```

The first line asks elan for the toolchain that the newest Mathlib uses, and runs Lake from it. The word `new` makes a project, `my_project` is its name, and `math` is the template for a project that depends on Mathlib. Lake then downloads the source of Mathlib into the project. The last line downloads the compiled form of Mathlib, which takes a few gigabytes of disk space. @sec:ide-project says what each file of the project is and why the compiled form is worth the download.

Now start VS Code and open the folder `my_project` with "Open Folder". Open the file `MyProject/Basic.lean`, delete its line, and type the two lines below.

```lean
import Mathlib

#eval 2 + 2
```

A pane opens on the right: the infoview. Put the cursor on the last line. After some seconds, the infoview shows `4`. The first time takes longer, since Lean loads all of Mathlib from the disk. If you see `4`, everything works.

::: pitfall pit:ide-open-folder (Open the folder, not the file)
If you open one `.lean` file by itself, VS Code does not know which project it belongs to. Lean then uses its default toolchain without Mathlib, and the line `import Mathlib` gives an error. Always open the folder of the project, the folder that holds `lakefile.toml`. The same error comes when you make a new file outside the project folder.
:::

## The web editor

You can try Lean without any install. The page `live.lean-lang.org` runs Lean and Mathlib on a server, and shows the editor and the infoview in the web browser. Type the two lines above into it, put the cursor on the last line, and you see `4`.

The web editor is good for a first try, for the short listings of this chapter, and for a question to other people (@sec:ide-help). It has limits. The server chooses the version of Lean and Mathlib, and the version changes. Your files stay in the browser, and you cannot make a project of many files. A long file is slow. Use it to start, and move to your own computer for Chapter 2.

::: check chk:ide-install
1. Which of the four layers of @fig:ide-toolchain does each of these commands use: `elan`, `lake build`, `lean --version`?
2. You open the file `Basic.lean` of your project by itself, and `import Mathlib` is underlined in red. What do you do?
3. Name two things that the web editor cannot do and an install on your computer can.
:::
