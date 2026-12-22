package sensing

import (
	"math"
	"math/big"
	"math/bits"
	"math/cmplx"
	"os"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C6/sparse"
)

// all reports whether all experiments run. Without it the slow ones are left
// out.
var all = os.Getenv("SENSING_ALL") != ""

// want checks that x agrees with w to d decimal places, as printed in the text.
func want(t *testing.T, name string, x float64, d int, w float64) {
	t.Helper()
	if math.Abs(x-w) > 0.5000001*math.Pow(10, -float64(d)) {
		t.Errorf("%s = %.*f, want %.*f", name, d+2, x, d, w)
	}
}

func norm(v []float64) float64 { return math.Sqrt(Dot(v, v)) }

func minus(u, v []float64) []float64 {
	w := make([]float64, len(u))
	for i := range u {
		w[i] = u[i] - v[i]
	}
	return w
}

// eigenvalues returns the eigenvalues of a symmetric matrix by the method of
// Jacobi. It changes the matrix.
func eigenvalues(b [][]float64) []float64 {
	n := len(b)
	for range 60 {
		for p := range n {
			for q := range p {
				if math.Abs(b[p][q]) < 1e-15 {
					continue
				}
				s, c := math.Sincos(math.Atan2(2*b[p][q], b[q][q]-b[p][p]) / 2)
				for i := range n {
					b[i][p], b[i][q] = c*b[i][p]-s*b[i][q], s*b[i][p]+c*b[i][q]
				}
				for i := range n {
					b[p][i], b[q][i] = c*b[p][i]-s*b[q][i], s*b[p][i]+c*b[q][i]
				}
			}
		}
	}
	d := make([]float64, n)
	for i := range d {
		d[i] = b[i][i]
	}
	return d
}

// isometry returns the restricted isometry constant of order k by a search
// over all sets of k columns.
func isometry(a [][]float64, k int) float64 {
	d := 0.0
	var try func(set []int, from int)
	try = func(set []int, from int) {
		if len(set) == k {
			g := make([][]float64, k)
			for i := range g {
				g[i] = make([]float64, k)
				for j := range g[i] {
					g[i][j] = Dot(a[set[i]], a[set[j]])
				}
			}
			for _, e := range eigenvalues(g) {
				d = max(d, math.Abs(e-1))
			}
			return
		}
		for j := from; j < len(a); j++ {
			try(append(set[:len(set):len(set)], j), j+1)
		}
	}
	try(nil, 0)
	return d
}

