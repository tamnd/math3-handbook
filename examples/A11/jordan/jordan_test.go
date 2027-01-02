package jordan

import (
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A11/hopf"
)

func fromInts[E any](F hopf.Field[E], rows [][]int64) Matrix[E] {
	out := make(Matrix[E], len(rows))
	for i, r := range rows {
		out[i] = make([]E, len(r))
		for j, x := range r {
			out[i][j] = F.Int(x)
		}
	}
	return out
}

func randMatrix[E any](F hopf.Field[E], rng *rand.Rand, n int, lo, hi int64) Matrix[E] {
	out := make(Matrix[E], n)
	for i := range out {
		out[i] = make([]E, n)
		for j := range out[i] {
			out[i][j] = F.Int(lo + rng.Int63n(hi-lo+1))
		}
	}
	return out
}

func randInvertible[E any](F hopf.Field[E], rng *rand.Rand, n int, lo, hi int64) (Matrix[E], Matrix[E]) {
	for {
		x := randMatrix(F, rng, n, lo, hi)
		if xi, ok := Inverse(F, x); ok {
			return x, xi
		}
	}
}

func polyEqual[E any](F hopf.Field[E], a, b []E) bool {
	return len(polySub(F, a, b)) == 0
}

func checkParts[E any](t *testing.T, F hopf.Field[E], g Matrix[E]) (Matrix[E], Matrix[E]) {
	t.Helper()
	s, u, err := Decompose(F, g)
	if err != nil {
		t.Fatalf("char %d: %v", F.Char(), err)
	}
	if !Equal(F, Mul(F, s, u), g) || !Equal(F, Mul(F, u, s), g) {
		t.Fatalf("char %d: g is not su = us", F.Char())
	}
	if !IsSemisimple(F, s) {
		t.Fatalf("char %d: s is not semisimple", F.Char())
	}
	if !IsUnipotent(F, u) {
		t.Fatalf("char %d: u is not unipotent", F.Char())
	}
	return s, u
}

func TestCharPoly(t *testing.T) {
	F := hopf.NewFp(7)
	a := fromInts[int64](F, [][]int64{{1, 2}, {3, 4}})
	// x^2 - 5x - 2
	if !polyEqual[int64](F, CharPoly[int64](F, a), []int64{F.Int(-2), F.Int(-5), 1}) {
		t.Fatal("charpoly of a 2 x 2 matrix")
	}
	rng := rand.New(rand.NewSource(3))
	for n := 1; n <= 8; n++ {
		for rep := 0; rep < 10; rep++ {
			m := randMatrix[int64](F, rng, n, 0, 6)
			c := CharPoly[int64](F, m)
			if len(c) != n+1 || c[n] != 1 {
				t.Fatalf("degree or leading coefficient, n = %d", n)
			}
			if !IsZero[int64](F, Eval[int64](F, c, m)) {
				t.Fatalf("Cayley-Hamilton fails, n = %d", n)
			}
			tr := int64(0)
			for i := 0; i < n; i++ {
				tr = F.Add(tr, m[i][i])
			}
			if c[n-1] != F.Neg(tr) {
				t.Fatalf("trace, n = %d", n)
			}
		}
	}
	Q := hopf.Rat{}
	for n := 1; n <= 6; n++ {
		m := randMatrix(Q, rng, n, -3, 3)
		if !IsZero(Q, Eval(Q, CharPoly(Q, m), m)) {
			t.Fatalf("Cayley-Hamilton over Q fails, n = %d", n)
		}
	}
}

