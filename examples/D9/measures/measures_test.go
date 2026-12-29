package measures

import (
	"math"
	"math/bits"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

func table(n int, f func(int) int64) []int64 { return walsh.Values(n, f) }

func TestExamples(t *testing.T) {
	cases := []struct {
		name string
		n    int
		f    func(int) int64
		want Measures
	}{
		{"selector", 3, Selector, Measures{2, 2, 2, 2, 2, 2, 2}},
		{"Maj3", 3, walsh.Majority(3), Measures{2, 2, 2, 2, 2, 3, 3}},
		{"Maj5", 5, walsh.Majority(5), Measures{3, 3, 3, 3, 3, 5, 5}},
		{"Equ3", 3, Equal(3), Measures{3, 3, 2, 3, 3, 3, 2}},
		{"Equ4", 4, Equal(4), Measures{4, 4, 2, 4, 4, 4, 4}},
		{"address 1+2", 3, walsh.Address(1), Measures{2, 2, 2, 2, 2, 2, 2}},
		{"address 2+4", 6, walsh.Address(2), Measures{3, 3, 3, 3, 3, 3, 3}},
		{"constant 1", 3, func(int) int64 { return 1 }, Measures{}},
		{"constant -1", 3, func(int) int64 { return -1 }, Measures{}},
		{"AND of ORs 2x2", 4, AndOfOrs([]int{2, 2}), Measures{2, 2, 2, 2, 2, 4, 4}},
		{"AND of ORs 3x3", 9, AndOfOrs([]int{3, 3, 3}), Measures{3, 3, 3, 3, 3, 9, 9}},
	}
	for n := 1; n <= 5; n++ {
		cases = append(cases,
			struct {
				name string
				n    int
				f    func(int) int64
				want Measures
			}{"OR", n, Or(n), Measures{n, n, n, 1, n, n, n}},
			struct {
				name string
				n    int
				f    func(int) int64
				want Measures
			}{"AND", n, walsh.And(n), Measures{n, n, 1, n, n, n, n}},
			struct {
				name string
				n    int
				f    func(int) int64
				want Measures
			}{"parity", n, walsh.Parity(n), Measures{n, n, n, n, n, n, n}})
	}
	for _, c := range cases {
		if got := All(c.n, table(c.n, c.f)); got != c.want {
			t.Errorf("%s on %d bits: %+v, want %+v", c.name, c.n, got, c.want)
		}
	}
	if r := Relevant(6, table(6, walsh.Address(2))); r != 6 {
		t.Errorf("the address function on 2+4 bits depends on %d bits", r)
	}
	// The selector has I = 3/2: the sum of s(f, x) over the 8 points is 12.
	if s := SensitiveSum(3, table(3, Selector)); s != 12 {
		t.Errorf("selector: sum of s(f, x) = %d", s)
	}
	// The address function on 2 + 4 bits: s(f) = 3, the sum of s(f, x) is 2^6 * (1 + 2/2) = 128.
	if s := SensitiveSum(6, table(6, walsh.Address(2))); s != 128 {
		t.Errorf("address 2+4: sum of s(f, x) = %d", s)
	}
}

// check tests the inequalities of the chapter on one function.
func check(t *testing.T, n int, v []int64) {
	t.Helper()
	m := All(n, v)
	w := append([]int64(nil), v...)
	walsh.Transform(w) // w[S] = 2^n hat f(S)
	N := int64(len(v))
	switch {
	case m.C > m.D || m.D > m.C0*m.C1 && m.D > 0 || m.Deg > m.D:
		t.Fatalf("%v: C <= D <= C0 C1 and deg <= D fail: %+v", v, m)
	case m.S > m.BS || m.BS > m.C || m.C > m.S*m.BS:
		t.Fatalf("%v: s <= bs <= C <= s bs fails: %+v", v, m)
	case m.C != max(m.C0, m.C1):
		t.Fatalf("%v: C != max(C0, C1)", v)
	case m.BS > 2*m.Deg*m.Deg || m.BS > m.Deg*m.Deg:
		t.Fatalf("%v: bs <= 2 deg^2 (or Tal's deg^2) fails: %+v", v, m)
	case m.Deg > m.S*m.S || m.BS > 2*m.S*m.S*m.S*m.S:
		t.Fatalf("%v: deg <= s^2 or bs <= 2 s^4 fails: %+v", v, m)
	}
	// The mean number of sensitive bits is I[f] = sum |S| hat f(S)^2, and I[f] <= s(f), I[f] <= deg f.
	sum := int64(SensitiveSum(n, v))
	var four int64
	for s, a := range w {
		four += int64(bits.OnesCount(uint(s))) * a * a
	}
	if sum*N != four {
		t.Fatalf("%v: mean of s(f, x) is not I[f]", v)
	}
	if sum > int64(m.S)*N || sum > int64(m.Deg)*N {
		t.Fatalf("%v: I[f] > s(f) or I[f] > deg f", v)
	}
	// Granularity: 2^{d-1} hat f(S) is an integer, that is, 2^{n-d+1} divides w[S].
	if d := m.Deg; d >= 1 {
		for s, a := range w {
			if a%(int64(1)<<(n-d+1)) != 0 {
				t.Fatalf("%v: hat f(%b) is not a multiple of 2^{1-d}", v, s)
			}
		}
		if r := Relevant(n, v); r > d<<(d-1) {
			t.Fatalf("%v: %d relevant bits, degree %d", v, r, d)
		}
	}
	// Each influence is 0 or at least 2^{1-d}; D_i f is 0 or +-1 and nonzero on a share >= 2^{-(d-1)}.
	for i := 0; i < n; i++ {
		c := 0
		for x := range v {
			if v[x] != v[x^(1<<i)] {
				c++
			}
		}
		if c != 0 && m.Deg >= 1 && int64(c)<<(m.Deg-1) < N {
			t.Fatalf("%v: Inf_%d below 2^{1-d}", v, i+1)
		}
	}
	// Each block of the list (no sensitive block b minus {i}) has at most s(f, x^b) elements.
	for x := range v {
		for _, b := range Blocks(n, v, x) {
			if bits.OnesCount(uint(b)) > SensitivityAt(n, v, x^b) {
				t.Fatalf("%v: block %b at %b too large", v, b, x)
			}
		}
	}
	// For an increasing f: s = bs = C. Increasing means f(x) <= f(y) when the bits of y lie in the bits of x.
	inc := true
	for x := range v {
		for i := 0; i < n; i++ {
			if x&(1<<i) == 0 && v[x|1<<i] > v[x] {
				inc = false
			}
		}
	}
	if inc && (m.S != m.BS || m.BS != m.C) {
		t.Fatalf("%v: increasing, but %+v", v, m)
	}
}

func TestAllFunctions(t *testing.T) {
	for n := 1; n <= 4; n++ {
		if n == 4 && testing.Short() {
			continue
		}
		N := 1 << n
		for code := 0; code < 1<<N; code++ {
			v := make([]int64, N)
			for x := range v {
				v[x] = sign(code>>x&1 == 1)
			}
			check(t, n, v)
		}
	}
}

func TestRandomFunctions(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 9))
	for _, n := range []int{5, 6} {
		for k := 0; k < 300; k++ {
			v := make([]int64, 1<<n)
			for x := range v {
				v[x] = sign(r.IntN(2) == 1)
			}
			check(t, n, v)
		}
	}
}