// ex:cpsr-vector, the coherence in Section 10.4, and ex:cpsr-noise.
func TestVector(t *testing.T) {
	r := sparse.Rand(2026)
	x := r.Sparse(256, 8)
	a := Matrix(&r, 64, 256)
	y := Image(a, x)
	small := math.Inf(1)
	for _, v := range x {
		if v != 0 {
			small = min(small, math.Abs(v))
		}
	}
	if small <= 1.22 {
		t.Error("smallest entry", small)
	}

	v, w, most := solve(factor(a), y), make([]float64, 256), 0.0
	for j := range w {
		w[j] = Dot(a[j], v)
		most = max(most, math.Abs(w[j]))
	}
	if d := Distance(Image(a, w), y); d > 1e-12 {
		t.Error("least 2-norm: data differ by", d)
	}
	want(t, "error of the least 2-norm", norm(minus(w, x))/norm(x), 3, 0.906)
	want(t, "largest entry", most, 2, 0.46)
	if d := Distance(sparse.BasisPursuit(a, y), x); d > 1e-12 {
		t.Error("basis pursuit differs by", d)
	}

	// ex:cpsr-noise and Section 10.3: a lower bound for the constant of order 8.
	top, q := 0.0, sparse.Rand(1)
	for range 1000 {
		var set [][]float64
		for l, v := range q.Sparse(256, 8) {
			if v != 0 {
				set = append(set, a[l])
			}
		}
		g := make([][]float64, 8)
		for i := range g {
			g[i] = make([]float64, 8)
			for j := range g[i] {
				g[i][j] = Dot(set[i], set[j])
			}
		}
		for _, v := range eigenvalues(g) {
			top = max(top, v)
		}
	}
	if top < 2.1 {
		t.Error("largest eigenvalue in the search", top)
	}

	mu := 0.0
	for i := range a {
		for j := range i {
			mu = max(mu, math.Abs(Dot(a[i], a[j]))/norm(a[i])/norm(a[j]))
		}
	}
	want(t, "coherence", mu, 3, 0.568)
	want(t, "limit", (1+1/mu)/2, 2, 1.38)
	welch := math.Sqrt(192.0 / 64 / 255)
	want(t, "Welch", welch, 3, 0.108)
	if k := (1 + 1/welch) / 2; k <= 5 || k >= 6 {
		t.Error("limit from the Welch bound", k)
	}

	e := make([]float64, 64)
	for i := range e {
		e[i] = 0.05 * r.Normal()
		y[i] += e[i]
	}
	eps := norm(e)
	want(t, "eps", eps, 3, 0.368)
	z, l := Noisy(a, y, eps)
	want(t, "lambda", l, 4, 0.0866)
	want(t, "constraint", norm(minus(Image(a, z), y))-eps, 8, 0)
	want(t, "error", norm(minus(z, x)), 3, 0.771)
	want(t, "quotient", norm(minus(z, x))/eps, 1, 2.1)
	count, right, wrong := 0, math.Inf(1), 0.0
	var set [][]float64
	var on []float64
	for j := range z {
		if math.Abs(z[j]) > 1e-9 {
			count++
		}
		if x[j] != 0 {
			right = min(right, math.Abs(z[j]))
			set, on = append(set, a[j]), append(on, x[j])
		} else {
			wrong = max(wrong, math.Abs(z[j]))
		}
	}
	if count != 33 || right < 1 {
		t.Error("nonzero entries", count, "smallest right entry", right)
	}
	want(t, "right", right, 2, 1.00)
	want(t, "wrong", wrong, 2, 0.12)
	// Least squares on the support: the normal equations B^T B c = B^T y.
	h, b := make([][]complex128, 8), make([]complex128, 8)
	for i := range h {
		h[i], b[i] = make([]complex128, 8), complex(Dot(set[i], y), 0)
		for j := range h[i] {
			h[i][j] = complex(Dot(set[i], set[j]), 0)
		}
	}
	c, _ := gauss(h, b)
	want(t, "second step", norm(minus(sparse.Real(c), on)), 3, 0.171)
}

// ex:cpsr-tetrahedron, ex:cpsr-simplex and the exercises with small matrices.
func TestIsometry(t *testing.T) {
	s := 1 / math.Sqrt(3)
	a := [][]float64{{s, s, s}, {s, -s, -s}, {-s, s, -s}, {-s, -s, s}}
	for k, w := range []float64{0, 1. / 3, 2. / 3, 1} {
		want(t, "tetrahedron", isometry(a, k+1), 12, w)
	}
	for _, c := range a {
		for i := range c {
			c[i] /= 4
		}
	}
	want(t, "tetrahedron, scaled", isometry(a, 2), 12, 23./24)

	// The corners of a simplex: e_j minus the center, in the space R^11.
	b := make([][]float64, 11)
	for j := range b {
		b[j] = make([]float64, 11)
		for i := range b[j] {
			b[j][i] = -1. / 11 / math.Sqrt(10./11)
		}
		b[j][j] = 10. / 11 / math.Sqrt(10./11)
	}
	for k := 1; k <= 6; k++ {
		want(t, "simplex", isometry(b, k), 12, float64(k-1)/10)
	}

	h, c := []float64{2 / math.Sqrt(6), 1 / math.Sqrt(6), 1 / math.Sqrt(6)}, math.Sqrt(12./7)
	p := make([][]float64, 3)
	for j := range p {
		p[j] = make([]float64, 3)
		for i := range p[j] {
			p[j][i] = -c * h[i] * h[j]
		}
		p[j][j] += c
	}
	want(t, "projection", isometry(p, 2), 12, 5./7)
	if d := norm(minus(Image(p, []float64{1, 0, 0}), Image(p, []float64{0, -0.5, -0.5}))); d > 1e-15 {
		t.Error("the data differ by", d)
	}

	// exr:cpsr-double and prop:cpsr-coherence on a random matrix.
	r := sparse.Rand(5)
	q := Matrix(&r, 40, 10)
	if d2, d4 := isometry(q, 2), isometry(q, 4); d4 > 4*d2 || d4 < d2 {
		t.Error("orders 2 and 4", d2, d4)
	}
	for _, c := range q {
		n := norm(c)
		for i := range c {
			c[i] /= n
		}
	}
	if mu, d := isometry(q, 2), isometry(q, 4); d > 3*mu {
		t.Error("coherence", mu, d)
	}
}

