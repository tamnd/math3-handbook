package character

import (
	"fmt"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A20/hwmodule"
	"github.com/tamnd/math3-handbook/examples/A20/kacmoody"
)

func sym(a int) [][]int { return [][]int{{2, -a}, {-a, 2}} }

var (
	a11 = sym(2)                                         // affine sl2, indices 0 and 1
	a21 = [][]int{{2, -1, -1}, {-1, 2, -1}, {-1, -1, 2}} // A_2^(1)
	a22 = [][]int{{2, -4}, {-1, 2}}                      // A_2^(2)
	g2  = [][]int{{2, -1}, {-3, 2}}                      // G_2
	a2  = sym(1)                                         // sl3
)

func to64(a [][]int) [][]int64 {
	b := make([][]int64, len(a))
	for i := range a {
		for _, x := range a[i] {
			b[i] = append(b[i], int64(x))
		}
	}
	return b
}

// The product side for affine sl2: the positive roots are (n, n+1), (n+1, n) and (n, n), each of multiplicity 1.
func TestOpening(t *testing.T) {
	const h = 12
	p := NewSeries(2, h)
	p.addAt(Deg{}, 1)
	mulBy := func(d Deg) { // multiply by 1 - e^{-d}
		q := NewSeries(2, h)
		for _, g := range p.Support() {
			q.addAt(g, p.coef[g])
			var s Deg
			s[0], s[1] = g[0]+d[0], g[1]+d[1]
			q.addAt(s, -p.coef[g])
		}
		p = q
	}
	for n := 0; 2*n+1 <= h; n++ {
		mulBy(Deg{n, n + 1})
		mulBy(Deg{n + 1, n})
	}
	for n := 1; 2*n <= h; n++ {
		mulBy(Deg{n, n})
	}
	d := Denominator(a11, h)
	for _, g := range Degrees(2, h) {
		if p.coef[g] != d.coef[g] {
			t.Errorf("affine sl2 at %v: product %d, sum %d", g[:2], p.coef[g], d.coef[g])
		}
	}
	if got := len(d.Support()); got != 7 {
		t.Errorf("affine sl2 up to height 12: %d terms, want 7", got)
	}
}

func TestHyperbolicTable(t *testing.T) {
	mult := Multiplicities(sym(3), 14)
	type v struct {
		p, q int
		m    int64
	}
	a3 := []v{{1, 1, 1}, {2, 2, 1}, {2, 3, 2}, {2, 4, 1}, {3, 3, 3}, {3, 4, 4}, {3, 5, 4}, {3, 6, 3}, {4, 4, 6},
		{4, 5, 9}, {4, 6, 9}, {5, 5, 16}, {5, 6, 23}, {5, 7, 27}, {6, 6, 39}, {6, 7, 60}, {7, 7, 107}}
	for _, x := range a3 {
		if got := mult[Deg{x.p, x.q}]; got != x.m {
			t.Errorf("a = 3, (%d, %d): got %d, want %d", x.p, x.q, got, x.m)
		}
		if got := mult[Deg{x.q, x.p}]; got != x.m {
			t.Errorf("a = 3, (%d, %d): got %d, want %d by symmetry", x.q, x.p, got, x.m)
		}
	}
	mult4 := Multiplicities(sym(4), 14)
	for k, m := range []int64{1, 3, 8, 23, 64, 195} {
		if got := mult4[Deg{k + 2, k + 2}]; got != m {
			t.Errorf("a = 4, (%d, %d): got %d, want %d", k+2, k+2, got, m)
		}
	}
}

func TestAgainstKacmoody(t *testing.T) {
	cases := [][][]int{sym(1), sym(2), sym(3), sym(4), g2, a22, {{2, -2, -1}, {-2, 2, -1}, {-1, -1, 2}}}
	for _, a := range cases {
		h := 8
		if len(a) == 3 {
			h = 6
		}
		alg := kacmoody.New(a, h)
		mult := Multiplicities(a, h)
		for _, d := range Degrees(len(a), h)[1:] {
			if got, want := mult[d], int64(alg.Dim(d[:len(a)]...)); got != want {
				t.Errorf("%v at %v: denominator gives %d, kacmoody gives %d", a, d[:len(a)], got, want)
			}
		}
	}
}

func TestAgainstHwmodule(t *testing.T) {
	type c struct {
		a      [][]int
		lambda []int
		box    []int
	}
	var cases []c
	for m0 := 0; m0 <= 3; m0++ {
		for m1 := 0; m0+m1 <= 3; m1++ {
			cases = append(cases, c{a11, []int{m0, m1}, []int{3, 3}})
		}
	}
	cases = append(cases, c{a21, []int{1, 0, 0}, []int{2, 2, 2}}, c{a21, []int{1, 1, 0}, []int{2, 2, 2}},
		c{a22, []int{1, 0}, []int{3, 3}}, c{sym(3), []int{1, 0}, []int{3, 3}})
	for _, x := range cases {
		lam := make([]int64, len(x.lambda))
		h := 0
		for i, v := range x.lambda {
			lam[i] = int64(v)
			h += x.box[i]
		}
		m, err := hwmodule.New(to64(x.a), lam, x.box)
		if err != nil {
			t.Fatal(err)
		}
		ch := Character(x.a, x.lambda, h)
		for _, d := range Degrees(len(x.a), h) {
			inBox := true
			for i := range x.box {
				if d[i] > x.box[i] {
					inBox = false
				}
			}
			if !inBox {
				continue
			}
			if got, want := ch.coef[d], int64(m.Dim(d[:len(x.a)]...)); got != want {
				t.Errorf("%v, Λ = %v, at %v: formula gives %d, hwmodule gives %d", x.a, x.lambda, d[:len(x.a)], got, want)
			}
		}
	}
}

