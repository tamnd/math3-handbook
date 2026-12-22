package gf

import (
	"math/rand/v2"
	"reflect"
	"slices"
	"testing"
)

var (
	aes = []int{1, 1, 0, 1, 1, 0, 0, 0, 1} // x^8 + x^4 + x^3 + x + 1
	qr  = []int{1, 0, 1, 1, 1, 0, 0, 0, 1} // x^8 + x^4 + x^3 + x^2 + 1
)

func field(t testing.TB, p int, mod ...int) *Field {
	t.Helper()
	f, err := New(p, mod)
	if err != nil {
		t.Fatal(err)
	}
	return f
}

// The table of A5, Section 5.3: the powers of alpha in F_2[x]/(x^4 + x + 1).
func TestTableOfA5(t *testing.T) {
	f := field(t, 2, 1, 1, 0, 0, 1)
	want := []int{1, 2, 4, 8, 3, 6, 12, 11, 5, 10, 7, 14, 15, 13, 9}
	for k, a := range want {
		if f.Exp(k) != a || f.Log(a) != k {
			t.Errorf("alpha^%d = %d, want %d", k, f.Exp(k), a)
		}
	}
	if f.Mul(5, 10) != 4 { // (alpha^2 + 1)(alpha^3 + alpha) = alpha^2
		t.Error("the product of the text of A5")
	}
	// A5, Section 5.1: in F_9 = F_3[i] the element 1 + i is a generator
	g := field(t, 3, 1, 0, 1)
	if g.Order(4) != 8 || g.Mul(3, 3) != 2 || g.Pow(4, 2) != 6 {
		t.Error("F_9 disagrees with A5")
	}
}

func TestBytes(t *testing.T) {
	f, g := field(t, 2, aes...), field(t, 2, qr...)
	if f.Mul(0x57, 0x83) != 0xC1 || f.Inv(0x53) != 0xCA || g.Mul(0x57, 0x83) != 0x31 {
		t.Errorf("products %#x %#x, inverse %#x", f.Mul(0x57, 0x83), g.Mul(0x57, 0x83), f.Inv(0x53))
	}
	if f.Order(2) != 51 || f.Order(3) != 255 || f.Generator() != 3 || g.Order(2) != 255 {
		t.Error("the orders of x and x + 1")
	}
	f2 := Prime(2)
	if f2.OrderOfX(aes) != 51 || f2.OrderOfX(qr) != 255 || f2.Primitive(aes) || !f2.Primitive(qr) ||
		!f2.Irreducible(aes) {
		t.Error("the polynomials of AES and of QR codes")
	}
}

func TestFieldAxioms(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9, 16, 25, 27} {
		f := Of(q)
		for a := range q {
			if f.Add(a, f.Neg(a)) != 0 || f.Mul(a, 1) != a || f.Pow(a, q) != a {
				t.Fatalf("q = %d, a = %d", q, a)
			}
			if a != 0 && f.Mul(a, f.Inv(a)) != 1 {
				t.Fatalf("q = %d: inverse of %d", q, a)
			}
			for b := range q {
				if f.Mul(a, b) != f.slowMul(a, b) || f.Sub(f.Add(a, b), b) != a {
					t.Fatalf("q = %d: %d and %d", q, a, b)
				}
				for c := range q {
					if f.Mul(a, f.Add(b, c)) != f.Add(f.Mul(a, b), f.Mul(a, c)) ||
						f.Add(a, f.Add(b, c)) != f.Add(f.Add(a, b), c) {
						t.Fatalf("q = %d: %d %d %d", q, a, b, c)
					}
				}
			}
		}
	}
	for _, q := range []int{256, 243, 1024, 65536, 59049, 65521} {
		if f := Of(q); f.Q != q || f.Order(f.Generator()) != q-1 {
			t.Errorf("q = %d", q)
		}
	}
}