// ex:cpsr-constants, ex:cpsr-rows, Section 10.7 and the numbers of the checks.
func TestNumbers(t *testing.T) {
	c0, c1 := Constants(0.2)
	want(t, "C0", c0, 4, 4.1877)
	want(t, "C1", c1, 4, 8.4728)
	want(t, "rho", 0.2*math.Sqrt2/0.8, 5, 0.35355)
	want(t, "least squares", 1/math.Sqrt(0.8), 3, 1.118)
	want(t, "check", c0*75/5, 1, 62.8)
	if c1*0.001 > 0.0085 {
		t.Error("error", c1)
	}
	want(t, "rows", math.Ceil(Rows(1./3, 16, 256, 0.01)), 0, 21777)
	want(t, "rows/N", 21777./256, 0, 85)
	want(t, "rows, best", math.Ceil(Rows(math.Sqrt2/2, 16, 256, 0.01)), 0, 4840)
	want(t, "rows, large", math.Ceil(Rows(1./3, 20, 1e6, 0.01)), 0, 61698)
	want(t, "eta", Rows(1./3, 16, 256, 1e-6)-Rows(1./3, 16, 256, 0.01), 1, 1989.4)
	want(t, "1/log 9", 1/math.Log(9), 3, 0.455)
	want(t, "lower", math.Ceil(Lower(10, 1e6)), 0, 47)
	want(t, "lower", math.Ceil(Lower(8, 256)), 0, 8)
	n := new(big.Int).Binomial(256, 8).Int64()
	if n != 409663695276000 {
		t.Error("supports", n)
	}
	want(t, "years", float64(n)/1e6/86400/365.25, 0, 13)
	want(t, "stability", 0.01/math.Sqrt(0.9), 4, 0.0105)
	want(t, "power", math.Pow(0.2, 9)*1e7, 1, 5.1)
	want(t, "scale", math.Sqrt(1.105), 4, 1.0512)
	want(t, "scaled delta", 0.21/2.21, 3, 0.095)
	want(t, "12 points", 2*math.Sin(math.Pi/24), 3, 0.261)
	want(t, "13 points", 2*math.Sin(math.Pi/26), 3, 0.241)
	want(t, "neighbors", 2*math.Sin(math.Pi/256), 3, 0.025)
	for _, c := range []struct{ k, m float64 }{{4, 20.6}, {8, 35.7}, {16, 60.4}} {
		want(t, "border", c.k*math.Log(math.E*256/c.k), 1, c.m)
	}
}

