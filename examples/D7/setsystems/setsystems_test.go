package setsystems

import (
	"math"
	"math/bits"
	"slices"
	"testing"
)

func TestColex(t *testing.T) {
	want := []Set{Of(1, 2, 3), Of(1, 2, 4), Of(1, 3, 4), Of(2, 3, 4), Of(1, 2, 5), Of(1, 3, 5), Of(2, 3, 5), Of(1, 4, 5),
		Of(2, 4, 5), Of(3, 4, 5)}
	if got := First(10, 3); !slices.Equal(got, want) {
		t.Fatalf("first ten triples: %v", got)
	}
	for k := 1; k <= 5; k++ {
		for i, s := range First(min(300, 62*k), k) {
			if s.Size() != k || Place(s) != i {
				t.Fatalf("k = %d: set %v at place %d has Place %d", k, s.Elems(), i, Place(s))
			}
		}
	}
	if Place(Of(2, 4, 7)) != 24 || Place(Of(2, 4, 6)) != 14 {
		t.Fatal("places of 247 and 246")
	}
}

func TestCascade(t *testing.T) {
	for k := 1; k <= 5; k++ {
		for m := 1; m <= min(400, 62*k); m++ {
			a := Cascade(m, k)
			sum := 0
			for i, x := range a {
				if x < k-i || k-i < 1 || i > 0 && x >= a[i-1] {
					t.Fatalf("cascade of %d for k = %d: %v", m, k, a)
				}
				sum += Binom(x, k-i)
			}
			if sum != m {
				t.Fatalf("cascade of %d for k = %d: %v", m, k, a)
			}
			first := First(m, k)
			shadow := Shadow(first)
			if k > 1 && !slices.Equal(shadow, First(Bound(m, k), k-1)) || k == 1 && len(shadow) != 1 {
				t.Fatalf("shadow of the first %d sets of size %d", m, k)
			}
		}
	}
	if !slices.Equal(Cascade(15, 3), []int{5, 3, 2}) || Bound(15, 3) != 14 {
		t.Fatal("m = 15")
	}
	if !slices.Equal(Cascade(100, 4), []int{8, 6, 5}) || Bound(100, 4) != 76 {
		t.Fatalf("m = 100: %v %d", Cascade(100, 4), Bound(100, 4))
	}
}

// The theorem of Kruskal and Katona for every family of triples of [5] and every family of pairs of [6].
func TestKruskalKatona(t *testing.T) {
	for _, c := range []struct{ n, k int }{{5, 3}, {5, 2}, {5, 4}, {6, 2}} {
		all := First(Binom(c.n, c.k), c.k)
		for mask := 1; mask < 1<<uint(len(all)); mask++ {
			var f []Set
			for i, s := range all {
				if mask>>uint(i)&1 == 1 {
					f = append(f, s)
				}
			}
			size := len(Shadow(f))
			if size < Bound(len(f), c.k) {
				t.Fatalf("family %v of [%d] has shadow %d", f, c.n, size)
			}
			g := Shift(f, 1, 3)
			if len(g) != len(f) || len(Shadow(g)) > size {
				t.Fatalf("shift of %v", f)
			}
		}
	}
}

func TestCompress(t *testing.T) {
	f := []Set{Of(2, 3), Of(2, 4), Of(3, 4)}
	if g := Compress(f, 4); !slices.Equal(g, []Set{Of(1, 2), Of(1, 3), Of(2, 3)}) {
		t.Fatalf("compressed triangle: %v", g)
	}
	h := []Set{Of(1, 4, 5), Of(2, 4, 6), Of(1, 2, 3)}
	if g := Shift(h, 1, 2); Common(h) != 0 || Common(g) != Of(1) || len(g) != 3 {
		t.Fatalf("shift of %v: %v", h, g)
	}
}

