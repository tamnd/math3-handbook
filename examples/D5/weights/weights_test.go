package weights

import (
	"fmt"
	"math"
	"math/big"
	"math/bits"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/bounds"
	"github.com/tamnd/math3-handbook/examples/D5/cyclic"
	"github.com/tamnd/math3-handbook/examples/D5/gf"
	"github.com/tamnd/math3-handbook/examples/D5/golay"
	"github.com/tamnd/math3-handbook/examples/D5/linear"
	"github.com/tamnd/math3-handbook/examples/D5/rs"
)

func big64(v []int) []*big.Int {
	a := make([]*big.Int, len(v))
	for i, x := range v {
		a[i] = big.NewInt(int64(x))
	}
	return a
}

func same(a, b []*big.Int) bool { return fmt.Sprint(a) == fmt.Sprint(b) }

// sparse returns the distribution of length n with the given pairs of a weight and a number of words.
func sparse(n int, pairs ...int) []*big.Int {
	v := make([]int, n+1)
	v[0] = 1
	for i := 0; i < len(pairs); i += 2 {
		v[pairs[i]] = pairs[i+1]
	}
	return big64(v)
}

func power(q, e int) *big.Int {
	return new(big.Int).Exp(big.NewInt(int64(q)), big.NewInt(int64(e)), nil)
}

// check compares the transform of the distribution of g with the enumerated distribution of h, and the reverse, and
// tests that the transform applied twice gives the factor q^n.
func check(t *testing.T, name string, f *gf.Field, q int, g, h [][]int) {
	t.Helper()
	a, b := Distribution(f, g, q), Distribution(f, h, q)
	if x, ok := Dual(a, q); !ok || !same(x, b) {
		t.Errorf("%s: dual is %v, transform gives %v", name, b, x)
	}
	if x, ok := Dual(b, q); !ok || !same(x, a) {
		t.Errorf("%s: code is %v, transform of the dual gives %v", name, a, x)
	}
	twice := Transform(Transform(a, q), q)
	for i := range twice {
		if twice[i].Cmp(new(big.Int).Mul(a[i], power(q, len(a)-1))) != 0 {
			t.Errorf("%s: twice the transform, entry %d is %v", name, i, twice[i])
		}
	}
}

func columns(rows []uint64, n int) [][]int {
	g := make([][]int, len(rows))
	for i, r := range rows {
		g[i] = make([]int, n)
		for j := range n {
			g[i][j] = int(r >> j & 1)
		}
	}
	return g
}

func TestDualOfHammingAndGolay(t *testing.T) {
	for _, c := range []struct{ p, r int }{{2, 2}, {2, 3}, {2, 4}, {3, 2}, {5, 2}, {7, 2}} {
		h := golay.HammingCheck(c.p, c.r)
		g, ok := linear.CheckMatrix(h, c.p)
		if !ok {
			t.Fatal(c)
		}
		check(t, fmt.Sprint("Hamming ", c), gf.Prime(c.p), c.p, g, h)
	}
	two := gf.Prime(2)
	g24, g23 := golay.Golay24(), golay.Golay23()
	check(t, "G24", two, 2, columns(g24, 24), columns(linear.BinaryCheck(g24, 24), 24))
	check(t, "G23", two, 2, columns(g23, 23), columns(linear.BinaryCheck(g23, 23), 23))
	if a := Distribution(two, columns(g24, 24), 2); !same(a, sparse(24, 8, 759, 12, 2576, 16, 759, 24, 1)) {
		t.Errorf("G24: %v", a)
	}
	if a := Distribution(two, columns(g23, 23), 2); !same(a, sparse(23, 7, 253, 8, 506, 11, 1288, 12, 1288, 15, 506, 16, 253, 23, 1)) {
		t.Errorf("G23: %v", a)
	}
	three := gf.Prime(3)
	g12 := golay.Golay12()
	g11 := golay.Puncture(g12, 12)
	h12, _ := linear.CheckMatrix(g12, 3)
	h11, _ := linear.CheckMatrix(g11, 3)
	check(t, "G12", three, 3, g12, h12)
	check(t, "G11", three, 3, g11, h11)
	if a := Distribution(three, g12, 3); !same(a, sparse(12, 6, 264, 9, 440, 12, 24)) {
		t.Errorf("G12: %v", a)
	}
	if a := Distribution(three, g11, 3); !same(a, sparse(11, 5, 132, 6, 132, 8, 330, 9, 110, 11, 24)) {
		t.Errorf("G11: %v", a)
	}
}

