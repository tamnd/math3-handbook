package cones

import (
	"math"
	"math/rand"
	"testing"
)

func TestTowns(t *testing.T) {
	r := SolveTowns()
	if math.Abs(r.Primal-r.Exact) > 1e-12 || math.Abs(r.Dual-r.Exact) > 1e-12 {
		t.Errorf("primal %v, dual %v, exact %v", r.Primal, r.Dual, r.Exact)
	}
	p, v := ExactPoint()
	if math.Hypot(p[0]-r.Point[0], p[1]-r.Point[1]) > 1e-12 {
		t.Errorf("point %v, exact %v", r.Point, p)
	}
	var sum [2]float64
	dual := 0.0
	for i := range v {
		if math.Abs(math.Hypot(v[i][0], v[i][1])-1) > 1e-14 {
			t.Errorf("v_%d has length %v", i, math.Hypot(v[i][0], v[i][1]))
		}
		if math.Hypot(v[i][0]-r.Units[i][0], v[i][1]-r.Units[i][1]) > 1e-12 {
			t.Errorf("v_%d = %v, exact %v", i, r.Units[i], v[i])
		}
		sum[0] += v[i][0]
		sum[1] += v[i][1]
		dual += Dot(v[i][:], Towns[i][:])
	}
	if math.Hypot(sum[0], sum[1]) > 1e-14 || math.Abs(dual-r.Exact) > 1e-14 {
		t.Errorf("sum %v, exact dual value %v", sum, dual)
	}
	// weak duality: every x has sum |x - a_i| >= the dual value
	rng := rand.New(rand.NewSource(1))
	for k := 0; k < 1000; k++ {
		x := [2]float64{8*rng.Float64() - 2, 8*rng.Float64() - 2}
		s := 0.0
		for _, a := range Towns {
			s += math.Hypot(a[0]-x[0], a[1]-x[1])
		}
		if s < dual-1e-12 {
			t.Errorf("x = %v gives %v < %v", x, s, dual)
		}
	}
	t.Logf("point %.6f, distances %.5f, value %.6f", r.Point, r.Distance, r.Primal)
}

func TestDualPairs(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	expPts := [][3]float64{{1, 1, math.E}, {-1, 0, 0}, {0, 1, 1}, {-3, 0, 2}}
	expDual := [][3]float64{{-math.E, 0, 1}, {0, 0, 1}, {-1, -1, 1}, {0, 2, 0}}
	for _, p := range expPts {
		if !InExp(p[0], p[1], p[2], 1e-12) {
			t.Errorf("%v should lie in K_exp", p)
		}
	}
	for _, q := range expDual {
		if !InExpDual(q[0], q[1], q[2], 1e-12) {
			t.Errorf("%v should lie in K_exp*", q)
		}
	}
	for i := 0; i < 3; i++ {
		if d := Dot(expPts[i][:], expDual[i][:]); math.Abs(d) > 1e-12 {
			t.Errorf("pair %d has inner product %v", i, d)
		}
	}
	if InExpDual(1, 1, math.E, 1e-9) {
		t.Errorf("(1, 1, e) is not in K_exp*")
	}
	// K_exp* is the image of K_exp under (x, y, z) -> (-y, -x, z/e)
	for k := 0; k < 20000; k++ {
		x, y, z := 4*rng.NormFloat64(), math.Abs(rng.NormFloat64()), 6*rng.Float64()
		if InExp(x, y, z, 0) != InExpDual(-y, -x, z/math.E, 0) {
			t.Fatalf("image test fails at %v", [3]float64{x, y, z})
		}
	}
	// random pairs from a cone and its dual have a nonnegative inner product
	neg := 0
	for k := 0; k < 200000; k++ {
		p := [3]float64{3 * rng.NormFloat64(), 2 * rng.Float64(), 5 * rng.Float64()}
		q := [3]float64{3 * rng.NormFloat64(), 3 * rng.NormFloat64(), 5 * rng.Float64()}
		if InExp(p[0], p[1], p[2], 0) && InExpDual(q[0], q[1], q[2], 0) {
			if Dot(p[:], q[:]) < -1e-12 {
				neg++
			}
		}
		a := 0.05 + 0.9*rng.Float64()
		p = [3]float64{3 * rng.Float64(), 3 * rng.Float64(), 3 * rng.NormFloat64()}
		q = [3]float64{3 * rng.Float64(), 3 * rng.Float64(), 3 * rng.NormFloat64()}
		if InPow(a, p[0], p[1], p[2], 0) && InPowDual(a, q[0], q[1], q[2], 0) {
			if Dot(p[:], q[:]) < -1e-12 {
				neg++
			}
		}
		// the power cone is self-dual for <p, q>_D = a x u + (1 - a) y v + z w
		if InPow(a, p[0], p[1], p[2], 0) != InPowDual(a, a*p[0], (1-a)*p[1], p[2], 0) {
			t.Fatalf("D-scaling fails at a = %v, p = %v", a, p)
		}
		l := []float64{rng.NormFloat64(), rng.NormFloat64(), 2 * rng.NormFloat64()}
		m := []float64{rng.NormFloat64(), rng.NormFloat64(), 2 * rng.NormFloat64()}
		if InLorentz(l, 0) && InLorentz(m, 0) && Dot(l, m) < -1e-12 {
			neg++
		}
	}
	if neg > 0 {
		t.Errorf("%d pairs with a negative inner product", neg)
	}
	// neither cone is self-dual
	for _, a := range []float64{0.5, 0.3, 0.9} {
		if !InPowDual(a, a, 1-a, 1, 1e-12) || InPow(a, a, 1-a, 1, 1e-12) {
			t.Errorf("(a, 1-a, 1) should lie in K* and not in K for a = %v", a)
		}
	}
	if !InPowDual(0.5, 1, 1, 2, 1e-12) || InPow(0.5, 1, 1, 2, 1e-12) {
		t.Errorf("(1, 1, 2) should lie in K* and not in K for a = 1/2")
	}
}

