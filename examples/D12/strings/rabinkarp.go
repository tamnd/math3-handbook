package strings

// Mod is the prime modulus of the fingerprints, 2^31 - 1. Products of two residues fit in 64 bits.
const Mod = 1<<31 - 1

// RabinKarp returns the shifts at which p occurs in t, with the fingerprints taken for the
// base b modulo Mod. Each window whose fingerprint equals that of p is checked letter by
// letter, so the output is always correct; bad counts the windows that failed the check.
func RabinKarp(t, p string, b uint64) (occ []int, bad int) {
	n, m := len(t), len(p)
	if m > n {
		return nil, 0
	}
	b %= Mod
	// region rabin-karp
	var hp, ht, top uint64 = 0, 0, 1 // top = b^(m-1) mod Mod
	for j := 0; j < m; j++ {
		hp = (hp*b + uint64(p[j])) % Mod
		ht = (ht*b + uint64(t[j])) % Mod
		if j > 0 {
			top = top * b % Mod
		}
	}
	for s := 0; ; s++ {
		if ht == hp { // a candidate: check it
			if t[s:s+m] == p {
				occ = append(occ, s)
			} else {
				bad++
			}
		}
		if s+m == n {
			break
		}
		// roll the window: drop t[s], add t[s+m]
		ht = (ht + Mod - uint64(t[s])*top%Mod) % Mod
		ht = (ht*b + uint64(t[s+m])) % Mod
	}
	// endregion rabin-karp
	return occ, bad
}
