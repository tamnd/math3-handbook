package polya

import (
	"fmt"
	"math/big"
	"testing"
)

func ints64(xs []*big.Int) []int64 {
	out := make([]int64, len(xs))
	for i, x := range xs {
		out[i] = x.Int64()
	}
	return out
}

func TestCyclicMatchesGroup(t *testing.T) {
	for n := 1; n <= 12; n++ {
		var rots [][]int
		for r := range n {
			rots = append(rots, Rotation(n, r))
		}
		a, b := Cyclic(n), FromGroup(n, rots)
		if fmt.Sprint(a) != fmt.Sprint(b) {
			t.Fatalf("n = %d: %v and %v", n, a, b)
		}
	}
}

func TestNecklaces(t *testing.T) {
	want := []int64{2, 3, 4, 6, 8, 14, 20, 36, 60, 108}
	for n := 1; n <= 10; n++ {
		if got := Necklaces(2, n).Int64(); got != want[n-1] {
			t.Errorf("N_2(%d) = %d, want %d", n, got, want[n-1])
		}
	}
	for k := 1; k <= 3; k++ {
		for n := 1; n <= 7; n++ {
			var rots [][]int
			for r := range n {
				rots = append(rots, Rotation(n, r))
			}
			if a, b := Necklaces(k, n).Int64(), BruteNecklaces(k, n, rots); a != int64(b) {
				t.Errorf("k = %d, n = %d: %d against %d", k, n, a, b)
			}
			if a, b := Bracelets(k, n).Int64(), BruteNecklaces(k, n, Closure(n, [][]int{Rotation(n, 1), Reflection(n)})); a != int64(b) {
				t.Errorf("bracelets k = %d, n = %d: %d against %d", k, n, a, b)
			}
		}
	}
	if got := Necklaces(3, 5).Int64(); got != 51 {
		t.Errorf("N_3(5) = %d", got)
	}
	if got := Bracelets(2, 6).Int64(); got != 13 {
		t.Errorf("B_2(6) = %d", got)
	}
	// Fermat: (k^p - k)/p + k necklaces with p beads.
	for _, p := range []int{2, 3, 5, 7, 11} {
		for k := 1; k <= 5; k++ {
			kp := new(big.Int).Exp(big.NewInt(int64(k)), big.NewInt(int64(p)), nil).Int64()
			if Necklaces(k, p).Int64() != (kp-int64(k))/int64(p)+int64(k) {
				t.Errorf("Fermat fails for p = %d, k = %d", p, k)
			}
		}
	}
}

func TestDihedralSize(t *testing.T) {
	for n := 3; n <= 8; n++ {
		if g := Closure(n, [][]int{Rotation(n, 1), Reflection(n)}); len(g) != 2*n {
			t.Fatalf("D_%d has %d elements", n, len(g))
		}
	}
	// The square on its corners: (p1^4 + 2 p4 + 3 p2^2 + 2 p1^2 p2) / 8.
	z := Dihedral(4)
	want := map[string]*big.Rat{
		"[0 4 0 0 0]": big.NewRat(1, 8), "[0 0 0 0 1]": big.NewRat(2, 8),
		"[0 0 2 0 0]": big.NewRat(3, 8), "[0 2 1 0 0]": big.NewRat(2, 8),
	}
	if len(z.Terms) != 4 {
		t.Fatalf("Z(D_4) = %v", z)
	}
	for _, term := range z.Terms {
		if w, ok := want[key(term.M)]; !ok || w.Cmp(term.Coef) != 0 {
			t.Errorf("term %v %v", term.M, term.Coef)
		}
	}
	inv := Inventory(z)
	for j, w := range []int64{1, 1, 2, 1, 1} {
		if inv[j].Cmp(big.NewRat(w, 1)) != 0 {
			t.Errorf("inventory of the square: y^%d has %v", j, inv[j])
		}
	}
}

func TestCube(t *testing.T) {
	faces := CubeRotations(CubeFaces())
	if len(faces) != 24 {
		t.Fatalf("%d rotations", len(faces))
	}
	zf := FromGroup(6, faces)
	if c := Colours(zf, 2); c.Cmp(big.NewRat(10, 1)) != 0 {
		t.Errorf("two colours: %v", c)
	}
	if c := Colours(zf, 3); c.Cmp(big.NewRat(57, 1)) != 0 {
		t.Errorf("three colours: %v", c)
	}
	inv := Inventory(zf)
	for j, w := range []int64{1, 1, 2, 2, 2, 1, 1} {
		if inv[j].Cmp(big.NewRat(w, 1)) != 0 {
			t.Errorf("faces: y^%d has %v", j, inv[j])
		}
	}
	// The five kinds of rotation on the faces, with their numbers.
	want := map[string]int64{
		"[0 6 0 0 0 0 0]": 1, "[0 2 0 0 1 0 0]": 6, "[0 2 2 0 0 0 0]": 3,
		"[0 0 0 2 0 0 0]": 8, "[0 0 3 0 0 0 0]": 6,
	}
	for _, term := range zf.Terms {
		if w := want[key(term.M)]; big.NewRat(w, 24).Cmp(term.Coef) != 0 {
			t.Errorf("faces: %v has %v", term.M, term.Coef)
		}
	}
	zv := FromGroup(8, CubeRotations(CubeVertices()))
	ze := FromGroup(12, CubeRotations(CubeEdges()))
	if c := Colours(zv, 2); c.Cmp(big.NewRat(23, 1)) != 0 {
		t.Errorf("vertices in two colours: %v", c)
	}
	if c := Colours(ze, 2); c.Cmp(big.NewRat(218, 1)) != 0 {
		t.Errorf("edges in two colours: %v", c)
	}
}

