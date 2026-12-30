package cartan

import (
	"fmt"
	"math/big"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/dynkin"
	"github.com/tamnd/math3-handbook/examples/A9/rootsys"
)

// The finite list agrees with A9 after the transpose a = c^T, vertex for vertex, and so do the highest roots.
func TestFiniteAgreesWithA9(t *testing.T) {
	type pair struct {
		name string
		ours Matrix
		base []rootsys.Vec
	}
	ps := []pair{{"G_2", G2(), rootsys.SimpleG2()}, {"F_4", F4(), rootsys.SimpleF4()}}
	for n := 6; n <= 8; n++ {
		ps = append(ps, pair{fmt.Sprint("E_", n), E(n), rootsys.SimpleE(n)})
	}
	for n := 1; n <= 8; n++ {
		ps = append(ps, pair{fmt.Sprint("A_", n), A(n), rootsys.SimpleA(n)})
		if n >= 2 {
			ps = append(ps, pair{fmt.Sprint("B_", n), B(n), rootsys.SimpleB(n)})
			ps = append(ps, pair{fmt.Sprint("C_", n), C(n), rootsys.SimpleC(n)})
		}
		if n >= 4 {
			ps = append(ps, pair{fmt.Sprint("D_", n), D(n), rootsys.SimpleD(n)})
		}
	}
	for _, p := range ps {
		c := dynkin.Cartan(p.base)
		if !reflect.DeepEqual(Transpose(p.ours), Matrix(c)) {
			t.Errorf("%s: ours %v, A9 %v", p.name, p.ours, c)
		}
		if got, want := Highest(p.ours), dynkin.Highest(c); !reflect.DeepEqual(got, want) {
			t.Errorf("%s: highest root %v, A9 %v", p.name, got, want)
		}
		if TypeByPerron(p.ours) != Finite || TypeByMinors(p.ours) != Finite {
			t.Errorf("%s is not finite", p.name)
		}
	}
}

// The four matrices of Section 1.1.
func TestOpening(t *testing.T) {
	cases := []struct {
		m     Matrix
		typ   Type
		delta []int
	}{
		{Diag2(2).Join(0, 1, -1, -1), Finite, nil},
		{Diag2(2).Join(0, 1, -2, -2), Affine, []int{1, 1}},
		{Diag2(2).Join(0, 1, -4, -1), Affine, []int{2, 1}},
		{Diag2(2).Join(0, 1, -3, -3), Indefinite, nil},
	}
	for _, c := range cases {
		if got := TypeByPerron(c.m); got != c.typ {
			t.Errorf("%v: type %v, want %v", c.m, got, c.typ)
		}
		if c.delta != nil {
			if d, _ := Kernel(c.m); !reflect.DeepEqual(d, c.delta) {
				t.Errorf("%v: delta %v, want %v", c.m, d, c.delta)
			}
		}
	}
}

// All connected 3 by 3 generalized Cartan matrices with entries >= -4, sorted by type in two ways.
func TestSizeThreeTwoWays(t *testing.T) {
	count := map[Type]int{}
	var byType [3][]Matrix
	sym, all := 0, 0
	All(3, -4, func(a Matrix) {
		if !Connected(a) {
			return
		}
		all++
		p, m := TypeByPerron(a), TypeByMinors(a)
		if p != m {
			t.Errorf("%v: %v by the Perron root, %v by the minors", a, p, m)
		}
		if TypeByPerron(Transpose(a)) != p {
			t.Errorf("%v: the transpose has another type", a)
		}
		if _, ok := Symmetrize(a); ok {
			sym++
		}
		count[p]++
		byType[p] = append(byType[p], a)
	})
	t.Logf("connected: %d matrices, %d symmetrizable; finite %d, affine %d, indefinite %d", all, sym,
		count[Finite], count[Affine], count[Indefinite])
	t.Logf("classes: finite %d, affine %d", len(Classes(byType[Finite])), len(Classes(byType[Affine])))
	if all != 4864 || count[Finite] != 15 || count[Affine] != 25 {
		t.Errorf("counts changed: %d %v", all, count)
	}
}

