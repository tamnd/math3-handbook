package symplectic

import (
	"math"
	"testing"
)

func TestJacobianDet(t *testing.T) {
	for _, K := range []float64{0, 0.5, 0.97, 2, 7} {
		for th := 0.0; th < 2*math.Pi; th += 0.1 {
			if d := Jacobian(K, th).Det(); math.Abs(d-1) > 1e-14 {
				t.Fatalf("det J = %v at K=%v theta=%v", d, K, th)
			}
		}
	}
}

func TestOrbitArea(t *testing.T) {
	_, M := Orbit(0.97, 1, 2, 1000)
	if d := M.Det(); math.Abs(d-1) > 1e-6*math.Abs(M[0][0]*M[1][1]) {
		t.Fatalf("det of product = %v", d)
	}
}

func TestInverse(t *testing.T) {
	K := 1.3
	th, r := 0.7, 2.1
	th2, r2 := Standard(K, th, r)
	// inverse: theta = theta' - r', r = r' - K sin theta
	th1 := th2 - r2
	r1 := r2 - K*math.Sin(th1)
	if math.Abs(th1-th) > 1e-14 || math.Abs(r1-r) > 1e-14 {
		t.Fatalf("inverse fails")
	}
}

func TestFixedPoints(t *testing.T) {
	for _, K := range []float64{0.5, 2, 3.9, 4.1} {
		if tr := Jacobian(K, 0).Trace(); tr <= 2 {
			t.Fatalf("(0,0) not hyperbolic at K=%v", K)
		}
		tr := Jacobian(K, math.Pi).Trace()
		if (K < 4) != (math.Abs(tr) < 2) {
			t.Fatalf("(pi,0) type wrong at K=%v: tr=%v", K, tr)
		}
	}
}

func TestPeriodicOrbit(t *testing.T) {
	K := 0.97
	th, err := PeriodicOrbit(K, 1, 3, math.Pi)
	if err != nil {
		t.Fatal(err)
	}
	// it is a true orbit of the map
	r := th[0] - (th[2] - 2*math.Pi)
	x, y := th[0], r
	for k := 0; k < 3; k++ {
		x, y = Standard(K, x, y)
	}
	if math.Abs(x-th[0]-2*math.Pi) > 1e-10 || math.Abs(y-r) > 1e-10 {
		t.Fatalf("not periodic: %v %v", x-th[0], y-r)
	}
	if R := Residue(K, th); R <= 0 || R >= 1 {
		t.Fatalf("1/3 orbit at pi should be elliptic, R=%v", R)
	}
	th0, err := PeriodicOrbit(K, 1, 3, 0)
	if err != nil {
		t.Fatal(err)
	}
	if R := Residue(K, th0); R >= 0 {
		t.Fatalf("1/3 orbit at 0 should be hyperbolic, R=%v", R)
	}
}

func TestMinimum(t *testing.T) {
	K := 0.8
	th0, err := PeriodicOrbit(K, 1, 3, 0)
	if err != nil {
		t.Fatal(err)
	}
	thPi, err := PeriodicOrbit(K, 1, 3, math.Pi)
	if err != nil {
		t.Fatal(err)
	}
	if !IsMinimum(K, th0) || Residue(K, th0) >= 0 {
		t.Fatalf("the 1/3 orbit through 0 should be a hyperbolic minimum")
	}
	if IsMinimum(K, thPi) || Residue(K, thPi) <= 0 {
		t.Fatalf("the 1/3 orbit through pi should be an elliptic saddle of W")
	}
}

func TestGoldenResidues(t *testing.T) {
	residue := func(K float64) float64 {
		th, err := PeriodicOrbit(K, 144, 233, math.Pi)
		if err != nil {
			t.Fatal(err)
		}
		return Residue(K, th)
	}
	if R := residue(0.9); R > 1e-3 {
		t.Fatalf("K=0.9: residue %v should be small", R)
	}
	if R := residue(1.0); R < 10 {
		t.Fatalf("K=1: residue %v should be large", R)
	}
}

func TestDiophantine(t *testing.T) {
	lo, hi := 0.95, 1.0 // bisection for the residue 0.25 of the orbit of type 144/233
	for i := 0; i < 40; i++ {
		mid := (lo + hi) / 2
		th, err := PeriodicOrbit(mid, 144, 233, math.Pi)
		if err != nil {
			t.Logf("bisection at K=%v: %v", mid, err)
			break
		}
		if Residue(mid, th) < 0.25 {
			lo = mid
		} else {
			hi = mid
		}
	}
	t.Logf("144/233: residue 0.25 at K = %.6f", (lo+hi)/2)
	g := (math.Sqrt(5) - 1) / 2
	m, q := Diophantine(g, 1000)
	if q != 1 || math.Abs(m-(1-g)) > 1e-12 {
		t.Fatalf("min %v at %v", m, q)
	}
}

func TestEllipseBilliard(t *testing.T) {
	e := Ellipse{2, 1}
	s := 0.3
	vx, vy := Inward(e, s, 1.1)
	J0 := Joachimsthal(e, s, vx, vy)
	for k := 0; k < 1000; k++ {
		s, vx, vy = Bounce(e, s, vx, vy)
		if d := math.Abs(Joachimsthal(e, s, vx, vy) - J0); d > 1e-12 {
			t.Fatalf("bounce %d: J drifts by %v", k, d)
		}
	}
}