func TestRadical(t *testing.T) {
	F := hopf.NewFp(7)
	x1 := []int64{F.Int(-1), 1}
	x2 := []int64{F.Int(-2), 1}
	q := []int64{1, 0, 1} // x^2 + 1 is irreducible over F_7
	f := []int64{1}
	for i := 0; i < 7; i++ {
		f = polyMul[int64](F, f, x1)
	}
	f = polyMul[int64](F, f, polyMul[int64](F, x2, x2))
	f = polyMul[int64](F, f, polyMul[int64](F, q, polyMul[int64](F, q, q)))
	want := polyMul[int64](F, x1, polyMul[int64](F, x2, q))
	if !polyEqual[int64](F, Radical[int64](F, f), want) {
		t.Fatal("radical over F_7")
	}
	Q := hopf.Rat{}
	y1 := []*big.Rat{Q.Int(-1), Q.One()}
	y2 := []*big.Rat{Q.Int(2), Q.One()}
	g := polyMul(Q, polyMul(Q, y1, y1), polyMul(Q, y1, y2))
	if !polyEqual(Q, Radical(Q, g), polyMul(Q, y1, y2)) {
		t.Fatal("radical over Q")
	}
}

// jordanBlocks returns the block diagonal matrix with Jordan blocks of the given eigenvalues and sizes, and its
// diagonal part.
func jordanBlocks[E any](F hopf.Field[E], eig []int64, size []int) (Matrix[E], Matrix[E]) {
	n := 0
	for _, s := range size {
		n += s
	}
	J, D := Identity(F, n), Identity(F, n)
	pos := 0
	for b, s := range size {
		for i := 0; i < s; i++ {
			J[pos+i][pos+i] = F.Int(eig[b])
			D[pos+i][pos+i] = F.Int(eig[b])
			if i+1 < s {
				J[pos+i][pos+i+1] = F.One()
			}
		}
		pos += s
	}
	return J, D
}

func testKnown[E any](t *testing.T, F hopf.Field[E], rng *rand.Rand, eig []int64, size []int) {
	t.Helper()
	J, D := jordanBlocks(F, eig, size)
	for rep := 0; rep < 5; rep++ {
		x, xi := randInvertible(F, rng, len(J), -3, 3)
		g := Mul(F, Mul(F, x, J), xi)
		s, _ := checkParts(t, F, g)
		if !Equal(F, s, Mul(F, Mul(F, x, D), xi)) {
			t.Fatalf("char %d: wrong semisimple part", F.Char())
		}
	}
}

func TestKnownParts(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	eig := []int64{2, 2, -1, 3}
	size := []int{3, 1, 2, 2}
	testKnown[int64](t, hopf.NewFp(7), rng, eig, size)
	testKnown[int64](t, hopf.NewFp(11), rng, eig, size)
	testKnown(t, hopf.Rat{}, rng, eig, size)
	testKnown[int64](t, hopf.NewFp(2), rng, []int64{1, 1}, []int{3, 2})
	testKnown[int64](t, hopf.NewFp(3), rng, []int64{1, 2, 1}, []int{4, 2, 2})
}

func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for _, p := range []int64{2, 3, 5, 7} {
		F := hopf.NewFp(p)
		for n := 1; n <= 8; n++ {
			for rep := 0; rep < 20; rep++ {
				g, _ := randInvertible[int64](F, rng, n, 0, p-1)
				checkParts[int64](t, F, g)
			}
		}
	}
	Q := hopf.Rat{}
	for n := 1; n <= 5; n++ {
		for rep := 0; rep < 5; rep++ {
			g, _ := randInvertible(Q, rng, n, -2, 2)
			checkParts(t, Q, g)
		}
	}
}

// symplecticForm returns J with the blocks 0, 1 in the first row and -1, 0 in the second.
func symplecticForm[E any](F hopf.Field[E], m int) Matrix[E] {
	J := Identity(F, 2*m)
	for i := range J {
		J[i][i] = F.Zero()
	}
	for i := 0; i < m; i++ {
		J[i][m+i] = F.One()
		J[m+i][i] = F.Int(-1)
	}
	return J
}

// transvection returns the matrix of x -> x + a w(v, x) v with w(x, y) = x^T J y.
func transvection[E any](F hopf.Field[E], J Matrix[E], v []E, a E) Matrix[E] {
	n := len(J)
	out := Identity(F, n)
	row := make([]E, n) // v^T J
	for j := 0; j < n; j++ {
		s := F.Zero()
		for i := 0; i < n; i++ {
			s = F.Add(s, F.Mul(v[i], J[i][j]))
		}
		row[j] = s
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			out[i][j] = F.Add(out[i][j], F.Mul(a, F.Mul(v[i], row[j])))
		}
	}
	return out
}

