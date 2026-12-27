package reduction

import (
	"math"
	"math/rand/v2"
	"testing"
)

var sides = [4]float64{1, 2, 2, 2.5}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func TestDiagonalRange(t *testing.T) {
	a, b := DiagonalRange(sides)
	near(t, "a", a, 1, 1e-12)
	near(t, "b", b, 3, 1e-12)
	near(t, "area", Area(sides), 4*math.Pi, 1e-12)
	// The other diagonal has another range of the same length.
	a, b = DiagonalRange([4]float64{2, 2, 2.5, 1})
	near(t, "a", a, 1.5, 1e-12)
	near(t, "b", b, 3.5, 1e-12)
	near(t, "area of 3, 4, 5, 5.5", Area([4]float64{3, 4, 5, 5.5}), 12*math.Pi, 1e-12)
	if Area([4]float64{1, 1, 1, 9}) != 0 {
		t.Error("the space of a long side is not empty")
	}
}

func TestQuadrilateralAndBend(t *testing.T) {
	for _, d := range []float64{1.2, 2, 2.9} {
		u := Quadrilateral(sides, d, 0.4)
		for _, s := range []float64{0, 1, 2.5, 2 * math.Pi} {
			v := Bend(u, s)
			w := Quadrilateral(sides, d, 0.4+s)
			sum := Vec{}
			for j := range v {
				near(t, "side", norm(v[j]), sides[j], 1e-12)
				near(t, "bent side", norm(add(v[j], scale(-1, w[j]))), 0, 1e-12)
				sum = add(sum, v[j])
			}
			near(t, "sum", norm(sum), 0, 1e-12)
			near(t, "diagonal", norm(add(v[0], v[1])), d, 1e-12)
		}
	}
}

// The field of the bending flow is the Hamiltonian field of the diagonal for
// the form x.(v x w)/|x|^2 on each sphere.
func TestBendIsHamiltonian(t *testing.T) {
	u := Quadrilateral(sides, 1.7, 1.1)
	const h = 1e-5
	plus, minus := Bend(u, h), Bend(u, -h)
	length := func(e float64, j int, a Vec) float64 {
		v := u
		v[j] = Rotate(scale(1/norm(a), a), e*norm(a), u[j])
		return norm(add(v[0], v[1]))
	}
	for j := range 2 {
		for _, a := range []Vec{{1, 0, 0}, {0, 1, 0}, {0.3, -0.2, 1}} {
			field := scale(1/(2*h), add(plus[j], scale(-1, minus[j])))
			v := cross(a, u[j])
			form := dot(u[j], cross(field, v)) / dot(u[j], u[j])
			slope := (length(h, j, a) - length(-h, j, a)) / (2 * h)
			near(t, "form", form, slope, 1e-8)
		}
	}
}

func TestSampleArea(t *testing.T) {
	area, hits := SampleArea(rand.New(rand.NewPCG(16, 6)), sides, 0.3, 10_000_000)
	t.Logf("area %.3f from %d hits, exact %.3f", area, hits, Area(sides))
	near(t, "sampled area", area, 4*math.Pi, 0.04*4*math.Pi)
}

func TestLevelVolumes(t *testing.T) {
	v := LevelVolumes(rand.New(rand.NewPCG(16, 6)), 200_000, 4)
	t.Logf("densities %.4f", v)
	for i, x := range v {
		near(t, "density", x, math.Pi*(2*float64(i)+1)/8, 0.03)
	}
}

func TestSphereIntegral(t *testing.T) {
	for _, s := range []float64{-2, 0.5, 1, 3} {
		exact := 2 * math.Pi / s * (math.Exp(s) - math.Exp(-s))
		near(t, "sphere", SphereIntegral(s, 4000), exact, 1e-4)
		// H = 2 pi h has the weights -1 at the north pole and 1 at the south pole.
		poles := []FixedPoint{{2 * math.Pi, []float64{-1}}, {-2 * math.Pi, []float64{1}}}
		near(t, "poles", FixedPointSum(poles, s/(2*math.Pi)), exact, 1e-10)
	}
}

func TestPlaneIntegral(t *testing.T) {
	points := []FixedPoint{
		{0, []float64{1, 2}}, {math.Pi, []float64{-1, 1}}, {2 * math.Pi, []float64{-2, -1}},
	}
	for _, s := range []float64{-0.7, 0.3, 0.5} {
		got := PlaneIntegral(s, 1000)
		near(t, "plane", got/FixedPointSum(points, s), 1, 1e-5)
	}
	near(t, "volume", PlaneIntegral(0, 1000), math.Pi*math.Pi/2, 1e-9)
}