func TestChains(t *testing.T) {
	for n := 0; n <= 12; n++ {
		chains := Chains(n)
		if len(chains) != Binom(n, n/2) {
			t.Fatalf("n = %d: %d chains", n, len(chains))
		}
		seen := map[Set]bool{}
		for _, c := range chains {
			if c[0].Size()+c[len(c)-1].Size() != n {
				t.Fatalf("n = %d: chain %v is not symmetric", n, c)
			}
			for i, s := range c {
				if seen[s] || i > 0 && (s&c[i-1] != c[i-1] || s.Size() != c[i-1].Size()+1) {
					t.Fatalf("n = %d: chain %v", n, c)
				}
				seen[s] = true
			}
		}
		if len(seen) != 1<<uint(n) {
			t.Fatalf("n = %d: %d sets", n, len(seen))
		}
	}
}

// Every family on [4]: more than the sum of the binomials binom(4, i) for i < d forces a shattered set of size d, a
// family shatters at least as many sets as it has members, and at most |A| log |A| / 2 edges lie inside.
func TestTraces(t *testing.T) {
	for f := 1; f < 1<<16; f++ {
		var family []Set
		for s := 0; s < 16; s++ {
			if f>>uint(s)&1 == 1 {
				family = append(family, Set(s))
			}
		}
		count := Shattered(family, 4)
		total, below := 0, 0
		for d := 0; d <= 4; d++ {
			if len(family) > below && count[d] == 0 {
				t.Fatalf("%v shatters no set of size %d", family, d)
			}
			below += Binom(4, d)
			total += count[d]
		}
		if total < len(family) {
			t.Fatalf("%v shatters %d sets", family, total)
		}
		m, e := float64(len(family)), float64(EdgesInside(family))
		if e > m*math.Log2(m)/2+1e-9 {
			t.Fatalf("%v has %v edges", family, e)
		}
		cube := bits.OnesCount(uint(len(family))) == 1 && math.Abs(e-m*math.Log2(m)/2) < 1e-9
		if cube != subcube(family) {
			t.Fatalf("equality for %v", family)
		}
		g := Down(family, 3)
		if EdgesInside(g) < EdgesInside(family) {
			t.Fatalf("down-shift of %v", family)
		}
		after := Shattered(g, 4)
		for d := range after {
			if after[d] > count[d] {
				t.Fatalf("down-shift of %v shatters more", family)
			}
		}
	}
}

func subcube(family []Set) bool {
	low, high := ^Set(0), Set(0)
	for _, s := range family {
		low, high = low&s, high|s
	}
	return len(family) == 1<<uint((high&^low).Size())
}

func TestIntersecting(t *testing.T) {
	for _, c := range []struct{ n, k, size, number, stars int }{
		{4, 2, 3, 8, 4}, {5, 2, 4, 5, 5}, {6, 2, 5, 6, 6}, {6, 3, 10, 1024, 6}, {7, 3, 15, 7, 7},
	} {
		number, stars := 0, 0
		MaximalIntersecting(c.n, c.k, c.size, func(f []Set) {
			if len(f) > c.size {
				t.Fatalf("(%d, %d): family of %d sets", c.n, c.k, len(f))
			}
			number++
			if Common(f) != 0 {
				stars++
			}
		})
		if number != c.number || stars != c.stars {
			t.Fatalf("(%d, %d): %d families, %d stars", c.n, c.k, number, stars)
		}
	}
	bySize, byDegree := map[int]int{}, map[int]int{}
	MaximalIntersecting(7, 3, 0, func(f []Set) {
		if Common(f) == 0 {
			bySize[len(f)]++
			if len(f) == 13 {
				byDegree[slices.Max(degrees(f, 7))]++
			}
		}
	})
	t.Log("maximal families of triples of [7] without a common element, by size:", bySize)
	if bySize[13] != 175 || bySize[14] != 0 || bySize[15] != 0 {
		t.Fatalf("Hilton-Milner for (7, 3): %v", bySize)
	}
	// The form with one element in 12 members, and the form with three elements in 9 members each.
	if byDegree[12] != 140 || byDegree[9] != 35 {
		t.Fatalf("the two forms for (7, 3): %v", byDegree)
	}
	small := 7
	for size := range bySize {
		small = min(small, size)
	}
	if small != 7 || bySize[7] != 30 {
		t.Fatalf("the smallest maximal families for (7, 3): %v", bySize)
	}
}

