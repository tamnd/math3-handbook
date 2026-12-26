package coding

import "math"

// Model counts the bytes that follow each context of k bytes. Each count
// starts at 1, so each byte can always be coded.
type Model struct {
	k    int
	seen map[string]*[256]uint64
}

const limit = 1 << 16 // the largest sum of the counts of a context

func NewModel(k int) *Model {
	return &Model{k, map[string]*[256]uint64{}}
}

// Counts returns the counts for the byte after the given past.
func (m *Model) Counts(past []byte) *[256]uint64 {
	key := string(past[max(0, len(past)-m.k):])
	c := m.seen[key]
	if c == nil {
		c = new([256]uint64)
		for i := range c {
			c[i] = 1
		}
		m.seen[key] = c
	}
	return c
}

// Learn raises the count of the byte x by step, and halves all counts of the
// context if their sum gets too large.
func Learn(c *[256]uint64, x byte, step uint64) {
	c[x] += step
	s := uint64(0)
	for _, v := range c {
		s += v
	}
	if s > limit {
		for i := range c {
			c[i] = (c[i] + 1) / 2
		}
	}
}

// Compress codes a text of bytes with a model of order k that learns from the
// letters before each place.
func Compress(text []byte, k int, step uint64) []byte {
	e, m := NewEncoder(32), NewModel(k)
	for i, x := range text {
		c := m.Counts(text[:i])
		s := Sums(c[:])
		e.Add(s[x], c[x], s[256])
		Learn(c, x, step)
	}
	return e.Finish()
}

// Expand reads a text of n bytes back.
func Expand(digits []byte, n, k int, step uint64) []byte {
	d, m := NewDecoder(32, digits), NewModel(k)
	text := make([]byte, 0, n)
	for len(text) < n {
		c := m.Counts(text)
		x := byte(d.Next(Sums(c[:])))
		text = append(text, x)
		Learn(c, x, step)
	}
	return text
}

// ContextEntropy returns the entropy of a byte of the text given the k bytes
// before it, for the frequencies in the text, and the number of contexts.
func ContextEntropy(text []byte, k int) (bits float64, contexts int) {
	pair, one := map[string]float64{}, map[string]float64{}
	for i := k; i < len(text); i++ {
		pair[string(text[i-k:i+1])]++
		one[string(text[i-k:i])]++
	}
	for key, n := range pair {
		bits += n * math.Log2(one[key[:k]]/n)
	}
	return bits / float64(len(text)-k), len(one)
}
