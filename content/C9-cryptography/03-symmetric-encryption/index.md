---
title: Symmetric encryption
---

Two people share a key of 256 bits. It fits on one line of paper. They want to send each other gigabytes, for years. The one-time pad would need a new key bit for each bit of text. So they stretch the short key into a long pad. This works, until somebody uses the same pad for two messages. @fig:symc-two-time shows what happens then.

::: figure fig:symc-two-time {fig=c9-symc-two-time width=1.0}
Two pictures are encrypted with one pad. The ciphertexts (a) and (b) look like noise, and each of them is safe when it is the only one. Their xor (c) no longer contains the pad. It is the xor of the two pictures, and the eye separates them at once.
:::

This chapter builds ciphers that can use one short key many times. It starts with a definition of security that lets the adversary choose the messages. Then it takes a block cipher, AES, and shows how to use it for long texts, with a proof. After that the adversary gets more power. It changes ciphertexts, searches through keys and follows differences through the rounds. Each attack here explains one rule of design.

## Goals

After this chapter you can:

- encrypt with a stream cipher, and say why no pad may be used two times;
- define security under chosen plaintexts, and prove it for encryption with a pseudorandom function;
- compute one round of AES by hand, and prove the two properties of its S-box and its matrix that resist differences;
- choose between modes of operation, and compute from the block size how much data one key may encrypt;
- show that a cipher without authentication lets an adversary change, and even read, a message;
- explain why double encryption adds only one bit of security;
- find bits of the last round key of a small cipher from differences, and bound the same attack on four rounds of AES.

## Prerequisites

From Chapter 1 you need ciphers and the one-time pad (@def:secd-cipher, @thm:secd-one-time-pad), the game for one message (@def:secd-one-message), the advantage (@prop:secd-two-forms, @def:secd-distinguisher), the hybrid argument (@thm:secd-hybrid), reductions (@def:secd-reduction) and the difference lemma (@lem:secd-difference). From Chapter 2 you need the definitions of a secure pseudorandom generator (Section 2.4), a pseudorandom function (Section 2.6) and a pseudorandom permutation (Section 2.7), and the Feistel network (Section 2.8). From A5 you need the [[finite-field|field]] with 256 elements (@def:ffld-finite-field) and its arithmetic (@alg:ffld-arith). From D1 you need the birthday problem (@prop:birthday). The last section uses linear codes from D5.
