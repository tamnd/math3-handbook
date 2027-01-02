package chern

import (
	"math/big"
	"testing"
)

// e returns the polynomial in e_1, ..., e_k with the exponents a.
func e(c int64, a ...int) Poly {
	var m Mono
	copy(m[:], a)
	return Poly{m: c}
}

func TestElementary(t *testing.T) {
	// p_2 = y_1^2 + y_2^2 + y_3^2 = e_1^2 - 2 e_2.
	p2 := Var(0).Pow(2).Add(Var(1).Pow(2)).Add(Var(2).Pow(2))
	got, err := Elementary(p2, 3)
	if err != nil || !got.Equal(e(1, 2).Add(e(-2, 0, 1))) {
		t.Errorf("p_2: got %v, %v", got.Format("e", true), err)
	}
	if _, err := Elementary(Var(0), 2); err == nil {
		t.Errorf("y_1 is not symmetric, but no error")
	}
	// c_4(Sym^3 E) = 18 e_1^2 e_2 + 9 e_2^2 for rank 2.
	c4, _ := Elementary(Total(SymRoots(2, 3)).Part(4, false), 2)
	if !c4.Equal(e(18, 2, 1).Add(e(9, 0, 2))) {
		t.Errorf("c_4(Sym^3): got %s", c4.Format("e", true))
	}
	// c_3(Sym^2 E) = 4 e_1 e_2 for rank 2.
	c3, _ := Elementary(Total(SymRoots(2, 2)).Part(3, false), 2)
	if !c3.Equal(e(4, 1, 1)) {
		t.Errorf("c_3(Sym^2): got %s", c3.Format("e", true))
	}
	// c(End E) = 1 - e_1^2 + 4 e_2 for rank 2.
	end, _ := Elementary(Total(EndRoots(2)), 2)
	if !end.Equal(Const(1).Add(e(-1, 2)).Add(e(4, 0, 1))) {
		t.Errorf("c(End E): got %s", end.Format("e", true))
	}
	// Lambda^2 E of rank 3 has c_1 = 2 e_1.
	w, _ := Elementary(Total(WedgeRoots(3, 2)).Part(1, false), 3)
	if !w.Equal(e(2, 1)) {
		t.Errorf("c_1(Lambda^2): got %s", w.Format("e", true))
	}
	// Each polynomial comes back from its form in e_1, e_2, e_3.
	q := Linear(1, 2, 3).Mul(Linear(3, 1, 2)).Mul(Linear(2, 3, 1))
	sym := q.Add(Linear(1, 3, 2).Mul(Linear(2, 1, 3)).Mul(Linear(3, 2, 1)))
	back, err := Elementary(sym, 3)
	if err != nil || !Substitute(back, 3).Equal(sym) {
		t.Errorf("round trip failed: %v", err)
	}
}

// martin is the value of p on Gr_k(C^n) by the formula of Martin: 1/k! times
// the coefficient of (y_1 ... y_k)^(n-1) in p(e(y)) prod_(i != j)(y_i - y_j).
func martin(p Poly, k, n int) *big.Rat {
	f := Substitute(p.Part(k*(n-k), true), k)
	for i := range k {
		for j := range k {
			if i != j {
				f = f.Mul(Var(i).Add(Var(j).Scale(-1)))
			}
		}
	}
	var m Mono
	for i := range k {
		m[i] = n - 1
	}
	fact := int64(1)
	for i := 2; i <= k; i++ {
		fact *= int64(i)
	}
	return big.NewRat(f[m], fact)
}

func TestIntegralMartin(t *testing.T) {
	for _, g := range [][2]int{{1, 4}, {2, 4}, {2, 5}, {2, 6}, {3, 6}, {3, 7}, {2, 8}} {
		k, n := g[0], g[1]
		for _, m := range monomials(k, k*(n-k), true) {
			p := Poly{m: 1}
			got, err := Integral(p, k, n)
			if err != nil {
				t.Fatalf("Gr_%d(C^%d): %v", k, n, err)
			}
			if want := martin(p, k, n); got.Cmp(want) != 0 || !got.IsInt() {
				t.Errorf("Gr_%d(C^%d), %v: got %v, want %v", k, n, m, got, want)
			}
		}
	}
}

