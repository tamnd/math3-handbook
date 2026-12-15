package graddescent

import (
	"math"
	"testing"
)

// The valley f(x, y) = (x^2 + 10 y^2) / 2 of the chapter, from (4, 1), with the
// eigenvalues 1 and 10 of its Hessian matrix.
func valley(p []float64) float64 { return (p[0]*p[0] + 10*p[1]*p[1]) / 2 }

func valleyGrad(p []float64) []float64 { return []float64{p[0], 10 * p[1]} }

func norm(p []float64) float64 { return math.Sqrt(dot(p, p)) }

// With t = 2/11 both coordinates are multiplied by 9/11 in size at each
// step, and the second one changes sign: the path zigzags.
func TestFixedValley(t *testing.T) {
	x0 := []float64{4, 1}
	path := Fixed(valleyGrad, x0, 2.0/11, 80)
	if e := math.Abs(path[1][0]-36.0/11) + math.Abs(path[1][1]+9.0/11); e > 1e-14 {
		t.Errorf("first step %v, want (36/11, -9/11)", path[1])
	}
	first := -1
	for k, x := range path {
		want := math.Pow(9.0/11, float64(k)) * norm(x0)
		if math.Abs(norm(x)-want) > 1e-12*norm(x0) {
			t.Errorf("k=%d: |x_k| = %v, want %v", k, norm(x), want)
		}
		if first < 0 && norm(x) <= 1e-6*norm(x0) {
			first = k
		}
	}
	if first != 69 {
		t.Errorf("the error falls below 1e-6 at step %d, want 69", first)
	}
}

// For t > 2/10 the second coordinate is multiplied by 1 - 10t < -1 and grows.
func TestFixedDiverges(t *testing.T) {
	path := Fixed(valleyGrad, []float64{4, 1}, 0.21, 50)
	if y := math.Abs(path[50][1]); math.Abs(y-math.Pow(1.1, 50)) > 1e-9*y {
		t.Errorf("|y_50| = %v, want 1.1^50", y)
	}
}

// Backtracking finds a step without knowing the eigenvalues, and f decreases
// at each step.
func TestBacktrackingValley(t *testing.T) {
	path := Backtracking(valley, valleyGrad, []float64{4, 1}, 1, 1e-4, 1e-8, 10000)
	last := path[len(path)-1]
	if norm(last) > 1e-7 {
		t.Errorf("last point %v is not near 0", last)
	}
	for k := 1; k < len(path); k++ {
		if valley(path[k]) >= valley(path[k-1]) {
			t.Fatalf("f does not decrease at step %d", k)
		}
	}
	if n := len(path) - 1; n < 60 || n > 100 {
		t.Errorf("valley: %d steps, want about 80", n)
	}
}

// On Rosenbrock's function gradient descent creeps along the curved valley:
// from (-1.2, 1) with t0 = 0.01 it needs about 6400 steps.
func TestBacktrackingRosenbrock(t *testing.T) {
	path := Backtracking(Rosenbrock, RosenbrockGrad, []float64{-1.2, 1}, 0.01, 1e-4, 1e-4, 100000)
	last := path[len(path)-1]
	if d := math.Hypot(last[0]-1, last[1]-1); d > 1e-3 {
		t.Errorf("last point %v is not near (1, 1)", last)
	}
	for k := 1; k < len(path); k++ {
		if Rosenbrock(path[k]) >= Rosenbrock(path[k-1]) {
			t.Fatalf("f does not decrease at step %d", k)
		}
	}
	if n := len(path) - 1; n < 5500 || n > 7500 {
		t.Errorf("Rosenbrock: %d steps, want about 6400", n)
	}
}

// The gradient of Rosenbrock's function agrees with central differences.
func TestRosenbrockGrad(t *testing.T) {
	const d = 1e-6
	for _, p := range [][]float64{{-1.2, 1}, {0.5, 0.3}, {1, 1}} {
		g := RosenbrockGrad(p)
		for i := range p {
			q, r := append([]float64(nil), p...), append([]float64(nil), p...)
			q[i] += d
			r[i] -= d
			if e := math.Abs((Rosenbrock(q)-Rosenbrock(r))/(2*d) - g[i]); e > 1e-4 {
				t.Errorf("p=%v, i=%d: error %g", p, i, e)
			}
		}
	}
}
