// Package efgame gives two algorithms of F2, Chapter 9. Winner decides the Ehrenfeucht-Fraïssé game of n rounds on
// two finite relational structures by search with a memo table (Algorithm alg:dfn-ef-game). Eliminate removes the
// quantifiers from a formula about a dense linear order without endpoints (Algorithm alg:dfn-dlo-qe).
package efgame

import (
	"fmt"
	"slices"
	"sort"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// LinearOrder is the structure ({0, ..., n-1}, <) with the usual order.
func LinearOrder(n int) *fol.Structure {
	return &fol.Structure{N: n, Rels: map[string]func([]int) bool{
		"<": func(a []int) bool { return a[0] < a[1] },
	}}
}

// Partial reports whether the map that sends a[i] to b[i] for each i is a partial isomorphism from A to B: it is
// well defined and injective, and it keeps each relation of the language on the chosen elements. The language has
// relation symbols only.
func Partial(lang *fol.Language, A, B *fol.Structure, a, b []int) bool {
	for i := range a {
		for j := range a {
			if (a[i] == a[j]) != (b[i] == b[j]) {
				return false
			}
		}
	}
	rels := make([]string, 0, len(lang.Rels))
	for r := range lang.Rels {
		rels = append(rels, r)
	}
	sort.Strings(rels)
	for _, r := range rels {
		for _, idx := range indexTuples(len(a), lang.Rels[r]) {
			x, y := make([]int, len(idx)), make([]int, len(idx))
			for k, i := range idx {
				x[k], y[k] = a[i], b[i]
			}
			if A.Rels[r](x) != B.Rels[r](y) {
				return false
			}
		}
	}
	return true
}

// indexTuples lists all k-tuples of numbers from 0 to n-1.
func indexTuples(n, k int) [][]int {
	out := [][]int{{}}
	for range k {
		var next [][]int
		for _, t := range out {
			for i := range n {
				next = append(next, append(slices.Clone(t), i))
			}
		}
		out = next
	}
	return out
}

// A Game is the Ehrenfeucht-Fraïssé game on the structures A and B for a relational language. Its memo table maps a
// position, the elements chosen so far with the number of rounds left, to the winner.
type Game struct {
	Lang *fol.Language
	A, B *fol.Structure
	memo map[string]bool
}

// NewGame starts the game on A and B with an empty memo table.
func NewGame(lang *fol.Language, A, B *fol.Structure) *Game {
	for r, k := range lang.Funcs {
		panic(fmt.Sprintf("efgame: the language must be relational, and it has the symbol %s of arity %d", r, k))
	}
	return &Game{Lang: lang, A: A, B: B, memo: make(map[string]bool)}
}

// Duplicator reports whether Duplicator wins the game of n rounds from the position in which a[i] in A and b[i] in
// B were chosen in round i (Algorithm alg:dfn-ef-game).
func (g *Game) Duplicator(a, b []int, n int) bool {
	// region search
	if !Partial(g.Lang, g.A, g.B, a, b) {
		return false
	}
	if n == 0 {
		return true
	}
	key := fmt.Sprint(a, b, n)
	if w, ok := g.memo[key]; ok {
		return w
	}
	win := true
	// Spoiler chooses x in A, and Duplicator needs an answer y in B; then the same with the sides exchanged.
	for x := 0; x < g.A.N && win; x++ {
		win = slices.ContainsFunc(seq(g.B.N), func(y int) bool {
			return g.Duplicator(append(slices.Clone(a), x), append(slices.Clone(b), y), n-1)
		})
	}
	for y := 0; y < g.B.N && win; y++ {
		win = slices.ContainsFunc(seq(g.A.N), func(x int) bool {
			return g.Duplicator(append(slices.Clone(a), x), append(slices.Clone(b), y), n-1)
		})
	}
	g.memo[key] = win
	return win
	// endregion
}

func seq(n int) []int {
	out := make([]int, n)
	for i := range out {
		out[i] = i
	}
	return out
}

// Winner names the player who wins the game of n rounds on A and B from the start.
func Winner(lang *fol.Language, A, B *fol.Structure, n int) string {
	if NewGame(lang, A, B).Duplicator(nil, nil, n) {
		return "Duplicator"
	}
	return "Spoiler"
}

// Rank is the largest n such that Duplicator wins the game of n rounds, searched up to max; it is max when
// Duplicator wins all games up to max rounds.
func Rank(lang *fol.Language, A, B *fol.Structure, max int) int {
	g := NewGame(lang, A, B)
	for n := 1; n <= max; n++ {
		if !g.Duplicator(nil, nil, n) {
			return n - 1
		}
	}
	return max
}

// Table writes the winners for the linear orders of sizes 1 to size: the entry in row m and column k is the largest
// number of rounds, up to max, that Duplicator wins on the orders of sizes m and k.
func Table(size, max int) string {
	lang := &fol.Language{Rels: map[string]int{"<": 2}}
	var sb strings.Builder
	for m := 1; m <= size; m++ {
		for k := 1; k <= size; k++ {
			fmt.Fprintf(&sb, "%d ", Rank(lang, LinearOrder(m), LinearOrder(k), max))
		}
		sb.WriteString("\n")
	}
	return sb.String()
}
