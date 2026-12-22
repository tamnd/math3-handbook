package weyl

import (
	"fmt"
	"math/rand"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/rootsys"
)

type system struct {
	name   string
	simple []rootsys.Vec
	order  int // the order of the Weyl group
	h      int // the Coxeter number
}

// systems lists every type of rank at most 8, with the orders of prop:wgrp-classical and the table of Section 8.8.
func systems() []system {
	s := []system{
		{"G_2", rootsys.SimpleG2(), 12, 6}, {"F_4", rootsys.SimpleF4(), 1152, 12},
		{"E_6", rootsys.SimpleE(6), 51840, 12}, {"E_7", rootsys.SimpleE(7), 2903040, 18},
		{"E_8", rootsys.SimpleE(8), 696729600, 30},
	}
	fact := 1
	for n := 1; n <= 8; n++ {
		fact *= n
		s = append(s, system{fmt.Sprint("A_", n), rootsys.SimpleA(n), fact * (n + 1), n + 1})
		if n >= 2 {
			s = append(s, system{fmt.Sprint("B_", n), rootsys.SimpleB(n), fact << n, 2 * n},
				system{fmt.Sprint("C_", n), rootsys.SimpleC(n), fact << n, 2 * n})
		}
		if n >= 3 {
			s = append(s, system{fmt.Sprint("D_", n), rootsys.SimpleD(n), fact << (n - 1), 2*n - 2})
		}
	}
	return s
}

func TestOrders(t *testing.T) {
	for _, s := range systems() {
		a := Pairings(s.simple)
		if got := Order(a); got != s.order {
			t.Errorf("%s: order %d, want %d (%v)", s.name, got, s.order, Chain(a))
		}
	}
	if got, want := Chain(Pairings(rootsys.SimpleE(8))), []int{240, 56, 27, 16, 10, 3, 2, 2}; !reflect.DeepEqual(got, want) {
		t.Errorf("E_8: orbits %v, want %v", got, want)
	}
	if got, want := Chain(Pairings(rootsys.SimpleF4())), []int{24, 8, 3, 2}; !reflect.DeepEqual(got, want) {
		t.Errorf("F_4: orbits %v, want %v", got, want)
	}
}

// TestRegularOrbit counts the elements in a second way, as the points of the orbit of a regular vector.
func TestRegularOrbit(t *testing.T) {
	for _, s := range systems() {
		if s.order > 6000 {
			continue
		}
		total := 0
		for _, n := range LengthCounts(Pairings(s.simple)) {
			total += n
		}
		if total != s.order {
			t.Errorf("%s: the orbit of a regular vector has %d points, want %d", s.name, total, s.order)
		}
	}
}

func TestLengthCounts(t *testing.T) {
	for _, c := range []struct {
		name   string
		simple []rootsys.Vec
		want   []int
	}{
		{"A_2", rootsys.SimpleA(2), []int{1, 2, 2, 1}},
		{"B_2", rootsys.SimpleB(2), []int{1, 2, 2, 2, 1}},
		{"G_2", rootsys.SimpleG2(), []int{1, 2, 2, 2, 2, 2, 1}},
		{"A_3", rootsys.SimpleA(3), []int{1, 3, 5, 6, 5, 3, 1}},
	} {
		if got := LengthCounts(Pairings(c.simple)); !reflect.DeepEqual(got, c.want) {
			t.Errorf("%s: counts %v, want %v", c.name, got, c.want)
		}
	}
}

// TestLength compares the count of negative images with the number of steps of the search, for random words.
func TestLength(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, s := range systems() {
		if s.order > 2000 {
			continue
		}
		a := Pairings(s.simple)
		pos := Positive(a)
		p := make([]int, len(a))
		for j := range p {
			p[j] = 1
		}
		orbit, steps := Orbit(a, p, len(a))
		at := map[string]int{}
		for i, q := range orbit {
			at[fmt.Sprint(q)] = steps[i]
		}
		for n := 0; n < 100; n++ {
			word, q := make([]int, rng.Intn(25)), p
			for i := range word {
				word[i] = rng.Intn(len(a))
			}
			for i := len(word) - 1; i >= 0; i-- {
				q = Reflect(a, q, word[i])
			}
			if got, want := Length(a, pos, word), at[fmt.Sprint(q)]; got != want {
				t.Fatalf("%s: word %v has length %d, want %d", s.name, word, got, want)
			}
		}
	}
}