// Lemma: a nonzero polynomial of degree d with values in {-1, 0, 1} is nonzero on a share >= 2^{-d}. Test it on
// (f - g)/2 for all pairs of Boolean functions on 3 bits.
func TestNonzero(t *testing.T) {
	n, N := 3, 8
	for a := 0; a < 256; a++ {
		for b := 0; b < 256; b++ {
			p := make([]int64, N)
			nz := 0
			for x := range p {
				p[x] = (sign(a>>x&1 == 1) - sign(b>>x&1 == 1)) / 2
				if p[x] != 0 {
					nz++
				}
			}
			if nz > 0 && nz<<Degree(p) < N {
				t.Fatalf("n=%d: %v nonzero at %d points, degree %d", n, p, nz, Degree(p))
			}
		}
	}
}

func TestSmallestMaxDegree(t *testing.T) {
	for n, want := range []int{0, 1, 2, 2, 2} {
		if n == 0 {
			continue
		}
		if got := SmallestMaxDegree(n); got != want {
			t.Errorf("n=%d: smallest largest degree %d, want %d", n, got, want)
		}
		if float64(want) < math.Sqrt(float64(n)) {
			t.Errorf("n=%d: below sqrt(n)", n)
		}
	}
}

func TestSigned(t *testing.T) {
	for n := 1; n <= 7; n++ {
		a := Signed(n)
		N := len(a)
		for u := 0; u < N; u++ {
			for w := 0; w < N; w++ {
				if a[u][w] != a[w][u] {
					t.Fatalf("A_%d is not symmetric", n)
				}
				d := u ^ w
				if bits.OnesCount(uint(d)) == 1 {
					if a[u][w] != Sign(u, bits.TrailingZeros(uint(d))) {
						t.Fatalf("A_%d: sign of edge %b-%b", n, u, w)
					}
				} else if a[u][w] != 0 {
					t.Fatalf("A_%d: entry off the edges", n)
				}
				s := 0
				for k := 0; k < N; k++ {
					s += a[u][k] * a[k][w]
				}
				if (u == w && s != n) || (u != w && s != 0) {
					t.Fatalf("A_%d^2 != %d I", n, n)
				}
			}
		}
		// Each square has an odd number of minus signs: the product of its four signs is -1.
		for u := 0; u < N; u++ {
			for i := 0; i < n; i++ {
				for j := i + 1; j < n; j++ {
					p := a[u][u^1<<i] * a[u^1<<i][u^1<<i^1<<j] * a[u^1<<i^1<<j][u^1<<j] * a[u^1<<j][u]
					if p != -1 {
						t.Fatalf("A_%d: square at %b in directions %d, %d has product %d", n, u, i, j, p)
					}
				}
			}
		}
	}
}

