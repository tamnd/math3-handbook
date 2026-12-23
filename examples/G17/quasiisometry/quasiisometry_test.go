package quasiisometry

import (
	"fmt"
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if math.Abs(got-want) > eps {
		t.Errorf("%s: got %.12f, want %.12f", name, got, want)
	}
}

// The product of the pairings around the corner is the identity, and the walk meets each corner once.
func TestAround(t *testing.T) {
	for g := 2; g <= 5; g++ {
		sides, m := Around(g)
		// the lift to SU(1, 1) can be -1
		if d := math.Min(cmplx.Abs(m.A-1), cmplx.Abs(m.A+1)) + cmplx.Abs(m.B); d > 1e-9 {
			t.Errorf("genus %d: the product is %.3g away from the identity", g, d)
		}
		seen := map[int]bool{}
		for _, k := range sides {
			seen[k] = true
		}
		if len(seen) != 4*g {
			t.Errorf("genus %d: the walk meets %d corners", g, len(seen))
		}
		if g == 2 {
			fmt.Println("sides around the corner:", sides)
		}
	}
}

func TestPairings(t *testing.T) {
	for g := 2; g <= 4; g++ {
		m := Pairings(g)
		n := 4 * g
		for k := range m {
			j := Partner(k)
			// t[k] takes the side j to the side k with the ends exchanged
			near(t, "corner", cmplx.Abs(m[k].Apply(Corner(g, j))-Corner(g, (k+1)%n)), 0, 1e-12)
			near(t, "corner", cmplx.Abs(m[k].Apply(Corner(g, (j+1)%n))-Corner(g, k)), 0, 1e-12)
			id := m[k].Mul(m[j])
			near(t, "inverse", cmplx.Abs(id.A*id.A-1)+cmplx.Abs(id.B), 0, 1e-12)
		}
	}
}

func TestNumbers(t *testing.T) {
	c := 1 / math.Tan(math.Pi/8)
	big, small := math.Acosh(c*c), math.Acosh(c)
	side := Dist(Corner(2, 0), Corner(2, 1))
	near(t, "circumradius", Dist(0, Corner(2, 0)), big, 1e-9)
	near(t, "inradius", Dist(0, cmplx.Rect(math.Tanh(small/2), 0)), small, 1e-9)
	near(t, "side", side, 2*small, 1e-9)
	near(t, "circumradius", big, 2.4485, 5e-5)
	near(t, "inradius", small, 1.5286, 5e-5)
	near(t, "side", side, 3.0571, 5e-5)
	// area from the angles: the angle at a corner by the law of cosines
	a := math.Acos((math.Cosh(big)*math.Cosh(side) - math.Cosh(big)) / (math.Sinh(big) * math.Sinh(side)))
	near(t, "area", 8*(math.Pi-math.Pi/4-2*a), 4*math.Pi, 1e-9)
	// area as an integral in polar coordinates: 16 right triangles
	const steps = 2000
	var sum float64
	f := func(x float64) float64 {
		rho := math.Atanh(math.Tanh(small) / math.Cos(x))
		return math.Cosh(rho) - 1
	}
	h := math.Pi / 8 / steps
	for i := 0; i < steps; i++ {
		x := float64(i) * h
		sum += h / 6 * (f(x) + 4*f(x+h/2) + f(x+h))
	}
	near(t, "area by an integral", 16*sum, 4*math.Pi, 1e-9)
	for g := 2; g <= 4; g++ {
		q := 1 / math.Tan(math.Pi/float64(4*g))
		fmt.Printf("genus %d: inradius %.4f, side %.4f, circumradius %.4f, area %.4f\n",
			g, math.Acosh(q), 2*math.Acosh(q), math.Acosh(q*q), 4*math.Pi*float64(g-1))
	}
}

func TestOrbit(t *testing.T) {
	list := Orbit(2, 4, 1<<30)
	count := map[int]int{}
	lo, hi := map[int]float64{}, map[int]float64{}
	least := math.Inf(1)
	for _, e := range list {
		d := e.M.Move()
		if count[e.Len] == 0 {
			lo[e.Len] = math.Inf(1)
		}
		count[e.Len]++
		lo[e.Len] = math.Min(lo[e.Len], d)
		hi[e.Len] = math.Max(hi[e.Len], d)
	}
	for n := 1; n <= 4; n++ {
		fmt.Printf("length %d: %d elements, distance %.4f to %.4f, ratio from %.4f\n", n, count[n], lo[n], hi[n], lo[n]/float64(n))
	}
	// different elements of length at most 4 have centres at least 3.05 apart
	type point struct{ x, y, w float64 }
	pts := make([]point, len(list))
	for i, e := range list {
		z := e.M.Apply(0)
		pts[i] = point{real(z), imag(z), 1 - real(z)*real(z) - imag(z)*imag(z)}
	}
	for i, p := range pts {
		for _, q := range pts[:i] {
			least = min(least, ((p.x-q.x)*(p.x-q.x)+(p.y-q.y)*(p.y-q.y))/(p.w*q.w))
		}
	}
	least = 2 * math.Asinh(math.Sqrt(least))
	fmt.Printf("%d centres, least distance %.6f\n", len(pts), least)
	if least < 3.05 {
		t.Errorf("two centres are only %.4f apart", least)
	}
	want := []int{1, 8, 56, 392, 2736}
	for n, w := range want {
		if count[n] != w {
			t.Errorf("sphere %d has %d elements, want %d", n, count[n], w)
		}
	}
}

func TestConstants(t *testing.T) {
	near(t, "Z^2", BestL(GridPairs(20), 0), math.Sqrt2, 1e-12)
	list := Orbit(2, 9, 5000)
	if len(list) != 5000 {
		t.Fatalf("%d elements", len(list))
	}
	p := OrbitPairs(list)
	low := math.Inf(1)
	for _, q := range p[1:] {
		low = min(low, q.B/q.A)
	}
	fmt.Printf("5000 elements up to length %d: least ratio %.4f\n", list[4999].Len, low)
	for _, c := range []float64{0, 0.5, 1, 1.5, 2, 3, 4} {
		fmt.Printf("C = %.1f: L = %.4f\n", c, BestL(p, c))
	}
	near(t, "octagon group", BestL(p, 0), 2*math.Acosh(1/math.Tan(math.Pi/8)), 1e-9)
}
