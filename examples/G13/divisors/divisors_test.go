package divisors

import (
	"math/rand/v2"
	"reflect"
	"testing"
)

// linear returns ax + by + c.
func linear(a, b, c int) Poly {
	return Poly{}.Add(Poly{{1, 0}: a}, 1<<20).Add(Poly{{0, 1}: b}, 1<<20).Add(Poly{{0, 0}: c}, 1<<20)
}

func TestOrder(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		// (x^2 - y^2)/1 along x = y: the order is 2 in characteristic 2, and 1 in the others.
		f := Poly{{2, 0}: 1, {0, 2}: p - 1}
		want := 1
		if p == 2 {
			want = 2
		}
		if got := Order(f, 1, p-1, 0, p); got != want {
			t.Errorf("p = %d: order %d along x = y, want %d", p, got, want)
		}
		// xy - 1 does not vanish along a line, and (x + y)^3 vanishes to the order 3 along x + y = 0.
		cube := linear(1, 1, 0).Mul(linear(1, 1, 0), p).Mul(linear(1, 1, 0), p)
		if a, b := Order(Poly{{1, 1}: 1, {}: p - 1}, 1, 1, 0, p), Order(cube, 1, 1, 0, p); a != 0 || b != 3 {
			t.Errorf("p = %d: orders %d and %d", p, a, b)
		}
	}
}

// A quotient of products of lines has the order deg g - deg f along the line at infinity, and the sum of all orders is 0.
func TestDegreeZero(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 9))
	for _, p := range []int{2, 3, 5} {
		var lines [][3]int
		for c := range p {
			lines = append(lines, [3]int{0, 1, c})
			for b := range p {
				lines = append(lines, [3]int{1, b, c})
			}
		}
		if len(lines) != p*p+p {
			t.Fatalf("p = %d: %d lines", p, len(lines))
		}
		for range 20 {
			f, g, want := Poly{{}: 1}, Poly{{}: 1}, map[[3]int]int{}
			for i := range 7 {
				l := lines[r.IntN(len(lines))]
				if i < 4 {
					f = f.Mul(linear(l[0], l[1], l[2]), p)
					want[l]++
				} else {
					g = g.Mul(linear(l[0], l[1], l[2]), p)
					want[l]--
				}
			}
			sum := g.Degree() - f.Degree()
			for _, l := range lines {
				n := Order(f, l[0], l[1], l[2], p) - Order(g, l[0], l[1], l[2], p)
				if n != want[l] {
					t.Errorf("p = %d: order %d along %v, want %d", p, n, l, want[l])
				}
				sum += n
			}
			if sum != 0 {
				t.Errorf("p = %d: degree %d", p, sum)
			}
		}
	}
}

func random(r *rand.Rand, n, p int) []int {
	f := make([]int, n)
	for i := range f {
		f[i] = r.IntN(p)
	}
	for len(f) > 0 && f[len(f)-1] == 0 {
		f = f[:len(f)-1]
	}
	return f
}

// The exercise on the projective line: 1000 random functions f/g with f and g of degree less than 9.
func TestLine(t *testing.T) {
	r := rand.New(rand.NewPCG(2, 9))
	for _, p := range []int{2, 3, 5} {
		zeros, naive, polys := 0, 0, 0
		for range 1000 {
			f, g := random(r, 9, p), random(r, 9, p)
			if len(f) == 0 || len(g) == 0 {
				continue
			}
			div := map[string]int{}
			for h, n := range Zeros(f, p) {
				div[h] += n
				if len(h) == 2 {
					zeros++
				}
			}
			polys++
			for h, n := range Zeros(g, p) {
				div[h] -= n
			}
			degree := len(g) - len(f) // the order at infinity
			sum := degree
			for h, n := range div {
				degree += n * (len(h) - 1)
				sum += n
			}
			if degree != 0 {
				t.Errorf("p = %d: degree %d for %v / %v", p, degree, f, g)
			}
			if sum != 0 {
				naive++
			}
		}
		t.Logf("p = %d: %d functions, %.3f different zeros in F_p on average, sum of orders not 0: %d", p, polys, float64(zeros)/float64(polys), naive)
	}
}

func TestClassGroup(t *testing.T) {
	for n := 1; n <= 12; n++ {
		// uv = w^n: div u = nL, div v = nM and div w = L + M.
		free, d := ClassGroup(2, [][]int{{n, 0}, {0, n}, {1, 1}})
		var want []int
		if n > 1 {
			want = []int{n}
		}
		if free != 0 || !reflect.DeepEqual(d, want) {
			t.Errorf("n = %d: Z^%d + %v", n, free, d)
		}
	}
	// The projective cone uv = w^2 with the divisors L, M, H of u/z and w/z.
	if free, d := ClassGroup(3, [][]int{{2, 0, -1}, {1, 1, -1}}); free != 1 || d != nil {
		t.Errorf("projective cone: Z^%d + %v", free, d)
	}
	if free, d := ClassGroup(2, [][]int{{4, 0}, {0, 6}}); free != 0 || !reflect.DeepEqual(d, []int{2, 12}) {
		t.Errorf("Z/4 + Z/6: Z^%d + %v", free, d)
	}
	if free, d := ClassGroup(3, nil); free != 3 || d != nil {
		t.Errorf("no relations: Z^%d + %v", free, d)
	}
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return abs(a)
}

// For random 3 by 3 matrices the products of the d_i are the greatest common divisors of the minors.
func TestMinors(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 9))
	for range 2000 {
		a := make([][]int, 3)
		for i := range a {
			a[i] = []int{r.IntN(13) - 6, r.IntN(13) - 6, r.IntN(13) - 6}
		}
		one, two, det := 0, 0, 0
		for i := range 3 {
			for j := range 3 {
				one = gcd(one, a[i][j])
				i1, i2, j1, j2 := (i+1)%3, (i+2)%3, (j+1)%3, (j+2)%3
				m := a[i1][j1]*a[i2][j2] - a[i1][j2]*a[i2][j1]
				two = gcd(two, m)
				if i == 0 {
					det += a[0][j] * m
				}
			}
		}
		if det == 0 {
			continue
		}
		var want []int
		for _, d := range []int{one, two / one, abs(det) / two} {
			if d > 1 {
				want = append(want, d)
			}
		}
		if free, d := ClassGroup(3, a); free != 0 || !reflect.DeepEqual(d, want) {
			t.Errorf("Z^%d + %v, want %v", free, d, want)
		}
	}
}
