package recovery

import (
	"math"
	"math/rand/v2"
	"testing"
)

func seeded(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %v, want %v within %v", what, got, want, tol)
	}
}

func ones(n int) []float64 {
	v := make([]float64, n)
	for i := range v {
		v[i] = 1
	}
	return v
}

func TestSecondMomentAndPower(t *testing.T) {
	s := SecondMoment([][]float64{{1, 2}, {3, 0}})
	for i, want := range [][]float64{{5, 1}, {1, 2}} {
		for j := range want {
			near(t, "entry", s[i][j], want[j], 1e-15)
		}
	}
	// The matrix 5, 1, 1, 2 has the eigenvalues (7 +- sqrt 13)/2.
	norm, v := Power(seeded(1), s, 200)
	near(t, "norm", norm, (7+math.Sqrt(13))/2, 1e-12)
	near(t, "length", Norm(v), 1, 1e-12)
	if norm, _ = Power(seeded(1), Minus([][]float64{{1, 0}, {0, 1}}, ones(2)), 5); norm != 0 {
		t.Error("the norm of the zero matrix is", norm)
	}
}

func TestOrthonormal(t *testing.T) {
	rng := seeded(2)
	a, x := Gauss(rng, 4, 9), Gauss(rng, 1, 9)[0]
	q, c, err := Orthonormal(a, Apply(a, x))
	if err != nil {
		t.Fatal(err)
	}
	near(t, "distance", Distance(Apply(q, x), c), 0, 1e-12)
	for i := range q {
		for j := range q {
			want := 0.0
			if i == j {
				want = 1
			}
			near(t, "product", Dot(q[i], q[j]), want, 1e-12)
		}
	}
	if _, _, err = Orthonormal([][]float64{{1, 2}, {2, 4}}, []float64{1, 2}); err == nil {
		t.Error("dependent rows are not reported")
	}
}

// The first step for A = (3, 1) and b = 3 is in chk:aps-computing, and the
// solutions for (3, 1) and (1, 3) are in ex:aps-two-measurements.
func TestPlane(t *testing.T) {
	for _, k := range []struct{ a, b, x, y float64 }{{3, 1, 1, 0}, {1, 3, 0, 1.0 / 3}} {
		q, c, _ := Orthonormal([][]float64{{k.a, k.b}}, []float64{k.a})
		y, _, _ := LeastL1(q, c, 1e-12, 1000)
		near(t, "distance", Distance(y, []float64{k.x, k.y}), 0, 1e-9)
	}
	q, c, _ := Orthonormal([][]float64{{3, 1}}, []float64{3})
	y, _, steps := LeastL1(q, c, 0, 1)
	near(t, "first step", Distance(y, []float64{0.9, 0.3}), 0, 1e-12)
	if _, gap, n := LeastL1(q, []float64{0}, 1e-9, 9); steps != 1 || gap != 0 || n != 1 {
		t.Error("b = 0 needs more than one step")
	}
}

// The complete search goes through the 35 sets of 3 columns among 7.
func TestLeastL1AgainstAllBases(t *testing.T) {
	rng := seeded(4)
	for range 40 {
		a, b := Gauss(rng, 3, 7), Gauss(rng, 1, 3)[0]
		best := LeastOfBases(a, b)
		q, c, _ := Orthonormal(a, b)
		y, gap, _ := LeastL1(q, c, 1e-10, 200000)
		near(t, "residual", Distance(Apply(a, y), b), 0, 1e-9)
		near(t, "distance", Distance(y, best), 0, 1e-6)
		if gap > 1e-10 {
			t.Error("no convergence")
		}
	}
}

// The bound of prop:aps-stopping for early stops, with u the best solution and
// with u a random solution.
func TestStoppingBound(t *testing.T) {
	rng := seeded(6)
	for limit := 1; limit <= 30; limit++ {
		a, x := Gauss(rng, 3, 7), Gauss(rng, 1, 7)[0]
		b := Apply(a, x)
		q, c, _ := Orthonormal(a, b)
		y, d, _ := LeastL1(q, c, 0, limit)
		for _, u := range [][]float64{x, LeastOfBases(a, b)} {
			if Norm1(y) > Norm1(u)+d*(2*math.Sqrt(7)+Distance(u, y))+1e-9 {
				t.Error("the bound fails after", limit, "steps")
			}
		}
	}
}

func TestWidthBounds(t *testing.T) {
	// For s = n the best tau is 0.
	near(t, "full support", BestWidthBound(50, 50), 50, 1e-9)
	// The best bound lies between the number s and the bound for the special tau.
	for _, s := range []int{1, 5, 30} {
		if b := BestWidthBound(200, s); b > WidthBound(200, s) || b < float64(s) {
			t.Error("wrong order of the bounds for s =", s)
		}
	}
}

func covarianceError(seed uint64, size int) float64 {
	rng := seeded(seed)
	s := SecondMoment(Gauss(rng, size, 100))
	norm, _ := Power(rng, Minus(s, ones(100)), 1000)
	return norm
}

