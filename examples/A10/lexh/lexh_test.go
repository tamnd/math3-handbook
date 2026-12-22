package lexh

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

func cx(low int, dims []int, d ...Matrix) chcx.Complex {
	return chcx.Complex{Low: low, Dims: dims, Diff: d}
}

func reduced(m Matrix, p int64) Matrix {
	r := chcx.Scale(1, m)
	for _, row := range r {
		for j := range row {
			row[j] = mod(row[j], p)
		}
	}
	return r
}

func mul(a, b Matrix, cols int, p int64) Matrix { return reduced(chcx.Mul(a, b, cols), p) }

// invertible returns a random invertible matrix of size n and its inverse.
func invertible(r *rand.Rand, n int, p int64) (Matrix, Matrix) {
	m, inv := chcx.Identity(n), chcx.Identity(n)
	for k := 0; k < 4*n && n > 1; k++ {
		i, j := r.Intn(n), r.Intn(n)
		if i == j {
			continue
		}
		c := r.Int63n(p)
		for t := 0; t < n; t++ {
			m[i][t] = mod(m[i][t]+c*m[j][t], p)       // row i += c row j
			inv[t][j] = mod(inv[t][j]-c*inv[t][i], p) // column j -= c column i
		}
	}
	return m, inv
}

// randomComplex returns a complex over the field with p elements with terms
// in the degrees 0 to 3.
func randomComplex(r *rand.Rand, p int64) chcx.Complex {
	n := 4
	c := chcx.Complex{Dims: make([]int, n)}
	for i := range c.Dims {
		c.Dims[i] = r.Intn(4)
	}
	used := 0 // basis vectors of the term that are images
	_, inv := invertible(r, c.Dims[0], p)
	for i := 0; i+1 < n; i++ {
		d := chcx.Zero(c.Dims[i+1], c.Dims[i])
		k := 0
		for used+k < c.Dims[i] && k < c.Dims[i+1] && r.Intn(3) > 0 {
			d[k][used+k] = 1
			k++
		}
		b2, i2 := invertible(r, c.Dims[i+1], p)
		c.Diff = append(c.Diff, mul(mul(b2, d, c.Dims[i], p), inv, c.Dims[i], p))
		inv, used = i2, k
	}
	return c
}

// randomSequence returns a short exact sequence A -> B -> C with random A and
// C. In a basis of B it is the split one, and the differential of B has a
// random component from C to A[1].
func randomSequence(r *rand.Rand, p int64) (Sequence, map[int]Matrix) {
	a, c := randomComplex(r, p), randomComplex(r, p)
	theta := randomCocycle(r, a, c, p)
	s := Sequence{A: a, C: c, F: map[int]Matrix{}, G: map[int]Matrix{}}
	s.B = chcx.Complex{Low: 0}
	n := len(a.Dims)
	_, inv := invertible(r, a.Dims[0]+c.Dims[0], p)
	base := invert(inv, p)
	for i := 0; i < n; i++ {
		da, dc := a.Dim(i), c.Dim(i)
		f, g := chcx.Zero(da+dc, da), chcx.Zero(dc, da+dc)
		put(f, 0, 0, 1, chcx.Identity(da))
		put(g, 0, da, 1, chcx.Identity(dc))
		s.F[i] = mul(base, f, da, p)
		s.G[i] = mul(g, inv, da+dc, p)
		s.B.Dims = append(s.B.Dims, da+dc)
		if i == n-1 {
			break
		}
		d := chcx.Zero(a.Dim(i+1)+c.Dim(i+1), da+dc)
		put(d, 0, 0, 1, a.D(i))
		put(d, 0, da, 1, theta[i])
		put(d, a.Dim(i+1), da, 1, c.D(i))
		b2, i2 := invertible(r, a.Dim(i+1)+c.Dim(i+1), p)
		s.B.Diff = append(s.B.Diff, mul(mul(b2, d, da+dc, p), inv, da+dc, p))
		base, inv = b2, i2
	}
	s.F[-1], s.G[-1] = Matrix{}, Matrix{}
	s.F[n], s.G[n] = Matrix{}, Matrix{}
	return s, theta
}

func invert(m Matrix, p int64) Matrix {
	n := len(m)
	r := chcx.Zero(n, n)
	for j := 0; j < n; j++ {
		e := make([]int64, n)
		e[j] = 1
		x, ok := Solve(m, e, p)
		if !ok {
			panic("lexh: the matrix is not invertible")
		}
		for i := range x {
			r[i][j] = x[i]
		}
	}
	return r
}

