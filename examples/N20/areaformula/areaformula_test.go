package areaformula

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.9g, want %.9g", name, got, want)
	}
}

func norm(x []float64) float64 {
	s := 0.0
	for _, a := range x {
		s += a * a
	}
	return math.Sqrt(s)
}

func TestJacobian(t *testing.T) {
	near(t, "parallelogram", Jacobian2([3]float64{1, 0, 1}, [3]float64{0, 2, 1}), 3, 1e-12)
	near(t, "second matrix", Jacobian2([3]float64{1, 2, 2}, [3]float64{2, 1, -2}), 9, 1e-12)
	near(t, "third matrix", Jacobian2([3]float64{1, 1, 0}, [3]float64{0, 1, 1}), math.Sqrt(3), 1e-12)
	near(t, "rank one", Jacobian2([3]float64{1, 2, 3}, [3]float64{2, 4, 6}), 0, 1e-6)
}

func TestLantern(t *testing.T) {
	near(t, "A(10, 10)", Lantern(10, 10), 6.88, 0.005)
	near(t, "A(10, 30)", Lantern(10, 30), 10.98, 0.005)
	near(t, "A(10, 100)", Lantern(10, 100), 30.87, 0.005)
	near(t, "A(1000, 1000)", Lantern(300, 300), 2*math.Pi, 1e-3)
	for _, c := range [][2]int{{10, 10}, {7, 31}} {
		s, n := math.Pi/float64(c[0]), float64(c[1])
		want := 2 * float64(c[0]) * math.Sin(s) * math.Hypot(1, n*(1-math.Cos(s)))
		near(t, "formula", Lantern(c[0], c[1]), want, 1e-9)
	}
}

func TestArea(t *testing.T) {
	const full = 2 * math.Pi
	torus := func(s, t float64) [3]float64 {
		r := 2 + math.Cos(s)
		return [3]float64{r * math.Cos(t), r * math.Sin(t), math.Sin(s)}
	}
	near(t, "torus", Area(torus, 0, full, 0, full, 100), 78.93, 0.005)
	near(t, "torus, fine", Area(torus, 0, full, 0, full, 500), 8*math.Pi*math.Pi, 2e-3)
	near(t, "torus twice", Area(torus, 0, 2*full, 0, full, 200)/(8*math.Pi*math.Pi), 2, 1e-3)
	sphere := func(z, s float64) [3]float64 {
		c := math.Sqrt(1 - z*z)
		return [3]float64{c * math.Cos(s), c * math.Sin(s), z}
	}
	near(t, "zone of a sphere", Area(sphere, -0.5, 0.25, 0, full, 400), full*0.75, 1e-3)
	cone := func(r, s float64) [3]float64 { return [3]float64{r * math.Cos(s), r * math.Sin(s), 2 * r} }
	near(t, "cone", Area(cone, 0, 1, 0, full, 400), math.Pi*math.Sqrt(5), 1e-3)
	waist := func(z, s float64) [3]float64 {
		r := math.Abs(z)
		return [3]float64{r * math.Cos(s), r * math.Sin(s), z}
	}
	near(t, "double cone", Area(waist, -1, 1, 0, full, 400), 2*math.Sqrt2*math.Pi, 1e-3)
	saddle := func(x, y float64) [3]float64 { return [3]float64{x, y, (2 + x*x - y*y) / 4} }
	near(t, "graph", Area(saddle, 0, 1, 0, 1, 400), 1.0790, 5e-5)
	near(t, "16 tangent parallelograms", Area(saddle, 0, 1, 0, 1, 4), 1.0779, 5e-5)
}

func TestLevelArea(t *testing.T) {
	for _, c := range []struct{ N, n int }{{30, 2}, {60, 2}, {120, 2}, {30, 3}, {60, 3}, {120, 3}} {
		want := map[int]float64{302: 6.277, 602: 6.295, 1202: 6.281, 303: 12.593, 603: 12.581, 1203: 12.563}[10*c.N+c.n]
		near(t, "sphere", LevelArea(norm, c.n, 1.5, 1, 6/float64(c.N), c.N), want, 5e-4)
	}
	near(t, "empty level", LevelArea(norm, 2, 1.5, 7, 0.1, 30), 0, 0)
	near(t, "strip too thin", LevelArea(Quartic, 2, 4, 9, 0.05, 200), 11.48, 0.005)
	near(t, "length for t = 9", QuarticLength(9, 20000), 17.67, 0.005)
}