func TestPrintedNumbers(t *testing.T) {
	// ex:aps-gaussian and the section on computing.
	near(t, "error, 100 points", covarianceError(1, 100), 3.11, 0.005)
	near(t, "error, 1,000 points", covarianceError(1, 1000), 0.68, 0.005)
	near(t, "error, 10,000 points", covarianceError(1, 10000), 0.20, 0.005)
	near(t, "bound with 34", 34*8/3.0*(math.Sqrt(0.1)+0.1), 37.7, 0.05)
	near(t, "Gaussian bound", 2*math.Sqrt(0.1)+0.1, 0.73, 0.005)
	near(t, "Gaussian bound", 2*math.Sqrt(0.01)+0.01, 0.21, 1e-12)

	// ex:aps-basis.
	near(t, "n log n", 100*math.Log(100), 461, 0.5)
	rng := seeded(3)
	for _, k := range []struct {
		size int
		want float64
	}{{300, 0.995}, {461, 0.639}, {1000, 0.004}} {
		near(t, "share", Missing(rng, 100, k.size, 10000), k.want, 0.0005)
	}

	// ex:aps-groups.
	near(t, "tail", 50*math.Erfc(math.Sqrt2), 2.3, 0.05)
	near(t, "wrong signs", 200*math.Erfc(math.Sqrt2), 9.1, 0.005)

	// thm:aps-covariance, Step 4, and the constants of the proofs.
	if a := math.Sqrt(math.Log(9)) + math.Sqrt(math.Pi); a > 3.26 || math.Log(9)+2 > 4.2 || 8*4.2 > 34 || 8*3.26 > 34 {
		t.Error("wrong constants in Step 4")
	}
	if 4+math.Sqrt(2*math.Pi)*2/math.Sqrt(math.E) > 7.05 || 7.05*math.Sqrt(math.Pi/2) > 9 {
		t.Error("wrong constant in thm:aps-section")
	}
	near(t, "conclusion", 5.0/6-7/(6*math.Sqrt2), 0.008, 0.0005)
	near(t, "largest delta", 3-2*math.Sqrt2, 0.1715, 0.0001)

	// ex:aps-count, fig:aps-success and the section on computing.
	near(t, "bound", WidthBound(1000, 10), 104.6, 0.05)
	near(t, "best bound", BestWidthBound(1000, 10), 61.25, 0.05)
	for _, k := range []struct{ width, want float64 }{{WidthBound(1000, 10), 176}, {61.3, 119}, {597, 754}} {
		near(t, "measurements", math.Ceil(math.Pow(math.Sqrt(k.width)+3, 2)+1), k.want, 0)
	}
	if 1-math.Exp(-4.5) <= 0.988 {
		t.Error("wrong probability")
	}
	near(t, "bound, 200", WidthBound(200, 10), 72.4, 0.05)
	near(t, "best, s = 5", BestWidthBound(200, 5), 24.6, 0.05)
	near(t, "best, s = 10", BestWidthBound(200, 10), 40.8, 0.05)
	near(t, "best, s = 20", BestWidthBound(200, 20), 65.8, 0.05)

	// The solutions of the exercises.
	b := math.Sqrt(30) + math.Sqrt(60*math.Log(math.E*1000/30))
	near(t, "bracket", b, 21.92, 0.005)
	if 36*b*b <= 17000 || 36*(b+3)*(b+3) <= 22000 {
		t.Error("wrong numbers in exr:aps-supports")
	}
	near(t, "width", 1/(math.E*math.Sqrt(math.Pi)), 0.2076, 0.0001)
	near(t, "Hoelder", math.Sqrt(8.0/60), 0.365, 0.0005)
	if math.Pow(10, 4.0/9) <= 2.78 || 1/2.78 > 0.36 || 512*math.Pi > 1609 {
		t.Error("wrong numbers in the solutions")
	}
	if 4*math.Sqrt(math.Pi/2) > 5.02 || 4*math.Pi > 13 ||
		2*(math.Sqrt(math.Pi/2-1)*math.Sqrt(2*math.Pi)+math.Sqrt(math.Pi/2)) > 6.3 {
		t.Error("wrong constants in the solutions")
	}
}

func TestGroups(t *testing.T) {
	u := make([]float64, 50)
	u[0] = 2
	xs, e := Groups(seeded(5), u, 400)
	_, v := Power(seeded(6), SecondMoment(xs), 1000)
	wrong := 0
	for i, x := range xs {
		if Dot(x, v)*v[0]*e[i] < 0 {
			wrong++
		}
	}
	near(t, "cosine", math.Abs(v[0]), 0.978, 0.0005)
	if wrong != 9 {
		t.Error("wrong signs:", wrong)
	}
}

func TestThousandCoordinates(t *testing.T) {
	rng, fast := seeded(20), 0
	for range 10 {
		x, a := Sparse(rng, 1000, 10), Gauss(rng, 160, 1000)
		q, c, _ := Orthonormal(a, Apply(a, x))
		y, gap, steps := LeastL1(q, c, 1e-5, 3000)
		if gap > 1e-5 || Distance(x, y) > 1e-3*Norm(x) {
			t.Error("a vector is not found")
		}
		if steps < 600 {
			fast++
		} else if steps != 2103 {
			t.Error("steps:", steps)
		}
	}
	if fast != 9 {
		t.Error("fast vectors:", fast)
	}
}

func TestTable(t *testing.T) {
	for i, want := range []int{0, 2, 26, 46, 50, 50} {
		m := 20 + 10*i
		if got := Successes(seeded(uint64(m)), 200, 10, m, 50, 1000); got != want {
			t.Errorf("m = %d: %d successes, want %d", m, got, want)
		}
	}
}

// The counts of the solution of exr:aps-table.
func TestExerciseTable(t *testing.T) {
	for s, want := range map[int][]int{
		5:  {0, 2, 16, 20, 20, 20, 20, 20, 20, 20, 20, 20},
		10: {0, 0, 0, 11, 19, 20, 20, 20, 20, 20, 20, 20},
		20: {0, 0, 0, 0, 0, 3, 16, 20, 20, 20, 20, 20},
	} {
		for i, w := range want {
			m := 10 + 10*i
			if got := Successes(seeded(uint64(100*s+m)), 200, s, m, 20, 1000); got != w {
				t.Errorf("s = %d, m = %d: %d successes, want %d", s, m, got, w)
			}
		}
	}
}
