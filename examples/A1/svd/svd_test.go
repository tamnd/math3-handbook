package svd

import (
	"bytes"
	"math"
	"math/rand"
	"os"
	"testing"
)

func near(x, y, tol float64) bool { return math.Abs(x-y) <= tol }

// check tests that u and v have orthonormal columns (zero columns of u are
// allowed for zero singular values) and that u diag(sigma) v^T equals a.
func check(t *testing.T, a, u Matrix, sigma []float64, v Matrix, tol float64) {
	t.Helper()
	for _, w := range []Matrix{u, v} {
		for p := range sigma {
			for q := range sigma {
				d := 0.0
				for i := range w {
					d += w[i][p] * w[i][q]
				}
				want := 0.0
				if p == q && (sigma[p] > 0 || len(w) == len(v)) {
					want = 1
				}
				if !near(d, want, tol) {
					t.Fatalf("columns %d, %d: dot %g, want %g", p, q, d, want)
				}
			}
		}
	}
	for i := range a {
		for j := range a[i] {
			s := 0.0
			for k := range sigma {
				s += u[i][k] * sigma[k] * v[j][k]
			}
			if !near(s, a[i][j], tol*(1+math.Abs(a[i][j]))) {
				t.Fatalf("entry %d,%d: %g, want %g", i, j, s, a[i][j])
			}
		}
	}
	for k := 1; k < len(sigma); k++ {
		if sigma[k] > sigma[k-1] {
			t.Fatalf("singular values not sorted: %v", sigma)
		}
	}
}

func TestRunningExample(t *testing.T) {
	a := Matrix{{3, 0}, {4, 5}}
	u, sigma, v, _ := SVD(a)
	check(t, a, u, sigma, v, 1e-14)
	if !near(sigma[0], 3*math.Sqrt(5), 1e-14) || !near(sigma[1], math.Sqrt(5), 1e-14) {
		t.Fatalf("sigma %v", sigma)
	}
	// u1 = (1,3)/√10 and v1 = (1,1)/√2, up to a common sign.
	if !near(math.Abs(u[1][0]/u[0][0]), 3, 1e-13) || !near(v[0][0], v[1][0], 1e-14) {
		t.Fatalf("u %v v %v", u, v)
	}
}

func TestTallAndWide(t *testing.T) {
	a := Matrix{{1, 1}, {0, 1}, {1, 0}}
	u, sigma, v, _ := SVD(a)
	check(t, a, u, sigma, v, 1e-14)
	if !near(sigma[0], math.Sqrt(3), 1e-14) || !near(sigma[1], 1, 1e-14) {
		t.Fatalf("sigma %v", sigma)
	}
	at := Transpose(a)
	u, sigma, v, _ = SVD(at)
	check(t, at, u, sigma, v, 1e-14)
	if !near(sigma[0], math.Sqrt(3), 1e-14) || !near(sigma[1], 1, 1e-14) {
		t.Fatalf("sigma of the transpose %v", sigma)
	}
}

func TestRankDeficient(t *testing.T) {
	a := Matrix{{1, 2}, {2, 4}, {3, 6}}
	u, sigma, v, _ := SVD(a)
	check(t, a, u, sigma, v, 1e-14)
	if !near(sigma[0], math.Sqrt(70), 1e-13) || sigma[1] > 1e-15 {
		t.Fatalf("sigma %v", sigma)
	}
}

func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(13))
	for _, shape := range [][2]int{{8, 5}, {5, 8}, {30, 30}, {60, 7}} {
		a := zeros(shape[0], shape[1])
		for i := range a {
			for j := range a[i] {
				a[i][j] = rng.NormFloat64()
			}
		}
		u, sigma, v, sweeps := SVD(a)
		check(t, a, u, sigma, v, 1e-12)
		if sweeps > 10 {
			t.Fatalf("%v: %d sweeps", shape, sweeps)
		}
	}
}

