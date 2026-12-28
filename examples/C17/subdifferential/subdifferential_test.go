package subdifferential

import (
	"fmt"
	"math"
	"testing"
)

// The graph of the gradient of q(x) = x^T A x / 2 with A positive definite is
// cyclically monotone, and the potential agrees with q - q(x_0) at the points.
func TestGradientGraph(t *testing.T) {
	a := [2][2]float64{{2, 1}, {1, 3}}
	pts := [][]float64{{0, 0}, {1, 0}, {0, 1}, {-1, 2}, {2, -1}, {0.5, 0.5}, {-2, -2}}
	p := make([]Pair, len(pts))
	q := func(x []float64) float64 {
		return (a[0][0]*x[0]*x[0] + 2*a[0][1]*x[0]*x[1] + a[1][1]*x[1]*x[1]) / 2
	}
	for i, x := range pts {
		p[i] = Pair{X: x, Y: []float64{a[0][0]*x[0] + a[0][1]*x[1], a[1][0]*x[0] + a[1][1]*x[1]}}
	}
	phi, cycle, ok := Potential(p, 1e-12)
	if !ok {
		t.Fatalf("a gradient graph gave the cycle %v with the sum %v", cycle, CycleSum(p, cycle))
	}
	for j := range p {
		// phi_j <= q(x_j) - q(x_0), since each path sum is a lower sum of q.
		if phi[j] > q(p[j].X)-q(p[0].X)+1e-12 {
			t.Errorf("phi[%d] = %v is above q(x_j) - q(x_0) = %v", j, phi[j], q(p[j].X)-q(p[0].X))
		}
		// y_j is a subgradient of the built function at x_j.
		v, _ := Eval(p, phi, p[j].X)
		if math.Abs(v-phi[j]) > 1e-12 {
			t.Errorf("f(x_%d) = %v, want phi = %v", j, v, phi[j])
		}
	}
}

// The rotation by 90 degrees is monotone but not cyclically monotone.
func TestRotation(t *testing.T) {
	rot := func(x []float64) []float64 { return []float64{-x[1], x[0]} }
	pts := [][]float64{{1, 0}, {0, 1}, {-1, 0}}
	p := make([]Pair, len(pts))
	for i, x := range pts {
		p[i] = Pair{X: x, Y: rot(x)}
	}
	for i := range p {
		for j := range p {
			if m := Weight(p, i, j) + Weight(p, j, i); m > 1e-15 {
				t.Errorf("pairs %d, %d: the 2-cycle sum is %v > 0", i, j, m)
			}
		}
	}
	if s := CycleSum(p, []int{0, 1, 2}); math.Abs(s-2) > 1e-15 {
		t.Errorf("the 3-cycle sum is %v, want 2", s)
	}
	_, cycle, ok := Potential(p, 1e-12)
	if ok {
		t.Fatal("Potential found no positive cycle for the rotation")
	}
	if s := CycleSum(p, cycle); s <= 0 {
		t.Errorf("Potential returned the cycle %v with the sum %v", cycle, s)
	}
}

// The three pairs of Section 3.6.
func TestThreePoints(t *testing.T) {
	p := []Pair{
		{X: []float64{0, 0}, Y: []float64{0, 0}},
		{X: []float64{1, 0}, Y: []float64{1, 1}},
		{X: []float64{1, 1}, Y: []float64{2, 2}},
	}
	wantW := map[[2]int]float64{{0, 1}: 0, {0, 2}: 0, {1, 0}: -1, {1, 2}: 1, {2, 0}: -4, {2, 1}: -2}
	for k, w := range wantW {
		if got := Weight(p, k[0], k[1]); got != w {
			t.Errorf("w(%d,%d) = %v, want %v", k[0], k[1], got, w)
		}
	}
	phi, _, ok := Potential(p, 0)
	if !ok {
		t.Fatal("the three pairs are cyclically monotone")
	}
	want := []float64{0, 0, 1}
	for j := range want {
		if phi[j] != want[j] {
			t.Errorf("phi[%d] = %v, want %v", j, phi[j], want[j])
		}
	}
	// f(x) = max(0, x1 + x2 - 1, 2 x1 + 2 x2 - 3)
	for _, x := range [][]float64{{0, 0}, {1, 0}, {1, 1}, {3, -1}, {-2, 5}, {0.7, 0.9}} {
		f := math.Max(0, math.Max(x[0]+x[1]-1, 2*x[0]+2*x[1]-3))
		if v, _ := Eval(p, phi, x); math.Abs(v-f) > 1e-15 {
			t.Errorf("f(%v) = %v, want %v", x, v, f)
		}
	}
}

func TestOpening(t *testing.T) {
	for _, n := range []int{1, 10, 100, 1000} {
		r := Opening(n, 2000000)
		if r.Eps > r.Bound {
			t.Errorf("N=%d: eps %v is above the bound %v", n, r.Eps, r.Bound)
		}
		if r.Dist > math.Sqrt(r.Eps) {
			t.Errorf("N=%d: distance %v is above sqrt(eps) = %v", n, r.Dist, math.Sqrt(r.Eps))
		}
		fmt.Printf("N=%d eps=%.4f bound=%.4f dist=%.4f sqrt(eps)=%.4f norm=%.4f\n", n, r.Eps, r.Bound, r.Dist, math.Sqrt(r.Eps), r.Norm)
	}
}

func TestDualityLp(t *testing.T) {
	x := []float64{1, 4}
	j := DualityLp(x, 1.5)
	c := math.Pow(3, 2.0/3)
	for i, w := range []float64{c, 2 * c} {
		if math.Abs(j[i]-w) > 1e-12 {
			t.Errorf("J(x)_%d = %v, want %v", i, j[i], w)
		}
	}
	nx := NormLp(x, 1.5)
	if math.Abs(nx-math.Pow(3, 4.0/3)) > 1e-12 {
		t.Errorf("norm of x = %v, want 3^(4/3)", nx)
	}
	if nj := NormLp(j, 3); math.Abs(nj-nx) > 1e-12 {
		t.Errorf("norm of J(x) = %v, want %v", nj, nx)
	}
	if ip := dot(x, j); math.Abs(ip-nx*nx) > 1e-10 {
		t.Errorf("<x, J(x)> = %v, want %v", ip, nx*nx)
	}
	fmt.Printf("x=(1,4) |x|=%.6f J=(%.6f, %.6f) <x,J>=%.6f\n", nx, j[0], j[1], dot(x, j))
}
