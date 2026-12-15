package mathlibstats

import (
	"fmt"
	"os"
	"path/filepath"
	"sort"
	"strings"
	"testing"
)

// region header
const header = `/-
Copyright (c) 2024 Andrew Yang. All rights reserved.
-/
module

public import Mathlib.LinearAlgebra.Dimension.Finite
meta import Lean.Elab.Command -- for the linter

/-!
# The rank nullity theorem
-/`

func ExampleImports() {
	fmt.Println(Imports(header))
	// Output:
	// [Mathlib.LinearAlgebra.Dimension.Finite Lean.Elab.Command]
}

// endregion

// region tiny
// tiny is a library of four files with a diamond of imports.
var tiny = map[string]*File{
	"Mathlib.Logic.Basic":   {Imports: []string{"Init"}},
	"Mathlib.Order.Basic":   {Imports: []string{"Mathlib.Logic.Basic"}},
	"Mathlib.Algebra.Group": {Imports: []string{"Mathlib.Logic.Basic"}},
	"Mathlib.Algebra.Order": {Imports: []string{"Mathlib.Order.Basic", "Mathlib.Algebra.Group"}},
}

func ExampleDepths() {
	depth, _ := Depths(tiny)
	for _, m := range []string{"Mathlib.Logic.Basic", "Mathlib.Order.Basic", "Mathlib.Algebra.Group",
		"Mathlib.Algebra.Order"} {
		fmt.Println(depth[m], m)
	}
	// Output:
	// 0 Mathlib.Logic.Basic
	// 1 Mathlib.Order.Basic
	// 1 Mathlib.Algebra.Group
	// 2 Mathlib.Algebra.Order
}

// endregion

func TestCycle(t *testing.T) {
	bad := map[string]*File{
		"Mathlib.A": {Imports: []string{"Mathlib.B"}},
		"Mathlib.B": {Imports: []string{"Mathlib.A"}},
	}
	if _, err := Depths(bad); err == nil {
		t.Fatal("a cycle must give an error")
	}
}

func TestReadAndFolders(t *testing.T) {
	root := t.TempDir()
	write := func(rel, src string) {
		p := filepath.Join(root, rel)
		if err := os.MkdirAll(filepath.Dir(p), 0o755); err != nil {
			t.Fatal(err)
		}
		if err := os.WriteFile(p, []byte(src), 0o644); err != nil {
			t.Fatal(err)
		}
	}
	write("Mathlib/Logic/Basic.lean", "module\nimport Init\n\ntheorem a : True := trivial\n")
	write("Mathlib/Algebra/Group.lean", "public import Mathlib.Logic.Basic\n\ndef b := 1\n")
	write("Mathlib/Algebra/Ring.lean", "import Mathlib.Algebra.Group\nimport Mathlib.Logic.Basic\n")
	files, err := Read(root)
	if err != nil {
		t.Fatal(err)
	}
	got := Folders(files)
	want := []Folder{{"Algebra", 2, 5}, {"Logic", 1, 4}}
	if fmt.Sprint(got) != fmt.Sprint(want) {
		t.Fatalf("Folders = %v, want %v", got, want)
	}
	below := Below(files, "Mathlib.Algebra.Ring", 2)
	if fmt.Sprint(below) != "[[Mathlib.Algebra.Ring Mathlib.Algebra.Group] [Mathlib.Algebra.Ring Mathlib.Logic.Basic] "+
		"[Mathlib.Algebra.Group Mathlib.Logic.Basic]]" {
		t.Fatalf("Below = %v", below)
	}
}

// TestMathlib reads the checkout in MATHLIB_DIR and writes the CSV files of
// the figures of Chapter 5 to MATHLIB_OUT. It runs only when both are set,
// as on the server that made the figures.
func TestMathlib(t *testing.T) {
	root, out := os.Getenv("MATHLIB_DIR"), os.Getenv("MATHLIB_OUT")
	if root == "" || out == "" {
		t.Skip("set MATHLIB_DIR and MATHLIB_OUT to read a checkout")
	}
	files, err := Read(root)
	if err != nil {
		t.Fatal(err)
	}
	depth, err := Depths(files)
	if err != nil {
		t.Fatal(err)
	}
	put := func(name string, lines []string) {
		if err := os.WriteFile(filepath.Join(out, name), []byte(strings.Join(lines, "\n")+"\n"), 0o644); err != nil {
			t.Fatal(err)
		}
	}
	lines, total, edges := []string{"folder,files,lines"}, 0, 0
	for _, f := range Folders(files) {
		lines = append(lines, fmt.Sprintf("%s,%d,%d", f.Name, f.Files, f.Lines))
		total += f.Lines
	}
	put("mlib-folders.csv", lines)
	hist := map[int]int{}
	deepest, sum := "", 0
	for m, d := range depth {
		hist[d]++
		sum += d
		if deepest == "" || d > depth[deepest] || d == depth[deepest] && m < deepest {
			deepest = m
		}
		for _, im := range files[m].Imports {
			if _, ok := files[im]; ok {
				edges++
			}
		}
	}
	lines = []string{"depth,files"}
	for d := 0; d <= depth[deepest]; d++ {
		lines = append(lines, fmt.Sprintf("%d,%d", d, hist[d]))
	}
	put("mlib-depth.csv", lines)
	const top = "Mathlib.LinearAlgebra.FiniteDimensional.Lemmas"
	lines = []string{"from,to"}
	for _, e := range Below(files, top, 2) {
		lines = append(lines, e[0]+","+e[1])
	}
	put("mlib-lemmas-slice.csv", lines)
	seen := map[string]bool{top: true}
	for _, e := range Below(files, top, len(files)) {
		seen[e[1]] = true
	}
	var mods []string
	for m := range files {
		mods = append(mods, m)
	}
	sort.Strings(mods)
	fmt.Printf("files %d, lines %d, imports %d\n", len(files), total, edges)
	fmt.Printf("mean depth %.1f, deepest %s at %d\n", float64(sum)/float64(len(files)), deepest, depth[deepest])
	fmt.Printf("depth of %s %d, files it needs %d\n", top, depth[top], len(seen))
}
