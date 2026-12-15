package euler

import (
	"fmt"
	"math"
	"testing"
)

func exp(x, y float64) float64 { return y }

// With f(x, y) = y and h = 1/n, Euler gives y_n = (1 + 1/n)^n.
func TestEulerIsCompoundInterest(t *testing.T) {
	for _, n := range []int{1, 2, 10, 100, 1000} {
		y := Euler(exp, 0, 1, 1/float64(n), n)[n]
		want := math.Pow(1+1/float64(n), float64(n))
		if math.Abs(y-want) > 1e-12 {
			t.Errorf("n=%d: %v, want %v", n, y, want)
		}
	}
}

// The error at x = 1 for y' = y, y(0) = 1: Euler's error times n tends to
// e/2, Heun's error times n^2 to e/6, and both stay below the bound of
// prop:euler-method-error for Euler, (e h / 2)(e - 1).
func TestOrder(t *testing.T) {
	fmt.Println("n      h          Euler error   ratio  Heun error    ratio")
	var pe, ph float64
	for n := 10; n <= 1280; n *= 2 {
		h := 1 / float64(n)
		ee := math.E - Euler(exp, 0, 1, h, n)[n]
		eh := math.E - Heun(exp, 0, 1, h, n)[n]
		if ee <= 0 || ee > math.E*h/2*(math.E-1) {
			t.Errorf("n=%d: Euler error %v outside the bound", n, ee)
		}
		r1, r2 := "", ""
		if pe != 0 {
			r1, r2 = fmt.Sprintf("%.3f", pe/ee), fmt.Sprintf("%.3f", ph/eh)
		}
		fmt.Printf("%-6d %-10.6f %.4e    %-6s %.4e    %s\n", n, h, ee, r1, eh, r2)
		pe, ph = ee, eh
	}
	fmt.Printf("n*error (Euler) at n=1280: %.4f, e/2 = %.4f\n", pe*1280, math.E/2)
	fmt.Printf("n^2*error (Heun) at n=1280: %.4f, e/6 = %.4f\n", ph*1280*1280, math.E/6)
	if r := pe * 1280 / (math.E / 2); r < 0.99 || r > 1.01 {
		t.Errorf("Euler: n*error/(e/2) = %v", r)
	}
	if r := ph * 1280 * 1280 / (math.E / 6); r < 0.99 || r > 1.01 {
		t.Errorf("Heun: n^2*error/(e/6) = %v", r)
	}
}

// For very small h the rounding errors of the n steps take over.
func TestRounding(t *testing.T) {
	for _, n := range []int{1e2, 1e4, 1e6, 1e8, 1e9} {
		y := EulerLast(exp, 0, 1, 1/float64(n), n)
		fmt.Printf("n = %-10d Euler error %.3e   e*h/2 = %.3e\n", n, math.E-y, math.E/float64(n)/2)
	}
}

// The logistic equation y' = y(1 - y), y(0) = 0.1, has the solution
// 1/(1 + 9 e^-x). The errors at x = 4.
func TestLogistic(t *testing.T) {
	f := func(x, y float64) float64 { return y * (1 - y) }
	exact := 1 / (1 + 9*math.Exp(-4))
	fmt.Printf("logistic: y(4) = %.6f\n", exact)
	for _, n := range []int{4, 8, 40, 400} {
		h := 4 / float64(n)
		e := Euler(f, 0, 0.1, h, n)[n]
		q := Heun(f, 0, 0.1, h, n)[n]
		fmt.Printf("h = %-5g Euler %.6f (error %+.2e)   Heun %.6f (error %+.2e)\n", h, e, exact-e, q, exact-q)
		if n == 400 && (math.Abs(exact-e) > 1e-2 || math.Abs(exact-q) > 1e-4) {
			t.Errorf("h=%v: errors too large", h)
		}
	}
}
