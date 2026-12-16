package monomial

import (
	"math/rand"
	"slices"
	"testing"
)

func mons(v ...[]int) []Monomial {
	out := make([]Monomial, len(v))
	for i, m := range v {
		out[i] = Monomial(m)
	}
	return out
}

// The minimal generators of (x^3, x^2y, y^4, xy^3) + (x^2y^2), from the
// exercise of the chapter: x^2y^2 is a multiple of x^2y.
func TestMinimalExample(t *testing.T) {
	gens := mons([]int{3, 0}, []int{2, 1}, []int{0, 4}, []int{1, 3}, []int{2, 2})
	got := MinimalGenerators(gens)
	want := mons([]int{0, 4}, []int{1, 3}, []int{2, 1}, []int{3, 0})
	if !slices.EqualFunc(got, want, func(a, b Monomial) bool { return slices.Equal(a, b) }) {
		t.Errorf("minimal generators %v, want %v", got, want)
	}
	// Under the staircase: y^0..y^3 with x^0, y^0..y^2 with x^1 and y^0 with
	// x^2, so 4 + 3 + 1 = 8 monomials.
	std, ok := StandardMonomials(gens, 2)
	if !ok || len(std) != 8 {
		t.Errorf("standard monomials %v, want 8 of them", std)
	}
}

func randomIdeal(r *rand.Rand, n, k, maxExp int) []Monomial {
	gens := make([]Monomial, k)
	for i := range gens {
		gens[i] = make(Monomial, n)
		for j := range gens[i] {
			gens[i][j] = r.Intn(maxExp + 1)
		}
	}
	for i := 0; i < n; i++ { // a pure power of each variable
		g := make(Monomial, n)
		g[i] = 1 + r.Intn(maxExp+2)
		gens = append(gens, g)
	}
	return gens
}

// The minimal generators generate the same ideal, no one of them divides
// another, and they come out the same from a shuffled and padded list.
func TestMinimalRandom(t *testing.T) {
	r := rand.New(rand.NewSource(11))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(3)
		gens := randomIdeal(r, n, r.Intn(6), 4)
		min := MinimalGenerators(gens)
		for i, a := range min {
			for j, b := range min {
				if i != j && Divides(a, b) {
					t.Fatalf("%v divides %v in %v", a, b, min)
				}
			}
		}
		box(n, 7, func(m Monomial) {
			if In(gens, m) != In(min, m) {
				t.Fatalf("%v: membership differs for %v and %v", m, gens, min)
			}
		})
		more := append(slices.Clone(gens), gens...)
		r.Shuffle(len(more), func(i, j int) { more[i], more[j] = more[j], more[i] })
		again := MinimalGenerators(more)
		if !slices.EqualFunc(min, again, func(a, b Monomial) bool { return slices.Equal(a, b) }) {
			t.Fatalf("%v and %v", min, again)
		}
	}
}

// box calls f on every monomial with all exponents below b.
func box(n, b int, f func(Monomial)) {
	m := make(Monomial, n)
	var walk func(i int)
	walk = func(i int) {
		if i == n {
			f(m)
			return
		}
		for e := 0; e < b; e++ {
			m[i] = e
			walk(i + 1)
		}
	}
	walk(0)
}

// The number of standard monomials agrees with a count by inclusion and
// exclusion: in a box that holds the staircase, the monomials divisible by
// all the generators of a set S are those divisible by the lcm of S.
func TestStandardCount(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(3)
		gens := MinimalGenerators(randomIdeal(r, n, r.Intn(5), 4))
		std, ok := StandardMonomials(gens, n)
		if !ok {
			t.Fatalf("%v has a pure power of each variable", gens)
		}
		const b = 7 // every exponent of a generator is at most 5
		total := 1
		for i := 0; i < n; i++ {
			total *= b
		}
		inIdeal := 0
		for mask := 1; mask < 1<<len(gens); mask++ {
			lcm := make(Monomial, n)
			bits := 0
			for k, g := range gens {
				if mask>>k&1 == 0 {
					continue
				}
				bits++
				for i := range lcm {
					lcm[i] = max(lcm[i], g[i])
				}
			}
			count := 1
			for i := range lcm {
				count *= b - lcm[i]
			}
			if bits%2 == 1 {
				inIdeal += count
			} else {
				inIdeal -= count
			}
		}
		if len(std) != total-inIdeal {
			t.Fatalf("%v: %d standard monomials, inclusion and exclusion gives %d", gens, len(std), total-inIdeal)
		}
	}
	// Without a power of y the staircase of (x^2) is infinite.
	if _, ok := StandardMonomials(mons([]int{2, 0}), 2); ok {
		t.Errorf("(x^2) has a finite staircase")
	}
}

// Dickson's lemma on random sequences: a sequence in N^n with entries below
// b and no dividing pair has length at most the size of an antichain, so a
// sequence of length b^n + 1 always has a pair. The antichain
// (k, b-1-k) of N^2 has none.
func TestDickson(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 500; trial++ {
		n, b := 1+r.Intn(3), 2+r.Intn(5)
		size := 1
		for i := 0; i < n; i++ {
			size *= b
		}
		seq := make([]Monomial, size+1)
		for k := range seq {
			seq[k] = make(Monomial, n)
			for i := range seq[k] {
				seq[k][i] = r.Intn(b)
			}
		}
		i, j, ok := DicksonPair(seq)
		if !ok || i >= j || !Divides(seq[i], seq[j]) {
			t.Fatalf("no pair in %v", seq)
		}
		for jj := 0; jj < j; jj++ {
			for ii := 0; ii < jj; ii++ {
				if Divides(seq[ii], seq[jj]) {
					t.Fatalf("an earlier pair (%d, %d) than (%d, %d)", ii, jj, i, j)
				}
			}
		}
	}
	var anti []Monomial
	for k := 0; k < 10; k++ {
		anti = append(anti, Monomial{k, 9 - k})
	}
	if _, _, ok := DicksonPair(anti); ok {
		t.Errorf("a pair in an antichain")
	}
}

func TestString(t *testing.T) {
	for _, c := range []struct {
		m    Monomial
		want string
	}{{Monomial{2, 1}, "x^2y"}, {Monomial{0, 0, 3}, "z^3"}, {Monomial{0, 0}, "1"}, {Monomial{1, 0, 0, 2}, "x1x4^2"}} {
		if got := c.m.String(); got != c.want {
			t.Errorf("%v: %q, want %q", []int(c.m), got, c.want)
		}
	}
}
