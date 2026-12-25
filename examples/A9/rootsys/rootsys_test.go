package rootsys

import (
	"errors"
	"fmt"
	"reflect"
	"sort"
	"testing"
)

type system struct {
	name   string
	simple []Vec
	roots  int
}

func systems() []system {
	s := []system{
		{"G_2", SimpleG2(), 12}, {"F_4", SimpleF4(), 48},
		{"E_6", SimpleE(6), 72}, {"E_7", SimpleE(7), 126}, {"E_8", SimpleE(8), 240},
	}
	for n := 1; n <= 6; n++ {
		s = append(s,
			system{fmt.Sprint("A_", n), SimpleA(n), n * (n + 1)},
			system{fmt.Sprint("B_", n), SimpleB(n), 2 * n * n},
			system{fmt.Sprint("C_", n), SimpleC(n), 2 * n * n})
		if n >= 2 {
			s = append(s, system{fmt.Sprint("D_", n), SimpleD(n), 2 * n * (n - 1)})
		}
	}
	return s
}

func keys(vs []Vec) []string {
	var k []string
	for _, v := range vs {
		k = append(k, v.key())
	}
	sort.Strings(k)
	return k
}

func TestCounts(t *testing.T) {
	for _, s := range systems() {
		if got := len(Closure(s.simple)); got != s.roots {
			t.Errorf("%s has %d roots, want %d", s.name, got, s.roots)
		}
	}
}

// TestAxioms checks (R2), (R3) and (R4) for the smaller systems.
func TestAxioms(t *testing.T) {
	for _, s := range systems() {
		if s.roots > 48 {
			continue
		}
		roots := Closure(s.simple)
		in := map[string]bool{}
		for _, r := range roots {
			in[r.key()] = true
		}
		for _, a := range roots {
			multiples := 0
			for _, b := range roots {
				p := Pairing(b, a)
				if !p.IsInt() {
					t.Fatalf("%s: a pairing is %s", s.name, p)
				}
				if !in[Reflect(b, a).key()] {
					t.Fatalf("%s: a reflection leaves the set", s.name)
				}
				if ab := p.Mul(p, Pairing(a, b)); ab.Num().Int64() == 4 {
					multiples++
				} else if ab.Num().Int64() > 3 {
					t.Fatalf("%s: a product of pairings is %s", s.name, ab)
				}
			}
			if multiples != 2 {
				t.Fatalf("%s: a line contains %d roots", s.name, multiples)
			}
		}
	}
}

// TestSimple finds the base again from its height vector.
func TestSimple(t *testing.T) {
	for _, s := range systems() {
		pos, err := Positive(Closure(s.simple), HeightVector(s.simple))
		if err != nil {
			t.Fatal(s.name, err)
		}
		if 2*len(pos) != s.roots {
			t.Errorf("%s has %d positive roots", s.name, len(pos))
		}
		if got := Simple(pos); !reflect.DeepEqual(keys(got), keys(s.simple)) {
			t.Errorf("%s: simple roots %v", s.name, keys(got))
		}
	}
}

// TestG2 takes a regular vector that was not made from a base, as in thm:rsys-base-exists.
func TestG2(t *testing.T) {
	pos, err := Positive(Closure(SimpleG2()), NewVec(1, 5, -1, -4))
	if err != nil {
		t.Fatal(err)
	}
	simple := Simple(pos)
	if len(simple) != 2 {
		t.Fatalf("%d simple roots", len(simple))
	}
	if got, want := HeightCounts(simple), []int{2, 1, 1, 1, 1}; !reflect.DeepEqual(got, want) {
		t.Errorf("heights %v, want %v", got, want)
	}
	if _, err := Positive(Closure(SimpleG2()), NewVec(1, 1, 1, -2)); !errors.Is(err, ErrNotRegular) {
		t.Error("(1, 1, -2) is orthogonal to a root")
	}
}

// TestB3 checks the vector (1, 3, 2) of exr:rsys-regular.
func TestB3(t *testing.T) {
	pos, err := Positive(Closure(SimpleB(3)), NewVec(1, 1, 3, 2))
	if err != nil {
		t.Fatal(err)
	}
	want := []Vec{NewVec(1, 0, 1, -1), NewVec(1, -1, 0, 1), NewVec(1, 1, 0, 0)}
	if got := Simple(pos); !reflect.DeepEqual(keys(got), keys(want)) {
		t.Errorf("simple roots %v", keys(got))
	}
}

// TestPrint prints the table of exr:rsys-compute and checks it.
func TestPrint(t *testing.T) {
	for _, c := range []struct {
		name   string
		simple []Vec
		roots  int
		counts []int
	}{
		{"A_3", SimpleA(3), 12, []int{3, 2, 1}},
		{"B_3", SimpleB(3), 18, []int{3, 2, 2, 1, 1}},
		{"C_3", SimpleC(3), 18, []int{3, 2, 2, 1, 1}},
		{"D_4", SimpleD(4), 24, []int{4, 3, 3, 1, 1}},
	} {
		roots, counts := len(Closure(c.simple)), HeightCounts(c.simple)
		t.Logf("%s: %d roots, positive roots by height %v", c.name, roots, counts)
		if roots != c.roots || !reflect.DeepEqual(counts, c.counts) {
			t.Errorf("%s: want %d and %v", c.name, c.roots, c.counts)
		}
	}
}