// randomCocycle returns random matrices theta[i] from C^i to A^(i+1) with
// d theta + theta d = 0. They are a random element of the kernel of a linear
// map.
func randomCocycle(r *rand.Rand, a, c chcx.Complex, p int64) map[int]Matrix {
	n := len(a.Dims)
	start := make([]int, n+1)
	for i := 0; i < n; i++ {
		start[i+1] = start[i] + a.Dim(i+1)*c.Dim(i)
	}
	at := func(i, row, col int) int { return start[i] + row*c.Dim(i) + col }
	var eq Matrix
	for i := 0; i < n; i++ {
		for row := 0; row < a.Dim(i+2); row++ {
			for col := 0; col < c.Dim(i); col++ {
				e := make([]int64, start[n])
				for k := 0; k < a.Dim(i+1); k++ {
					e[at(i, k, col)] += a.D(i + 1)[row][k]
				}
				for k := 0; k < c.Dim(i+1); k++ {
					e[at(i+1, row, k)] += c.D(i)[k][col]
				}
				eq = append(eq, e)
			}
		}
	}
	v := make([]int64, start[n])
	for _, z := range kernel(eq, start[n], p) {
		x := r.Int63n(p)
		for j := range v {
			v[j] = mod(v[j]+x*z[j], p)
		}
	}
	theta := map[int]Matrix{}
	for i := 0; i < n; i++ {
		theta[i] = chcx.Zero(a.Dim(i+1), c.Dim(i))
		for row := range theta[i] {
			for col := range theta[i][row] {
				theta[i][row][col] = v[at(i, row, col)]
			}
		}
	}
	return theta
}

func isComplex(c chcx.Complex, p int64) bool {
	for i := c.Low; i < c.High(); i++ {
		if !chcx.IsZero(mul(c.D(i+1), c.D(i), c.Dim(i), p)) {
			return false
		}
	}
	return true
}

func betti(c chcx.Complex, i int, p int64) int {
	return c.Dim(i) - chcx.RankMod(c.D(i), p) - chcx.RankMod(c.D(i-1), p)
}

// exactAt tests u v = 0 and rank v + rank u = dim for v into and u out of a
// space of dimension dim.
func exactAt(v, u Matrix, dim, cols int, p int64) bool {
	return chcx.IsZero(mul(u, v, cols, p)) && chcx.RankMod(v, p)+chcx.RankMod(u, p) == dim
}

func TestLongExact(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	nonzero := 0
	for k := 0; k < 500; k++ {
		p := []int64{2, 3, 5, 7}[k%4]
		s, theta := randomSequence(r, p)
		if !isComplex(s.A, p) || !isComplex(s.B, p) || !isComplex(s.C, p) {
			t.Fatal("the test data are not complexes")
		}
		for i := 0; i < 4; i++ {
			if !chcx.Equal(mul(s.F[i+1], s.A.D(i), s.A.Dim(i), p), mul(s.B.D(i), s.F[i], s.A.Dim(i), p)) ||
				!chcx.Equal(mul(s.G[i+1], s.B.D(i), s.B.Dim(i), p), mul(s.C.D(i), s.G[i], s.B.Dim(i), p)) {
				t.Fatal("the test data are not morphisms")
			}
		}
		for i := 0; i < 4; i++ {
			ha, hb, hc := betti(s.A, i, p), betti(s.B, i, p), betti(s.C, i, p)
			f := Induced(s.A, s.B, s.F[i], i, p)
			g := Induced(s.B, s.C, s.G[i], i, p)
			before, d := Delta(s, i-1, p), Delta(s, i, p)
			if !exactAt(before, f, ha, betti(s.C, i-1, p), p) || !exactAt(f, g, hb, ha, p) ||
				!exactAt(g, d, hc, hb, p) {
				t.Fatalf("sequence %d is not exact in degree %d", k, i)
			}
			if !chcx.IsZero(d) {
				nonzero++
			}
			// thm:lexh-split-cone, part 1.
			if !chcx.Equal(d, Induced(s.C, chcx.Shift(s.A, 1), theta[i], i, p)) {
				t.Fatalf("sequence %d: theta does not give delta in degree %d", k, i)
			}
		}
	}
	if nonzero < 100 {
		t.Errorf("only %d connecting morphisms are not zero", nonzero)
	}
}

// phi is the matrix of cone(f) -> C, (a, b) -> g b, in degree i.
func phi(s Sequence, i int) Matrix {
	m := chcx.Zero(s.C.Dim(i), s.A.Dim(i+1)+s.B.Dim(i))
	put(m, 0, s.A.Dim(i+1), 1, s.G[i])
	return m
}