func TestFolds(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for k := 1; k <= 8; k++ {
		for i := 0; i < 20000; i++ {
			x1, x2 := 3*rng.NormFloat64(), 3*rng.NormFloat64()
			tt := 3 * rng.Float64()
			if FoldFeasible(k, x1, x2, tt, 1e-12) != InPolygon(k, x1, x2, tt, 1e-12) {
				if math.Abs(Gauge(k, x1, x2)-tt) > 1e-9 {
					t.Fatalf("k = %d: folds and polygon differ at %v", k, [3]float64{x1, x2, tt})
				}
			}
		}
		// the vertices lie on the axes at the radius 1/cos(pi/N)
		r := 1 + FoldError(k)
		if !FoldFeasible(k, r, 0, 1, 1e-12) || FoldFeasible(k, r+1e-9, 0, 1, 0) || !FoldFeasible(k, 0, r, 1, 1e-12) {
			t.Errorf("k = %d: the vertex on the axis is wrong", k)
		}
		me := MeasuredError(k, 4096)
		if math.Abs(me-FoldError(k)) > 1e-9 {
			t.Errorf("k = %d: measured error %v, exact %v", k, me, FoldError(k))
		}
		if FoldError(k) > math.Pi*math.Pi/math.Pow(4, float64(k+1)) {
			t.Errorf("k = %d: error above pi^2 4^-(k+1)", k)
		}
		// a polygon within 1 + delta needs at least pi/arccos(1/(1 + delta)) sides
		n := float64(int(1) << (k + 1))
		if lb := math.Pi / math.Acos(1/(1+FoldError(k))); math.Abs(lb-n) > 1e-6 {
			t.Errorf("k = %d: lower bound %v, sides %v", k, lb, n)
		}
		t.Logf("k = %d: N = %3.0f sides, error %.6e", k, n, FoldError(k))
	}
}