func TestStrings(t *testing.T) {
	ch := Character(a11, []int{1, 0}, 14)
	for n, want := range []int64{1, 1, 2, 3, 5, 7, 11, 15} {
		if got := ch.Coef(n, n); got != want {
			t.Errorf("L(Λ_0) of affine sl2 at Λ_0 - %dδ: got %d, want %d", n, got, want)
		}
	}
	ch3 := Character(a21, []int{1, 0, 0}, 9)
	for n, want := range []int64{1, 2, 5, 10} {
		if got := ch3.Coef(n, n, n); got != want {
			t.Errorf("L(Λ_0) of A_2^(1) at Λ_0 - %dδ: got %d, want %d", n, got, want)
		}
	}
}

func TestKostant(t *testing.T) {
	for _, x := range []struct {
		a      [][]int
		lambda []int
	}{{a11, []int{1, 0}}, {a11, []int{2, 1}}, {sym(3), []int{0, 1}}, {a2, []int{2, 1}}} {
		ch := Character(x.a, x.lambda, 8)
		for _, d := range Degrees(2, 8) {
			if got, want := Kostant(x.a, x.lambda, d[:2]), ch.coef[d]; got != want {
				t.Errorf("%v, Λ = %v, at %v: Kostant gives %d, quotient gives %d", x.a, x.lambda, d[:2], got, want)
			}
		}
	}
}

func TestFiniteDimension(t *testing.T) {
	for m := 0; m <= 3; m++ {
		for n := 0; n <= 3; n++ {
			var s int64
			for _, c := range Character(a2, []int{m, n}, 3*(m+n)+2).coef {
				s += c
			}
			if want := int64((m + 1) * (n + 1) * (m + n + 2) / 2); s != want {
				t.Errorf("sl3, Λ = (%d, %d): dimension %d, want %d", m, n, s, want)
			}
		}
	}
	var s int64
	for _, c := range Character(g2, []int{1, 0}, 12).coef {
		s += c
	}
	if s != 7 && s != 14 {
		t.Errorf("G2, Λ = (1, 0): dimension %d", s)
	}
}

func TestPrincipal(t *testing.T) {
	type c struct {
		a      [][]int
		lambda []int
		n      int
	}
	cases := []c{{a22, []int{1, 0}, 12}, {a22, []int{0, 1}, 12}, {g2, []int{1, 0}, 12}, {g2, []int{0, 1}, 12},
		{sym(3), []int{1, 0}, 10}, {a21, []int{1, 0, 0}, 9}, {[][]int{{2, -1}, {-3, 2}}, []int{1, 1}, 14}}
	for m0 := 0; m0 <= 3; m0++ {
		for m1 := 0; m0+m1 <= 3; m1++ {
			cases = append(cases, c{a11, []int{m0, m1}, 14})
		}
	}
	for _, x := range cases {
		got := Specialize(Character(x.a, x.lambda, x.n))
		want := PrincipalProduct(x.a, x.lambda, x.n)
		if fmt.Sprint(got) != fmt.Sprint(want) {
			t.Errorf("%v, Λ = %v: specialization %v, product %v", x.a, x.lambda, got, want)
		}
	}
	// Partitions into odd parts, the coefficients of Π 1/(1 - q^{2n-1}).
	odd := []int64{1, 1, 1, 2, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 22}
	if got := Specialize(Character(a11, []int{1, 0}, 14)); fmt.Sprint(got) != fmt.Sprint(odd) {
		t.Errorf("L(Λ_0) of affine sl2: %v, want %v", got, odd)
	}
}

func TestOverflowPanics(t *testing.T) {
	defer func() {
		if recover() == nil {
			t.Error("mul64 did not panic")
		}
	}()
	mul64(1<<40, 1<<40)
}

func Example() {
	for _, term := range Orbit(a11, []int{1, 1}, 12) {
		fmt.Println(term.Beta[:2], term.Sign())
	}
	// Output:
	// [0 0] 1
	// [1 0] -1
	// [0 1] -1
	// [1 3] 1
	// [3 1] 1
	// [6 3] -1
	// [3 6] -1
}

// poly2 is a polynomial in u = e^{-α_0} and v = e^{-α_1}, keyed by the exponents (a, b).
type poly2 map[[2]int]int64

