package minimizers

import (
	"fmt"
	"math"
	"testing"
)

// printed checks a number as the text prints it.
func printed(t *testing.T, format string, x float64, want string) {
	t.Helper()
	if got := fmt.Sprintf(format, x); got != want {
		t.Errorf("got %s (%.8f), want %s", got, x, want)
	}
}

func rad(deg float64) float64 { return deg * math.Pi / 180 }

// TestCorner checks the numbers of Section 11.1.
func TestCorner(t *testing.T) {
	want := map[float64]string{30: "1.48236", 60: "1.00000", 90: "0.58579", 120: "0.26795", 150: "0.06815", 179: "0.00008"}
	for deg, w := range want {
		printed(t, "%.5f", Saving(Length, 0.3, rad(deg)), w)
		printed(t, "%.5f", 2-2*math.Sin(rad(deg)/2), w)
	}
	printed(t, "%.5f", 1/Saving(Length, 0, rad(90)), "1.70711")
	printed(t, "%.5f", 2*math.Sqrt2, "2.82843")
	printed(t, "%.5f", 2*math.Pi*math.Sqrt2, "8.88577")
	printed(t, "%.5f", 2*math.Pi, "6.28319")
	printed(t, "%.5f", 2*math.Sqrt(3)+math.Pi/3, "4.51130")
	printed(t, "%.5f", 2*(math.Sqrt2-1), "0.82843")
}

// TestHalfSpace checks the table of the constants for a half-space.
func TestHalfSpace(t *testing.T) {
	omega := func(n int) float64 { return math.Pow(math.Pi, float64(n)/2) / math.Gamma(float64(n)/2+1) }
	for n, w := range map[int][4]string{
		2: {"0.50000", "1.57080", "2.00000", "6.28319"},
		3: {"0.19245", "2.09440", "3.14159", "12.56637"},
		4: {"0.06250", "2.46740", "4.18879", "19.73921"},
		8: {"0.00024", "2.02936", "4.72477", "32.46970"},
	} {
		x := float64(n)
		for i, v := range []float64{math.Pow(x, -x/2), omega(n) / 2, omega(n - 1), x * omega(n)} {
			printed(t, "%.5f", v, w[i])
		}
	}
	printed(t, "%.3f", omega(2)/4, "0.785")
}

// TestScherk checks the tables of Section 11.9 and of the exercise.
func TestScherk(t *testing.T) {
	for _, c := range []struct {
		l      float64
		n      int
		format string
		want   string
		newton int
		frozen int
	}{
		{1, 8, "%.6f", "0.000691", 4, 10}, {1, 16, "%.6f", "0.000182", 4, 11}, {1, 32, "%.6f", "0.000047", 4, 12},
		{1.3, 8, "%.4f", "0.0101", 5, 13}, {1.3, 16, "%.4f", "0.0036", 5, 18}, {1.3, 32, "%.4f", "0.0009", 5, 20},
		{1.5, 8, "%.3f", "0.110", 6, 17}, {1.5, 16, "%.3f", "0.078", 6, 31}, {1.5, 32, "%.3f", "0.029", 6, 45},
	} {
		f, g := NewFilm(c.n, c.l, Scherk), NewFilm(c.n, c.l, Scherk)
		a, b := f.Solve(Newton, 1e-10, 60), g.Solve(Frozen, 1e-10, 400)
		printed(t, c.format, f.Error(Scherk), c.want)
		if len(a) != c.newton || len(b) != c.frozen {
			t.Errorf("L = %g, N = %d: %d and %d steps", c.l, c.n, len(a), len(b))
		}
		for i := range f.U {
			for j := range f.U {
				if math.Abs(f.U[i][j]-g.U[i][j]) > 1e-9 {
					t.Fatalf("the two methods differ at (%d, %d)", i, j)
				}
			}
		}
		if c.l == 1 && c.n == 32 {
			for i, w := range []string{"4e-02", "9e-04", "4e-07"} {
				printed(t, "%.0e", a[i], w)
			}
			if a[3] > 1e-12 {
				t.Errorf("last change %g", a[3])
			}
		}
	}
	e := func(l float64, n int) float64 {
		f := NewFilm(n, l, Scherk)
		f.Solve(Newton, 1e-10, 60)
		return f.Error(Scherk)
	}
	printed(t, "%.2f", e(1, 8)/e(1, 16), "3.80")
	printed(t, "%.2f", e(1, 16)/e(1, 32), "3.84")
	printed(t, "%.2f", e(1.3, 16)/e(1.3, 32), "3.94")
	printed(t, "%.1f", e(1.5, 8)/e(1.5, 16), "1.4")
	printed(t, "%.1f", e(1.5, 16)/e(1.5, 32), "2.7")
	for l, w := range map[float64]string{1: "2.2", 1.3: "5.1", 1.5: "19.9"} {
		printed(t, "%.1f", math.Sqrt2*math.Tan(l), w)
	}
}

// TestStencil compares the linear equation with differences of the residual.
func TestStencil(t *testing.T) {
	f := NewFilm(6, 1, func(x, y float64) float64 { return x*x*y - y*y + 0.5*x })
	f.Step(Harmonic)
	w := f.stencil(2, 3, Newton)
	for a := -1; a <= 1; a++ {
		for b := -1; b <= 1; b++ {
			u := f.U[2+a][3+b]
			f.U[2+a][3+b] = u + 1e-5
			p := f.Residual(2, 3)
			f.U[2+a][3+b] = u - 1e-5
			q := f.Residual(2, 3)
			f.U[2+a][3+b] = u
			if math.Abs((p-q)/2e-5-w[a+1][b+1]) > 1e-6 {
				t.Errorf("entry (%d, %d): %g, want %g", a, b, w[a+1][b+1], (p-q)/2e-5)
			}
		}
	}
}

// TestSaddle checks the film with the edge values x^2 - y^2.
func TestSaddle(t *testing.T) {
	f := NewFilm(32, 1, func(x, y float64) float64 { return x*x - y*y })
	f.Solve(Newton, 1e-10, 60)
	printed(t, "%.3f", f.U[24][16], "0.167")
	if math.Abs(f.U[16][16]) > 1e-12 {
		t.Errorf("center %g", f.U[16][16])
	}
}

// TestSaving checks the table of the prices of a grid.
func TestSaving(t *testing.T) {
	for deg, w := range map[float64][3]string{
		45:    {"1.23463", "1.41421", "1.17157"},
		90:    {"0.58579", "0.00000", "0.58579"},
		135:   {"0.15224", "0.00000", "0.00000"},
		157.5: {"0.03843", "0.00000", "0.00000"},
	} {
		for i, price := range []Norm{Length, Four, Eight} {
			printed(t, "%.5f", math.Abs(Saving(price, 0, rad(deg))), w[i])
		}
	}
	printed(t, "%.5f", Saving(Four, rad(45), rad(90)), "1.41421")
	for d := 0; d < 8; d++ { // the price is 1 along the axes and the diagonals
		a := rad(45 * float64(d))
		printed(t, "%.5f", Eight(math.Cos(a), math.Sin(a)), "1.00000")
	}
}
