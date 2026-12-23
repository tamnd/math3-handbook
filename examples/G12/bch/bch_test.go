package bch

import (
	"fmt"
	"math"
	"math/rand"
	"testing"
)

// comm is the commutator of 3 by 3 matrices, stored by rows.
func comm(x, y Vec) Vec {
	z := make(Vec, 9)
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			for k := 0; k < 3; k++ {
				z[3*i+j] += x[3*i+k]*y[3*k+j] - y[3*i+k]*x[3*k+j]
			}
		}
	}
	return z
}

func mat(x Vec) Mat { return Mat{x[0:3], x[3:6], x[6:9]} }

func flat(a Mat) Vec {
	z := Vec{}
	for _, r := range a {
		z = append(z, r...)
	}
	return z
}

func random(r *rand.Rand, n int, s float64) Vec {
	x := make(Vec, n)
	for i := range x {
		x[i] = s * (2*r.Float64() - 1)
	}
	return x
}

func dist(x, y Vec) float64 { return Norm(Comb(1, x, -1, y)) }

func exp(a Mat) Mat {
	_, e := Dexp(CombMat(-1, a, 0, a))
	return e
}

func same(t *testing.T, what, got, want string) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %s, want %s", what, got, want)
	}
}

func product(a, b Vec) Vec { return QuatLog(QuatMul(QuatExp(a), QuatExp(b))) }

// The numbers of ex:gexp-small-turns and ex:gexp-rotation-series.
func TestSmallTurns(t *testing.T) {
	a, b := Vec{0.3, 0, 0}, Vec{0, 0.4, 0}
	c := product(a, b)
	same(t, "c", fmt.Sprintf("%.5f %.5f %.5f", c[0], c[1], c[2]), "0.29598 0.39698 0.06000")
	z := Parts(Cross, a, b, 12)
	same(t, "Z2", fmt.Sprintf("%.6f", z[2]), "[0.000000 0.000000 0.060000]")
	same(t, "Z3", fmt.Sprintf("%.6f", z[3]), "[-0.004000 -0.003000 0.000000]")
	if Norm(z[4]) > 1e-15 {
		t.Errorf("Z4 = %v", z[4])
	}
	for n, w := range []string{"6.02e-02", "5.03e-03", "3.07e-05", "3.07e-05"} {
		same(t, "error", fmt.Sprintf("%.2e", dist(Sum(z, n+1), c)), w)
	}
	if e := dist(Sum(z, 12), c); e > 1e-12 {
		t.Errorf("error of degree 12: %g", e)
	}
	r := Norm(a) + Norm(b)
	for n := 1; n <= 12; n++ {
		// the bound of thm:gexp-dynkin, for the vectors shrunk by 1/2
		z := Parts(Cross, Comb(0.5, a, 0, a), Comb(0.5, b, 0, b), n)
		e := dist(Sum(z, n), product(Comb(0.5, a, 0, a), Comb(0.5, b, 0, b)))
		if e > math.Pi*math.Pi/6*math.Pow(r/2/math.Ln2, float64(n+1)) {
			t.Errorf("degree %d: the error %g is above the bound", n, e)
		}
	}
}

// The two turns by 90 degrees of Section 2.1.
func TestRightAngles(t *testing.T) {
	a, b := Vec{math.Pi / 2, 0, 0}, Vec{0, math.Pi / 2, 0}
	c := product(a, b)
	same(t, "c", fmt.Sprintf("%.4f", c), "[1.2092 1.2092 1.2092]")
	d := product(b, a)
	same(t, "other order", fmt.Sprintf("%.4f", d), "[1.2092 1.2092 -1.2092]")
	same(t, "between", fmt.Sprintf("%.2f", Norm(product(c, Comb(-1, d, 0, d)))*180/math.Pi), "120.00")
	same(t, "sum", fmt.Sprintf("%.2f", Norm(Comb(1, a, 1, b))*180/math.Pi), "127.28")
	z := Parts(Cross, a, b, 12)
	for n, w := range map[int]string{2: "0.5120", 3: "0.0599", 6: "0.0040", 12: "0.000020"} {
		f := "%.4f"
		if n == 12 {
			f = "%.6f"
		}
		same(t, "error", fmt.Sprintf(f, dist(Sum(z, n), c)), w)
	}
}

// eq:gexp-low on random matrices.
func TestLowDegrees(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 200; i++ {
		x, y := random(r, 9, 1), random(r, 9, 1)
		z := Parts(comm, x, y, 4)
		c := comm(x, y)
		z2 := Comb(0.5, c, 0, c)
		z3 := Comb(1.0/12, comm(x, c), -1.0/12, comm(y, c))
		z4 := Comb(-1.0/24, comm(y, comm(x, c)), 0, c)
		if dist(z[2], z2)+dist(z[3], z3)+dist(z[4], z4) > 1e-13 {
			t.Fatal("the parts of degree 2, 3 and 4 differ from the formulas")
		}
	}
}

// The sum to degree 14 is the logarithm for small matrices.
func TestProduct(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for i := 0; i < 100; i++ {
		x, y := random(r, 9, 0.03), random(r, 9, 0.03)
		z := Sum(Parts(comm, x, y, 14), 14)
		if d := dist(flat(exp(mat(z))), flat(Mul(exp(mat(x)), exp(mat(y))))); d > 1e-14 {
			t.Fatalf("exp(X * Y) - exp X exp Y has the norm %g", d)
		}
	}
}