func TestDualOfCyclic(t *testing.T) {
	for _, c := range []struct{ q, n int }{{2, 7}, {2, 9}, {2, 15}, {2, 17}, {3, 8}, {3, 11}, {5, 6}, {7, 6}} {
		f := gf.Prime(c.q)
		for _, code := range cyclic.Codes(c.q, c.n) {
			k := c.n - code.G.Deg()
			if k == 0 || k == c.n {
				continue
			}
			g, h := matrix(code.G, c.n), matrix(cyclic.Dual(f, code.G, c.n), c.n)
			check(t, fmt.Sprint("cyclic ", c, code.G), f, c.q, g, h)
		}
	}
}

func matrix(g gf.Poly, n int) [][]int {
	rows := make([][]int, n-g.Deg())
	for i := range rows {
		rows[i] = make([]int, n)
		copy(rows[i][i:], g)
	}
	return rows
}

func TestDualOfReedSolomonAndMDS(t *testing.T) {
	for _, q := range []int{4, 5, 7, 8} {
		f := gf.Of(q)
		for n := 2; n < q; n++ {
			a := make([]int, n)
			for i := range a {
				a[i] = i + 1
			}
			v := rs.Ones(n)
			for k := 1; k < n; k++ {
				g, h := rs.Matrix(f, a, v, k), rs.Matrix(f, a, rs.DualMultipliers(f, a, v), n-k)
				if min(k, n-k) > 3 {
					continue
				}
				check(t, fmt.Sprint("RS ", q, n, k), f, q, g, h)
				if x := Distribution(f, g, q); !same(x, MDS(n, k, q)) {
					t.Errorf("q=%d n=%d k=%d: %v, formula %v", q, n, k, x, MDS(n, k, q))
				}
			}
		}
	}
	for _, c := range []struct{ n, k, q int }{{5, 5, 3}, {6, 1, 4}, {6, 5, 2}, {1, 1, 2}} { // the edge cases
		a := MDS(c.n, c.k, c.q)
		s := new(big.Int)
		for _, x := range a {
			s.Add(s, x)
		}
		if s.Cmp(power(c.q, c.k)) != 0 {
			t.Errorf("%v: the sum is %v", c, s)
		}
	}
	f := gf.Of(16)
	a := make([]int, 15)
	for i := range a {
		a[i] = i + 1
	}
	x := Distribution(f, rs.Matrix(f, a, rs.Ones(15), 5), 16)
	if !same(x, MDS(15, 5, 16)) || x[11].Int64() != 20475 {
		t.Errorf("RS_16[15,5]: %v", x)
	}
	t.Logf("RS_16[15,5]: %v", x)
}

func TestZeroCode(t *testing.T) {
	for _, c := range []struct{ n, q int }{{1, 2}, {4, 2}, {5, 3}, {6, 9}} {
		zero := sparse(c.n)
		all, ok := Dual(zero, c.q)
		for w := range all {
			want := new(big.Int).Mul(binomial(c.n, w), power(c.q-1, w))
			ok = ok && all[w].Cmp(want) == 0
		}
		back, ok2 := Dual(all, c.q)
		if !ok || !ok2 || !same(back, zero) {
			t.Errorf("%v: %v, %v", c, all, back)
		}
	}
}

// direct computes K_k(i) from the definition.
func direct(n, q, k, i int) *big.Int {
	s := new(big.Int)
	for j := range k + 1 {
		x := new(big.Int).Mul(binomial(i, j), binomial(n-i, k-j))
		x.Mul(x, power(q-1, k-j))
		if j%2 == 1 {
			x.Neg(x)
		}
		s.Add(s, x)
	}
	return s
}

