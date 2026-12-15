---
title: A first project
---

In @sec:ide-install the command `lake new my_project math` made a folder with some files in it. This section says what each file does, how Lake builds a project, and why a project names the exact version of Lean and of Mathlib.

## The files of a project

@fig:ide-project-tree shows the project as Lake made it, after the download of Mathlib. Three of the files are yours to edit. The others are written by Lake, or you change them only when you change versions.

::: figure fig:ide-project-tree {fig=f4-ide-project-tree width=1.0}
The folders and files of a new Lake project with Mathlib. The three files that you edit are boxed. The file `lake-manifest.json` and the folder `.lake` come from Lake when it downloads Mathlib; do not edit them.
:::

The file `lean-toolchain` has one line, the name of the toolchain. When you open the folder, elan reads this line and starts that version of Lean. If the version is not installed yet, elan installs it.

```text
leanprover/lean4:v4.36.0
```

The file `lakefile.toml` tells Lake what the project is. Here are the last two parts of the file that the command wrote with Lean `v4.36.0`. The parts above them give the name of the project and options for Lean.

```text
[[require]]
name = "mathlib"
scope = "leanprover-community"
rev = "v4.36.0"

[[lean_lib]]
name = "MyProject"
```

The part `[[require]]` says that the project needs Mathlib, from the account `leanprover-community`, at the version `v4.36.0`. Mathlib has a tag with the name of each version of Lean, and the template chose the tag with the name of the toolchain. The part `[[lean_lib]]` names a library, `MyProject`, whose files are `MyProject.lean` and the files in the folder `MyProject`.

The file `lake-manifest.json` is written by Lake. It records, for each package that the project needs, the exact commit that Lake downloaded: Mathlib and the packages that Mathlib needs. A tag names a version, and the manifest says exactly which source that was. If you keep the project in git, keep the manifest in git too. Then another person who downloads your project gets exactly your versions.

## Files that import files

The library `MyProject` starts at the file `MyProject.lean`. At first it has one line, `import MyProject.Basic`. A new file, say `MyProject/Odd.lean`, needs a line of its own there, `import MyProject.Odd`. The dots of an import follow the folders: `MyProject.Odd` is the file `MyProject/Odd.lean`.

A file can import another file of the project in the same way. If `MyProject/Odd.lean` starts with `import MyProject.Basic`, then it can use each name that `Basic.lean` defines. Imports cannot go round in a circle: if `Odd` imports `Basic`, then `Basic` cannot import `Odd`.

The command `lake build`, in the folder of the project, builds the library. It checks each file of the library, in an order in which each file comes after the files it imports. It saves the result of each file in the folder `.lake/build`, and it prints each error and warning that it finds. A clean `lake build` is the test that the whole project is correct. The editor checks only the files that you open.

## The cache of Mathlib

Lean does not read the source of Mathlib each time that you write `import Mathlib`. It reads compiled files, one `.olean` file for each Lean file, which hold the definitions and the proofs in a form that Lean loads fast. Each `.olean` file is made once, when Lean checks its source file. @fig:ide-cache shows what this means for Mathlib.

::: figure fig:ide-cache {fig=f4-ide-cache width=1.0}
Mathlib as source and as compiled files, at the version of this book, drawn to scale. The 8712 source files hold 2 368 060 lines in 118 MB. The 8712 compiled files take 5.9 GB. The command `lake exe cache get` downloads the compiled files, so that your computer does not have to make them.
:::

To make the compiled files, Lean must check every proof of Mathlib, which takes a long time on one computer. The Mathlib project checks each version once on its own servers and puts the compiled files on the web. The command `lake exe cache get` downloads the files for the exact commit in your manifest. So run it after each change of the version of Mathlib. If `lake build` starts to compile files of Mathlib, stop it with Ctrl+C and run `lake exe cache get` first.

## Why the version matters

Mathlib changes every day. New theorems come in, and old names change when the library gets a better order. A proof that works with one version of Mathlib can fail with the next.

::: example ex:ide-renamed (A name that moved)
A basis of a vector space (A1, Chapter 4) is called `Module.Basis` in the Mathlib of this book. Older versions called it `Basis`. At the version of this book, the old name is unknown.

```lean
#check @Module.Basis
```

```text
#check @Basis
```

```text
Unknown identifier `Basis`
```

A file written for an older Mathlib fails here with an unknown identifier, though its mathematics is still right. Mathlib often keeps an old name for a while after a change, as a deprecated alias with a warning that names the new one. Later the old name is removed.
:::

For this reason each project names its version, and so does this book. Every listing of the book was checked with Lean `v4.36.0` and Mathlib `v4.36.0`, the commit `fc4f59e5` of 16 November 2026. If you use this version, every listing works as printed. With a newer version, most listings still work, and the others need a new name or a new step.

To move a project to a newer version, do it on purpose and in one step. Change the tag in `lakefile.toml` and the toolchain in `lean-toolchain` to the new version. Then run `lake update`, which downloads the new Mathlib and writes a new manifest, and `lake exe cache get`. Last, run `lake build` and fix the errors one at a time, from the first.

::: check chk:ide-project
1. Which file do you change to use a newer Mathlib, and which file does Lake then change?
2. You add the file `MyProject/Sets/Basic.lean`. What is the import line for it?
3. A friend downloads your project and runs `lake build`, and Lake starts to compile thousands of files. What did your friend forget?
:::
