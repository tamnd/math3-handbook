package comparison

import (
	"math"
	"math/rand/v2"
	"testing"
)

const degree = math.Pi / 180

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.7f, want %.7f", name, got, want)
	}
}

// TestModel holds the numbers of Section 9.1, of the triangle with three sides 1, and of the first exercise.
func TestModel(t *testing.T) {
	for _, c := range []struct{ k, side, angle, right float64 }{
		{1, 0.86851, 69.465165, 1.274556}, {0, 1, 60, 1.414214}, {-1, 1.11633, 52.643240, 1.513374},
	} {
		near(t, "side", Side(c.k, 1, 1, 60*degree), c.side, 5e-6)
		near(t, "angle", Angle(c.k, 1, 1, 1)/degree, c.angle, 5e-6)
		near(t, "right angle", Side(c.k, 1, 1, 90*degree), c.right, 5e-6)
	}
	r := rand.New(rand.NewPCG(9, 1))
	for range 1000 {
		k, a, b, g := 2*r.Float64()-1, 0.1+2*r.Float64(), 0.1+2*r.Float64(), 0.1+3*r.Float64()
		c := Side(k, a, b, g)
		near(t, "angle of the hinge", Angle(k, a, b, c), g, 1e-7)
		cs := math.Cos(math.Sqrt(max(0, k))*a) * math.Cosh(math.Sqrt(max(0, -k))*a) // cs_k(a)
		// the law of cosines, multiplied by k: cs_k(c) = cs_k(a)cs_k(b) + k sn_k(a)sn_k(b) cos g
		f := func(x float64) float64 {
			if k > 0 {
				return math.Cos(math.Sqrt(k) * x)
			}
			return math.Cosh(math.Sqrt(-k) * x)
		}
		near(t, "cs", cs, f(a), 1e-12)
		near(t, "law of cosines", f(c), f(a)*f(b)+k*Sn(k, a)*Sn(k, b)*math.Cos(g), 1e-12)
	}
	// Two sides of length pi at a right angle on the sphere of radius 2/3, and the model with k = 1.
	near(t, "sphere of radius 2/3", Side(9.0/4, math.Pi/3, math.Pi/3, math.Pi/2), math.Pi/3, 1e-12)
}

// TestLongHinge: on the sphere of radius 2/3 each geodesic from the north pole is on the equator at the time
// pi. The ends of two sides of length pi with a right angle have the distance pi/3, and the model with k = 1 gives 0.
func TestLongHinge(t *testing.T) {
	s := Ellipsoid(2.0/3, 2.0/3, 2.0/3)
	x, y, d, ok := s.Hinge([3]float64{0, 0, 2.0 / 3}, [3]float64{1, 0, 0}, math.Pi, math.Pi, math.Pi/2, 0.02)
	if !ok || math.Abs(x[2])+math.Abs(y[2]) > 1e-6 {
		t.Errorf("the ends %v and %v are not on the equator", x, y)
	}
	near(t, "model", Side(1, math.Pi, math.Pi, math.Pi/2), 0, 1e-7)
	near(t, "ends", d, math.Pi/3, 1e-6)
}

// TestParaboloid: the hinge 1, 1, 60 degrees at the vertex, between the models for K = 1 and K = 0.
func TestParaboloid(t *testing.T) {
	near(t, "K at the vertex", Paraboloid.Curvature([3]float64{}), 1, 1e-15)
	x, _, d, ok := Paraboloid.Hinge([3]float64{}, [3]float64{1, 0, 0}, 1, 1, 60*degree, 0.02)
	near(t, "end distance", d, 0.910548, 1e-6)
	t.Logf("end at the distance %.6f from the axis, K = %.5f there, end distance %.6f", math.Hypot(x[0], x[1]), Paraboloid.Curvature(x), d)
	if !ok || d < Side(1, 1, 1, 60*degree) || d > 1 {
		t.Errorf("end distance %g", d)
	}
}