// TestLauchli is the measured test of Section 13.2: forming A^T A in floating
// point loses the small singular value, while one-sided Jacobi keeps it.
func TestLauchli(t *testing.T) {
	// region lauchli
	const eps = 1e-9
	a := Matrix{{1, 1}, {eps, 0}, {0, eps}}
	// The way through A^T A: its entries are 1 + eps², 1, 1, 1 + eps².
	ata := mul(Transpose(a), a)
	if ata[0][0] != 1 { // 1 + 1e-18 rounds to 1
		t.Fatalf("A^T A = %v", ata)
	}
	// The eigenvalues of [[p, 1], [1, p]] are p + 1 and p - 1.
	lambda2 := ata[0][0] - ata[0][1]
	if lambda2 != 0 {
		t.Fatalf("lambda2 = %g", lambda2)
	}
	// The way through one-sided Jacobi, on A itself.
	_, sigma, _, _ := SVD(a)
	if math.Abs(sigma[1]-eps) > 1e-15*eps {
		t.Fatalf("sigma2 = %g, want %g", sigma[1], eps)
	}
	// endregion
}

func TestPinv(t *testing.T) {
	for _, a := range []Matrix{
		{{1, 1}, {0, 1}, {1, 0}},
		{{1, 2}, {2, 4}},
		{{1, 2, 3}, {2, 4, 6}},
		{{3, 0}, {4, 5}},
	} {
		x := Pinv(a, 1e-12)
		// The four Penrose conditions.
		axa := mul(mul(a, x), a)
		xax := mul(mul(x, a), x)
		ax, xa := mul(a, x), mul(x, a)
		for i := range a {
			for j := range a[i] {
				if !near(axa[i][j], a[i][j], 1e-13) {
					t.Fatalf("AXA != A for %v", a)
				}
			}
		}
		for i := range x {
			for j := range x[i] {
				if !near(xax[i][j], x[i][j], 1e-13) {
					t.Fatalf("XAX != X for %v", a)
				}
			}
		}
		for i := range ax {
			for j := range ax {
				if !near(ax[i][j], ax[j][i], 1e-13) {
					t.Fatalf("AX not symmetric for %v", a)
				}
			}
		}
		for i := range xa {
			for j := range xa {
				if !near(xa[i][j], xa[j][i], 1e-13) {
					t.Fatalf("XA not symmetric for %v", a)
				}
			}
		}
	}
	// The rank-one matrix of the text: A^+ = A / 25.
	x := Pinv(Matrix{{1, 2}, {2, 4}}, 1e-12)
	want := Matrix{{1, 2}, {2, 4}}
	for i := range x {
		for j := range x[i] {
			if !near(x[i][j], want[i][j]/25, 1e-15) {
				t.Fatalf("pinv %v", x)
			}
		}
	}
	// The tall matrix of the text: A^+ = (A^T A)^{-1} A^T = [[1,-1,2],[1,2,-1]]/3.
	x = Pinv(Matrix{{1, 1}, {0, 1}, {1, 0}}, 1e-12)
	want = Matrix{{1, -1, 2}, {1, 2, -1}}
	for i := range x {
		for j := range x[i] {
			if !near(x[i][j], want[i][j]/3, 1e-15) {
				t.Fatalf("pinv %v", x)
			}
		}
	}
}

// pixel is the grey value of the picture of Section 13.7 at row i, column j.
func pixel(i, j int) float64 {
	abs := func(x int) int {
		if x < 0 {
			return -x
		}
		return x
	}
	// region pixel
	v := 150 + 70*i/90 // sky
	if (i-26)*(i-26)+(j-98)*(j-98) <= 13*13 {
		v = 250 // sun
	}
	if h := 88 - j*(127-j)/512; i >= h { // field
		v = 70 + (i-h)/2
		if (i/3)%2 == 0 {
			v += 18
		}
	}
	if 60 <= i && i < 100 && 14 <= j && j < 56 {
		v = 205 // wall
	}
	if 34 <= i && i < 60 && abs(2*j-69) <= 2*(i-34)+4 {
		v = 55 // roof
	}
	if 76 <= i && i < 100 && 28 <= j && j < 38 {
		v = 35 // door
	}
	if 68 <= i && i < 80 && 42 <= j && j < 51 {
		v = 120 // window
	}
	if 74 <= i && i < 104 && 98 <= j && j < 104 {
		v = 45 // trunk
	}
	if (i-62)*(i-62)+(j-101)*(j-101) <= 17*17 { // crown
		v = 75
		if (i*7+j*3)%5 == 0 {
			v += 30
		}
	}
	return float64(v)
	// endregion
}

