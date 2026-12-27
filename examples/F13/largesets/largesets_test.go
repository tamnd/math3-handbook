package largesets

import (
	"fmt"
	"math/big"
	"math/bits"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F13/goodstein"
	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

func want(t *testing.T, got any, want string) {
	t.Helper()
	if s := fmt.Sprint(got); s != want {
		t.Errorf("got %s, want %s", s, want)
	}
}

func count(n, top, m int) int {
	c := 0
	Avoiding(n, top, m, func(Pairs) bool { c++; return true })
	return c
}

// The numbers of Section 6.6 for pairs, two colours and at least three members.
func TestPairs(t *testing.T) {
	for _, x := range []struct{ n, top, want int }{{1, 5, 12}, {1, 6, 0}, {2, 6, 38}, {2, 7, 24}, {2, 8, 0}, {3, 9, 7230}} {
		if got := count(x.n, x.top, 3); got != x.want {
			t.Errorf("from %d to %d: %d colourings", x.n, x.top, got)
		}
	}
}

// Avoiding against all colourings of the pairs of 1 to 5 and of 2 to 6, with a search over all subsets.
func TestAllSubsets(t *testing.T) {
	for n := 1; n <= 2; n++ {
		c := 0
		for table := range 1 << 10 {
			good := true
			for set := range 1 << 5 {
				var x []int
				for i := range 5 {
					if set>>i&1 == 1 {
						x = append(x, n+i)
					}
				}
				if len(x) < 3 || !RelativelyLarge(x) {
					continue
				}
				seen, bit := [2]bool{}, 0
				for i := range 5 {
					for j := range i {
						if set>>i&1 == 1 && set>>j&1 == 1 {
							seen[table>>bit&1] = true
						}
						bit++
					}
				}
				good = good && seen[0] && seen[1]
			}
			if good {
				c++
			}
		}
		if got := count(n, n+4, 3); got != c {
			t.Errorf("from %d: %d and %d", n, got, c)
		}
	}
}

func TestRelativelyLarge(t *testing.T) {
	c := 0
	var least [6]int // the relatively large sets with the smallest member i
	for set := 1; set < 32; set++ {
		var x []int
		for i := range 5 {
			if set>>i&1 == 1 {
				x = append(x, i+1)
			}
		}
		if RelativelyLarge(x) {
			c++
			least[x[0]]++
		}
	}
	want(t, c, "24")
	want(t, least[1:], "[16 7 1 0 0]")
}

// The sequences and the triples of ex:indp-colours and of the questions of Section 6.7.
func TestColours(t *testing.T) {
	four, cube := Terms(2, ordinals.Tower(1), 20), Terms(3, ordinals.Tower(1), 20)
	left := func(x int) Code { return four[x-2] }
	right := func(x int) Code { return cube[x-3] }
	want(t, []Code{left(3), left(4), left(5), left(6), left(11)}, "[w^2*2+w*2+2 w^2*2+w*2+1 w^2*2+w*2 w^2*2+w+5 w^2*2+w]")
	want(t, []Code{right(4), right(7), right(8), right(9), right(16)},
		"[w^3*3+w^2*3+w*3+3 w^3*3+w^2*3+w*3 w^3*3+w^2*3+w*2+7 w^3*3+w^2*3+w*2+6 w^3*3+w^2*3+w+15]")
	for _, x := range []struct {
		at      func(int) Code
		a, b, c int
		want    string
	}{{left, 3, 4, 5, "="}, {left, 3, 4, 6, "<"}, {left, 4, 6, 11, ">"}, {left, 5, 6, 7, ">"}, {left, 3, 5, 6, "<"},
		{right, 4, 7, 8, "<"}, {right, 4, 8, 9, ">"}, {right, 7, 8, 16, "="}} {
		if got := Colour([]Code{x.at(x.a), x.at(x.b), x.at(x.c)}); got != x.want {
			t.Errorf("{%d, %d, %d}: %s", x.a, x.b, x.c, got)
		}
	}
	for a := 6; a <= 11; a++ { // the homogeneous set 6, ..., 11
		for b := a + 1; b <= 11; b++ {
			for c := b + 1; c <= 11; c++ {
				want(t, Colour([]Code{left(a), left(b), left(c)}), "=")
			}
		}
	}
	w := ordinals.Pow(ordinals.Omega)
	pow := func(n, c int) Code { return ordinals.Mul(ordinals.Pow(ordinals.Nat(n)), ordinals.Nat(c)) }
	want(t, Difference(ordinals.Add(w, pow(3, 2)), ordinals.Add(ordinals.Add(w, pow(3, 1)), pow(2, 5))), "3")
	want(t, Difference(ordinals.Pow(ordinals.Add(ordinals.Omega, ordinals.One)), ordinals.Mul(w, ordinals.Nat(7))), "w+1")
}

// The 24 colourings of exr:indp-good-colourings have the form of its solution.
func TestPattern(t *testing.T) {
	Avoiding(2, 7, 3, func(c Pairs) bool {
		red := func(x, y int) bool { return c[y]>>x&1 == c[3]>>2&1 } // red is the colour of {2, 3}
		var two, three []int
		for x := 4; x <= 7; x++ {
			if red(2, x) {
				two = append(two, x)
			}
			if red(3, x) {
				three = append(three, x)
			}
		}
		if len(two) != 1 || len(three) != 1 || two[0] == three[0] {
			t.Fatalf("%v: %v and %v", c, two, three)
		}
		a, b := min(two[0], three[0]), max(two[0], three[0])
		for y := 5; y <= 7; y++ {
			for x := 4; x < y; x++ {
				if red(x, y) == (x == a && y == b) {
					t.Errorf("%v: the pair {%d, %d}", c, x, y)
				}
			}
		}
		return true
	})
}

// chk:indp-ramsey: the smallest N such that each colouring of 2, ..., N with two colours has a relatively large set of one colour.
func TestOnePointSets(t *testing.T) {
	large := func(x []int) bool { // the best subsets of x are its ends
		for i := range x {
			if RelativelyLarge(x[i:]) {
				return true
			}
		}
		return false
	}
	works := func(top int) bool {
		for table := range 1 << (top - 1) {
			var sets [2][]int
			for x := 2; x <= top; x++ {
				sets[table>>(x-2)&1] = append(sets[table>>(x-2)&1], x)
			}
			if !large(sets[0]) && !large(sets[1]) {
				return false
			}
		}
		return true
	}
	want(t, fmt.Sprint(works(4), works(5)), "false true")
}

// The binary lengths of Section 6.8.
func TestLengths(t *testing.T) {
	lengths := func(i *big.Int) (out []int) {
		for i.Cmp(big.NewInt(2)) > 0 {
			out = append(out, i.BitLen())
			i = big.NewInt(int64(i.BitLen()))
		}
		return out
	}
	want(t, lengths(big.NewInt(1000)), "[10 4 3 2]")
	want(t, len(lengths(new(big.Int).Lsh(big.NewInt(1), 65536))), "5")
	for i := range 100000 {
		if l := bits.Len(uint(i)); l*l > i+9 {
			t.Error(i)
		}
	}
}

// The bound in the proof of thm:indp-paris-harrington: in the sequence of Goodstein from a tower in base n, a set of one
// colour whose first code has the largest coefficient K has at most K + 2d members. For d = 1 the test takes sets inside 24
// terms in a row from the first 8 bases after n, and for d = 2 inside 14 terms in a row from the first 4 bases after n.
func TestBound(t *testing.T) {
	for _, x := range []struct{ d, n, count, first int }{{1, 2, 24, 8}, {1, 3, 24, 8}, {2, 2, 14, 4}, {2, 3, 14, 4}} {
		codes := Terms(x.n, ordinals.Tower(x.d), x.count+x.first)
		for i := 1; i <= x.first; i++ {
			k := goodstein.Coefficient(codes[i])
			if k > x.n+i-1 {
				t.Errorf("coefficient %d in base %d", k, x.n+i)
			}
			got := Longest(codes[i:i+x.count], x.d)
			if got > k+2*x.d {
				t.Errorf("d = %d, base %d: %d members, coefficient %d", x.d, x.n+i, got, k)
			}
		}
	}
}

// The same bound for 400 random falling sequences of at most 14 codes below w^w, and as many below w^(w^w).
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	exponents := ordinals.CodesUpTo(4)
	var low [3][]Code // the exponents below w and below w^w
	for _, e := range exponents {
		if ordinals.Less(e, ordinals.Omega) {
			low[1] = append(low[1], e)
		}
		if ordinals.Less(e, ordinals.Tower(1)) {
			low[2] = append(low[2], e)
		}
	}
	for d := 1; d <= 2; d++ {
		most := 0
		for range 400 {
			var codes []Code
			for range 14 {
				a := ordinals.Zero
				for range r.Intn(4) {
					a = ordinals.Oplus(a, ordinals.Pow(low[d][r.Intn(len(low[d]))]))
				}
				codes = append(codes, a)
			}
			codes = falling(codes)
			got := Longest(codes, d)
			if got > goodstein.Coefficient(codes[0])+2*d {
				t.Errorf("%v: %d", codes, got)
			}
			most = max(most, got)
		}
		if most != 6 {
			t.Errorf("d = %d: at most %d members", d, most)
		}
	}
}

// falling sorts the codes from large to small and drops the ones that occur twice.
func falling(codes []Code) []Code {
	var out []Code
	for len(codes) > 0 {
		top := 0
		for i := range codes {
			if ordinals.Less(codes[top], codes[i]) {
				top = i
			}
		}
		if len(out) == 0 || ordinals.Less(codes[top], out[len(out)-1]) {
			out = append(out, codes[top])
		}
		codes = append(codes[:top:top], codes[top+1:]...)
	}
	return out
}