// Section 9.9: the ellipsoid with the half axes 1, 1.2, 1.5 has 0.30864 <= K <= 1.5625.
var (
	body   = Ellipsoid(1, 1.2, 1.5)
	lo, hi = 1 / (1.2 * 1.2 * 1.5 * 1.5), 1.5 * 1.5 / (1.2 * 1.2)
)

func TestEllipsoidHinge(t *testing.T) {
	near(t, "least K", body.Curvature([3]float64{1, 0, 0}), lo, 1e-12)
	near(t, "largest K", body.Curvature([3]float64{0, 0, 1.5}), hi, 1e-12)
	p := [3]float64{math.Sin(1.1) * math.Cos(0.5), 1.2 * math.Sin(1.1) * math.Sin(0.5), 1.5 * math.Cos(1.1)}
	x, y, d, ok := body.Hinge(p, [3]float64{0, 0, 1}, 1, 1, 60*degree, 0.01)
	if !ok {
		t.Error("no geodesic between the ends")
	}
	near(t, "K(p)", body.Curvature(p), 0.44812, 5e-6)
	near(t, "end distance", d, 0.921433, 1e-6)
	near(t, "model for the largest K", Side(hi, 1, 1, 60*degree), 0.79102, 5e-6)
	near(t, "model for the least K", Side(lo, 1, 1, 60*degree), 0.96071, 5e-6)
	// the triangle p, x, y: the angles at p, x, y and the angles of the two model triangles
	at := func(x, y, z [3]float64) float64 {
		_, u, _ := body.Shoot(x, y, body.tangent(x, add(y, -1, x)), 1, 0.01)
		_, v, _ := body.Shoot(x, z, body.tangent(x, add(z, -1, x)), 1, 0.01)
		return math.Acos(dot(u, v)) / degree
	}
	for _, c := range []struct {
		name      string
		got, want float64
	}{
		{"angle at p", at(p, x, y), 60}, {"angle at x", at(x, p, y), 69.6042}, {"angle at y", at(y, p, x), 68.1488},
		{"model for the least K, p", Angle(lo, 1, 1, d) / degree, 57.3729},
		{"model for the least K, x", Angle(lo, 1, d, 1) / degree, 65.0670},
		{"model for the largest K, p", Angle(hi, 1, 1, d) / degree, 70.0399},
		{"model for the largest K, x", Angle(hi, 1, d, 1) / degree, 77.5404},
	} {
		near(t, c.name, c.got, c.want, 1e-4)
	}
}

// TestThousandHinges is the Compute exercise. The sides are below 1.25, so a + b is less than pi/sqrt(1.5625), which is
// at most the injectivity radius. So a geodesic from x to y with a length of at most a + b is the shortest one.
func TestThousandHinges(t *testing.T) {
	r := rand.New(rand.NewPCG(9, 2))
	least, most := 1.0, 0.0
	for range 1000 {
		n := func() [3]float64 { return [3]float64{r.NormFloat64(), r.NormFloat64(), r.NormFloat64()} }
		p := n()
		p = add([3]float64{}, 1/math.Sqrt(p[0]*p[0]+p[1]*p[1]/1.44+p[2]*p[2]/2.25), p)
		a, b, g := 0.25+r.Float64(), 0.25+r.Float64(), math.Pi*(0.05+0.95*r.Float64())
		_, _, d, ok := body.Hinge(p, n(), a, b, g, 0.1)
		low, high := Side(hi, a, b, g), Side(lo, a, b, g)
		if !ok || d > a+b || d < low-1e-5 || d > high+1e-5 {
			t.Errorf("hinge at %.4f with %.4f, %.4f, %.4f: %.6f is not between %.6f and %.6f", p, a, b, g, d, low, high)
		}
		if high-low > 1e-3 {
			least, most = min(least, (d-low)/(high-low)), max(most, (d-low)/(high-low))
		}
	}
	t.Logf("position between the two models: from %.4f to %.4f", least, most)
}