func TestKrawtchouk(t *testing.T) {
	for _, q := range []int{2, 3, 4, 7, 16} {
		for n := range 11 {
			table := Krawtchouk(n, q)
			for k := range n + 1 {
				for i := range n + 1 {
					if want := direct(n, q, k, i); table[k][i].Cmp(want) != 0 {
						t.Fatalf("q=%d n=%d K_%d(%d) = %v, want %v", q, n, k, i, table[k][i], want)
					}
				}
				for l := range n + 1 {
					s := new(big.Int)
					for i := range n + 1 {
						x := new(big.Int).Mul(binomial(n, i), power(q-1, i))
						s.Add(s, x.Mul(x, table[k][i]).Mul(x, table[l][i]))
					}
					want := new(big.Int)
					if k == l {
						want.Mul(power(q, n), binomial(n, k)).Mul(want, power(q-1, k))
					}
					if s.Cmp(want) != 0 {
						t.Fatalf("q=%d n=%d: product of K_%d and K_%d is %v, want %v", q, n, k, l, s, want)
					}
				}
			}
			if n > 0 { // Lloyd's polynomial is K_t(x-1) for length n-1
				short := Krawtchouk(n-1, q)
				for k := range n {
					for x := 1; x <= n; x++ {
						if Lloyd(n, q, k, x).Cmp(short[k][x-1]) != 0 {
							t.Fatalf("q=%d n=%d t=%d x=%d", q, n, k, x)
						}
					}
				}
			}
		}
	}
}

func TestLloydZeros(t *testing.T) {
	zeros := func(n, q, e int) (z []int) {
		for x := 1; x <= n; x++ {
			if Lloyd(n, q, e, x).Sign() == 0 {
				z = append(z, x)
			}
		}
		return z
	}
	for _, c := range []struct {
		n, q, e int
		want    string
	}{{7, 2, 1, "[4]"}, {13, 3, 1, "[9]"}, {23, 2, 3, "[8 12 16]"}, {11, 3, 2, "[6 9]"}, {5, 2, 2, "[2 4]"}} {
		if z := fmt.Sprint(zeros(c.n, c.q, c.e)); z != c.want {
			t.Errorf("%v: %s", c, z)
		}
	}
	for x := 1; x <= 90; x += 11 { // L_2(x) = 2 (x^2 - 91x + 2048) for n = 90
		if want := int64(2 * (x*x - 91*x + 2048)); Lloyd(90, 2, 2, x).Int64() != want {
			t.Fatalf("x=%d: %v, %d", x, Lloyd(90, 2, 2, x), want)
		}
	}
}

func TestMoments(t *testing.T) {
	codes := map[string][]*big.Int{}
	codes["Hamming 7"] = Distribution(gf.Prime(2), [][]int{{1, 0, 0, 0, 0, 1, 1}, {0, 1, 0, 0, 1, 0, 1}, {0, 0, 1, 0, 1, 1, 0}, {0, 0, 0, 1, 1, 1, 1}}, 2)
	codes["even 5"] = big64([]int{1, 0, 10, 0, 5, 0})
	codes["repetition 2"] = big64([]int{1, 0, 1})
	codes["zero"] = big64([]int{1, 0, 0, 0})
	for name, a := range codes {
		moments(t, name, a, 2)
	}
	moments(t, "G12", sparse(12, 6, 264, 9, 440, 12, 24), 3)
	moments(t, "RS", MDS(7, 3, 8), 8)
	moments(t, "RS", MDS(7, 6, 8), 8)
	moments(t, "all", MDS(4, 4, 5), 5)
}

// moments tests the formulas for the sums of a[i], i a[i] and i^2 a[i], with the terms from the dual code.
func moments(t *testing.T, name string, a []*big.Int, q int) {
	t.Helper()
	b, ok := Dual(a, q)
	if !ok {
		t.Fatal(name)
	}
	n := len(a) - 1
	var s [3]float64
	for i, x := range a {
		y := float64(x.Int64())
		s[0] += y
		s[1] += y * float64(i)
		s[2] += y * float64(i*i)
	}
	N, Q, b1, b2 := float64(n), float64(q), float64(b[1].Int64()), float64(b[2].Int64())
	m1 := s[0] / Q * ((Q-1)*N - b1)
	m2 := s[0] / (Q * Q) * ((Q-1)*N*((Q-1)*N+1) - (2*(Q-1)*N-Q+2)*b1 + 2*b2)
	if math.Abs(m1-s[1]) > 1e-6 || math.Abs(m2-s[2]) > 1e-6 {
		t.Errorf("%s: %v, formulas %v %v", name, s, m1, m2)
	}
}

