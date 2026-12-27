---
title: Notes
---

## History

Feistel and his colleagues at IBM designed the cipher that became the standard DES in 1977. Diffie and Hellman criticized its key length in the same year and described the search from both ends for double encryption [@diffiehellman1977]. Biham and Shamir published differential cryptanalysis around 1990 [@bihamshamir1991]. The designers of DES later said that they had known the idea in the 1970s and had chosen the S-boxes against it [@coppersmith1994]. AES came out of a public competition of the years 1997 to 2000, and Daemen and Rijmen explain each part of their design in a book [@daemen2002]. The exact bounds for CBC mode and counter mode go back to Bellare, Desai, Jokipii and Rogaway [@bellare1997]. Vaudenay found the attack with a padding oracle in 2002 [@vaudenay2002], and it later worked against several systems in daily use.

## Where it goes

All ciphers of this chapter hide a text and leave it open to changes. Chapter 4 adds a tag to each ciphertext, so that the receiver can reject changed ones. In this chapter Alice and Bob met one time and agreed on a key. Chapter 5 shows how two people who have never met get a common key over an open line. In practice a public-key method gives such a key, and then a cipher of this chapter encrypts the long text.

## Other books

[@katzlindell2020, Chapters 3, 5, 6 and 7] proves the results on modes and pseudorandom functions step by step and treats DES, AES and differential cryptanalysis. [@bonehshoup2023, Chapters 3, 4 and 5] gives exact bounds for all constructions, also for several users with several keys. [@daemen2002] is the source for the design of AES and for the count of active S-boxes.
