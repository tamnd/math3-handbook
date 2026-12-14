package lsq

import (
	"errors"
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A1/qr"
)

func near(t *testing.T, what string, got, want []float64, tol float64) {
	t.Helper()
	for i := range want {
		if math.Abs(got[i]-want[i]) > tol {
			t.Fatalf("%s: got %v, want %v", what, got, want)
		}
	}
}

func relErr(x, want []float64) float64 {
	s, w := 0.0, 0.0
	for i := range want {
		s += (x[i] - want[i]) * (x[i] - want[i])
		w += want[i] * want[i]
	}
	return math.Sqrt(s / w)
}

// The opening example: b = (1, 0, 0) is off the plane of (1, 1, 0) and
// (0, 1, 1), and the least squares solution is (2/3, -1/3).
func TestOpening(t *testing.T) {
	a := qr.Matrix{{1, 0}, {1, 1}, {0, 1}}
	b := []float64{1, 0, 0}
	want := []float64{2.0 / 3, -1.0 / 3}
	for name, f := range map[string]func(qr.Matrix, []float64) ([]float64, error){"normal": Normal, "qr": QR} {
		x, err := f(a, b)
		if err != nil {
			t.Fatal(name, err)
		}
		near(t, name, x, want, 1e-14)
		r := Residual(a, x, b)
		near(t, name+" residual", r, []float64{1.0 / 3, -1.0 / 3, 1.0 / 3}, 1e-14)
	}
}

// The regression line of the points (0, 1), (1, 2), (2, 2), (3, 4) is
// y = 0.9 + 0.9 t, with the sum of squared residuals 0.7.
func TestRegression(t *testing.T) {
	ts := []float64{0, 1, 2, 3}
	ys := []float64{1, 2, 2, 4}
	a := qr.Matrix{{1, 0}, {1, 1}, {1, 2}, {1, 3}}
	want := []float64{0.9, 0.9}
	xn, err := Normal(a, ys)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "normal", xn, want, 1e-14)
	xq, err := QR(a, ys)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "qr", xq, want, 1e-14)
	xp, err := PolyFit(ts, ys, 1)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "polyfit", xp, want, 1e-14)
	c, d := Line(ts, ys)
	near(t, "line", []float64{c, d}, want, 1e-14)
	r := Residual(a, xq, ys)
	if s := qr.Dot(r, r); math.Abs(s-0.7) > 1e-14 {
		t.Fatalf("sum of squares %v, want 0.7", s)
	}
}

// The matrix of Lauchli: with eps = 1e-8, 1 + eps^2 rounds to 1, so the
// computed A^T A is singular, while QR finds x = (1, 1).
func TestLauchli(t *testing.T) {
	eps := 1e-8
	a := qr.Matrix{{1, 1}, {eps, 0}, {0, eps}}
	b := []float64{2, eps, eps}
	if _, err := Normal(a, b); !errors.Is(err, ErrSingular) {
		t.Fatalf("normal equations: got %v, want ErrSingular", err)
	}
	x, err := QR(a, b)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "qr", x, []float64{1, 1}, 1e-7)
}

// A fit of degree 10 to 21 equally spaced points of [0, 1] with exact data:
// the columns 1, t, ..., t^10 are close to dependent. QR keeps most digits and
// the normal equations lose most of them.
func TestNearlyDependent(t *testing.T) {
	const m, d = 21, 10
	ts := make([]float64, m)
	ys := make([]float64, m)
	want := make([]float64, d+1)
	for j := range want {
		want[j] = 1
	}
	for i := range ts {
		ts[i] = float64(i) / (m - 1)
		p := 1.0
		for j := 0; j <= d; j++ {
			ys[i] += p
			p *= ts[i]
		}
	}
	xq, err := PolyFit(ts, ys, d)
	if err != nil {
		t.Fatal(err)
	}
	a := qr.Zero(m, d+1)
	for i := range ts {
		p := 1.0
		for j := 0; j <= d; j++ {
			a[i][j] = p
			p *= ts[i]
		}
	}
	xn, err := Normal(a, ys)
	if err != nil {
		t.Fatal(err)
	}
	eq, en := relErr(xq, want), relErr(xn, want)
	t.Logf("relative error: QR %.1e, normal equations %.1e", eq, en)
	if eq > 1e-7 || en < 1e-5 || en < 1000*eq {
		t.Fatalf("QR %.1e and normal %.1e do not show the split", eq, en)
	}
}

func TestTooFewPoints(t *testing.T) {
	if _, err := PolyFit([]float64{0, 1}, []float64{1, 2}, 2); !errors.Is(err, ErrTooFewPoints) {
		t.Fatalf("got %v", err)
	}
}