func TestSymmetric(t *testing.T) {
	// n Z(S_n) = sum over k of p_k Z(S_(n-k)), the exponential formula.
	for n := 1; n <= 8; n++ {
		lhs := map[string]*big.Rat{}
		for _, term := range Symmetric(n).Terms {
			lhs[key(term.M)] = new(big.Rat).Mul(term.Coef, big.NewRat(int64(n), 1))
		}
		rhs := map[string]*Term{}
		for k := 1; k <= n; k++ {
			low := Index{Terms: []Term{{M: []int{0}, Coef: big.NewRat(1, 1)}}}
			if n-k > 0 {
				low = Symmetric(n - k)
			}
			for _, term := range low.Terms {
				m := make([]int, n+1)
				copy(m, term.M)
				m[k]++
				add(rhs, m, term.Coef)
			}
		}
		if len(lhs) != len(rhs) {
			t.Fatalf("n = %d: %d against %d terms", n, len(lhs), len(rhs))
		}
		for k, v := range rhs {
			if lhs[k] == nil || lhs[k].Cmp(v.Coef) != 0 {
				t.Errorf("n = %d: term %s", n, k)
			}
		}
	}
	// The coefficients of Z(S_n) at p_k = 1 add up to 1.
	for n := 1; n <= 10; n++ {
		if c := Colours(Symmetric(n), 1); c.Cmp(big.NewRat(1, 1)) != 0 {
			t.Errorf("Z(S_%d)(1, ..., 1) = %v", n, c)
		}
	}
}

func TestGraphs(t *testing.T) {
	// OEIS A000088.
	want := []int64{1, 2, 4, 11, 34, 156, 1044, 12346, 274668, 12005168}
	for n := 1; n <= 10; n++ {
		if got := GraphCount(n).Int64(); got != want[n-1] {
			t.Errorf("g_%d = %d, want %d", n, got, want[n-1])
		}
		if got := Colours(Pairs(n), 2); got.Cmp(new(big.Rat).SetInt64(want[n-1])) != 0 {
			t.Errorf("Pairs(%d) at 2 gives %v", n, got)
		}
	}
	for n := 1; n <= 6; n++ {
		total, byEdges := BruteGraphs(n)
		if int64(total) != want[n-1] {
			t.Errorf("brute force g_%d = %d", n, total)
		}
		inv := Inventory(Pairs(n))
		for j, w := range byEdges {
			if inv[j].Cmp(big.NewRat(int64(w), 1)) != 0 {
				t.Errorf("n = %d, %d edges: %v against %d", n, j, inv[j], w)
			}
		}
	}
	_, by4 := BruteGraphs(4)
	if fmt.Sprint(by4) != "[1 1 2 3 2 1 1]" {
		t.Errorf("graphs on 4 vertices by edges: %v", by4)
	}
	// Connected graphs, OEIS A001349.
	a := []*big.Int{big.NewInt(1)}
	for n := 1; n <= 10; n++ {
		a = append(a, GraphCount(n))
	}
	c := ints64(Connected(a))
	if fmt.Sprint(c[1:]) != "[1 1 2 6 21 112 853 11117 261080 11716571]" {
		t.Errorf("connected graphs: %v", c[1:])
	}
}

func TestPairType(t *testing.T) {
	// A 4-cycle on [4] moves the 6 pairs in one 4-cycle and one 2-cycle.
	if got := fmt.Sprint(PairType([]int{0, 0, 0, 0, 1})); got != "[0 0 1 0 1 0 0]" {
		t.Errorf("PairType of a 4-cycle: %s", got)
	}
	for n := 2; n <= 7; n++ {
		for _, m := range Partitions(n) {
			s := 0
			for k, x := range PairType(m) {
				s += k * x
			}
			if s != n*(n-1)/2 {
				t.Errorf("n = %d, m = %v: the cycles cover %d pairs", n, m, s)
			}
		}
	}
}

func TestTrees(t *testing.T) {
	// OEIS A000598 (alkyl radicals) and A000602 (alkanes).
	if got := fmt.Sprint(ints64(Alkyl(10))); got != "[1 1 1 2 4 8 17 39 89 211 507]" {
		t.Errorf("alkyl radicals: %s", got)
	}
	if got := fmt.Sprint(ints64(Alkanes(10))[1:]); got != "[1 1 1 2 3 5 9 18 35 75]" {
		t.Errorf("alkanes: %s", got)
	}
}
