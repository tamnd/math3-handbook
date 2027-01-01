package cyclic

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func gaussian(t *testing.T) *Field {
	K, err := NewField([]int64{1, 0}, []int64{0, -1}) // X^2 + 1, sigma(X) = -X
	if err != nil {
		t.Fatal(err)
	}
	return K
}

func cubic(t *testing.T) *Field {
	K, err := NewField([]int64{-1, -2, 1}, []int64{-2, 0, 1}) // X^3 + X^2 - 2X - 1, sigma(X) = X^2 - 2
	if err != nil {
		t.Fatal(err)
	}
	return K
}

func rationals(t *testing.T) *Field {
	K, err := NewField([]int64{0}, []int64{0}) // Q = Q[X]/(X), sigma = 1
	if err != nil {
		t.Fatal(err)
	}
	return K
}

func randElt(r *rand.Rand, K *Field, lo, hi int64) Elt {
	e := K.Zero()
	for i := range e {
		e[i].SetFrac64(lo+r.Int64N(hi-lo+1), 1+r.Int64N(3))
	}
	return e
}

func randAElt(r *rand.Rand, A *Crossed) AElt {
	x := A.Zero()
	for i := range x {
		x[i] = randElt(r, A.K, -4, 4)
	}
	return x
}

func q(a, b int64) *big.Rat { return big.NewRat(a, b) }

func TestCubicRoots(t *testing.T) {
	K := cubic(t)
	theta := K.FromInts(0, 1)
	if !K.Equal(K.SigmaPow(theta, 3), theta) || K.Equal(K.Sigma(theta), theta) {
		t.Fatal("sigma does not have order 3")
	}
	// the real roots 2 cos(2 pi j / 7), and sigma sends a root r to r^2 - 2
	f := func(x float64) float64 { return x*x*x + x*x - 2*x - 1 }
	r := []float64{2 * math.Cos(2*math.Pi/7), 2 * math.Cos(4*math.Pi/7), 2 * math.Cos(6*math.Pi/7)}
	for j, x := range r {
		if math.Abs(f(x)) > 1e-12 {
			t.Errorf("root %d: f = %g", j, f(x))
		}
		if math.Abs(x*x-2-r[(j+1)%3]) > 1e-12 {
			t.Errorf("sigma does not send root %d to root %d", j, (j+1)%3)
		}
	}
	// the norm is rational, and N(theta) = 1 since the product of the roots is 1
	if K.Norm(theta).Cmp(q(1, 1)) != 0 {
		t.Errorf("N(theta) = %v", K.Norm(theta))
	}
	if K.Norm(K.FromInts(2)).Cmp(q(8, 1)) != 0 {
		t.Error("N(2) is not 8")
	}
}

func TestFactorSets(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for _, K := range []*Field{rationals(t), gaussian(t), cubic(t)} {
		for _, b := range []*big.Rat{q(1, 1), q(2, 1), q(-1, 1), q(5, 7)} {
			A, _ := NewCyclic(K, b)
			if !A.IsCocycle() {
				t.Fatalf("n = %d, b = %v: the cyclic factor set is not a cocycle", K.N, b)
			}
			// a factor set that is not normalized: change by d with d(1) != 1
			d := make([]Elt, K.N)
			for i := range d {
				d[i] = K.Add(randElt(r, K, 1, 5), K.FromInts(7))
			}
			B := A.Coboundary(d)
			if !B.IsCocycle() {
				t.Fatal("a coboundary change is not a cocycle")
			}
			c11 := B.C[0][0]
			for s := 0; s < K.N; s++ {
				if !K.Equal(B.C[0][s], c11) || !K.Equal(B.C[s][0], K.SigmaPow(c11, s)) {
					t.Fatal("c(1, s) = c(1, 1) or c(s, 1) = s(c(1, 1)) fails")
				}
			}
			for _, C := range []*Crossed{A, B} {
				one := C.One()
				for k := 0; k < 20; k++ {
					x, y, z := randAElt(r, C), randAElt(r, C), randAElt(r, C)
					if !C.Equal(C.Mul(C.Mul(x, y), z), C.Mul(x, C.Mul(y, z))) {
						t.Fatal("not associative")
					}
					if !C.Equal(C.Mul(one, x), x) || !C.Equal(C.Mul(x, one), x) {
						t.Fatal("c(1,1)^{-1} u_1 is not the identity")
					}
					a, e := randElt(r, K, -3, 3), randElt(r, K, -3, 3)
					if !C.Equal(C.Mul(C.Embed(a), C.Embed(e)), C.Embed(K.Mul(a, e))) {
						t.Fatal("K is not embedded")
					}
					for s := 0; s < K.N; s++ {
						us := C.Mono(K.One(), s)
						if !C.Equal(C.Mul(us, C.Embed(a)), C.Mul(C.Embed(K.SigmaPow(a, s)), us)) {
							t.Fatal("u_s a = s(a) u_s fails")
						}
					}
				}
			}
			// the map u'_s -> d(s) u_s from B to A respects products
			phi := func(x AElt) AElt {
				y := A.Zero()
				for s := range x {
					y[s] = K.Mul(x[s], d[s])
				}
				return y
			}
			for k := 0; k < 10; k++ {
				x, y := randAElt(r, B), randAElt(r, B)
				if !A.Equal(phi(B.Mul(x, y)), A.Mul(phi(x), phi(y))) {
					t.Fatal("the coboundary map is not multiplicative")
				}
			}
		}
	}
}

