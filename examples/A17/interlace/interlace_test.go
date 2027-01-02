package interlace

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
	"testing"
)

const tol = 1e-9

func randHermitian(r *rand.Rand, n int) Matrix {
	a := New(n, n)
	for i := 0; i < n; i++ {
		a[i][i] = complex(r.NormFloat64(), 0)
		for j := i + 1; j < n; j++ {
			z := complex(r.NormFloat64(), r.NormFloat64())
			a[i][j], a[j][i] = z, cmplx.Conj(z)
		}
	}
	return a
}

func randMatrix(r *rand.Rand, m, n int) Matrix {
	a := New(m, n)
	for i := range a {
		for j := range a[i] {
			a[i][j] = complex(r.NormFloat64(), r.NormFloat64())
		}
	}
	return a
}

// randIsometry returns an n by k matrix with orthonormal columns, by the
// Gram-Schmidt process on random columns.
func randIsometry(r *rand.Rand, n, k int) Matrix {
	g := randMatrix(r, n, k)
	for j := 0; j < k; j++ {
		for l := 0; l < j; l++ {
			var d complex128
			for i := 0; i < n; i++ {
				d += cmplx.Conj(g[i][l]) * g[i][j]
			}
			for i := 0; i < n; i++ {
				g[i][j] -= d * g[i][l]
			}
		}
		s := 0.0
		for i := 0; i < n; i++ {
			s += real(g[i][j] * cmplx.Conj(g[i][j]))
		}
		s = math.Sqrt(s)
		for i := 0; i < n; i++ {
			g[i][j] /= complex(s, 0)
		}
	}
	return g
}

func near(t *testing.T, got, want []float64, eps float64) {
	t.Helper()
	if len(got) != len(want) {
		t.Fatalf("length %d, want %d", len(got), len(want))
	}
	for i := range got {
		if math.Abs(got[i]-want[i]) > eps {
			t.Fatalf("got %v, want %v", got, want)
		}
	}
}

func sum(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v
	}
	return s
}

func TestEigenResidual(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for _, n := range []int{1, 2, 3, 5, 8} {
		a := randHermitian(r, n)
		vals, v := Eigen(a)
		av := Mul(a, v)
		for i := 0; i < n; i++ {
			for k := 0; k < n; k++ {
				if cmplx.Abs(av[i][k]-complex(vals[k], 0)*v[i][k]) > 1e-10 {
					t.Fatalf("n = %d: residual at (%d, %d)", n, i, k)
				}
			}
		}
		vv := Mul(v.Star(), v)
		for i := range vv {
			for k := range vv[i] {
				want := 0.0
				if i == k {
					want = 1
				}
				if cmplx.Abs(vv[i][k]-complex(want, 0)) > 1e-12 {
					t.Fatalf("n = %d: v is not unitary", n)
				}
			}
		}
		for k := 1; k < n; k++ {
			if vals[k] > vals[k-1] {
				t.Fatal("eigenvalues not in decreasing order")
			}
		}
	}
}

func TestSpecialMatrices(t *testing.T) {
	near(t, Eigvals(New(3, 3)), []float64{0, 0, 0}, 1e-15)
	near(t, Eigvals(Identity(4)), []float64{1, 1, 1, 1}, 1e-15)
	// the path P4 and its corner P3
	p4 := New(4, 4)
	for i := 0; i < 3; i++ {
		p4[i][i+1], p4[i+1][i] = 1, 1
	}
	want := make([]float64, 4)
	for k := range want {
		want[k] = 2 * math.Cos(float64(k+1)*math.Pi/5)
	}
	near(t, Eigvals(p4), want, 1e-12)
	near(t, Eigvals(Sub(p4, []int{0, 1, 2}, []int{0, 1, 2})), []float64{math.Sqrt2, 0, -math.Sqrt2}, 1e-12)
	// a complex 2 by 2 matrix [[2, i], [-i, 2]] has the eigenvalues 3 and 1
	near(t, Eigvals(Matrix{{2, 1i}, {-1i, 2}}), []float64{3, 1}, 1e-12)
}

