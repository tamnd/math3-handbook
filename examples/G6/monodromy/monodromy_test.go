package monodromy

import (
	"math"
	"math/cmplx"
	"testing"
)

// quintic is y^2 = x^5 - 1, the surface of genus 2 of Chapter 1.
func quintic(x complex128) []complex128 {
	return []complex128{1 - cmplx.Pow(x, 5), 0, 1}
}

// fermat is x^4 + y^4 = 1, a surface of genus 3.
func fermat(x complex128) []complex128 {
	return []complex128{cmplx.Pow(x, 4) - 1, 0, 0, 0, 1}
}

// local returns the local monodromies of F round the m-th roots of unity, in
// counterclockwise order, and the monodromy of the circle |x| = 2, all at the
// basepoint 0.
func local(t *testing.T, F Curve, m int) (sigmas [][]int, big []int, roots []complex128) {
	t.Helper()
	for k := 0; k < m; k++ {
		b := cmplx.Rect(1, 2*math.Pi*float64(k)/float64(m))
		s, r, err := Monodromy(F, Loop(0, b, 0.3, math.Pi+2*math.Pi*float64(k)/float64(m), 24))
		if err != nil {
			t.Fatalf("loop round %v: %v", b, err)
		}
		sigmas, roots = append(sigmas, s), r
	}
	big, _, err := Monodromy(F, Loop(0, 0, 2, -math.Pi/float64(m), 64))
	if err != nil {
		t.Fatalf("circle |x| = 2: %v", err)
	}
	return sigmas, big, roots
}

func identity(n int) []int {
	p := make([]int, n)
	for j := range p {
		p[j] = j
	}
	return p
}

func equal(p, q []int) bool {
	for j := range p {
		if p[j] != q[j] {
			return false
		}
	}
	return len(p) == len(q)
}

// inverse returns the inverse permutation, the monodromy of the reversed loop.
func inverse(p []int) []int {
	q := make([]int, len(p))
	for j, v := range p {
		q[v] = j
	}
	return q
}

// product checks that the loops round the finite branch points, in order,
// give the big circle, and returns the local monodromy at infinity, the
// inverse of the big circle.
func product(t *testing.T, sigmas [][]int, big []int) []int {
	t.Helper()
	p := identity(len(big))
	for _, s := range sigmas {
		p = Then(p, s)
	}
	if !equal(p, big) {
		t.Errorf("product of local monodromies %v, circle %v", p, big)
	}
	return inverse(big)
}

func TestQuintic(t *testing.T) {
	sigmas, big, _ := local(t, quintic, 5)
	for k, s := range sigmas {
		if !equal(s, []int{1, 0}) {
			t.Errorf("round the %d-th fifth root of unity: %v, want (1 2)", k, s)
		}
	}
	all := append(sigmas, product(t, sigmas, big))
	if g, err := Genus(2, 0, all); err != nil || g != 2 {
		t.Errorf("Genus = %d, %v; want 2", g, err)
	}
}

func TestFermat(t *testing.T) {
	sigmas, big, roots := local(t, fermat, 4)
	// Round each root of x^4 = 1 the branch y = (1 - x^4)^(1/4) gains the
	// factor i, so the root y goes to the root nearest i y.
	shift := make([]int, 4)
	for j, y := range roots {
		for k, z := range roots {
			if cmplx.Abs(z-1i*y) < 1e-6 {
				shift[j] = k
			}
		}
	}
	for k, s := range sigmas {
		if !equal(s, shift) {
			t.Errorf("round i^%d: %v, want the 4-cycle %v", k, s, shift)
		}
	}
	inf := product(t, sigmas, big)
	if !equal(inf, identity(4)) {
		t.Errorf("at infinity: %v, want the identity", inf)
	}
	if g, err := Genus(4, 0, append(sigmas, inf)); err != nil || g != 3 {
		t.Errorf("Genus = %d, %v; want 3", g, err)
	}
}

func TestBranchValueOnLoop(t *testing.T) {
	// The circle |x - 1| = 1 passes through the branch value 0 of y^2 = x.
	sq := func(x complex128) []complex128 { return []complex128{-x, 0, 1} }
	if _, _, err := Monodromy(sq, Loop(1, 1, 1, math.Pi/2, 32)); err == nil {
		t.Errorf("Monodromy: no error for a loop through a branch value")
	}
}

