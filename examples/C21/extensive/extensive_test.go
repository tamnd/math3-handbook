package extensive

import (
	"fmt"
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C21/zerosum"
)

var r = zerosum.R

func leaf(a, b int64) *Node { return Leaf(r(a, 1), r(b, 1)) }

func TestEntryGame(t *testing.T) {
	inc := Move(2, 0, leaf(-1, -1), leaf(1, 1)) // F, A
	root := Move(1, 0, leaf(0, 2), inc)         // Out, In
	choice := map[*Node]int{}
	v := BackwardInduction(root, choice)
	if choice[root] != 1 || choice[inc] != 1 || v[0].Cmp(r(1, 1)) != 0 || v[1].Cmp(r(1, 1)) != 0 {
		t.Fatalf("entry game: choices %v, value %v", choice, v)
	}
	g, _ := NewGame(root)
	M := g.StrategicForm() // rows Out, In; columns F, A
	if M[0][0].Cmp(r(0, 1)) != 0 || M[1][0].Cmp(r(-1, 1)) != 0 || M[1][1].Cmp(r(1, 1)) != 0 {
		t.Fatalf("entry game: strategic form %v", M)
	}
}

func TestDepthThree(t *testing.T) {
	last := Move(1, 1, leaf(3, 1), leaf(0, 2))
	right := Move(2, 1, leaf(1, 3), last)
	root := Move(1, 0, Move(2, 0, leaf(2, 1), leaf(0, 0)), right)
	choice := map[*Node]int{}
	v := BackwardInduction(root, choice)
	if choice[root] != 0 || choice[right] != 0 || choice[last] != 0 || v[0].Cmp(r(2, 1)) != 0 {
		t.Fatalf("depth three: %v %v", choice, v)
	}
}

func TestCardGame(t *testing.T) {
	half := []*big.Rat{r(1, 2), r(1, 2)}
	high := Move(1, 0, leaf(1, -1), Move(2, 0, leaf(1, -1), leaf(2, -2)))
	low := Move(1, 1, leaf(-1, 1), Move(2, 0, leaf(1, -1), leaf(-2, 2)))
	g, _ := NewGame(Chance(half, high, low))
	sol, err := g.Solve()
	if err != nil || sol.Value.Cmp(r(1, 3)) != 0 || sol.Beh1[1][1].Cmp(r(1, 3)) != 0 || sol.Beh2[0][1].Cmp(r(2, 3)) != 0 {
		t.Fatalf("card game: %v %v", sol, err)
	}
}

func TestKuhnPoker(t *testing.T) {
	g := KuhnPoker()
	if len(g.PureStrategies(1)) != 64 || len(g.PureStrategies(2)) != 64 {
		t.Fatal("Kuhn poker: wrong number of pure strategies")
	}
	sf, _ := g.NewSequenceForm()
	if sf.Seq[1].N != 13 || sf.Seq[2].N != 13 {
		t.Fatal("Kuhn poker: wrong number of sequences")
	}
	sol, err := g.Solve()
	if err != nil {
		t.Fatal(err)
	}
	want := r(-1, 18)
	if sol.Value.Cmp(want) != 0 {
		t.Fatalf("Kuhn poker: sequence form value %v", sol.Value)
	}
	if v := zerosum.Val(g.StrategicForm()); v.Cmp(want) != 0 {
		t.Fatalf("Kuhn poker: strategic form value %v", v)
	}
	if b := BestResponse(g.Root, 2, sol.Beh1); b.Cmp(want) != 0 {
		t.Fatalf("Kuhn poker: player 1 guarantees only %v", b)
	}
	if b := BestResponse(g.Root, 1, sol.Beh2); b.Cmp(want) != 0 {
		t.Fatalf("Kuhn poker: player 2 holds player 1 only to %v", b)
	}
	name := []string{"J", "Q", "K"}
	for c := 0; c < 3; c++ {
		t.Logf("player 1 with %s: bet %v, call after check and bet %v; player 2 with %s: bet after check %v, call a bet %v",
			name[c], sol.Beh1[c][1].RatString(), sol.Beh1[3+c][1].RatString(), name[c], sol.Beh2[c][1].RatString(), sol.Beh2[3+c][1].RatString())
	}
}

// randomTree builds a random tree with chance moves in which both players have perfect recall: a new history of
// player p may join an information set of p with the same experience and the same number of moves.
func randomTree(rng *rand.Rand) *Game {
	type set struct {
		exp   string
		moves int
	}
	var sets [3][]set
	var build func(depth int, exp [3]string) *Node
	build = func(depth int, exp [3]string) *Node {
		k := rng.IntN(4)
		if depth == 0 || (depth < 3 && k == 0) {
			return leaf(int64(rng.IntN(11)-5), 0)
		}
		if k == 1 {
			q := int64(rng.IntN(5))
			return Chance([]*big.Rat{r(q, 4), r(4-q, 4)}, build(depth-1, exp), build(depth-1, exp))
		}
		p, m := 1+rng.IntN(2), 2+rng.IntN(2)
		I := -1
		for j, s := range sets[p] {
			if s.exp == exp[p] && s.moves == m && rng.IntN(2) == 0 {
				I = j
				break
			}
		}
		if I < 0 {
			I = len(sets[p])
			sets[p] = append(sets[p], set{exp[p], m})
		}
		kids := make([]*Node, m)
		for a := range kids {
			next := exp
			next[p] += fmt.Sprintf("(%d,%d)", I, a)
			kids[a] = build(depth-1, next)
		}
		return Move(p, I, kids...)
	}
	g, _ := NewGame(build(4, [3]string{}))
	return g
}

func TestRandomTrees(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 21))
	for n := 0; n < 50; {
		g := randomTree(rng)
		if len(g.PureStrategies(1)) > 81 || len(g.PureStrategies(2)) > 81 {
			continue
		}
		n++
		sol, err := g.Solve()
		if err != nil {
			t.Fatal(err)
		}
		if v := zerosum.Val(g.StrategicForm()); v.Cmp(sol.Value) != 0 {
			t.Fatalf("tree %d: strategic form %v, sequence form %v", n, v, sol.Value)
		}
		if BestResponse(g.Root, 2, sol.Beh1).Cmp(sol.Value) != 0 || BestResponse(g.Root, 1, sol.Beh2).Cmp(sol.Value) != 0 {
			t.Fatalf("tree %d: the behavior strategies are not optimal", n)
		}
	}
}

func TestShares(t *testing.T) {
	x, y := Shares(r(9, 10), r(8, 10))
	if x.Cmp(r(5, 7)) != 0 || y.Cmp(r(2, 7)) != 0 {
		t.Fatalf("shares %v %v", x, y)
	}
	if x, _ := Shares(r(9, 10), r(9, 10)); x.Cmp(r(10, 19)) != 0 {
		t.Fatalf("share %v", x)
	}
	if x, _ := Shares(r(8, 10), r(9, 10)); x.Cmp(r(5, 14)) != 0 {
		t.Fatalf("share of player 2 as proposer %v", x)
	}
}