func TestOpeningExample(t *testing.T) {
	a := Diag([]float64{2, 0})
	for k := 0; k <= 36; k++ {
		th := float64(k) * math.Pi / 36
		c, s := complex(math.Cos(th), 0), complex(math.Sin(th), 0)
		b := Matrix{{c * c, c * s}, {s * c, s * s}}
		l := Eigvals(Add(a, b))
		r := math.Sqrt(5 + 4*math.Cos(2*th))
		near(t, l, []float64{(3 + r) / 2, (3 - r) / 2}, 1e-12)
	}
}

// region weyl
func TestWeyl(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for trial := 0; trial < 200; trial++ {
		n := 1 + trial%6
		a, b := randHermitian(r, n), randHermitian(r, n)
		la, lb, lc := Eigvals(a), Eigvals(b), Eigvals(Add(a, b))
		for i := 1; i <= n; i++ {
			for j := 1; j <= n; j++ {
				if i+j-1 <= n && lc[i+j-2] > la[i-1]+lb[j-1]+tol {
					t.Fatalf("upper bound fails at (%d, %d)", i, j)
				}
				if i+j >= n+1 && lc[i+j-n-1] < la[i-1]+lb[j-1]-tol {
					t.Fatalf("lower bound fails at (%d, %d)", i, j)
				}
			}
		}
	}
}

// endregion

func TestWeylExample(t *testing.T) {
	// the spectra (4, 2, 0) and (3, 1, 0): diagonal sums reach the ends
	la, lb := []float64{4, 2, 0}, []float64{3, 1, 0}
	near(t, Eigvals(Add(Diag(la), Diag(lb))), []float64{7, 3, 0}, 1e-12)
	near(t, Eigvals(Add(Diag(la), Diag([]float64{0, 1, 3}))), []float64{4, 3, 3}, 1e-12)
}

func TestKyFan(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	for trial := 0; trial < 100; trial++ {
		n := 2 + trial%5
		k := 1 + trial%n
		a, b := randHermitian(r, n), randHermitian(r, n)
		la, v := Eigen(a)
		top := sum(la[:k])
		u := randIsometry(r, n, k)
		if real(Trace(Mul(Mul(u.Star(), a), u))) > top+tol {
			t.Fatal("a trace exceeds the sum of the k largest eigenvalues")
		}
		vk := Sub(v, seq(n), seq(k))
		if math.Abs(real(Trace(Mul(Mul(vk.Star(), a), vk)))-top) > 1e-10 {
			t.Fatal("the eigenvectors do not reach the maximum")
		}
		lb, lc := Eigvals(b), Eigvals(Add(a, b))
		if sum(lc[:k]) > top+sum(lb[:k])+tol {
			t.Fatal("cor:wmin-fan-sum fails")
		}
	}
}

func seq(n int) []int {
	s := make([]int, n)
	for i := range s {
		s[i] = i
	}
	return s
}

func TestMonotone(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 8))
	for trial := 0; trial < 100; trial++ {
		n := 1 + trial%5
		a := randHermitian(r, n)
		g := randMatrix(r, n, n)
		b := Add(a, Mul(g, g.Star())) // b - a is positive semidefinite
		la, lb := Eigvals(a), Eigvals(b)
		for k := range la {
			if la[k] > lb[k]+tol {
				t.Fatal("prop:wmin-monotone fails")
			}
		}
	}
}

// region compression
func TestInterlacing(t *testing.T) {
	r := rand.New(rand.NewPCG(9, 10))
	for trial := 0; trial < 200; trial++ {
		n := 2 + trial%6
		m := 1 + trial%n
		a := randHermitian(r, n)
		v := randIsometry(r, n, m)
		la, lb := Eigvals(a), Eigvals(Mul(Mul(v.Star(), a), v))
		for i := 0; i < m; i++ {
			if lb[i] > la[i]+tol || lb[i] < la[i+n-m]-tol {
				t.Fatalf("interlacing fails for n = %d, m = %d", n, m)
			}
		}
	}
}

// endregion

