package permgroup

import "github.com/tamnd/math3-handbook/examples/A3/perm"

// MinimalBlock returns the smallest block that contains the points x and y,
// for the transitive group that gens generate (alg:prim-minimal-block). The
// answer is the whole system: class[u] == class[v] exactly when u and v lie in
// the same block, and class[u] is a point of the block of u.
func MinimalBlock(gens []perm.Perm, x, y int) (class []int) {
	class = make([]int, len(gens[0]))
	for i := range class {
		class[i] = i
	}
	find := func(u int) int {
		for class[u] != u {
			class[u] = class[class[u]] // halve the path
			u = class[u]
		}
		return u
	}
	// region minimalblock
	queue := [][2]int{{x, y}}
	class[find(y)] = find(x)
	for len(queue) > 0 {
		u, v := queue[0][0], queue[0][1]
		queue = queue[1:]
		for _, s := range gens {
			if a, b := find(s[u]), find(s[v]); a != b {
				class[b] = a // join the classes of s(u) and s(v)
				queue = append(queue, [2]int{s[u], s[v]})
			}
		}
	}
	// endregion
	for i := range class {
		class[i] = find(i)
	}
	return class
}

// Block returns the points of the class of x.
func Block(class []int, x int) []int {
	var b []int
	for y, c := range class {
		if c == class[x] {
			b = append(b, y)
		}
	}
	return b
}

// Primitive reports whether the group that gens generate is primitive. It
// looks for a block that contains 0 and one more point.
func Primitive(gens []perm.Perm) bool {
	n := len(gens[0])
	if n < 2 || len(Orbit(gens, 0)) < n {
		return false
	}
	for y := 1; y < n; y++ {
		if len(Block(MinimalBlock(gens, 0, y), 0)) < n {
			return false
		}
	}
	return true
}

// OnBlocks returns the action of g on the blocks of a system, which are
// numbered in the order of their smallest points.
func OnBlocks(g perm.Perm, class []int) perm.Perm {
	number := map[int]int{}
	var point []int
	for x, c := range class {
		if _, ok := number[c]; !ok {
			number[c] = len(number)
			point = append(point, x)
		}
	}
	p := make(perm.Perm, len(point))
	for i, x := range point {
		p[i] = number[class[g[x]]]
	}
	return p
}
