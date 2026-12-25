package chcx

import (
	"math/rand"
	"reflect"
	"testing"
)

func cx(low int, dims []int, d ...Matrix) Complex { return Complex{low, dims, d} }

func check(t *testing.T, name string, c Complex, want map[int]Group) {
	t.Helper()
	got, err := Cohomology(c)
	if err != nil {
		t.Fatalf("%s: %v", name, err)
	}
	for i, g := range got {
		if g.Rank != want[i].Rank || !reflect.DeepEqual(g.Torsion, want[i].Torsion) {
			t.Errorf("%s: H^%d = %v, want %v", name, i, g, want[i])
		}
	}
}

// mulBy is the complex Z -> Z, multiplication by m, in the degrees 0 and 1.
func mulBy(m int64) Complex { return cx(0, []int{1, 1}, Matrix{{m}}) }

func TestExamples(t *testing.T) {
	check(t, "ex:chcx-small", cx(0, []int{1, 2, 1}, Matrix{{2}, {2}}, Matrix{{3, -3}}),
		map[int]Group{1: {0, []int64{2}}, 2: {0, []int64{3}}})
	check(t, "exr:chcx-small", cx(0, []int{1, 2, 1}, Matrix{{2}, {0}}, Matrix{{0, 3}}),
		map[int]Group{1: {0, []int64{2}}, 2: {0, []int64{3}}})
	// The triangle: the face, the edges 01, 02, 12 and the vertices.
	check(t, "triangle", cx(-2, []int{1, 3, 3}, Matrix{{1}, {-1}, {1}},
		Matrix{{-1, -1, 0}, {1, 0, -1}, {0, 1, 1}}), map[int]Group{0: {1, nil}})
	// ex:chcx-hom-small
	h := Hom(mulBy(2), mulBy(2))
	if h.Low != -1 || !reflect.DeepEqual(h.Dims, []int{1, 2, 1}) {
		t.Fatalf("Hom has the terms %v from degree %d", h.Dims, h.Low)
	}
	check(t, "Hom", h, map[int]Group{0: {0, []int64{2}}, 1: {0, []int64{2}}})
}

func TestSquare(t *testing.T) {
	for m := int64(1); m <= 12; m++ {
		for n := int64(1); n <= 12; n++ {
			c := Double{Dims: map[[2]int]int{{0, 0}: 1, {1, 0}: 1, {0, 1}: 1, {1, 1}: 1},
				I:  map[[2]int]Matrix{{0, 0}: {{m}}, {0, 1}: {{m}}},
				II: map[[2]int]Matrix{{0, 0}: {{n}}, {1, 0}: {{n}}}}
			a, b := m, n
			for b != 0 {
				a, b = b, a%b
			}
			want := map[int]Group{}
			if a > 1 {
				want = map[int]Group{1: {0, []int64{a}}, 2: {0, []int64{a}}}
			}
			check(t, "square", Total(c), want)
		}
	}
}

func TestDerivative(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		for n := 1; n <= 20; n++ {
			r := RankMod(Derivative(n), int64(p))
			if h0, h1 := n+1-r, n-r; h0 != n/p+1 || h1 != n/p {
				t.Errorf("p = %d, n = %d: dimensions %d and %d", p, n, h0, h1)
			}
		}
	}
}

// random returns a complex with three terms. The second matrix is made of
// rows that are orthogonal to the first one.
func random(r *rand.Rand) Complex {
	e := func() int64 { return int64(r.Intn(7) - 3) }
	a, b, c := e(), e(), e()
	x, y := e(), e()
	// (a, b, c) is killed by (b, -a, 0) and (0, c, -b).
	return cx(r.Intn(5)-2, []int{1, 3, 2}, Matrix{{a}, {b}, {c}},
		Matrix{{x * b, -x * a, 0}, {y * b, x*c - y*a, -x * b}})
}

