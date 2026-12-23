package hadamard

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g (tolerance %g)", name, got, want, tol)
	}
}

// cloud returns n random points at distance at most rho from (0, 0, 1).
func cloud(r *rand.Rand, n int, rho float64) []Point {
	A := make([]Point, n)
	for i := range A {
		A[i] = At(rho*math.Sqrt(r.Float64()), 2*math.Pi*r.Float64())
	}
	return A
}

func plane(x float64) float64 { return x }

const deg = math.Pi / 180

func TestHinge(t *testing.T) {
	near(t, "third side of 1, 1, 60 degrees", ThirdSide(1, 1, 60*deg), 1.11633, 1e-5)
	near(t, "its cosh", math.Cosh(ThirdSide(1, 1, 60*deg)), (math.Pow(math.Cosh(1), 2)+1)/2, 1e-13)
	near(t, "third side of 2, 2, 90 degrees", ThirdSide(2, 2, 90*deg), 3.34190, 1e-5)
	for _, w := range Angles(math.Sinh, 1, 1, 1) {
		near(t, "angle for the sides 1, 1, 1", w/deg, 52.643, 5e-4)
	}
	near(t, "angle by points", ThirdSide(1, 1, Angles(math.Sinh, 1, 1, 1)[0]), 1, 1e-13)
	near(t, "by points", Dist(At(1, 0.2), At(1, 0.2+60*deg)), ThirdSide(1, 1, 60*deg), 1e-13)
}

func TestTriangles(t *testing.T) {
	r := rand.New(rand.NewPCG(8, 8))
	for range 1000 {
		A := cloud(r, 3, 2.5)
		a, b, c := Dist(A[1], A[2]), Dist(A[2], A[0]), Dist(A[0], A[1])
		if min(a+b-c, b+c-a, c+a-b) < 1e-3 {
			continue
		}
		h, e := Angles(math.Sinh, a, b, c), Angles(plane, a, b, c)
		near(t, "sum in the plane", e[0]+e[1]+e[2], math.Pi, 1e-9)
		near(t, "side from the hinge", ThirdSide(a, b, h[2]), c, 1e-8)
		for i := range h {
			if h[i] >= e[i] {
				t.Fatalf("angle %v is not below the plane angle %v", h[i], e[i])
			}
		}
		for range 10 {
			curved, flat := Chords(A[0], A[1], A[2], r.Float64(), r.Float64())
			if curved > flat+1e-12 {
				t.Fatalf("chord %v, in the plane %v", curved, flat)
			}
		}
	}
}

func TestBall(t *testing.T) {
	r := rand.New(rand.NewPCG(8, 9))
	for range 300 {
		A := cloud(r, 2+r.IntN(9), 2)
		c, rad, _ := Ball(A, 0)
		for k := range A {
			d, s, rounds := Ball(A, k)
			near(t, "centre from another start", Dist(c, d), 0, 1e-9)
			near(t, "radius from another start", s, rad, 1e-9)
			if rounds > 12 {
				t.Errorf("%d rounds", rounds)
			}
		}
		// thm:chad-cat0 for the segments from c: F(z) >= r^2 + d(c, z)^2.
		for range 10 {
			z := cloud(r, 1, 3)[0]
			_, f := Farthest(A, z)
			if f*f < rad*rad+math.Pow(Dist(c, z), 2)-1e-9 {
				t.Fatalf("F(z) = %v is too small", f*f)
			}
		}
	}
}

func TestWalk(t *testing.T) {
	r := rand.New(rand.NewPCG(8, 10))
	for range 50 {
		A := cloud(r, 5, 2)
		c, rad, _ := Ball(A, 0)
		w := Walk(A, cloud(r, 1, 6)[0], 400)
		first := math.Pow(Dist(w[0], c), 2)
		for i, z := range w {
			// The bound of alg:chad-centre.
			if D, d := (first+float64(i)*rad*rad)/float64((i+1)*(i+1)), Dist(z, c); d*d > D+1e-9 {
				t.Fatalf("step %d: distance %v, radius %v", i, d, rad)
			}
		}
	}
}

func TestAxis(t *testing.T) {
	for _, l := range []float64{0.5, math.Log(4)} {
		for _, h := range []float64{0, 0.5, 1.5} {
			p := At(h, math.Pi/2) // at distance h from the axis
			want := 2 * math.Asinh(math.Cosh(h)*math.Sinh(l/2))
			near(t, "displacement", Dist(p, Boost(l, p)), want, 1e-12)
		}
	}
}

// TestTenPoints is exr:chad-hundred-centres.
func TestTenPoints(t *testing.T) {
	r := rand.New(rand.NewPCG(8, 11))
	var pairs, rounds, most, steps, last int
	for range 100 {
		A := cloud(r, 10, 2)
		c, rad, n := Ball(A, 0)
		rounds, most = rounds+n, max(most, n)
		on := 0
		for _, a := range A {
			if math.Abs(Dist(a, c)-rad) < 1e-9 {
				on++
			}
		}
		if on == 2 {
			pairs++
		}
		w := Walk(A, A[0], 500)
		i := len(w) - 1
		for i >= 0 && Dist(w[i], c) <= 0.01 {
			i--
		}
		steps, last = steps+i+1, max(last, i+1)
	}
	t.Logf("two points fix %d of the 100 balls; rounds: mean %.2f, most %d; steps to 0.01: mean %.1f, most %d", pairs,
		float64(rounds)/100, most, float64(steps)/100, last)
}
