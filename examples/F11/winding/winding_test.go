package winding

import (
	"math"
	"math/rand/v2"
	"reflect"
	"testing"
)

// region exone

func TestExerciseOne(t *testing.T) {
	word := []int{3, -5, 1} // loop^3 . loop^-5 . loop
	if got := Wind(word); got != -1 {
		t.Fatalf("Wind = %d, want -1", got)
	}
	want := []int{0, 1, 2, 3, 2, 1, 0, -1, -2, -1}
	if got := Walk(word); !reflect.DeepEqual(got, want) {
		t.Fatalf("Walk = %v, want %v", got, want)
	}
}

// endregion

// region random

func TestRandomWordsAgainstAngles(t *testing.T) {
	r := rand.New(rand.NewPCG(8, 2026))
	for i := 0; i < 200; i++ {
		word := make([]int, 1+r.IntN(12))
		for j := range word {
			e := 1 + r.IntN(4)
			if r.IntN(2) == 0 {
				e = -e
			}
			word[j] = e
		}
		turn := TurningNumber(Polygon(word, 7))
		if math.Abs(turn-float64(Wind(word))) > 1e-9 {
			t.Fatalf("word %v: angle sum %v, winding number %d", word, turn, Wind(word))
		}
	}
}

// endregion

// region reduced

func TestReduceExample(t *testing.T) {
	a, b := Letter{0, false}, Letter{1, false}
	word := []Letter{a, b, b.Partner(), a.Partner(), b} // a b b^-1 a^-1 b
	got, steps := Reduce(word)
	if !reflect.DeepEqual(got, []Letter{b}) {
		t.Fatalf("Reduce = %v, want [b]", got)
	}
	lengths := []int{}
	for _, s := range steps {
		lengths = append(lengths, len(s))
	}
	if !reflect.DeepEqual(lengths, []int{0, 1, 2, 1, 0, 1}) {
		t.Fatalf("step lengths %v", lengths)
	}
}

func TestCountReduced(t *testing.T) {
	want := []int{1, 4, 12, 36, 108}
	for n, w := range want {
		if got := CountReduced(2, n); got != w {
			t.Fatalf("length %d: %d reduced words, want %d", n, got, w)
		}
	}
	if got := CountReduced(1, 5); got != 2 {
		t.Fatalf("one loop, length 5: %d, want 2", got)
	}
}

// endregion

// region transpositions

func TestTranspositionsDoNotCommute(t *testing.T) {
	perms := [][]int{{1, 0, 2}, {0, 2, 1}} // the transpositions (0 1) and (1 2) of Fin 3
	a, b := Letter{0, false}, Letter{1, false}
	ab := Transport(perms, []Letter{a, b}, 0)
	ba := Transport(perms, []Letter{b, a}, 0)
	if ab != 2 || ba != 1 {
		t.Fatalf("0 goes to %d along ab and to %d along ba, want 2 and 1", ab, ba)
	}
	if Components(perms, 3) != 1 {
		t.Fatalf("the total space should be connected")
	}
}

// endregion

func TestCyclicShiftAndSwap(t *testing.T) {
	for n := 1; n <= 6; n++ {
		shift := make([]int, n)
		for i := range shift {
			shift[i] = (i + 1) % n
		}
		if Components([][]int{shift}, n) != 1 {
			t.Fatalf("Fin %d with the cyclic shift should give one component", n)
		}
	}
	if Components([][]int{{1, 0}}, 2) != 1 || Components([][]int{{0, 1}}, 2) != 2 {
		t.Fatalf("swap and identity on Fin 2")
	}
	x := Letter{0, false}
	if Transport([][]int{{1, 2, 0}}, []Letter{x, x.Partner()}, 2) != 2 {
		t.Fatalf("a letter and its partner should cancel")
	}
}
