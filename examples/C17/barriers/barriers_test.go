package barriers

import (
	"math"
	"testing"
)

type rng struct{ s uint64 }

func (r *rng) float() float64 {
	r.s = r.s*6364136223846793005 + 1442695040888963407
	return float64(r.s>>11) / float64(uint64(1)<<53)
}

// point returns a point of the open set of b with entries in [−3, 3], by rejection.
func (r *rng) point(b Barrier) []float64 {
	x := make([]float64, b.Dim)
	for {
		for i := range x {
			x[i] = 6*r.float() - 3
		}
		if b.In(x) {
			return x
		}
	}
}

func (r *rng) dir(n int) []float64 {
	h := make([]float64, n)
	for i := range h {
		h[i] = 2*r.float() - 1
	}
	return h
}

// Along 20 000 random lines through random points, each barrier has |φ‴| ≤ 2 (φ″)^{3/2} and (φ')² ≤ ν φ″.
func TestRatios(t *testing.T) {
	r := &rng{1}
	for _, b := range []Barrier{Orthant(3), Lorentz(2), Lorentz(4), PSD2(), PSD3(), ExpCone(), EpiLog(), EpiEntropy(),
		Ball(3), GeoMean(0.3), GeoMean(0.5)} {
		maxT, maxP := 0.0, 0.0
		for k := 0; k < 20000; k++ {
			x := r.point(b)
			th, pa := b.Ratios(x, r.dir(b.Dim))
			maxT, maxP = math.Max(maxT, th), math.Max(maxP, pa)
		}
		if maxT > 2+1e-9 || maxP > b.Nu+1e-9 {
			t.Errorf("%s: max third ratio %.6f, max parameter ratio %.6f", b.Name, maxT, maxP)
		}
		t.Logf("%-10s third %.4f  param %.4f  nu %g", b.Name, maxT, maxP, b.Nu)
	}
}

// The half sum of the two logarithms on (0, 1) has |φ‴|/(φ″)^{3/2} near 2√2 at x = 0.001.
func TestHalfLog(t *testing.T) {
	th, _ := HalfLog().Ratios([]float64{0.001}, []float64{1})
	if th < 2.8 {
		t.Errorf("third ratio %.6f", th)
	}
}

// On the line through (0, 1) in 𝕃³, the Hessian of −log(t² − ‖x‖²) is 2I, and φ″(e) e = −φ'(e) = (0, 0, 2).
func TestLorentzHessian(t *testing.T) {
	b := Lorentz(2)
	e := []float64{0, 0, 1}
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			h := make([]float64, 3)
			h[i] += 1
			h[j] += 1
			hij := (b.Along(e, h).D2 - b.Along(e, unit(3, i)).D2 - b.Along(e, unit(3, j)).D2) / 2
			if i == j {
				hij = b.Along(e, unit(3, i)).D2
			}
			want := 0.0
			if i == j {
				want = 2
			}
			if math.Abs(hij-want) > 1e-12 {
				t.Errorf("H[%d][%d] = %g", i, j, hij)
			}
		}
	}
	if d := b.Along(e, unit(3, 2)).D1; math.Abs(d+2) > 1e-12 {
		t.Errorf("φ'(e) e = %g", d)
	}
}

func unit(n, i int) []float64 {
	u := make([]float64, n)
	u[i] = 1
	return u
}