func TestNewRejects(t *testing.T) {
	for _, c := range []struct {
		p   int
		mod []int
	}{{4, []int{0, 1}}, {1, []int{0, 1}}, {0, []int{0, 1}}, {2, []int{1, 0, 1}}, {2, []int{1, 1, 0}}, {3, []int{1, 5, 1}},
		{2, []int{1}}, {2, nil}, {65537, []int{0, 1}}, {2, append(make([]int, 17), 1)}, {2, []int{0, 1, 1}}} {
		if _, err := New(c.p, c.mod); err == nil {
			t.Errorf("New(%d, %v) gave no error", c.p, c.mod)
		}
	}
}

func TestZech(t *testing.T) {
	// F_8 = F_2[x]/(x^3 + x + 1)
	f := field(t, 2, 1, 1, 0, 1)
	want := []int{-1, 3, 6, 1, 5, 4, 2}
	for i, w := range want {
		if z, ok := f.Zech(i); z != w || ok != (i != 0) {
			t.Errorf("Z(%d) = %d, %v", i, z, ok)
		}
	}
	for _, q := range []int{2, 3, 4, 5, 9, 16, 27, 49} {
		f := Of(q)
		hole := 0
		if q%2 == 1 {
			hole = (q - 1) / 2
		}
		for i := range q - 1 {
			z, ok := f.Zech(i)
			if ok != (i != hole) || ok && f.Exp(z) != f.Add(1, f.Exp(i)) {
				t.Errorf("q = %d, i = %d", q, i)
			}
		}
	}
}

// TestZechClasses checks the three rules of exr:ffc-zech-large and counts the classes that they make of the residues
// i != 0 modulo q-1.
func TestZechClasses(t *testing.T) {
	for q, want := range map[int]int{8: 1, 32: 1, 64: 4, 256: 8, 2048: 31} {
		f, n := Of(q), q-1
		z := func(i int) int {
			v, ok := f.Zech(i % n)
			if !ok {
				t.Fatalf("q = %d: Z(%d) is undefined", q, i)
			}
			return v
		}
		seen := make([]bool, n)
		classes := 0
		for s := 1; s < n; s++ {
			if z(z(s)) != s || z(2*s) != 2*z(s)%n || z(n-s) != (z(s)+n-s)%n {
				t.Fatalf("q = %d: a rule fails at %d", q, s)
			}
			if seen[s] {
				continue
			}
			classes++
			seen[s] = true
			for todo := []int{s}; len(todo) > 0; {
				i := todo[0]
				todo = todo[1:]
				for _, j := range []int{z(i), 2 * i % n, n - i} {
					if !seen[j] {
						seen[j] = true
						todo = append(todo, j)
					}
				}
			}
		}
		if classes != want {
			t.Errorf("q = %d: %d classes, want %d", q, classes, want)
		}
	}
}

// monic calls visit for each monic polynomial of degree m over the prime field with p elements.
func monic(p, m int, visit func(Poly)) {
	n := 1
	for range m {
		n *= p
	}
	for a := range n {
		visit(append(digits(a, p, m), 1))
	}
}

func phi(n int) int {
	r := n
	for _, l := range PrimeFactors(n) {
		r -= r / l
	}
	return r
}

func TestPrimitiveCounts(t *testing.T) {
	irreducible := []int{2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335}
	primitive := []int{1, 1, 2, 2, 6, 6, 18, 16, 48, 60, 176, 144}
	f := Prime(2)
	for m := 1; m <= 12; m++ {
		irr, prim := 0, 0
		monic(2, m, func(a Poly) {
			i, p := f.Irreducible(a), f.Primitive(a)
			if p && !i {
				t.Fatalf("%v is primitive and not irreducible", a)
			}
			if i {
				irr++
			}
			if p {
				prim++
			}
		})
		if irr != irreducible[m-1] || prim != primitive[m-1] || prim != phi(1<<m-1)/m {
			t.Errorf("degree %d: %d irreducible, %d primitive", m, irr, prim)
		}
	}
	for _, c := range []struct{ p, m, n int }{{3, 1, 1}, {3, 2, 2}, {3, 3, 4}, {3, 4, 8}, {5, 1, 2}, {5, 2, 4}, {7, 2, 8}} {
		n := 0
		monic(c.p, c.m, func(a Poly) {
			if Prime(c.p).Primitive(a) {
				n++
			}
		})
		if n != c.n {
			t.Errorf("p = %d, degree %d: %d primitive", c.p, c.m, n)
		}
	}
}

