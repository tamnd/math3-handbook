---
title: Notes
---

## History

Burnside studied the transitive groups in which only 1 fixes two points in his book of 1897 [@burnside1897, Section 105]. He proved without characters that the kernel is a subgroup if the complement has even order. Frobenius proved the general theorem in 1901 [@frobenius1901]. The generalization in Section 6.3 is named after Wielandt too, who published on normal subgroups of finite groups in 1958 [@wielandt1958].

The second edition of Burnside's book shows that the Sylow subgroups of a complement are cyclic or have one element of order 2 [@burnside1911, Section 248]. Then it concludes that a complement of odd order is cyclic. This is false, as the group of order 63 in @ex:frbg-order-63 shows. Zassenhaus described the complements and the finite near-fields in 1935 [@zassenhaus1935]. Allcock reports that this paper contains an error, and that the first correct proof is due to Passman [@allcock2018].

Neumann proved in 1956 that a finite group with a fixed-point-free automorphism of order 3 has class at most 2 [@neumann1956]. This is @exr:frbg-order-three. Thompson's theorem followed in 1959 [@thompson1959a]. Suzuki's paper is from 1957 [@suzuki1957], and the odd order theorem from 1963 [@feitthompson1963].

Is there a proof of the theorem of Frobenius without characters? We know two recent texts that claim one. A preprint of He and Xu was withdrawn on 20 November 2020, with the remark that the proof of a lemma is false [@hexu2020]. A preprint of Zhang from 23 December 2026 claims a proof of the theorem of Frobenius and Wielandt [@zhang2026]. On 28 December 2026 it was not refereed, and we have not verified it.

## Where it goes

Chapter 7 studies the largest nilpotent normal subgroup of a finite group. For a Frobenius group it is the kernel (@exr:frbg-fitting). Chapter 11 explains how the odd order theorem starts the classification of the finite simple groups.

## Other books

[@isaacs2008, Chapters 6 and 7] treats Frobenius complements and Thompson's theorem. [@isaacs1976, Chapter 7] has exceptional characters. [@huppert1967, Chapter V] has a long section on Frobenius groups. [@dixon1996, Chapters 3 and 7] connects them with permutation groups and near-fields.

Mathlib has the parts of Section 6.5 on the bijection and on automorphisms of order 2, as `MonoidHom.FixedPointFree` [@mathlib2026]. Frobenius groups and near-fields are not there.