// ex:cpsr-prony, exr:cpsr-prony-hand and the table with noise.
func TestProny(t *testing.T) {
	zeros := func(y ...complex128) (s, w []complex128) {
		c, _ := gauss([][]complex128{{y[0], y[1]}, {y[1], y[2]}}, []complex128{-y[2], -y[3]})
		d := cmplx.Sqrt(c[1]*c[1] - 4*c[0])
		s = []complex128{(-c[1] - d) / 2, (-c[1] + d) / 2}
		w, _ = gauss([][]complex128{{1, 1}, {s[0], s[1]}}, []complex128{y[0], y[1]})
		return s, w
	}
	check := func(d int, y []complex128, v ...float64) {
		t.Helper()
		s, w := zeros(y...)
		for i, z := range append(s, w...) {
			e := d
			if i > 1 && d == 5 {
				e = 4 // the text prints the weights with 4 decimal places
			}
			want(t, "zero or weight", real(z), e, v[i])
		}
	}
	check(12, []complex128{5, -0.5, 2.75, -1.625}, -1, 0.5, 2, 3)
	check(5, []complex128{5, -0.5, 2.75, -1.615}, -0.99778, 0.50148, 2.0059, 2.9941)
	check(12, []complex128{3, 5, 9, 17}, 1, 2, 1, 2)
	x := Prony([]complex128{3, 5, 9, 17}, []complex128{-1, 0, 1, 2, 3}, 2)
	for l, w := range []complex128{0, 0, 1, 2, 0} {
		if cmplx.Abs(x[l]-w) > 1e-12 {
			t.Error("Prony by hand", x)
		}
	}
	// One nonzero entry with k = 2: the matrix H_2 is singular.
	if x := Prony([]complex128{4, 12, 36, 108}, []complex128{1, 2, 3}, 2); cmplx.Abs(x[2]-4) > 1e-12 || x[0] != 0 || x[1] != 0 {
		t.Error("one entry", x)
	}

	node := make([]complex128, 256)
	for l := range node {
		node[l] = cmplx.Rect(1, -2*math.Pi*float64(l)/256)
	}
	for _, c := range []struct {
		s     float64
		right int
	}{{0, 200}, {1e-9, 196}, {1e-6, 145}, {1e-4, 72}, {1e-2, 4}} {
		r, right, near, next := sparse.Rand(1), 0, 0, 0
		for range 200 {
			x := r.Sparse(256, 8)
			y := make([]complex128, 16)
			for i := range y {
				for l, v := range x {
					y[i] += complex(v, 0) * node[l*i%256]
				}
				y[i] += complex(c.s*r.Normal(), c.s*r.Normal())
			}
			gap, last := 256, -1
			for l := range 512 {
				if x[l%256] != 0 {
					if last >= 0 {
						gap = min(gap, l-last)
					}
					last = l
				}
			}
			if gap <= 8 {
				near++
			}
			if gap == 1 {
				next++
			}
			same := true
			for l, v := range Prony(y, node, 8) {
				same = same && (v != 0) == (x[l] != 0)
			}
			if same {
				right++
			}
		}
		if c.s == 0 && (near != 178 || next != 44) {
			t.Error("vectors with near entries", near, next)
		}
		if right != c.right {
			t.Errorf("noise %g: %d right supports, want %d", c.s, right, c.right)
		}
	}
}

// ex:cpsr-rows: the experiment with basis pursuit.
func TestPursuit(t *testing.T) {
	for i, w := range []int{0, 2, 43, 140, 195, 200, 200} {
		m := 16 + 8*i
		if m > 32 && !all {
			continue
		}
		if c := Count(1, m, 256, 8, 200, sparse.BasisPursuit); c != w {
			t.Errorf("m = %d: %d vectors, want %d", m, c, w)
		}
	}
}