func TestGenus(t *testing.T) {
	for _, c := range []struct {
		name   string
		n, h   int
		sigmas [][]int
		want   int
	}{
		{"z^3", 3, 0, [][]int{{1, 2, 0}, {2, 0, 1}}, 0},
		{"wp", 2, 0, [][]int{{1, 0}, {1, 0}, {1, 0}, {1, 0}}, 1},
		{"S_3 torus", 3, 0, [][]int{{1, 0, 2}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}}, 1},
		{"double cover of a torus", 2, 1, [][]int{{1, 0}, {1, 0}}, 2},
		{"unbranched", 5, 2, nil, 6},
	} {
		if g, err := Genus(c.n, c.h, c.sigmas); err != nil || g != c.want {
			t.Errorf("%s: Genus = %d, %v; want %d", c.name, g, err, c.want)
		}
	}
	for _, c := range []struct {
		name   string
		n      int
		sigmas [][]int
	}{
		{"odd R", 2, [][]int{{1, 0}}},
		{"not a permutation", 2, [][]int{{0, 0}}},
		{"wrong size", 2, [][]int{{0, 1, 2}}},
	} {
		if _, err := Genus(c.n, 0, c.sigmas); err == nil {
			t.Errorf("%s: no error", c.name)
		}
	}
}

// psl27 returns the 168 elements of PSL(2, 7), each 2 x 2 matrix of
// determinant 1 modulo 7 taken up to sign, and the index of each.
func psl27() ([][4]int, map[[4]int]int) {
	var els [][4]int
	index := map[[4]int]int{}
	for a := 0; a < 7; a++ {
		for b := 0; b < 7; b++ {
			for c := 0; c < 7; c++ {
				for d := 0; d < 7; d++ {
					if (a*d-b*c)%7 != 1 && (a*d-b*c)%7 != -6 {
						continue
					}
					m := norm([4]int{a, b, c, d})
					if _, ok := index[m]; !ok {
						index[m] = len(els)
						els = append(els, m)
					}
				}
			}
		}
	}
	return els, index
}

// norm picks the representative of {m, -m} with the smaller first nonzero
// entry.
func norm(m [4]int) [4]int {
	var neg [4]int
	for i, v := range m {
		m[i] = ((v % 7) + 7) % 7
		neg[i] = (7 - m[i]) % 7
	}
	for i := range m {
		if m[i] != neg[i] {
			if m[i] < neg[i] {
				return m
			}
			return neg
		}
	}
	return m
}

func mul7(x, y [4]int) [4]int {
	return norm([4]int{
		x[0]*y[0] + x[1]*y[2], x[0]*y[1] + x[1]*y[3],
		x[2]*y[0] + x[3]*y[2], x[2]*y[1] + x[3]*y[3],
	})
}

// TestHurwitz168 builds the regular covering of P^1 by the group PSL(2, 7)
// with generators a, b, c of orders 2, 3, 7 and abc = 1, acting on itself by
// right multiplication, and finds genus 3, the Klein quartic.
func TestHurwitz168(t *testing.T) {
	els, index := psl27()
	if len(els) != 168 {
		t.Fatalf("|PSL(2, 7)| = %d, want 168", len(els))
	}
	a := norm([4]int{0, -1, 1, 0})
	b := norm([4]int{0, -1, 1, 1})
	ab := mul7(a, b)
	if ab != norm([4]int{1, 1, 0, 1}) {
		t.Errorf("ab = %v, want the class of [[1, 1], [0, 1]]", ab)
	}
	c := norm([4]int{ab[3], -ab[1], -ab[2], ab[0]}) // (ab)^{-1}
	right := func(g [4]int) []int {
		p := make([]int, len(els))
		for i, x := range els {
			p[i] = index[mul7(x, g)]
		}
		return p
	}
	sa, sb, sc := right(a), right(b), right(c)
	for _, x := range []struct {
		name  string
		s     []int
		order int
	}{{"a", sa, 2}, {"b", sb, 3}, {"c", sc, 7}} {
		n, err := Cycles(x.s)
		if err != nil || n != 168/x.order {
			t.Errorf("%s: %d cycles, %v; want %d", x.name, n, err, 168/x.order)
		}
	}
	if !equal(Then(Then(sa, sb), sc), identity(168)) {
		t.Errorf("abc is not 1")
	}
	// Transitive: the orbit of the identity under a and b is the group.
	seen := map[int]bool{index[norm([4]int{1, 0, 0, 1})]: true}
	queue := []int{index[norm([4]int{1, 0, 0, 1})]}
	for len(queue) > 0 {
		i := queue[0]
		queue = queue[1:]
		for _, s := range [][]int{sa, sb} {
			if !seen[s[i]] {
				seen[s[i]] = true
				queue = append(queue, s[i])
			}
		}
	}
	if len(seen) != 168 {
		t.Errorf("orbit of size %d, want 168", len(seen))
	}
	if g, err := Genus(168, 0, [][]int{sa, sb, sc}); err != nil || g != 3 {
		t.Errorf("Genus = %d, %v; want 3", g, err)
	}
}