// The test for primitive polynomials agrees with the order of x for every monic polynomial with a(0) != 0.
func TestPrimitiveAgainstOrder(t *testing.T) {
	for _, p := range []int{2, 3, 5} {
		f := Prime(p)
		n := p
		for m := 1; m <= 4; m, n = m+1, n*p {
			monic(p, m, func(a Poly) {
				if a[0] != 0 && f.Primitive(a) != (f.OrderOfX(a) == n-1) {
					t.Errorf("p = %d, %v", p, a)
				}
			})
		}
	}
	// a field that is not prime: the quadratics over F_4
	f := Of(4)
	n := 0
	for a := range 4 {
		for b := range 4 {
			if g := (Poly{a, b, 1}); f.Primitive(g) {
				n++
				if f.OrderOfX(g) != 15 {
					t.Errorf("%v", g)
				}
			}
		}
	}
	if n != phi(15)/2 {
		t.Errorf("%d primitive quadratics over F_4", n)
	}
}

func TestDegreeEight(t *testing.T) {
	f := Prime(2)
	orders := map[int]int{}
	monic(2, 8, func(a Poly) {
		if f.Irreducible(a) {
			orders[f.OrderOfX(a)]++
		}
	})
	if want := map[int]int{255: 16, 85: 8, 51: 4, 17: 2}; !reflect.DeepEqual(orders, want) {
		t.Errorf("got %v", orders)
	}
}

func TestCosets(t *testing.T) {
	sizes := func(q, n int) (s []int) {
		for _, c := range Cosets(q, n) {
			s = append(s, len(c))
		}
		return s
	}
	if !slices.Equal(sizes(2, 23), []int{1, 11, 11}) || !slices.Equal(sizes(3, 11), []int{1, 5, 5}) ||
		!slices.Equal(sizes(2, 7), []int{1, 3, 3}) || !slices.Equal(sizes(5, 1), []int{1}) {
		t.Error("sizes of cosets")
	}
	if want := [][]int{{0}, {1, 2, 4, 8, 7, 5}, {3, 6}}; !reflect.DeepEqual(Cosets(2, 9), want) {
		t.Errorf("cosets modulo 9: %v", Cosets(2, 9))
	}
	if want := [][]int{{0}, {1, 2, 4, 8}, {3, 6, 12, 9}, {5, 10}, {7, 14, 13, 11}}; !reflect.DeepEqual(Cosets(2, 15), want) {
		t.Errorf("cosets modulo 15: %v", Cosets(2, 15))
	}
	if OrderMod(2, 23) != 11 || OrderMod(3, 11) != 5 || OrderMod(2, 1) != 1 || OrderMod(4, 3) != 1 {
		t.Error("orders modulo n")
	}
}

