package kolm

import (
	"strings"

	"github.com/tamnd/math3-handbook/examples/F5/tm"
)

// Crossings runs the machine m on w for at most limit steps and returns
// the crossing sequences: for each boundary b, between the cells b − 1 and
// b, the states that m enters as its head crosses b, in order. It also
// returns the number of steps. Each step crosses one boundary.
func Crossings(m *tm.Machine, w string, limit int) (map[int][]string, int) {
	c := m.StartConfig(w)
	seqs := map[int][]string{}
	t := 0
	for t < limit {
		h := c.Head
		if !m.Step(&c) {
			break
		}
		b := max(h, c.Head)
		seqs[b] = append(seqs[b], c.State)
		t++
	}
	return seqs, t
}

// PalWord is the palindrome x 0^(2|x|) x reversed, of length 4|x|.
func PalWord(x string) string {
	r := []byte(x)
	for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {
		r[i], r[j] = r[j], r[i]
	}
	return x + strings.Repeat("0", 2*len(x)) + string(r)
}