func TestZeroB(t *testing.T) {
	K := gaussian(t)
	if _, err := NewCyclic(K, q(0, 1)); err == nil {
		t.Fatal("b = 0 was accepted")
	}
	A := &Crossed{K: K, C: CyclicFactorSet(K, q(0, 1))}
	if A.IsCocycle() {
		t.Fatal("a factor set with the value 0 passed")
	}
	u := A.Mono(K.One(), 1)
	if !A.IsZero(A.Mul(u, u)) {
		t.Fatal("u^2 is not 0 for b = 0")
	}
}

func TestDegreeThree(t *testing.T) {
	K := cubic(t)
	A, _ := NewCyclic(K, q(2, 1))
	r := rand.New(rand.NewPCG(3, 4))
	one := A.One()
	for k := 0; k < 200; k++ {
		x := randAElt(r, A)
		if A.IsZero(x) {
			continue
		}
		y, ok := A.Inv(x)
		if !ok || !A.Equal(A.Mul(x, y), one) || !A.Equal(A.Mul(y, x), one) {
			t.Fatalf("no two-sided inverse for %v", x)
		}
	}
	theta := K.FromInts(0, 1)
	u := A.Mono(K.One(), 1)
	th := A.Embed(theta)
	// (theta + u)(theta - u) = theta^2 + (theta^2 - theta - 2) u - u^2
	lhs := A.Mul(A.Add(th, u), A.Sub(th, u))
	want := A.Zero()
	want[0] = K.FromInts(0, 0, 1)
	want[1] = K.FromInts(-2, -1, 1)
	want[2] = K.FromInts(-1)
	if !A.Equal(lhs, want) {
		t.Fatalf("(theta + u)(theta - u) = %v", lhs)
	}
	// (1 + u)(1 + theta) = (1 + theta) + (theta^2 - 1) u
	lhs = A.Mul(A.Add(one, u), A.Add(one, th))
	want = A.Zero()
	want[0] = K.FromInts(1, 1)
	want[1] = K.FromInts(-1, 0, 1)
	if !A.Equal(lhs, want) {
		t.Fatalf("(1 + u)(1 + theta) = %v", lhs)
	}
}