func keepsForm[E any](F hopf.Field[E], B, g Matrix[E]) bool {
	return Equal(F, Mul(F, Mul(F, Transpose(F, g), B), g), B)
}

func randVector[E any](F hopf.Field[E], rng *rand.Rand, n int, p int64) []E {
	v := make([]E, n)
	for i := range v {
		v[i] = F.Int(rng.Int63n(p))
	}
	return v
}

func TestSymplectic(t *testing.T) {
	rng := rand.New(rand.NewSource(11))
	for _, p := range []int64{2, 3, 5, 7} {
		F := hopf.NewFp(p)
		for _, m := range []int{1, 2, 3} {
			J := symplecticForm[int64](F, m)
			for rep := 0; rep < 20; rep++ {
				g := Identity[int64](F, 2*m)
				for k := 0; k < 1+rng.Intn(4); k++ {
					v := randVector[int64](F, rng, 2*m, p)
					g = Mul[int64](F, g, transvection[int64](F, J, v, F.Int(1+rng.Int63n(p-1))))
				}
				if p > 2 {
					d := Identity[int64](F, 2*m)
					c := F.Int(1 + rng.Int63n(p-1))
					d[0][0], d[m][m] = c, F.Inv(c)
					g = Mul[int64](F, g, d)
				}
				if !keepsForm[int64](F, J, g) {
					t.Fatal("the test element is not symplectic")
				}
				s, u := checkParts[int64](t, F, g)
				if !keepsForm[int64](F, J, s) || !keepsForm[int64](F, J, u) {
					t.Fatalf("p = %d: a part is not symplectic", p)
				}
			}
		}
	}
}

// reflection returns x -> x - 2 (v . x)/(v . v) v, for the form B = 1 and v . v != 0.
func reflection[E any](F hopf.Field[E], v []E) Matrix[E] {
	n := len(v)
	vv := F.Zero()
	for _, x := range v {
		vv = F.Add(vv, F.Mul(x, x))
	}
	c := F.Mul(F.Int(2), F.Inv(vv))
	out := Identity(F, n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			out[i][j] = F.Sub(out[i][j], F.Mul(c, F.Mul(v[i], v[j])))
		}
	}
	return out
}

func TestOrthogonal(t *testing.T) {
	rng := rand.New(rand.NewSource(13))
	for _, p := range []int64{3, 5, 7} {
		F := hopf.NewFp(p)
		for n := 2; n <= 5; n++ {
			B := Identity[int64](F, n)
			for rep := 0; rep < 20; rep++ {
				g := Identity[int64](F, n)
				for k := 0; k < 1+rng.Intn(5); k++ {
					var v []int64
					for {
						v = randVector[int64](F, rng, n, p)
						vv := int64(0)
						for _, x := range v {
							vv = F.Add(vv, F.Mul(x, x))
						}
						if vv != 0 {
							break
						}
					}
					g = Mul[int64](F, g, reflection[int64](F, v))
				}
				if !keepsForm[int64](F, B, g) {
					t.Fatal("the test element is not orthogonal")
				}
				s, u := checkParts[int64](t, F, g)
				if !keepsForm[int64](F, B, s) || !keepsForm[int64](F, B, u) {
					t.Fatalf("p = %d: a part is not orthogonal", p)
				}
			}
		}
	}
}