func TestTower(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for _, n := range []int{2, 3, 5, 7, 10, 64, 100, 1000} {
		for _, eps := range []float64{1, 0.5, 0.1, 1e-3, 1e-6} {
			tc := Tower(n, eps)
			lg := math.Log2(1 / eps)
			if tc.Levels != int(math.Ceil(math.Log2(float64(n)))) {
				t.Errorf("n = %d: %d levels", n, tc.Levels)
			}
			if tc.Factor > 1+eps {
				t.Errorf("n = %d, eps = %v: factor %v", n, eps, tc.Factor)
			}
			sum, folds, lsum := 0, 0, 0
			for l, c := range tc.Polygons {
				sum += c
				folds += c * tc.Folds[l]
				lsum += (l + 1) * c
				if float64(c) >= float64(n)*math.Ldexp(1, -l) { // c_l < n 2^(1-l), l counted from 1
					t.Errorf("n = %d: c_%d = %d", n, l+1, c)
				}
				if float64(tc.Folds[l]) > 3+float64(l+1)/2+lg/2 || tc.Folds[l] < 1 {
					t.Errorf("k_%d = %d", l+1, tc.Folds[l])
				}
			}
			if sum != n-1 || float64(folds) > float64(n)*(8+lg) || lsum >= 3*n {
				t.Errorf("n = %d, eps = %v: %d polygons, %d folds", n, eps, sum, folds)
			}
			if float64(tc.Variables) >= float64(n)*(7+lg/2) || float64(tc.Ineqs) >= float64(n)*(14+lg) {
				t.Errorf("n = %d, eps = %v: %d variables, %d inequalities", n, eps, tc.Variables, tc.Ineqs)
			}
			if n <= 10 {
				for i := 0; i < 2000; i++ {
					x := make([]float64, n)
					for j := range x {
						x[j] = rng.NormFloat64()
					}
					nx := math.Sqrt(Dot(x, x))
					v := TowerValue(x, eps)
					if v > nx*(1+1e-12) || nx > (1+eps)*v*(1+1e-12) {
						t.Fatalf("n = %d, eps = %v: |x| = %v, tower %v", n, eps, nx, v)
					}
				}
			}
		}
	}
	tc := Tower(1000, 1e-6)
	t.Logf("n = 1000, eps = 1e-6: levels %d, folds %v, variables %d, inequalities %d", tc.Levels, tc.Folds, tc.Variables, tc.Ineqs)
}

func TestReduceRank(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	for trial := 0; trial < 50; trial++ {
		n := 3 + rng.Intn(6)
		m := rng.Intn(n * (n + 1) / 2)
		g := make([][]float64, n)
		for i := range g {
			g[i] = make([]float64, n)
			for j := range g[i] {
				g[i][j] = rng.NormFloat64()
			}
		}
		x := make([][]float64, n) // X = G G^T has full rank
		for i := range x {
			x[i] = make([]float64, n)
			for j := range x[i] {
				x[i][j] = Dot(g[i], g[j])
			}
		}
		as := make([][][]float64, m)
		b := make([]float64, m)
		for k := range as {
			as[k] = make([][]float64, n)
			for i := range as[k] {
				as[k][i] = make([]float64, n)
			}
			for i := 0; i < n; i++ {
				for j := i; j < n; j++ {
					v := rng.NormFloat64()
					as[k][i][j], as[k][j][i] = v, v
				}
			}
			b[k] = TraceDot(as[k], x)
		}
		y, r := ReduceRank(x, as)
		if r*(r+1)/2 > m || !InPSD(y, 1e-8) {
			t.Fatalf("n = %d, m = %d: rank %d", n, m, r)
		}
		for k := range as {
			if math.Abs(TraceDot(as[k], y)-b[k]) > 1e-7*(1+math.Abs(b[k])) {
				t.Fatalf("n = %d, m = %d: constraint %d moved from %v to %v", n, m, k, b[k], TraceDot(as[k], y))
			}
		}
		if m == 0 && TraceDot(y, y) > 1e-12 {
			t.Errorf("m = 0 must give X = 0")
		}
	}
}

func TestCycle5(t *testing.T) {
	cc := Cycle5()
	want := 5 * (5 + math.Sqrt(5)) / 8
	if cc.MaxCut != 4 || math.Abs(cc.LambdaMax-(5+math.Sqrt(5))/2) > 1e-12 ||
		math.Abs(cc.Dual-want) > 1e-12 || math.Abs(cc.Primal-want) > 1e-12 ||
		cc.MinEigX < -1e-12 || cc.RankX != 2 {
		t.Errorf("%+v, want the bound %v", cc, want)
	}
	t.Logf("max cut %d, bound %.6f", cc.MaxCut, cc.Dual)
}