// From (1, 1) the method reaches the centre of the polygon of the volume. Each damped step lowers φ by at least
// ω(λ), and each full step has λ⁺ ≤ (λ/(1 − λ))².
func TestVolumeCentre(t *testing.T) {
	p := Volume()
	tr := p.Centre([2]float64{1, 1}, 1e-12, 50)
	for k, s := range tr {
		t.Logf("k=%d x=(%.6f, %.6f) phi=%.6f lambda=%.3e", k, s.X[0], s.X[1], s.Phi, s.Lambda)
	}
	for k := 0; k+1 < len(tr); k++ {
		l := tr[k].Lambda
		if l > 0.25 {
			if tr[k].Phi-tr[k+1].Phi < Omega(l)-1e-12 {
				t.Errorf("step %d: decrease %.6f < ω(λ) = %.6f", k, tr[k].Phi-tr[k+1].Phi, Omega(l))
			}
		} else if tr[k+1].Lambda > (l/(1-l))*(l/(1-l))+1e-15 {
			t.Errorf("step %d: λ⁺ = %g > %g", k, tr[k+1].Lambda, (l/(1-l))*(l/(1-l)))
		}
	}
	last := tr[len(tr)-1]
	if len(tr) > 12 || last.Lambda > 1e-12 {
		t.Errorf("%d steps, last λ = %g", len(tr)-1, last.Lambda)
	}
	// The centre has the inner ellipse in the polygon, and the vertices within the radius ν + 2√ν.
	_, h := p.Derivs(last.X)
	worst := 0.0
	for _, v := range [][2]float64{{0, 0}, {3, 0}, {3, 1}, {0, 2}} {
		d := [2]float64{v[0] - last.X[0], v[1] - last.X[1]}
		r := math.Sqrt(d[0]*(h[0][0]*d[0]+h[0][1]*d[1]) + d[1]*(h[1][0]*d[0]+h[1][1]*d[1]))
		worst = math.Max(worst, r)
	}
	t.Logf("largest local distance of a vertex from the centre: %.4f; ν + 2√ν = %.4f", worst, 5+2*math.Sqrt(5))
	if worst > 5+2*math.Sqrt(5) {
		t.Errorf("vertex outside the outer ellipse")
	}
}

// At random points of the polygon of the volume and random y with r = ‖y − x‖_x < 1, the point y lies in the
// polygon and (1 − r)² ‖u‖²_x ≤ ‖u‖²_y ≤ (1 − r)^{−2} ‖u‖²_x.
func TestDikin(t *testing.T) {
	p := Volume()
	r := &rng{7}
	q := func(h [2][2]float64, u [2]float64) float64 {
		return u[0]*(h[0][0]*u[0]+h[0][1]*u[1]) + u[1]*(h[1][0]*u[0]+h[1][1]*u[1])
	}
	for k := 0; k < 20000; k++ {
		x := [2]float64{3 * r.float(), 2 * r.float()}
		if !p.In(x) {
			continue
		}
		_, hx := p.Derivs(x)
		d := [2]float64{2*r.float() - 1, 2*r.float() - 1}
		nd := math.Sqrt(q(hx, d))
		rad := r.float()
		y := [2]float64{x[0] + rad*d[0]/nd, x[1] + rad*d[1]/nd}
		if !p.In(y) {
			t.Fatalf("y = %v not in the polygon, r = %g", y, rad)
		}
		_, hy := p.Derivs(y)
		u := [2]float64{2*r.float() - 1, 2*r.float() - 1}
		a, b := q(hx, u), q(hy, u)
		if b < (1-rad)*(1-rad)*a*(1-1e-12) || b > a/((1-rad)*(1-rad))*(1+1e-12) {
			t.Fatalf("Hessian bounds fail at x = %v, y = %v", x, y)
		}
	}
}

// The square (0, 1)² has the centre (1/2, 1/2) for its four inequalities, (1/3, 1/2) when x₁ ≤ 1 is written twice,
// and a third centre on the diagonal when the inequality x₁ + x₂ ≤ 3 is added.
func TestSquareCentres(t *testing.T) {
	sq := Polygon{A: [][2]float64{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}, B: []float64{1, 0, 1, 0}}
	two := Polygon{A: append(append([][2]float64{}, sq.A...), [2]float64{1, 0}), B: append(append([]float64{}, sq.B...), 1)}
	red := Polygon{A: append(append([][2]float64{}, sq.A...), [2]float64{1, 1}), B: append(append([]float64{}, sq.B...), 3)}
	c1 := last(sq.Centre([2]float64{0.3, 0.6}, 1e-13, 50))
	c2 := last(two.Centre([2]float64{0.3, 0.6}, 1e-13, 50))
	c3 := last(red.Centre([2]float64{0.3, 0.6}, 1e-13, 50))
	t.Logf("centres %v %v %v", c1, c2, c3)
	if math.Abs(c1[0]-0.5) > 1e-12 || math.Abs(c2[0]-1.0/3) > 1e-12 || math.Abs(c2[1]-0.5) > 1e-12 ||
		math.Abs(c3[0]-c3[1]) > 1e-12 {
		t.Errorf("centres %v %v %v", c1, c2, c3)
	}
	// On the diagonal, the centre of the third description solves −1/s + 1/(1 − s) + 1/(3 − 2s) = 0.
	s := c3[0]
	if math.Abs(-1/s+1/(1-s)+1/(3-2*s)) > 1e-9 {
		t.Errorf("s = %g", s)
	}
}

