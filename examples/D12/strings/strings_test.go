package strings

import (
	"math/rand"
	"slices"
	"sort"
	gostrings "strings"
	"testing"
)

func randString(r *rand.Rand, n, sigma int) string {
	b := make([]byte, n)
	for i := range b {
		b[i] = byte('a' + r.Intn(sigma))
	}
	return string(b)
}

// allIndex lists every occurrence of p in t with strings.Index.
func allIndex(t, p string) []int {
	var occ []int
	for s := 0; s+len(p) <= len(t); s++ {
		if k := gostrings.Index(t[s:], p); k < 0 {
			break
		} else {
			s += k
			occ = append(occ, s)
		}
	}
	return occ
}

func TestMatchers(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for it := 0; it < 3000; it++ {
		sigma := 1 + r.Intn(3)
		txt := randString(r, r.Intn(60), sigma)
		p := randString(r, 1+r.Intn(6), sigma)
		want := allIndex(txt, p)
		got1, c1 := Naive(txt, p)
		got2, c2 := KMP(txt, p)
		got3, _ := RabinKarp(txt, p, uint64(2+r.Intn(Mod-3)))
		got4, _ := RabinKarp(txt, p, 1) // a bad base: many false candidates, still correct
		for _, g := range [][]int{got1, got2, got3, got4} {
			if !slices.Equal(g, want) {
				t.Fatalf("%q in %q: got %v want %v", p, txt, g, want)
			}
		}
		if c2 > 2*len(txt) {
			t.Fatalf("KMP made %d comparisons on n = %d", c2, len(txt))
		}
		if c1 > len(txt)*len(p) {
			t.Fatalf("naive made %d comparisons", c1)
		}
	}
}

func TestPrefixFunction(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for it := 0; it < 2000; it++ {
		p := randString(r, 1+r.Intn(20), 1+r.Intn(3))
		pi := PrefixFunction(p)
		for q := 1; q <= len(p); q++ {
			best := 0
			for k := q - 1; k > 0; k-- {
				if p[:k] == p[q-k:q] {
					best = k
					break
				}
			}
			if pi[q] != best {
				t.Fatalf("pi(%q)[%d] = %d, want %d", p, q, pi[q], best)
			}
		}
		var per []int
		for d := 1; d <= len(p); d++ {
			ok := true
			for i := 0; i+d < len(p); i++ {
				ok = ok && p[i] == p[i+d]
			}
			if ok {
				per = append(per, d)
			}
		}
		if got := Periods(p); !slices.Equal(got, per) {
			t.Fatalf("periods of %q: %v want %v", p, got, per)
		}
	}
	if got := PrefixFunction("ababaca")[1:]; !slices.Equal(got, []int{0, 0, 1, 2, 3, 0, 1}) {
		t.Fatalf("pi(ababaca) = %v", got)
	}
}

func TestSuffixArray(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	check := func(s string) {
		sa := SuffixArray(s)
		want := make([]int, len(s))
		for i := range want {
			want[i] = i
		}
		sort.Slice(want, func(a, b int) bool { return s[want[a]:] < s[want[b]:] })
		if !slices.Equal(sa, want) {
			t.Fatalf("SA(%q) = %v want %v", s, sa, want)
		}
		lcp := Kasai(s, sa)
		for i := 1; i < len(s); i++ {
			a, b := s[sa[i-1]:], s[sa[i]:]
			h := 0
			for h < len(a) && h < len(b) && a[h] == b[h] {
				h++
			}
			if lcp[i] != h {
				t.Fatalf("lcp(%q)[%d] = %d want %d", s, i, lcp[i], h)
			}
		}
		seen := map[string]bool{}
		for i := 0; i < len(s); i++ {
			for j := i + 1; j <= len(s); j++ {
				seen[s[i:j]] = true
			}
		}
		if DistinctSubstrings(s) != len(seen) {
			t.Fatalf("distinct substrings of %q", s)
		}
		for it := 0; it < 5; it++ {
			p := randString(r, 1+r.Intn(3), 3)
			lo, hi := Search(s, sa, p)
			var got []int
			for _, x := range sa[lo:hi] {
				got = append(got, x)
			}
			sort.Ints(got)
			if !slices.Equal(got, allIndex(s, p)) {
				t.Fatalf("search %q in %q: %v", p, s, got)
			}
		}
	}
	check("banana")
	check("")
	check("a")
	for it := 0; it < 1500; it++ {
		check(randString(r, r.Intn(40), 1+r.Intn(3)))
	}
	if got := SuffixArray("banana$"); !slices.Equal(got, []int{6, 5, 3, 1, 0, 4, 2}) {
		t.Fatalf("SA(banana$) = %v", got)
	}
	if DistinctSubstrings("abab") != 7 {
		t.Fatal("abab")
	}
}