// extend calls visit on each connected matrix of size m+1 that has base as its principal submatrix on the first m
// vertices, has all proper principal minors positive on {0, ..., j, m} for j < m-1, and has a_{mj} a_{jm} <= 4.
func extend(base Matrix, visit func(Matrix)) {
	m := len(base)
	opts := [][2]int{{0, 0}, {-1, -1}, {-1, -2}, {-2, -1}, {-1, -3}, {-3, -1}, {-1, -4}, {-4, -1}, {-2, -2}}
	a := Diag2(m + 1)
	for i := range base {
		copy(a[i], base[i])
	}
	var rec func(j int)
	rec = func(j int) {
		if j == m {
			if Connected(a) {
				c := Diag2(m + 1)
				for i := range a {
					copy(c[i], a[i])
				}
				visit(c)
			}
			return
		}
		for _, o := range opts {
			a.Join(m, j, o[0], o[1])
			if j < m-1 {
				idx := make([]int, 0, j+2)
				for k := 0; k <= j; k++ {
					idx = append(idx, k)
				}
				if !MinorsPositive(Sub(a, append(idx, m))) {
					continue
				}
			}
			rec(j + 1)
		}
		a.Join(m, j, 0, 0)
	}
	rec(0)
}

// The classification up to size 9. A connected matrix of finite or affine type of size m+1 keeps a connected
// principal submatrix of size m when a leaf of a spanning tree goes, and that submatrix is finite. So every such
// matrix is an extension of a connected finite matrix of size m, and every principal submatrix on two vertices
// is finite or affine, so a_ij a_ji <= 4. The search below finds them all and compares them with the lists.
func TestClassification(t *testing.T) {
	bases := []Matrix{Diag2(1)}
	for m := 1; m <= 8; m++ {
		var fin, aff []Matrix
		for _, b := range bases {
			extend(b, func(a Matrix) {
				switch TypeByPerron(a) {
				case Finite:
					fin = append(fin, a)
				case Affine:
					aff = append(aff, a)
				}
			})
		}
		fin, aff = Classes(fin), Classes(aff)
		compare := func(kind string, found []Matrix, list []Named) {
			if len(found) != len(list) {
				t.Errorf("size %d, %s: found %d classes, the list has %d", m+1, kind, len(found), len(list))
			}
			for _, f := range found {
				k := 0
				for _, l := range list {
					if Isomorphic(f, l.M) {
						k++
					}
				}
				if k != 1 {
					t.Errorf("size %d, %s: %v matches %d entries of the list", m+1, kind, f, k)
				}
			}
		}
		if m+1 <= 8 {
			compare("finite", fin, FiniteList(m+1))
		}
		compare("affine", aff, AffineList(m+1))
		for _, l := range AffineList(m + 1) {
			if TypeByPerron(l.M) != Affine || TypeByMinors(l.M) != Affine {
				t.Errorf("%s is not affine", l.Name)
			}
		}
		t.Logf("size %d: %d finite, %d affine", m+1, len(fin), len(aff))
		bases = fin
	}
}

