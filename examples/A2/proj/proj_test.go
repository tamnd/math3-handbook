package proj

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func near(a, b float64) bool { return math.Abs(a-b) <= 1e-9*(1+math.Abs(b)) }

func TestObliqueSmall(t *testing.T) {
	// onto U = span(1, 0) along W = span(2, 1): the text gives [[1, -2], [0, 0]]
	p, err := Oblique([][]float64{{1, 0}}, [][]float64{{2, 1}})
	if err != nil {
		t.Fatal(err)
	}
	want := Matrix{{1, -2}, {0, 0}}
	for i := range want {
		for j := range want[i] {
			if !near(p[i][j], want[i][j]) {
				t.Fatalf("P = %v, want %v", p, want)
			}
		}
	}
}

func TestObliqueRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for trial := 0; trial < 50; trial++ {
		n := 2 + rng.Intn(5)
		k := 1 + rng.Intn(n-1)
		vs := make([][]float64, n)
		for i := range vs {
			vs[i] = make([]float64, n)
			for j := range vs[i] {
				vs[i][j] = rng.NormFloat64()
			}
		}
		p, err := Oblique(vs[:k], vs[k:])
		if err != nil {
			t.Fatal(err)
		}
		pp := Mul(p, p)
		for i := range p {
			for j := range p {
				if !near(pp[i][j], p[i][j]) {
					t.Fatalf("P^2 != P at %d %d", i, j)
				}
			}
		}
		for l, v := range vs { // P u = u on U, P w = 0 on W
			for i := range p {
				s := 0.0
				for j := range v {
					s += p[i][j] * v[j]
				}
				want := 0.0
				if l < k {
					want = v[i]
				}
				if math.Abs(s-want) > 1e-8 {
					t.Fatalf("P v wrong for vector %d", l)
				}
			}
		}
	}
}

func TestObliqueNotComplement(t *testing.T) {
	// (1,0,1,0) + (0,1,0,1) = (1,1,0,0) + (0,0,1,1): the four vectors are dependent
	_, err := Oblique([][]float64{{1, 0, 1, 0}, {0, 1, 0, 1}}, [][]float64{{1, 1, 0, 0}, {0, 0, 1, 1}})
	if err != ErrNotComplement {
		t.Fatalf("err = %v, want ErrNotComplement", err)
	}
}

func checkTriangular(t *testing.T, a CMatrix) {
	t.Helper()
	n := len(a)
	tr, q, err := Triangularize(a)
	if err != nil {
		t.Fatal(err)
	}
	scale := 1.0
	for i := range a {
		for _, z := range a[i] {
			scale = math.Max(scale, cmplx.Abs(z))
		}
	}
	for i := range tr {
		for j := 0; j < i; j++ {
			if tr[i][j] != 0 {
				t.Fatalf("T[%d][%d] = %v is below the diagonal", i, j, tr[i][j])
			}
		}
	}
	aq, qt := CMul(a, q), CMul(q, tr)
	for i := range aq {
		for j := range aq {
			if cmplx.Abs(aq[i][j]-qt[i][j]) > 1e-8*scale*cmplx.Abs(maxEntry(q)) {
				t.Fatalf("AQ != QT at %d %d: %v %v", i, j, aq[i][j], qt[i][j])
			}
		}
	}
	var trA, trT complex128
	for i := 0; i < n; i++ {
		trA += a[i][i]
		trT += tr[i][i]
	}
	if cmplx.Abs(trA-trT) > 1e-8*scale*float64(n) {
		t.Fatalf("trace %v, diagonal sum %v", trA, trT)
	}
	// det A = det T, the product of the diagonal
	dT := complex(1, 0)
	for i := 0; i < n; i++ {
		dT *= tr[i][i]
	}
	if dA := det(a); cmplx.Abs(dA-dT) > 1e-7*math.Pow(scale, float64(n))*float64(n) {
		t.Fatalf("det %v, diagonal product %v", dA, dT)
	}
}

func maxEntry(m CMatrix) complex128 {
	var best complex128 = 1
	for i := range m {
		for _, z := range m[i] {
			if cmplx.Abs(z) > cmplx.Abs(best) {
				best = z
			}
		}
	}
	return best
}

func det(a CMatrix) complex128 {
	w := clone(a)
	n := len(w)
	d := complex(1, 0)
	for c := 0; c < n; c++ {
		r := c
		for i := c + 1; i < n; i++ {
			if cmplx.Abs(w[i][c]) > cmplx.Abs(w[r][c]) {
				r = i
			}
		}
		if w[r][c] == 0 {
			return 0
		}
		if r != c {
			w[c], w[r] = w[r], w[c]
			d = -d
		}
		d *= w[c][c]
		for i := c + 1; i < n; i++ {
			f := w[i][c] / w[c][c]
			for j := c; j < n; j++ {
				w[i][j] -= f * w[c][j]
			}
		}
	}
	return d
}

func TestTriangularizeRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for trial := 0; trial < 40; trial++ {
		n := 2 + rng.Intn(5)
		a := make(CMatrix, n)
		for i := range a {
			a[i] = make([]complex128, n)
			for j := range a[i] {
				if trial%2 == 0 { // real entries: the eigenvalues come in conjugate pairs
					a[i][j] = complex(rng.NormFloat64(), 0)
				} else {
					a[i][j] = complex(rng.NormFloat64(), rng.NormFloat64())
				}
			}
		}
		checkTriangular(t, a)
	}
}

func TestTriangularizeExamples(t *testing.T) {
	// the opening matrix of the chapter: eigenvalues 1 + i, 1 - i and 2
	checkTriangular(t, CMatrix{{1, -1, 1}, {1, 1, 0}, {0, 0, 2}})
	// a rotation by a quarter turn: eigenvalues i and -i
	checkTriangular(t, CMatrix{{0, -1}, {1, 0}})
	// a matrix with one eigenvalue 2 and only two eigenvectors (an exercise of the chapter)
	checkTriangular(t, CMatrix{{1, 1, 0}, {-1, 3, 0}, {1, -1, 2}})
	// a single block with eigenvalue 5: no basis of eigenvectors
	checkTriangular(t, CMatrix{{5, 1, 0, 0}, {0, 5, 1, 0}, {0, 0, 5, 1}, {0, 0, 0, 5}})
	// an upper triangular input stays similar to itself
	checkTriangular(t, CMatrix{{1, 2}, {0, 3}})
}
