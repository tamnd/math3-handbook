package trees

import (
	"math/rand/v2"
	"slices"
	"testing"
)

// TestBritton has the words of Section 6.3 in BS(2, 3).
func TestBritton(t *testing.T) {
	g := BS{2, 3}
	w := Parse("taTatATA")
	if r := g.Reduce(w); !slices.Equal(r.T, w.T) || !slices.Equal(r.A, w.A) {
		t.Errorf("the word has a pinch: %v", r)
	}
	if !g.IsOne(Parse("taaTaatAATAA")) {
		t.Error("the image under a -> a^2 is not 1")
	}
	for word, one := range map[string]bool{"taaTAAA": true, "TaatA": false, "TaaatAA": true, "": true, "a": false, "tT": true} {
		if g.IsOne(Parse(word)) != one {
			t.Errorf("%q: got %v", word, !one)
		}
	}
}

// inverse returns the inverse word.
func inverse(w Word) Word {
	v := Word{slices.Clone(w.A), slices.Clone(w.T)}
	slices.Reverse(v.A)
	slices.Reverse(v.T)
	for i := range v.A {
		v.A[i] = -v.A[i]
	}
	for i := range v.T {
		v.T[i] = -v.T[i]
	}
	return v
}

// join returns the product of two words.
func join(v, w Word) Word {
	a := slices.Clone(v.A)
	a[len(a)-1] += w.A[0]
	return Word{append(a, w.A[1:]...), append(slices.Clone(v.T), w.T...)}
}

// TestReduce reduces random words with their inverses, and compares BS(1, 2) with the maps x -> 2^k x + b.
func TestReduce(t *testing.T) {
	r := rand.New(rand.NewPCG(6, 17))
	random := func(n int) Word {
		w := make([]byte, n)
		for i := range w {
			w[i] = "aAtT"[r.IntN(4)]
		}
		return Parse(string(w))
	}
	for _, g := range []BS{{1, 2}, {2, 3}, {2, -4}, {-3, 3}} {
		for range 500 {
			v, w := random(12), random(12)
			if !g.IsOne(join(v, inverse(v))) {
				t.Fatalf("%v: %v times its inverse is not 1", g, v)
			}
			if got := g.Reduce(join(join(v, w), inverse(w))); len(got.T) != len(g.Reduce(v).T) {
				t.Fatalf("%v: two reduced words of one element have different lengths", g)
			}
		}
	}
	// t a t^-1 = a^2 holds for a: x -> x + 1 and t: x -> 2x. With the scale 2^20 all numbers are integers.
	ones := 0
	for range 5000 {
		w := random(10)
		slope, shift := 1<<20, w.A[0]<<20
		for i, e := range w.T {
			if e == 1 {
				slope *= 2
			} else {
				slope /= 2
			}
			shift += w.A[i+1] * slope
		}
		one := slope == 1<<20 && shift == 0
		if one {
			ones++
		}
		if (BS{1, 2}).IsOne(w) != one {
			t.Fatalf("BS(1, 2): wrong answer for %v", w)
		}
	}
	if ones == 0 {
		t.Error("no random word was 1")
	}
}

// valid tells whether the letters of w alternate.
func valid(w Normal) bool {
	for i := 1; i < len(w.Letters); i++ {
		if (w.Letters[i] == 0) == (w.Letters[i-1] == 0) {
			return false
		}
	}
	return w.Sign == 1 || w.Sign == -1
}

// TestFactor writes 200 random matrices as words and multiplies the words again.
func TestFactor(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	id := Matrix{1, 0, 0, 1}
	for range 200 {
		m := id
		w := Normal{Sign: 1}
		for range 1 + r.IntN(20) {
			if r.IntN(3) == 0 {
				m = m.Mul(S)
				w.times(0)
				continue
			}
			k := 1 + r.IntN(5)
			for range k {
				m = m.Mul(U)
			}
			w.times(k)
		}
		f := Factor(m)
		if f.Matrix() != m || !valid(f) || !valid(w) {
			t.Fatalf("%v: got %v", m, f)
		}
		if f.Sign != w.Sign || !slices.Equal(f.Letters, w.Letters) {
			t.Fatalf("%v has the normal forms %v and %v", m, f, w)
		}
	}
	for m, want := range map[Matrix]string{
		{7, 5, 4, 3}:   "-S U S U^2 S U S U S U^2",
		{1, 2, 0, 1}:   "S U S U",
		{-1, 0, 0, -1}: "-I",
		id:             "I",
	} {
		if got := Factor(m).String(); got != want {
			t.Errorf("%v: got %q, want %q", m, got, want)
		}
	}
}

// random returns a random matrix of determinant 1 whose first column has coprime entries from 1 to n.
func random(r *rand.Rand, n int) Matrix {
	for {
		a, c := 1+r.IntN(n), 1+r.IntN(n)
		// Extended Euclid: a x + c y = g.
		g, h, x, u := a, c, 1, 0
		for h != 0 {
			q := g / h
			g, h, x, u = h, g-q*h, u, x-q*u
		}
		if g == 1 {
			return Matrix{a, (a*x - 1) / c, c, x}
		}
	}
}

// TestLengths has the numbers of the solution of exr:bsth-random-matrices.
func TestLengths(t *testing.T) {
	r := rand.New(rand.NewPCG(6, 200))
	var lengths []int
	for range 200 {
		m := random(r, 1_000_000)
		if m.A*m.D-m.B*m.C != 1 {
			t.Fatalf("%v has not determinant 1", m)
		}
		w := Factor(m)
		if w.Matrix() != m {
			t.Fatalf("%v is not the product of %v", m, w)
		}
		lengths = append(lengths, len(w.Letters))
	}
	slices.Sort(lengths)
	if got, want := []int{lengths[0], lengths[100], lengths[199]}, []int{64, 114, 2131}; !slices.Equal(got, want) {
		t.Errorf("shortest, middle and longest word: got %v, want %v", got, want)
	}
}
