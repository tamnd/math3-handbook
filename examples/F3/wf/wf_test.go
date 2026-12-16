package wf

import (
	"errors"
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F3/hfset"
)

// longest returns the length of the longest descending chain x = x_0, x_1 R x_0, x_2 R x_1, ..., by brute force.
func longest(r Rel, x int, depth int) int {
	if depth > r.N() {
		return -1
	}
	best := 0
	for _, y := range r.Pred[x] {
		if l := longest(r, y, depth+1); l+1 > best {
			best = l + 1
		}
	}
	return best
}

// randomDAG returns a random relation in which y R x only for y < x, so it has no cycle.
func randomDAG(rng *rand.Rand, n int, p float64) Rel {
	r := Rel{Pred: make([][]int, n)}
	for x := 0; x < n; x++ {
		for y := 0; y < x; y++ {
			if rng.Float64() < p {
				r.Pred[x] = append(r.Pred[x], y)
			}
		}
	}
	return r
}

func TestRankIsLongestChain(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		r := randomDAG(rng, 1+rng.Intn(9), rng.Float64())
		rank, err := Rank(r)
		if err != nil {
			t.Fatal(err)
		}
		for x := range r.Pred {
			if rank[x] != longest(r, x, 0) {
				t.Fatalf("trial %d: rank(%d) = %d, longest chain %d", trial, x, rank[x], longest(r, x, 0))
			}
		}
	}
}

func TestCycleFails(t *testing.T) {
	loop := Rel{Pred: [][]int{{0}}}
	if _, err := Rank(loop); !errors.Is(err, ErrNotWellFounded) {
		t.Fatal("a loop x R x passed")
	}
	rng := rand.New(rand.NewSource(2))
	for trial := 0; trial < 100; trial++ {
		n := 2 + rng.Intn(7)
		r := randomDAG(rng, n, 0.5)
		a, b := rng.Intn(n), rng.Intn(n)
		if a > b {
			a, b = b, a
		}
		// add the pairs a R a+1, ..., b-1 R b and b R a, a cycle through a and b
		for x := a + 1; x <= b; x++ {
			r.Pred[x] = append(r.Pred[x], x-1)
		}
		r.Pred[a] = append(r.Pred[a], b)
		if _, err := Rank(r); !errors.Is(err, ErrNotWellFounded) {
			t.Fatalf("trial %d: a cycle through %d and %d passed", trial, a, b)
		}
		if _, err := Collapse(r); !errors.Is(err, ErrNotWellFounded) {
			t.Fatalf("trial %d: Collapse accepted a cycle", trial)
		}
	}
}

func TestCollapseOfMembershipIsIdentity(t *testing.T) {
	count := 0
	for x := uint64(0); x < 1<<16; x++ {
		if !hfset.Transitive(x) {
			continue
		}
		count++
		r, ms := MemberRel(x)
		if !Extensional(r) {
			t.Fatalf("∈ on the transitive set %d is not extensional", x)
		}
		pi, err := Collapse(r)
		if err != nil {
			t.Fatal(err)
		}
		for i, m := range ms {
			if pi[i].Cmp(new(big.Int).SetUint64(m)) != 0 {
				t.Fatalf("x = %d: the collapse sends %d to %v", x, m, pi[i])
			}
		}
	}
	if count < 10 {
		t.Fatalf("only %d transitive codes below 2^16", count)
	}
}

func TestCollapseSmall(t *testing.T) {
	// The order 0 < 1 < 2: each point has the points below it as predecessors. It collapses to the naturals 0, 1, 2.
	order := Rel{Pred: [][]int{{}, {0}, {0, 1}}}
	pi, err := Collapse(order)
	if err != nil {
		t.Fatal(err)
	}
	for i, want := range []int64{0, 1, 3} {
		if pi[i].Int64() != want {
			t.Fatalf("pi(%d) = %v, want %d", i, pi[i], want)
		}
	}
	// A chain 0 R 1 R 2, with no other pairs, collapses to ∅, {∅}, {{∅}}: codes 0, 1, 2.
	chain := Rel{Pred: [][]int{{}, {0}, {1}}}
	pi, _ = Collapse(chain)
	for i, want := range []int64{0, 1, 2} {
		if pi[i].Int64() != want {
			t.Fatalf("chain: pi(%d) = %v, want %d", i, pi[i], want)
		}
	}
	// Two points with no predecessors: not extensional, and both collapse to ∅.
	two := Rel{Pred: [][]int{{}, {}}}
	if Extensional(two) {
		t.Fatal("two points with no predecessors passed as extensional")
	}
	pi, _ = Collapse(two)
	if pi[0].Cmp(pi[1]) != 0 {
		t.Fatal("the collapse separated two points with the same predecessors")
	}
}

func TestCollapseInjectiveExactlyWhenExtensional(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for trial := 0; trial < 300; trial++ {
		r := randomDAG(rng, 1+rng.Intn(5), rng.Float64())
		pi, err := Collapse(r)
		if errors.Is(err, ErrTooLarge) {
			continue
		}
		if err != nil {
			t.Fatal(err)
		}
		injective := true
		for i := range pi {
			for j := 0; j < i; j++ {
				if pi[i].Cmp(pi[j]) == 0 {
					injective = false
				}
			}
		}
		if injective != Extensional(r) {
			t.Fatalf("trial %d: injective %v, extensional %v", trial, injective, Extensional(r))
		}
	}
}