func TestTriangleSign(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	differ := 0
	for k := 0; k < 300; k++ {
		p := []int64{3, 5}[k%2]
		s, _ := randomSequence(r, p)
		f := func(i int) Matrix { return s.F[i] }
		cone := Cone(s.A, s.B, f)
		if !isComplex(cone, p) {
			t.Fatal("the cone is not a complex")
		}
		shift := chcx.Shift(s.A, 1)
		for i := -1; i < 4; i++ {
			n := betti(cone, i, p)
			h := Induced(cone, s.C, phi(s, i), i, p)
			if n != betti(s.C, i, p) || chcx.RankMod(h, p) != n {
				t.Fatalf("sequence %d: phi is not an isomorphism in degree %d", k, i)
			}
			left := mul(Delta(s, i, p), h, n, p)
			right := Induced(cone, shift, Pi(s.A, s.B, i), i, p)
			if !chcx.Equal(left, reduced(chcx.Scale(-1, right), p)) {
				t.Fatalf("sequence %d: the sign is wrong in degree %d", k, i)
			}
			if !chcx.Equal(left, right) {
				differ++
			}
			// prop:lexh-cone-sequence: the connecting morphism is H(f).
			c := Sequence{A: s.B, B: cone, C: shift, F: map[int]Matrix{}, G: map[int]Matrix{}}
			for _, j := range []int{i, i + 1} {
				c.F[j], c.G[j] = Iota(s.A, s.B, j), Pi(s.A, s.B, j)
			}
			if !chcx.Equal(Delta(c, i, p), Induced(s.A, s.B, s.F[i+1], i+1, p)) {
				t.Fatalf("sequence %d: the cone sequence does not give H(f) in degree %d", k, i)
			}
		}
	}
	if differ == 0 {
		t.Error("the sign was never visible")
	}
}

func TestSmallExamples(t *testing.T) {
	// ex:lexh-sign over the field with three elements.
	s := Sequence{A: cx(1, []int{1}), B: cx(0, []int{1, 1}, Matrix{{1}}), C: cx(0, []int{1}),
		F: map[int]Matrix{0: {{}}, 1: {{1}}}, G: map[int]Matrix{0: {{1}}, 1: {}}}
	if d := Delta(s, 0, 3); !chcx.Equal(d, Matrix{{1}}) {
		t.Errorf("ex:lexh-sign: delta = %v", d)
	}
	// Item 2 of ex:lexh-cones and exr:lexh-realize, part 3.
	six := Cone(cx(0, []int{1}), cx(0, []int{1}), func(i int) Matrix {
		if i == 0 {
			return Matrix{{6}}
		}
		return Matrix{}
	})
	h, err := chcx.Cohomology(six)
	if err != nil || h[-1].Rank != 0 || h[0].Rank != 0 || len(h[0].Torsion) != 1 || h[0].Torsion[0] != 6 {
		t.Errorf("the cone of 6 has the cohomology %v, %v", h, err)
	}
	// Part 3 of exr:lexh-realize, where Z/2 in degree 0 is Z -> Z in the
	// degrees -1 and 0. The basis of B^0 is the one of Z, then the one of A^0.
	a := cx(0, []int{1, 1}, Matrix{{4}})
	b := cx(-1, []int{1, 2, 1}, Matrix{{2}, {0}}, Matrix{{0, 4}})
	h, err = chcx.Cohomology(Cone(a, b, func(i int) Matrix {
		return map[int]Matrix{-1: {{}}, 0: {{1}, {2}}, 1: {{2}}, 2: {}}[i]
	}))
	if err != nil {
		t.Fatal(err)
	}
	if h[-1].Rank+len(h[-1].Torsion) != 0 || len(h[0].Torsion) != 1 || h[0].Torsion[0] != 4 ||
		len(h[1].Torsion) != 1 || h[1].Torsion[0] != 2 {
		t.Errorf("exr:lexh-realize has the cohomology %v", h)
	}
}

