package schreiersims

import (
	"fmt"
	"math/big"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func factorial(n int) *big.Int {
	return new(big.Int).MulRange(1, int64(n))
}

func cycle(n int) perm.Perm {
	p := make(perm.Perm, n)
	for i := range p {
		p[i] = (i + 1) % n
	}
	return p
}

func TestSymmetricAlternatingDihedral(t *testing.T) {
	for n := 2; n <= 9; n++ {
		sym := New(n, []perm.Perm{perm.MustParse("(1 2)", n), cycle(n)})
		if sym.Order().Cmp(factorial(n)) != 0 {
			t.Errorf("|S_%d| = %v", n, sym.Order())
		}
		if n >= 3 {
			var threes []perm.Perm
			for i := 3; i <= n; i++ {
				threes = append(threes, perm.MustParse(fmt.Sprintf("(1 2 %d)", i), n))
			}
			alt := New(n, threes)
			half := new(big.Int).Div(factorial(n), big.NewInt(2))
			if alt.Order().Cmp(half) != 0 {
				t.Errorf("|A_%d| = %v", n, alt.Order())
			}
			if alt.Contains(perm.MustParse("(1 2)", n)) {
				t.Errorf("A_%d contains a transposition", n)
			}
			if n >= 4 && !alt.Contains(perm.MustParse("(1 3)(2 4)", n)) {
				t.Errorf("A_%d misses (1 3)(2 4)", n)
			}
			ref := perm.Identity(n)
			for i := range ref {
				ref[i] = (n - i) % n
			}
			dih := New(n, []perm.Perm{cycle(n), ref})
			if dih.Order().Int64() != int64(2*n) {
				t.Errorf("|D_%d| = %v", n, dih.Order())
			}
		}
	}
}

// The trivial group has an empty chain and order 1.
func TestTrivial(t *testing.T) {
	c := New(4, []perm.Perm{perm.Identity(4)})
	if c.Order().Int64() != 1 || !c.Contains(perm.Identity(4)) || c.Contains(cycle(4)) {
		t.Error("trivial group")
	}
}

// The fifteen puzzle with the blank in its home cell 15. A loop of the
// blank round a 2 by 2 block, reached from the home cell and back, turns
// three tiles. These nine loops generate A_15 on the tiles.
func TestFifteen(t *testing.T) {
	var gens []perm.Perm
	for r := range 3 {
		for c := range 3 {
			out := strings.Repeat("U", 2-r) + strings.Repeat("L", 2-c)
			back := strings.Repeat("R", 2-c) + strings.Repeat("D", 2-r)
			g := Fifteen(15, out+"ULDR"+back)
			if g[15] != 15 || g.Order() != 3 {
				t.Fatalf("loop at block (%d, %d) gives %v", r, c, g)
			}
			gens = append(gens, g)
		}
	}
	ch := New(16, gens)
	want := new(big.Int).Div(factorial(15), big.NewInt(2))
	if ch.Order().Cmp(want) != 0 {
		t.Errorf("fifteen puzzle: order %v, want %v", ch.Order(), want)
	}
	// Swapping the tiles 14 and 15, in the cells 13 and 14, is not reachable.
	if ch.Contains(perm.MustParse("(14 15)", 16)) {
		t.Error("the swap of 14 and 15 should not be reachable")
	}
	if !ch.Contains(Fifteen(15, "LLLUUURRRDDD")) {
		t.Error("a walk round the board should be reachable")
	}
}

// The eight puzzle on the 3 by 3 board, played in the lower right corner
// of the 4 by 4 board. The four loops of the blank generate A_8 on the
// eight tiles.
func TestEight(t *testing.T) {
	var gens []perm.Perm
	for r := 1; r <= 2; r++ {
		for c := 1; c <= 2; c++ {
			out := strings.Repeat("U", 2-r) + strings.Repeat("L", 2-c)
			back := strings.Repeat("R", 2-c) + strings.Repeat("D", 2-r)
			gens = append(gens, Fifteen(15, out+"ULDR"+back))
		}
	}
	ch := New(16, gens)
	if ch.Order().Int64() != 20160 {
		t.Errorf("eight puzzle: order %v, want 20160", ch.Order())
	}
}

// The Rubik cube as a group of permutations of its 48 moving facelets,
// numbered as in the GAP example "Analyzing Rubik's Cube with GAP" by
// Martin Schönert (https://www.gap-system.org/Doc/Examples/rubik.html):
// top 1-8, left 9-16, front 17-24, right 25-32, rear 33-40, bottom 41-48,
// each face row by row without its centre. The six generators are the
// quarter turns of the faces top, left, front, right, rear and bottom.
var rubik = []string{
	"(1 3 8 6)(2 5 7 4)(9 33 25 17)(10 34 26 18)(11 35 27 19)",
	"(9 11 16 14)(10 13 15 12)(1 17 41 40)(4 20 44 37)(6 22 46 35)",
	"(17 19 24 22)(18 21 23 20)(6 25 43 16)(7 28 42 13)(8 30 41 11)",
	"(25 27 32 30)(26 29 31 28)(3 38 43 19)(5 36 45 21)(8 33 48 24)",
	"(33 35 40 38)(34 37 39 36)(3 9 46 32)(2 12 47 29)(1 14 48 27)",
	"(41 43 48 46)(42 45 47 44)(14 22 30 38)(15 23 31 39)(16 24 32 40)",
}

func TestRubik(t *testing.T) {
	var gens []perm.Perm
	for _, s := range rubik {
		gens = append(gens, perm.MustParse(s, 48))
	}
	ch := New(48, gens)
	want, _ := new(big.Int).SetString("43252003274489856000", 10)
	if ch.Order().Cmp(want) != 0 {
		t.Errorf("Rubik cube: order %v, want %v", ch.Order(), want)
	}
	var sizes []int
	for _, o := range ch.Orbit {
		sizes = append(sizes, len(o))
	}
	t.Logf("Rubik cube: base %v, orbit sizes %v", ch.Base, sizes)
	// A twist of one corner, with the facelets 1, 9 and 35, is not a move.
	if ch.Contains(perm.MustParse("(1 9 35)", 48)) {
		t.Error("a single corner twist should not be in the group")
	}
	// A flip of one edge, with the facelets 2 and 34, is not a move either.
	if ch.Contains(perm.MustParse("(2 34)", 48)) {
		t.Error("a single edge flip should not be in the group")
	}
	// The commutator of two face turns is a move.
	u, r := gens[0], gens[3]
	com := perm.Mul(perm.Mul(u, r), perm.Mul(u.Inv(), r.Inv()))
	if !ch.Contains(com) {
		t.Error("the commutator of U and R should be in the group")
	}
}

// The two face turns U and R generate a subgroup of the cube group, the
// positions that a solver reaches with these two faces alone.
func TestRubikTwoFaces(t *testing.T) {
	u := perm.MustParse(rubik[0], 48)
	r := perm.MustParse(rubik[3], 48)
	ch := New(48, []perm.Perm{u, r})
	if ch.Order().Int64() != 73483200 {
		t.Errorf("<U, R>: order %v, want 73483200", ch.Order())
	}
}
