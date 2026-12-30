package roots

import (
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A20/cartan"
	"github.com/tamnd/math3-handbook/examples/A20/kacmoody"
)

var (
	a1hat = cartan.Matrix{{2, -2}, {-2, 2}}
	a2hat = cartan.Matrix{{2, -1, -1}, {-1, 2, -1}, {-1, -1, 2}}
	c2hat = cartan.Matrix{{2, -1, 0}, {-2, 2, -2}, {0, -1, 2}}
	a2tw  = cartan.Matrix{{2, -4}, {-1, 2}}
	hyp3  = cartan.Matrix{{2, -3}, {-3, 2}}
)

func isRoot(list []Root, v Root) bool {
	for _, w := range list {
		if w.key() == v.key() {
			return true
		}
	}
	return false
}

// The real roots and the images of K together are the roots that the program of Chapter 2 finds, for ten matrices.
func TestAgainstChapter2(t *testing.T) {
	cases := []struct {
		a cartan.Matrix
		h int
	}{
		{cartan.Matrix{{2, -1}, {-1, 2}}, 12},
		{cartan.Matrix{{2, -2}, {-1, 2}}, 12},
		{cartan.Matrix{{2, -3}, {-1, 2}}, 12},
		{a1hat, 12},
		{a2tw, 12},
		{hyp3, 12},
		{cartan.Matrix{{2, -1}, {-5, 2}}, 12},
		{a2hat, 9},
		{c2hat, 9},
		{cartan.Matrix{{2, -2, 0}, {-2, 2, -1}, {0, -1, 2}}, 8},
	}
	for _, c := range cases {
		alg := kacmoody.New(c.a, c.h)
		re, im := RealRoots(c.a, c.h), ImaginaryRoots(c.a, c.h)
		for _, v := range vectors(len(c.a), c.h) {
			want := alg.Dim(v...) > 0
			got := isRoot(re, v) || isRoot(im, v)
			if got != want {
				t.Errorf("%v, degree %v: Weyl group says %v, Chapter 2 says %v", c.a, v, got, want)
			}
			if isRoot(re, v) && alg.Dim(v...) != 1 {
				t.Errorf("%v: real root %v has multiplicity %d", c.a, v, alg.Dim(v...))
			}
		}
	}
}

// The length of w is the number of positive real roots that w makes negative, for all words of length at most 8.
func TestLengthInversions(t *testing.T) {
	cases := []struct {
		a cartan.Matrix
		h int
	}{
		{cartan.Matrix{{2, -3}, {-1, 2}}, 10}, {a1hat, 40}, {a2tw, 60}, {hyp3, 2000}, {a2hat, 40}, {c2hat, 60},
	}
	for _, c := range cases {
		elems, lengths := Ball(c.a, 8)
		for k, w := range elems {
			if got := Inversions(c.a, w, c.h); got != lengths[k] {
				t.Errorf("%v: an element of length %d has %d inversions", c.a, lengths[k], got)
			}
		}
	}
}

// region a2lengths
// The affine Weyl group of A_2 has 1, 3, 6, 9, ..., 21 elements of the lengths 0, 1, ..., 7.
func TestA2Lengths(t *testing.T) {
	_, lengths := Ball(a2hat, 7)
	count := make([]int, 8)
	for _, l := range lengths {
		count[l]++
	}
	for m := 0; m <= 7; m++ {
		want := 3 * m
		if m == 0 {
			want = 1
		}
		if count[m] != want {
			t.Errorf("length %d: %d elements, want %d", m, count[m], want)
		}
	}
}

// endregion a2lengths

// For (2, -3; -3, 2) the positive real roots are the pairs (F_2k, F_2k+2) and (F_2k+2, F_2k), and they are the
// positive solutions of x^2 - 3xy + y^2 = 1.
func TestFibonacci(t *testing.T) {
	fib := []int{0, 1}
	for len(fib) < 25 {
		fib = append(fib, fib[len(fib)-1]+fib[len(fib)-2])
	}
	// region fibonacci
	h := 3000
	re := RealRoots(hyp3, h)
	want := map[string]bool{}
	for k := 0; 2*k+2 < len(fib); k++ {
		x, y := fib[2*k], fib[2*k+2]
		if x+y <= h {
			want[Root{x, y}.key()] = true
			want[Root{y, x}.key()] = true
		}
	}
	if len(re) != len(want) {
		t.Errorf("%d real roots, want %d", len(re), len(want))
	}
	for _, v := range re {
		if !want[v.key()] || v[0]*v[0]-3*v[0]*v[1]+v[1]*v[1] != 1 {
			t.Errorf("unexpected real root %v", v)
		}
	}
	// endregion fibonacci
	for x := 0; x <= 60; x++ {
		for y := 0; x+y <= 60; y++ {
			if x+y > 0 && x*x-3*x*y+y*y == 1 && !want[Root{x, y}.key()] {
				t.Errorf("solution %v is missing", Root{x, y})
			}
		}
	}
	// The imaginary roots up to height 40 are the pairs with x^2 - 3xy + y^2 < 0.
	im := ImaginaryRoots(hyp3, 40)
	n := 0
	for x := 0; x <= 40; x++ {
		for y := 0; x+y <= 40; y++ {
			if x*x-3*x*y+y*y < 0 {
				n++
				if !isRoot(im, Root{x, y}) {
					t.Errorf("(%d, %d) should be imaginary", x, y)
				}
			}
		}
	}
	if n != len(im) {
		t.Errorf("%d imaginary roots, want %d", len(im), n)
	}
}