func TestBockstein(t *testing.T) {
	// ex:lexh-four and its companion.
	for m, want := range map[int64]int64{4: 0, 2: 1} {
		if b := Bockstein(cx(0, []int{1, 1}, Matrix{{m}}), 0, 2); mod(b[0][0], 2) != want {
			t.Errorf("Z -%d-> Z has beta = %v", m, b)
		}
	}
	// eq:lexh-plane: chain degrees 2, 1, 0 are the degrees -2, -1, 0.
	plane := cx(-2, []int{1, 1, 1}, Matrix{{2}}, Matrix{{0}})
	for i := -2; i <= 0; i++ {
		if betti(plane, i, 2) != 1 {
			t.Errorf("the homology of the opening modulo 2 is wrong in degree %d", i)
		}
	}
	r := rand.New(rand.NewSource(4))
	seen := 0
	for k := 0; k < 300; k++ {
		c := randomFree(r)
		h, err := chcx.Cohomology(c)
		if err != nil {
			t.Fatal(err)
		}
		for _, p := range []int64{2, 3} {
			for i := c.Low; i <= c.High(); i++ {
				b := Bockstein(c, i, p)
				n := betti(c, i, p)
				if !chcx.IsZero(mul(Bockstein(c, i+1, p), b, n, p)) {
					t.Fatal("beta beta is not 0")
				}
				summands, dim := 0, h[i].Rank
				for _, x := range h[i+1].Torsion {
					if x%p == 0 {
						dim++
						if x/p%p != 0 {
							summands++
						}
					}
				}
				for _, x := range h[i].Torsion {
					if x%p == 0 {
						dim++
					}
				}
				if n != dim {
					t.Fatalf("H^%d modulo %d has the dimension %d, not %d", i, p, n, dim)
				}
				if rank := chcx.RankMod(b, p); rank != summands {
					t.Fatalf("beta has the rank %d in degree %d, not %d", rank, i, summands)
				}
				seen += summands
			}
		}
	}
	if seen < 50 {
		t.Errorf("only %d summands of prime order", seen)
	}
}

// randomFree returns a complex of free groups with small entries. It changes
// the bases of a sum of complexes Z and Z -> Z.
func randomFree(r *rand.Rand) chcx.Complex {
	n := 4
	c := chcx.Complex{Dims: make([]int, n)}
	var pairs [3][]int64
	for i := range pairs {
		for k := r.Intn(3); k > 0; k-- {
			pairs[i] = append(pairs[i], []int64{1, 2, 3, 4, 6, 9, 12}[r.Intn(7)])
		}
	}
	free := make([]int, n)
	for i := range free {
		free[i] = r.Intn(2)
		c.Dims[i] = free[i]
		if i > 0 {
			c.Dims[i] += len(pairs[i-1])
		}
		if i < 3 {
			c.Dims[i] += len(pairs[i])
		}
	}
	in := 0 // the basis of a term: targets, then sources, then the free part
	inv := chcx.Identity(c.Dims[0])
	for i := 0; i < 3; i++ {
		d := chcx.Zero(c.Dims[i+1], c.Dims[i])
		for k, m := range pairs[i] {
			d[k][in+k] = m
		}
		b := chcx.Identity(c.Dims[i+1])
		binv := chcx.Identity(c.Dims[i+1])
		for t := 0; t < 3 && len(b) > 1; t++ {
			x, y := r.Intn(len(b)), r.Intn(len(b))
			if x == y {
				continue
			}
			for k := range b {
				b[x][k] += b[y][k]
				binv[k][y] -= binv[k][x]
			}
		}
		c.Diff = append(c.Diff, chcx.Mul(chcx.Mul(b, d, c.Dims[i]), inv, c.Dims[i]))
		inv, in = binv, len(pairs[i])
	}
	return c
}

func TestCircle(t *testing.T) {
	// ex:lexh-circle modulo 5, with the degrees -1 and 0. The bases are
	// e01, e12, e02 and v0, v1, v2, and the terms of B + C are A' then A''.
	const p = 5
	k := cx(-1, []int{3, 3}, Matrix{{-1, 0, -1}, {1, -1, 0}, {0, 1, 1}})
	inter := cx(0, []int{2})
	sum := cx(-1, []int{3, 5}, Matrix{{-1, 0, 0}, {1, -1, 0}, {0, 1, 0}, {0, 0, -1}, {0, 0, 1}})
	s := Sequence{A: inter, B: sum, C: k,
		F: map[int]Matrix{-1: {{}, {}, {}}, 0: {{1, 0}, {0, 0}, {0, 1}, {1, 0}, {0, 1}}, 1: {}},
		G: map[int]Matrix{-1: {{1, 0, 0}, {0, 1, 0}, {0, 0, -1}},
			0: {{1, 0, 0, -1, 0}, {0, 1, 0, 0, 0}, {0, 0, 1, 0, -1}}, 1: {}}}
	z := Basis(k, -1, p)
	if len(z) != 1 {
		t.Fatalf("H_1 of the circle has the basis %v", z)
	}
	// Scale so that z = e01 + e12 - e02.
	c := inverse(z[0][0], p)
	d := Delta(s, -1, p)
	if mod(c*z[0][2], p) != p-1 || mod(c*d[0][0], p) != p-1 || mod(c*d[1][0], p) != 1 {
		t.Errorf("delta of the circle is %v for z = %v", d, z)
	}
}