// The product of the minimal polynomials over all cosets is x^n - 1.
func TestFactorsOfXn(t *testing.T) {
	try := func(q, n int) {
		m := OrderMod(q, n)
		size := 1
		for range m {
			if size *= q; size > MaxOrder {
				return
			}
		}
		f := Of(size)
		alpha, prod := f.Root(n), Poly{1}
		for _, c := range Cosets(q, n) {
			g := f.MinPoly(f.Pow(alpha, c[0]), q)
			if g.Deg() != len(c) {
				t.Errorf("q = %d, n = %d: degree %d for %v", q, n, g.Deg(), c)
			}
			for _, a := range g {
				if !f.InSubfield(a, q) {
					t.Errorf("q = %d, n = %d: a coefficient outside F_q", q, n)
				}
			}
			prod = f.PolyMul(prod, g)
		}
		want := make(Poly, n+1)
		want[0], want[n] = f.Neg(1), 1
		if !slices.Equal(prod, want) {
			t.Errorf("q = %d, n = %d: product %v", q, n, prod)
		}
	}
	for n := 1; n <= 63; n++ {
		if n%2 == 1 {
			try(2, n)
			try(4, n)
		}
		if n%3 != 0 {
			try(3, n)
		}
		if n%5 != 0 {
			try(5, n)
		}
	}
	f := Of(8)
	a := f.Root(7)
	if !slices.Equal(f.MinPoly(a, 2), Poly{1, 1, 0, 1}) || !slices.Equal(f.MinPoly(f.Pow(a, 3), 2), Poly{1, 0, 1, 1}) {
		t.Error("the factors of x^7 - 1")
	}
	g := Of(2048)
	b := g.Root(23)
	got := []Poly{g.MinPoly(b, 2), g.MinPoly(g.Inv(b), 2)}
	golay := Poly{1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1}
	if !slices.Equal(got[0], golay) && !slices.Equal(got[1], golay) {
		t.Errorf("the factors of x^23 - 1: %v", got)
	}
}

func TestTrace(t *testing.T) {
	for _, c := range []struct{ q, r int }{{2, 2}, {4, 2}, {8, 2}, {16, 2}, {16, 4}, {9, 3}, {27, 3}, {25, 5}, {64, 4}, {64, 8}, {81, 9}} {
		f := Of(c.q)
		count := map[int]int{}
		for a := range f.Q {
			count[f.Trace(a, c.r)]++
			if !f.InSubfield(f.Trace(a, c.r), c.r) {
				t.Errorf("%v: a trace outside the subfield", c)
			}
		}
		if len(count) != c.r {
			t.Errorf("%v: the trace has %d values", c, len(count))
		}
		for _, n := range count {
			if n != c.q/c.r {
				t.Errorf("%v: a value with %d elements", c, n)
			}
		}
	}
	f := field(t, 2, 1, 1, 0, 0, 1)
	var ones []int
	for k := range 15 {
		if f.Trace(f.Exp(k), 2) == 1 {
			ones = append(ones, k)
		}
	}
	if !slices.Equal(ones, []int{3, 6, 7, 9, 11, 12, 13, 14}) {
		t.Errorf("trace 1 at the exponents %v", ones)
	}
}

func TestFourier(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 5))
	for _, c := range []struct{ q, n int }{{16, 15}, {16, 5}, {16, 1}, {9, 8}, {9, 4}, {25, 6}, {7, 6}, {2, 1}, {3, 2}} {
		f := Of(c.q)
		alpha := f.Root(c.n)
		for range 20 {
			v, w := make([]int, c.n), make([]int, c.n)
			for i := range v {
				v[i], w[i] = r.IntN(f.P), r.IntN(f.Q)
			}
			vv, ww := f.Fourier(v, alpha), f.Fourier(w, alpha)
			if !slices.Equal(f.InverseFourier(ww, alpha), w) {
				t.Fatalf("%v: the inverse", c)
			}
			conv, prod := make([]int, c.n), make([]int, c.n)
			for i := range v {
				for j := range w {
					k := (i + j) % c.n
					conv[k] = f.Add(conv[k], f.Mul(v[i], w[j]))
				}
				prod[i] = f.Mul(vv[i], ww[i])
			}
			if !slices.Equal(f.Fourier(conv, alpha), prod) {
				t.Fatalf("%v: the convolution", c)
			}
			for j := range vv { // v has its letters in F_p
				if vv[j*f.P%c.n] != f.Pow(vv[j], f.P) {
					t.Fatalf("%v: conjugates", c)
				}
			}
		}
	}
}

