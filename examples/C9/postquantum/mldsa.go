package postquantum

// This file belongs to Section 11.6. It holds alg:pqcs-ml-dsa with small
// parameters: the steps of FIPS 204 with t = s_1 A + s_2 in rows, the
// rounding maps of Section 7.4 of FIPS 204, and the loop that throws tries
// away. It keeps the structure of the standard but not its byte formats, and
// with n = 64 it protects nothing.

import (
	"crypto/sha3"
	"encoding/binary"
	"math"
)

// DSAQ is the modulus q = 8380417 = 2^23 - 2^13 + 1 of FIPS 204.
const DSAQ = 8380417

// DSAParams is a parameter set of alg:pqcs-ml-dsa. Lambda is the collision
// strength in bits; the challenge seed has Lambda/4 bytes.
type DSAParams struct {
	Name                        string
	N, K, L, Eta, Tau, D, Omega int
	Gamma1, Gamma2, Lambda      int64
}

// The sets of FIPS 204, Table 1, and the toy set of the tests: n = 64,
// k = l = 2, beta = 32, and gamma_2 = 2^12, so that 2 gamma_2 divides q - 1.
var (
	MLDSA44 = DSAParams{"ML-DSA-44", 256, 4, 4, 2, 39, 13, 80, 1 << 17, (DSAQ - 1) / 88, 128}
	MLDSA65 = DSAParams{"ML-DSA-65", 256, 6, 5, 4, 49, 13, 55, 1 << 19, (DSAQ - 1) / 32, 192}
	MLDSA87 = DSAParams{"ML-DSA-87", 256, 8, 7, 2, 60, 13, 75, 1 << 19, (DSAQ - 1) / 32, 256}
	ToyDSA  = DSAParams{"toy", 64, 2, 2, 2, 16, 8, 20, 1 << 13, 1 << 12, 128}
)

// Beta is tau eta, a bound on the coefficients of c s_1 and c s_2.
func (p DSAParams) Beta() int64 { return int64(p.Tau * p.Eta) }

func bitlen(a int64) int {
	n := 0
	for ; a > 0; a >>= 1 {
		n++
	}
	return n
}

// PKSize, SKSize and SigSize are the byte counts of FIPS 204, Algorithm 6
// and Algorithm 7, for n = 256.
func (p DSAParams) PKSize() int { return 32 + 32*p.K*(bitlen(DSAQ-1)-p.D) }
func (p DSAParams) SKSize() int {
	return 32 + 32 + 64 + 32*((p.L+p.K)*bitlen(int64(2*p.Eta))+p.D*p.K)
}
func (p DSAParams) SigSize() int {
	return int(p.Lambda/4) + p.L*32*(1+bitlen(p.Gamma1-1)) + p.Omega + p.K
}

// PassZ is the probability that the check on z passes, by thm:pqcs-aborts:
// y has 2 gamma_1 values in each coefficient and 2(gamma_1 - beta) - 1 of
// them pass. PassR is the probability for the check on r_0 under the
// heuristic that the low bits are uniform on (-gamma_2, gamma_2].
func (p DSAParams) PassZ() float64 {
	b := p.Beta()
	return math.Pow(float64(2*(p.Gamma1-b)-1)/float64(2*p.Gamma1), float64(p.N*p.L))
}
func (p DSAParams) PassR() float64 {
	b := p.Beta()
	return math.Pow(float64(2*(p.Gamma2-b)-1)/float64(2*p.Gamma2), float64(p.N*p.K))
}

// Eq5 is the approximation exp(n beta (l/gamma_1 + k/gamma_2)) of the
// expected number of tries, eq. (5) of the Dilithium specification.
func (p DSAParams) Eq5() float64 {
	return math.Exp(float64(p.N) * float64(p.Beta()) *
		(float64(p.L)/float64(p.Gamma1) + float64(p.K)/float64(p.Gamma2)))
}

// centred returns x mod q in (-q/2, q/2].
func centred(x int64) int64 {
	x = mod(x, DSAQ)
	if x > DSAQ/2 {
		x -= DSAQ
	}
	return x
}

// modPM returns r mod+- a, the residue in (-a/2, a/2], for even a.
func modPM(r, a int64) int64 {
	r = mod(r, a)
	if r > a/2 {
		r -= a
	}
	return r
}

