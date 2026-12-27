package postquantum

import (
	"crypto/sha3"
	"crypto/subtle"
	"errors"
)

// MLKEMQ is the modulus q = 3329 of FIPS 203, and mlkemN the degree n = 256.
const (
	MLKEMQ = 3329
	mlkemN = 256
)

// mlkemRing is R_q of FIPS 203 with the seven passes of its transform: the
// transform of ntt.go with Zeta = 17 is the NTT of FIPS 203, Algorithm 9.
var mlkemRing = Ring{N: mlkemN, Q: MLKEMQ, Zeta: 17, Levels: 7}

// MLKEMParams is a parameter set of the table in Section 11.4.
type MLKEMParams struct {
	Name                  string
	K, Eta1, Eta2, Du, Dv int
}

// The three parameter sets of FIPS 203, Table 2.
var (
	MLKEM512  = MLKEMParams{"ML-KEM-512", 2, 3, 2, 10, 4}
	MLKEM768  = MLKEMParams{"ML-KEM-768", 3, 2, 2, 10, 4}
	MLKEM1024 = MLKEMParams{"ML-KEM-1024", 4, 2, 2, 11, 5}
)

// EKSize, DKSize and CTSize are the byte counts of ex:pqcs-ml-kem-768-bytes:
// 384k + 32, 768k + 96 and 32(d_u k + d_v).
func (p MLKEMParams) EKSize() int { return 384*p.K + 32 }
func (p MLKEMParams) DKSize() int { return 768*p.K + 96 }
func (p MLKEMParams) CTSize() int { return 32 * (p.Du*p.K + p.Dv) }

type poly = []int64

// The hash functions of FIPS 203, Section 4.1.
func hashH(b []byte) []byte { h := sha3.Sum256(b); return h[:] }
func hashJ(b []byte) []byte { return sha3.SumSHAKE256(b, 32) }
func hashG(b []byte) ([]byte, []byte) {
	h := sha3.Sum512(b)
	return h[:32], h[32:]
}

// prf is PRF_eta(s, b), the first 64 eta bytes of SHAKE256(s || b).
func prf(eta int, s []byte, b byte) []byte {
	return sha3.SumSHAKE256(append(append([]byte(nil), s...), b), 64*eta)
}

func cat(parts ...[]byte) []byte {
	var out []byte
	for _, p := range parts {
		out = append(out, p...)
	}
	return out
}

// CompressQ is Compress_d of eq:pqcs-compress in integers:
// floor((2^(d+1) x + q) / (2q)) mod 2^d, for x in [0, q).
func CompressQ(x int64, d int) int64 {
	return ((int64(1)<<(d+1)*x + MLKEMQ) / (2 * MLKEMQ)) % (int64(1) << d)
}

// DecompressQ is Decompress_d: floor((2 q y + 2^d) / 2^(d+1)).
func DecompressQ(y int64, d int) int64 {
	return (2*MLKEMQ*y + int64(1)<<d) >> (d + 1)
}

// byteEncode is ByteEncode_d (FIPS 203, Algorithm 5): 256 numbers of d bits,
// the lowest bit first.
func byteEncode(f poly, d int) []byte {
	out := make([]byte, 32*d)
	for i, x := range f {
		for j := 0; j < d; j++ {
			bit := i*d + j
			out[bit/8] |= byte((x>>j)&1) << (bit % 8)
		}
	}
	return out
}

// byteDecode is ByteDecode_d (Algorithm 6); for d = 12 it reduces modulo q.
func byteDecode(b []byte, d int) poly {
	f := make(poly, mlkemN)
	for i := range f {
		var x int64
		for j := 0; j < d; j++ {
			bit := i*d + j
			x |= int64(b[bit/8]>>(bit%8)&1) << j
		}
		if d == 12 {
			x %= MLKEMQ
		}
		f[i] = x
	}
	return f
}

// sampleNTT is SampleNTT (Algorithm 7): uniform numbers below q read from
// SHAKE128(seed), two from each 3 bytes, the rest thrown away.
func sampleNTT(seed []byte) poly {
	x := sha3.NewSHAKE128()
	x.Write(seed)
	f := make(poly, 0, mlkemN)
	c := make([]byte, 3)
	for len(f) < mlkemN {
		x.Read(c)
		d1 := int64(c[0]) + 256*int64(c[1]&15)
		d2 := int64(c[1]>>4) + 16*int64(c[2])
		if d1 < MLKEMQ {
			f = append(f, d1)
		}
		if d2 < MLKEMQ && len(f) < mlkemN {
			f = append(f, d2)
		}
	}
	return f
}