func fromSeries(s *Series, h int) poly2 {
	p := poly2{}
	for _, d := range Degrees(2, h) {
		if c := s.Coef(d[0], d[1]); c != 0 {
			p[[2]int{d[0], d[1]}] = c
		}
	}
	return p
}

// mul multiplies p and q and drops the terms of height above h.
func (p poly2) mul(q poly2, h int) poly2 {
	r := poly2{}
	for x, c := range p {
		for y, e := range q {
			if z := [2]int{x[0] + y[0], x[1] + y[1]}; z[0]+z[1] <= h {
				r[z] += c * e
			}
		}
	}
	return r
}

// TestExerciseTableFour checks the table of the exercise exr:wkch-table-four: the multiplicities m(k, l), k ≤ l,
// k + l ≤ 14, for a12 = a21 = -4, with the symmetry m(k, l) = m(k, 4k - l) under r_2.
func TestExerciseTableFour(t *testing.T) {
	mult := Multiplicities(sym(4), 14)
	rows := map[int][]int64{
		1: {1, 1, 1, 1}, 2: {1, 2, 2, 2, 1, 1}, 3: {3, 5, 6, 6, 6, 5, 3, 2, 1},
		4: {8, 13, 16, 20, 20, 20, 16}, 5: {23, 36, 50, 63, 72}, 6: {64, 106, 151}, 7: {195},
	}
	for k := 1; k <= 7; k++ {
		for l := k; k+l <= 14; l++ {
			var want int64
			if i := l - k; i < len(rows[k]) {
				want = rows[k][i]
			}
			if got := mult[Deg{k, l}]; got != want {
				t.Errorf("a = 4, (%d, %d): got %d, want %d", k, l, got, want)
			}
			if r := 4*k - l; r >= 0 && k+r <= 14 && mult[Deg{k, r}] != mult[Deg{k, l}] {
				t.Errorf("a = 4: m(%d, %d) != m(%d, %d)", k, l, k, r)
			}
		}
	}
}

// TestExerciseTensor checks the exercise exr:wkch-tensor: in R (e^{-Λ_0} ch L(Λ_0))^2 for affine sl2 the
// coefficients of u^0, u and uv are 1, 1 and 0, and the coefficient of v is -1.
func TestExerciseTensor(t *testing.T) {
	const h = 6
	r := fromSeries(Denominator(sym(2), h), h)
	a := fromSeries(Character(sym(2), []int{1, 0}, h), h)
	p := r.mul(a, h).mul(a, h)
	for d, want := range map[[2]int]int64{{0, 0}: 1, {1, 0}: 1, {1, 1}: 0, {0, 1}: -1} {
		if p[d] != want {
			t.Errorf("tensor square, %v: got %d, want %d", d, p[d], want)
		}
	}
}

// TestExerciseLevelThree checks the exercise exr:wkch-principal-level-three: F for 2Λ_0 + Λ_1 is the product of
// the series of partitions into odd parts and of partitions into parts ±1 mod 5, up to q^14.
func TestExerciseLevelThree(t *testing.T) {
	const n = 14
	parts := func(ok func(int) bool) []int64 {
		c := make([]int64, n+1)
		c[0] = 1
		for k := 1; k <= n; k++ {
			if ok(k) {
				for j := k; j <= n; j++ {
					c[j] += c[j-k]
				}
			}
		}
		return c
	}
	odd := parts(func(k int) bool { return k%2 == 1 })
	rr := parts(func(k int) bool { return k%5 == 1 || k%5 == 4 })
	got := Specialize(Character(sym(2), []int{2, 1}, n))
	want := []int64{1, 2, 3, 5, 8, 12, 18, 26, 36, 51, 70, 95, 128, 170, 224}
	for k := 0; k <= n; k++ {
		var c int64
		for j := 0; j <= k; j++ {
			c += odd[j] * rr[k-j]
		}
		if got[k] != c || got[k] != want[k] {
			t.Errorf("level three, q^%d: got %d, product %d, want %d", k, got[k], c, want[k])
		}
	}
}

// TestExerciseLeanIdentity checks the polynomial identity of the exercise exr:wkch-lean-two-generators.
func TestExerciseLeanIdentity(t *testing.T) {
	p := poly2{{0, 0}: 1}
	for _, g := range [][2]int{{1, 0}, {0, 1}, {1, 1}, {2, 1}, {1, 2}} {
		p = p.mul(poly2{{0, 0}: 1, g: -1}, 20)
	}
	want := poly2{{0, 0}: 1, {1, 0}: -1, {0, 1}: -1, {3, 1}: 1, {1, 3}: 1, {2, 2}: 1, {3, 3}: -1,
		{4, 2}: -1, {2, 4}: -1, {5, 4}: 1, {4, 5}: 1, {5, 5}: -1}
	for d, c := range p {
		if c != want[d] {
			t.Errorf("lean identity, %v: got %d, want %d", d, c, want[d])
		}
	}
	for d, c := range want {
		if p[d] != c {
			t.Errorf("lean identity, %v: got %d, want %d", d, p[d], c)
		}
	}
}