// ex:cpsr-one-entry, and alg:cpsr-basis-pursuit against a search over all sets
// of m columns: a vector of smallest 1-norm is among the basic solutions.
func TestSearch(t *testing.T) {
	r := sparse.Rand(8)
	for range 20 {
		a := Matrix(&r, 5, 12)
		y := Image(a, r.Sparse(12, 3))
		best, least := make([]float64, 12), math.Inf(1)
		for set := range 1 << 12 {
			if bits.OnesCount(uint(set)) != 5 {
				continue
			}
			var on []int
			for j := range 12 {
				if set>>j&1 == 1 {
					on = append(on, j)
				}
			}
			h, b := make([][]complex128, 5), sparse.Complex(y)
			for i := range h {
				for _, j := range on {
					h[i] = append(h[i], complex(a[j][i], 0))
				}
			}
			c, ok := gauss(h, b)
			if !ok {
				continue
			}
			z, one := make([]float64, 12), 0.0
			for i, j := range on {
				z[j] = real(c[i])
				one += math.Abs(z[j])
			}
			if one < least {
				best, least = z, one
			}
		}
		if d := Distance(sparse.BasisPursuit(a, y), best); d > 1e-9 {
			t.Error("simplex method: difference", d)
		}
		if d := Distance(Splitting(a, y, 1, 20000), best); d > 1e-6 {
			t.Error("splitting: difference", d)
		}
	}
	a := [][]float64{{1, 1}, {1, 2}, {1, 3}}
	if u, v := Image(a, []float64{0, 2, 0}), Image(a, []float64{1, 0, 1}); Distance(u, v) != 0 || u[1]/u[0] != 2 {
		t.Error("one entry", u, v)
	}
}

// exr:cpsr-compute: the smallest even m that recovers half of the vectors.
func TestHalf(t *testing.T) {
	for _, c := range []struct{ k, m, before, at int }{{4, 22, 76, 101}, {8, 38, 92, 124}, {16, 60, 72, 106}} {
		if c.k > 4 && !all {
			continue
		}
		for m := 2; m <= c.m; m += 2 {
			if m < c.m-2 && !all {
				continue
			}
			n := Count(1, m, 256, c.k, 200, sparse.BasisPursuit)
			if (n >= 100) != (m == c.m) || m == c.m && n != c.at || m == c.m-2 && n != c.before {
				t.Errorf("k = %d, m = %d: %d vectors", c.k, m, n)
			}
		}
	}
}

// Section 10.8: the count for the splitting.
func TestSplitting(t *testing.T) {
	for _, c := range []struct{ steps, found int }{{200, 13}, {1000, 20}} {
		if c.steps > 200 && !all {
			continue
		}
		n := Count(1, 64, 256, 8, 20, func(a [][]float64, y []float64) []float64 {
			return Splitting(a, y, 1, c.steps)
		})
		if n != c.found {
			t.Errorf("%d steps: %d vectors, want %d", c.steps, n, c.found)
		}
	}
}

// ex:cpsr-hard, and thm:cpsr-hard-thresholding on a small matrix.
func TestThreshold(t *testing.T) {
	for i, w := range []int{5, 118, 197, 199, 200} {
		if !all {
			break
		}
		n := Count(1, 64+32*i, 256, 8, 200, func(a [][]float64, y []float64) []float64 {
			return Threshold(a, y, 8, 300)
		})
		if n != w {
			t.Errorf("m = %d: %d vectors, want %d", 64+32*i, n, w)
		}
	}

	r := sparse.Rand(3)
	a := Matrix(&r, 200, 12)
	d3, d2 := isometry(a, 3), isometry(a, 2)
	if d3 >= 0.5 {
		t.Fatal("constant", d3)
	}
	x, e := r.Sparse(12, 1), make([]float64, 200)
	y := Image(a, x)
	for i := range e {
		e[i] = 0.01 * r.Normal()
		y[i] += e[i]
	}
	old := norm(x)
	for n := 1; n <= 20; n++ {
		now := norm(minus(Threshold(a, y, 1, n), x))
		if now > 2*d3*old+2*math.Sqrt(1+d2)*norm(e)+1e-12 {
			t.Error("step", n, "error", now)
		}
		old = now
	}
}