// samplePolyCBD is SamplePolyCBD_eta (Algorithm 8): each coefficient is a sum
// of eta bits minus a sum of eta bits, a value of B_eta.
func samplePolyCBD(eta int, b []byte) poly {
	bit := func(i int) int64 { return int64(b[i/8]>>(i%8)) & 1 }
	f := make(poly, mlkemN)
	for i := range f {
		var x int64
		for j := 0; j < eta; j++ {
			x += bit(2*i*eta+j) - bit(2*i*eta+eta+j)
		}
		f[i] = mod(x, MLKEMQ)
	}
	return f
}

// mulNTT multiplies two transformed elements leaf by leaf: modulo
// X^2 - gamma_i on each pair (Algorithms 11 and 12).
func mulNTT(a, b poly) poly {
	c := make(poly, mlkemN)
	for i := 0; i < mlkemN/2; i++ {
		g := mlkemRing.Leaf(i)
		a0, a1, b0, b1 := a[2*i], a[2*i+1], b[2*i], b[2*i+1]
		c[2*i] = (a0*b0 + a1*b1%MLKEMQ*g) % MLKEMQ
		c[2*i+1] = (a0*b1 + a1*b0) % MLKEMQ
	}
	return c
}

func add(a, b poly) poly {
	c := make(poly, mlkemN)
	for i := range c {
		c[i] = mod(a[i]+b[i], MLKEMQ)
	}
	return c
}

func ntt(a poly) poly { f, _ := mlkemRing.NTT(a); return f }

// matrix returns the transformed entries: hat a_ij = SampleNTT(rho || i || j)
// in the notation of Section 11.4, which FIPS 203 calls hat A[j, i].
func matrix(k int, rho []byte) [][]poly {
	a := make([][]poly, k)
	for i := range a {
		a[i] = make([]poly, k)
		for j := range a[i] {
			a[i][j] = sampleNTT(cat(rho, []byte{byte(i), byte(j)}))
		}
	}
	return a
}

// pkeKeyGen is K-PKE.KeyGen (Algorithm 13): t = sA + e, in the transformed
// domain. It returns the encryption key and the decryption key.
func (p MLKEMParams) pkeKeyGen(d []byte) (ek, dk []byte) {
	rho, sigma := hashG(cat(d, []byte{byte(p.K)}))
	a := matrix(p.K, rho)
	var n byte
	s, e := make([]poly, p.K), make([]poly, p.K)
	for i := range s {
		s[i] = ntt(samplePolyCBD(p.Eta1, prf(p.Eta1, sigma, n)))
		n++
	}
	for i := range e {
		e[i] = ntt(samplePolyCBD(p.Eta1, prf(p.Eta1, sigma, n)))
		n++
	}
	for j := 0; j < p.K; j++ {
		t := e[j]
		for i := 0; i < p.K; i++ {
			t = add(t, mulNTT(s[i], a[i][j]))
		}
		ek = append(ek, byteEncode(t, 12)...)
		dk = append(dk, byteEncode(s[j], 12)...)
	}
	return append(ek, rho...), dk
}

// pkeEncrypt is K-PKE.Encrypt (Algorithm 14): u = y A^T + e_1 and
// v = y t^T + e_2 + ceil(q/2) m, then compressed (eq:pqcs-kpke-enc).
func (p MLKEMParams) pkeEncrypt(ek, m, r []byte) []byte {
	t := make([]poly, p.K)
	for j := range t {
		t[j] = byteDecode(ek[384*j:384*(j+1)], 12)
	}
	a := matrix(p.K, ek[384*p.K:])
	var n byte
	y, e1 := make([]poly, p.K), make([]poly, p.K)
	for i := range y {
		y[i] = ntt(samplePolyCBD(p.Eta1, prf(p.Eta1, r, n)))
		n++
	}
	for i := range e1 {
		e1[i] = samplePolyCBD(p.Eta2, prf(p.Eta2, r, n))
		n++
	}
	e2 := samplePolyCBD(p.Eta2, prf(p.Eta2, r, n))
	var c []byte
	for i := 0; i < p.K; i++ {
		acc := make(poly, mlkemN)
		for j := 0; j < p.K; j++ {
			acc = add(acc, mulNTT(y[j], a[i][j]))
		}
		u := add(mlkemRing.InvNTT(acc), e1[i])
		c = append(c, compressPoly(u, p.Du)...)
	}
	acc := make(poly, mlkemN)
	for j := 0; j < p.K; j++ {
		acc = add(acc, mulNTT(y[j], t[j]))
	}
	mu := byteDecode(m, 1)
	for i := range mu {
		mu[i] = DecompressQ(mu[i], 1)
	}
	v := add(add(mlkemRing.InvNTT(acc), e2), mu)
	return append(c, compressPoly(v, p.Dv)...)
}

