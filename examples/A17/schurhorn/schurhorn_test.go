package schurhorn

import (
	"math"
	"math/rand"
	"testing"
)

func near(x, y float64) bool { return math.Abs(x-y) < 1e-9 }

func nearList(x, y []float64) bool {
	if len(x) != len(y) {
		return false
	}
	for i := range x {
		if !near(x[i], y[i]) {
			return false
		}
	}
	return true
}

// checkHorn builds the matrix for d and lambda and checks its diagonal, its
// eigenvalues, its symmetry and the number of rotations.
func checkHorn(t *testing.T, d, lambda []float64) []Step {
	t.Helper()
	a, steps, err := Horn(d, lambda)
	if err != nil {
		t.Fatal(err)
	}
	if !nearList(a.Diagonal(), d) {
		t.Fatalf("diagonal %v, want %v", a.Diagonal(), d)
	}
	if !nearList(Eigvals(a), Down(lambda)) {
		t.Fatalf("eigenvalues %v, want %v", Eigvals(a), Down(lambda))
	}
	for i := range a {
		for l := range a {
			if a[i][l] != a[l][i] && !near(a[i][l], a[l][i]) {
				t.Fatal("not symmetric")
			}
		}
	}
	if len(d) > 0 && len(steps) > len(d)-1 {
		t.Fatalf("%d rotations for n = %d", len(steps), len(d))
	}
	return steps
}

// The two examples of Section 4.3: (2, 1, 1) takes one rotation, and the even
// list (4/3, 4/3, 4/3) takes two.
func TestExamples(t *testing.T) {
	lam := []float64{3, 1, 0}
	s := checkHorn(t, []float64{2, 1, 1}, lam)
	if len(s) != 1 || s[0].J != 0 || s[0].K != 2 || !near(math.Cos(s[0].Theta)*math.Cos(s[0].Theta), 2.0/3) {
		t.Fatalf("steps %v", s)
	}
	a, s, _ := Horn([]float64{2, 1, 1}, lam)
	if !near(a[0][2], math.Sqrt2) || !near(a[0][1], 0) {
		t.Fatalf("matrix %v", a)
	}
	e := 4.0 / 3
	s = checkHorn(t, []float64{e, e, e}, lam)
	if len(s) != 2 || s[0].J != 0 || s[0].K != 1 || s[1].J != 0 || s[1].K != 2 {
		t.Fatalf("steps %v", s)
	}
	if !near(math.Cos(s[0].Theta)*math.Cos(s[0].Theta), 5.0/6) || !near(s[1].Theta, math.Pi/4) {
		t.Fatalf("angles %v", s)
	}
	a, _, _ = Horn([]float64{e, e, e}, lam)
	if !near(a[0][1], math.Sqrt(10)/6) || !near(a[0][2], e) {
		t.Fatalf("matrix %v", a)
	}
	// The check of Section 4.3: lambda = (4, 2, 0) and d = (3, 2, 1).
	s = checkHorn(t, []float64{3, 2, 1}, []float64{4, 2, 0})
	if len(s) != 1 || !near(s[0].Theta, math.Pi/6) {
		t.Fatalf("steps %v", s)
	}
	if _, _, err := Horn([]float64{7.0 / 2, 1.0 / 2, 0}, lam); err != ErrNotMajorized {
		t.Fatal("expected ErrNotMajorized")
	}
}

// The lemma on one rotation with a nonzero entry a_jk.
func TestAngle(t *testing.T) {
	a := Matrix{{2, 1, 1}, {1, 2, 1}, {1, 1, 2}}
	for _, target := range []float64{2, 2.3, 2.7} {
		a2 := a.Clone()
		a2[0][0] = 3
		th, err := Angle(a2, 0, 1, target)
		if err != nil || th < 0 || th > math.Pi/2 {
			t.Fatal(err, th)
		}
		b := Conjugate(Rotation(3, 0, 1, th), a2)
		if !near(b[0][0], target) || !near(b[1][1], 5-target) || !near(b[2][2], 2) {
			t.Fatalf("diagonal %v", b.Diagonal())
		}
	}
	if _, err := Angle(a, 0, 1, 4); err != ErrNotBetween {
		t.Fatal("expected ErrNotBetween")
	}
}

func randSym(r *rand.Rand, n int) Matrix {
	a := New(n, n)
	for i := 0; i < n; i++ {
		for l := i; l < n; l++ {
			x := r.NormFloat64()
			a[i][l], a[l][i] = x, x
		}
	}
	return a
}

