// Package surfaces computes with words of polygons, the closed surfaces of
// G5 Chapter 5. A word is written as a string: a lower case letter is an
// edge read along its arrow and the upper case letter is an edge read
// against it, so "abAB" is the torus a b a^-1 b^-1. Each letter occurs
// exactly twice. Classes, Euler and Orientable find the vertex classes, the
// Euler characteristic V - E + 1 and the type of a word (alg:cw-word), and
// NormalForm reduces a word to S^2, M_g or N_h by the moves of the
// classification proof (alg:cw-normal-form).
package surfaces

import (
	"fmt"
	"strings"
)

// Word is a word of a polygon. The letter x is x+1 and its inverse is
// -(x+1), as in package freegroup.
type Word []int

// Parse reads a word from a string of the letters a to z and A to Z, and
// checks that each letter occurs exactly twice and that the word has length
// at least 2.
func Parse(s string) (Word, error) {
	w := make(Word, 0, len(s))
	for _, r := range s {
		switch {
		case r >= 'a' && r <= 'z':
			w = append(w, int(r-'a')+1)
		case r >= 'A' && r <= 'Z':
			w = append(w, -(int(r-'A') + 1))
		default:
			return nil, fmt.Errorf("surfaces: %q is not a letter", r)
		}
	}
	if err := w.Check(); err != nil {
		return nil, err
	}
	return w, nil
}

// MustParse is Parse for words that are known to be valid.
func MustParse(s string) Word {
	w, err := Parse(s)
	if err != nil {
		panic(err)
	}
	return w
}

// Check reports an error unless w has length at least 2 and each letter
// occurs exactly twice.
func (w Word) Check() error {
	if len(w) < 2 {
		return fmt.Errorf("surfaces: word of length %d", len(w))
	}
	count := map[int]int{}
	for _, x := range w {
		count[abs(x)]++
	}
	for x, n := range count {
		if n != 2 {
			return fmt.Errorf("surfaces: letter %d occurs %d times", x, n)
		}
	}
	return nil
}

// String writes the word with the letters of Parse. Letters after z are
// written as x27, X27 and so on.
func (w Word) String() string {
	var b strings.Builder
	for _, x := range w {
		switch {
		case x > 0 && x <= 26:
			b.WriteByte(byte('a' + x - 1))
		case x < 0 && x >= -26:
			b.WriteByte(byte('A' - x - 1))
		case x > 0:
			fmt.Fprintf(&b, "x%d", x)
		default:
			fmt.Fprintf(&b, "X%d", -x)
		}
	}
	return b.String()
}

func abs(x int) int {
	if x < 0 {
		return -x
	}
	return x
}

// positions returns the two positions of each letter.
func (w Word) positions() map[int][2]int {
	pos := map[int][2]int{}
	seen := map[int]bool{}
	for i, x := range w {
		p := pos[abs(x)]
		if seen[abs(x)] {
			p[1] = i
		} else {
			p[0] = i
			seen[abs(x)] = true
		}
		pos[abs(x)] = p
	}
	return pos
}

// Classes returns the vertex class of each vertex v_0, ..., v_{k-1} of the
// polygon, numbered 0, 1, ... in the order of first appearance. The edge i
// runs from v_i to v_{i+1} in the order of reading, and its arrow starts at
// v_i when w[i] > 0 and at v_{i+1} when w[i] < 0.
func (w Word) Classes() []int {
	k := len(w)
	parent := make([]int, k)
	for i := range parent {
		parent[i] = i
	}
	var find func(int) int
	find = func(x int) int {
		for parent[x] != x {
			parent[x] = parent[parent[x]]
			x = parent[x]
		}
		return x
	}
	ends := func(i int) (int, int) {
		if w[i] > 0 {
			return i, (i + 1) % k
		}
		return (i + 1) % k, i
	}
	for _, p := range w.positions() {
		s1, t1 := ends(p[0])
		s2, t2 := ends(p[1])
		parent[find(s1)] = find(s2)
		parent[find(t1)] = find(t2)
	}
	label := map[int]int{}
	cls := make([]int, k)
	for i := range cls {
		r := find(i)
		if _, ok := label[r]; !ok {
			label[r] = len(label)
		}
		cls[i] = label[r]
	}
	return cls
}

// Vertices returns the number V of vertex classes.
func (w Word) Vertices() int {
	n := 0
	for _, c := range w.Classes() {
		if c+1 > n {
			n = c + 1
		}
	}
	return n
}

// Euler returns the Euler characteristic V - E + 1 of the word.
func (w Word) Euler() int {
	return w.Vertices() - len(w)/2 + 1
}

// Orientable reports whether each letter occurs once with each exponent.
func (w Word) Orientable() bool {
	for _, p := range w.positions() {
		if w[p[0]] == w[p[1]] {
			return false
		}
	}
	return true
}

// Surface is a closed surface of the list: S^2 (Orientable with Genus 0),
// M_g (Orientable with Genus g >= 1) or N_h (not Orientable, Genus h >= 1).
type Surface struct {
	Orientable bool
	Genus      int
}

