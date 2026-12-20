package morita

import (
	"math/rand/v2"
	"strings"
	"testing"
)

func randMat(r *rand.Rand, p, a, b int) Mat {
	m := Zero(a, b)
	for i := range m {
		for j := range m[i] {
			m[i][j] = r.IntN(p)
		}
	}
	return m
}

func randModule(r *rand.Rand, p, d, s int) Module {
	m := Module{P: p, D: d}
	for range s {
		m.Gens = append(m.Gens, randMat(r, p, d, d))
	}
	return m
}

// randInvertible returns a random invertible matrix and its inverse.
func randInvertible(r *rand.Rand, p, d int) (Mat, Mat) {
	for {
		q := randMat(r, p, d, d)
		if Rank(p, q) == d {
			inv, err := solve(p, q, Ident(d))
			if err != nil {
				panic(err)
			}
			return q, inv
		}
	}
}

// conjugate returns the module N with the action moved by q: each matrix X
// becomes q X q^{-1}.
func conjugate(m MatModule, q, qi Mat) MatModule {
	p := m.P
	c := MatModule{P: p, N: m.N, D: m.D}
	c.E = make([][]Mat, m.N)
	for i := range m.N {
		c.E[i] = make([]Mat, m.N)
		for j := range m.N {
			c.E[i][j] = Mul(p, Mul(p, q, m.E[i][j]), qi)
		}
	}
	for _, t := range m.Gens {
		c.Gens = append(c.Gens, Mul(p, Mul(p, q, t), qi))
	}
	return c
}

// TestCornerOfColumns checks that E_11 M^n is M again: the corner of the
// columns has the actions of M in the basis of the first entries.
func TestCornerOfColumns(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 14))
	for _, p := range []int{2, 3, 5, 7} {
		for n := 1; n <= 3; n++ {
			m := randModule(r, p, 1+r.IntN(3), 2)
			c := Columns(m, n)
			if err := c.Check(); err != nil {
				t.Fatalf("p=%d n=%d: %v", p, n, err)
			}
			g, b, err := Corner(c)
			if err != nil {
				t.Fatalf("p=%d n=%d: %v", p, n, err)
			}
			if g.D != m.D || rows(b) != n*m.D {
				t.Fatalf("p=%d n=%d: dim E_11 M^n = %d, want %d", p, n, g.D, m.D)
			}
			// B is the first m.D standard vectors, so the actions agree.
			for k := range m.Gens {
				if !Equal(p, g.Gens[k], m.Gens[k]) {
					t.Fatalf("p=%d n=%d: t_%d changed", p, n, k+1)
				}
			}
		}
	}
}

// TestGlue moves M^n by a random change of basis, so that E_11 N is not a
// coordinate subspace, and checks the map of Glue without IsoCheck.
func TestGlue(t *testing.T) {
	r := rand.New(rand.NewPCG(2, 14))
	for _, p := range []int{2, 3, 5, 11} {
		for n := 1; n <= 3; n++ {
			m := randModule(r, p, 1+r.IntN(3), 2)
			c := Columns(m, n)
			q, qi := randInvertible(r, p, c.D)
			nn := conjugate(c, q, qi)
			phi, err := Glue(nn)
			if err != nil {
				t.Fatalf("p=%d n=%d: %v", p, n, err)
			}
			cor, _, _ := Corner(nn)
			cols := Columns(cor, n)
			if Rank(p, phi) != nn.D {
				t.Fatalf("p=%d n=%d: phi is singular", p, n)
			}
			for i := range n {
				for j := range n {
					if !Equal(p, Mul(p, phi, cols.E[i][j]), Mul(p, nn.E[i][j], phi)) {
						t.Fatalf("p=%d n=%d: phi does not respect E_%d%d", p, n, i+1, j+1)
					}
				}
			}
			for k := range cols.Gens {
				if !Equal(p, Mul(p, phi, cols.Gens[k]), Mul(p, nn.Gens[k], phi)) {
					t.Fatalf("p=%d n=%d: phi does not respect t_%d", p, n, k+1)
				}
			}
		}
	}
}

func wantErr(t *testing.T, err error, part string) {
	t.Helper()
	if err == nil || !strings.Contains(err.Error(), part) {
		t.Fatalf("got %v, want an error with %q", err, part)
	}
}