// The marks, the comarks, h and h^vee of the affine list, against the formulas of Section 1.7.
func TestMarks(t *testing.T) {
	want := map[string][2]int{
		"E_6^(1)": {12, 12}, "E_7^(1)": {18, 18}, "E_8^(1)": {30, 30}, "F_4^(1)": {12, 9},
		"G_2^(1)": {6, 4}, "E_6^(2)": {9, 12}, "D_4^(3)": {4, 6},
	}
	for l := 1; l <= 8; l++ {
		want[fmt.Sprintf("A_%d^(1)", l)] = [2]int{l + 1, l + 1}
		want[fmt.Sprintf("B_%d^(1)", l)] = [2]int{2 * l, 2*l - 1}
		want[fmt.Sprintf("C_%d^(1)", l)] = [2]int{2 * l, l + 1}
		want[fmt.Sprintf("D_%d^(1)", l)] = [2]int{2*l - 2, 2*l - 2}
		want[fmt.Sprintf("A_%d^(2)", 2*l)] = [2]int{2*l + 1, 2*l + 1}
		want[fmt.Sprintf("A_%d^(2)", 2*l-1)] = [2]int{2*l - 1, 2 * l}
		want[fmt.Sprintf("D_%d^(2)", l+1)] = [2]int{l + 1, 2 * l}
	}
	for n := 2; n <= 9; n++ {
		for _, x := range AffineList(n) {
			a, c := Marks(x.M)
			h, hv := Sum(a), Sum(c)
			if w := want[x.Name]; w != [2]int{h, hv} {
				t.Errorf("%s: h = %d, h^vee = %d, want %v", x.Name, h, hv, w)
			}
			a0 := 1
			if x.Name == fmt.Sprintf("A_%d^(2)", 2*(n-1)) {
				a0 = 2
			}
			if a[0] != a0 || c[0] != 1 {
				t.Errorf("%s: a_0 = %d, a_0^vee = %d", x.Name, a[0], c[0])
			}
			if n <= 5 || x.Name[0] == 'E' {
				t.Logf("%-8s marks %v comarks %v h %d h^vee %d", x.Name, a, c, h, hv)
			}
		}
	}
	// For X^(1), the marks after a_0 = 1 are the coefficients of the highest root of X.
	for _, f := range []Named{{"E_8", E(8)}, {"F_4", F4()}, {"G_2", G2()}, {"B_4", B(4)}, {"C_4", C(4)}} {
		a, _ := Marks(Untwisted(f.M))
		if !reflect.DeepEqual(a[1:], Highest(f.M)) || a[0] != 1 {
			t.Errorf("%s: marks %v, highest root %v", f.Name, a, Highest(f.M))
		}
	}
}

// The transposes: B_l <-> C_l, F_4 and G_2 go to themselves after a renumbering, and the affine pairs of Kac.
func TestTransposes(t *testing.T) {
	iso := func(name string, a, b Matrix, want bool) {
		if Isomorphic(a, b) != want {
			t.Errorf("%s: isomorphic is not %v", name, want)
		}
	}
	for l := 3; l <= 8; l++ {
		iso(fmt.Sprint("B^T = C, l = ", l), Transpose(B(l)), C(l), true)
		iso(fmt.Sprint("B != C, l = ", l), B(l), C(l), false)
		iso(fmt.Sprint("B^(1)T = A_odd^(2), l = ", l), Transpose(Untwisted(B(l))), TwistedAOdd(l), true)
	}
	for l := 2; l <= 8; l++ {
		iso(fmt.Sprint("C^(1)T = D^(2), l = ", l), Transpose(Untwisted(C(l))), TwistedD(l), true)
	}
	for l := 1; l <= 8; l++ {
		iso(fmt.Sprint("A_even^(2) self-dual, l = ", l), Transpose(TwistedAEven(l)), TwistedAEven(l), true)
	}
	iso("F_4^T", Transpose(F4()), F4(), true)
	iso("G_2^T", Transpose(G2()), G2(), true)
	iso("F_4 numbered the same", Transpose(F4()), Sub(F4(), []int{3, 2, 1, 0}), true)
	if !reflect.DeepEqual(Transpose(F4()), Sub(F4(), []int{3, 2, 1, 0})) {
		t.Error("F_4^T is not F_4 read backwards")
	}
	if !reflect.DeepEqual(Transpose(G2()), Sub(G2(), []int{1, 0})) {
		t.Error("G_2^T is not G_2 with the vertices swapped")
	}
	iso("F_4^(1)T = E_6^(2)", Transpose(Untwisted(F4())), TwistedE6(), true)
	iso("G_2^(1)T = D_4^(3)", Transpose(Untwisted(G2())), TwistedD4(), true)
}