func TestCounts(t *testing.T) {
	s := func(e ...int) Poly {
		var m Mono
		copy(m[:], e)
		return Poly{m: 1}
	}
	cases := []struct {
		name  string
		roots bool
		p     Poly
		k, n  int
		want  int64
	}{
		{"lines on a cubic surface", true, Total(SymRoots(2, 3)).Part(4, false), 2, 4, 27},
		{"lines on a quintic threefold", true, Total(SymRoots(2, 5)).Part(6, false), 2, 5, 2875},
		{"lines on two quadrics in CP^4", true, Total(SymRoots(2, 2)).Part(3, false).Pow(2), 2, 5, 16},
		{"s_1^4 on Gr_2(C^4)", false, s(4), 2, 4, 2},
		{"s_1^6 on Gr_2(C^5)", false, s(6), 2, 5, 5},
		{"s_1^8 on Gr_2(C^6)", false, s(8), 2, 6, 14},
		{"s_1^9 on Gr_3(C^6)", false, s(9), 3, 6, 42},
		{"s_2^2 on Gr_2(C^4)", false, s(0, 2), 2, 4, 1},
		{"s_1^2 s_2 on Gr_2(C^4)", false, s(2, 1), 2, 4, 1},
	}
	for _, c := range cases {
		p := c.p
		if c.roots {
			// The roots y_i of gamma^* have e_i(y) = s_i.
			var err error
			if p, err = Elementary(p, c.k); err != nil {
				t.Fatalf("%s: %v", c.name, err)
			}
		}
		got, err := Integral(p, c.k, c.n)
		if err != nil || got.Cmp(big.NewRat(c.want, 1)) != 0 {
			t.Errorf("%s: got %v, %v, want %d", c.name, got, err, c.want)
		}
	}
}

func TestHypersurfaces(t *testing.T) {
	surfaces := []int64{3, 4, 9, 24, 55, 108}
	for d := 1; d <= 6; d++ {
		if got := Euler(3, []int{d}); got != surfaces[d-1] {
			t.Errorf("surface of degree %d: chi = %d, want %d", d, got, surfaces[d-1])
		}
		dd := int64(d)
		c11, _ := ChernNumber(3, []int{d}, []int{1, 1})
		if c11 != dd*(4-dd)*(4-dd) {
			t.Errorf("surface of degree %d: c_1^2 = %d", d, c11)
		}
		if got := Euler(2, []int{d}); got != dd*(3-dd) {
			t.Errorf("plane curve of degree %d: chi = %d", d, got)
		}
		for f := 1; f <= 6; f++ {
			ff := int64(f)
			if got := Euler(3, []int{d, f}); got != dd*ff*(4-dd-ff) {
				t.Errorf("curve of degrees %d, %d: chi = %d", d, f, got)
			}
		}
	}
	if got := Euler(4, []int{5}); got != -200 {
		t.Errorf("quintic threefold: chi = %d", got)
	}
	if got := Euler(5, nil); got != 6 {
		t.Errorf("CP^5: chi = %d", got)
	}
	if got := Euler(3, []int{1, 1, 1}); got != 1 {
		t.Errorf("a point: chi = %d", got)
	}
	// CP^2: (c_1^2, c_2) = (9, 3); a quadric surface is CP^1 x CP^1: (8, 4).
	c11, _ := ChernNumber(2, nil, []int{1, 1})
	c2, _ := ChernNumber(2, nil, []int{2})
	q11, _ := ChernNumber(3, []int{2}, []int{1, 1})
	q2, _ := ChernNumber(3, []int{2}, []int{2})
	if c11 != 9 || c2 != 3 || q11 != 8 || q2 != 4 {
		t.Errorf("CP^2: %d, %d; quadric: %d, %d", c11, c2, q11, q2)
	}
	if _, err := ChernNumber(3, []int{2}, []int{1}); err == nil {
		t.Errorf("a partition of 1 for a surface, but no error")
	}
}