func TestUndetected(t *testing.T) {
	a := sparse(7, 3, 7, 4, 7, 7, 1)
	if x := Undetected(a, 0.5); math.Abs(x-15.0/128) > 1e-15 {
		t.Error(x)
	}
	last := 0.0
	for i := 1; i <= 1000; i++ { // increasing on [0, 1/2]
		x := Undetected(a, float64(i)/2000)
		if x <= last {
			t.Fatalf("not increasing at %d", i)
		}
		last = x
	}
	for _, p := range []float64{0.001, 0.01, 0.05, 0.1} {
		t.Logf("p=%v: undetected %.3g, wrong %.3g", p, Undetected(a, p), 1-math.Pow(1-p, 7))
	}
}

func TestGleason(t *testing.T) {
	g24 := sparse(24, 8, 759, 12, 2576, 16, 759, 24, 1)
	if c, ok := Gleason(g24); !ok || fmt.Sprint(c) != "[1 -42]" {
		t.Errorf("G24: %v %v", c, ok)
	}
	if !same(Extremal(24), g24) {
		t.Error("extremal 24")
	}
	for n := 8; n <= 144; n += 8 { // the first coefficient that can be nonzero is positive
		a := Extremal(n)
		m := n / 24
		for i := 1; i < 4*m+4; i++ {
			if a[i].Sign() != 0 {
				t.Fatalf("n=%d i=%d", n, i)
			}
		}
		if a[4*m+4].Sign() <= 0 {
			t.Fatalf("n=%d: %v", n, a[4*m+4])
		}
		if b, ok := Dual(a, 2); n <= 72 && (!ok || !same(a, b)) {
			t.Fatalf("n=%d is not equal to its transform", n)
		}
		if n <= 72 {
			c, _ := Gleason(a)
			t.Logf("n=%d d=%d c=%v A=%v", n, 4*m+4, c, a[4*m+4])
		}
	}
	// The coefficient of the proof: -N/(m+1) [z^m] (14+2z) (1+14z+z^2)^(2-v) (1-z)^(-4m-4) is the negative of A_(4m+4).
	for n := 8; n <= 144; n += 8 {
		N := n / 8
		m, v := N/3, N%3
		p := integers(14, 2)
		for range 2 - v {
			p = product(p, integers(1, 14, 1))
		}
		s := new(big.Int)
		for i := 0; i < len(p) && i <= m; i++ {
			s.Add(s, new(big.Int).Mul(p[i], binomial(4*m+3+m-i, m-i)))
		}
		s.Mul(s, big.NewInt(int64(N)))
		s, r := s.QuoRem(s, big.NewInt(int64(m+1)), new(big.Int))
		if r.Sign() != 0 || s.Cmp(Extremal(n)[4*m+4]) != 0 {
			t.Fatalf("n=%d: %v, %v", n, s, Extremal(n)[4*m+4])
		}
	}
}

func TestResidue48(t *testing.T) {
	g, _ := cyclic.Residue(47)
	rows := cyclic.Rows(g, 47)
	for i, r := range rows {
		rows[i] |= uint64(bits.OnesCount64(r)&1) << 47
	}
	for i := range rows {
		for j := range i + 1 {
			if bits.OnesCount64(rows[i]&rows[j])%2 != 0 || bits.OnesCount64(rows[i])%4 != 0 {
				t.Fatal("not doubly even and self-dual")
			}
		}
	}
	a := big64(golay.BinaryWeights(rows, 48))
	if !same(a, Extremal(48)) {
		t.Errorf("%v\n%v", a, Extremal(48))
	}
	c, _ := Gleason(a)
	t.Logf("length 48: %v, coefficients %v", a, c)
}

type mat [4]complex128

func (a mat) mul(b mat) mat {
	return mat{a[0]*b[0] + a[1]*b[2], a[0]*b[1] + a[1]*b[3], a[2]*b[0] + a[3]*b[2], a[2]*b[1] + a[3]*b[3]}
}

func (a mat) key() (k [8]int) {
	for i, x := range a {
		k[2*i], k[2*i+1] = int(math.Round(real(x)*1e6)), int(math.Round(imag(x)*1e6))
	}
	return k
}