func degrees(family []Set, n int) []int {
	d := make([]int, n)
	for _, s := range family {
		for _, x := range s.Elems() {
			d[x-1]++
		}
	}
	return d
}

// The 1024 maximal intersecting families of triples of [6] have 13 types, and 12 of them have all degrees equal to 5.
func TestTypes(t *testing.T) {
	left := map[int]bool{}
	regular := 0
	MaximalIntersecting(6, 3, 10, func(f []Set) {
		key := 0
		for _, s := range f {
			key |= 1 << uint(Place(s))
		}
		left[key] = true
		if d := degrees(f, 6); slices.Min(d) == 5 && slices.Max(d) == 5 {
			regular++
		}
	})
	if len(left) != 1024 || regular != 12 {
		t.Fatalf("%d families, %d regular", len(left), regular)
	}
	perms := renamings(First(20, 3))
	types := 0
	for f := range left {
		types++
		for _, p := range perms {
			delete(left, image(f, p))
		}
	}
	if types != 13 {
		t.Fatalf("%d types", types)
	}
}

// renamings lists, for each permutation of [6], the places to which it moves the triples.
func renamings(triples []Set) [][20]int {
	var perms [][20]int
	var name []int
	var rec func()
	rec = func() {
		if len(name) == 6 {
			var p [20]int
			for i, s := range triples {
				e := s.Elems()
				p[i] = Place(Of(name[e[0]-1], name[e[1]-1], name[e[2]-1]))
			}
			perms = append(perms, p)
			return
		}
		for x := 1; x <= 6; x++ {
			if !slices.Contains(name, x) {
				name = append(name, x)
				rec()
				name = name[:len(name)-1]
			}
		}
	}
	rec()
	return perms
}

// image moves the family with the bits f by the renaming p.
func image(f int, p [20]int) int {
	g := 0
	for s := uint(f); s != 0; s &= s - 1 {
		g |= 1 << uint(p[bits.TrailingZeros(s)])
	}
	return g
}

// The families of m triples of [6] with the smallest shadow, up to a new naming of the elements: there is one exactly
// when the cascade of m ends above the index 1, or m is one less than a number binom(a, 3).
func TestEquality(t *testing.T) {
	triples, pairs := First(20, 3), First(15, 2)
	index := map[Set]int{}
	for i, s := range triples {
		index[s] = i
	}
	for i, s := range pairs {
		index[s] = i
	}
	below := make([]uint32, 20)
	for i, s := range triples {
		for u := s; u != 0; u &= u - 1 {
			below[i] |= 1 << uint(index[s&^(u&-u)])
		}
	}
	perms := renamings(triples)
	shadow := make([]uint32, 1<<20)
	seen := make([]bool, 1<<20)
	classes := make([]int, 21)
	for f := 1; f < 1<<20; f++ {
		low := bits.TrailingZeros(uint(f))
		shadow[f] = shadow[f&(f-1)] | below[low]
		m := bits.OnesCount(uint(f))
		if seen[f] || bits.OnesCount32(shadow[f]) != Bound(m, 3) {
			continue
		}
		classes[m]++
		for _, p := range perms {
			seen[image(f, p)] = true
		}
	}
	t.Log("classes of families of m triples with the smallest shadow:", classes[1:])
	for m := 1; m <= 20; m++ {
		one := len(Cascade(m, 3)) < 3 || m == 3 || m == 9 || m == 19
		if one != (classes[m] == 1) {
			t.Fatalf("m = %d: %d classes", m, classes[m])
		}
	}
}
