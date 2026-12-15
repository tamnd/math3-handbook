package surfacearea

import (
	"fmt"
	"math"
	"testing"
)

func sphere(u, v float64) [3]float64 { // u = phi, v = theta
	return [3]float64{math.Sin(u) * math.Cos(v), math.Sin(u) * math.Sin(v), math.Cos(u)}
}

func torus(u, v float64) [3]float64 { // R = 2, a = 1
	w := 2 + math.Cos(v)
	return [3]float64{w * math.Cos(u), w * math.Sin(u), math.Sin(v)}
}

func ellipsoid(u, v float64) [3]float64 { // x^2/4 + y^2/4 + z^2 = 1
	return [3]float64{2 * math.Sin(u) * math.Cos(v), 2 * math.Sin(u) * math.Sin(v), math.Cos(u)}
}

// The area of the oblate ellipsoid with the semi-axes a, a, c (c < a).
func oblate(a, c float64) float64 {
	e := math.Sqrt(1 - c*c/(a*a))
	return 2*math.Pi*a*a + math.Pi*c*c/e*math.Log((1+e)/(1-e))
}

func TestAreas(t *testing.T) {
	ell := oblate(2, 1)
	fmt.Printf("%6s %12s %12s %12s\n", "m", "sphere", "torus", "ellipsoid")
	prev := [3]float64{}
	for _, m := range []int{10, 20, 40, 80} {
		err := [3]float64{
			Area(sphere, 0, math.Pi, 0, 2*math.Pi, m, m) - 4*math.Pi,
			Area(torus, 0, 2*math.Pi, 0, 2*math.Pi, m, m) - 8*math.Pi*math.Pi,
			Area(ellipsoid, 0, math.Pi, 0, 2*math.Pi, m, m) - ell,
		}
		fmt.Printf("%6d %12.2e %12.2e %12.2e\n", m, err[0], err[1], err[2])
		if m == 80 {
			for k, e := range err {
				if math.Abs(e) > 4e-3 {
					t.Errorf("m = 80, surface %d: error %v", k, e)
				}
			}
		}
		if m > 10 {
			// the midpoint rule: doubling m divides the error by about 4
			for k := 0; k < 3; k += 2 {
				if q := prev[k] / err[k]; q < 3.5 || q > 4.5 {
					t.Errorf("m = %d, surface %d: ratio %v", m, k, q)
				}
			}
		}
		prev = err
	}
	fmt.Printf("ellipsoid area %.6f\n", ell)
}

func TestLantern(t *testing.T) {
	for _, mn := range [][2]int{{3, 1}, {8, 1}, {8, 4}, {8, 16}, {20, 7}} {
		a, b := Lantern(mn[0], mn[1]), LanternFaces(mn[0], mn[1])
		if math.Abs(a-b) > 1e-9 {
			t.Errorf("L(%d, %d): formula %v, faces %v", mn[0], mn[1], a, b)
		}
	}
	fmt.Printf("%6s %12s %12s %12s\n", "m", "n = m", "n = m^2", "n = m^3")
	for _, m := range []int{10, 100, 1000} {
		fmt.Printf("%6d %12.4f %12.4f %12.4f\n", m, Lantern(m, m), Lantern(m, m*m), Lantern(m, m*m*m))
	}
	if d := Lantern(1000, 1000) - 2*math.Pi; math.Abs(d) > 1e-4 {
		t.Errorf("L(m, m) does not approach 2 pi: %v", d)
	}
	lim := 2 * math.Pi * math.Sqrt(1+math.Pow(math.Pi, 4)/4)
	if d := Lantern(1000, 1000000) - lim; math.Abs(d) > 1e-3 {
		t.Errorf("L(m, m^2) does not approach %v: %v", lim, d)
	}
	if Lantern(1000, 1000000000) < 1e4 {
		t.Errorf("L(m, m^3) does not grow")
	}
}
