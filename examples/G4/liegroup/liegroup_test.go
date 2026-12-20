package liegroup

import (
	"math"
	"math/rand"
	"testing"
)

func randMat(r *rand.Rand, n int, scale float64) Mat {
	m := Zero(n)
	for i := range m {
		for j := range m[i] {
			m[i][j] = scale * (2*r.Float64() - 1)
		}
	}
	return m
}

func TestExpRotationPlane(t *testing.T) {
	for _, s := range []float64{0.3, 1, math.Pi, 7.5} {
		got := Exp(Mat{{0, -s}, {s, 0}})
		want := Mat{{math.Cos(s), -math.Sin(s)}, {math.Sin(s), math.Cos(s)}}
		if d := Dist(got, want); d > 1e-12 {
			t.Errorf("exp of rotation generator %v: error %g", s, d)
		}
	}
}

func TestExpAgainstRodrigues(t *testing.T) {
	r := rand.New(rand.NewSource(12))
	for k := 0; k < 200; k++ {
		w := [3]float64{6 * (2*r.Float64() - 1), 6 * (2*r.Float64() - 1), 6 * (2*r.Float64() - 1)}
		e := Exp(Hat(w))
		if d := Dist(e, Rodrigues(w)); d > 1e-11 {
			t.Fatalf("w = %v: exp and Rodrigues differ by %g", w, d)
		}
		if d := Dist(Mul(Transpose(e), e), Identity(3)); d > 1e-11 {
			t.Fatalf("w = %v: e^[w] not orthogonal, %g", w, d)
		}
		if d := math.Abs(Det(e) - 1); d > 1e-11 {
			t.Fatalf("w = %v: det e^[w] = %g", w, Det(e))
		}
	}
}

func TestDetExp(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for n := 1; n <= 5; n++ {
		for k := 0; k < 50; k++ {
			a := randMat(r, n, 1.5)
			got, want := Det(Exp(a)), math.Exp(Trace(a))
			if math.Abs(got-want) > 1e-10*want {
				t.Fatalf("n = %d: det exp A = %g, exp tr A = %g", n, got, want)
			}
		}
	}
}

func TestExpCommuting(t *testing.T) {
	a := Mat{{1, 2}, {0, 1}}
	b := Mat{{3, 4}, {0, 3}}
	if d := Dist(Bracket(a, b), Zero(2)); d != 0 {
		t.Fatalf("expected commuting matrices")
	}
	if d := Dist(Exp(Comb(1, a, 1, b)), Mul(Exp(a), Exp(b))); d > 1e-9*Norm(Exp(Comb(1, a, 1, b))) {
		t.Errorf("e^(A+B) differs from e^A e^B by %g", d)
	}
	x := Mat{{0, 1}, {0, 0}}
	y := Mat{{0, 0}, {1, 0}}
	if d := Dist(Exp(Comb(1, x, 1, y)), Mul(Exp(x), Exp(y))); d < 0.1 {
		t.Errorf("non-commuting pair should break e^(X+Y) = e^X e^Y, got gap %g", d)
	}
}

func TestBracketSO3IsCross(t *testing.T) {
	a := [3]float64{1, 2, -1}
	b := [3]float64{0.5, -3, 2}
	c := [3]float64{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
	if d := Dist(Bracket(Hat(a), Hat(b)), Hat(c)); d > 1e-14 {
		t.Errorf("[hat a, hat b] differs from hat(a x b) by %g", d)
	}
}

func TestSL2Witness(t *testing.T) {
	g := Mat{{-2, 0}, {0, -0.5}}
	if math.Abs(Det(g)-1) > 1e-15 {
		t.Fatalf("witness not in SL(2)")
	}
	if InExpSL2(g) {
		t.Errorf("witness reported in the image of exp")
	}
	if !InExpSL2(Comb(-1, Identity(2), 0, g)) {
		t.Errorf("-I is e^(pi J)")
	}
	if d := Dist(Exp(Mat{{0, -math.Pi}, {math.Pi, 0}}), Comb(-1, Identity(2), 0, g)); d > 1e-12 {
		t.Errorf("e^(pi J) differs from -I by %g", d)
	}
	r := rand.New(rand.NewSource(3))
	for k := 0; k < 500; k++ {
		x := randMat(r, 2, 3)
		x[1][1] = -x[0][0]
		e := Exp(x)
		if Trace(e) < -2+1e-9 && Dist(e, Comb(-1, Identity(2), 0, e)) > 1e-6 {
			t.Fatalf("exp of traceless %v has trace %g", x, Trace(e))
		}
	}
}

func TestSU2ToSO3(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for k := 0; k < 200; k++ {
		var q Quat
		s := 0.0
		for i := range q {
			q[i] = r.NormFloat64()
			s += q[i] * q[i]
		}
		for i := range q {
			q[i] /= math.Sqrt(s)
		}
		R := RotationOf(q)
		if d := Dist(Mul(Transpose(R), R), Identity(3)); d > 1e-13 {
			t.Fatalf("R(q) not orthogonal, %g", d)
		}
		if d := math.Abs(Det(R) - 1); d > 1e-13 {
			t.Fatalf("det R(q) = %g", Det(R))
		}
		mq := Quat{-q[0], -q[1], -q[2], -q[3]}
		if d := Dist(R, RotationOf(mq)); d > 1e-15 {
			t.Fatalf("q and -q give different rotations, %g", d)
		}
		p := Quat{r.NormFloat64(), r.NormFloat64(), r.NormFloat64(), r.NormFloat64()}
		n := math.Sqrt(p[0]*p[0] + p[1]*p[1] + p[2]*p[2] + p[3]*p[3])
		for i := range p {
			p[i] /= n
		}
		if d := Dist(RotationOf(QMul(p, q)), Mul(RotationOf(p), R)); d > 1e-13 {
			t.Fatalf("R(pq) differs from R(p) R(q) by %g", d)
		}
	}
	if d := Dist(RotationOf(Quat{1, 0, 0, 0}), Identity(3)); d != 0 {
		t.Errorf("R(1) is not I")
	}
	// The half-angle rule: cos(t/2) + sin(t/2) k rotates by t about the z-axis.
	th := 1.1
	R := RotationOf(Quat{math.Cos(th / 2), 0, 0, math.Sin(th / 2)})
	if d := Dist(R, Rodrigues([3]float64{0, 0, th})); d > 1e-14 {
		t.Errorf("half-angle quaternion gives the wrong rotation, %g", d)
	}
}