func (s Surface) String() string {
	switch {
	case s.Orientable && s.Genus == 0:
		return "S^2"
	case s.Orientable:
		return fmt.Sprintf("M_%d", s.Genus)
	default:
		return fmt.Sprintf("N_%d", s.Genus)
	}
}

// Classify names the surface of w from its type and its Euler
// characteristic: chi = 2 - 2g for M_g and chi = 2 - h for N_h.
func (w Word) Classify() Surface {
	chi := w.Euler()
	if w.Orientable() {
		return Surface{true, (2 - chi) / 2}
	}
	return Surface{false, 2 - chi}
}

func rotate(w Word, i int) Word {
	k := len(w)
	i = ((i % k) + k) % k
	r := make(Word, 0, k)
	r = append(r, w[i:]...)
	return append(r, w[:i]...)
}

func inverse(w Word) Word {
	r := make(Word, len(w))
	for i, x := range w {
		r[len(w)-1-i] = -x
	}
	return r
}

func concat(parts ...Word) Word {
	var r Word
	for _, p := range parts {
		r = append(r, p...)
	}
	return r
}

func (w Word) fresh() int {
	m := 0
	for _, x := range w {
		if abs(x) > m {
			m = abs(x)
		}
	}
	return m + 1
}

// Cancel removes a pair x x^-1 of neighbours, cyclically, if the word has
// length at least 4. It reports whether it found one.
func Cancel(w Word) (Word, bool) {
	k := len(w)
	if k < 4 {
		return w, false
	}
	for i := 0; i < k; i++ {
		if w[i] == -w[(i+1)%k] {
			return rotate(w, i)[2:], true
		}
	}
	return w, false
}

// Twisted applies x A x B -> y y A B^-1 to the twisted pair of the letter
// x, for a new letter y.
func Twisted(w Word, x int) Word {
	p := w.positions()[abs(x)]
	r := rotate(w, p[0])
	j := p[1] - p[0]
	y := w.fresh()
	return concat(Word{y, y}, r[1:j], inverse(r[j+1:]))
}

// Handle applies a P b Q a^-1 R b^-1 S -> c d c^-1 d^-1 R Q P S, where the
// word starts with a at position i and b is the letter at position j.
func Handle(w Word, i, j int) Word {
	r := rotate(w, i)
	k := len(w)
	a, b := abs(r[0]), abs(w[j])
	pa := w.positions()[a]
	ja := (pa[0] + pa[1] - i - i + k + k) % k // the other position of a in r
	pb := w.positions()[b]
	jb, kb := (pb[0]-i+k)%k, (pb[1]-i+k)%k
	if jb > kb {
		jb, kb = kb, jb
	}
	c := w.fresh()
	d := c + 1
	return concat(Word{c, d, -c, -d}, r[ja+1:kb], r[jb+1:ja], r[1:jb], r[kb+1:])
}

// VertexMove cuts off the triangle of the two edges at the vertex i and
// pastes it on the other edge of the letter of w[i-1]. It needs that the
// vertices i and i+1 are in different classes and that w[i-1] and w[i] are
// different letters. The class of vertex i loses one corner and the class
// of vertex i+1 gains one.
func VertexMove(w Word, i int) Word {
	r := rotate(w, i-1)
	a, b := r[0], r[1]
	c := w.fresh()
	R := concat(Word{c}, r[2:])
	idx := 0
	for t, x := range R {
		if abs(x) == abs(a) {
			idx = t
		}
	}
	x1, x2 := R[1:idx], R[idx+1:]
	if R[idx] == -a {
		return concat(Word{b, -c}, x2, Word{c}, x1)
	}
	return concat(x2, Word{c}, x1, Word{c, -b})
}

// Step records one move of NormalForm.
type Step struct {
	Move string
	Word Word
}

func twistedPair(w Word, x int) bool {
	p := w.positions()[x]
	return w[p[0]] == w[p[1]]
}

// handleLetters returns the letters of the blocks c d c^-1 d^-1.
func handleLetters(w Word) map[int]bool {
	k := len(w)
	done := map[int]bool{}
	if k < 4 {
		return done
	}
	for i := 0; i < k; i++ {
		a, b, c, d := w[i], w[(i+1)%k], w[(i+2)%k], w[(i+3)%k]
		if abs(a) != abs(b) && c == -a && d == -b {
			done[abs(a)] = true
			done[abs(b)] = true
		}
	}
	return done
}