func TestTwoAdic(t *testing.T) {
	K := cubic(t)
	r := rand.New(rand.NewPCG(5, 6))
	count := map[int]int{}
	for k := 0; k < 500; k++ {
		a := K.Zero()
		for i := range a {
			a[i].SetFrac64(r.Int64N(41)-20, 1+r.Int64N(16))
		}
		if K.IsZero(a) {
			continue
		}
		v := V2(K.Norm(a))
		if v%3 != 0 {
			t.Fatalf("v_2(N(%v)) = %d", a, v)
		}
		count[v]++
	}
	t.Logf("2-adic values of 500 norms: %v", count)
	// an integral element outside 2Z[theta] has an odd norm
	for k := 0; k < 500; k++ {
		a := K.FromInts(r.Int64N(41)-20, r.Int64N(41)-20, r.Int64N(41)-20)
		if a[0].Num().Bit(0) == 0 && a[1].Num().Bit(0) == 0 && a[2].Num().Bit(0) == 0 {
			continue
		}
		n := K.Norm(a)
		if !n.IsInt() || n.Num().Bit(0) == 0 {
			t.Fatalf("N(%v) = %v is not an odd integer", a, n)
		}
	}
}

func TestSplitCases(t *testing.T) {
	// b = 8 = N(2): with w = u/2, (1 - w)(1 + w + w^2) = 1 - w^3 = 0
	K := cubic(t)
	A, _ := NewCyclic(K, q(8, 1))
	w := A.Mono(K.FromRat(q(1, 2)), 1)
	one := A.One()
	x := A.Sub(one, w)
	y := A.Add(A.Add(one, w), A.Mul(w, w))
	if !A.IsZero(A.Mul(x, y)) || A.IsZero(x) || A.IsZero(y) {
		t.Fatal("no zero divisor for b = 8")
	}
	if ReducedNorm3(K, q(8, 1), x).Sign() != 0 {
		t.Fatal("the reduced norm of a zero divisor is not 0")
	}
	// b = 5 = N(1 + 2i) over Q(i): (5 - (1 - 2i) u)(5 + (1 - 2i) u) = 0
	G := gaussian(t)
	B, _ := NewCyclic(G, q(5, 1))
	x = B.Zero()
	x[0], x[1] = G.FromInts(5), G.FromInts(-1, 2)
	y = B.Zero()
	y[0], y[1] = G.FromInts(5), G.FromInts(1, -2)
	if !B.IsZero(B.Mul(x, y)) {
		t.Fatal("(5 - (1 - 2i) u)(5 + (1 - 2i) u) is not 0")
	}
	// b = 3: no zero divisor with integer coordinates in [-2, 2]
	// region search
	C, _ := NewCyclic(G, q(3, 1))
	found := 0
	for a0 := int64(-2); a0 <= 2; a0++ {
		for a1 := int64(-2); a1 <= 2; a1++ {
			for b0 := int64(-2); b0 <= 2; b0++ {
				for b1 := int64(-2); b1 <= 2; b1++ {
					z := C.Zero()
					z[0], z[1] = G.FromInts(a0, a1), G.FromInts(b0, b1)
					if !C.IsZero(z) && C.IsZeroDivisor(z) {
						found++
					}
				}
			}
		}
	}
	// endregion
	if found != 0 {
		t.Fatalf("%d zero divisors for b = 3", found)
	}
}

// phiMatrix is the matrix over Q of the map x -> sum_s a_s s(x) of K, for a = sum_s a_s u_s in (K, G, 1).
func phiMatrix(K *Field, a AElt) [][]*big.Rat {
	m := NewMat(K.N, K.N)
	for j := 0; j < K.N; j++ {
		e := K.Zero()
		e[j].SetInt64(1)
		img := K.Zero()
		for s := 0; s < K.N; s++ {
			img = K.Add(img, K.Mul(a[s], K.SigmaPow(e, s)))
		}
		for i := 0; i < K.N; i++ {
			m[i][j].Set(img[i])
		}
	}
	return m
}

func matMul(a, b [][]*big.Rat) [][]*big.Rat {
	m := NewMat(len(a), len(b[0]))
	t := new(big.Rat)
	for i := range a {
		for j := range b[0] {
			for k := range b {
				m[i][j].Add(m[i][j], t.Mul(a[i][k], b[k][j]))
			}
		}
	}
	return m
}