func TestCaustic(t *testing.T) {
	e := Ellipse{2, 1}
	s := 0.3
	vx, vy := Inward(e, s, 0.6)
	lam := Caustic(e, Joachimsthal(e, s, vx, vy))
	for k := 0; k < 100; k++ {
		x, y := e.Point(s)
		if d := math.Abs(Tangency(e, lam, x, y, vx, vy)); d > 1e-10 {
			t.Fatalf("bounce %d: chord misses the caustic by %v", k, d)
		}
		s, vx, vy = Bounce(e, s, vx, vy)
	}
}

func TestCircleBilliard(t *testing.T) {
	c := Ellipse{1, 1}
	s, a := 0.4, 0.7
	vx, vy := Inward(c, s, a)
	s2, _, _ := Bounce(c, s, vx, vy)
	if d := math.Abs(Mod2Pi(s2 - s - 2*a)); d > 1e-12 && d < 2*math.Pi-1e-12 {
		t.Fatalf("circle: s' - s = %v, want %v", s2-s, 2*a)
	}
}

func TestStadium(t *testing.T) {
	st := Stadium{1, 1}
	s := 0.5
	vx, vy := Inward(st, s, 1.0)
	for k := 0; k < 200; k++ {
		s, vx, vy = Bounce(st, s, vx, vy)
		if math.Abs(math.Hypot(vx, vy)-1) > 1e-12 {
			t.Fatalf("speed drifts")
		}
	}
}

func TestReport(t *testing.T) {
	K := 0.97
	_, M := Orbit(K, 1, 2, 50)
	t.Logf("standard map K=0.97, 50 steps from (1,2): det of Jacobian product = %.15f, entries up to %.3g",
		M.Det(), math.Max(math.Max(math.Abs(M[0][0]), math.Abs(M[0][1])), math.Max(math.Abs(M[1][0]), math.Abs(M[1][1]))))
	t.Logf("trace at (0,0) = 2+K; at (pi,0) = 2-K; parabolic at K=4")
	for _, c := range []float64{0, math.Pi} {
		th, err := PeriodicOrbit(0.8, 1, 3, c)
		if err != nil {
			t.Fatal(err)
		}
		t.Logf("K=0.8 1/3 orbit from c=%.4f: residue %.4f, minimum of W: %v", c, Residue(0.8, th), IsMinimum(0.8, th))
	}
	for _, K := range []float64{0.9, 0.95, 0.9716, 1.0} {
		fib := []int{1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377}
		for i := 2; i < len(fib); i++ {
			p, q := fib[i-1], fib[i]
			th, err := PeriodicOrbit(K, p, q, math.Pi)
			if err != nil {
				t.Logf("K=%v %d/%d: %v", K, p, q, err)
				continue
			}
			t.Logf("K=%v %d/%d: residue of the orbit through pi %.4g", K, p, q, Residue(K, th))
		}
	}
	lo, hi := 0.95, 1.0 // bisection for the residue 0.25 of the orbit of type 144/233
	for i := 0; i < 40; i++ {
		mid := (lo + hi) / 2
		th, err := PeriodicOrbit(mid, 144, 233, math.Pi)
		if err != nil {
			t.Logf("bisection at K=%v: %v", mid, err)
			break
		}
		if Residue(mid, th) < 0.25 {
			lo = mid
		} else {
			hi = mid
		}
	}
	t.Logf("144/233: residue 0.25 at K = %.6f", (lo+hi)/2)
	g := (math.Sqrt(5) - 1) / 2
	m, q := Diophantine(g, 1000)
	t.Logf("golden: min q^2|w-p/q| over q<=1000 = %.6f at q=%d; 1/sqrt5 = %.6f", m, q, 1/math.Sqrt(5))
	for _, q := range []int{1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987} {
		x := float64(q) * g
		t.Logf("  q=%d: q^2|w-p/q| = %.6f", q, float64(q)*math.Abs(x-math.Round(x)))
	}
	for _, st := range [][2]float64{{0.3, 0.9}, {1.2, 0.8}} {
		e := Ellipse{2, 1}
		s, a0 := st[0], st[1]
		vx, vy := Inward(e, s, a0)
		J0 := Joachimsthal(e, s, vx, vy)
		lam := Caustic(e, J0)
		maxd, maxt := 0.0, 0.0
		for k := 0; k < 1000; k++ {
			x, y := e.Point(s)
			maxt = math.Max(maxt, math.Abs(Tangency(e, lam, x, y, vx, vy)))
			s, vx, vy = Bounce(e, s, vx, vy)
			maxd = math.Max(maxd, math.Abs(Joachimsthal(e, s, vx, vy)-J0))
		}
		t.Logf("ellipse a=2 b=1 from t=%v at angle %v: J=%.12f, drift over 1000 bounces %.2g, lambda=%.6f, tangency error %.2g",
			st[0], a0, J0, maxd, lam, maxt)
	}
	// sensitivity: ellipse versus stadium, two starts 1e-10 apart
	sens := func(c Curve) []float64 {
		s1, s2 := 0.5, 0.5+1e-10
		ax, ay := Inward(c, s1, 1.0)
		bx, by := Inward(c, s2, 1.0)
		out := []float64{}
		for k := 1; k <= 40; k++ {
			s1, ax, ay = Bounce(c, s1, ax, ay)
			s2, bx, by = Bounce(c, s2, bx, by)
			if k%10 == 0 {
				x1, y1 := c.Point(s1)
				x2, y2 := c.Point(s2)
				out = append(out, math.Hypot(x1-x2, y1-y2))
			}
		}
		return out
	}
	t.Logf("separation after 10,20,30,40 bounces, ellipse(2,1): %.3g", sens(Ellipse{2, 1}))
	t.Logf("separation after 10,20,30,40 bounces, stadium(1,1): %.3g", sens(Stadium{1, 1}))
}
