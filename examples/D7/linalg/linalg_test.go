package linalg

import (
	"math/bits"
	"testing"
)

func TestRank(t *testing.T) {
	// J - I has rank n over F_2 for n even, and n - 1 for n odd. Modulo a prime p its rank is n - 1 when p divides n - 1.
	for n := 2; n <= 12; n++ {
		m := make([][]int, n)
		words := make([]uint64, n)
		for i := range m {
			m[i] = make([]int, n)
			for j := range m[i] {
				if i != j {
					m[i][j] = 1
					words[i] |= 1 << j
				}
			}
		}
		for _, p := range []int{2, 3, 5, 7, 1000003} {
			want := n
			if (n-1)%p == 0 {
				want = n - 1
			}
			if got := RankMod(m, p); got != want {
				t.Errorf("n = %d, p = %d: rank %d, want %d", n, p, got, want)
			}
		}
		if RankTwo(words) != RankMod(m, 2) {
			t.Errorf("n = %d: the two rank functions differ", n)
		}
	}
	if RankMod(nil, 5) != 0 || RankTwo(nil) != 0 || RankMod([][]int{{4, 8}, {-2, 6}}, 2) != 0 {
		t.Error("small cases")
	}
}

func TestClubs(t *testing.T) {
	// The rows are n = 1, ..., 6: odd sizes with even intersections, even with even, odd with odd, even with odd.
	for n := 1; n <= 6; n++ {
		got := [4]int{len(Clubs(n, 1, 0)), len(Clubs(n, 0, 0)), len(Clubs(n, 1, 1)), len(Clubs(n, 0, 1))}
		want := [4]int{n, 1 << (n / 2), 1 << ((n - 1) / 2), n - 1 + n%2}
		if got != want {
			t.Errorf("n = %d: %v, want %v", n, got, want)
		}
		if RankTwo(Clubs(n, 1, 0)) != n {
			t.Errorf("n = %d: the vectors of the odd clubs are dependent", n)
		}
	}
}

func TestInclusion(t *testing.T) {
	// All triples of a 5-set: f(x) = (x-1)(x-2) = 2 binom(x,2) - 2 binom(x,1) + 2, and the combination is 2 I.
	fam := Subsets(5, 3)
	coef := []int{2, -2, 2}
	sum := make([][]int, len(fam))
	for i := range sum {
		sum[i] = make([]int, len(fam))
	}
	for i, c := range coef {
		for _, row := range Inclusion(5, i, fam) {
			for a := range fam {
				for b := range fam {
					sum[a][b] += c * row[a] * row[b]
				}
			}
		}
	}
	for a := range fam {
		for b := range fam {
			if a == b && sum[a][b] != 2 || a != b && sum[a][b] != 0 {
				t.Fatalf("entry %d %d is %d", a, b, sum[a][b])
			}
		}
	}
	// The matrix of i-subsets and k-subsets has full rank binom(n, i) over Q for i <= k <= n-i. The rank modulo a large
	// prime is a lower bound for it.
	for n := 2; n <= 8; n++ {
		for k := 1; k <= n; k++ {
			for i := 0; i <= k && i <= n-k; i++ {
				m := Inclusion(n, i, Subsets(n, k))
				if RankMod(m, 1000003) != len(m) {
					t.Errorf("n = %d, i = %d, k = %d", n, i, k)
				}
			}
		}
	}
	if r := RankMod(Inclusion(5, 2, fam), 2); r != 6 {
		t.Errorf("pairs in triples of a 5-set modulo 2: rank %d", r)
	}
}

func TestRamsey(t *testing.T) {
	v, adj := RamseyGraph()
	non := make([]uint64, len(adj))
	for i := range adj {
		non[i] = (1<<len(adj) - 1) &^ adj[i] &^ (1 << i)
	}
	c, d := MaxClique(adj), MaxClique(non)
	if len(v) != 56 || bits.OnesCount64(c) != 7 || bits.OnesCount64(d) != 8 {
		t.Errorf("%d vertices, clique %d, independent set %d", len(v), bits.OnesCount64(c), bits.OnesCount64(d))
	}
}

func TestBorsuk(t *testing.T) {
	want := map[int64][2]int64{2: {5, 27}, 3: {9, 65}, 5: {24, 189}, 7: {68, 377}, 11: {549, 945},
		13: {1562, 1325}, 17: {12660, 2277}}
	for p, w := range want {
		if Dimension(p).Int64() != w[1] {
			t.Errorf("p = %d: dimension %v", p, Dimension(p))
		}
		if m := Parts(p).Int64(); m != w[0] {
			t.Errorf("p = %d: %d parts", p, m)
		}
	}
}

func TestCube(t *testing.T) {
	for n, want := range map[int]int{2: 4, 3: 4, 4: 8, 5: 16, 6: 16} {
		if s, a, b := CubeTwoDistance(n); s != want || n >= 4 && (a != 2 || b != 4) {
			t.Errorf("n = %d: %d points, distances %d and %d", n, s, a, b)
		}
	}
}

func TestWeakSaturation(t *testing.T) {
	binom2 := func(n int) int { return n * (n - 1) / 2 }
	for r := 3; r <= 5; r++ {
		for n := r; n <= 6; n++ {
			if m, g := WeakSaturation(n, r); m != binom2(n)-binom2(n-r+2) || !Complete(Close(g, r)) {
				t.Errorf("n = %d, r = %d: %d edges", n, r, m)
			}
		}
	}
	// The square of the path 1, ..., 6: edges between vertices at distance 1 or 2.
	g := make([]uint64, 6)
	for u := range 6 {
		for v := range 6 {
			if d := u - v; d == 1 || d == 2 || d == -1 || d == -2 {
				g[u] |= 1 << v
			}
		}
	}
	if !Complete(Close(g, 4)) {
		t.Error("square of the path")
	}
}
