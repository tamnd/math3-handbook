package cubic

// A Class is the class (d; m1, ..., m6) of a curve on the blown-up plane.
type Class [7]int

// Dot returns the product of two classes. It is 1 if two of the lines meet.
func Dot(a, b Class) int {
	s := a[0] * b[0]
	for i := 1; i < 7; i++ {
		s -= a[i] * b[i]
	}
	return s
}

// Classes returns the classes a1, ..., a6, b1, ..., b6, c12, c13, ..., c56.
func Classes() []Class {
	var a, b, c []Class
	for i := 1; i < 7; i++ {
		x, y := Class{}, Class{2, 1, 1, 1, 1, 1, 1}
		x[i], y[i] = -1, 0
		a, b = append(a, x), append(b, y)
		for j := i + 1; j < 7; j++ {
			z := Class{1}
			z[i], z[j] = 1, 1
			c = append(c, z)
		}
	}
	return append(append(a, b...), c...)
}

// region config

// Families counts the sets of n lines in which each two have the product d:
// triangles for n = 3 and d = 1, sixes for n = 6 and d = 0.
func Families(lines []Class, n, d int) int {
	if n == 0 {
		return 1
	}
	count := 0
	for i, x := range lines {
		var rest []Class
		for _, y := range lines[i+1:] {
			if Dot(x, y) == d {
				rest = append(rest, y)
			}
		}
		count += Families(rest, n-1, d)
	}
	return count
}

// endregion

// Reflect returns the class s(v) of the symmetry that exchanges a1 and c23.
func Reflect(v Class) Class {
	t := v[0] - v[1] - v[2] - v[3]
	for i := range 4 {
		v[i] += t
	}
	return v
}

// Group returns the number of the permutations of the 27 lines that the
// permutations of 1, ..., 6 and Reflect generate.
func Group() int {
	lines := Classes()
	index := map[Class]int{}
	for i, v := range lines {
		index[v] = i
	}
	type perm [27]uint8
	of := func(m func(Class) Class) (p perm) {
		for i, v := range lines {
			p[i] = uint8(index[m(v)])
		}
		return p
	}
	gens := []perm{
		of(Reflect),
		of(func(v Class) Class { v[1], v[2] = v[2], v[1]; return v }),
		of(func(v Class) Class { return Class{v[0], v[2], v[3], v[4], v[5], v[6], v[1]} }),
	}
	one := of(func(v Class) Class { return v })
	seen, todo := map[perm]bool{one: true}, []perm{one}
	for len(todo) > 0 {
		p := todo[len(todo)-1]
		todo = todo[:len(todo)-1]
		for _, g := range gens {
			var q perm
			for i := range q {
				q[i] = g[p[i]]
			}
			if !seen[q] {
				seen[q] = true
				todo = append(todo, q)
			}
		}
	}
	return len(seen)
}

// DoubleSixes counts the pairs of sixes in which each line of one six meets
// five lines of the other one.
func DoubleSixes() int {
	lines := Classes()
	var sixes [][]Class
	var grow func(six, rest []Class)
	grow = func(six, rest []Class) {
		if len(six) == 6 {
			sixes = append(sixes, append([]Class(nil), six...))
			return
		}
		for i, x := range rest {
			var next []Class
			for _, y := range rest[i+1:] {
				if Dot(x, y) == 0 {
					next = append(next, y)
				}
			}
			grow(append(six, x), next)
		}
	}
	grow(nil, lines)
	five := func(a, b []Class) bool {
		for _, x := range a {
			n := 0
			for _, y := range b {
				if Dot(x, y) == 1 {
					n++
				}
			}
			if n != 5 {
				return false
			}
		}
		return true
	}
	n := 0
	for i, a := range sixes {
		for _, b := range sixes[i+1:] {
			if five(a, b) && five(b, a) {
				n++
			}
		}
	}
	return n
}
