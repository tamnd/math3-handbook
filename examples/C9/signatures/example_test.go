package signatures_test

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C9/signatures"
)

// region compute

// The compute exercise: the key from two runs with one commitment, and the
// nonce and the key of an ECDSA signer who used one nonce two times.
func Example_compute() {
	x := signatures.Running.Extract(big.NewInt(5), big.NewInt(692), big.NewInt(9), big.NewInt(165))
	fmt.Println("x =", x)

	// (h1 - h2)/(s1 - s2) mod 1021 is Extract with the roles of the hashes
	// and the answers exchanged.
	n := big.NewInt(1021)
	mod := signatures.Group{P: n, Q: n, G: big.NewInt(1)}
	k := mod.Extract(big.NewInt(32), big.NewInt(100), big.NewInt(505), big.NewInt(200))
	d := new(big.Int).Mul(big.NewInt(32), k)
	d.Sub(d, big.NewInt(100))
	d.Mul(d, new(big.Int).ModInverse(big.NewInt(252), n))
	d.Mod(d, n)
	fmt.Println("k =", k, " d =", d)
	// Output:
	// x = 123
	// k = 678  d = 345
}

// endregion