func TestRubinstein(t *testing.T) {
	for k := 1; k <= 2; k++ {
		if k == 2 && testing.Short() {
			continue
		}
		n := 4 * k * k
		v := table(n, Rubinstein(k))
		if s := Sensitivity(n, v); s != 2*k {
			t.Errorf("k=%d: s = %d, want %d", k, s, 2*k)
		}
		if bs := BlockSensitivity(n, v); bs != 2*k*k {
			t.Errorf("k=%d: bs = %d, want %d", k, bs, 2*k*k)
		}
		if bs0 := BlockSensitivityAt(n, v, 0); bs0 != 2*k*k {
			t.Errorf("k=%d: bs at the all-false point = %d", k, bs0)
		}
	}
}

// A set from an AND of ORs: H = {x : f(x) chi_[n](x) = c}, with c the sign of hat f([n]). It has more than half of
// the vertices, and the degree of x in H is s(f, x). With k = ceil(sqrt n) blocks of sizes at most k it shows that
// ceil(sqrt n) is reached.
func TestSharp(t *testing.T) {
	for n := 1; n <= 12; n++ {
		k := int(math.Ceil(math.Sqrt(float64(n))))
		m := make([]int, k)
		for i := range m {
			m[i] = n / k
			if i < n%k {
				m[i]++
			}
		}
		v := table(n, AndOfOrs(m))
		h, size := GotsmanLinial(n, v)
		if size <= 1<<(n-1) {
			t.Fatalf("n=%d: |H| = %d", n, size)
		}
		if d := MaxDegree(n, h); d != k {
			t.Fatalf("n=%d: largest degree %d, want %d", n, d, k)
		}
		for x, in := range h {
			if in {
				d := 0
				for i := 0; i < n; i++ {
					if h[x^1<<i] {
						d++
					}
				}
				if d != SensitivityAt(n, v, x) {
					t.Fatalf("n=%d: degree of %b in H is not s(f, x)", n, x)
				}
			}
		}
	}
}

func TestSymmetric(t *testing.T) {
	for n := 1; n <= 7; n++ {
		for code := 1; code < 1<<(n+1)-1; code++ { // all F that are not constant
			F := make([]int64, n+1)
			for k := range F {
				F[k] = sign(code>>k&1 == 1)
			}
			v := table(n, Symmetric(F))
			if 2*Sensitivity(n, v) < n+1 {
				t.Fatalf("n=%d F=%v: s below (n+1)/2", n, F)
			}
			if prime := map[int]bool{1: true, 2: true, 4: true, 6: true}; prime[n] && Degree(v) != n {
				t.Fatalf("n=%d F=%v: deg %d", n, F, Degree(v))
			}
		}
	}
}

