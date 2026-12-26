---
title: Notes
---

## History

Carter and Wegman introduced universal families of hash functions in 1979 [@carter1979], and in 1981 they built codes from them that are secure against adversaries with no bound on their time [@wegman1981]. Merkle and Damgård each showed in 1989 that a collision-resistant compression function gives a collision-resistant hash function for texts of any length [@merkle1989; @damgard1989]. In the same year Merkle published his trees of hashes, as a way to sign many messages with one public value [@merkle1989b].

Bellare, Canetti and Krawczyk proposed HMAC with a proof of security in 1996 [@bellarecanettikrawczyk1996], and RFC 2104 of February 1997 fixed the details [@rfc2104]. The full version of their paper, dated June 1996, calls the block of bytes $\texttt{36}$ opad and the block of bytes $\texttt{5c}$ ipad [@bellarecanettikrawczyk1996]. RFC 2104 and this chapter use the opposite names, and the RFC fixes the standard [@rfc2104, Section 2]. Bellare and Rogaway stated the random oracle model in 1993 [@bellarerogaway1993]. Canetti, Goldreich and Halevi showed in 2004 that some schemes are secure in the model and insecure for every implementation [@canettigoldreichhalevi2004].

Joux found the multicollisions of the Merkle-Damgård chain in 2004 [@joux2004b]. Wang and her coauthors published collisions of MD5 in 2005 [@wang2005], and Stevens and his coauthors published the first collision of SHA-1 in 2017 [@stevens2017]. NIST ran a public competition for a new hash function from November 2007 to October 2012 and selected Keccak, and FIPS 202 of August 2015 made it SHA-3 [@fips202, Section 1]. NIST standardized GCM in November 2007 [@dworkin2007]. RFC 8439 of June 2018 describes ChaCha20-Poly1305 [@rfc8439], and RFC 6962 of June 2013 describes the public logs of certificates with Merkle trees [@rfc6962].

Boneh and Shoup write the two blocks of lengths in GCM as lengths in bytes [@bonehshoup2023, Section 9.7]. The standard writes them in bits [@dworkin2007, Section 7.1], and so do @alg:hmsg-gcm and the package of this chapter, whose tests agree with the package `crypto/cipher` of Go.

## Where it goes

Chapter 8 signs the hash value of a message in place of the message, so a collision of the hash function would give a forged signature. Some of its proofs use the random oracle model of Section 4.7. Protocols on a network send their data with authenticated encryption as in Section 4.8. For example, TLS 1.3 encrypts each record with a cipher of this kind and takes the nonce from a sequence number of 64 bits [@bonehshoup2023, Section 9.8]. In this chapter the two parties share a secret key. Chapter 5 shows how two parties that have never met agree on such a key.

## Other books

[@katzlindell2020, Chapters 4, 5 and 6] treats codes, authenticated encryption and hash functions with full proofs, among them the security of CBC-MAC for messages of one fixed length. [@bonehshoup2023, Chapters 6 to 9] gives exact bounds for the codes of this chapter, for the Carter-Wegman construction and for GCM. [@flajolet2009] analyzes the birthday problem and the shape of random maps, the tail and the cycle of the rho method. The standards [@fips180] and [@fips202] define SHA-256 and SHA-3 with test values.