// Power2Round splits r = r1 2^d + r0 with r0 in (-2^(d-1), 2^(d-1)]
// (FIPS 204, Algorithm 35).
func Power2Round(r int64, d int) (int64, int64) {
	r = mod(r, DSAQ)
	r0 := modPM(r, int64(1)<<d)
	return (r - r0) >> d, r0
}

// Decompose splits r = r1 alpha + r0 with alpha = 2 gamma_2 and r0 in
// (-gamma_2, gamma_2], except that r1 (q - 1)/alpha becomes 0 with r0 - 1
// (Algorithm 36).
func Decompose(r, gamma2 int64) (int64, int64) {
	r = mod(r, DSAQ)
	r0 := modPM(r, 2*gamma2)
	if r-r0 == DSAQ-1 {
		return 0, r0 - 1
	}
	return (r - r0) / (2 * gamma2), r0
}

// MakeHint reports whether adding z changes the high bits of r (Algorithm 39).
func MakeHint(z, r, gamma2 int64) bool {
	a, _ := Decompose(r, gamma2)
	b, _ := Decompose(r+z, gamma2)
	return a != b
}

// UseHint returns the high bits of r moved by the hint h (Algorithm 40).
func UseHint(h bool, r, gamma2 int64) int64 {
	m := (DSAQ - 1) / (2 * gamma2)
	r1, r0 := Decompose(r, gamma2)
	switch {
	case h && r0 > 0:
		return mod(r1+1, m)
	case h:
		return mod(r1-1, m)
	}
	return r1
}

func shake256(n int, parts ...[]byte) []byte { return sha3.SumSHAKE256(cat(parts...), n) }

func le16(i int) []byte { return []byte{byte(i), byte(i >> 8)} }

// uniformPoly reads numbers below q from SHAKE128(seed), 23 bits from each
// 3 bytes, the others thrown away, as RejNTTPoly does.
func (p DSAParams) uniformPoly(seed []byte) poly {
	x := sha3.NewSHAKE128()
	x.Write(seed)
	f := make(poly, 0, p.N)
	b := make([]byte, 3)
	for len(f) < p.N {
		x.Read(b)
		if v := int64(b[0]) | int64(b[1])<<8 | int64(b[2]&0x7f)<<16; v < DSAQ {
			f = append(f, v)
		}
	}
	return f
}

// etaPoly gives coefficients uniform in [-eta, eta] from half bytes, as
// RejBoundedPoly does for eta = 2 and eta = 4.
func (p DSAParams) etaPoly(seed []byte) poly {
	x := sha3.NewSHAKE256()
	x.Write(seed)
	f := make(poly, 0, p.N)
	b := make([]byte, 1)
	for len(f) < p.N {
		x.Read(b)
		for _, h := range []int64{int64(b[0] & 15), int64(b[0] >> 4)} {
			switch {
			case len(f) == p.N:
			case p.Eta == 2 && h < 15:
				f = append(f, mod(2-h%5, DSAQ))
			case p.Eta == 4 && h < 9:
				f = append(f, mod(4-h, DSAQ))
			}
		}
	}
	return f
}

// maskPoly gives coefficients uniform in [-gamma_1 + 1, gamma_1] from the
// bits of SHAKE256(seed), as ExpandMask does; gamma_1 is a power of 2.
func (p DSAParams) maskPoly(seed []byte) poly {
	c := 1 + bitlen(p.Gamma1-1)
	v := shake256(p.N*c/8+1, seed)
	f := make(poly, p.N)
	for i := range f {
		var x int64
		for j := 0; j < c; j++ {
			bit := i*c + j
			x |= int64(v[bit/8]>>(bit%8)&1) << j
		}
		f[i] = mod(p.Gamma1-x, DSAQ)
	}
	return f
}

// sampleInBall gives c with tau coefficients +-1 and the others 0
// (Algorithm 29), for n <= 256.
func (p DSAParams) sampleInBall(seed []byte) poly {
	x := sha3.NewSHAKE256()
	x.Write(seed)
	signs := make([]byte, 8)
	x.Read(signs)
	s := binary.LittleEndian.Uint64(signs)
	c := make(poly, p.N)
	b := make([]byte, 1)
	for i := p.N - p.Tau; i < p.N; i++ {
		for {
			x.Read(b)
			if int(b[0]) <= i {
				break
			}
		}
		j := int(b[0])
		c[i] = c[j]
		c[j] = 1
		if s&1 == 1 {
			c[j] = DSAQ - 1
		}
		s >>= 1
	}
	return c
}

