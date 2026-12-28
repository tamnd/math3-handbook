package classical

import (
	"fmt"
	"math/bits"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A15/linear"
	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func field(q int) *linear.Field {
	switch q {
	case 4, 8, 16:
		return linear.NewField(2, bits.Len(uint(q))-1)
	case 9, 25, 49:
		p := map[int]int{9: 3, 25: 5, 49: 7}[q]
		return linear.NewField(p, 2)
	case 27:
		return linear.NewField(3, 3)
	}
	return linear.NewField(q, 1)
}

// A named form has a sign, which is 0 if the kind of form needs none.
type named struct {
	*Form
	sign int
}

func (f named) String() string {
	return fmt.Sprintf("kind %d, n = %d, field with %d elements, sign %d", f.Kind, f.N, f.Field.Q, f.sign)
}

// standard lists the standard forms with at most limit vectors.
func standard(limit int) (forms []named) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9, 16, 25, 27} {
		k := field(q)
		for n := 1; power(q, n) <= limit; n++ {
			if n%2 == 1 {
				for c := 1; c < q; c++ {
					forms = append(forms, named{Orthogonal(k, n, 0, c), 0})
				}
			} else {
				forms = append(forms, named{Symplectic(k, n/2), 0}, named{Orthogonal(k, n, 1, 0), 1}, named{Orthogonal(k, n, -1, 0), -1})
			}
			if q == 4 || q == 9 || q == 16 || q == 25 {
				forms = append(forms, named{Unitary(k, n), 0})
			}
		}
	}
	return forms
}

// The formulas of lem:liet-isotropic-count agree with complete counts for all
// standard forms with at most 3^6 vectors.
func TestZeros(t *testing.T) {
	forms := standard(729)
	for _, f := range forms {
		if got, want := len(f.Isotropic()), f.Zeros(f.sign); got != want {
			t.Errorf("%v: %d isotropic vectors, formula %d", f, got, want)
		}
	}
	t.Log(len(forms), "forms")
}

// Every nondegenerate quadratic form on F_3^2, F_3^4, F_5^2, F_7^2 has as many
// zeros as prop:liet-type predicts from its determinant.
func TestType(t *testing.T) {
	for _, c := range []struct{ q, n int }{{3, 2}, {3, 4}, {5, 2}, {7, 2}, {9, 2}} {
		k := field(c.q)
		total := power(c.q, c.n*(c.n+1)/2)
		seen := map[int]int{}
		for code := range total {
			f := &Form{Field: k, Kind: Quadratic, N: c.n, Gram: linear.Diag(make([]int, c.n)...), Diag: make([]int, c.n)}
			for i := range c.n {
				f.Diag[i], code = code%c.q, code/c.q
				f.Gram[i][i] = k.Add[f.Diag[i]][f.Diag[i]]
				for j := range i {
					f.Gram[i][j], f.Gram[j][i], code = code%c.q, code%c.q, code/c.q
				}
			}
			d := k.Det(f.Gram)
			if d == 0 {
				continue
			}
			if c.n%4 == 2 {
				d = k.Neg(d)
			}
			sign := -1
			if k.IsSquare(d) {
				sign = 1
			}
			seen[sign]++
			if got := len(f.Isotropic()); got != f.Zeros(sign) {
				t.Fatalf("q = %d, %v %v: %d isotropic vectors, sign %d", c.q, f.Diag, f.Gram, got, sign)
			}
		}
		t.Log(c, seen)
	}
}

// The matrices of alg:liet-isometry are isometries, and for small groups they
// are all isometries with the same frequency.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(15, 9))
	for _, f := range standard(729) {
		for range 5 {
			if g := f.Random(r); !f.Keeps(g) {
				t.Fatalf("%v: %v is not an isometry", f, g)
			}
		}
		if order := f.Order(f.sign); order.IsInt64() && order.Int64() <= 200 {
			n, seen := int(order.Int64()), map[string]int{}
			for range 60 * n {
				seen[f.Random(r).Key()]++
			}
			lo, hi := 1<<30, 0
			for _, c := range seen {
				lo, hi = min(lo, c), max(hi, c)
			}
			if len(seen) != n || lo < 20 || hi > 110 {
				t.Errorf("%v: %d isometries, order %d, frequencies from %d to %d", f, len(seen), n, lo, hi)
			}
		}
	}
}

func generated(f *Form) int64 {
	order, _ := f.Orders(f.Generators()...)
	return order.Int64()
}

