package tria

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
	"github.com/tamnd/math3-handbook/examples/A10/lexh"
)

func mod(a, p int64) int64 { return (a%p + p) % p }

// kernel returns a basis of the vectors x of length n with m x = 0 over the
// field with p elements, where p is a prime.
func kernel(m Matrix, n int, p int64) [][]int64 {
	a := chcx.Zero(len(m), n)
	for i := range m {
		for j := range m[i] {
			a[i][j] = mod(m[i][j], p)
		}
	}
	pivot := map[int]int{} // column -> row
	row := 0
	for col := 0; col < n && row < len(a); col++ {
		k := row
		for k < len(a) && a[k][col] == 0 {
			k++
		}
		if k == len(a) {
			continue
		}
		a[row], a[k] = a[k], a[row]
		inv := int64(1)
		for mod(inv*a[row][col], p) != 1 {
			inv++
		}
		for j := range a[row] {
			a[row][j] = mod(inv*a[row][j], p)
		}
		for i := range a {
			if c := a[i][col]; i != row && c != 0 {
				for j := range a[i] {
					a[i][j] = mod(a[i][j]-c*a[row][j], p)
				}
			}
		}
		pivot[col] = row
		row++
	}
	var basis [][]int64
	for col := 0; col < n; col++ {
		if _, ok := pivot[col]; ok {
			continue
		}
		v := make([]int64, n)
		v[col] = 1
		for c, r := range pivot {
			v[c] = mod(-a[r][col], p)
		}
		basis = append(basis, v)
	}
	return basis
}

func combine(r *rand.Rand, basis [][]int64, n int, p int64) []int64 {
	v := make([]int64, n)
	for _, b := range basis {
		c := r.Int63n(p)
		for j := range v {
			v[j] = mod(v[j]+c*b[j], p)
		}
	}
	return v
}

// randomComplex returns a complex with terms in the degrees 0, ..., n-1 of
// dimension at most size. The columns of each differential are random
// elements of the kernel of the next one.
func randomComplex(r *rand.Rand, n, size int, p int64) chcx.Complex {
	c := chcx.Complex{Dims: make([]int, n), Diff: make([]Matrix, n-1)}
	for i := range c.Dims {
		c.Dims[i] = r.Intn(size + 1)
	}
	for i := n - 2; i >= 0; i-- {
		rows := c.Dims[i+1]
		var next Matrix
		if i+1 < n-1 {
			next = c.Diff[i+1]
		}
		basis := kernel(next, rows, p)
		d := chcx.Zero(rows, c.Dims[i])
		for col := 0; col < c.Dims[i]; col++ {
			for k, x := range combine(r, basis, rows, p) {
				d[k][col] = x
			}
		}
		c.Diff[i] = d
	}
	return c
}

// randomMorphism returns a random element of the space of the morphisms
// a -> b of complexes with terms in the degrees 0, ..., n-1.
func randomMorphism(r *rand.Rand, a, b chcx.Complex, p int64) func(int) Matrix {
	n := len(a.Dims)
	start := make([]int, n+1)
	for i := 0; i < n; i++ {
		start[i+1] = start[i] + b.Dim(i)*a.Dim(i)
	}
	at := func(i, row, col int) int { return start[i] + row*a.Dim(i) + col }
	var eq Matrix
	for i := 0; i+1 < n; i++ {
		for row := 0; row < b.Dim(i+1); row++ {
			for col := 0; col < a.Dim(i); col++ {
				e := make([]int64, start[n])
				for k := 0; k < b.Dim(i); k++ {
					e[at(i, k, col)] += b.D(i)[row][k]
				}
				for k := 0; k < a.Dim(i+1); k++ {
					e[at(i+1, row, k)] -= a.D(i)[k][col]
				}
				eq = append(eq, e)
			}
		}
	}
	v := combine(r, kernel(eq, start[n], p), start[n], p)
	return func(i int) Matrix {
		m := chcx.Zero(b.Dim(i), a.Dim(i))
		for row := range m {
			for col := range m[row] {
				m[row][col] = v[at(i, row, col)]
			}
		}
		return m
	}
}

// same says if a = c b over the field with p elements.
func same(a Matrix, c int64, b Matrix, p int64) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if len(a[i]) != len(b[i]) {
			return false
		}
		for j := range a[i] {
			if mod(a[i][j]-c*b[i][j], p) != 0 {
				return false
			}
		}
	}
	return true
}

func sum(a, b Matrix, c int64) Matrix {
	s := chcx.Scale(1, a)
	for i := range s {
		for j := range s[i] {
			s[i][j] += c * b[i][j]
		}
	}
	return s
}