// det E_n = 9 - n for n = 3, ..., 12.
func TestDetE(t *testing.T) {
	for n := 3; n <= 12; n++ {
		if d := Det(E(n)); d.Cmp(big.NewInt(int64(9-n))) != 0 {
			t.Errorf("det E_%d = %v, want %d", n, d, 9-n)
		}
	}
}

// E_10 is hyperbolic with det -1; E_11 is not hyperbolic; E_9 is E_8^(1).
func TestE10(t *testing.T) {
	if !Hyperbolic(E(10)) {
		t.Error("E_10 is not hyperbolic")
	}
	if Hyperbolic(E(11)) {
		t.Error("E_11 is hyperbolic")
	}
	if !Isomorphic(E(9), Untwisted(E(8))) {
		t.Error("E_9 is not E_8^(1)")
	}
	// The components left when one vertex of E_10 goes.
	for i := range 10 {
		var rest []int
		for j := range 10 {
			if j != i {
				rest = append(rest, j)
			}
		}
		b := Sub(E(10), rest)
		var s []string
		for _, c := range Components(b) {
			s = append(s, fmt.Sprintf("%d:%v", len(c), TypeByPerron(Sub(b, c))))
		}
		t.Logf("E_10 without vertex %d: %v", i+1, s)
	}
}

// Symmetrizable or not: a tree always, a cycle by the products around it.
func TestSymmetrize(t *testing.T) {
	cyc := Diag2(3).Join(0, 1, -2, -1).Join(1, 2, -1, -1).Join(2, 0, -1, -1)
	if _, ok := Symmetrize(cyc); ok {
		t.Error("the 3-cycle with one double edge is symmetrizable")
	}
	if TypeByPerron(cyc) != Indefinite {
		t.Error("the 3-cycle with one double edge is not indefinite")
	}
	d, ok := Symmetrize(G2())
	if !ok || d[0].Cmp(big.NewRat(1, 1)) != 0 || d[1].Cmp(big.NewRat(1, 3)) != 0 {
		t.Errorf("G_2: d = %v", d)
	}
	All(4, -3, func(a Matrix) {
		edges := 0
		for i := range a {
			for j := i + 1; j < len(a); j++ {
				if a[i][j] != 0 {
					edges++
				}
			}
		}
		if edges == 3 && Connected(a) {
			if _, ok := Symmetrize(a); !ok {
				t.Errorf("the tree %v is not symmetrizable", a)
			}
		}
	})
}

// The hyperbolic matrices of size 3. Carbone and others number the hyperbolic diagrams of rank 3 from 1 to 123,
// the compact ones from 1 to 31, up to a renumbering of the vertices, with a diagram and its transpose counted
// apart when they differ. A hyperbolic matrix of size 3 has a_ij a_ji <= 4 on each edge, so entries >= -4 suffice.
func TestHyperbolicThree(t *testing.T) {
	var hyp []Matrix
	All(3, -4, func(a Matrix) {
		if Hyperbolic(a) {
			hyp = append(hyp, a)
		}
	})
	cl := Classes(hyp)
	sym, compact := 0, 0
	for _, a := range cl {
		if _, ok := Symmetrize(a); ok {
			sym++
		}
		c := true
		for i := range 3 {
			var rest []int
			for j := range 3 {
				if j != i {
					rest = append(rest, j)
				}
			}
			b := Sub(a, rest)
			for _, comp := range Components(b) {
				if TypeByPerron(Sub(b, comp)) != Finite {
					c = false
				}
			}
		}
		if c {
			compact++
		}
	}
	t.Logf("size 3: %d hyperbolic matrices, %d classes, %d symmetrizable, %d compact", len(hyp), len(cl), sym, compact)
	if len(cl) != 123 || compact != 31 {
		t.Errorf("found %d classes, %d compact; Carbone and others list 123, of which 31 compact", len(cl), compact)
	}
	if sym != 44 {
		t.Errorf("found %d symmetrizable classes, want 44", sym)
	}
}
