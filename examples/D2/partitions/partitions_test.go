package partitions

import (
	"slices"
	"testing"
)

// alg:ptid-euler-recurrence and thm:ptid-euler-recurrence: the recurrence
// agrees with the product for n <= 1000, and p(200) is MacMahon's value.
func TestNumbers(t *testing.T) {
	p, q := Numbers(1000), NumbersByParts(1000)
	for n := range p {
		if p[n].Cmp(q[n]) != 0 {
			t.Fatalf("p(%d): %v by the recurrence, %v by the product", n, p[n], q[n])
		}
	}
	want := map[int]string{
		5: "7", 8: "22", 15: "176", 100: "190569292", 200: "3972999029388",
		1000: "24061467864032622473692149727991",
	}
	for n, w := range want {
		if p[n].String() != w {
			t.Errorf("p(%d) = %v, want %s", n, p[n], w)
		}
	}
	for n := 0; n <= 30; n++ {
		if int64(len(All(n))) != p[n].Int64() {
			t.Fatalf("All(%d) has %d partitions", n, len(All(n)))
		}
	}
}

// thm:ptid-pentagonal and prop:ptid-franklin-involution: Franklin's map is a
// sign-reversing involution, and its fixed points are the exceptional
// partitions of the pentagonal numbers, with the sign (-1)^j.
func TestFranklin(t *testing.T) {
	for n := 0; n <= 40; n++ {
		signed := 0
		var fixed [][]int
		for _, lam := range All(n) {
			if !IsDistinct(lam) {
				continue
			}
			mu, moved := Franklin(lam)
			if !moved {
				fixed = append(fixed, lam)
				signed += 1 - 2*(len(lam)%2)
				continue
			}
			if !IsDistinct(mu) || sum(mu) != n || len(mu)-len(lam) != 1 && len(lam)-len(mu) != 1 {
				t.Fatalf("Franklin(%v) = %v", lam, mu)
			}
			if back, ok := Franklin(mu); !ok || !slices.Equal(back, lam) {
				t.Fatalf("Franklin(Franklin(%v)) = %v", lam, back)
			}
		}
		want := 0
		for j := -10; j <= 10; j++ {
			if Pentagonal(j) == n {
				want = 1 - 2*(abs(j)%2)
			}
		}
		if signed != want || len(fixed) != want*want {
			t.Fatalf("n = %d: fixed %v, signed count %d, want %d", n, fixed, signed, want)
		}
	}
}

// prop:ptid-k-regular and thm:ptid-glaisher: Glaisher's map is a bijection
// for k = 2, 3, 4 and n <= 30.
func TestGlaisher(t *testing.T) {
	for k := 2; k <= 4; k++ {
		for n := 0; n <= 30; n++ {
			nodiv, few := 0, 0
			for _, lam := range All(n) {
				if regular(lam, k) {
					few++
				}
				if !noneDivisible(lam, k) {
					continue
				}
				nodiv++
				mu := Glaisher(lam, k)
				if sum(mu) != n || !regular(mu, k) || !slices.Equal(GlaisherInverse(mu, k), lam) {
					t.Fatalf("k = %d: Glaisher(%v) = %v", k, lam, mu)
				}
			}
			if nodiv != few {
				t.Fatalf("k = %d, n = %d: %d and %d", k, n, nodiv, few)
			}
		}
	}
	got := Glaisher([]int{5, 5, 3, 3, 3, 1, 1, 1, 1, 1, 1}, 2)
	if !slices.Equal(got, []int{10, 6, 4, 3, 2}) {
		t.Errorf("fig:ptid-glaisher: %v", got)
	}
}

// thm:ptid-sylvester: Sylvester's map is a bijection from the odd to the
// distinct partitions, and the number of different parts is the number of
// runs of consecutive parts of the image.
func TestSylvester(t *testing.T) {
	for n := 0; n <= 40; n++ {
		seen := map[string]bool{}
		for _, lam := range All(n) {
			if !IsOdd(lam) {
				continue
			}
			d := Sylvester(lam)
			if sum(d) != n || !IsDistinct(d) || !slices.Equal(SylvesterInverse(d), lam) {
				t.Fatalf("Sylvester(%v) = %v", lam, d)
			}
			if runs(d) != len(slices.Compact(slices.Clone(lam))) {
				t.Fatalf("Sylvester(%v) = %v: runs", lam, d)
			}
			seen[key(d)] = true
		}
		for _, d := range All(n) {
			if IsDistinct(d) && !seen[key(d)] {
				t.Fatalf("%v is not an image", d)
			}
		}
	}
	if got := Sylvester([]int{7, 5, 5, 3, 1, 1}); !slices.Equal(got, []int{9, 6, 4, 2, 1}) {
		t.Errorf("fig:ptid-sylvester: %v", got)
	}
}

