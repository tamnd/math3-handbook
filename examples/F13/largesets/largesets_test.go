package largesets

import (
	"fmt"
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
	for set := 1; set < 32; set++ {
		var x []int
		for i := range 5 {
			if set>>i&1 == 1 {
				x = append(x, i+1)
			}
		}
		if RelativelyLarge(x) {
			c++
		}
	}
	want(t, c, "24")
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
