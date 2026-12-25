---
title: Notes
---

## History

McEliece proposed his scheme from Goppa codes in 1978, and his sample code already had length 1024 [@mceliece1978]. Fujisaki and Okamoto gave their transform in 1999; the journal version appeared in 2013 [@fujisakiokamoto2013]. Hofheinz, Hövelmanns and Kiltz split it into two steps with exact bounds that allow decryption failures, [@hhk2017]. FIPS 203 cites both papers for the transform inside ML-KEM [@fips203].

Lyubashevsky introduced signatures with aborts in 2009, with uniform boxes as in @thm:pqcs-aborts [@lyubashevsky2009]. In 2012 he gave the form with normal laws [@lyubashevsky2012]. FIPS 204 cites both papers as the source of its construction [@fips204].

NIST called for proposals on 20 December 2016 and received 82 submissions [@nistpqctimeline2026]. It chose four schemes on 5 July 2022 [@nistpqc2022] and published FIPS 203, 204 and 205 on 13 August 2024. During the competition, Rainbow lost its key to an attack of a little over two days on a laptop [@nistir8413], and the isogeny scheme SIKE fell to the attack of Castryck and Decru [@castryckdecru2023].

## Where it goes

Section 11.8 lists the work that NIST still does: FN-DSA from Falcon, HQC from codes, and the further signatures of the additional call. Each of them has its own proof of security and its own failure modes, so the method of this chapter applies to them: read the hard problem, the transform, and the sizes. The hybrid exchange of @sec:pqcs-next joins this chapter to the protocols of Chapter 8. The codes of @sec:pqcs-link-d5 lead back to D5.

## Other books

[@katzlindell2020, Chapter 14] treats post-quantum cryptography in a textbook setting. [@peikert2016] surveys the lattice problems behind ML-KEM and ML-DSA and their proofs. The three standards [@fips203; @fips204; @fips205] are the exact reference for every parameter, byte format and check; they are long, and a reader should start with their overviews in Section 3.