func TestPicture(t *testing.T) {
	f, err := os.Open("testdata/picture.pgm")
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	a, err := ReadPGM(f)
	if err != nil {
		t.Fatal(err)
	}
	if len(a) != 128 || len(a[0]) != 128 {
		t.Fatalf("size %d x %d", len(a), len(a[0]))
	}
	for i := range a {
		for j := range a[i] {
			if a[i][j] != pixel(i, j) {
				t.Fatalf("pixel %d,%d: %g, want %g", i, j, a[i][j], pixel(i, j))
			}
		}
	}
	var buf bytes.Buffer
	if err := WritePGM(&buf, a); err != nil {
		t.Fatal(err)
	}
	if b, _ := os.ReadFile("testdata/picture.pgm"); !bytes.Equal(b, buf.Bytes()) {
		t.Fatal("WritePGM does not give back the file")
	}

	// region picture
	u, sigma, v, sweeps := SVD(a)
	rank := 0
	for _, s := range sigma {
		if s > 1e-10*sigma[0] {
			rank++
		}
	}
	total := 0.0 // the squared Frobenius norm of a
	for _, s := range sigma {
		total += s * s
	}
	t.Logf("%d sweeps, rank %d, sigma1 = %.1f", sweeps, rank, sigma[0])
	for _, k := range []int{1, 5, 20, 50} {
		b := Compress(u, sigma, v, k)
		e := zeros(128, 128) // the error a - b
		frob := 0.0
		for i := range a {
			for j := range a[i] {
				e[i][j] = a[i][j] - b[i][j]
				frob += e[i][j] * e[i][j]
			}
		}
		_, se, _, _ := SVD(e) // se[0] is the spectral norm of the error
		t.Logf("k = %2d: spectral %.4f, Frobenius %.4f, numbers stored %5d",
			k, se[0]/sigma[0], math.Sqrt(frob/total), k*(128+128+1))
		// Eckart-Young: the spectral error is sigma_{k+1}.
		if !near(se[0], sigma[k], 1e-9*sigma[0]) {
			t.Fatalf("k = %d: error %g, sigma_{k+1} = %g", k, se[0], sigma[k])
		}
	}
	// endregion
	if sweeps > 15 {
		t.Fatalf("%d sweeps", sweeps)
	}
	if rank != 66 {
		t.Fatalf("rank %d, want 66", rank)
	}
	want := []float64{18710.6, 3045.8, 2890.8, 2087.5, 1107.7}
	for k, w := range want {
		if !near(sigma[k], w, 0.06) {
			t.Fatalf("sigma%d = %g, want %g", k+1, sigma[k], w)
		}
	}
}

func TestRandomized(t *testing.T) {
	f, err := os.Open("testdata/picture.pgm")
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	a, err := ReadPGM(f)
	if err != nil {
		t.Fatal(err)
	}
	_, sigma, _, _ := SVD(a)
	last := math.Inf(1)
	for _, q := range []int{0, 1, 2} {
		r := Randomized(a, 20, 10, q, rand.New(rand.NewSource(1)))
		worst := 0.0
		for k := range r {
			worst = math.Max(worst, math.Abs(r[k]-sigma[k])/sigma[k])
		}
		t.Logf("q = %d: worst relative error of sigma1..sigma20 = %.2e", q, worst)
		if worst >= last || (q == 2 && worst > 1e-2) {
			t.Fatalf("q = %d: worst relative error %g", q, worst)
		}
		last = worst
	}
}