func TestTrivialFactorSet(t *testing.T) {
	for _, K := range []*Field{rationals(t), gaussian(t), cubic(t)} {
		A, _ := NewCyclic(K, q(1, 1))
		B := A.Basis()
		rows := NewMat(len(B), K.N*K.N)
		for i, x := range B {
			for _, y := range B {
				lhs := phiMatrix(K, A.Mul(x, y))
				rhs := matMul(phiMatrix(K, x), phiMatrix(K, y))
				for r := range lhs {
					for c := range lhs[r] {
						if lhs[r][c].Cmp(rhs[r][c]) != 0 {
							t.Fatal("Phi is not multiplicative")
						}
					}
				}
			}
			m := phiMatrix(K, x)
			for r := range m {
				for c := range m[r] {
					rows[i][r*K.N+c].Set(m[r][c])
				}
			}
		}
		if Rank(rows) != K.N*K.N {
			t.Fatalf("n = %d: Phi is not onto End_F(K)", K.N)
		}
	}
}

// kMat and its helpers compute with matrices over K.
type kMat [][]Elt

func kMul(K *Field, a, b kMat) kMat {
	n := len(a)
	m := make(kMat, n)
	for i := range m {
		m[i] = make([]Elt, n)
		for j := range m[i] {
			s := K.Zero()
			for k := 0; k < n; k++ {
				s = K.Add(s, K.Mul(a[i][k], b[k][j]))
			}
			m[i][j] = s
		}
	}
	return m
}

func kSigma(K *Field, a kMat) kMat {
	m := make(kMat, len(a))
	for i := range a {
		m[i] = make([]Elt, len(a))
		for j := range a {
			m[i][j] = K.Sigma(a[i][j])
		}
	}
	return m
}

// kSolve solves P X = Y over K by Gauss-Jordan elimination.
func kSolve(K *Field, p, y kMat) kMat {
	n := len(p)
	a := make(kMat, n)
	for i := range a {
		a[i] = append(append([]Elt{}, p[i]...), y[i]...)
	}
	for c := 0; c < n; c++ {
		r := c
		for K.IsZero(a[r][c]) {
			r++
		}
		a[r], a[c] = a[c], a[r]
		inv := K.Inv(a[c][c])
		for j := range a[c] {
			a[c][j] = K.Mul(a[c][j], inv)
		}
		for i := 0; i < n; i++ {
			if i != c && !K.IsZero(a[i][c]) {
				f := a[i][c]
				for j := range a[i] {
					a[i][j] = K.Sub(a[i][j], K.Mul(f, a[c][j]))
				}
			}
		}
	}
	x := make(kMat, n)
	for i := range x {
		x[i] = a[i][n:]
	}
	return x
}

// TestSemilinear checks the order of the factors in U sigma(U) ... sigma^{n-1}(U) = b I. V = A is a left K-space
// with a random basis w_j, and u w_j = sum_i U_ij w_i.
func TestSemilinear(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 8))
	for _, c := range []struct {
		K *Field
		b *big.Rat
	}{{gaussian(t), q(3, 1)}, {cubic(t), q(2, 1)}, {cubic(t), q(1, 1)}, {rationals(t), q(5, 1)}} {
		K, n := c.K, c.K.N
		A, _ := NewCyclic(K, c.b)
		u := A.Mono(K.One(), 1%n)
		if n == 1 {
			u = A.Embed(K.FromRat(c.b)) // for n = 1, u_1 = 1 and u = u^1 = b
		}
		for trial := 0; trial < 5; trial++ {
			p := make(kMat, n) // column j holds the coordinates of w_j in the basis 1, u, ..., u^{n-1}
			var w []AElt
			for {
				for i := range p {
					p[i] = make([]Elt, n)
					for j := range p[i] {
						p[i][j] = randElt(r, K, -3, 3)
					}
				}
				det := K.One()
				if n == 1 {
					det = p[0][0]
				} else if n == 2 {
					det = K.Sub(K.Mul(p[0][0], p[1][1]), K.Mul(p[0][1], p[1][0]))
				} else {
					det = DetK3(K, p)
				}
				if !K.IsZero(det) {
					break
				}
			}
			w = make([]AElt, n)
			img := make(kMat, n)
			for i := range img {
				img[i] = make([]Elt, n)
			}
			for j := 0; j < n; j++ {
				w[j] = A.Zero()
				for i := 0; i < n; i++ {
					w[j][i] = p[i][j]
				}
				uw := A.Mul(u, w[j])
				for i := 0; i < n; i++ {
					img[i][j] = uw[i]
				}
			}
			U := kSolve(K, p, img)
			prod, rev := U, U
			s := U
			for k := 1; k < n; k++ {
				s = kSigma(K, s)
				prod = kMul(K, prod, s)
				rev = kMul(K, s, rev)
			}
			for i := 0; i < n; i++ {
				for j := 0; j < n; j++ {
					want := K.Zero()
					if i == j {
						want = K.FromRat(c.b)
					}
					if !K.Equal(prod[i][j], want) {
						t.Fatalf("n = %d: U s(U) ... is not b I", n)
					}
				}
			}
			if n == 3 && trial == 0 {
				same := true
				for i := 0; i < n; i++ {
					for j := 0; j < n; j++ {
						if !K.Equal(rev[i][j], prod[i][j]) {
							same = false
						}
					}
				}
				if same {
					t.Fatal("n = 3: the reverse order gives b I too")
				}
			}
			if n == 3 {
				if K.Norm(DetK3(K, U)).Cmp(new(big.Rat).Mul(c.b, new(big.Rat).Mul(c.b, c.b))) != 0 {
					t.Fatal("N(det U) is not b^3")
				}
			}
		}
	}
}