func TestBordered(t *testing.T) {
	a, err := Bordered([]float64{3, 1, 0}, []float64{2, 0.5})
	if err != nil {
		t.Fatal(err)
	}
	near(t, Eigvals(a), []float64{3, 1, 0}, 1e-12)
	if cmplx.Abs(a[0][2]-complex(2/math.Sqrt(3), 0)) > 1e-15 || cmplx.Abs(a[1][2]-complex(math.Sqrt(15)/6, 0)) > 1e-15 {
		t.Fatal("the entries of b differ from the example", a)
	}
	if cmplx.Abs(a[2][2]-1.5) > 1e-15 {
		t.Fatal("a differs from 3/2")
	}
	if _, err := Bordered([]float64{2, 1, 0}, []float64{2, 2}); err != ErrNotStrict {
		t.Fatal("lists that do not interlace strictly must fail")
	}
	r := rand.New(rand.NewPCG(11, 12))
	for trial := 0; trial < 50; trial++ {
		n := 2 + trial%6
		pts := make([]float64, 2*n-1)
		x := 0.0
		for i := range pts {
			x -= 0.1 + r.Float64()
			pts[i] = x
		}
		lam, mu := make([]float64, n), make([]float64, n-1)
		for i := range pts {
			if i%2 == 0 {
				lam[i/2] = pts[i]
			} else {
				mu[i/2] = pts[i]
			}
		}
		a, err := Bordered(lam, mu)
		if err != nil {
			t.Fatal(err)
		}
		near(t, Eigvals(a), lam, 1e-9)
		near(t, Eigvals(Sub(a, seq(n-1), seq(n-1))), mu, 1e-12)
	}
}

func TestRankOne(t *testing.T) {
	// Section 2.5 and its figure: alpha = (3, 1, 0), beta = (7/2, 2, 1/2)
	v, err := RankOne([]float64{3, 1, 0}, []float64{3.5, 2, 0.5})
	if err != nil {
		t.Fatal(err)
	}
	near(t, []float64{v[0] * v[0], v[1] * v[1], v[2] * v[2]}, []float64{5.0 / 24, 5.0 / 8, 7.0 / 6}, 1e-14)
	// exr:wmin-secular-data: beta = (4, 2, 1/2)
	w, err := RankOne([]float64{3, 1, 0}, []float64{4, 2, 0.5})
	if err != nil {
		t.Fatal(err)
	}
	near(t, []float64{w[0] * w[0], w[1] * w[1], w[2] * w[2]}, []float64{5.0 / 12, 3.0 / 4, 4.0 / 3}, 1e-14)
	b := Diag([]float64{3, 1, 0})
	for i := range w {
		for j := range w {
			b[i][j] += complex(w[i]*w[j], 0)
		}
	}
	near(t, Eigvals(b), []float64{4, 2, 0.5}, 1e-12)
	// random changes of rank one interlace
	r := rand.New(rand.NewPCG(13, 14))
	for trial := 0; trial < 100; trial++ {
		n := 1 + trial%6
		a := randHermitian(r, n)
		x := randMatrix(r, n, 1)
		la, lb := Eigvals(a), Eigvals(Add(a, Mul(x, x.Star())))
		for k := 0; k < n; k++ {
			if lb[k] < la[k]-tol || (k+1 < n && lb[k+1] > la[k]+tol) {
				t.Fatal("thm:wmin-rank-one fails")
			}
		}
	}
}

func TestWielandtEigenChain(t *testing.T) {
	// For the chain S_j = span(u_1, ..., u_{i_j}) every orthonormal list
	// with x_j in S_j has sum x_j^* A x_j >= sum lambda_{i_j}.
	r := rand.New(rand.NewPCG(15, 16))
	for trial := 0; trial < 100; trial++ {
		n := 3 + trial%4
		a := randHermitian(r, n)
		la, u := Eigen(a)
		idx := []int{1, n} // i_1 = 1, i_2 = n
		want := la[idx[0]-1] + la[idx[1]-1]
		// x_1 in span(u_1), x_2 any unit vector orthogonal to x_1
		x1 := Sub(u, seq(n), []int{0})
		q := randIsometry(r, n-1, 1)
		x2 := Mul(Sub(u, seq(n), seq(n)[1:]), q)
		got := real(Trace(Mul(Mul(x1.Star(), a), x1))) + real(Trace(Mul(Mul(x2.Star(), a), x2)))
		if got < want-tol {
			t.Fatal("the eigen chain gives less than the sum")
		}
	}
}

