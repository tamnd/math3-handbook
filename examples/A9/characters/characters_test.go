package characters

// This file serves A9, Chapter 12, "The Weyl character formula".

import (
	"fmt"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
	"github.com/tamnd/math3-handbook/examples/A9/weights"
)

var rankTwo = map[string]algebras.Cartan{"A2": algebras.CartanA2, "B2": algebras.CartanB2, "G2": algebras.CartanG2}

func total(character map[string]int) int {
	sum := 0
	for _, m := range character {
		sum += m
	}
	return sum
}

// TestDimensions checks the dimensions of the text, with Weyl's formula and with Freudenthal's formula.
func TestDimensions(t *testing.T) {
	fundamental := func(n, k int) []int {
		p := make([]int, n)
		p[k-1] = 1
		return p
	}
	for _, x := range []struct {
		name   string
		c      algebras.Cartan
		lambda []int
		want   int
	}{
		{"A2", algebras.CartanA2, []int{2, 2}, 27},
		{"A2", algebras.CartanA2, []int{3, 3}, 64},
		{"G2", algebras.CartanG2, []int{1, 0}, 7},
		{"G2", algebras.CartanG2, []int{0, 1}, 14},
		{"G2", algebras.CartanG2, []int{2, 0}, 27},
		{"G2", algebras.CartanG2, []int{1, 1}, 64},
		{"B2", algebras.CartanB2, []int{1, 0}, 5},
		{"B2", algebras.CartanB2, []int{0, 1}, 4},
		{"B2", algebras.CartanB2, []int{0, 2}, 10},
		{"B2", algebras.CartanB2, []int{1, 1}, 16},
		{"B2", algebras.CartanB2, []int{2, 0}, 14},
		{"F4", algebras.CartanF4, fundamental(4, 4), 26},
		{"F4", algebras.CartanF4, fundamental(4, 1), 52},
		{"E6", algebras.CartanE6, fundamental(6, 1), 27},
		{"E7", algebras.CartanE7, fundamental(7, 7), 56},
		{"E8", algebras.CartanE8, fundamental(8, 8), 248},
		{"E8", algebras.CartanE8, fundamental(8, 1), 3875},
	} {
		if got := Dimension(x.c, x.lambda); got.Cmp(big.NewRat(int64(x.want), 1)) != 0 {
			t.Errorf("%s %v: dimension %v, want %d", x.name, x.lambda, got, x.want)
		}
		if got := total(Character(x.c, x.lambda)); got != x.want {
			t.Errorf("%s %v: sum of the multiplicities %d, want %d", x.name, x.lambda, got, x.want)
		}
	}
}

// TestFundamental prints the dimensions of the fundamental modules of the exceptional algebras and checks the smallest.
func TestFundamental(t *testing.T) {
	want := map[string]string{
		"G2": "[7 14]", "F4": "[52 1274 273 26]", "E6": "[27 78 351 2925 351 27]",
		"E7": "[133 912 8645 365750 27664 1539 56]",
		"E8": "[3875 147250 6696000 6899079264 146325270 2450240 30380 248]",
	}
	for name, c := range map[string]algebras.Cartan{"G2": algebras.CartanG2, "F4": algebras.CartanF4,
		"E6": algebras.CartanE6, "E7": algebras.CartanE7, "E8": algebras.CartanE8} {
		var dims []string
		for i := range c {
			p := make([]int, len(c))
			p[i] = 1
			d := Dimension(c, p)
			if !d.IsInt() {
				t.Errorf("%s: dimension %v", name, d)
			}
			dims = append(dims, d.Num().String())
		}
		if got := fmt.Sprint(dims); got != want[name] {
			t.Errorf("%s: %s, want %s", name, got, want[name])
		}
	}
}