// DSAPublicKey is (rho, t_1); DSASecretKey holds what signing needs.
type DSAPublicKey struct {
	Rho []byte
	T1  []poly
}

type DSASecretKey struct {
	Rho, Key, Tr []byte
	S1, S2, T0   []poly
}

// DSASignature is (c~, z, h); the hint has one bit per coefficient of R^k.
type DSASignature struct {
	CTilde []byte
	Z      []poly
	H      [][]bool
}

// DSAStats counts the tries of one signature by the check that ended them.
type DSAStats struct {
	Tries, FailZ, FailR, FailHint int
}

func (p DSAParams) ring() Ring { return Ring{N: p.N, Q: DSAQ} }

// matrix returns A in R_q^(l x k): entry (i, j) from SHAKE128(rho || i || j),
// which FIPS 204 calls A[j, i], since its matrix is our A^T.
func (p DSAParams) matrix(rho []byte) [][]poly {
	a := make([][]poly, p.L)
	for i := range a {
		a[i] = make([]poly, p.K)
		for j := range a[i] {
			a[i][j] = p.uniformPoly(cat(rho, []byte{byte(i), byte(j)}))
		}
	}
	return a
}

// rowTimes returns x A for a row x in R_q^l.
func (p DSAParams) rowTimes(x []poly, a [][]poly) []poly {
	r := p.ring()
	out := make([]poly, p.K)
	for j := range out {
		out[j] = make(poly, p.N)
		for i := range x {
			out[j] = addQ(out[j], r.MulDirect(x[i], a[i][j]))
		}
	}
	return out
}

func addQ(a, b poly) poly {
	c := make(poly, len(a))
	for i := range c {
		c[i] = mod(a[i]+b[i], DSAQ)
	}
	return c
}

func subQ(a, b poly) poly {
	c := make(poly, len(a))
	for i := range c {
		c[i] = mod(a[i]-b[i], DSAQ)
	}
	return c
}

func normInf(v []poly) int64 {
	var m int64
	for _, f := range v {
		for _, x := range f {
			if a := centred(x); a > m {
				m = a
			} else if -a > m {
				m = -a
			}
		}
	}
	return m
}

// encode writes the numbers of the polynomials with 4 bytes each, for hashing.
func encode(v []poly) []byte {
	var out []byte
	for _, f := range v {
		for _, x := range f {
			out = binary.LittleEndian.AppendUint32(out, uint32(x))
		}
	}
	return out
}

// KeyGen is steps 1 to 4 of alg:pqcs-ml-dsa from the seed xi.
func (p DSAParams) KeyGen(xi []byte) (*DSAPublicKey, *DSASecretKey) {
	h := shake256(128, xi, []byte{byte(p.K), byte(p.L)})
	rho, rhoS, key := h[:32], h[32:96], h[96:]
	a := p.matrix(rho)
	s1, s2 := make([]poly, p.L), make([]poly, p.K)
	for i := range s1 {
		s1[i] = p.etaPoly(cat(rhoS, le16(i)))
	}
	for j := range s2 {
		s2[j] = p.etaPoly(cat(rhoS, le16(j+p.L)))
	}
	t := p.rowTimes(s1, a)
	pk := &DSAPublicKey{Rho: rho, T1: make([]poly, p.K)}
	sk := &DSASecretKey{Rho: rho, Key: key, S1: s1, S2: s2, T0: make([]poly, p.K)}
	for j := range t {
		t[j] = addQ(t[j], s2[j])
		pk.T1[j], sk.T0[j] = make(poly, p.N), make(poly, p.N)
		for i, x := range t[j] {
			t1, t0 := Power2Round(x, p.D)
			pk.T1[j][i], sk.T0[j][i] = t1, mod(t0, DSAQ)
		}
	}
	sk.Tr = shake256(64, rho, encode(pk.T1))
	return pk, sk
}

