package fuchsian

import (
	"math/cmplx"
	"testing"
)

func apply(m [4]int, z complex128) complex128 {
	f := func(k int) complex128 { return complex(float64(m[k]), 0) }
	return (f(0)*z + f(1)) / (f(2)*z + f(3))
}

// The examples of Section 10.3: 0.3 + 0.1i goes to -3 + i by S and then to i
// by T^3, and (2 + i)/5 goes to -2 + i and then to i by T^2.
func TestReduceExamples(t *testing.T) {
	for _, c := range []struct {
		z complex128
		m [4]int
	}{
		{0.3 + 0.1i, [4]int{3, -1, 1, 0}},
		{0.4 + 0.2i, [4]int{2, -1, 1, 0}},
	} {
		w, m := Reduce(c.z)
		if cmplx.Abs(w-1i) > 1e-12 || m != c.m {
			t.Errorf("Reduce(%v) = %v, %v, want i, %v", c.z, w, m, c.m)
		}
	}
	if w := -1 / (0.3 + 0.1i); cmplx.Abs(w-(-3+1i)) > 1e-12 {
		t.Errorf("S(0.3 + 0.1i) = %v, want -3 + i", w)
	}
}

// On a grid of points the result is in F, the determinant is 1, and the
// matrix moves z to w.
func TestReduceGrid(t *testing.T) {
	for i := -40; i <= 40; i++ {
		for k := 1; k <= 40; k++ {
			z := complex(float64(i)/17, float64(k*k)/997)
			w, m := Reduce(z)
			if real(w) > 0.5+1e-9 || real(w) < -0.5-1e-9 || cmplx.Abs(w) < 1-1e-9 {
				t.Fatalf("Reduce(%v) = %v is not in F", z, w)
			}
			if m[0]*m[3]-m[1]*m[2] != 1 || cmplx.Abs(apply(m, z)-w) > 1e-6 {
				t.Fatalf("Reduce(%v) = %v with the matrix %v", z, w, m)
			}
		}
	}
}

// The table of Section 10.6.
func TestGenusTable(t *testing.T) {
	zero := []int{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 16, 18, 25}
	one := []int{11, 14, 15, 17, 19, 20, 21, 24, 27, 32, 36, 49}
	want := map[int]int{}
	for _, n := range zero {
		want[n] = 0
	}
	for _, n := range one {
		want[n] = 1
	}
	for n := 1; n <= 100; n++ {
		_, _, _, _, g := Genus(n)
		if w, ok := want[n]; ok && g != w {
			t.Errorf("genus of X_0(%d) = %d, want %d", n, g, w)
		} else if !ok && g < 2 {
			t.Errorf("genus of X_0(%d) = %d, want at least 2", n, g)
		}
	}
	mu, nu2, nu3, cusps, g := Genus(11)
	if got := [5]int{mu, nu2, nu3, cusps, g}; got != [5]int{12, 0, 0, 2, 1} {
		t.Errorf("Genus(11) = %v", got)
	}
	mu, nu2, nu3, cusps, g = Genus(37)
	if got := [5]int{mu, nu2, nu3, cusps, g}; got != [5]int{38, 2, 2, 2, 2} {
		t.Errorf("Genus(37) = %v", got)
	}
}

// The counts agree with the formulas by the factorization of n.
func TestGenusFormulas(t *testing.T) {
	for n := 1; n <= 100; n++ {
		mu, nu2, nu3, cusps := n, 1, 1, 0
		for m, p := n, 2; m > 1; p++ {
			if m%p != 0 {
				continue
			}
			for m%p == 0 {
				m /= p
			}
			mu = mu / p * (p + 1)
			roots2, roots3 := 0, 0
			for x := range p {
				if (x*x+1)%p == 0 {
					roots2++
				}
				if (x*x-x+1)%p == 0 {
					roots3++
				}
			}
			nu2, nu3 = nu2*roots2, nu3*roots3
		}
		if n%4 == 0 {
			nu2 = 0
		}
		if n%9 == 0 {
			nu3 = 0
		}
		for d := 1; d <= n; d++ {
			if n%d == 0 {
				e := gcd(d, n/d)
				for u := 1; u <= e; u++ {
					if gcd(u, e) == 1 {
						cusps++
					}
				}
			}
		}
		a, b, c, d, _ := Genus(n)
		if a != mu || b != nu2 || c != nu3 || d != cusps {
			t.Errorf("n = %d: counted %d %d %d %d, formulas %d %d %d %d", n, a, b, c, d, mu, nu2, nu3, cusps)
		}
	}
}

// X(7): the cosets of Gamma(7) are the elements of PSL(2, F_7).
func TestLevelSeven(t *testing.T) {
	norm := func(m [4]int) [4]int {
		var p, q [4]int
		for i := range m {
			p[i] = (m[i]%7 + 7) % 7
			q[i] = (7 - p[i]) % 7
		}
		for i := range p {
			if p[i] != q[i] {
				if p[i] < q[i] {
					return p
				}
				return q
			}
		}
		return p
	}
	mul := func(m, k [4]int) [4]int {
		return norm([4]int{m[0]*k[0] + m[1]*k[2], m[0]*k[1] + m[1]*k[3], m[2]*k[0] + m[3]*k[2], m[2]*k[1] + m[3]*k[3]})
	}
	group := map[[4]int]bool{}
	for i := range 7 * 7 * 7 * 7 {
		m := [4]int{i % 7, i / 7 % 7, i / 49 % 7, i / 343}
		if (m[0]*m[3]+6*m[1]*m[2])%7 == 1 {
			group[norm(m)] = true
		}
	}
	S, T := [4]int{0, -1, 1, 0}, [4]int{1, 1, 0, 1}
	ST := mul(S, T)
	nu2, nu3, cusps := 0, 0, 0
	seen := map[[4]int]bool{}
	for m := range group {
		if mul(m, S) == m {
			nu2++
		}
		if mul(m, ST) == m {
			nu3++
		}
		if !seen[m] {
			cusps++
			width := 0
			for k := m; !seen[k]; k = mul(k, T) {
				seen[k] = true
				width++
			}
			if width != 7 {
				t.Errorf("a cusp of width %d", width)
			}
		}
	}
	mu := len(group)
	if mu != 168 || nu2 != 0 || nu3 != 0 || cusps != 24 {
		t.Errorf("X(7): %d %d %d %d", mu, nu2, nu3, cusps)
	}
	if g := (12 + mu - 3*nu2 - 4*nu3 - 6*cusps) / 12; g != 3 {
		t.Errorf("genus of X(7) = %d, want 3", g)
	}
}

// The lists of the solution of exr:fuch-compute.
func TestGenusLists(t *testing.T) {
	want := map[int]int{}
	for g, list := range map[int][]int{
		2: {22, 23, 26, 28, 29, 31, 37, 50},
		3: {30, 33, 34, 35, 39, 40, 41, 43, 45, 48},
		4: {38, 44, 47},
		5: {42, 46},
	} {
		for _, n := range list {
			want[n] = g
		}
	}
	for n := 1; n <= 50; n++ {
		if _, _, _, _, g := Genus(n); g > 1 && g != want[n] || g < 2 && want[n] != 0 {
			t.Errorf("genus of X_0(%d) = %d, want %d", n, g, want[n])
		}
	}
}