// TestMultiplicities checks the multiplicities of the text at the dominant weights.
func TestMultiplicities(t *testing.T) {
	for _, x := range []struct {
		c      algebras.Cartan
		lambda []int
		want   string
	}{
		{algebras.CartanA2, []int{1, 1}, "map[[0 0]:2 [1 1]:1]"},
		{algebras.CartanA2, []int{2, 2}, "map[[0 0]:3 [0 3]:1 [1 1]:2 [2 2]:1 [3 0]:1]"},
		{algebras.CartanA2, []int{3, 3}, "map[[0 0]:4 [0 3]:2 [1 1]:3 [1 4]:1 [2 2]:2 [3 0]:2 [3 3]:1 [4 1]:1]"},
		{algebras.CartanG2, []int{2, 0}, "map[[0 0]:3 [0 1]:1 [1 0]:2 [2 0]:1]"},
		{algebras.CartanE8, []int{1, 0, 0, 0, 0, 0, 0, 0},
			"map[[0 0 0 0 0 0 0 0]:35 [0 0 0 0 0 0 0 1]:7 [1 0 0 0 0 0 0 0]:1]"},
		{algebras.CartanE8, []int{0, 0, 0, 0, 0, 0, 0, 1}, "map[[0 0 0 0 0 0 0 0]:8 [0 0 0 0 0 0 0 1]:1]"},
	} {
		if got := fmt.Sprint(Freudenthal(x.c, x.lambda)); got != x.want {
			t.Errorf("%v: %s, want %s", x.lambda, got, x.want)
		}
	}
}

// TestRankTwo compares four methods for every dominant weight of rank two with entries at most 3: Freudenthal's formula,
// the quotient of the alternating sums, the ranks of Chapter 11 and Kostant's formula. The sum is Weyl's dimension.
func TestRankTwo(t *testing.T) {
	for name, c := range rankTwo {
		for a := 0; a <= 3; a++ {
			for b := 0; b <= 3; b++ {
				lambda := []int{a, b}
				character := Character(c, lambda)
				if got := Dimension(c, lambda); got.Cmp(big.NewRat(int64(total(character)), 1)) != 0 {
					t.Errorf("%s %v: dimension %v and sum %d", name, lambda, got, total(character))
				}
				quotient := map[string]int{}
				for p, m := range Quotient(c, Weight{a, b}) {
					quotient[fmt.Sprint(p)] = m
				}
				if fmt.Sprint(quotient) != fmt.Sprint(character) {
					t.Errorf("%s %v: quotient %v, Freudenthal %v", name, lambda, quotient, character)
				}
				if a+b <= 3 && fmt.Sprint(weights.Multiplicities(c, lambda)) != fmt.Sprint(character) {
					t.Errorf("%s %v: the ranks differ from Freudenthal", name, lambda)
				}
				for _, x := range below(c, lambda) {
					if got := c.Multiplicity(lambda, x.gamma); got != character[fmt.Sprint(x.mu)] {
						t.Errorf("%s %v: Kostant gives %d at %v", name, lambda, got, x.mu)
					}
				}
			}
		}
	}
}

// TestDenominator compares the alternating sum of rho with the product e^rho prod (1 - e^-alpha).
func TestDenominator(t *testing.T) {
	for name, c := range rankTwo {
		product := Laurent{Weight{1, 1}: 1}
		for _, p := range newSystem(c).asWeight {
			product = product.Times(Laurent{Weight{}: 1, Weight{-p[0], -p[1]}: -1})
		}
		if sum := Alternating(c, Weight{1, 1}); fmt.Sprint(product) != fmt.Sprint(sum) {
			t.Errorf("%s: product %v, sum %v", name, product, sum)
		}
	}
}

// TestTensor checks the decompositions of tensor products in the text and the exercises.
func TestTensor(t *testing.T) {
	for _, x := range []struct {
		name string
		p, q Weight
		want string
	}{
		{"A2", Weight{1, 0}, Weight{1, 0}, "map[[0 1]:1 [2 0]:1]"},
		{"A2", Weight{1, 0}, Weight{0, 1}, "map[[0 0]:1 [1 1]:1]"},
		{"A2", Weight{1, 1}, Weight{1, 0}, "map[[0 2]:1 [1 0]:1 [2 1]:1]"},
		{"A2", Weight{1, 1}, Weight{1, 1}, "map[[0 0]:1 [0 3]:1 [1 1]:2 [2 2]:1 [3 0]:1]"},
		{"G2", Weight{1, 0}, Weight{1, 0}, "map[[0 0]:1 [0 1]:1 [1 0]:1 [2 0]:1]"},
		{"B2", Weight{0, 1}, Weight{0, 1}, "map[[0 0]:1 [0 2]:1 [1 0]:1]"},
	} {
		c := rankTwo[x.name]
		if got := fmt.Sprint(Decompose(c, Quotient(c, x.p).Times(Quotient(c, x.q)))); got != x.want {
			t.Errorf("%s: %v times %v is %s, want %s", x.name, x.p, x.q, got, x.want)
		}
	}
}