func TestReducedNorm(t *testing.T) {
	K := cubic(t)
	r := rand.New(rand.NewPCG(9, 10))
	for _, b := range []*big.Rat{q(2, 1), q(1, 1), q(-3, 5)} {
		A, _ := NewCyclic(K, b)
		for k := 0; k < 30; k++ {
			x := randAElt(r, A)
			d := DetK3(K, RightMatrixK(A, x))
			nrd := ReducedNorm3(K, b, x)
			if !K.Equal(d, K.FromRat(nrd)) {
				t.Fatalf("det_K of right multiplication %v is not %v", d, nrd)
			}
			// the determinant over Q of y -> y x is Nrd(x)^3
			B := A.Basis()
			m := NewMat(len(B), len(B))
			for j, e := range B {
				col := A.Flat(A.Mul(e, x))
				for i := range col {
					m[i][j].Set(col[i])
				}
			}
			cube := new(big.Rat).Mul(nrd, new(big.Rat).Mul(nrd, nrd))
			if Det(m).Cmp(cube) != 0 {
				t.Fatal("det over Q is not Nrd^3")
			}
		}
	}
}

func TestOppositeAndNorms(t *testing.T) {
	K := cubic(t)
	r := rand.New(rand.NewPCG(11, 12))
	b := q(2, 1)
	A, _ := NewCyclic(K, b)
	C, _ := NewCyclic(K, new(big.Rat).Inv(b))
	v := C.Mono(K.One(), 1)
	vinv, _ := C.Inv(v)
	// psi(a u^i) = v^{-i} a is an anti-isomorphism A -> C
	psi := func(x AElt) AElt {
		y := C.Zero()
		p := C.One()
		for i := 0; i < K.N; i++ {
			y = C.Add(y, C.Mul(p, C.Embed(x[i])))
			p = C.Mul(p, vinv)
		}
		return y
	}
	for k := 0; k < 20; k++ {
		x, y := randAElt(r, A), randAElt(r, A)
		if !C.Equal(psi(A.Mul(x, y)), C.Mul(psi(y), psi(x))) {
			t.Fatal("psi is not an anti-homomorphism")
		}
	}
	// (K, sigma, b N(a)) -> (K, sigma, b): x u'^i -> x (a u)^i
	a := K.FromInts(1, 2, -1)
	D, _ := NewCyclic(K, new(big.Rat).Mul(b, K.Norm(a)))
	au := A.Mono(a, 1)
	chi := func(x AElt) AElt {
		y := A.Zero()
		p := A.One()
		for i := 0; i < K.N; i++ {
			y = A.Add(y, A.Mul(A.Embed(x[i]), p))
			p = A.Mul(p, au)
		}
		return y
	}
	for k := 0; k < 20; k++ {
		x, y := randAElt(r, D), randAElt(r, D)
		if !A.Equal(chi(D.Mul(x, y)), A.Mul(chi(x), chi(y))) {
			t.Fatal("chi is not a homomorphism")
		}
	}
}

