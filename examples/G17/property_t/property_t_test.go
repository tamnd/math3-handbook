package propertyt

import (
	"math"
	"math/big"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12f, want %.12f", name, got, want)
	}
}

func TestSevenGenerators(t *testing.T) {
	w := LinkGraph(7, SevenGenerators())
	for a := range 7 { // two points lie on exactly one line
		for b := range 7 {
			common := 0.0
			for l := 7; l < 14; l++ {
				common += w[a][l] * w[b][l]
			}
			if want := map[bool]float64{true: 3, false: 1}[a == b]; common != want {
				t.Errorf("points %d and %d: %v common lines", a, b, common)
			}
		}
	}
	lambda := Lambda1(w)
	near(t, "lambda1", lambda, 1-math.Sqrt2/3, 1e-10)
	near(t, "lambda1", lambda, 0.528595, 5e-7)
	eps, ok := Constant(lambda)
	if !ok {
		t.Error("the criterion does not apply")
	}
	near(t, "eps", eps, 0.4652, 5e-5)
	near(t, "the constant of the first paper", eps*eps/math.Sqrt(3), 0.1249, 5e-5)
}

// The link graph of Z with the generators -2, -1, 1, 2 is a path, and the one
// of a finite group with all elements but 1 is complete.
func TestLinksOfGenerators(t *testing.T) {
	path := newMatrix(4)
	for i := range 3 {
		path[i][i+1], path[i+1][i] = 1, 1
	}
	near(t, "path", Lambda1(path), 0.5, 1e-10)
	for m := 3; m <= 12; m++ {
		w := newMatrix(m - 1)
		for i := range w {
			for j := range w {
				if i != j {
					w[i][j] = 1
				}
			}
		}
		eps, _ := Constant(Lambda1(w))
		near(t, "complete graph", eps*eps, 2*float64(m)/float64(m-1), 1e-10)
	}
}

func TestPlanes(t *testing.T) {
	for _, q := range []int{2, 3, 5} { // points and lines are vectors up to a factor
		var pts [][3]int
		for x := range q * q * q {
			v := [3]int{x / q / q, x / q % q, x % q}
			for _, c := range v {
				if c == 1 {
					pts = append(pts, v)
				}
				if c != 0 {
					break
				}
			}
		}
		n := len(pts)
		if n != q*q+q+1 {
			t.Fatalf("q = %d: %d points", q, n)
		}
		w := newMatrix(2 * n)
		for i, a := range pts {
			for j, b := range pts {
				if (a[0]*b[0]+a[1]*b[1]+a[2]*b[2])%q == 0 {
					w[i][n+j], w[n+j][i] = 1, 1
				}
			}
		}
		near(t, "plane", Lambda1(w), 1-math.Sqrt(float64(q))/float64(q+1), 1e-10)
	}
}

func TestGaps(t *testing.T) {
	for _, n := range []int{5, 6, 12, 30} {
		near(t, "cycle", Gap(Cycle(n), 1e-15), 1-math.Cos(2*math.Pi/float64(n)), 1e-10)
	}
	for _, c := range []struct {
		p, order int
		gap      float64
	}{{2, 168, 0.264}, {3, 5616, 0.226}} {
		g := SL3(c.p)
		if len(g) != c.order {
			t.Errorf("SL(3, Z/%d) has %d elements", c.p, len(g))
		}
		near(t, "SL3", Gap(g, 1e-10), c.gap, 5e-4)
	}
}

func TestCertificate(t *testing.T) {
	g := Metacyclic()
	lap := g.Laplacian()
	values, _ := Eigen(g.Matrix(lap))
	best := values[1]
	near(t, "least eigenvalue", values[0], 0, 1e-10)
	near(t, "best eps", best, 1.83575, 5e-6)

	eps := new(big.Rat).SetFrac64(int64(best*1000), 1000)
	q := g.SquareRoot(Combine(g.Product(lap, lap), new(big.Rat).Neg(eps), lap))
	for _, x := range []struct {
		d    int64
		want float64
	}{{100, 0.0864}, {1000, 1.6859}, {1000000, 1.8348}} {
		r, e := g.Certificate(eps, q, x.d)
		f, _ := e.Float64()
		near(t, "certified number", f, x.want, 5e-5)
		sum := new(big.Rat)
		for x := range r {
			sum.Add(sum, r[x])
			if r[x].Cmp(r[g.Inv[x]]) != 0 {
				t.Error("the root is not symmetric")
			}
		}
		if sum.Sign() != 0 {
			t.Error("the sum of the coefficients is not 0")
		}
		if x.d != 1000 {
			continue
		}
		// An independent test: the exact matrix of D^2 - e D is semidefinite.
		c := Combine(g.Product(lap, lap), new(big.Rat).Neg(e), lap)
		m := make([][]*big.Rat, len(c))
		for i := range m {
			for j := range c {
				m[i] = append(m[i], c[g.Mul[i][g.Inv[j]]])
			}
		}
		if !Definite(m) {
			t.Error("the certificate is wrong")
		}
	}
}

// For the seven generators and lambda = 28/53 the quadratic form of the link
// graph is a sum of squares with rational coefficients.
func TestSevenSquares(t *testing.T) {
	w := LinkGraph(7, SevenGenerators())
	if !Definite(LinkForm(w, big.NewRat(28, 53))) {
		t.Error("28/53 is too large")
	}
	if Definite(LinkForm(w, big.NewRat(53, 100))) {
		t.Error("0.53 is not too large")
	}
}
