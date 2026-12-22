package fem

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", what, got, want)
	}
}

func TestLayers(t *testing.T) {
	flux, temp := Layers([]float64{0.5, 0.5}, []float64{1, 4}, 1, 0)
	near(t, "flux", flux, 1.6, 1e-12)
	near(t, "middle", temp[1], 0.2, 1e-12)
	near(t, "right end", temp[2], 0, 1e-12)
	// The wall of exr:ewk-three-layers.
	flux, temp = Layers([]float64{0.1, 0.2, 0.1}, []float64{0.5, 0.04, 0.5}, 20, 0)
	near(t, "flux of three layers", flux, 3.7037, 1e-4)
	near(t, "first joint", temp[1], 19.259, 1e-3)
	near(t, "second joint", temp[2], 0.741, 1e-3)
}

// torsion returns the value at the center of the solution of -Laplace u = 1 in
// the unit square and its integral, from the double sine series.
func torsion() (float64, float64) {
	center, integral := 0.0, 0.0
	for j := 1; j < 1200; j += 2 {
		for k := 1; k < 1200; k += 2 {
			a, b := float64(j), float64(k)
			c := 16 / (math.Pow(math.Pi, 4) * a * b * (a*a + b*b))
			sign := 1.0
			if (j+k)%4 == 0 {
				sign = -1
			}
			center += sign * c
			integral += c * 4 / (math.Pi * math.Pi * a * b)
		}
	}
	return center, integral
}

func TestUnitLoad(t *testing.T) {
	center, integral := torsion()
	near(t, "center of the series", center, 0.07367, 1e-5)
	near(t, "integral of the series", integral, 0.0351443, 1e-6)
	one := func(x, y float64) float64 { return 1 }
	last := 0.0
	for _, n := range []int{4, 8, 16, 32, 64} {
		m := Square(n)
		u := m.Solve(one)
		mid := u[(n/2)*(n+1)+n/2]
		err := math.Sqrt(integral - m.Energy(u))
		t.Logf("n = %d: center %.5f, energy error %.5f, quotient %.3f", n, mid, err, last/err)
		if n == 64 {
			near(t, "center", mid, 0.07367, 1e-4)
		}
		if n >= 16 {
			near(t, "quotient", last/err, 2, 0.1)
		}
		last = err
	}
}

func TestSine(t *testing.T) {
	pi := math.Pi
	f := func(x, y float64) float64 { return 2 * pi * pi * math.Sin(pi*x) * math.Sin(pi*y) }
	grad := func(x, y float64) (float64, float64) {
		return pi * math.Cos(pi*x) * math.Sin(pi*y), pi * math.Sin(pi*x) * math.Cos(pi*y)
	}
	lastE, lastM := 0.0, 0.0
	for _, n := range []int{4, 8, 16, 32, 64} {
		m := Square(n)
		u := m.Solve(f)
		e, worst := m.EnergyError(u, grad), 0.0
		for i, p := range m.P {
			worst = math.Max(worst, math.Abs(u[i]-math.Sin(pi*p[0])*math.Sin(pi*p[1])))
		}
		t.Logf("n = %d: energy error %.4f, quotient %.3f, vertex error %.5f, quotient %.3f", n, e, lastE/e, worst, lastM/worst)
		if n >= 16 {
			near(t, "quotient of the energy errors", lastE/e, 2, 0.1)
			near(t, "quotient of the vertex errors", lastM/worst, 4, 0.2)
		}
		lastE, lastM = e, worst
	}
}

func TestGalerkin(t *testing.T) {
	// The error is orthogonal to the functions of the mesh, so refinement
	// can only add energy.
	f := func(x, y float64) float64 { return math.Exp(x) * (1 + y) }
	coarse, fine := Square(8), Square(16)
	if a, b := coarse.Energy(coarse.Solve(f)), fine.Energy(fine.Solve(f)); a >= b {
		t.Errorf("energy %v on the coarse mesh, %v on the fine mesh", a, b)
	}
}

func TestCorner(t *testing.T) {
	// Exercise exr:ewk-fem-order: the quotients of the increments of the energy
	// rise to 4 in the square and fall to 2^(4/3) = 2.52 in the domain with a corner.
	one := func(x, y float64) float64 { return 1 }
	quotients := func(mesh func(int) Mesh) (q []float64) {
		var e []float64
		for _, n := range []int{4, 8, 16, 32, 64} {
			m := mesh(n)
			e = append(e, m.Energy(m.Solve(one)))
		}
		for i := 2; i < len(e); i++ {
			q = append(q, (e[i-1]-e[i-2])/(e[i]-e[i-1]))
		}
		return q
	}
	for i, q := range quotients(Square) {
		near(t, "square", q, []float64{3.606, 3.875, 3.962}[i], 1e-3)
	}
	for i, q := range quotients(Corner) {
		near(t, "corner", q, []float64{3.392, 3.348, 3.210}[i], 1e-3)
	}
}
