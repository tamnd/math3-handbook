package series

import (
	"math/big"
	"reflect"
	"testing"
)

// The numbers of A9, Chapter 3.

func TestDerivedSeriesBorel(t *testing.T) {
	want := map[int][]int{
		2: {3, 1, 0},          // Section 3.3: b_2 is solvable
		3: {6, 3, 1, 0},       // Section 3.1 and exr:nsol-derived-b3
		4: {10, 6, 3, 0},      // fig:nsol-series-table
		5: {15, 10, 6, 1, 0},  // fig:nsol-series-table
		6: {21, 15, 10, 3, 0}, // fig:nsol-series-table
	}
	for n, w := range want {
		if got := DerivedSeries(Borel(n)); !reflect.DeepEqual(got, w) {
			t.Errorf("derived series of b_%d: got %v, want %v", n, got, w)
		}
	}
}

func TestLowerCentralStrictUpper(t *testing.T) {
	want := map[int][]int{
		3: {3, 1, 0},
		4: {6, 3, 1, 0}, // Section 3.1 and exr:nsol-lower-central-n4
		5: {10, 6, 3, 1, 0},
		6: {15, 10, 6, 3, 1, 0},
	}
	for n, w := range want {
		if got := LowerCentralSeries(StrictUpper(n)); !reflect.DeepEqual(got, w) {
			t.Errorf("lower central series of n_%d: got %v, want %v", n, got, w)
		}
	}
}

func TestOtherSeries(t *testing.T) {
	// fig:nsol-series-table: the derived series of n_n and the lower central series of b_n.
	derN := map[int][]int{3: {3, 1, 0}, 4: {6, 3, 0}, 5: {10, 6, 1, 0}, 6: {15, 10, 3, 0}}
	lowB := map[int][]int{3: {6, 3, 3}, 4: {10, 6, 6}, 5: {15, 10, 10}, 6: {21, 15, 15}}
	for n := 3; n <= 6; n++ {
		if got := DerivedSeries(StrictUpper(n)); !reflect.DeepEqual(got, derN[n]) {
			t.Errorf("derived series of n_%d: got %v", n, got)
		}
		if got := LowerCentralSeries(Borel(n)); !reflect.DeepEqual(got, lowB[n]) {
			t.Errorf("lower central series of b_%d: got %v", n, got)
		}
	}
	// b_2 is solvable and not nilpotent: its lower central series stops at the line of E_12.
	if got := LowerCentralSeries(Borel(2)); !reflect.DeepEqual(got, []int{3, 1, 1}) {
		t.Errorf("lower central series of b_2: got %v", got)
	}
}

func TestSL2(t *testing.T) {
	s := SL2()
	e, h, f := s[0], s[1], s[2]
	two := big.NewRat(2, 1)
	if !Bracket(h, e).Add(e.Scale(big.NewRat(-2, 1))).IsZero() || !Bracket(h, f).Add(f.Scale(two)).IsZero() ||
		!Bracket(e, f).Add(h.Scale(big.NewRat(-1, 1))).IsZero() {
		t.Errorf("bracket table of sl_2")
	}
	if got := DerivedSeries(s); !reflect.DeepEqual(got, []int{3, 3}) {
		t.Errorf("derived series of sl_2: got %v, want the constant dimension 3", got)
	}
	// Section 3.6: e, f and h + e - f are nilpotent and span sl_2.
	g := h.Add(e).Add(f.Scale(big.NewRat(-1, 1)))
	for _, x := range []Mat{e, f, g} {
		if !x.Mul(x).IsZero() {
			t.Errorf("%v is not nilpotent", x)
		}
	}
	if len(Basis([]Mat{e, f, g})) != 3 {
		t.Errorf("e, f, h + e - f do not span sl_2")
	}
	if _, _, err := CommonEigenvector(s); err != ErrNotSolvable {
		t.Errorf("sl_2: got error %v, want ErrNotSolvable", err)
	}
}

