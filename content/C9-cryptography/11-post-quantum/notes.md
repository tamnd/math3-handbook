---
title: Notes
---

## History

McEliece proposed his scheme from Goppa codes in 1978, and his sample code already had length 1024 [@mceliece1978]. Fujisaki and Okamoto gave their transform in 1999; the journal version appeared in 2013 [@fujisakiokamoto2013]. Hofheinz, Hövelmanns and Kiltz split it into two steps with exact bounds that allow decryption failures [@hhk2017]. FIPS 203 cites both papers for the transform inside ML-KEM [@fips203].

Lyubashevsky introduced signatures with aborts in 2009, with uniform boxes as in @thm:pqcs-aborts [@lyubashevsky2009]. In 2012 he gave the form with normal laws [@lyubashevsky2012]. FIPS 204 cites both papers as the source of its construction [@fips204].

Regev defined learning with errors in 2005, and the journal version appeared in 2009 [@regev2009]. Lyubashevsky, Peikert and Regev gave the form over rings at EUROCRYPT 2010, with the scheme over $\mathbb{Z}_q[X]/(X^n + 1)$ that K-PKE follows; the journal version appeared in 2013 [@lpr2013]. Langlois and Stehlé defined the module forms of SIS and LWE, which lie between the plain and the ring forms, and proved them as hard as worst-case problems on module lattices [@langloisstehle2015]. Kyber and Dilithium use these module forms, and FIPS 203 and 204 were made from their specifications of the third round [@kyberspec2021; @dilithiumspec2021].

NIST called for proposals on 20 December 2016 [@nistpqctimeline2026] and received 82 submissions [@nistir8240]. It chose four schemes on 5 July 2022 [@nistpqc2022] and published FIPS 203, 204 and 205 on 13 August 2024. During the competition, Rainbow lost its key to an attack of a little over two days on a laptop [@nistir8413], and the isogeny scheme SIKE fell to the attack of Castryck and Decru [@castryckdecru2023].

## Where it goes

@sec:pqcs-next lists the work that NIST still does: FN-DSA from Falcon, HQC from codes, and the further signatures of the additional call. Each of them has its own proof of security and its own failure modes, so the method of this chapter applies to them: read the hard problem, the transform, and the sizes. Its hybrid exchange joins this chapter to the protocols of Chapter 8. The codes of @sec:pqcs-link-d5 lead back to D5.

## Other books

[@katzlindell2020, Chapter 14] treats post-quantum cryptography in a textbook setting. [@peikert2016] surveys the lattice problems behind ML-KEM and ML-DSA and their proofs. The three standards [@fips203; @fips204; @fips205] are the exact reference for every parameter, byte format and check; they are long, and a reader should start with their overviews in Section 3.
