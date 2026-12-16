package strings

// SuffixArray returns the start positions of the suffixes of s in lexicographic order,
// by prefix doubling with two passes of counting sort per round, in O(n log n) steps.
func SuffixArray(s string) []int {
	n := len(s)
	if n == 0 {
		return nil
	}
	sa := make([]int, n)
	rank := make([]int, n)
	tmp := make([]int, n)
	for i := range sa {
		sa[i] = i
		rank[i] = int(s[i]) + 1 // ranks start at 1; 0 stands for "past the end"
	}
	// region suffix-array
	for k := 1; ; k *= 2 {
		maxr := max(n, 256) + 1
		second := func(i int) int { // the rank of the second half, 0 if it is empty
			if i+k < n {
				return rank[i+k]
			}
			return 0
		}
		// radix sort as in Chapter 2: by the second key, then stably by the first
		sa = countingSort(sa, second, maxr)
		sa = countingSort(sa, func(i int) int { return rank[i] }, maxr)
		tmp[sa[0]] = 1
		for j := 1; j < n; j++ { // new ranks: equal pairs get equal ranks
			a, b := sa[j-1], sa[j]
			tmp[b] = tmp[a]
			if rank[a] != rank[b] || second(a) != second(b) {
				tmp[b]++
			}
		}
		copy(rank, tmp)
		if rank[sa[n-1]] == n { // all ranks distinct: done
			break
		}
	}
	// endregion suffix-array
	return sa
}

// countingSort sorts the items stably by key(x), with keys in 0, ..., r-1.
func countingSort(items []int, key func(int) int, r int) []int {
	cnt := make([]int, r+1)
	for _, x := range items {
		cnt[key(x)+1]++
	}
	for i := 1; i <= r; i++ {
		cnt[i] += cnt[i-1]
	}
	out := make([]int, len(items))
	for _, x := range items {
		out[cnt[key(x)]] = x
		cnt[key(x)]++
	}
	return out
}

// Search returns the range [lo, hi) of positions in sa whose suffixes start with p,
// by two binary searches with O(m log n) letter comparisons.
func Search(s string, sa []int, p string) (int, int) {
	// region sa-search
	less := func(i int) bool { // is the suffix at sa[i], cut to len(p), smaller than p?
		suf := s[sa[i]:]
		if len(suf) > len(p) {
			suf = suf[:len(p)]
		}
		return suf < p
	}
	lo, hi := 0, len(sa)
	for lo < hi { // the first suffix that is not smaller than p
		mid := (lo + hi) / 2
		if less(mid) {
			lo = mid + 1
		} else {
			hi = mid
		}
	}
	first := lo
	hi = len(sa)
	for lo < hi { // the first suffix that does not start with p
		mid := (lo + hi) / 2
		suf := s[sa[mid]:]
		if len(suf) >= len(p) && suf[:len(p)] == p {
			lo = mid + 1
		} else {
			hi = mid
		}
	}
	// endregion sa-search
	return first, lo
}

// Kasai returns lcp, where lcp[i] is the length of the longest common prefix of the
// suffixes at sa[i-1] and sa[i], for i >= 1, and lcp[0] = 0. It takes O(n) steps.
func Kasai(s string, sa []int) []int {
	n := len(s)
	rank := make([]int, n)
	for i, p := range sa {
		rank[p] = i
	}
	lcp := make([]int, n)
	// region kasai
	h := 0
	for i := 0; i < n; i++ { // the suffixes in the order of the text
		if rank[i] == 0 {
			h = 0
			continue
		}
		j := sa[rank[i]-1] // the suffix directly before s[i:] in the array
		for i+h < n && j+h < n && s[i+h] == s[j+h] {
			h++
		}
		lcp[rank[i]] = h
		if h > 0 {
			h-- // the lcp drops by at most one
		}
	}
	// endregion kasai
	return lcp
}

// DistinctSubstrings returns the number of distinct nonempty substrings of s.
func DistinctSubstrings(s string) int {
	n := len(s)
	sa := SuffixArray(s)
	total := n * (n + 1) / 2
	for _, l := range Kasai(s, sa) {
		total -= l
	}
	return total
}