func TestSigns(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for k := 0; k < 1000; k++ {
		a, b := random(r), random(r)
		for name, c := range map[string]Complex{"a": a, "tensor": Tensor(a, b), "Hom": Hom(a, b)} {
			if err := c.Check(); err != nil {
				t.Fatalf("%s of %v and %v: %v", name, a, b, err)
			}
		}
		same(t, "Hom(a, b[1])", Hom(a, Shift(b, 1)), Shift(Hom(a, b), 1), func(int) int64 { return 1 })
		same(t, "a[1] x b", Tensor(Shift(a, 1), b), Shift(Tensor(a, b), 1), func(int) int64 { return 1 })
		same(t, "Hom(a[1], b)", Hom(Shift(a, 1), b), Shift(Hom(a, b), -1), sign)
	}
}

// same checks that f(n) times the identity in degree n is an isomorphism.
func same(t *testing.T, name string, a, b Complex, f func(int) int64) {
	t.Helper()
	if a.Low != b.Low || !reflect.DeepEqual(a.Dims, b.Dims) {
		t.Fatalf("%s: the terms differ", name)
	}
	for n := a.Low; n < a.High(); n++ {
		if !Equal(Scale(f(n+1), a.D(n)), Scale(f(n), b.D(n))) {
			t.Fatalf("%s: the differentials differ in degree %d", name, n)
		}
	}
}

// diagonal returns the matrix of the map A^p x B^q -> A^p x B^q in degree n
// that is s(p, q) on the block (p, q). The blocks are in the order of p.
func diagonal(a, b Complex, n int, s func(p, q int) int64) Matrix {
	var d []int64
	for p := a.Low; p <= a.High(); p++ {
		for k := 0; k < a.Dim(p)*b.Dim(n-p); k++ {
			d = append(d, s(p, n-p))
		}
	}
	m := Zero(len(d), len(d))
	for i, x := range d {
		m[i][i] = x
	}
	return m
}

func TestShiftSecondFactor(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for k := 0; k < 200; k++ {
		a, b := random(r), random(r)
		b1 := Shift(b, 1)
		x, y := Tensor(a, b1), Shift(Tensor(a, b), 1)
		s := func(p, _ int) int64 { return sign(p) }
		for n := x.Low; n < x.High(); n++ {
			l := Mul(diagonal(a, b1, n+1, s), x.D(n), x.Dim(n))
			m := Mul(y.D(n), diagonal(a, b1, n, s), x.Dim(n))
			if !Equal(l, m) {
				t.Fatalf("a x b[1]: the differentials differ in degree %d", n)
			}
		}
	}
}

func TestSwap(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for k := 0; k < 200; k++ {
		a, b := random(r), random(r)
		x, y := Tensor(a, b), Tensor(b, a)
		for n := x.Low; n < x.High(); n++ {
			l := Mul(swap(a, b, n+1), x.D(n), x.Dim(n))
			m := Mul(y.D(n), swap(a, b, n), x.Dim(n))
			if !Equal(l, m) {
				t.Fatalf("swap: the differentials differ in degree %d", n)
			}
		}
	}
}

// swap returns the matrix of a x b -> (-1)^{pq} b x a in degree n.
func swap(a, b Complex, n int) Matrix {
	from, to, size := map[int]int{}, map[int]int{}, 0
	for p := a.Low; p <= a.High(); p++ {
		from[p] = size
		size += a.Dim(p) * b.Dim(n-p)
	}
	at := 0
	for q := b.Low; q <= b.High(); q++ {
		to[n-q] = at
		at += b.Dim(q) * a.Dim(n-q)
	}
	m := Zero(size, size)
	for p := a.Low; p <= a.High(); p++ {
		for i := 0; i < a.Dim(p); i++ {
			for j := 0; j < b.Dim(n-p); j++ {
				m[to[p]+j*a.Dim(p)+i][from[p]+i*b.Dim(n-p)+j] = sign(p * (n - p))
			}
		}
	}
	return m
}