// thm:ptid-triple-product: Wright's map and its inverse, on all pairs of
// sets with sum(A) + sum(B) <= 16 and on all partitions of n <= 14.
func TestWright(t *testing.T) {
	// sets returns the sets of integers from lo to below - 1 with the sum at
	// most w, each in decreasing order.
	var sets func(lo, below, w int) [][]int
	sets = func(lo, below, w int) [][]int {
		out := [][]int{nil}
		for top := lo; top < below && top <= w; top++ {
			for _, rest := range sets(lo, top, w-top) {
				out = append(out, append([]int{top}, rest...))
			}
		}
		return out
	}
	count := map[[2]int]int{} // (k, weight) -> number of pairs
	for _, A := range sets(1, 17, 16) {
		for _, B := range sets(0, 17, 16) {
			w := sum(A) + sum(B)
			if w > 16 {
				continue
			}
			k, lam := Wright(A, B)
			if sum(lam)+k*(k+1)/2 != w || !decreasing(lam) {
				t.Fatalf("Wright(%v, %v) = %d, %v", A, B, k, lam)
			}
			A2, B2 := WrightInverse(k, lam)
			if !slices.Equal(A, A2) || !slices.Equal(B, B2) {
				t.Fatalf("Wright(%v, %v) = %d, %v comes back as %v, %v", A, B, k, lam, A2, B2)
			}
			count[[2]int{k, w}]++
		}
	}
	p := Numbers(16)
	for key, c := range count {
		k, w := key[0], key[1]
		if int64(c) != p[w-k*(k+1)/2].Int64() {
			t.Fatalf("k = %d, weight %d: %d pairs", k, w, c)
		}
	}
	for n := 0; n <= 14; n++ {
		for _, lam := range All(n) {
			for k := -5; k <= 5; k++ {
				A, B := WrightInverse(k, lam)
				k2, lam2 := Wright(A, B)
				if k2 != k || !slices.Equal(lam, lam2) {
					t.Fatalf("k = %d, %v: back %d, %v", k, lam, k2, lam2)
				}
			}
		}
	}
	if k, lam := Wright([]int{7, 5, 4, 1}, []int{3, 0}); k != 2 || !slices.Equal(lam, []int{6, 4, 3, 3, 1}) {
		t.Errorf("fig:ptid-triple-product: %d, %v", k, lam)
	}
}

// thm:ptid-rogers-ramanujan: the three counts agree for n <= 200.
func TestRogersRamanujan(t *testing.T) {
	for a := 0; a <= 1; a++ {
		s, g, m := RogersRamanujan(200, a)
		if !slices.Equal(s, g) || !slices.Equal(g, m) {
			t.Fatalf("a = %d: the counts differ", a)
		}
		if a == 0 && (g[9] != 5 || g[200] == 0) {
			t.Errorf("a = 0: %d partitions of 9", g[9])
		}
	}
	direct := 0
	for _, lam := range All(9) {
		ok := true
		for i := 1; i < len(lam); i++ {
			ok = ok && lam[i-1]-lam[i] >= 2
		}
		if ok {
			direct++
		}
	}
	if direct != 5 {
		t.Errorf("fig:ptid-rogers-ramanujan: %d", direct)
	}
}

func sum(lam []int) int {
	s := 0
	for _, a := range lam {
		s += a
	}
	return s
}

func abs(x int) int { return max(x, -x) }

func regular(lam []int, k int) bool { // no part k or more times
	for i := k - 1; i < len(lam); i++ {
		if lam[i] == lam[i-k+1] {
			return false
		}
	}
	return true
}

func noneDivisible(lam []int, k int) bool {
	for _, a := range lam {
		if a%k == 0 {
			return false
		}
	}
	return true
}

func runs(d []int) int {
	r := 0
	for i := range d {
		if i == 0 || d[i] != d[i-1]-1 {
			r++
		}
	}
	return r
}

func decreasing(lam []int) bool {
	for i := range lam {
		if lam[i] < 1 || i > 0 && lam[i] > lam[i-1] {
			return false
		}
	}
	return true
}

func key(d []int) string {
	b := make([]byte, 0, 3*len(d))
	for _, x := range d {
		b = append(b, byte(x), ',')
	}
	return string(b)
}
