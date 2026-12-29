// Package winding has the programs of F11 Chapter 8. It computes the winding number of a word in the loop of the
// circle by the walk of the universal cover, and compares it with the total turning angle of a loop drawn in the
// plane. It reduces words in the loops of a bouquet of circles, counts the reduced words, and transports points
// along words in a family of finite sets over a bouquet, given by one permutation for each loop.
//
// A finite model shows examples. It proves no theorem of type theory.
package winding

import "math"

// region wind

// Walk returns the walk of a word in the loop of the circle through the integers. The word is a list of nonzero
// exponents: 3 stands for loop^3 and -5 for loop^-5. Each letter loop moves one step up by succ, and each letter
// loop^-1 one step down by pred. The walk starts at 0 and lists the integer after each letter.
func Walk(word []int) []int {
	walk := []int{0}
	z := 0
	for _, e := range word {
		step := 1
		if e < 0 {
			step, e = -1, -e
		}
		for i := 0; i < e; i++ {
			z += step
			walk = append(walk, z)
		}
	}
	return walk
}

// Wind returns the winding number of a word in the loop of the circle: the end of its walk.
func Wind(word []int) int {
	w := Walk(word)
	return w[len(w)-1]
}

// endregion

// region angle

// Polygon draws a word in the loop of the circle as a closed polygon on the unit circle of the plane. Each letter
// loop^1 or loop^-1 goes once around the circle, counterclockwise or clockwise, in k straight steps.
func Polygon(word []int, k int) [][2]float64 {
	pts := [][2]float64{{1, 0}}
	for _, e := range word {
		dir := 1.0
		if e < 0 {
			dir, e = -1, -e
		}
		for i := 0; i < e; i++ {
			for j := 1; j <= k; j++ {
				t := dir * 2 * math.Pi * float64(j) / float64(k)
				pts = append(pts, [2]float64{math.Cos(t), math.Sin(t)})
			}
		}
	}
	return pts
}

// TurningNumber returns the total angle, divided by 2 pi, that a closed polygon turns around the origin. Each edge
// adds the angle from one vertex to the next, taken in the interval (-pi, pi]. The polygon must avoid the origin, and
// each edge must turn by less than pi.
func TurningNumber(pts [][2]float64) float64 {
	sum := 0.0
	for i := 1; i < len(pts); i++ {
		a := math.Atan2(pts[i][1], pts[i][0]) - math.Atan2(pts[i-1][1], pts[i-1][0])
		for a > math.Pi {
			a -= 2 * math.Pi
		}
		for a <= -math.Pi {
			a += 2 * math.Pi
		}
		sum += a
	}
	return sum / (2 * math.Pi)
}

// endregion

// region reduce

// Letter is a letter of a word in the loops of a bouquet: the loop number Gen, or its inverse if Inv is true.
type Letter struct {
	Gen int
	Inv bool
}

// Partner returns the letter with the same loop and the other sign.
func (x Letter) Partner() Letter { return Letter{x.Gen, !x.Inv} }

// Sigma is the map sigma_x of the chapter. It deletes the last letter of the reduced word w if that letter is the
// partner of x, and appends x otherwise. The result is a new slice.
func Sigma(x Letter, w []Letter) []Letter {
	n := len(w)
	if n > 0 && w[n-1] == x.Partner() {
		return append([]Letter(nil), w[:n-1]...)
	}
	return append(append([]Letter(nil), w...), x)
}

// Reduce returns the reduced form of a word. It applies Sigma for the letters of the word in turn, from the empty
// word, and it also returns each step.
func Reduce(word []Letter) ([]Letter, [][]Letter) {
	var w []Letter
	steps := [][]Letter{w}
	for _, x := range word {
		w = Sigma(x, w)
		steps = append(steps, w)
	}
	return w, steps
}

// IsReduced reports whether no letter of the word stands next to its partner.
func IsReduced(word []Letter) bool {
	for i := 1; i < len(word); i++ {
		if word[i] == word[i-1].Partner() {
			return false
		}
	}
	return true
}

// CountReduced returns the number of reduced words of length n in the loops 0, ..., gens-1, found by listing them.
func CountReduced(gens, n int) int {
	var count func(last *Letter, left int) int
	count = func(last *Letter, left int) int {
		if left == 0 {
			return 1
		}
		c := 0
		for g := 0; g < gens; g++ {
			for _, inv := range []bool{false, true} {
				x := Letter{g, inv}
				if last != nil && x == last.Partner() {
					continue
				}
				c += count(&x, left-1)
			}
		}
		return c
	}
	return count(nil, n)
}

// endregion

// region perms

// Transport moves the point p of the fiber {0, ..., n-1} along a word in the loops of a bouquet. The family has the
// permutation perms[g] along the loop g, so the letter g sends p to perms[g][p], and its inverse undoes this. The
// letters act from left to right, as transport along a concatenation does.
func Transport(perms [][]int, word []Letter, p int) int {
	for _, x := range word {
		if !x.Inv {
			p = perms[x.Gen][p]
			continue
		}
		for q, r := range perms[x.Gen] {
			if r == p {
				p = q
				break
			}
		}
	}
	return p
}

// Components returns the number of connected components of the total space of the family: the number of orbits of
// the points {0, ..., n-1} under the permutations.
func Components(perms [][]int, n int) int {
	parent := make([]int, n)
	for i := range parent {
		parent[i] = i
	}
	var find func(int) int
	find = func(i int) int {
		for parent[i] != i {
			i = parent[i]
		}
		return i
	}
	comps := n
	for _, pi := range perms {
		for p, q := range pi {
			a, b := find(p), find(q)
			if a != b {
				parent[a] = b
				comps--
			}
		}
	}
	return comps
}

// endregion