// The transvections generate the groups Sp and SU, and the reflections generate
// the orthogonal groups, up to SU_3(2) and O_4^+(2).
func TestGenerators(t *testing.T) {
	for _, c := range []struct{ q, m int }{{2, 1}, {3, 1}, {4, 1}, {5, 1}, {2, 2}, {3, 2}, {4, 2}, {2, 3}, {3, 3}} {
		f := Symplectic(field(c.q), c.m)
		if got, want := generated(f), f.Order(0).Int64(); got != want {
			t.Errorf("Sp_%d(%d): %d, want %d", 2*c.m, c.q, got, want)
		}
	}
	for _, c := range []struct {
		q, n int
		want int64
	}{{2, 2, 6}, {3, 2, 24}, {4, 2, 60}, {5, 2, 120}, {2, 3, 54}, {3, 3, 6048}, {4, 3, 62400}, {2, 4, 25920}, {2, 5, 13685760}} {
		f := Unitary(field(c.q*c.q), c.n)
		su := f.Order(0).Int64() / int64(c.q+1)
		if got := generated(f); got != c.want || (got == su) == (c.n == 3 && c.q == 2) {
			t.Errorf("SU_%d(%d): generated %d, want %d, order %d", c.n, c.q, got, c.want, su)
		}
	}
	for _, f := range standard(260) {
		if f.Kind != Quadratic || f.N < 2 || f.N%2 == 1 && f.Field.P == 2 {
			continue
		}
		got, want := generated(f.Form), f.Order(f.sign).Int64()
		if f.Field.Q == 2 && f.N == 4 && f.sign == 1 {
			if got != 36 || want != 72 {
				t.Errorf("O_4^+(2): %d of %d", got, want)
			}
		} else if got != want {
			t.Errorf("%v: generated %d, order %d", f, got, want)
		}
	}
}

// The numbers of the text.
func TestOrders(t *testing.T) {
	for _, c := range []struct {
		f    *Form
		sign int
		want string
	}{
		{Symplectic(field(2), 2), 0, "720"},
		{Symplectic(field(3), 2), 0, "51840"},
		{Symplectic(field(2), 3), 0, "1451520"},
		{Unitary(field(4), 3), 0, "648"},
		{Unitary(field(9), 3), 0, "24192"},
		{Unitary(field(4), 4), 0, "77760"},
		{Orthogonal(field(2), 4, 1, 0), 1, "72"},
		{Orthogonal(field(2), 4, -1, 0), -1, "120"},
		{Orthogonal(field(2), 6, 1, 0), 1, "40320"},
		{Orthogonal(field(3), 3, 0, 1), 0, "48"},
	} {
		if got := c.f.Order(c.sign).String(); got != c.want {
			t.Errorf("got %s, want %s", got, c.want)
		}
	}
}

// The permutations of eight letters give the group O_6^+(2).
func TestEvenSets(t *testing.T) {
	s := EvenSets{8}
	f := s.Form()
	size := map[int]int{}
	for _, y := range s.Classes() {
		v := s.Coordinates(y)
		value := f.Value(v)
		if value != bits.OnesCount(uint(y))/2%2 {
			t.Fatalf("Q(%b) = %d", y, value)
		}
		size[value]++
		for _, z := range s.Classes() {
			if f.B(v, s.Coordinates(z)) != bits.OnesCount(uint(y&z))%2 {
				t.Fatalf("B(%b, %b)", y, z)
			}
		}
	}
	if size[0] != 36 || size[1] != 28 {
		t.Errorf("values %v", size)
	}
	var gens []linear.Mat
	for i := range 7 {
		p := perm.Identity(8)
		p[i], p[i+1] = i+1, i
		m := s.Matrix(p)
		if !f.Keeps(m) || m.Key() != f.Reflection(s.Basis2(i)).Key() {
			t.Errorf("the transposition (%d %d) is not a reflection", i, i+1)
		}
		gens = append(gens, m)
	}
	if order, _ := f.Orders(gens...); order.Int64() != 40320 {
		t.Errorf("the image of S_8 has order %v", order)
	}
}

// Basis2 returns the coordinates of the pair {i, i+1}.
func (s EvenSets) Basis2(i int) []int { return s.Coordinates(s.Class(3 << i)) }

// Suborbits returns the orbit lengths of the stabilizer of an isotropic point
// on the isotropic points, for the group that the matrices generate.
func suborbits(f *Form, gens []linear.Mat) (lengths []int) {
	points, at := [][]int{}, map[string]int{}
	for _, v := range f.Points(f.N) {
		if f.Value(v) == 0 {
			at[fmt.Sprint(v)] = len(points)
			points = append(points, v)
		}
	}
	var perms []perm.Perm
	for _, g := range gens {
		p := make(perm.Perm, len(points))
		for i, v := range points {
			w := f.Apply(g, v)
			last := len(w) - 1
			for w[last] == 0 {
				last--
			}
			c := f.Inv(w[last])
			for k := range w {
				w[k] = f.Mul[c][w[k]]
			}
			p[i] = at[fmt.Sprint(w)]
		}
		perms = append(perms, p)
	}
	stabilizer := permgroup.New(len(points), perms).Stabilizer()
	seen := map[int]bool{}
	for x := range points {
		if !seen[x] {
			orbit := permgroup.Orbit(stabilizer, x)
			for _, y := range orbit {
				seen[y] = true
			}
			lengths = append(lengths, len(orbit))
		}
	}
	slices.Sort(lengths)
	return lengths
}

func TestSuborbits(t *testing.T) {
	r := rand.New(rand.NewPCG(9, 15))
	for _, f := range standard(1300) {
		if len(f.Isotropic()) == 0 || f.N < 2 {
			continue
		}
		var gens []linear.Mat
		for range 6 {
			gens = append(gens, f.Random(r))
		}
		t.Log(f, suborbits(f.Form, gens))
	}
}