func last(tr []Step) [2]float64 { return tr[len(tr)-1].X }

// Damped Newton finds the centre of a random polygon with 12 sides from 0 in a few steps.
func TestRandomPolygon(t *testing.T) {
	p := RandomPolygon(12, 2026)
	tr := p.Centre([2]float64{0, 0}, 1e-10, 100)
	for k, s := range tr {
		t.Logf("k=%d x=(%.6f, %.6f) phi=%.6f lambda=%.3e", k, s.X[0], s.X[1], s.Phi, s.Lambda)
	}
	if len(tr) > 10 {
		t.Errorf("%d steps", len(tr)-1)
	}
}

// For ψ(t) = −log(1 − t²) + c t² on the symmetric interval (−1, 1) with c = 100, the minimizer is 0 and
// ψ″(0) = 202, while the parameter is about 127. So the interval is not inside the ellipse of radius √ν.
func TestSymmetricRadius(t *testing.T) {
	c := 100.0
	nu := 0.0
	for i := 1; i < 200000; i++ {
		s := float64(i) / 200000
		d1 := 2*s/(1-s*s) + 2*c*s
		d2 := 2*(1+s*s)/((1-s*s)*(1-s*s)) + 2*c
		nu = math.Max(nu, d1*d1/d2)
	}
	t.Logf("a = %g, nu = %.4f", 2+2*c, nu)
	if math.Sqrt(2+2*c) <= math.Sqrt(nu) || nu < 126.9 || nu > 127 {
		t.Errorf("nu = %g", nu)
	}
}

// The centred third moment and the variance of three densities: uniform on [0, 1], 2(1 − x) on [0, 1], and the
// exponential density e^{−x} on [0, ∞). The ratios E X³/(E X²)^{3/2} are 0, 0.5657 and 2.
func TestThirdMoment(t *testing.T) {
	mom := func(p func(float64) float64, a, b float64) (m2, m3 float64) {
		const n = 2000000
		hw := (b - a) / n
		var m0, m1 float64
		raw := [4]float64{}
		for i := 0; i < n; i++ {
			x := a + (float64(i)+0.5)*hw
			w := p(x) * hw
			for k := 0; k < 4; k++ {
				raw[k] += w * math.Pow(x, float64(k))
			}
		}
		m0, m1 = raw[0], raw[1]/raw[0]
		e2, e3 := raw[2]/m0, raw[3]/m0
		return e2 - m1*m1, e3 - 3*m1*e2 + 2*m1*m1*m1
	}
	cases := []struct {
		p    func(float64) float64
		a, b float64
		want float64
	}{
		{func(x float64) float64 { return 1 }, 0, 1, 0},
		{func(x float64) float64 { return 2 * (1 - x) }, 0, 1, 2 * math.Sqrt(2) / 5},
		{func(x float64) float64 { return math.Exp(-x) }, 0, 60, 2},
	}
	for _, c := range cases {
		m2, m3 := mom(c.p, c.a, c.b)
		ratio := m3 / math.Pow(m2, 1.5)
		t.Logf("var %.6f third %.6f ratio %.6f", m2, m3, ratio)
		if math.Abs(ratio-c.want) > 1e-5 {
			t.Errorf("ratio %g, want %g", ratio, c.want)
		}
	}
}
