package su2

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.10g, want %.10g", name, got, want)
	}
}

func random(r *rand.Rand) Element {
	a := complex(r.NormFloat64(), r.NormFloat64())
	b := complex(r.NormFloat64(), r.NormFloat64())
	n := complex(math.Hypot(cmplx.Abs(a), cmplx.Abs(b)), 0)
	return Element{a / n, b / n}
}

func mul(x, y [][]complex128) [][]complex128 {
	z := make([][]complex128, len(x))
	for i := range z {
		z[i] = make([]complex128, len(y[0]))
		for k := range y {
			for j := range y[k] {
				z[i][j] += x[i][k] * y[k][j]
			}
		}
	}
	return z
}

func distance(x, y [][]complex128) float64 {
	var d float64
	for i := range x {
		for j := range x[i] {
			d = max(d, cmplx.Abs(x[i][j]-y[i][j]))
		}
	}
	return d
}

// defect is the largest entry of D* D - 1.
func defect(d [][]complex128) float64 {
	n := len(d)
	s, one := make([][]complex128, n), make([][]complex128, n)
	for i := range n {
		s[i], one[i] = make([]complex128, n), make([]complex128, n)
		one[i][i] = 1
		for j := range n {
			s[i][j] = cmplx.Conj(d[j][i])
		}
	}
	return distance(mul(s, d), one)
}

func TestWigner(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for m := 0; m <= 40; m++ {
		g, h := random(r), random(r)
		dg, dh := Wigner(m, g), Wigner(m, h)
		near(t, "unitary", defect(dg), 0, 1e-10)
		near(t, "product", distance(mul(dg, dh), Wigner(m, g.Mul(h))), 0, 1e-10)
		beta := math.Pi * r.Float64()
		d, e := Wigner(m, TurnY(beta)), WignerSum(m, beta)
		tol := 1e-9
		if m > 20 {
			tol = 1e-4
		}
		for j := range d {
			for k := range d[j] {
				near(t, "sum", real(d[j][k]), e[j][k], tol)
				near(t, "real", imag(d[j][k]), 0, 1e-15)
			}
		}
		if m%2 == 0 {
			near(t, "middle", real(d[m/2][m/2]), Legendre(m/2, math.Cos(beta)), 1e-10)
		}
		theta := 2 * math.Pi * r.Float64()
		for j, row := range Wigner(m, TurnZ(theta)) {
			for k, x := range row {
				want := complex128(0)
				if j == k {
					want = cmplx.Rect(1, float64(m-2*j)*theta/2)
				}
				near(t, "diagonal", cmplx.Abs(x-want), 0, 1e-12)
			}
		}
	}
}

// The numbers of Section 6.9 on the loss of digits.
func TestLossOfDigits(t *testing.T) {
	d := Wigner(40, TurnY(math.Pi/2))
	if x := defect(d); x > 1e-14 {
		t.Errorf("the recursion has the defect %.2g", x)
	}
	var bad float64
	for j, row := range WignerSum(40, math.Pi/2) {
		for k, x := range row {
			bad = max(bad, math.Abs(x-real(d[j][k])))
		}
	}
	if bad < 1e-10 {
		t.Errorf("the sum has only the error %.2g", bad)
	}
	near(t, "largest term", 184756.0*184756/math.Pow(2, 20), 32553, 0.5)
	near(t, "middle entry", real(d[20][20]), 0.176, 0.5e-3)
	near(t, "Legendre", Legendre(20, 0), 0.176, 0.5e-3)
}

func TestCouple(t *testing.T) {
	h, u := 1/math.Sqrt2, 1/math.Sqrt(3)
	for _, x := range []struct {
		a, b, r int
		want    [][]float64
	}{
		{1, 1, 0, [][]float64{{1, 0}, {h, h}, {0, 1}}},
		{1, 1, 1, [][]float64{{h, -h}}},
		{2, 2, 2, [][]float64{{u, -u, u}}},
	} {
		for j, row := range Couple(x.a, x.b, x.r) {
			for i, c := range row {
				near(t, "small", c, x.want[j][i], 1e-15)
			}
		}
	}
	c := Couple(2, 1, 1)
	near(t, "2/3", c[0][0], math.Sqrt(2.0/3), 1e-15)
	near(t, "-1/3", c[0][1], -u, 1e-15)
}

// The coefficients form an orthogonal matrix, and they change the tensor
// product of two Wigner matrices into blocks.
func TestCoupleBlocks(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for _, x := range [][2]int{{1, 1}, {3, 2}, {2, 5}, {6, 6}, {20, 20}} {
		a, b := x[0], x[1]
		var worst float64
		g := random(r)
		da, db := Wigner(a, g), Wigner(b, g)
		for q := 0; q <= min(a, b); q++ {
			c := Couple(a, b, q)
			dm := Wigner(a+b-2*q, g)
			for p := 0; p <= min(a, b); p++ {
				e := Couple(a, b, p)
				for j := range c {
					for k := range e {
						// the index sums must agree for a common product
						var s float64
						if j+q == k+p {
							for i := range c[j] {
								s += c[j][i] * e[k][i]
							}
						}
						want := 0.0
						if p == q && j == k {
							want = 1
						}
						worst = max(worst, math.Abs(s-want))
					}
				}
			}
			if a == 20 {
				continue
			}
			// g(p_j) = sum over k of D_kj p_k, both sides in the products
			for j := range c {
				for i := 0; i <= a; i++ {
					for l := 0; l <= b; l++ {
						var left, right complex128
						for s, y := range c[j] {
							if n := j + q - s; n >= 0 && n <= b {
								left += complex(y, 0) * da[i][s] * db[l][n]
							}
						}
						if k := i + l - q; k >= 0 && k < len(c) {
							right = dm[k][j] * complex(c[k][i], 0)
						}
						near(t, "block", cmplx.Abs(left-right), 0, 1e-12)
					}
				}
			}
		}
		if a == 20 {
			near(t, "orthonormal", worst, 0, 1e-8)
		} else {
			near(t, "orthonormal", worst, 0, 1e-14)
		}
	}
}