func TestAdOfNilpotent(t *testing.T) {
	// Section 3.3: for x = E_12 in gl_2, (ad x)^2 is not 0 and (ad x)^3 = 0.
	// exr:nsol-ad-of-nilpotent: for x = E_12 + E_23 in gl_3, (ad x)^4 is not 0 and (ad x)^5 = 0.
	cases := []struct {
		n     int
		x     Mat
		least int
	}{
		{2, Unit(2, 1, 2), 3},
		{3, Unit(3, 1, 2).Add(Unit(3, 2, 3)), 5},
	}
	for _, c := range cases {
		var gl []Mat
		for i := 1; i <= c.n; i++ {
			for j := 1; j <= c.n; j++ {
				gl = append(gl, Unit(c.n, i, j))
			}
		}
		least := 0
		for k := 1; k <= 2*c.n; k++ {
			allZero := true
			for _, y := range gl {
				z := y
				for i := 0; i < k; i++ {
					z = Bracket(c.x, z)
				}
				if !z.IsZero() {
					allZero = false
				}
			}
			if allZero {
				least = k
				break
			}
		}
		if least != c.least {
			t.Errorf("gl_%d: least k with (ad x)^k = 0 is %d, want %d", c.n, least, c.least)
		}
	}
}

// threeDim returns matrix forms of the Lie algebras of dimension 3 in prop:nsol-dim-three.
func threeDim() map[string][]Mat {
	mu := big.NewRat(3, 1) // one member of the family L_mu
	return map[string][]Mat{
		"abelian":    {Unit(3, 1, 1), Unit(3, 2, 2), Unit(3, 3, 3)},
		"heisenberg": StrictUpper(3),
		"r2+line":    {Unit(3, 1, 1), Unit(3, 1, 2), Unit(3, 3, 3)},
		"L_mu":       {Unit(3, 1, 1).Add(Unit(3, 2, 2).Scale(mu)), Unit(3, 1, 3), Unit(3, 2, 3)},
		"jordan":     {Unit(3, 1, 1).Add(Unit(3, 2, 2)).Add(Unit(3, 1, 2)), Unit(3, 1, 3), Unit(3, 2, 3)},
		"sl2":        SL2(),
	}
}

func TestDimThree(t *testing.T) {
	type data struct {
		derived, lower []int
		center         int
	}
	want := map[string]data{
		"abelian":    {[]int{3, 0}, []int{3, 0}, 3},
		"heisenberg": {[]int{3, 1, 0}, []int{3, 1, 0}, 1},
		"r2+line":    {[]int{3, 1, 0}, []int{3, 1, 1}, 1},
		"L_mu":       {[]int{3, 2, 0}, []int{3, 2, 2}, 0},
		"jordan":     {[]int{3, 2, 0}, []int{3, 2, 2}, 0},
		"sl2":        {[]int{3, 3}, []int{3, 3}, 0},
	}
	for name, l := range threeDim() {
		w := want[name]
		if got := DerivedSeries(l); !reflect.DeepEqual(got, w.derived) {
			t.Errorf("%s: derived series %v, want %v", name, got, w.derived)
		}
		if got := LowerCentralSeries(l); !reflect.DeepEqual(got, w.lower) {
			t.Errorf("%s: lower central series %v, want %v", name, got, w.lower)
		}
		if got := len(Center(l)); got != w.center {
			t.Errorf("%s: center of dimension %d, want %d", name, got, w.center)
		}
	}
	// The center of gl_2 is the line of scalars (Section 3.8).
	var gl2 []Mat
	for i := 1; i <= 2; i++ {
		for j := 1; j <= 2; j++ {
			gl2 = append(gl2, Unit(2, i, j))
		}
	}
	if z := Center(gl2); len(z) != 1 || z[0][0][1].Sign() != 0 || z[0][0][0].Cmp(z[0][1][1]) != 0 {
		t.Errorf("center of gl_2: got %v", z)
	}
}

func isCommonEigenvector(ls []Mat, v Vec, lam []*big.Rat) bool {
	nonzero := false
	for _, a := range v {
		if a.Sign() != 0 {
			nonzero = true
		}
	}
	if !nonzero {
		return false
	}
	for k, x := range ls {
		xv := x.Apply(v)
		for i := range v {
			if xv[i].Cmp(new(big.Rat).Mul(lam[k], v[i])) != 0 {
				return false
			}
		}
	}
	return true
}