func TestHeisenberg(t *testing.T) {
	x, y := Vec{0, 3, 1, 0, 0, -2, 0, 0, 0}, Vec{0, -5, 2, 0, 0, 7, 0, 0, 0}
	z := Parts(comm, x, y, 8)
	for n := 3; n <= 8; n++ {
		if Norm(z[n]) != 0 {
			t.Errorf("Z%d = %v", n, z[n])
		}
	}
	if d := dist(flat(exp(mat(Sum(z, 2)))), flat(Mul(exp(mat(x)), exp(mat(y))))); d > 1e-12 {
		t.Errorf("exp(X * Y) differs by %g", d)
	}
}

func TestCoefficients(t *testing.T) {
	b := CothCoefficients(6)
	for j, w := range map[int]float64{0: 1, 1: 0, 2: 1.0 / 12, 4: -1.0 / 720, 6: 1.0 / 30240} {
		if math.Abs(b[j]-w) > 1e-16 {
			t.Errorf("b_%d = %g, want %g", j, b[j], w)
		}
	}
}

// The left velocity of exp X(t) agrees with a central difference quotient to 1e-8.
func TestDexp(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for i := 0; i < 100; i++ {
		x, v := random(r, 9, 1), random(r, 9, 1)
		const h = 1e-5
		plus, minus := exp(mat(Comb(1, x, h, v))), exp(mat(Comb(1, x, -h, v)))
		q := flat(Mul(exp(mat(Comb(-1, x, 0, x))), CombMat(1/(2*h), plus, -1/(2*h), minus)))
		b, _ := Dexp(Ad(comm, x))
		if d := dist(q, Apply(b, v)); d > 1e-8 {
			t.Fatalf("the difference quotient differs by %g", d)
		}
	}
}

// The closed form of exr:gexp-so3-dexp, the inverse, and the singular sphere.
func TestDexpRotations(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for i := 0; i < 200; i++ {
		a, v := random(r, 3, 3), random(r, 3, 1)
		th := Norm(a)
		av := Cross(a, v)
		w := Comb(1, Comb(1, v, -(1-math.Cos(th))/(th*th), av), (th-math.Sin(th))/(th*th*th), Cross(a, av))
		b, _ := Dexp(Ad(Cross, a))
		if d := dist(w, Apply(b, v)); d > 1e-12 {
			t.Fatalf("the closed form differs by %g", d)
		}
		u, err := DexpInv(Ad(Cross, a), w)
		if err != nil || dist(u, v) > 1e-10 {
			t.Fatalf("the inverse gives %v, %v, want %v", u, err, v)
		}
	}
	if _, err := DexpInv(Ad(Cross, Vec{0, 2 * math.Pi, 0}), Vec{1, 0, 0}); err != ErrSingular {
		t.Error("the sphere of radius 2 pi must be singular")
	}
}

// The errors of the two splitting methods for the two turns by 90 degrees, in degrees.
func TestSplitting(t *testing.T) {
	a, b := Vec{math.Pi / 2, 0, 0}, Vec{0, math.Pi / 2, 0}
	lie := []string{"62.35", "29.18", "14.34", "7.14", "3.57"}
	sym := []string{"18.63", "4.38", "1.08", "0.27", "0.07"}
	for i := range lie {
		n := 1 << i
		same(t, "first method", fmt.Sprintf("%.2f", Split(a, b, n, false)*180/math.Pi), lie[i])
		same(t, "second method", fmt.Sprintf("%.2f", Split(a, b, n, true)*180/math.Pi), sym[i])
	}
	if q := Split(a, b, 512, false) / Split(a, b, 1024, false); math.Abs(q-2) > 0.01 {
		t.Errorf("ratio %g, want 2", q)
	}
	if q := Split(a, b, 512, true) / Split(a, b, 1024, true); math.Abs(q-4) > 0.01 {
		t.Errorf("ratio %g, want 4", q)
	}
}

// The radius of convergence for two rotations with perpendicular axes and equal angles, exr:gexp-radius.
func TestRadius(t *testing.T) {
	z := Parts(Cross, Vec{1, 0, 0}, Vec{0, 1, 0}, 60)
	est := func(from, to int) string {
		m := math.Inf(1)
		for n := from; n <= to; n++ {
			if v := Norm(z[n]); v > 0 {
				m = math.Min(m, math.Pow(v, -1/float64(n)))
			}
		}
		return fmt.Sprintf("%.3f", m)
	}
	same(t, "estimate 10 to 20", est(10, 20), "3.316")
	same(t, "estimate 20 to 40", est(20, 40), "3.488")
	same(t, "estimate 40 to 60", est(40, 60), "3.573")
	rad := math.Hypot(math.Pi, math.Acosh(3))
	same(t, "radius", fmt.Sprintf("%.4f %.2f", rad, rad*180/math.Pi), "3.6023 206.40")
	// below the radius the partial sums converge, above it the terms grow
	small, large := 3.2, 4.0
	if a, b := math.Pow(small, 60)*Norm(z[60]), math.Pow(large, 60)*Norm(z[60]); a > 0.01 || b < 10 {
		t.Errorf("terms of degree 60: %g and %g", a, b)
	}
}
