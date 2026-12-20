package freegroup

import (
	"fmt"
	"reflect"
	"testing"
)

func TestParseString(t *testing.T) {
	for _, s := range []string{"", "a", "abAB", "zZ", "aBcD"} {
		if got := MustParse(s).String(); got != s {
			t.Errorf("Parse(%q).String() = %q", s, got)
		}
	}
	if _, err := Parse("ab1"); err == nil {
		t.Error("Parse accepted a digit")
	}
}

// TestReduce checks the words of exr:svk-reduce-words and chk:svk-examples.
func TestReduce(t *testing.T) {
	cases := []struct{ in, out string }{
		{"", ""},
		{"aA", ""},
		{"abBAba", "ba"},
		{"abAaBbA", "abA"},
		{"BaAbabAB", "abAB"},
		{"abBAb", "b"},
		{"AbaBbA", "Ab"},
		{"abAB", "abAB"},
		{"aaaAAbB", "a"},
	}
	for _, c := range cases {
		if got := Reduce(MustParse(c.in)).String(); got != c.out {
			t.Errorf("Reduce(%q) = %q, want %q", c.in, got, c.out)
		}
	}
}

// TestReduceIsReduced checks on all words of length at most 6 in a and b
// that the result is reduced and that reducing again changes nothing.
func TestReduceIsReduced(t *testing.T) {
	letters := []int{1, -1, 2, -2}
	var walk func(w Word)
	walk = func(w Word) {
		r := Reduce(w)
		for i := 1; i < len(r); i++ {
			if r[i] == -r[i-1] {
				t.Fatalf("Reduce(%v) = %v is not reduced", w, r)
			}
		}
		if !reflect.DeepEqual(Reduce(r), r) {
			t.Fatalf("Reduce is not idempotent on %v", w)
		}
		if len(w) < 6 {
			for _, x := range letters {
				walk(append(append(Word{}, w...), x))
			}
		}
	}
	walk(Word{})
}

// TestNormalForm checks part 1 of chk:svk-free-product in Z/2 * Z/3 and the
// relation (sts)^2 = 1 in Z/2 * Z/2.
func TestNormalForm(t *testing.T) {
	got := NormalForm(MustParse("abbaabb"), []int{2, 3})
	want := []Syllable{{0, 1}, {1, 1}}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("(xy)(yx)(xy^2) = %v, want %v", got, want)
	}
	if got := NormalForm(MustParse("abaaba"), []int{2, 2}); len(got) != 0 {
		t.Errorf("(sts)^2 = %v, want 1", got)
	}
	if got := NormalForm(MustParse("AB"), []int{2, 3}); !reflect.DeepEqual(got, []Syllable{{0, 1}, {1, 2}}) {
		t.Errorf("x^-1 y^-1 = %v, want x y^2", got)
	}
	if got := NormalForm(MustParse("abab"), []int{1, 0}); !reflect.DeepEqual(got, []Syllable{{1, 2}}) {
		t.Errorf("with a trivial generator, abab = %v, want b^2", got)
	}
}

// TestAbelianize checks the four groups of the plan: the Klein bottle, the
// torus, the surface of genus 2 and the group <x, y | x^2 y^-3>.
func TestAbelianize(t *testing.T) {
	cases := []struct {
		name    string
		n       int
		rels    []string
		rank    int
		torsion []int
	}{
		{"Klein bottle", 2, []string{"abaB"}, 1, []int{2}},
		{"torus", 2, []string{"abAB"}, 2, nil},
		{"genus 2", 4, []string{"abABcdCD"}, 4, nil},
		{"trefoil", 2, []string{"aaBBB"}, 1, nil},
		{"projective plane", 1, []string{"aa"}, 0, []int{2}},
		{"figure eight", 2, nil, 2, nil},
		{"N_3", 3, []string{"aabbcc"}, 2, []int{2}},
		{"Z/2 x Z/4", 2, []string{"aa", "bbbb", "abAB"}, 0, []int{2, 4}},
		{"Z/6 as Z/2 x Z/3", 2, []string{"aa", "bbb", "abAB"}, 0, []int{6}},
		{"exr 1", 2, []string{"aaaBB"}, 1, nil},
		{"exr 2", 2, []string{"aabb"}, 1, []int{2}},
		{"exr 3", 3, []string{"aabbbbcccccc"}, 2, []int{2}},
		{"exr 4", 2, []string{"abABB"}, 1, nil},
		{"exr 5", 3, []string{"abAB", "aaCCC"}, 2, nil},
	}
	for _, c := range cases {
		rank, torsion, err := Abelianize(c.n, c.rels...)
		if err != nil || rank != c.rank || !reflect.DeepEqual(torsion, c.torsion) {
			t.Errorf("%s: got rank %d, torsion %v, err %v; want %d, %v", c.name, rank, torsion, err, c.rank, c.torsion)
		}
	}
	if _, _, err := Abelianize(1, "ab"); err == nil {
		t.Error("Abelianize accepted a letter beyond n")
	}
}

// TestSmithDivides checks on small matrices that the diagonal is a chain
// d1 | d2 | ... and that its product is the gcd of the 2 x 2 minors for a
// 2 x 2 matrix of full rank.
func TestSmithDivides(t *testing.T) {
	for a := -4; a <= 4; a++ {
		for b := -4; b <= 4; b++ {
			for c := -4; c <= 4; c++ {
				for e := -4; e <= 4; e++ {
					d := SmithDiagonal([][]int{{a, b}, {c, e}})
					for i := 1; i < len(d); i++ {
						if d[i]%d[i-1] != 0 {
							t.Fatalf("%v: %d does not divide %d", [][]int{{a, b}, {c, e}}, d[i-1], d[i])
						}
					}
					det := abs(a*e - b*c)
					if det != 0 && (len(d) != 2 || d[0]*d[1] != det || d[0] != gcd(gcd(abs(a), abs(b)), gcd(abs(c), abs(e)))) {
						t.Fatalf("%v: diagonal %v, determinant %d", [][]int{{a, b}, {c, e}}, d, det)
					}
				}
			}
		}
	}
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func ExampleAbelianize() {
	for _, g := range []struct {
		name string
		n    int
		rel  string
	}{
		{"torus", 2, "abAB"},
		{"Klein bottle", 2, "abaB"},
		{"genus 2", 4, "abABcdCD"},
		{"trefoil", 2, "aaBBB"},
	} {
		rank, torsion, _ := Abelianize(g.n, g.rel)
		fmt.Println(g.name, rank, torsion)
	}
	// Output:
	// torus 2 []
	// Klein bottle 1 [2]
	// genus 2 4 []
	// trefoil 1 []
}

func ExampleReduce() {
	fmt.Println(Reduce(MustParse("BaAbabAB")))
	// Output: abAB
}