// TestCoxeter checks h and 2N = l h for every type of rank at most 8, and that the order of the simple reflections does
// not change h in some random cases.
func TestCoxeter(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, s := range systems() {
		a := Pairings(s.simple)
		h := CoxeterNumber(a)
		if h != s.h {
			t.Errorf("%s: h = %d, want %d", s.name, h, s.h)
		}
		if n := len(Positive(a)); 2*n != len(a)*h {
			t.Errorf("%s: N = %d and h = %d", s.name, n, h)
		}
		for n := 0; n < 20; n++ {
			if got := ElementOrder(a, rng.Perm(len(a))); got != h {
				t.Errorf("%s: another order of the reflections gives %d, not %d", s.name, got, h)
			}
		}
	}
}

// TestRelations checks the orders 2, 3, 4, 6 of the products of two simple reflections.
func TestRelations(t *testing.T) {
	order := map[int]int{0: 2, 1: 3, 2: 4, 3: 6}
	for _, s := range systems() {
		a := Pairings(s.simple)
		for i := range a {
			for j := range a {
				if i != j && ElementOrder(a, []int{i, j}) != order[a[i][j]*a[j][i]] {
					t.Errorf("%s: wrong order of s_%d s_%d", s.name, i+1, j+1)
				}
			}
		}
	}
}

// TestLongest checks that the element of largest length sends every positive root to a negative one, and finds the types
// in which it is -1.
func TestLongest(t *testing.T) {
	minus := map[string]bool{"A_1": true, "B_2": true, "G_2": true, "D_4": true, "F_4": true, "E_7": true, "E_8": true,
		"A_2": false, "A_3": false, "D_3": false, "D_5": false, "E_6": false}
	for _, s := range systems() {
		want, ok := minus[s.name]
		if !ok {
			continue
		}
		a := Pairings(s.simple)
		word := longest(a)
		pos := Positive(a)
		if len(word) != len(pos) || Length(a, pos, word) != len(pos) {
			t.Errorf("%s: the word has %d letters, want %d", s.name, len(word), len(pos))
		}
		got := true
		for i := range a {
			b := make([]int, len(a))
			b[i] = 1
			got = got && Apply(a, word, b)[i] == -1
		}
		if got != want {
			t.Errorf("%s: w_0 = -1 is %v", s.name, got)
		}
	}
}

// longest walks from the fundamental chamber to the opposite one. It reflects while some <v, a_i> is positive.
func longest(a [][]int) []int {
	p := make([]int, len(a))
	for j := range p {
		p[j] = 1
	}
	var word []int
	for moved := true; moved; {
		moved = false
		for i := range p {
			if p[i] > 0 {
				p, moved = Reflect(a, p, i), true
				word = append([]int{i}, word...)
			}
		}
	}
	return word
}

// TestE8Roots shows that the orbit of the point (0, ..., 0, 1) for E_8 consists of the 240 roots.
func TestE8Roots(t *testing.T) {
	a := Pairings(rootsys.SimpleE(8))
	orbit, _ := Orbit(a, []int{0, 0, 0, 0, 0, 0, 0, 1}, 8)
	points := map[string]bool{}
	for _, p := range orbit {
		points[fmt.Sprint(p)] = true
	}
	roots := map[string]bool{}
	for _, b := range Positive(a) {
		p, q := make([]int, 8), make([]int, 8)
		for j := range p {
			for i := range b {
				p[j] += b[i] * a[i][j]
			}
			q[j] = -p[j]
		}
		roots[fmt.Sprint(p)], roots[fmt.Sprint(q)] = true, true
	}
	if len(points) != 240 || !reflect.DeepEqual(points, roots) {
		t.Errorf("%d points and %d roots", len(points), len(roots))
	}
}

// TestSigns generates all roots of each type from the simple roots. It fails if a root has coefficients of both signs,
// or if the number of the roots is not l times the Coxeter number.
func TestSigns(t *testing.T) {
	for _, s := range systems() {
		a := Pairings(s.simple)
		var roots [][]int
		found := map[string]bool{}
		add := func(b []int) {
			if k := fmt.Sprint(b); !found[k] {
				found[k] = true
				roots = append(roots, b)
			}
		}
		for i := range a {
			b := make([]int, len(a))
			b[i] = 1
			add(b)
		}
		for n := 0; n < len(roots); n++ {
			plus, minus := false, false
			for _, x := range roots[n] {
				plus, minus = plus || x > 0, minus || x < 0
			}
			if plus == minus {
				t.Fatalf("%s: the root %v does not have one sign", s.name, roots[n])
			}
			for i := range a {
				add(Apply(a, []int{i}, roots[n]))
			}
		}
		if len(roots) != len(a)*s.h {
			t.Errorf("%s: %d roots, want %d", s.name, len(roots), len(a)*s.h)
		}
	}
}
