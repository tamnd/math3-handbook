package bergman

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s is %v, want %v", name, got, want)
	}
}

const tiny = 1e-300 // stands for |w|² = 0

func TestKernel(t *testing.T) {
	near(t, "the ball at 0", Diagonal(Ball, tiny, tiny, 3), 0.2026, 5e-5)
	near(t, "the bidisc at 0", Diagonal(Bidisc, tiny, tiny, 3), 0.1013, 5e-5)
	near(t, "the ball at (1/2, 0)", Diagonal(Ball, 0.25, tiny, 80), 0.4803, 5e-5)
	near(t, "the bidisc at (1/2, 0)", Diagonal(Bidisc, 0.25, tiny, 80), 0.1801, 5e-5)
}

func TestEllipsoid(t *testing.T) {
	near(t, "the volume", math.Exp(Ellipsoid(0, 0)), 6.580, 5e-4)
	for _, c := range []struct{ x, y, want float64 }{
		{tiny, tiny, 0.1520}, {0.25, tiny, 0.3120}, {tiny, 0.25, 0.3302},
	} {
		near(t, "the series", Diagonal(Ellipsoid, c.x, c.y, 100), c.want, 5e-5)
		near(t, "the closed form", EllipsoidClosed(c.x, c.y), c.want, 5e-5)
	}
}

func TestLimit(t *testing.T) {
	e, nu := [2]float64{1, 0}, [2]float64{1, 0}
	// The ball at (1, 0): the second coordinate is 0, so we use the closed form.
	for _, c := range []struct{ d, want float64 }{{0.1, 0.02954}, {0.01, 0.02571}} {
		z := e[0] - c.d*nu[0]
		near(t, "d³K on the ball", math.Pow(c.d, 3)*2/(math.Pi*math.Pi*math.Pow(1-z*z, 3)), c.want, 5e-6)
	}
	p := [2]float64{math.Sqrt(3) / 2, 1 / math.Sqrt2}
	nu = [2]float64{math.Sqrt(3. / 5), math.Sqrt(2. / 5)}
	near(t, "d = 0.1", Limit(Ellipsoid, p, nu, 0.1, 200), 0.03872, 5e-6)
	near(t, "d = 0.01", Limit(Ellipsoid, p, nu, 0.01, 2000), 0.03648, 5e-6)
	z, w := p[0]-0.0001*nu[0], p[1]-0.0001*nu[1]
	near(t, "d = 0.0001", 1e-12*EllipsoidClosed(z*z, w*w), 0.03625, 5e-6)
}

func TestAnnulus(t *testing.T) {
	near(t, "K at 0.8", Annulus(0.1, 0.64)/(math.Pi*0.64), 2.575, 5e-4)
	near(t, "K at 0.15", Annulus(0.1, 0.0225)/(math.Pi*0.0225), 23.84, 5e-3)
	near(t, "the value at |z|² = r", Annulus(0.1, -0.1), 0.050, 5e-4)
	near(t, "the limit at the boundary", Annulus(0.1, -0.999), -0.053, 5e-4)
	near(t, "the zero", Zero(0.1), 0.568, 5e-4)
}