func TestQuartic(t *testing.T) {
	for _, c := range [][4]float64{{0.25, 0.049, 4.875, 4.878}, {1, 0.113, 10.101, 10.479}, {2, 0.176, 10.952, 10.950}, {4, 0.277, 13.353, 13.355}} {
		delta := 0.08 * math.Sqrt(c[0]*(1+math.Sqrt(c[0])))
		near(t, "delta", delta, c[1], 5e-4)
		near(t, "grid", LevelArea(Quartic, 2, 3.5, c[0], delta, 700), c[2], 5e-4)
		near(t, "integral", QuarticLength(c[0], 20000), c[3], 5e-4)
	}
	near(t, "finer grid for t = 1", LevelArea(Quartic, 2, 3.5, 1, 0.04*math.Sqrt2, 1400), 10.209, 5e-4)
	for _, v := range []float64{0.25, 1, 4, 9} { // the bound of |Du| on the level line
		q, most := math.Sqrt(v), 0.0
		for i := range 2000 {
			s := math.Pi * float64(i) / 1000
			if a := 1 + q*math.Cos(s); a >= 0 {
				most = math.Max(most, math.Hypot(4*math.Sqrt(a)*q*math.Cos(s), 2*q*math.Sin(s)))
			}
		}
		near(t, "largest gradient", most, 4*math.Sqrt(v*(1+q)), 1e-9)
	}
}

func TestSlot(t *testing.T) {
	near(t, "from the left", SlotLength(0.5-1e-9), 11+1.5*math.Pi, 1e-6)
	near(t, "at 1/2", SlotLength(0.5), 10+1.5*math.Pi, 1e-9)
	near(t, "from the right", SlotLength(0.5+1e-12), 9+1.5*math.Pi, 1e-5)
	volume := func(r float64) float64 { // the area of {SlotDist <= r} on a grid
		const N = 700
		count := 0
		for i := range N {
			for j := range N {
				if SlotDist(-1.5+6*(float64(i)+0.5)/N, -1.5+6*(float64(j)+0.5)/N) <= r {
					count++
				}
			}
		}
		return float64(count) * 36 / (N * N)
	}
	for _, c := range [][2]float64{{0, 0.25}, {0.25, 0.49}, {0.51, 1}, {1, 1.4}} {
		sum := 0.0
		for i := range 1000 {
			sum += SlotLength(c[0]+(c[1]-c[0])*(float64(i)+0.5)/1000) * (c[1] - c[0]) / 1000
		}
		near(t, "area between two levels", volume(c[1])-volume(c[0]), sum, 0.06)
	}
}

func TestShadow(t *testing.T) {
	cube := make([][3]float64, 8)
	for i := range cube {
		cube[i] = [3]float64{float64(i & 1), float64(i >> 1 & 1), float64(i >> 2 & 1)}
	}
	near(t, "along an edge", Shadow(cube, 1, 0), 1, 1e-9)
	near(t, "along the diagonal of a face", Shadow(cube, 0, math.Pi/4), math.Sqrt2, 1e-9)
	near(t, "along the diagonal", Shadow(cube, 1/math.Sqrt(3), math.Pi/4), math.Sqrt(3), 1e-9)
	near(t, "mean shadow of the cube", MeanShadow(cube, 50), 1.501, 5e-4)
	var tin [][3]float64 // a cylinder with r = 1 and h = 2
	for i := range 120 {
		s := math.Pi * float64(i) / 60
		tin = append(tin, [3]float64{math.Cos(s), math.Sin(s), 0}, [3]float64{math.Cos(s), math.Sin(s), 2})
	}
	for _, z := range []float64{0, 0.3, 0.8} {
		near(t, "shadow of the cylinder", Shadow(tin, z, 1), math.Pi*z+4*math.Sqrt(1-z*z), 5e-3)
	}
	near(t, "mean shadow of the cylinder", MeanShadow(tin, 25), 1.5*math.Pi, 1e-2)
}