// TestTensor checks the idempotent proof of (K, s, b) (x) (K, s, b') ~ (K, s, b b') for K = Q(i).
func TestTensor(t *testing.T) {
	K := gaussian(t)
	for _, c := range [][2]int64{{3, 3}, {3, 5}, {-1, -1}, {2, 3}, {1, 1}, {1, 7}} {
		A, _ := NewCyclic(K, q(c[0], 1))
		B, _ := NewCyclic(K, q(c[1], 1))
		QA, QB := A.ToQAlg(), B.ToQAlg()
		R := Tensor(QA, QB)
		flat := func(C *Crossed, a Elt, i int) Vec { return Vec(C.Flat(C.Mono(a, i))) }
		one1, i1 := flat(A, K.One(), 0), flat(A, K.FromInts(0, 1), 0)
		one2, i2 := flat(B, K.One(), 0), flat(B, K.FromInts(0, 1), 0)
		half := q(1, 2)
		// e = (1 (x) 1 - i (x) i) / 2
		e := R.Scale(R.Add(Pure(one1, one2), R.Scale(Pure(i1, i2), q(-1, 1))), half)
		w := Pure(flat(A, K.One(), 1), flat(B, K.One(), 1))
		I := R.Mul(Pure(i1, one2), e)
		W := R.Mul(w, e)
		bb := q(c[0]*c[1], 1)
		switch {
		case !R.Equal(R.Mul(e, e), e):
			t.Fatal("e is not idempotent")
		case !R.Equal(R.Mul(e, w), R.Mul(w, e)):
			t.Fatal("w does not commute with e")
		case !R.Equal(I, R.Mul(Pure(one1, i2), e)):
			t.Fatal("(i (x) 1) e != (1 (x) i) e")
		case !R.Equal(R.Mul(I, I), R.Scale(e, q(-1, 1))):
			t.Fatal("I^2 != -e")
		case !R.Equal(R.Mul(W, W), R.Scale(e, bb)):
			t.Fatal("W^2 != b b' e")
		case !R.Equal(R.Mul(W, I), R.Scale(R.Mul(I, W), q(-1, 1))):
			t.Fatal("W I != -I W")
		case R.CornerDim(e) != 4:
			t.Fatalf("dim e R e = %d", R.CornerDim(e))
		}
	}
}

// TestLaurent checks (1 - i t)^{-1} = (1 + i t)(1 + t^2 + t^4 + ...) in C((t; conj)), up to t^20.
func TestLaurent(t *testing.T) {
	K := gaussian(t)
	const M = 20
	mul := func(a, b []Elt) []Elt {
		c := make([]Elt, M+1)
		for k := range c {
			c[k] = K.Zero()
		}
		for i := 0; i <= M; i++ {
			for j := 0; i+j <= M; j++ {
				c[i+j] = K.Add(c[i+j], K.Mul(a[i], K.SigmaPow(b[j], i)))
			}
		}
		return c
	}
	series := func() []Elt {
		s := make([]Elt, M+1)
		for k := range s {
			s[k] = K.Zero()
		}
		return s
	}
	f := series()
	f[0], f[1] = K.One(), K.FromInts(0, -1)
	g := series()
	for k := 0; k <= M; k++ {
		if k%2 == 0 {
			g[k] = K.One()
		} else {
			g[k] = K.FromInts(0, 1)
		}
	}
	for _, p := range [][]Elt{mul(f, g), mul(g, f)} {
		for k := 0; k <= M; k++ {
			want := K.Zero()
			if k == 0 {
				want = K.One()
			}
			if !K.Equal(p[k], want) {
				t.Fatalf("coefficient %d of the product is %v", k, p[k])
			}
		}
	}
	// (i t)^2 = t^2
	it := series()
	it[1] = K.FromInts(0, 1)
	sq := mul(it, it)
	if !K.Equal(sq[2], K.One()) {
		t.Fatal("(i t)^2 is not t^2")
	}
}
