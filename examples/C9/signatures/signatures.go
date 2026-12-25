// Package signatures holds the programs of C9 Chapter 8: Winternitz chains
// with a checksum (alg:dsig-winternitz), Schnorr signatures in the running
// group and the extraction of the key from two answers (alg:dsig-schnorr),
// EdDSA on the curve Ed25519 with math/big (alg:dsig-eddsa), and BLS
// signatures on a group of order 17 with a pairing (alg:dsig-bls). The
// programs follow the text step by step and are slow and not constant in
// time. They are for the lesson. For real signatures use crypto/ed25519 or
// crypto/ecdsa of the Go standard library.
package signatures