// TestTextNumbers checks the numbers that the text of Chapter 3 calls computed or reads from a program.
func TestTextNumbers(t *testing.T) {
	// The OR of three AND_2 on 6 bits of fig:dsen-blocks.
	ors := table(6, func(x int) int64 {
		for j := 0; j < 3; j++ {
			if (x>>(2*j))&3 == 3 {
				return -1
			}
		}
		return 1
	})
	if s, bs := SensitivityAt(6, ors, 0), BlockSensitivityAt(6, ors, 0); s != 0 || bs != 3 {
		t.Errorf("OR of AND_2 at (1,...,1): s = %d, bs = %d, want 0 and 3", s, bs)
	}
	if s, sx, d := Sensitivity(6, ors), SensitivityAt(6, ors, 0b010101), Degree(ors); s != 3 || sx != 3 || d != 6 {
		t.Errorf("OR of AND_2: s = %d, s at (-1,1,-1,1,-1,1) = %d, deg = %d, want 3, 3, 6", s, sx, d)
	}

	// Maj_3 has the total influence 3/2, so the sum of s(f, x) over the 8 points is 12.
	maj := table(3, func(x int) int64 {
		if bits.OnesCount(uint(x)) >= 2 {
			return -1
		}
		return 1
	})
	if got := SensitiveSum(3, maj); got != 12 {
		t.Errorf("Maj_3: sum of sensitivities %d, want 12", got)
	}

	// I[OR_n] = n 2^{1-n}, so the sum of s(f, x) is 2n.
	for n := 1; n <= 8; n++ {
		if got := SensitiveSum(n, table(n, Or(n))); got != 2*n {
			t.Errorf("OR_%d: sum of sensitivities %d, want %d", n, got, 2*n)
		}
	}

	// The address function on k + 2^k bits has s = D = k + 1 and degree k + 1.
	for k := 1; k <= 3; k++ {
		n := k + 1<<k
		v := table(n, func(x int) int64 {
			a := x & (1<<k - 1)
			if (x>>(k+a))&1 == 1 {
				return -1
			}
			return 1
		})
		if s, d, deg := Sensitivity(n, v), Depth(n, v), Degree(v); s != k+1 || d != k+1 || deg != k+1 {
			t.Errorf("address %d+%d: s = %d, D = %d, deg = %d, want %d", k, 1<<k, s, d, deg, k+1)
		}
	}

	// E_12 in two levels, on 9 bits: s = D = 9 and degree 4.
	nae := func(y int) int64 {
		if y == 0 || y == 7 {
			return 1
		}
		return -1
	}
	e := table(9, func(x int) int64 {
		y := 0
		for j := 0; j < 3; j++ {
			if nae((x>>(3*j))&7) == -1 {
				y |= 1 << j
			}
		}
		return nae(y)
	})
	if s, sx, d, deg := Sensitivity(9, e), SensitivityAt(9, e, 0), Depth(9, e), Degree(e); s != 9 || sx != 9 || d != 9 || deg != 4 {
		t.Errorf("E_12 in two levels: s = %d, s at 1 = %d, D = %d, deg = %d, want 9, 9, 9, 4", s, sx, d, deg)
	}

	// The degree-2 function of Section 3.4 and the count of exr:dsen-degree-two.
	two := table(4, func(x int) int64 {
		s := func(i int) int64 { return 1 - 2*int64((x>>i)&1) }
		return (s(0)*s(1) + s(0)*s(2) + s(1)*s(3) - s(2)*s(3)) / 2
	})
	for _, a := range two {
		if a != 1 && a != -1 {
			t.Fatalf("the degree-2 example is not Boolean")
		}
	}
	if d, r := Degree(two), Relevant(4, two); d != 2 || r != 4 {
		t.Errorf("degree-2 example: deg = %d, relevant = %d, want 2 and 4", d, r)
	}
	count := 0
	for code := 0; code < 1<<16; code++ {
		v := table(4, func(x int) int64 { return 1 - 2*int64((code>>x)&1) })
		if Degree(v) == 2 && Relevant(4, v) == 4 {
			count++
		}
	}
	if count != 24 {
		t.Errorf("Boolean functions on 4 bits of degree 2 with 4 relevant bits: %d, want 24", count)
	}

	// For n = 3 the set of prop:dsen-sharp is the path 1, 5, 4, 6, 2.
	h, size := GotsmanLinial(3, table(3, AndOfOrs([]int{2, 1})))
	want := []bool{false, true, true, false, true, true, true, false}
	for u := range want {
		if h[u] != want[u] {
			t.Errorf("n=3: the sharp set has the wrong vertex %d", u)
		}
	}
	if size != 5 || MaxDegree(3, h) != 2 {
		t.Errorf("n=3: sharp set of size %d and largest degree %d, want 5 and 2", size, MaxDegree(3, h))
	}
}