func TestGroup192(t *testing.T) {
	s := complex(1/math.Sqrt2, 0)
	gen := []mat{{s, s, s, -s}, {1, 0, 0, 1i}}
	one := mat{1, 0, 0, 1}
	seen, queue := map[[8]int]mat{one.key(): one}, []mat{one}
	for len(queue) > 0 && len(seen) < 1000 {
		a := queue[0]
		queue = queue[1:]
		for _, g := range gen {
			b := a.mul(g)
			if _, ok := seen[b.key()]; !ok {
				seen[b.key()] = b
				queue = append(queue, b)
			}
		}
	}
	if len(seen) != 192 {
		t.Fatalf("order %d", len(seen))
	}
	// The same count in exact arithmetic, in the field with 17 elements: 4 has order 4, and 2 has a square root.
	exact := map[[4]int]bool{{1, 0, 0, 1}: true}
	list := [][4]int{{1, 0, 0, 1}}
	r := 0 // the inverse of a square root of 2
	for x := 1; x < 17; x++ {
		if 2*x*x%17 == 1 {
			r = x
			break
		}
	}
	for len(list) > 0 {
		a := list[0]
		list = list[1:]
		for _, g := range [][4]int{{r, r, r, 17 - r}, {1, 0, 0, 4}} {
			b := [4]int{(a[0]*g[0] + a[1]*g[2]) % 17, (a[0]*g[1] + a[1]*g[3]) % 17, (a[2]*g[0] + a[3]*g[2]) % 17, (a[2]*g[1] + a[3]*g[3]) % 17}
			if !exact[b] {
				exact[b] = true
				list = append(list, b)
			}
		}
	}
	if len(exact) != 192 {
		t.Errorf("order %d modulo 17", len(exact))
	}
	scalars := 0
	for _, a := range seen {
		if cmplx.Abs(a[1])+cmplx.Abs(a[2])+cmplx.Abs(a[0]-a[3]) < 1e-9 {
			scalars++
		}
	}
	if scalars != 8 {
		t.Errorf("%d scalars", scalars)
	}
	st := gen[0].mul(gen[1])
	cube := st.mul(st).mul(st)
	want := cmplx.Exp(complex(0, math.Pi/4))
	if cmplx.Abs(cube[0]-want)+cmplx.Abs(cube[3]-want)+cmplx.Abs(cube[1])+cmplx.Abs(cube[2]) > 1e-9 {
		t.Errorf("(ST)^3 = %v", cube)
	}
	// Molien's series: the mean of 1/det(1 - uA) is 1/((1-u^8)(1-u^24)).
	for _, u := range []float64{0.3, 0.5, 0.8} {
		var sum complex128
		for _, a := range seen {
			z := complex(u, 0)
			sum += 1 / ((1-z*a[0])*(1-z*a[3]) - z*z*a[1]*a[2])
		}
		if want := 1 / ((1 - math.Pow(u, 8)) * (1 - math.Pow(u, 24))); cmplx.Abs(sum/192-complex(want, 0)) > 1e-9 {
			t.Errorf("Molien at %v: %v, want %v", u, sum/192, want)
		}
	}
}

func lp(t *testing.T, n, q, d int) *big.Rat {
	t.Helper()
	dist := Distances(n, q, d)
	value, y := LinearProgram(n, q, dist)
	bound, ok := Certify(n, q, dist, y)
	if !ok || bound.Cmp(value) != 0 {
		t.Fatalf("n=%d q=%d d=%d: value %v, certificate %v %v", n, q, d, value, bound, ok)
	}
	return value
}

func TestLinearProgramSmall(t *testing.T) {
	for n := 1; n <= 7; n++ {
		for d := 1; d <= n; d++ {
			size := int64(len(bounds.LargestCode(n, d)))
			if v := Floor(lp(t, n, 2, d)).Int64(); v < size {
				t.Errorf("n=%d d=%d: bound %d, code with %d words", n, d, v, size)
			} else {
				t.Logf("n=%d d=%d: bound %v, floor %d, A_2 = %d", n, d, lp(t, n, 2, d), v, size)
			}
		}
	}
	t.Logf("n=9 d=4: %v", lp(t, 9, 2, 4))
	for _, c := range []struct{ n, q, d int }{{11, 3, 5}, {12, 3, 6}, {4, 3, 3}, {6, 4, 4}, {13, 3, 3}} {
		t.Logf("q=%d n=%d d=%d: %v", c.q, c.n, c.d, lp(t, c.n, c.q, c.d))
	}
}

func TestLinearProgram24(t *testing.T) {
	for _, d := range []int{4, 6, 8} {
		for n := d; n <= 24; n++ {
			v := lp(t, n, 2, d)
			x, _ := v.Float64()
			t.Logf("d=%d n=%d: %v = %.4f, floor %v", d, n, v.RatString(), x, Floor(v))
		}
	}
}
