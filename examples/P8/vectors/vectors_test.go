package vectors

import (
	"math"
	"math/rand/v2"
	"testing"
)

func gen(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", what, got, want, tol)
	}
}

// The closed form of the mean length against the values in the text and
// against an integral of the density of the length.
func TestMeanLength(t *testing.T) {
	for _, c := range []struct {
		n        int
		mean, sd float64
	}{{2, 1.2533, 0.6551}, {3, 1.5958, 0.6734}, {20, 4.4166, 0.7026}, {100, 9.9750, 0.7062}, {1000, 31.6149, 0.7070}} {
		near(t, "mean", MeanLength(c.n), c.mean, 6e-5)
		near(t, "sd", math.Sqrt(VarLength(c.n)), c.sd, 6e-5)
	}
	near(t, "n = 3", MeanLength(3), 2*math.Sqrt(2/math.Pi), 1e-12)
	for _, n := range []int{1, 2, 3, 10, 100, 1000} {
		lg, _ := math.Lgamma(float64(n) / 2)
		const steps = 20000
		top := math.Sqrt(float64(n)) + 12
		h := top / steps
		mass, mean := 0.0, 0.0
		for k := range steps {
			r := (float64(k) + 0.5) * h
			f := math.Exp(float64(n-1)*math.Log(r) - r*r/2 - lg - (float64(n)/2-1)*math.Ln2)
			mass += f * h
			mean += r * f * h
		}
		near(t, "mass", mass, 1, 1e-6)
		near(t, "mean by an integral", mean, MeanLength(n), 1e-6)
	}
}

// The mean of |g| in a sample against the closed form.
func TestSampleLength(t *testing.T) {
	for _, c := range []struct{ n, pairs int }{{3, 200000}, {100, 20000}, {1000, 2000}} {
		n, root := c.n, math.Sqrt(float64(c.pairs))
		l, a := LengthsAndAngles(gen(1), n, c.pairs)
		near(t, "sample mean", l.Mean, MeanLength(n), 5*math.Sqrt(VarLength(n))/root)
		near(t, "sample angle", a.Mean, 90, 5*a.SD/root)
		t.Logf("n = %d: length %.3f sd %.3f in [%.2f, %.2f]; angle %.2f sd %.2f in [%.1f, %.1f]",
			n, l.Mean, l.SD, l.Min, l.Max, a.Mean, a.SD, a.Min, a.Max)
	}
}

// The points of the sphere have length 1 and coordinates with the second
// moment 1/n; the points of the ball have P(|U| <= r) = r^n.
func TestSphereAndBall(t *testing.T) {
	const n, m = 7, 10000
	rng := gen(2)
	second := make([]float64, n)
	in := 0
	for range m {
		x := Sphere(rng, n)
		near(t, "length", Norm(x), 1, 1e-12)
		for i, v := range x {
			second[i] += v * v / m
		}
		if Norm(Ball(rng, n)) <= 0.9 {
			in++
		}
	}
	for i := range second {
		near(t, "second moment", second[i], 1.0/n, 0.01)
	}
	near(t, "P(|U| <= 0.9)", float64(in)/m, math.Pow(0.9, n), 0.025)
}

// The identity of the signs for 20 angles.
func TestSignIdentity(t *testing.T) {
	const m = 20000
	for k := range 20 {
		alpha := math.Pi * (float64(k) + 0.5) / 20
		near(t, "mean of the signs", SignMean(alpha, m), 2/math.Pi*math.Asin(math.Cos(alpha)), 3e-4)
	}
}

// The matrix with the rows (1, 1) and (1, -1): 2 over signs, 2 sqrt 2 over
// unit vectors, and the constant of Krivine.
func TestGrothendieck(t *testing.T) {
	a := [][]float64{{1, 1}, {1, -1}}
	near(t, "sign maximum", SignMax(a), 2, 1e-12)
	const m = 720
	best := 0.0
	for i := range m { // u_1 at the angle 0; the best v_j point along the columns
		c, s := math.Cos(2*math.Pi*float64(i)/m), math.Sin(2*math.Pi*float64(i)/m)
		best = max(best, math.Hypot(1+c, s)+math.Hypot(1-c, s))
	}
	near(t, "vector maximum", best, 2*math.Sqrt2, 1e-12)
	near(t, "Krivine", math.Pi/(2*math.Log(1+math.Sqrt2)), 1.7822, 5e-5)
}

func TestCutFactor(t *testing.T) {
	alpha, v := MinCutFactor()
	near(t, "alpha", alpha, 2.3311, 5e-5)
	near(t, "alpha in degrees", alpha*180/math.Pi, 133.56, 5e-3)
	near(t, "factor", v, 0.878567, 1e-6)
	for k := 1; k <= 1000; k++ {
		if f := CutFactor(math.Pi * float64(k) / 1000); f < v-1e-12 {
			t.Errorf("CutFactor at %d/1000 of pi is %v, below %v", k, f, v)
		}
	}
	// The cycle with 5 vertices and the angle 4 pi / 5.
	near(t, "vector value", 5*(1-math.Cos(4*math.Pi/5))/2, 4.5225, 5e-5)
	near(t, "ratio", 4/(5*(1-math.Cos(4*math.Pi/5))/2), 0.8845, 5e-5)
}

func TestGreedy(t *testing.T) {
	for _, c := range []struct {
		eps         float64
		tries, kept int
	}{{0.3, 1000, 108}, {0.3, 10000, 161}, {0.1, 10000, 12}} { // and 214 for 0.3 and 100000
		kept := Greedy(gen(1), 50, c.eps, c.tries)
		near(t, "size", float64(len(kept)), float64(c.kept), 3)
		for i, x := range kept {
			for _, y := range kept[:i] {
				if math.Abs(Dot(x, y)) >= c.eps {
					t.Fatal("two kept vectors have a product of at least eps")
				}
			}
		}
		t.Logf("eps %v, %d tries: %d vectors", c.eps, c.tries, len(kept))
	}
}