// The exercise exr:jdgr-compute. Let C be the companion matrix of x^2 + 1, with the rows (0, -1) and (1, 0). The
// matrix g0 has the blocks C, 1 in the first row and 0, C in the second, so its semisimple part has the blocks C and
// C on the diagonal. The matrix of the exercise is g = x g0 x^(-1).
var (
	exerciseG0 = [][]int64{{0, -1, 1, 0}, {1, 0, 0, 1}, {0, 0, 0, -1}, {0, 0, 1, 0}}
	exerciseS0 = [][]int64{{0, -1, 0, 0}, {1, 0, 0, 0}, {0, 0, 0, -1}, {0, 0, 1, 0}}
	exerciseX  = [][]int64{{1, 1, 0, 0}, {0, 1, 2, 0}, {0, 0, 1, 1}, {1, 0, 0, 1}}
	// The two matrices as the exercise prints them.
	exerciseG = [][]int64{{4, 2, 4, 4}, {5, 2, 3, 3}, {5, 2, 4, 2}, {3, 3, 3, 4}}
	exerciseH = [][]int64{{5, 6, 6, 0}, {1, 0, 6, 3}, {6, 1, 4, 4}, {4, 3, 6, 6}}
)

func TestExercise(t *testing.T) {
	F := hopf.NewFp(7)
	x := fromInts[int64](F, exerciseX)
	xi, ok := Inverse[int64](F, x)
	if !ok {
		t.Fatal("x is not invertible")
	}
	g := Mul[int64](F, Mul[int64](F, x, fromInts[int64](F, exerciseG0)), xi)
	t.Logf("g %v", g)
	if !Equal[int64](F, g, fromInts[int64](F, exerciseG)) {
		t.Fatal("g differs from the matrix of the exercise")
	}
	s, u := checkParts[int64](t, F, g)
	if !Equal[int64](F, s, Mul[int64](F, Mul[int64](F, x, fromInts[int64](F, exerciseS0)), xi)) {
		t.Fatal("wrong semisimple part")
	}
	t.Logf("charpoly %v", CharPoly[int64](F, g))
	t.Logf("radical %v", Radical[int64](F, CharPoly[int64](F, g)))
	t.Logf("g_s %v", s)
	t.Logf("g_u %v", u)
	if !IsZero[int64](F, Sub[int64](F, Power[int64](F, u, 7), Identity[int64](F, 4))) {
		t.Fatal("g_u^7 is not 1")
	}
	J := symplecticForm[int64](F, 2)
	// h = y d v y^(-1) with d = diag(2, 1, 4, 1) and v = 1 + E_24 in Sp_4, and y a product of transvections.
	y := Mul[int64](F, transvection[int64](F, J, []int64{1, 0, 0, 0}, 1), transvection[int64](F, J, []int64{0, 1, 1, 0}, 3))
	y = Mul[int64](F, y, transvection[int64](F, J, []int64{1, 1, 0, 1}, 2))
	yi, _ := Inverse[int64](F, y)
	d := fromInts[int64](F, [][]int64{{2, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 4, 0}, {0, 0, 0, 1}})
	v := fromInts[int64](F, [][]int64{{1, 0, 0, 0}, {0, 1, 0, 1}, {0, 0, 1, 0}, {0, 0, 0, 1}})
	if !keepsForm[int64](F, J, y) || !keepsForm[int64](F, J, d) || !keepsForm[int64](F, J, v) {
		t.Fatal("y, d or v is not symplectic")
	}
	h := Mul[int64](F, Mul[int64](F, y, Mul[int64](F, d, v)), yi)
	t.Logf("h %v", h)
	if !Equal[int64](F, h, fromInts[int64](F, exerciseH)) {
		t.Fatal("h differs from the matrix of the exercise")
	}
	hs, hu := checkParts[int64](t, F, h)
	if !Equal[int64](F, hs, Mul[int64](F, Mul[int64](F, y, d), yi)) || !Equal[int64](F, hu, Mul[int64](F, Mul[int64](F, y, v), yi)) {
		t.Fatal("wrong parts of h")
	}
	t.Logf("charpoly h %v", CharPoly[int64](F, h))
	t.Logf("h_s %v", hs)
	t.Logf("h_u %v", hu)
	if !keepsForm[int64](F, J, h) || !keepsForm[int64](F, J, hs) || !keepsForm[int64](F, J, hu) {
		t.Fatal("a part of h is not symplectic")
	}
}
