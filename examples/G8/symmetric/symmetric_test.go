package symmetric

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G8/curvature"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g (tolerance %g)", name, got, want, tol)
	}
}

func same(t *testing.T, name string, got, want Mat, tol float64) {
	t.Helper()
	near(t, name, Norm(Add(got, -1, want)), 0, tol)
}

// sym returns a random symmetric n x n matrix with entries of the size s.
func sym(r *rand.Rand, n int, s float64) Mat {
	A := Zero(n)
	for i := range n {
		for j := range i + 1 {
			A[i][j] = s * r.NormFloat64()
			A[j][i] = A[i][j]
		}
	}
	return A
}

// spd returns a random positive definite matrix.
func spd(r *rand.Rand, n int, s float64) Mat { return Fn(sym(r, n, s), math.Exp) }

// general returns a random matrix that has an inverse.
func general(r *rand.Rand, n int) Mat {
	g := spd(r, n, 0.5)
	k := sym(r, n, 1)
	_, U := Eigen(k)
	return Mul(g, U)
}

func det(A Mat) float64 {
	x, _ := Eigen(A)
	p := 1.0
	for _, v := range x {
		p *= v
	}
	return p
}

func TestDistance(t *testing.T) {
	one := Diag(1, 1)
	near(t, "from 1 to diag(e, 1/e)", Dist(one, Diag(math.E, 1/math.E)), math.Sqrt2, 1e-12)
	near(t, "from 1 to 4 in P_3", Dist(Diag(1, 1, 1), Diag(4, 4, 4)), math.Sqrt(3)*math.Log(4), 1e-12)
	r := rand.New(rand.NewPCG(11, 1))
	for range 100 {
		A, B, g := spd(r, 3, 1), spd(r, 3, 1), general(r, 3)
		d := Dist(A, B)
		near(t, "invariance", Dist(Act(g, A), Act(g, B)), d, 1e-9)
		inv := func(x float64) float64 { return 1 / x }
		near(t, "inverses", Dist(Fn(A, inv), Fn(B, inv)), d, 1e-9)
		s := r.Float64()
		M := Geodesic(A, B, s)
		near(t, "part of the geodesic", Dist(A, M), s*d, 1e-9)
		near(t, "other part", Dist(M, B), (1-s)*d, 1e-9)
		near(t, "determinant", math.Log(det(M)), (1-s)*math.Log(det(A))+s*math.Log(det(B)), 1e-9)
		same(t, "end", Geodesic(A, B, 1), B, 1e-9*Norm(B))
	}
}

func TestTriangles(t *testing.T) {
	r := rand.New(rand.NewPCG(11, 2))
	for range 1000 {
		P, A, B := spd(r, 3, 1), spd(r, 3, 1), spd(r, 3, 1)
		a, b, c := Dist(P, A), Dist(P, B), Dist(A, B)
		if a > b+c+1e-12 || b > a+c+1e-12 || c > a+b+1e-12 {
			t.Fatalf("triangle inequality: %v %v %v", a, b, c)
		}
		s := r.Float64()
		m := Dist(P, Geodesic(A, B, s))
		if m*m > (1-s)*a*a+s*b*b-s*(1-s)*c*c+1e-9 {
			t.Fatalf("a chord is longer than in the plane")
		}
	}
}

// chart is the metric tr(A^-1 dA A^-1 dA) on the matrices with the rows (x0, x1) and (x1, x2).
func chart(x []curvature.Jet) [][]curvature.Jet {
	f := x[0].Mul(x[2]).Sub(x[1].Mul(x[1])).Inv()
	p, q, s := x[2].Mul(f), x[1].Mul(f).Scale(-1), x[0].Mul(f) // the inverse matrix has the rows (p, q), (q, s)
	pq, qs, mix := p.Mul(q).Scale(2), q.Mul(s).Scale(2), p.Mul(s).Add(q.Mul(q)).Scale(2)
	return [][]curvature.Jet{{p.Mul(p), pq, q.Mul(q)}, {pq, mix, qs}, {q.Mul(q), qs, s.Mul(s)}}
}