// NormalForm reduces w by the moves of the proof of thm:cw-classification
// and returns the reduced word, renamed to a a^-1, to a b a^-1 b^-1 c d
// c^-1 d^-1 ... or to a a b b ..., with the list of moves.
func NormalForm(w Word) (Word, []Step) {
	var steps []Step
	add := func(m string) { steps = append(steps, Step{m, w}) }
	for {
		if v, ok := Cancel(w); ok {
			w = v
			add("cancel")
			continue
		}
		if len(w) == 2 {
			break
		}
		if w.Vertices() > 1 {
			w = vertexStep(w)
			add("vertex")
			continue
		}
		if x, ok := looseTwisted(w); ok {
			w = Twisted(w, x)
			add("twisted")
			continue
		}
		if i, j, ok := looseHandle(w); ok {
			w = Handle(w, i, j)
			add("handle")
			continue
		}
		if v, ok := mixed(w); ok {
			w = v
			add("mixed")
			continue
		}
		break
	}
	return rename(w), steps
}

// vertexStep picks the class with the fewest corners and moves one of them.
func vertexStep(w Word) Word {
	cls := w.Classes()
	k := len(w)
	count := map[int]int{}
	for _, c := range cls {
		count[c]++
	}
	p := cls[0]
	for c, n := range count {
		if n < count[p] || (n == count[p] && c < p) {
			p = c
		}
	}
	for i := 0; i < k; i++ {
		if cls[i] == p && cls[(i+1)%k] != p {
			return VertexMove(w, i)
		}
	}
	panic("surfaces: no vertex move")
}

func looseTwisted(w Word) (int, bool) {
	k := len(w)
	for i, x := range w {
		p := w.positions()[abs(x)]
		if p[0] == i && w[p[0]] == w[p[1]] {
			d := p[1] - p[0]
			if d != 1 && d != k-1 {
				return abs(x), true
			}
		}
	}
	return 0, false
}

func looseHandle(w Word) (int, int, bool) {
	done := handleLetters(w)
	pos := w.positions()
	for i, x := range w {
		a := abs(x)
		p := pos[a]
		if p[0] != i || done[a] || twistedPair(w, a) {
			continue
		}
		for j := p[0] + 1; j < p[1]; j++ {
			b := abs(w[j])
			if b == a || done[b] || twistedPair(w, b) {
				continue
			}
			q := pos[b]
			if (q[0] > p[0] && q[0] < p[1]) != (q[1] > p[0] && q[1] < p[1]) {
				return i, j, true
			}
		}
	}
	return 0, 0, false
}

// mixed turns x x a b a^-1 b^-1 into three twisted pairs, by one twisted
// move read backward and three twisted moves (prop:cw-three-crosscaps).
func mixed(w Word) (Word, bool) {
	k := len(w)
	if k < 6 {
		return w, false
	}
	for _, u := range []Word{w, inverse(w)} {
		for i := 0; i < k; i++ {
			r := rotate(u, i)
			if r[0] == r[1] && abs(r[2]) != abs(r[3]) && r[4] == -r[2] && r[5] == -r[3] {
				x, a, b := r[0], r[2], r[3]
				v := concat(Word{x, a, b, x}, inverse(r[4:]))
				v = Twisted(v, a)
				v = Twisted(v, b)
				v = Twisted(v, x)
				return v, true
			}
		}
	}
	return w, false
}

// rename writes a word in normal form with the letters a, b, c, ...
func rename(w Word) Word {
	s := w.Classify()
	var r Word
	switch {
	case s.Orientable && s.Genus == 0:
		r = Word{1, -1}
	case s.Orientable:
		for g := 0; g < s.Genus; g++ {
			a, b := 2*g+1, 2*g+2
			r = append(r, a, b, -a, -b)
		}
	default:
		for h := 1; h <= s.Genus; h++ {
			r = append(r, h, h)
		}
	}
	return r
}

// IsNormal reports whether w, up to a cyclic shift, an inversion and a
// renaming, has the shape a a^-1, or consists of blocks c d c^-1 d^-1, or of
// blocks x x.
func IsNormal(w Word) bool {
	k := len(w)
	if k == 2 {
		return true
	}
	for _, u := range []Word{w, inverse(w)} {
		for i := 0; i < k; i++ {
			r := rotate(u, i)
			twisted, handles := true, k%4 == 0
			for t := 0; t < k; t += 2 {
				if r[t] != r[t+1] {
					twisted = false
				}
			}
			for t := 0; handles && t < k; t += 4 {
				if abs(r[t]) == abs(r[t+1]) || r[t+2] != -r[t] || r[t+3] != -r[t+1] {
					handles = false
				}
			}
			if twisted || handles {
				return true
			}
		}
	}
	return false
}

// Words returns all words with n pairs whose letters first occur in the
// order a, b, c, ... and with the exponent +1. There are (2n-1)!! 2^n of
// them.
func Words(n int) []Word {
	var out []Word
	var rec func(w Word, next int, open []int)
	rec = func(w Word, next int, open []int) {
		if len(w) == 2*n {
			out = append(out, append(Word(nil), w...))
			return
		}
		if next <= n {
			rec(append(w, next), next+1, append(append([]int(nil), open...), next))
		}
		for t, x := range open {
			rest := append(append([]int(nil), open[:t]...), open[t+1:]...)
			rec(append(w, x), next, rest)
			rec(append(w, -x), next, rest)
		}
	}
	rec(Word{}, 1, nil)
	return out
}