func randomPoly(r *rand.Rand, f *Field, n int) Poly {
	a := make(Poly, n)
	for i := range a {
		a[i] = r.IntN(f.Q)
	}
	return trim(a)
}

func TestEuclid(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	for _, q := range []int{2, 3, 4, 9, 16} {
		f := Of(q)
		for range 400 {
			a, b := randomPoly(r, f, r.IntN(9)), randomPoly(r, f, r.IntN(9))
			rows := f.Euclid(a, b)
			for i, s := range rows {
				if !slices.Equal(f.PolyAdd(f.PolyMul(s.S, a), f.PolyMul(s.T, b)), s.R) {
					t.Fatalf("q = %d: row %d is no combination", q, i)
				}
				if i >= 2 && s.R.Deg() >= rows[i-1].R.Deg() {
					t.Fatal("a degree does not fall")
				}
				// deg t_i + deg r_(i-1) = deg a for i >= 1, when b != 0
				if i >= 1 && b.Deg() >= 0 && a.Deg() >= b.Deg() && s.T.Deg()+rows[i-1].R.Deg() != a.Deg() {
					t.Fatalf("q = %d: %v %v, row %d", q, a, b, i)
				}
				// the same with deg b > deg a: the equality holds except for i = 2, where t_2 = 0
				if i >= 1 && a.Deg() >= 0 && a.Deg() < b.Deg() && (len(s.T) > 0 && s.T.Deg()+rows[i-1].R.Deg() == a.Deg()) != (i != 2) {
					t.Fatalf("q = %d, deg b > deg a: %v %v, row %d", q, a, b, i)
				}
			}
			last := rows[len(rows)-2].R
			if !slices.Equal(f.PolyMonic(last), f.PolyGCD(a, b)) {
				t.Fatal("the greatest common divisor")
			}
		}
	}
}

func TestDivMod(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 7))
	for _, q := range []int{2, 5, 8, 27} {
		f := Of(q)
		for range 300 {
			a, b := randomPoly(r, f, r.IntN(12)), randomPoly(r, f, 1+r.IntN(6))
			if len(b) == 0 {
				continue
			}
			quo, rem := f.PolyDivMod(a, b)
			if rem.Deg() >= b.Deg() || !slices.Equal(f.PolyAdd(f.PolyMul(quo, b), rem), a) {
				t.Fatalf("q = %d: %v by %v", q, a, b)
			}
		}
	}
}

func TestInterpolateAndRoots(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 8))
	for _, q := range []int{2, 3, 9, 16, 31} {
		f := Of(q)
		for range 100 {
			n := r.IntN(min(q, 10) + 1)
			xs := r.Perm(q)[:n]
			a := randomPoly(r, f, n)
			ys := make([]int, n)
			for i, x := range xs {
				ys[i] = f.Eval(a, x)
			}
			if !slices.Equal(f.Interpolate(xs, ys), a) {
				t.Fatalf("q = %d: %v at %v", q, a, xs)
			}
			got := f.Roots(f.FromRoots(xs))
			slices.Sort(got)
			slices.Sort(xs)
			if !slices.Equal(got, xs) {
				t.Fatalf("q = %d: roots %v, want %v", q, got, xs)
			}
			// gcd(a, x^q - x) has the same roots as a, each once
			if len(a) > 1 {
				h := f.PolySub(f.PolyPowMod(Poly{0, 1}, q, a), Poly{0, 1})
				if f.PolyGCD(h, a).Deg() != len(f.Roots(a)) {
					t.Fatalf("q = %d: the gcd with x^q - x for %v", q, a)
				}
			}
		}
	}
}

func BenchmarkMulTables(b *testing.B) {
	f, s := Of(256), 1
	for i := range b.N {
		s ^= f.Mul(i&255, s)
	}
	sink = s
}

func BenchmarkMulDigits(b *testing.B) {
	f, s := Of(256), 1
	for i := range b.N {
		s ^= f.slowMul(i&255, s)
	}
	sink = s
}

var sink int