func TestOstrowski(t *testing.T) {
	r := rand.New(rand.NewPCG(17, 18))
	for trial := 0; trial < 200; trial++ {
		n := 1 + trial%5
		a := randHermitian(r, n)
		s := randMatrix(r, n, n)
		if trial%4 == 0 && n > 1 {
			for i := range s { // a singular S: two equal columns
				s[i][1] = s[i][0]
			}
		}
		sig := SingularValues(s)
		lo, hi := sig[n-1]*sig[n-1], sig[0]*sig[0]
		la, lc := Eigvals(a), Eigvals(Mul(Mul(s.Star(), a), s))
		for k := 0; k < n; k++ {
			p, q := lo*la[k], hi*la[k]
			if p > q {
				p, q = q, p
			}
			if lc[k] < p-1e-8 || lc[k] > q+1e-8 {
				t.Fatal("thm:wmin-ostrowski fails")
			}
		}
	}
}

func padded(s []float64, k int) float64 {
	if k < len(s) {
		return s[k]
	}
	return 0
}

func TestSingular(t *testing.T) {
	r := rand.New(rand.NewPCG(19, 20))
	for trial := 0; trial < 100; trial++ {
		m, n, q := 1+trial%4, 1+(trial/4)%4, 1+(trial/16)%3
		a, b, c := randMatrix(r, m, n), randMatrix(r, m, n), randMatrix(r, n, q)
		sa, sb, ss, sc, sp := SingularValues(a), SingularValues(b), SingularValues(Add(a, b)), SingularValues(c), SingularValues(Mul(a, c))
		for i := 1; i <= 5; i++ {
			for j := 1; j <= 5; j++ {
				if padded(ss, i+j-2) > padded(sa, i-1)+padded(sb, j-1)+tol {
					t.Fatal("the sum inequality fails")
				}
				if padded(sp, i+j-2) > padded(sa, i-1)*padded(sc, j-1)+tol {
					t.Fatalf("the product inequality fails: %d %d %g %g %g", i, j, padded(sp, i+j-2), padded(sa, i-1), padded(sc, j-1))
				}
			}
		}
		// the squares of the singular values are the eigenvalues of a^*a or aa^*
		g := Mul(a.Star(), a)
		if m < n {
			g = Mul(a, a.Star())
		}
		for i, x := range Eigvals(g) {
			if math.Abs(sa[i]*sa[i]-x) > 1e-9 {
				t.Fatal("the squares of the singular values are wrong")
			}
		}
		// J(a) carries the singular values with both signs
		lj := Eigvals(Jordan(a))
		for i, x := range sa {
			if math.Abs(lj[i]-x) > 1e-10 || math.Abs(lj[m+n-1-i]+x) > 1e-10 {
				t.Fatal("the spectrum of J(a) is wrong")
			}
		}
		// delete the last column, when there are two at least
		if n >= 2 {
			d := Sub(a, seq(m), seq(n-1))
			sd := SingularValues(d)
			for i := 0; i < 5; i++ {
				if padded(sd, i) > padded(sa, i)+tol || padded(sd, i) < padded(sa, i+1)-tol {
					t.Fatal("the deletion inequality fails")
				}
			}
		}
	}
}

// region cube
func TestCube(t *testing.T) {
	for n := 1; n <= 6; n++ {
		a := SignedCube(n)
		sq := Mul(a, a)
		for i := range sq {
			for j := range sq[i] {
				want := 0.0
				if i == j {
					want = float64(n)
				}
				if cmplx.Abs(sq[i][j]-complex(want, 0)) > 0 {
					t.Fatalf("A_%d^2 is not %d I", n, n)
				}
			}
		}
	}
	// random sets of 2^{n-1} + 1 vertices have a vertex of degree >= sqrt n
	r := rand.New(rand.NewPCG(21, 22))
	for n := 2; n <= 7; n++ {
		N := 1 << n
		for trial := 0; trial < 50; trial++ {
			set := r.Perm(N)[:N/2+1]
			in := make(map[int]bool)
			for _, x := range set {
				in[x] = true
			}
			best := 0
			for _, x := range set {
				d := 0
				for k := 0; k < n; k++ {
					if in[x^(1<<k)] {
						d++
					}
				}
				best = max(best, d)
			}
			if float64(best) < math.Sqrt(float64(n)) {
				t.Fatalf("n = %d: a set has maximum degree %d", n, best)
			}
		}
	}
}

// endregion