// TestChecksCatchWrongInput gives each check an input that must fail.
func TestChecksCatchWrongInput(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 14))
	p := 5
	m := randModule(r, p, 2, 1)
	good := Columns(m, 2)

	bad := conjugate(good, Ident(4), Ident(4))
	bad.E[0][1] = Mul(p, bad.E[0][1], Mul(p, Ident(4), [][]int{{2, 0, 0, 0}, {0, 2, 0, 0}, {0, 0, 2, 0}, {0, 0, 0, 2}}))
	_, _, err := Corner(bad)
	wantErr(t, err, "is wrong")

	bad = conjugate(good, Ident(4), Ident(4))
	bad.Gens[0] = addTo(p, bad.Gens[0], good.E[0][1]) // t + E_12 fails with E_11
	_, err = Glue(bad)
	wantErr(t, err, "does not commute")

	bad = conjugate(good, Ident(4), Ident(4))
	bad.E[1][1] = Zero(4, 4)
	wantErr(t, bad.Check(), "is wrong")

	// The E_ii of M^2 padded with a zero row and column add up to 1 - E_55.
	pad := MatModule{P: p, N: 2, D: 5}
	pad.E = [][]Mat{{Zero(5, 5), Zero(5, 5)}, {Zero(5, 5), Zero(5, 5)}}
	for i := range 2 {
		for j := range 2 {
			for a := range 4 {
				copy(pad.E[i][j][a], good.E[i][j][a])
			}
		}
	}
	wantErr(t, pad.Check(), "do not add up to 1")

	// A wrong map: twice the identity on block 0 only.
	phi, err := Glue(good)
	if err != nil {
		t.Fatal(err)
	}
	wrong := Mul(p, phi, [][]int{{2, 0, 0, 0}, {0, 2, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}})
	cor, _, _ := Corner(good)
	wantErr(t, IsoCheck(Columns(cor, 2), good, wrong), "does not respect E_")
	wantErr(t, IsoCheck(Columns(cor, 2), good, Zero(4, 4)), "not invertible")
	wantErr(t, IsoCheck(Columns(cor, 1), good, phi), "different shapes")
	moved := conjugate(good, Ident(4), Ident(4))
	moved.Gens[0] = addTo(p, moved.Gens[0], Ident(4)) // t + 1 commutes with all E_ij
	if err := moved.Check(); err != nil {
		t.Fatal(err)
	}
	wantErr(t, IsoCheck(Columns(cor, 2), moved, phi), "does not respect t_1")

	// Basic algebras of M_2 x M_1.
	ns := []int{2, 1}
	basis := Product(ns)
	e := CornerIdempotent(ns)
	if _, err := BasicAlgebra(p, basis, e); err != nil {
		t.Fatal(err)
	}
	e1 := Zero(3, 3)
	e1[0][0] = 1 // misses the block M_1
	_, err = BasicAlgebra(p, basis, e1)
	wantErr(t, err, "ReR has dimension")
	full := Ident(3) // two idempotents in the block M_2
	_, err = BasicAlgebra(p, basis, full)
	wantErr(t, err, "not commutative")
	twice := Mul(p, e, [][]int{{2, 0, 0}, {0, 2, 0}, {0, 0, 2}})
	_, err = BasicAlgebra(p, basis, twice)
	wantErr(t, err, "not an idempotent")
	out := Zero(3, 3)
	out[0][2], out[2][2] = 1, 1 // idempotent, outside R
	_, err = BasicAlgebra(p, basis, out)
	wantErr(t, err, "not an idempotent")
}

// TestBasicDimensions checks dim R = n_1^2 + ... + n_r^2, dim ReR = dim R and
// dim eRe = r for random products of matrix rings.
func TestBasicDimensions(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 14))
	for _, p := range []int{2, 3, 5} {
		for range 20 {
			ns := make([]int, 1+r.IntN(3))
			sq := 0
			for i := range ns {
				ns[i] = 1 + r.IntN(3)
				sq += ns[i] * ns[i]
			}
			b, err := BasicAlgebra(p, Product(ns), CornerIdempotent(ns))
			if err != nil {
				t.Fatalf("p=%d ns=%v: %v", p, ns, err)
			}
			if b.DimR != sq || b.DimRER != sq || b.DimERE != len(ns) {
				t.Fatalf("p=%d ns=%v: got %+v", p, ns, b)
			}
		}
	}
}

// TestComputeExercise prints the table of the Compute exercise.
func TestComputeExercise(t *testing.T) {
	for _, c := range []struct {
		p  int
		ns []int
	}{{2, []int{2, 2, 3}}, {3, []int{1, 2, 2}}, {5, []int{3, 1, 1, 2}}} {
		b, err := BasicAlgebra(c.p, Product(c.ns), CornerIdempotent(c.ns))
		if err != nil {
			t.Fatal(err)
		}
		t.Logf("p=%d ns=%v: dim R=%d, dim ReR=%d, dim eRe=%d", c.p, c.ns, b.DimR, b.DimRER, b.DimERE)
	}
}
