package aft

import (
	"math/rand"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F6/galois"
	"github.com/tamnd/math3-handbook/examples/G1/finitetop"
)

// subsets returns the subsets of {0, ..., n-1} as bit masks, ordered by
// inclusion.
func subsets(n int) *galois.Poset {
	return galois.New(1<<n, func(a, b int) bool { return a&^b == 0 })
}

// TestClosure takes each of the 29 topologies on 3 points. The inclusion
// of the closed sets into all subsets preserves meets, and its left
// adjoint, the meet of each comma set, is the closure.
func TestClosure(t *testing.T) {
	P := subsets(3)
	count := 0
	finitetop.Each(3, func(s finitetop.Space) bool {
		count++
		var closed []int
		for a := 0; a < 8; a++ {
			if s.IsOpen(s.Complement(uint32(a))) {
				closed = append(closed, a)
			}
		}
		Q := galois.New(len(closed), func(i, j int) bool { return closed[i]&^closed[j] == 0 })
		G := closed // G sends the i-th closed set to itself
		if !PreservesMeets(P, Q, G) {
			t.Fatalf("the inclusion of the closed sets does not preserve meets")
		}
		F, ok := LeftAdjoint(P, Q, G)
		if !ok {
			t.Fatalf("no left adjoint for the closed sets %v", closed)
		}
		F2, ok := galois.LeftAdjoint(P, Q, G)
		if !ok {
			t.Fatalf("galois finds no left adjoint for %v", closed)
		}
		for a := 0; a < 8; a++ {
			if closed[F[a]] != int(s.Closure(uint32(a))) || F[a] != F2[a] {
				t.Fatalf("closure of %03b: got %03b, want %03b", a, closed[F[a]], s.Closure(uint32(a)))
			}
			var comma []int // the comma set of a, as a preorder
			for i, c := range closed {
				if a&^c == 0 {
					comma = append(comma, i)
				}
			}
			T := galois.New(len(comma), func(i, j int) bool { return Q.Leq[comma[i]][comma[j]] })
			all := make([]int, len(comma))
			for i := range all {
				all[i] = i
			}
			m, ok := Initial(T, all)
			if !ok || comma[m] != F[a] {
				t.Fatalf("the initial object of the comma set of %03b is wrong", a)
			}
		}
		return true
	})
	if count != 29 {
		t.Fatalf("got %d topologies on 3 points, want 29", count)
	}
}

// TestMeets takes random monotone maps from the subsets of {0, 1, 2} to
// the chain 0 < 1 < 2 < 3. A map has a left adjoint exactly when it
// preserves meets, and the meet formula agrees with the least element of
// Chapter 6.
func TestMeets(t *testing.T) {
	P := galois.New(4, func(a, b int) bool { return a <= b })
	Q := subsets(3)
	r := rand.New(rand.NewSource(7))
	with, without := 0, 0
	for trial := 0; trial < 3000; trial++ {
		G := make([]int, 8)
		for y := range G {
			G[y] = r.Intn(4)
		}
		if !galois.Monotone(Q, P, G) {
			continue
		}
		F, ok := LeftAdjoint(P, Q, G)
		F2, ok2 := galois.LeftAdjoint(P, Q, G)
		if ok != ok2 || ok != PreservesMeets(P, Q, G) {
			t.Fatalf("G = %v: meet formula %v, least element %v", G, ok, ok2)
		}
		if ok {
			with++
			for x := range F {
				if F[x] != F2[x] {
					t.Fatalf("G = %v: F(%d) = %d, want %d", G, x, F[x], F2[x])
				}
			}
		} else {
			without++
		}
	}
	if with == 0 || without == 0 {
		t.Fatalf("the trials found %d maps with and %d without a left adjoint", with, without)
	}
}

// TestInitialFails checks that Initial rejects a set that is not weakly
// initial, and a poset with two minimal elements.
func TestInitialFails(t *testing.T) {
	V := galois.New(3, func(a, b int) bool { return a == b || b == 2 }) // 0, 1 < 2
	if _, ok := Initial(V, []int{0}); ok {
		t.Fatalf("{0} is not weakly initial, since 1 is above no element of it")
	}
	if _, ok := Initial(V, []int{0, 1}); ok {
		t.Fatalf("the meet of 0 and 1 does not exist")
	}
	if _, ok := Initial(subsets(2), []int{1, 2}); ok {
		t.Fatalf("{1, 2} is not weakly initial: no element of it lies below the empty set")
	}
	if m, ok := Initial(subsets(2), []int{0, 3}); !ok || m != 0 {
		t.Fatalf("got %d, want the empty set", m)
	}
}

// TestS3 lists the subgroups of S_3 that the maps from a 1-set and from a
// 2-set generate.
func TestS3(t *testing.T) {
	G := Sym(3)
	if len(G.Elems) != 6 {
		t.Fatalf("|S_3| = %d", len(G.Elems))
	}
	cases := []struct {
		k     int
		sizes []int // the orders of the subgroups, sorted
		maps  map[int]int
	}{
		{1, []int{1, 2, 2, 2, 3}, map[int]int{1: 1, 2: 1, 3: 2}},
		{2, []int{1, 2, 2, 2, 3, 6}, map[int]int{1: 1, 2: 3, 3: 8, 6: 18}},
	}
	for _, c := range cases {
		subs, count := SolutionSet(G, c.k)
		var sizes []int
		total := 0
		for i, h := range subs {
			sizes = append(sizes, len(h))
			total += count[i]
			if count[i] != c.maps[len(h)] {
				t.Errorf("k = %d: %d maps generate a subgroup of order %d, want %d", c.k, count[i], len(h), c.maps[len(h)])
			}
		}
		sort.Ints(sizes)
		if len(sizes) != len(c.sizes) {
			t.Fatalf("k = %d: got subgroups of orders %v, want %v", c.k, sizes, c.sizes)
		}
		for i := range sizes {
			if sizes[i] != c.sizes[i] {
				t.Fatalf("k = %d: got subgroups of orders %v, want %v", c.k, sizes, c.sizes)
			}
		}
		want := 1
		for i := 0; i < c.k; i++ {
			want *= 6
		}
		if total != want {
			t.Fatalf("k = %d: %d maps, want %d", c.k, total, want)
		}
	}
}

// TestS4 checks that the 576 maps from a 2-set to S_4 generate subgroups
// whose orders divide 24, and that 2 elements generate S_4 itself.
func TestS4(t *testing.T) {
	subs, count := SolutionSet(Sym(4), 2)
	total, full := 0, false
	for i, h := range subs {
		total += count[i]
		if 24%len(h) != 0 {
			t.Fatalf("a subgroup of order %d", len(h))
		}
		if len(h) == 24 {
			full = true
		}
	}
	if total != 576 || !full {
		t.Fatalf("total %d, S_4 generated: %v", total, full)
	}
}
