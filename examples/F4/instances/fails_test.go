package instances

import (
	"fmt"
	"os"
	"testing"
)

func ExampleFailSearcher_Search() {
	// region fails-run
	s := &FailSearcher{Searcher: Searcher{Rules: table}}
	node, _ := s.Search(C("AddCommMonoid", nat))
	node.Print(os.Stdout)
	fmt.Println("rules tried:", s.Tried)
	// endregion

	// Output:
	// AddCommMonoid ℕ  by Semiring.toAddCommMonoid
	//   Semiring ℕ  by CommSemiring.toSemiring
	//     CommSemiring ℕ  by Nat.instCommSemiring
	// rules tried: 8
}

// TestFailSame checks that the table of failed goals changes no answer.
func TestFailSame(t *testing.T) {
	goals := []*Term{
		C("Module", real, Arrow(fin3, real)),
		C("AddCommMonoid", nat),
		C("Field", ints),
		C("Module", real, nat),
		C("Ring", nat),
		C("Semiring", rat),
	}
	for _, g := range goals {
		a := &Searcher{Rules: table}
		b := &FailSearcher{Searcher: Searcher{Rules: table}}
		_, okA := a.Search(g)
		_, okB := b.Search(g)
		if okA != okB {
			t.Errorf("%s: plain %v, with failures %v", g, okA, okB)
		}
		if b.Tried > a.Tried {
			t.Errorf("%s: %d rules with failures, %d without", g, b.Tried, a.Tried)
		}
	}
}