func TestCurvature(t *testing.T) {
	near(t, "K of P_2^1", Curvature(Diag(math.Sqrt(0.5), -math.Sqrt(0.5)), Mat{{0, math.Sqrt(0.5)}, {math.Sqrt(0.5), 0}}), -0.5, 1e-14)
	r := rand.New(rand.NewPCG(11, 3))
	for range 50 {
		A := spd(r, 2, 0.5)
		V, W := sym(r, 2, 1), sym(r, 2, 1)
		root := Fn(A, invRoot)
		v, w := Mul(root, V, root), Mul(root, W, root)
		vv, ww, vw := Tr(Mul(v, v)), Tr(Mul(w, w)), Tr(Mul(v, w))
		K := curvature.Sectional(chart, []float64{A[0][0], A[0][1], A[1][1]}, []float64{V[0][0], V[0][1], V[1][1]},
			[]float64{W[0][0], W[0][1], W[1][1]})
		near(t, "K by the bracket and by the chart", Curvature(v, w)/(vv*ww-vw*vw), K, 1e-6)
	}
}

func equal(n int) []float64 {
	w := make([]float64, n)
	for i := range w {
		w[i] = 1 / float64(n)
	}
	return w
}

func TestMean(t *testing.T) {
	A := []Mat{Diag(1, 1), Diag(4, 9)}
	X, _, _ := Mean(A[0], A, equal(2), 1e-12, 50)
	same(t, "mean of 1 and diag(4, 9)", X, Diag(2, 3), 1e-10)

	r := rand.New(rand.NewPCG(11, 4))
	_, U := Eigen(sym(r, 3, 1))
	C, logs := make([]Mat, 6), make([]float64, 3)
	for i := range C {
		x := make([]float64, 3)
		for j := range x {
			x[j] = r.NormFloat64()
			logs[j] += x[j] / 6
			x[j] = math.Exp(x[j])
		}
		C[i] = Mul(U, Diag(x...), U.T())
	}
	X, _, _ = Mean(C[0], C, equal(6), 1e-12, 50)
	want := Mul(U, Diag(math.Exp(logs[0]), math.Exp(logs[1]), math.Exp(logs[2])), U.T())
	same(t, "mean of commuting matrices", X, want, 1e-10)
}

// TestFive uses the five matrices of the figure: half axes and the angle of the long one in degrees.
func TestFive(t *testing.T) {
	var A []Mat
	for _, e := range Five {
		A = append(A, Ellipse(e[0], e[1], e[2]))
	}
	X, err, n := Mean(A[0], A, equal(5), 1e-10, 100)
	Y, _, m := Newton(A[0], A, equal(5), 1e-10, 100)
	same(t, "two methods", X, Y, 1e-9)
	t.Logf("mean %.6v, error at most %.2g, %d steps, %d steps of Newton", X, err, n, m)
	s, area := 0.0, Zero(2)
	for i := range A {
		s += math.Log(det(A[i])) / 5
		area = Add(area, 0.2, A[i])
	}
	near(t, "determinant of the mean", math.Log(det(X)), s, 1e-9)
	t.Logf("det of the mean %.6f, of the arithmetic mean %.6f", det(X), det(area))
}

func TestTen(t *testing.T) {
	r := rand.New(rand.NewPCG(11, 5))
	A, w := make([]Mat, 10), equal(10)
	for i := range A {
		A[i] = spd(r, 3, 1)
	}
	X, err, n := Newton(A[0], A, w, 1e-12, 50)
	_, _, m := Mean(A[0], A, w, 1e-12, 200)
	t.Logf("%d steps of Newton, error at most %.2g; %d steps of the plain method", n, err, m)
	for k, P := 0, A[0]; k < 7; k++ {
		_, e, _ := Newton(A[0], A, w, 0, k)
		_, f, _ := Mean(P, A, w, 0, k)
		t.Logf("step %d: %.2e, plain %.2e", k, e, f)
	}
	g := general(r, 3)
	B := make([]Mat, 10)
	for i := range B {
		B[i] = Act(g, A[i])
	}
	Y, _, _ := Newton(B[0], B, w, 1e-12, 50)
	near(t, "invariance of the mean", Dist(Y, Act(g, X)), 0, 1e-9)
	for i := range A {
		inv, _, _ := Mean(X, A[i:i+1], []float64{1}, 1e-12, 5)
		near(t, "one matrix", Dist(inv, A[i]), 0, 1e-9)
	}
}