func compressPoly(f poly, d int) []byte {
	g := make(poly, mlkemN)
	for i, x := range f {
		g[i] = CompressQ(x, d)
	}
	return byteEncode(g, d)
}

func decompressPoly(b []byte, d int) poly {
	f := byteDecode(b, d)
	for i := range f {
		f[i] = DecompressQ(f[i], d)
	}
	return f
}

// pkeDecrypt is K-PKE.Decrypt (Algorithm 15): w = v' - s u'^T, then Compress_1.
func (p MLKEMParams) pkeDecrypt(dk, c []byte) []byte {
	cu := 32 * p.Du
	acc := make(poly, mlkemN)
	for i := 0; i < p.K; i++ {
		u := decompressPoly(c[cu*i:cu*(i+1)], p.Du)
		acc = add(acc, mulNTT(byteDecode(dk[384*i:384*(i+1)], 12), ntt(u)))
	}
	v := decompressPoly(c[cu*p.K:], p.Dv)
	sInv := mlkemRing.InvNTT(acc)
	w := make(poly, mlkemN)
	for i := range w {
		w[i] = CompressQ(mod(v[i]-sInv[i], MLKEMQ), 1)
	}
	return byteEncode(w, 1)
}

// KeyGen is steps 1 to 4 of alg:pqcs-ml-kem with the seeds d and z of 32
// bytes given (ML-KEM.KeyGen_internal, Algorithm 16).
func (p MLKEMParams) KeyGen(d, z []byte) (ek, dk []byte) {
	ek, dkPKE := p.pkeKeyGen(d)
	return ek, cat(dkPKE, ek, hashH(ek), z)
}

// ErrMLKEMInput reports an input that fails the checks of steps 5 and 8.
var ErrMLKEMInput = errors.New("postquantum: ML-KEM input fails the checks of FIPS 203")

// Encaps is steps 5 to 7 with the message m of 32 bytes given
// (ML-KEM.Encaps_internal, Algorithm 17). It returns the key K and c.
func (p MLKEMParams) Encaps(ek, m []byte) (key, c []byte, err error) {
	if len(ek) != p.EKSize() || len(m) != 32 {
		return nil, nil, ErrMLKEMInput
	}
	for j := 0; j < p.K; j++ { // the numbers must be less than q
		b := ek[384*j : 384*(j+1)]
		if subtle.ConstantTimeCompare(byteEncode(byteDecode(b, 12), 12), b) != 1 {
			return nil, nil, ErrMLKEMInput
		}
	}
	key, r := hashG(cat(m, hashH(ek)))
	return key, p.pkeEncrypt(ek, m, r), nil
}

// Decaps is steps 8 to 10 (Algorithm 18). On a ciphertext that does not come
// back by the second encryption it returns J(z || c), and the choice between
// the two keys is made without a branch on secret data.
func (p MLKEMParams) Decaps(dk, c []byte) ([]byte, error) {
	k := p.K
	if len(c) != p.CTSize() || len(dk) != p.DKSize() {
		return nil, ErrMLKEMInput
	}
	dkPKE, ek := dk[:384*k], dk[384*k:768*k+32]
	h, z := dk[768*k+32:768*k+64], dk[768*k+64:]
	if subtle.ConstantTimeCompare(hashH(ek), h) != 1 {
		return nil, ErrMLKEMInput
	}
	m := p.pkeDecrypt(dkPKE, c)
	key, r := hashG(cat(m, h))
	reject := hashJ(cat(z, c))
	same := subtle.ConstantTimeCompare(p.pkeEncrypt(ek, m, r), c)
	subtle.ConstantTimeCopy(1-same, key, reject)
	return key, nil
}