func TestShortGenerators(t *testing.T) {
	r := rand.New(rand.NewPCG(9, 3))
	for i := range 10 {
		b := make([][]float64, 3)
		for j := range b {
			b[j] = []float64{0.4 * r.NormFloat64(), 0.4 * r.NormFloat64(), 0.4 * r.NormFloat64()}
			b[j][j]++
		}
		v := ShortGenerators(b)
		t.Logf("lattice %d: %d generators, least angle %.3f", i, len(v), LeastAngle(v))
		if a := LeastAngle(v); a < 60-1e-9 {
			t.Errorf("lattice %d: least angle %g", i, a)
		}
	}
	hexagon := ShortGenerators([][]float64{{1, 0}, {0.5, math.Sqrt(3) / 2}})
	near(t, "hexagonal lattice", LeastAngle(hexagon), 60, 1e-9)
	// The lattice in R^4 of the unit vectors and h = (1, 1, 1, 1)/2 has no vector that is shorter than 1. In the basis
	// e1, e2, e3, h the vector e4 is 2h - e1 - e2 - e3. The choice e1, e2, e3, e4, h gives five short generators.
	var sub [][]int
	for i, c := range [][]int{{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {-1, -1, -1, 2}, {0, 0, 0, 1}} {
		if member(sub, c) {
			t.Errorf("vector %d is in the subgroup of the earlier ones", i+1)
		}
		sub = insert(sub, append([]int{}, c...))
	}
	half := 0.5
	near(t, "five generators", LeastAngle([][]float64{
		{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}, {half, half, half, half}}), 60, 1e-9)
}

// TestExamples holds the other numbers of the text, on surfaces of revolution and on spheres.
func TestExamples(t *testing.T) {
	// a point of the paraboloid at the distance f from the axis has the distance arc(f) from the lowest point
	arc := func(f float64) float64 { return (f*math.Sqrt(1+f*f) + math.Asinh(f)) / 2 }
	near(t, "distance of the circle", arc(1), 1.14779, 5e-6)
	near(t, "cot", 1/math.Tan(arc(1)), 0.45018, 5e-6)
	near(t, "1/r", 1/arc(1), 0.87124, 5e-6)
	near(t, "Hess r", (arc(1+1e-5)-arc(1-1e-5))/2e-5, math.Sqrt2, 1e-8) // 1/f'
	x := Paraboloid.flow([3]float64{}, [3]float64{1, 0, 0}, 1.2, 0.01).x
	near(t, "arc on the paraboloid", 1.2*x[0], 1.2439, 5e-5)
	near(t, "arc on the sphere", 1.2*math.Sin(1.2), 1.1184, 5e-5)
	near(t, "right angle, k = 1", Side(1, 0.3, 0.4, 90*degree), 0.49510, 5e-6)
	near(t, "sum of the angles", math.Floor(300*Angle(1, 1, 1, 1)/degree)/100, 208.39, 1e-9)
	near(t, "lattice", math.Atan2(1.1, 0.3)/degree, 74.74, 1e-2)
	// the spheroid with the half axes 1, 1, 0.6
	s := Ellipsoid(1, 1, 0.6)
	x = s.flow([3]float64{1, 0, 0}, [3]float64{0, 0, 1}, 0.4, 0.01).x
	near(t, "curve at the distance 0.4", 2*math.Pi*x[0], 5.153, 5e-4)
	near(t, "lower bound", 2*math.Pi*math.Cos(0.4/0.6), 4.938, 5e-4)
	near(t, "upper bound", 2*math.Pi*math.Cos(0.6*0.4), 6.103, 5e-4)
	near(t, "half meridian", s.flow([3]float64{1, 0, 0}, [3]float64{0, 0, 1}, 2.55266, 0.005).x[2], 0, 1e-4)
	for _, c := range []struct{ c, want float64 }{{1.2, 0.48225}, {0.8, 0.4096}} {
		s := Ellipsoid(1, 1, c.c)
		u, v := s.Curvature([3]float64{1, 0, 0}), s.Curvature([3]float64{0, 0, c.c})
		near(t, "pinching", min(u, v)/max(u, v), c.want, 5e-6)
	}
}