// For A_2^(2) the real roots of height at most 30 are the vectors x alpha_0 + y alpha_1 with x - 2y = +-1, or with
// x - 2y = +-2 and x divisible by 4. The imaginary roots are the multiples of delta = 2 alpha_0 + alpha_1.
func TestTwisted(t *testing.T) {
	re := RealRoots(a2tw, 30)
	n := 0
	for x := 0; x <= 30; x++ {
		for y := 0; x+y <= 30; y++ {
			d := x - 2*y
			short := d == 1 || d == -1
			long := (d == 2 || d == -2) && x%4 == 0
			if short || long {
				n++
				if !isRoot(re, Root{x, y}) {
					t.Errorf("(%d, %d) should be real", x, y)
				}
			}
		}
	}
	if n != len(re) {
		t.Errorf("%d real roots, want %d", len(re), n)
	}
	for _, v := range ImaginaryRoots(a2tw, 30) {
		if v[0] != 2*v[1] {
			t.Errorf("imaginary root %v is not a multiple of delta", v)
		}
	}
	if isRoot(re, Root{2, 2}) || isRoot(ImaginaryRoots(a2tw, 4), Root{2, 2}) {
		t.Errorf("alpha_1 + delta is a root")
	}
}

func randVec(r *rand.Rand, n int) Vec {
	v := make(Vec, n)
	for i := range v {
		v[i] = big.NewRat(int64(r.Intn(21)-10), int64(r.Intn(4)+1))
	}
	return v
}

func randWord(r *rand.Rand, l, length int) []int {
	w := make([]int, length)
	for i := range w {
		w[i] = 1 + r.Intn(l)
	}
	return w
}

func inverse(w []int) []int {
	out := make([]int, len(w))
	for i := range w {
		out[i] = w[len(w)-1-i]
	}
	return out
}

// For A_1^(1), A_2^(1) and C_2^(1): the product of conjugates of r_0 r_theta acts by the formula for t_beta, and the
// formula satisfies t_beta t_gamma = t_{beta + gamma} and w t_beta w^{-1} = t_{w(beta)}.
func TestTranslations(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for _, a := range []cartan.Matrix{a1hat, a2hat, c2hat} {
		af := NewAffine(a)
		l := len(a) - 1
		theta := af.FromRoot(af.Theta())
		rt := af.ThetaReflection()
		t0 := append([]int{0}, rt...) // the word r_0 r_theta
		for trial := 0; trial < 30; trial++ {
			// beta = sum of c_k u_k(theta), and the element prod u_k (r_0 r_theta)^{c_k} u_k^{-1} of W.
			// region translations
			var word []int
			beta := af.FromRoot(make(Root, len(a)))
			for k := 0; k < 3; k++ {
				u := randWord(r, l, r.Intn(5))
				c := r.Intn(5) - 2
				ut := af.ApplyWord(u, theta)
				for i := range beta {
					beta[i].Add(beta[i], new(big.Rat).Mul(big.NewRat(int64(c), 1), ut[i]))
				}
				word = append(word, u...)
				for m := 0; m < abs(c); m++ {
					if c > 0 {
						word = append(word, t0...)
					} else {
						word = append(word, inverse(t0)...)
					}
				}
				word = append(word, inverse(u)...)
			}
			x := randVec(r, len(a)+1)
			if !Equal(af.ApplyWord(word, x), af.Translate(beta, x)) {
				t.Errorf("%v: the word does not act as t_beta", a)
			}
			// endregion translations
			b, g := randVec(r, len(a)+1), randVec(r, len(a)+1)
			b[0].SetInt64(0)
			b[l+1].SetInt64(0)
			g[0].SetInt64(0)
			g[l+1].SetInt64(0)
			sum := make(Vec, len(b))
			for i := range sum {
				sum[i] = new(big.Rat).Add(b[i], g[i])
			}
			if !Equal(af.Translate(b, af.Translate(g, x)), af.Translate(sum, x)) {
				t.Errorf("%v: t_beta t_gamma differs from t_(beta+gamma)", a)
			}
			w := randWord(r, l, r.Intn(6))
			lhs := af.ApplyWord(w, af.Translate(b, af.ApplyWord(inverse(w), x)))
			if !Equal(lhs, af.Translate(af.ApplyWord(w, b), x)) {
				t.Errorf("%v: w t_beta w^-1 differs from t_w(beta)", a)
			}
		}
	}
}

func abs(c int) int {
	if c < 0 {
		return -c
	}
	return c
}

// The lattice M spanned by the images of theta under the finite Weyl group: for A_2 these images are all six roots,
// and for C_2 they are the four long roots, which span a sublattice of index 2 in the root lattice.
func TestLatticeM(t *testing.T) {
	for _, c := range []struct {
		a    cartan.Matrix
		size int
	}{{a2hat, 6}, {c2hat, 4}} {
		af := NewAffine(c.a)
		seen := map[string]Root{af.Theta().key(): af.Theta()}
		queue := []Root{af.Theta()}
		for len(queue) > 0 {
			v := queue[0]
			queue = queue[1:]
			for i := 1; i < len(c.a); i++ {
				w := Reflect(c.a, i, v)
				if _, ok := seen[w.key()]; !ok {
					seen[w.key()] = w
					queue = append(queue, w)
				}
			}
		}
		if len(seen) != c.size {
			t.Errorf("%v: %d images of theta, want %d", c.a, len(seen), c.size)
		}
		if c.size == 4 {
			// In C_2 every image has an even coefficient of alpha_1.
			for _, v := range seen {
				if v[1]%2 != 0 {
					t.Errorf("C_2: image %v has an odd coefficient of alpha_1", v)
				}
			}
		}
	}
}
