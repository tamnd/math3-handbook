package splitting

import (
	"fmt"
	"math"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// For two lines through 0 the Douglas-Rachford map is cos(theta) times the rotation by theta, when A is the normal
// cone of the line with the angle theta and B is the normal cone of the first axis. So |z_k| = cos(theta)^k |z_0|.
func TestTwoLines(t *testing.T) {
	for _, theta := range []float64{0.1, math.Pi / 6, 1.2} {
		ja, jb := LineProjection(theta), LineProjection(0)
		z0 := Vec{0.3, -1.7}
		zs, xs := DouglasRachford(ja, jb, z0, 40)
		c, s := math.Cos(theta), math.Sin(theta)
		for k := 0; k+1 < len(zs); k++ {
			z := zs[k]
			want := Vec{c * (c*z[0] - s*z[1]), c * (s*z[0] + c*z[1])}
			if Norm(Sub(zs[k+1], want)) > 1e-12 {
				t.Fatalf("theta=%v k=%d: z=%v, want %v", theta, k, zs[k+1], want)
			}
			if !near(Norm(zs[k]), math.Pow(c, float64(k))*Norm(z0), 1e-12) {
				t.Fatalf("theta=%v k=%d: |z_k| = %v", theta, k, Norm(zs[k]))
			}
			if xs[k][1] != 0 || xs[k][0] != zs[k][0] {
				t.Fatalf("theta=%v k=%d: the shadow %v is not the projection of %v", theta, k, xs[k], zs[k])
			}
		}
	}
}

// The rate of the theorem of Krasnosel'skii and Mann: (k + 1) |x_k - T x_k|^2 <= alpha/(1 - alpha) d^2, here for
// T = (1 - alpha) I + alpha N with a rotation N, whose only fixed point is 0, so d = |x_0|. The steps
// |x_k - T x_k| do not increase.
func TestKMRate(t *testing.T) {
	for _, phi := range []float64{0.3, 2 * math.Pi / 3, 3.1} {
		c, s := math.Cos(phi), math.Sin(phi)
		rot := func(x Vec) Vec { return Vec{c*x[0] - s*x[1], s*x[0] + c*x[1]} }
		for _, alpha := range []float64{0.1, 0.5, 0.9} {
			x0 := Vec{1, 0.5}
			xs := KrasnoselskiiMann(rot, alpha, x0, 200)
			d2 := Dot(x0, x0)
			prev := math.Inf(1)
			for k := 0; k+1 < len(xs); k++ {
				step := Norm(Sub(xs[k], xs[k+1]))
				if step > prev+1e-15 {
					t.Fatalf("phi=%v alpha=%v k=%d: the step grows", phi, alpha, k)
				}
				prev = step
				if float64(k+1)*step*step > alpha/(1-alpha)*d2+1e-12 {
					t.Fatalf("phi=%v alpha=%v k=%d: rate fails", phi, alpha, k)
				}
			}
		}
	}
}

// A rotation by 90 degrees is nonexpansive with the only fixed point 0, but its iterates do not converge:
// they return to x_0 after four steps.
func TestRotationIteratesCycle(t *testing.T) {
	xs := KrasnoselskiiMann(Rotation, 1, Vec{1, 0}, 4)
	if Norm(Sub(xs[4], xs[0])) > 1e-15 || Norm(xs[2]) != 1 {
		t.Fatalf("got %v", xs)
	}
}

// The explicit steps for the rotation multiply the norm by sqrt(1 + lambda^2), the implicit steps divide it.
func TestOpening(t *testing.T) {
	lam := 0.5
	ex := ExplicitSteps(Vec{1, 0}, lam, 12)
	im := ImplicitEuler(RotationResolvent, Vec{1, 0}, lam, 12)
	q := math.Sqrt(1 + lam*lam)
	for k := range ex {
		if !near(Norm(ex[k]), math.Pow(q, float64(k)), 1e-12) || !near(Norm(im[k]), math.Pow(q, -float64(k)), 1e-12) {
			t.Fatalf("k=%d: %v %v", k, Norm(ex[k]), Norm(im[k]))
		}
	}
	// The resolvent solves y + lambda A y = x.
	x := Vec{0.7, -2}
	y := RotationResolvent(x, lam)
	if Norm(Sub(Axpy(y, lam, Rotation(y)), x)) > 1e-15 {
		t.Fatal("not the resolvent")
	}
}

// Implicit Euler steps for the flow of |x| are exact at the grid points: max(x - k h, 0).
func TestAbsFlow(t *testing.T) {
	us := ImplicitEuler(SoftThreshold, Vec{1}, 0.25, 6)
	for k, u := range us {
		if !near(u[0], math.Max(1-0.25*float64(k), 0), 1e-15) {
			t.Fatalf("k=%d: %v", k, u)
		}
	}
}

// Forward-backward steps for the problem on the disk converge to the solution, and the solution satisfies
// -grad g(x) = mu x with mu > 0.
func TestForwardBackward(t *testing.T) {
	sol, mu := FBSolution()
	xs := ForwardBackward(DiskProjection, FBGradient, Vec{0, 0}, 0.25, 200)
	if Norm(Sub(xs[200], sol)) > 1e-10 {
		t.Fatalf("got %v, want %v", xs[200], sol)
	}
	g := FBGradient(sol)
	if Norm(Axpy(g, mu, sol)) > 1e-12 || mu <= 0 || !near(Norm(sol), 1, 1e-12) {
		t.Fatalf("not a solution: %v %v", sol, mu)
	}
}

// The proximal point method for the rotation with lambda_k = 1/k: the sum of the squares is finite, and the norm
// stays above the product of 1/sqrt(1 + 1/k^2), which is positive.
func TestProximalPointShortSteps(t *testing.T) {
	steps := make([]float64, 2000)
	prod := 1.0
	for k := range steps {
		steps[k] = 1 / float64(k+1)
		prod /= math.Sqrt(1 + steps[k]*steps[k])
	}
	xs := ProximalPoint(RotationResolvent, Vec{1, 0}, steps)
	if !near(Norm(xs[len(xs)-1]), prod, 1e-12) || prod < 0.5 {
		t.Fatalf("got %v, want %v", Norm(xs[len(xs)-1]), prod)
	}
}

// The Galerkin solutions with sines approach the finite difference solution of -D^2 u + u^3 = 20.
func TestGalerkin(t *testing.T) {
	fd := FiniteDifference(20, 999)
	mid := fd[499] // u(1/2)
	c := Galerkin(20, 21, 4000)
	u := 0.0
	for k, ck := range c {
		u += ck * math.Sin(float64(k+1)*math.Pi/2)
	}
	if !near(u, mid, 1e-3) {
		t.Fatalf("Galerkin %v, differences %v", u, mid)
	}
	c1 := Galerkin(20, 1, 4000)[0]
	if r := math.Pi*math.Pi/2*c1 + 3*c1*c1*c1/8 - 40/math.Pi; !near(r, 0, 1e-12) {
		t.Fatalf("one sine: residual %v", r)
	}
}

// TestPrint prints the numbers of the text. Run it with go test -run Print -v.
func TestPrint(t *testing.T) {
	lam := 0.5
	ex := ExplicitSteps(Vec{1, 0}, lam, 10)
	im := ImplicitEuler(RotationResolvent, Vec{1, 0}, lam, 10)
	fmt.Printf("opening: |explicit x_10| = %.4f, |implicit x_10| = %.4f\n", Norm(ex[10]), Norm(im[10]))
	sol, mu := FBSolution()
	fmt.Printf("fb solution %.4f %.4f mu %.4f\n", sol[0], sol[1], mu)
	for k, x := range ForwardBackward(DiskProjection, FBGradient, Vec{0, 0}, 0.25, 5) {
		fmt.Printf("fb x_%d = (%.4f, %.4f)  dist %.2e\n", k, x[0], x[1], Norm(Sub(x, sol)))
	}
	ja, jb := LineProjection(math.Pi/6), LineProjection(0)
	zs, _ := DouglasRachford(ja, jb, Vec{1, 1}, 4)
	for k, z := range zs {
		fmt.Printf("dr z_%d = (%.4f, %.4f) |z| = %.4f\n", k, z[0], z[1], Norm(z))
	}
	fd := FiniteDifference(20, 999)
	fmt.Printf("fd u(1/2) = %.4f\n", fd[499])
	for _, n := range []int{1, 3, 5, 21} {
		c := Galerkin(20, n, 4000)
		u := 0.0
		for k, ck := range c {
			u += ck * math.Sin(float64(k+1)*math.Pi/2)
		}
		fmt.Printf("galerkin n=%d coefficients %.5f u(1/2) = %.4f\n", n, c, u)
	}
}
