// Package mathlibstats reads a checkout of Mathlib. It counts the files and
// the lines of each folder, reads the imports of each file, and computes
// the depth of each file in the import graph.
package mathlibstats

import (
	"fmt"
	"io/fs"
	"os"
	"path/filepath"
	"sort"
	"strings"
)

// File is one Lean file of the library.
type File struct {
	Module  string
	Lines   int
	Imports []string
}

// region imports
// Imports reads the header of a Lean file and returns the modules that it
// imports. The header is the part before the first command: comments, the
// keyword module, and the import lines, which may start with public or meta.
func Imports(src string) []string {
	var out []string
	inComment := false
	for _, line := range strings.Split(src, "\n") {
		line = strings.TrimSpace(line)
		if inComment {
			if strings.Contains(line, "-/") {
				inComment = false
			}
			continue
		}
		if i := strings.Index(line, "--"); i >= 0 {
			line = strings.TrimSpace(line[:i])
		}
		switch {
		case line == "" || line == "module":
			continue
		case strings.HasPrefix(line, "/-!"):
			return out
		case strings.HasPrefix(line, "/-"):
			inComment = !strings.Contains(line, "-/")
			continue
		}
		words := strings.Fields(line)
		for len(words) > 0 && (words[0] == "public" || words[0] == "meta") {
			words = words[1:]
		}
		if len(words) == 0 || words[0] != "import" {
			return out
		}
		for _, w := range words[1:] {
			if w != "all" {
				out = append(out, w)
			}
		}
	}
	return out
}

// endregion

// Read walks the folder Mathlib of a checkout and reads each Lean file.
// The module of Mathlib/Algebra/Group/Basic.lean is Mathlib.Algebra.Group.Basic.
func Read(root string) (map[string]*File, error) {
	files := map[string]*File{}
	err := filepath.WalkDir(filepath.Join(root, "Mathlib"), func(path string, d fs.DirEntry, err error) error {
		if err != nil || d.IsDir() || !strings.HasSuffix(path, ".lean") {
			return err
		}
		src, err := os.ReadFile(path)
		if err != nil {
			return err
		}
		rel, _ := filepath.Rel(root, path)
		mod := strings.ReplaceAll(strings.TrimSuffix(rel, ".lean"), string(filepath.Separator), ".")
		files[mod] = &File{Module: mod, Lines: strings.Count(string(src), "\n"), Imports: Imports(string(src))}
		return nil
	})
	return files, err
}

// region depth
// Depths gives each file its depth in the import graph: 0 for a file that
// imports no file of the library, and otherwise one more than the largest
// depth of the files that it imports. Imports from outside the library,
// such as Lean itself, do not count.
func Depths(files map[string]*File) (map[string]int, error) {
	depth := map[string]int{}
	busy := map[string]bool{}
	var visit func(m string) (int, error)
	visit = func(m string) (int, error) {
		if d, ok := depth[m]; ok {
			return d, nil
		}
		if busy[m] {
			return 0, fmt.Errorf("import cycle through %s", m)
		}
		busy[m] = true
		d := 0
		for _, im := range files[m].Imports {
			if _, ok := files[im]; !ok {
				continue
			}
			e, err := visit(im)
			if err != nil {
				return 0, err
			}
			d = max(d, e+1)
		}
		depth[m] = d
		return d, nil
	}
	for m := range files {
		if _, err := visit(m); err != nil {
			return nil, err
		}
	}
	return depth, nil
}

// endregion

// Folder holds the counts of one top folder, such as Algebra.
type Folder struct {
	Name         string
	Files, Lines int
}

// Folders counts the files and lines under each top folder, largest first.
// A file directly in Mathlib, such as Mathlib/Tactic.lean, counts for the
// folder of the same name.
func Folders(files map[string]*File) []Folder {
	count := map[string]*Folder{}
	for m, f := range files {
		name := strings.Split(m, ".")[1]
		if count[name] == nil {
			count[name] = &Folder{Name: name}
		}
		count[name].Files++
		count[name].Lines += f.Lines
	}
	var out []Folder
	for _, c := range count {
		out = append(out, *c)
	}
	sort.Slice(out, func(i, j int) bool {
		if out[i].Files != out[j].Files {
			return out[i].Files > out[j].Files
		}
		return out[i].Name < out[j].Name
	})
	return out
}

// Below returns the edges of the import graph that start at m and go down
// at most levels steps, in the order of the imports.
func Below(files map[string]*File, m string, levels int) [][2]string {
	var out [][2]string
	seen := map[string]bool{m: true}
	front := []string{m}
	for k := 0; k < levels; k++ {
		var next []string
		for _, a := range front {
			for _, b := range files[a].Imports {
				if _, ok := files[b]; !ok {
					continue
				}
				out = append(out, [2]string{a, b})
				if !seen[b] {
					seen[b] = true
					next = append(next, b)
				}
			}
		}
		front = next
	}
	return out
}