func (p DSAParams) highBits(w []poly) []poly {
	out := make([]poly, len(w))
	for j, f := range w {
		out[j] = make(poly, len(f))
		for i, x := range f {
			out[j][i], _ = Decompose(x, p.Gamma2)
		}
	}
	return out
}

func (p DSAParams) lowBits(w []poly) []poly {
	out := make([]poly, len(w))
	for j, f := range w {
		out[j] = make(poly, len(f))
		for i, x := range f {
			_, r0 := Decompose(x, p.Gamma2)
			out[j][i] = mod(r0, DSAQ)
		}
	}
	return out
}

func (p DSAParams) scale(c poly, v []poly) []poly {
	r := p.ring()
	out := make([]poly, len(v))
	for i := range v {
		out[i] = r.MulDirect(c, v[i])
	}
	return out
}

// Sign is steps 5 to 10 of alg:pqcs-ml-dsa, with rnd of 32 bytes (all zero
// for the deterministic variant). It returns the signature and the counts of
// the tries.
func (p DSAParams) Sign(sk *DSASecretKey, msg, rnd []byte) (*DSASignature, DSAStats) {
	a := p.matrix(sk.Rho)
	mu := shake256(64, sk.Tr, msg)
	rhoY := shake256(64, sk.Key, rnd, mu)
	var st DSAStats
	for kappa := 0; ; kappa += p.L {
		st.Tries++
		y := make([]poly, p.L)
		for i := range y {
			y[i] = p.maskPoly(cat(rhoY, le16(kappa+i)))
		}
		w := p.rowTimes(y, a)
		w1 := p.highBits(w)
		cTilde := shake256(int(p.Lambda/4), mu, encode(w1))
		c := p.sampleInBall(cTilde)
		cs1, cs2 := p.scale(c, sk.S1), p.scale(c, sk.S2)
		z := make([]poly, p.L)
		for i := range z {
			z[i] = addQ(y[i], cs1[i])
		}
		wcs2 := make([]poly, p.K)
		for j := range wcs2 {
			wcs2[j] = subQ(w[j], cs2[j])
		}
		if normInf(z) >= p.Gamma1-p.Beta() {
			st.FailZ++
			continue
		}
		if normInf(p.lowBits(wcs2)) >= p.Gamma2-p.Beta() {
			st.FailR++
			continue
		}
		ct0 := p.scale(c, sk.T0)
		h, ones := make([][]bool, p.K), 0
		for j := range h {
			h[j] = make([]bool, p.N)
			for i := range h[j] {
				h[j][i] = MakeHint(DSAQ-ct0[j][i], wcs2[j][i]+ct0[j][i], p.Gamma2)
				if h[j][i] {
					ones++
				}
			}
		}
		if normInf(ct0) >= p.Gamma2 || ones > p.Omega {
			st.FailHint++
			continue
		}
		return &DSASignature{CTilde: cTilde, Z: z, H: h}, st
	}
}

// Verify is steps 11 to 13 of alg:pqcs-ml-dsa.
func (p DSAParams) Verify(pk *DSAPublicKey, msg []byte, sig *DSASignature) bool {
	ones := 0
	for _, row := range sig.H {
		for _, b := range row {
			if b {
				ones++
			}
		}
	}
	if normInf(sig.Z) >= p.Gamma1-p.Beta() || ones > p.Omega {
		return false
	}
	a := p.matrix(pk.Rho)
	mu := shake256(64, shake256(64, pk.Rho, encode(pk.T1)), msg)
	c := p.sampleInBall(sig.CTilde)
	za := p.rowTimes(sig.Z, a)
	t12 := make([]poly, p.K)
	for j := range t12 {
		t12[j] = make(poly, p.N)
		for i, x := range pk.T1[j] {
			t12[j][i] = x << p.D % DSAQ
		}
	}
	ct := p.scale(c, t12)
	w1 := make([]poly, p.K)
	for j := range w1 {
		approx := subQ(za[j], ct[j])
		w1[j] = make(poly, p.N)
		for i, x := range approx {
			w1[j][i] = UseHint(sig.H[j][i], x, p.Gamma2)
		}
	}
	return string(shake256(int(p.Lambda/4), mu, encode(w1))) == string(sig.CTilde)
}
