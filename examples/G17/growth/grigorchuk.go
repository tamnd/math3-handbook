package growth

// region word

// IsOne says whether the word w in a, b, c, d is 1 in Grigorchuk's group.
func IsOne(w string) bool {
	w = Reduce(w)
	if len(w) < 2 {
		return w == ""
	}
	odd, w0, w1 := Split(w)
	return odd == 0 && IsOne(w0) && IsOne(w1)
}

// endregion

// Name gives equal numbers to two words in a, b, c, d exactly if they are
// equal in Grigorchuk's group. The words 1, a, b, c, d have the numbers 0
// to 4. The map names is the memory of the program.
func Name(w string, names map[[3]int]int) int {
	if len(names) == 0 {
		names[[3]int{0, 0, 0}] = 0 // 1 = (1, 1)
		names[[3]int{1, 0, 0}] = 1 // a
		names[[3]int{0, 1, 3}] = 2 // b = (a, c)
		names[[3]int{0, 1, 4}] = 3 // c = (a, d)
		names[[3]int{0, 0, 2}] = 4 // d = (1, b)
	}
	w = Reduce(w)
	switch w {
	case "":
		return 0
	case "a", "b", "c", "d":
		return int(w[0]-'a') + 1
	}
	odd, w0, w1 := Split(w)
	key := [3]int{odd, Name(w0, names), Name(w1, names)}
	if _, known := names[key]; !known {
		names[key] = len(names)
	}
	return names[key]
}

// Split writes w = (w0, w1) or w = (w0, w1)a. The number odd is 0 or 1.
func Split(w string) (odd int, w0, w1 string) {
	left := map[rune]string{'b': "a", 'c': "a"}
	right := map[rune]string{'b': "c", 'c': "d", 'd': "b"}
	for _, u := range w {
		switch {
		case u == 'a':
			odd = 1 - odd
		case odd == 0:
			w0, w1 = w0+left[u], w1+right[u]
		default: // the letter stands between two letters a
			w0, w1 = w0+right[u], w1+left[u]
		}
	}
	return odd, w0, w1
}

// Reduce uses a^2 = b^2 = c^2 = d^2 = bcd = 1 until the letter a and the letters b, c, d take turns.
func Reduce(w string) string {
	var r []byte
	for i := 0; i < len(w); i++ {
		u := w[i]
		for u != 0 {
			if len(r) == 0 || (r[len(r)-1] == 'a') != (u == 'a') {
				r = append(r, u)
				break
			}
			v := r[len(r)-1]
			r = r[:len(r)-1]
			if u == v {
				break
			}
			u = byte('b' + 'c' + 'd' - int(u) - int(v)) // two different letters of b, c, d give the third
		}
	}
	return string(r)
}

// Elements returns, for each length up to n, one shortest word for each element of Grigorchuk's group of this length.
func Elements(n int, names map[[3]int]int) [][]string {
	seen := map[int]bool{0: true}
	list := [][]string{{""}}
	for k := 1; k <= n; k++ {
		var next []string
		for _, w := range list[k-1] {
			for _, s := range []string{"a", "b", "c", "d"} {
				v := Reduce(w + s)
				if len(v) != k {
					continue
				}
				if g := Name(v, names); !seen[g] {
					seen[g] = true
					next = append(next, v)
				}
			}
		}
		list = append(list, next)
	}
	return list
}

// Order returns the order of w, if it is at most limit, and 0 otherwise.
func Order(w string, limit int, names map[[3]int]int) int {
	v := ""
	for k := 1; k <= limit; k++ {
		v = Reduce(v + w)
		if Name(v, names) == 0 {
			return k
		}
	}
	return 0
}
