package greedy

import "container/heap"

// node is a tree of the Huffman forest with its total frequency.
type node struct {
	freq        int
	letter      int // the letter of a leaf, or -1
	left, right *node
}

type forest []*node

func (h forest) Len() int { return len(h) }
func (h forest) Less(i, j int) bool {
	if h[i].freq != h[j].freq {
		return h[i].freq < h[j].freq
	}
	return h[i].letter > h[j].letter // a fixed rule for ties
}
func (h forest) Swap(i, j int) { h[i], h[j] = h[j], h[i] }
func (h *forest) Push(x any)   { *h = append(*h, x.(*node)) }
func (h *forest) Pop() any {
	old := *h
	t := old[len(old)-1]
	*h = old[:len(old)-1]
	return t
}

// Huffman returns the codeword of each letter of a Huffman code for the frequencies f,
// as strings of 0 and 1, and the cost, the sum of f[i] times the length of codeword i.
func Huffman(f []int) ([]string, int) {
	if len(f) == 1 {
		return []string{"0"}, f[0]
	}
	// region huffman
	h := &forest{}
	for i, fi := range f {
		heap.Push(h, &node{freq: fi, letter: i})
	}
	for h.Len() > 1 { // merge the two trees of least frequency
		x := heap.Pop(h).(*node)
		y := heap.Pop(h).(*node)
		heap.Push(h, &node{freq: x.freq + y.freq, letter: -1, left: x, right: y})
	}
	// endregion huffman
	code := make([]string, len(f))
	var walk func(t *node, w string)
	walk = func(t *node, w string) {
		if t.left == nil {
			code[t.letter] = w
			return
		}
		walk(t.left, w+"0")
		walk(t.right, w+"1")
	}
	walk((*h)[0], "")
	cost := 0
	for i, w := range code {
		cost += f[i] * len(w)
	}
	return code, cost
}