func TestOctahedron(t *testing.T) {
	r := rand.New(rand.NewSource(11))
	mul := chcx.Mul
	nonzero := 0
	for k := 0; k < 500; k++ {
		p := []int64{2, 3, 5}[k%3]
		x, y, z := randomComplex(r, 3, 3, p), randomComplex(r, 3, 3, p), randomComplex(r, 3, 3, p)
		u, v := randomMorphism(r, x, y, p), randomMorphism(r, y, z, p)
		o := New(x, y, z, u, v)
		for i := -4; i <= 4; i++ {
			P, R, Q, C := o.P.Dim(i), o.R.Dim(i), o.Q.Dim(i), o.C.Dim(i)
			check := func(name string, a Matrix, c int64, b Matrix) {
				if !same(a, c, b, p) {
					t.Fatalf("pair %d, degree %d: %s fails", k, i, name)
				}
			}
			check("dd = 0 on P", mul(o.P.D(i+1), o.P.D(i), P), 0, chcx.Zero(o.P.Dim(i+2), P))
			check("dd = 0 on R", mul(o.R.D(i+1), o.R.D(i), R), 0, chcx.Zero(o.R.Dim(i+2), R))
			check("dd = 0 on C", mul(o.C.D(i+1), o.C.D(i), C), 0, chcx.Zero(o.C.Dim(i+2), C))
			check("fd = df", mul(o.F(i+1), o.P.D(i), P), 1, mul(o.R.D(i), o.F(i), P))
			check("gd = dg", mul(o.G(i+1), o.R.D(i), R), 1, mul(o.Q.D(i), o.G(i), R))
			check("hd = dh", mul(o.H(i+1), o.Q.D(i), Q), -1, mul(o.P.D(i+1), o.H(i), Q))
			check("psi d = d psi", mul(o.Psi(i+1), o.C.D(i), C), 1, mul(o.Q.D(i), o.Psi(i), C))
			check("sigma d = d sigma", mul(o.Sigma(i+1), o.Q.D(i), Q), 1, mul(o.C.D(i), o.Sigma(i), Q))

			iP, pP := lexh.Iota(x, y, i), lexh.Pi(x, y, i)
			iR, pR := lexh.Iota(x, z, i), lexh.Pi(x, z, i)
			iQ, pQ := lexh.Iota(y, z, i), lexh.Pi(y, z, i)
			check("fi = kv", mul(o.F(i), iP, y.Dim(i)), 1, mul(iR, v(i), y.Dim(i)))
			check("rf = p", mul(pR, o.F(i), P), 1, pP)
			check("gk = j", mul(o.G(i), iR, z.Dim(i)), 1, iQ)
			check("qg = u[1]r", mul(pQ, o.G(i), R), 1, mul(u(i+1), pR, R))
			check("h = i[1]q", o.H(i), 1, mul(lexh.Iota(x, y, i+1), pQ, Q))

			check("psi iota = g", mul(o.Psi(i), lexh.Iota(o.P, o.R, i), R), 1, o.G(i))
			check("pi sigma = h", mul(lexh.Pi(o.P, o.R, i), o.Sigma(i), Q), 1, o.H(i))
			check("psi sigma = 1", mul(o.Psi(i), o.Sigma(i), Q), 1, chcx.Identity(Q))
			check("1 - sigma psi = dS + Sd",
				sum(chcx.Identity(C), mul(o.Sigma(i), o.Psi(i), C), -1), 1,
				sum(mul(o.C.D(i-1), o.S(i), C), mul(o.S(i+1), o.C.D(i), C), 1))
			if !same(chcx.Zero(C, C), 1, sum(chcx.Identity(C), mul(o.Sigma(i), o.Psi(i), C), -1), p) {
				nonzero++
			}
		}
	}
	if nonzero < 500 {
		t.Errorf("sigma psi is not 1 in %d degrees only", nonzero)
	}
}

// cohomologyRank returns the rank of the map that f makes from ker d to the
// quotient of the target by the image of e.
func cohomologyRank(f, d, e Matrix, source, target int, p int64) int {
	z := kernel(d, source, p)
	both := chcx.Zero(target, len(z))
	for i := range both {
		for j := range z {
			for k := range z[j] {
				both[i][j] += f[i][k] * z[j][k]
			}
		}
		both[i] = append(both[i], e[i]...)
	}
	return chcx.RankMod(both, p) - chcx.RankMod(e, p)
}

func TestSearch(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	const pairs = 2000
	count := 0
	for k := 0; k < pairs; k++ {
		x, y, z := randomComplex(r, 2, 2, 2), randomComplex(r, 2, 2, 2), randomComplex(r, 2, 2, 2)
		o := New(x, y, z, randomMorphism(r, x, y, 2), randomMorphism(r, y, z, 2))
		h := func(c chcx.Complex, i int) int {
			return c.Dim(i) - chcx.RankMod(c.D(i), 2) - chcx.RankMod(c.D(i-1), 2)
		}
		found := false
		for i := -3; i <= 3; i++ {
			f := cohomologyRank(o.F(i), o.P.D(i), o.R.D(i-1), o.P.Dim(i), o.R.Dim(i), 2)
			g := cohomologyRank(o.G(i), o.R.D(i), o.Q.D(i-1), o.R.Dim(i), o.Q.Dim(i), 2)
			c := cohomologyRank(o.H(i), o.Q.D(i), o.P.D(i), o.Q.Dim(i), o.P.Dim(i+1), 2)
			next := cohomologyRank(o.F(i+1), o.P.D(i+1), o.R.D(i), o.P.Dim(i+1), o.R.Dim(i+1), 2)
			if f+g != h(o.R, i) || g+c != h(o.Q, i) || c+next != h(o.P, i+1) {
				t.Fatalf("pair %d: the sequence is not exact near degree %d", k, i)
			}
			found = found || c > 0
		}
		if found {
			count++
		}
	}
	t.Logf("h is not 0 in cohomology for %d of %d pairs", count, pairs)
	if count != 1126 {
		t.Errorf("the text prints 1126, the search gives %d", count)
	}
}
