// Package games holds the programs of C9 Chapter 1: letter counts, the index
// of coincidence and the period of a Vigenère text (alg:secd-coincidence), the
// best distinguisher of two finite laws (alg:secd-distinguish), and the
// amplification of a guess by a majority vote (alg:secd-majority). The ciphers
// here are broken on purpose. For real data use the package crypto and its
// subpackages of the Go standard library.
package games

import (
	"math"
	"math/big"
)

// Text is the plaintext of the chapter.
const Text = "A merchant in Lisbon wrote to his brother in a secret alphabet of his own. " +
	"He was sure that nobody could read his plans, because there are more alphabets " +
	"than grains of sand on all the coasts of the world. A rival copied one page while " +
	"the messenger was asleep. She did not try any alphabet at all. She counted how " +
	"often each sign occurs, and took the most common sign for e. Then she looked for " +
	"groups of three signs that came again and again, and found the word the. By noon " +
	"she could read half of the lines, and by night she knew which ships would sail, " +
	"what they would carry, and how much gold was on board. The merchant had trusted a " +
	"very large number, and his rival had never used it."

// English is the law of one letter of English, from A to Z, in percent
// (Lewand, Cryptological Mathematics, 2000).
var English = [26]float64{
	8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966, 0.153,
	0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987, 6.327, 9.056,
	2.758, 0.978, 2.360, 0.150, 1.974, 0.074,
}

// Letters keeps the letters of s, in upper case.
func Letters(s string) string {
	var out []byte
	for i := 0; i < len(s); i++ {
		c := s[i]
		if 'a' <= c && c <= 'z' {
			c -= 'a' - 'A'
		}
		if 'A' <= c && c <= 'Z' {
			out = append(out, c)
		}
	}
	return string(out)
}

// Substitute enciphers the letters of m with the alphabet key, a word that
// holds each letter one time: A becomes key[0], and so on.
func Substitute(key, m string) string {
	out := make([]byte, len(m))
	for i := range out {
		out[i] = key[m[i]-'A']
	}
	return string(out)
}

// Vigenere adds the letters of key to the letters of m modulo 26, and starts
// the key again when it ends. A key of one letter gives a shift cipher.
func Vigenere(key, m string) string {
	out := make([]byte, len(m))
	for i := range out {
		out[i] = 'A' + (m[i]-'A'+key[i%len(key)]-'A')%26
	}
	return string(out)
}

// Counts returns how often each letter occurs in s.
func Counts(s string) (n [26]int) {
	for i := 0; i < len(s); i++ {
		n[s[i]-'A']++
	}
	return n
}

// LawCoincidence returns the sum of the squares of a law, the probability
// that two independent letters agree.
func LawCoincidence(p []float64) (sum float64) {
	for _, x := range p {
		sum += x * x
	}
	return sum
}

// region coincidence

// Coincidence returns the index of coincidence of s: the probability
// that two different places of s hold the same letter.
func Coincidence(s string) float64 {
	pairs := 0
	for _, n := range Counts(s) {
		pairs += n * (n - 1)
	}
	return float64(pairs) / float64(len(s)*(len(s)-1))
}

// endregion

// Column returns the letters i, i+d, i+2d, ... of s.
func Column(s string, i, d int) string {
	var out []byte
	for ; i < len(s); i += d {
		out = append(out, s[i])
	}
	return string(out)
}

// MeanCoincidence cuts s into d columns and averages their indices.
func MeanCoincidence(s string, d int) float64 {
	sum := 0.0
	for i := 0; i < d; i++ {
		sum += Coincidence(Column(s, i, d))
	}
	return sum / float64(d)
}

// Period returns the least d up to most with a mean index of coincidence of at
// least bound, or 0 when there is none. Every column needs two letters or more.
func Period(s string, most int, bound float64) int {
	for d := 1; d <= most; d++ {
		if MeanCoincidence(s, d) >= bound {
			return d
		}
	}
	return 0
}

// ShiftKey returns the shift under which the letters of s fit the law English
// best, as the letter that A becomes.
func ShiftKey(s string) byte {
	n := Counts(s)
	best, key := -1.0, 0
	for k := 0; k < 26; k++ {
		score := 0.0
		for j, p := range English {
			score += p * float64(n[(j+k)%26])
		}
		if score > best {
			best, key = score, k
		}
	}
	return byte('A' + key)
}

// VigenereKey returns the key of the period d that fits the law English best.
func VigenereKey(s string, d int) string {
	key := make([]byte, d)
	for i := range key {
		key[i] = ShiftKey(Column(s, i, d))
	}
	return string(key)
}

// region distinguish

// Best returns the set where the law p is larger than the law q, and
// the advantage p(set) - q(set) of the adversary that says 1 on it.
func Best(p, q []float64) (set []bool, advantage float64) {
	set = make([]bool, len(p))
	for x := range p {
		if p[x] > q[x] {
			set[x] = true
			advantage += p[x] - q[x]
		}
	}
	return set, advantage
}

// endregion

// Advantage returns the signed advantage p(set) - q(set).
func Advantage(set []bool, p, q []float64) (sum float64) {
	for x := range p {
		if set[x] {
			sum += p[x] - q[x]
		}
	}
	return sum
}

// Ones returns the law of the number of ones among n independent bits that are
// 1 with probability p, for 0 < p < 1.
func Ones(n int, p float64) []float64 {
	law := make([]float64, n+1)
	top, _ := math.Lgamma(float64(n + 1))
	for j := range law {
		a, _ := math.Lgamma(float64(j + 1))
		b, _ := math.Lgamma(float64(n - j + 1))
		law[j] = math.Exp(top - a - b + float64(j)*math.Log(p) + float64(n-j)*math.Log(1-p))
	}
	return law
}

// Bits returns the law of a word of independent bits, where bit i is 1 with
// probability p[i]. The word x has the place x, with bit i of the place.
func Bits(p []float64) []float64 {
	law := make([]float64, 1<<len(p))
	for x := range law {
		law[x] = 1
		for i, r := range p {
			if x>>i&1 == 1 {
				law[x] *= r
			} else {
				law[x] *= 1 - r
			}
		}
	}
	return law
}

// region majority

// Majority runs a guess n times and returns the answer of more than
// half of the runs, or 0 when there is a tie.
func Majority(guess func() int, n int) int {
	ones := 0
	for i := 0; i < n; i++ {
		ones += guess()
	}
	if 2*ones > n {
		return 1
	}
	return 0
}

// Runs returns the number of runs that Hoeffding's bound needs for an
// error of at most 2^-bits, when a guess is right with 1/2 + eps.
func Runs(eps float64, bits int) int {
	return int(math.Ceil(float64(bits) * math.Ln2 / (2 * eps * eps)))
}

// endregion

// MajorityError returns the probability that at most half of n guesses are
// right, when each one is right with probability num/den. It is exact up to the
// last rounding.
func MajorityError(n, num, den int64) float64 {
	sum, term := new(big.Int), new(big.Int)
	for j := int64(0); 2*j <= n; j++ {
		term.Binomial(n, j)
		term.Mul(term, new(big.Int).Exp(big.NewInt(num), big.NewInt(j), nil))
		term.Mul(term, new(big.Int).Exp(big.NewInt(den-num), big.NewInt(n-j), nil))
		sum.Add(sum, term)
	}
	all := new(big.Int).Exp(big.NewInt(den), big.NewInt(n), nil)
	out, _ := new(big.Rat).SetFrac(sum, all).Float64()
	return out
}
