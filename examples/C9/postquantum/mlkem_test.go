package postquantum

import (
	"bytes"
	"crypto/mlkem"
	"crypto/mlkem/mlkemtest"
	"math/rand/v2"
	"testing"
)

// seeds returns count triples (d, z, m) of 32 bytes each from a fixed seed.
func seeds(count int, seed uint64) [][3][]byte {
	rng := rand.New(rand.NewPCG(seed, 11))
	out := make([][3][]byte, count)
	for i := range out {
		for j := range out[i] {
			out[i][j] = make([]byte, 32)
			for b := range out[i][j] {
				out[i][j][b] = byte(rng.Uint32())
			}
		}
	}
	return out
}

// The sizes of ex:pqcs-ml-kem-768-bytes and of FIPS 203, Table 3, both from the
// formulas and from the outputs of the program.
func TestMLKEMSizes(t *testing.T) {
	want := map[string][3]int{ // ek, dk, ciphertext
		"ML-KEM-512":  {800, 1632, 768},
		"ML-KEM-768":  {1184, 2400, 1088},
		"ML-KEM-1024": {1568, 3168, 1568},
	}
	s := seeds(1, 1)[0]
	for _, p := range []MLKEMParams{MLKEM512, MLKEM768, MLKEM1024} {
		w := want[p.Name]
		if p.EKSize() != w[0] || p.DKSize() != w[1] || p.CTSize() != w[2] {
			t.Errorf("%s: formulas give %d %d %d", p.Name, p.EKSize(), p.DKSize(), p.CTSize())
		}
		ek, dk := p.KeyGen(s[0], s[1])
		key, c, err := p.Encaps(ek, s[2])
		if err != nil || len(ek) != w[0] || len(dk) != w[1] || len(c) != w[2] || len(key) != 32 {
			t.Errorf("%s: outputs have %d %d %d %d bytes, %v", p.Name, len(ek), len(dk), len(c), len(key), err)
		}
	}
}

// Round trips for all three sets, with a changed ciphertext that must give
// J(z || c) instead of the key.
func TestMLKEMRoundTrip(t *testing.T) {
	for _, p := range []MLKEMParams{MLKEM512, MLKEM768, MLKEM1024} {
		for _, s := range seeds(20, 2) {
			ek, dk := p.KeyGen(s[0], s[1])
			key, c, err := p.Encaps(ek, s[2])
			if err != nil {
				t.Fatal(err)
			}
			got, err := p.Decaps(dk, c)
			if err != nil || !bytes.Equal(got, key) {
				t.Fatalf("%s: decapsulation gives another key", p.Name)
			}
			c[5] ^= 1
			got, _ = p.Decaps(dk, c)
			if !bytes.Equal(got, hashJ(cat(s[1], c))) {
				t.Fatalf("%s: a changed ciphertext is not refused", p.Name)
			}
		}
	}
}

// The checks of steps 5 and 8: a number of ek not below q, and wrong lengths.
func TestMLKEMChecks(t *testing.T) {
	p := MLKEM768
	s := seeds(1, 3)[0]
	ek, dk := p.KeyGen(s[0], s[1])
	bad := append([]byte(nil), ek...)
	bad[0], bad[1] = 0xff, bad[1]|0x0f // the first number becomes 4095
	if _, _, err := p.Encaps(bad, s[2]); err != ErrMLKEMInput {
		t.Error("an encapsulation key with a number 4095 passes")
	}
	if _, _, err := p.Encaps(ek[:len(ek)-1], s[2]); err != ErrMLKEMInput {
		t.Error("a short encapsulation key passes")
	}
	_, c, _ := p.Encaps(ek, s[2])
	if _, err := p.Decaps(dk, c[1:]); err != ErrMLKEMInput {
		t.Error("a short ciphertext passes")
	}
	dk[768*p.K+40] ^= 1
	if _, err := p.Decaps(dk, c); err != ErrMLKEMInput {
		t.Error("a wrong copy of H(ek) passes")
	}
}

// Agreement with crypto/mlkem of the Go library on fixed seeds: the same
// encapsulation key from d || z, the same key and ciphertext from m, and each
// side decapsulates the ciphertext of the other, also a changed one. The Go
// library has ML-KEM-768 and ML-KEM-1024.
func TestMLKEMAgreesWithGo(t *testing.T) {
	for _, s := range seeds(10, 4) {
		seed := cat(s[0], s[1])
		for _, p := range []MLKEMParams{MLKEM768, MLKEM1024} {
			var goEK, goKey, goCT []byte
			var goDecaps func([]byte) ([]byte, error)
			var err error
			if p.K == 3 {
				dk, e := mlkem.NewDecapsulationKey768(seed)
				if e != nil {
					t.Fatal(e)
				}
				goEK, goDecaps = dk.EncapsulationKey().Bytes(), dk.Decapsulate
				goKey, goCT, err = mlkemtest.Encapsulate768(dk.EncapsulationKey(), s[2])
			} else {
				dk, e := mlkem.NewDecapsulationKey1024(seed)
				if e != nil {
					t.Fatal(e)
				}
				goEK, goDecaps = dk.EncapsulationKey().Bytes(), dk.Decapsulate
				goKey, goCT, err = mlkemtest.Encapsulate1024(dk.EncapsulationKey(), s[2])
			}
			if err != nil {
				t.Fatal(err)
			}
			ek, dk := p.KeyGen(s[0], s[1])
			if !bytes.Equal(ek, goEK) {
				t.Fatalf("%s: the encapsulation keys differ", p.Name)
			}
			key, c, err := p.Encaps(ek, s[2])
			if err != nil || !bytes.Equal(key, goKey) || !bytes.Equal(c, goCT) {
				t.Fatalf("%s: the encapsulations differ", p.Name)
			}
			c[0] ^= 4
			ours, _ := p.Decaps(dk, c)
			theirs, err := goDecaps(c)
			if err != nil || !bytes.Equal(ours, theirs) || bytes.Equal(ours, key) {
				t.Fatalf("%s: the refusals of a changed ciphertext differ", p.Name)
			}
		}
	}
}

// The integer formulas of Compress and Decompress agree with the definition
// by rationals, and Decompress_1(1) = 1665.
func TestCompress(t *testing.T) {
	if DecompressQ(1, 1) != 1665 {
		t.Fatal("Decompress_1(1) is not 1665")
	}
	for _, d := range []int{1, 4, 5, 10, 11} {
		for x := int64(0); x < MLKEMQ; x++ {
			// round(2^d x / q) with halves up is floor of (2^(d+1) x + q) / (2q)
			num := int64(1) << d * x
			r := num / MLKEMQ
			if 2*(num%MLKEMQ) >= MLKEMQ {
				r++
			}
			if CompressQ(x, d) != r%(int64(1)<<d) {
				t.Fatalf("Compress_%d(%d)", d, x)
			}
		}
	}
}
