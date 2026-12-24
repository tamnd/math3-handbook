package scattering

import (
	"math"
	"math/cmplx"
	"testing"
)

func ks() []float64 {
	var k []float64
	for i := 1; i <= 300; i++ {
		k = append(k, 0.02*float64(i))
	}
	return k
}

func TestUnitarity(t *testing.T) {
	cases := []struct {
		name   string
		pieces []Piece
		points []Point
	}{
		{"well", []Piece{{-1, 1, -5}}, nil},
		{"barrier", []Piece{{0, 2, 3}}, nil},
		{"steps", []Piece{{-2, -1, 1}, {-1, 0.5, -4}, {0.5, 3, 2.5}}, nil},
		{"points", nil, []Point{{0, 20}, {1, 20}}},
		{"mixed", []Piece{{-1, 0, 2}}, []Point{{0, -3}, {0.7, 5}}},
	}
	for _, c := range cases {
		for _, k := range ks() {
			tk, rk, err := Coefficients(k, c.pieces, c.points)
			if err != nil {
				t.Fatal(err)
			}
			if d := math.Abs(real(tk*cmplx.Conj(tk)+rk*cmplx.Conj(rk)) - 1); d > 1e-12 {
				t.Fatalf("%s, k = %v: |t|^2 + |r|^2 - 1 = %g", c.name, k, d)
			}
		}
	}
}

func TestDelta(t *testing.T) {
	for _, alpha := range []float64{-2, -0.5, 1, 7} {
		for _, k := range ks() {
			tk, rk, err := Coefficients(k, nil, []Point{{0.3, alpha}})
			if err != nil {
				t.Fatal(err)
			}
			te, re := Delta(k, alpha)
			// a shift by x0 multiplies r by exp(2ik x0) and leaves t
			re *= cmplx.Exp(complex(0, 2*k*0.3))
			if cmplx.Abs(tk-te) > 1e-12 || cmplx.Abs(rk-re) > 1e-12 {
				t.Fatalf("alpha = %v, k = %v: got %v %v, want %v %v", alpha, k, tk, rk, te, re)
			}
		}
	}
}

func TestSquareWell(t *testing.T) {
	v0, a := 5.0, 1.0
	for _, k := range ks() {
		tk, _, err := Coefficients(k, []Piece{{-a, a, -v0}}, nil)
		if err != nil {
			t.Fatal(err)
		}
		q := math.Sqrt(k*k + v0)
		s := math.Sin(2 * q * a)
		want := 1 / (1 + v0*v0*s*s/(4*k*k*q*q))
		if got := real(tk * cmplx.Conj(tk)); math.Abs(got-want) > 1e-10 {
			t.Fatalf("k = %v: |t|^2 = %v, want %v", k, got, want)
		}
	}
}

func TestReflectionless(t *testing.T) {
	f := func(x float64) float64 { c := math.Cosh(x); return -2 / (c * c) }
	ps, err := Sample(f, -20, 20, 4000)
	if err != nil {
		t.Fatal(err)
	}
	worst := 0.0
	for _, k := range ks() {
		_, rk, err := Coefficients(k, ps, nil)
		if err != nil {
			t.Fatal(err)
		}
		r2 := real(rk * cmplx.Conj(rk))
		if r2 > 1e-6 {
			t.Fatalf("k = %v: |r|^2 = %g", k, r2)
		}
		worst = math.Max(worst, r2)
	}
	t.Logf("max |r|^2 = %.3g", worst)
}

func TestTwoBarriers(t *testing.T) {
	alpha := 20.0
	var E, T []float64
	for i := 0; i <= 20000; i++ {
		k := 2.5 + 0.00005*float64(i)
		tk, _, err := Coefficients(k, nil, []Point{{0, alpha}, {1, alpha}})
		if err != nil {
			t.Fatal(err)
		}
		b := complex(alpha, 0) / complex(0, 2*k)
		want := 1 / ((1-b)*(1-b) - b*b*cmplx.Exp(complex(0, 2*k)))
		if cmplx.Abs(tk-want) > 1e-10 {
			t.Fatalf("k = %v: t = %v, want %v", k, tk, want)
		}
		E = append(E, k*k)
		T = append(T, real(tk*cmplx.Conj(tk)))
	}
	er, gamma, p, err := BreitWigner(E, T)
	if err != nil {
		t.Fatal(err)
	}
	t.Logf("Er = %.6f, Gamma = %.6f, P = %.6f", er, gamma, p)
	if math.Abs(er-8.189) > 0.02 || math.Abs(gamma-0.4124) > 0.01 || math.Abs(p-1) > 0.01 {
		t.Errorf("fit Er = %v, Gamma = %v, P = %v; the pole gives 8.189 and 0.4124", er, gamma, p)
	}
}

func TestErrors(t *testing.T) {
	if _, _, err := Coefficients(0, nil, nil); err != ErrInput {
		t.Error("k = 0 accepted")
	}
	if _, _, err := Coefficients(1, []Piece{{0, 2, 1}, {1, 3, 1}}, nil); err != ErrInput {
		t.Error("overlapping pieces accepted")
	}
	if tk, rk, err := Coefficients(1, nil, nil); err != nil || tk != 1 || rk != 0 {
		t.Error("free line: want t = 1, r = 0")
	}
	if _, _, _, err := BreitWigner([]float64{1, 2, 3}, []float64{1, 1, 1}); err != ErrInput {
		t.Error("flat samples accepted")
	}
	if _, err := Sample(math.Sin, 1, 0, 3); err != ErrInput {
		t.Error("empty interval accepted")
	}
}