// Schur's theorem and Horn's theorem on random lists. A random d below lambda
// comes from random T-transforms of lambda, in a random order.
func TestRandomHorn(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(7)
		a := randSym(r, n)
		if !Majorized(a.Diagonal(), Eigvals(a), 1e-9) {
			t.Fatal("Schur's theorem fails")
		}
		lam := make([]float64, n)
		for i := range lam {
			lam[i] = math.Round(10*r.NormFloat64()) / 2
		}
		d := append([]float64(nil), lam...)
		for m := 0; m < 2*n; m++ {
			j, k := r.Intn(n), r.Intn(n)
			s := r.Float64()
			d[j], d[k] = s*d[j]+(1-s)*d[k], (1-s)*d[j]+s*d[k]
		}
		r.Shuffle(n, func(i, l int) { d[i], d[l] = d[l], d[i] })
		checkHorn(t, d, lam)
	}
}

// Lidskii's theorem: lambda(A) - lambda(B) is majorized by lambda(A - B), and
// the bounds of the corollary hold for A + B.
func TestLidskii(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(6)
		a, b := randSym(r, n), randSym(r, n)
		la, lb := Eigvals(a), Eigvals(b)
		diff := make([]float64, n)
		lo, hi := make([]float64, n), make([]float64, n)
		amb, apb := New(n, n), New(n, n)
		for i := range diff {
			diff[i] = la[i] - lb[i]
			lo[i] = la[i] + lb[n-1-i]
			hi[i] = la[i] + lb[i]
			for l := range diff {
				amb[i][l] = a[i][l] - b[i][l]
				apb[i][l] = a[i][l] + b[i][l]
			}
		}
		if !Majorized(diff, Eigvals(amb), 1e-9) {
			t.Fatal("Lidskii's theorem fails")
		}
		ls := Eigvals(apb)
		if !Majorized(lo, ls, 1e-9) || !Majorized(ls, hi, 1e-9) {
			t.Fatal("the bounds of the corollary fail")
		}
	}
}

// The example of Section 4.6: the tridiagonal matrix with 2 on the diagonal
// and 1 next to it, and the change e_1 e_1^T.
func TestLidskiiExample(t *testing.T) {
	a := Matrix{{2, 1, 0}, {1, 2, 1}, {0, 1, 2}}
	b := a.Clone()
	b[0][0] = 3
	got := Eigvals(b)
	want := []float64{3.80193774, 2.44504187, 0.75302040}
	for i := range got {
		if math.Abs(got[i]-want[i]) > 1e-8 {
			t.Fatalf("eigenvalues %v", got)
		}
	}
	la := Eigvals(a)
	ch := []float64{got[0] - la[0], got[1] - la[1], got[2] - la[2]}
	if !Majorized(ch, []float64{1, 0, 0}, 1e-9) {
		t.Fatalf("changes %v", ch)
	}
}

// The pinching of Section 4.4: the two formulas agree, and the eigenvalues of
// the pinching are majorized by those of the matrix.
func TestPinching(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 100; trial++ {
		n := 2 + r.Intn(5)
		var sizes []int
		for left := n; left > 0; {
			s := 1 + r.Intn(left)
			sizes = append(sizes, s)
			left -= s
		}
		a := make(CMatrix, n)
		for i := range a {
			a[i] = make([]complex128, n)
		}
		for i := 0; i < n; i++ {
			a[i][i] = complex(r.NormFloat64(), 0)
			for l := i + 1; l < n; l++ {
				z := complex(r.NormFloat64(), r.NormFloat64())
				a[i][l], a[l][i] = z, complex(real(z), -imag(z))
			}
		}
		c, avg := Pinch(a, sizes), PinchAverage(a, sizes)
		for i := range c {
			for l := range c {
				if d := c[i][l] - avg[i][l]; math.Hypot(real(d), imag(d)) > 1e-9 {
					t.Fatalf("entry (%d, %d): %v and %v", i, l, c[i][l], avg[i][l])
				}
			}
		}
		if !Majorized(HermEigvals(c), HermEigvals(a), 1e-9) {
			t.Fatal("the pinching is not majorized")
		}
	}
	// The example of Section 4.4: 2I + G with eigenvalues (4, 2, 2, 0), and
	// its pinching with eigenvalues (3, 3, 1, 1).
	a := CMatrix{{2, 1, 1, 0}, {1, 2, 0, 1}, {1, 0, 2, 1}, {0, 1, 1, 2}}
	if !nearList(HermEigvals(a), []float64{4, 2, 2, 0}) {
		t.Fatalf("eigenvalues %v", HermEigvals(a))
	}
	if got := HermEigvals(Pinch(a, []int{2, 2})); !nearList(got, []float64{3, 3, 1, 1}) {
		t.Fatalf("eigenvalues of the pinching %v", got)
	}
}