func TestCommonEigenvector(t *testing.T) {
	// b_n on Q^n: the only common eigenvectors are the multiples of e_1, with lambda(E_ij) = 1 for i = j = 1.
	for n := 2; n <= 4; n++ {
		b := Borel(n)
		v, lam, err := CommonEigenvector(b)
		if err != nil || !isCommonEigenvector(b, v, lam) {
			t.Fatalf("b_%d: %v %v %v", n, v, lam, err)
		}
		for i := 1; i < n; i++ {
			if v[i].Sign() != 0 {
				t.Errorf("b_%d: common eigenvector %v is not a multiple of e_1", n, v)
			}
		}
	}
	// The algebra with [x, y] = y acting on itself by ad (Section 3.5): the common eigenvector is y,
	// with lambda(x) = 1 and lambda(y) = 0.
	r2 := []Mat{Unit(2, 1, 1), Unit(2, 1, 2)} // x = E_11, y = E_12, and [x, y] = y
	ad := Ad(r2)
	v, lam, err := CommonEigenvector(ad)
	if err != nil || !isCommonEigenvector(ad, v, lam) || v[0].Sign() != 0 ||
		lam[0].Cmp(big.NewRat(1, 1)) != 0 || lam[1].Sign() != 0 {
		t.Errorf("ad of r_2: %v %v %v", v, lam, err)
	}
	// ad b_3 acting on b_3, a solvable algebra of 6 by 6 matrices.
	ad3 := Ad(Borel(3))
	if v, lam, err := CommonEigenvector(ad3); err != nil || !isCommonEigenvector(ad3, v, lam) {
		t.Errorf("ad b_3: %v %v %v", v, lam, err)
	}
	// Every algebra of dimension 3 but sl_2 in its matrix form.
	for name, l := range threeDim() {
		if name == "sl2" {
			continue
		}
		if v, lam, err := CommonEigenvector(l); err != nil || !isCommonEigenvector(l, v, lam) {
			t.Errorf("%s: %v %v %v", name, v, lam, err)
		}
	}
	// The rotations of the plane: an abelian algebra with no rational (and no real) eigenvector.
	rot := []Mat{FromInts([][]int64{{0, -1}, {1, 0}})}
	if _, _, err := CommonEigenvector(rot); err != ErrNoRationalEigenvalue {
		t.Errorf("rotations: got error %v, want ErrNoRationalEigenvalue", err)
	}
}

func TestCharP(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		x, y := ShiftAndDiag(p)
		if !EqualMod(BracketMod(y, x, p), x) {
			t.Errorf("p = %d: [y, x] is not x", p)
		}
		if got := CommonEigenvectorsMod([]ModMat{x, y}, p); len(got) != 0 {
			t.Errorf("p = %d: common eigenvectors %v", p, got)
		}
		// y alone has the p lines through e_0, ..., e_(p-1), and x alone the line through e_0 + ... + e_(p-1).
		if got := CommonEigenvectorsMod([]ModMat{y}, p); len(got) != p {
			t.Errorf("p = %d: y has %d eigenlines, want %d", p, len(got), p)
		}
		if got := CommonEigenvectorsMod([]ModMat{x}, p); len(got) != 1 {
			t.Errorf("p = %d: x has eigenlines %v, want one", p, got)
		}
	}
	// Over Q the same matrices for p = 3 do not satisfy [y, x] = x: the corner entry is -2, not 1.
	xq := FromInts([][]int64{{0, 0, 1}, {1, 0, 0}, {0, 1, 0}})
	yq := FromInts([][]int64{{0, 0, 0}, {0, 1, 0}, {0, 0, 2}})
	b := Bracket(yq, xq)
	if b[0][2].Cmp(big.NewRat(-2, 1)) != 0 || b[1][0].Cmp(big.NewRat(1, 1)) != 0 {
		t.Errorf("[y, x] over Q: got %v", b)
	}
}
