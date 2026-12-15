package enumerate

import (
	"fmt"
	"sort"
	"testing"
)

func TestSubsets(t *testing.T) {
	for n := 0; n <= 10; n++ {
		all := Subsets(n)
		if len(all) != 1<<n {
			t.Fatalf("n=%d: %d subsets, want %d", n, len(all), 1<<n)
		}
		seen := map[string]bool{}
		even := 0
		for _, s := range all {
			key := fmt.Sprint(s)
			if seen[key] {
				t.Fatalf("n=%d: subset %v twice", n, s)
			}
			seen[key] = true
			if !sort.IntsAreSorted(s) {
				t.Fatalf("n=%d: subset %v not sorted", n, s)
			}
			for _, x := range s {
				if x < 1 || x > n {
					t.Fatalf("n=%d: element %d out of range", n, x)
				}
			}
			if len(s)%2 == 0 {
				even++
			}
		}
		if n >= 1 && even != 1<<(n-1) {
			t.Fatalf("n=%d: %d subsets of even size, want %d", n, even, 1<<(n-1))
		}
	}
}

func TestSubsetsOfThree(t *testing.T) {
	got := fmt.Sprint(Subsets(3))
	want := "[[] [1] [2] [1 2] [3] [1 3] [2 3] [1 2 3]]"
	if got != want {
		t.Fatalf("got %s, want %s", got, want)
	}
}

func pow(a, b int) int {
	p := 1
	for i := 0; i < b; i++ {
		p *= a
	}
	return p
}

func TestWords(t *testing.T) {
	for m := 0; m <= 4; m++ {
		alphabet := []rune("abcd")[:m]
		for k := 0; k <= 5; k++ {
			all := Words(alphabet, k)
			if len(all) != pow(m, k) {
				t.Fatalf("m=%d k=%d: %d words, want %d", m, k, len(all), pow(m, k))
			}
			if !sort.StringsAreSorted(all) {
				t.Fatalf("m=%d k=%d: not in dictionary order", m, k)
			}
			for i := 1; i < len(all); i++ {
				if all[i] == all[i-1] {
					t.Fatalf("m=%d k=%d: word %s twice", m, k, all[i])
				}
			}
		}
	}
	if got := fmt.Sprint(Words([]rune("01"), 2)); got != "[00 01 10 11]" {
		t.Fatalf("binary words of length 2: %s", got)
	}
}

func TestFunctions(t *testing.T) {
	for m := 0; m <= 4; m++ {
		for n := 0; n <= 4; n++ {
			all := Functions(m, n)
			if len(all) != pow(n, m) {
				t.Fatalf("m=%d n=%d: %d functions, want %d", m, n, len(all), pow(n, m))
			}
		}
	}
	// the nine maps of fig:function-arrows, from {1, 2} to {1, 2, 3}
	if got := len(Functions(2, 3)); got != 9 {
		t.Fatalf("maps from a 2-set to a 3-set: %d", got)
	}
}

func TestOntoTwo(t *testing.T) {
	// the functions from [m] onto [2] number 2^m - 2 (exr:cnt-onto-two)
	for m := 1; m <= 10; m++ {
		onto := 0
		for _, f := range Functions(m, 2) {
			hit := map[int]bool{}
			for _, v := range f {
				hit[v] = true
			}
			if len(hit) == 2 {
				onto++
			}
		}
		if onto != pow(2, m)-2 {
			t.Fatalf("m=%d: %d onto maps, want %d", m, onto, pow(2, m)-2)
		}
	}
}

func TestDoubleCount(t *testing.T) {
	if DivisorCountSum(6) != 14 || FloorSum(6) != 14 {
		t.Fatalf("n=6: %d and %d, want 14", DivisorCountSum(6), FloorSum(6))
	}
	if FloorSum(10) != 27 {
		t.Fatalf("n=10: %d, want 27", FloorSum(10))
	}
	for n := 1; n <= 500; n++ {
		if a, b := DivisorCountSum(n), FloorSum(n); a != b {
			t.Fatalf("n=%d: rows give %d, columns give %d", n, a, b)
		}
	}
}

func ExampleSubsets() {
	for _, s := range Subsets(2) {
		fmt.Println(s)
	}
	// Output:
	// []
	// [1]
	// [2]
	// [1 2]
}
