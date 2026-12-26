---
title: Notes
---

## History

Claude Shannon proved in 1948 that the number of bits for each letter in a coded block can come close to the entropy, and that no coding does better in the limit [@shannon1948]. The inequality for prefix-free codes is in the master's thesis of Leon Kraft of 1949 [@kraft1949]. Brockway McMillan proved it for all uniquely decodable codes in 1956 [@mcmillan1956]. August Sardinas and George Patterson gave the test with rests in 1953 [@sardinaspatterson1953]. David Huffman published his algorithm in 1952 [@huffman1952]. Robert Gallager found the bound @eq:srcd-gallager in 1978 [@gallager1978].

The code of @sec:srcd-elias has its name from Shannon, Robert Fano and Peter Elias, although Elias did not invent it [@verdu1998]. Jorma Rissanen described a code with rational numbers in 1976 [@rissanen1976]. With Glen Langdon he gave a general form in 1979 [@rissanenlangdon1979]. Ian Witten, Radford Neal and John Cleary published a coder in 1987 that many programs have used [@wittenneal1987]. Alistair Moffat, Radford Neal and Ian Witten improved it in 1998 [@moffat1998].

## Where it goes

Chapter 6 uses arithmetic codes with models that learn from the text, and it treats codes that need no model. Chapter 11 allows errors in the text that comes back and asks for the least number of bits. D12 treats Huffman's algorithm as a greedy algorithm and gives its running time.

## Other books

Thomas Cover and Joy Thomas treat codes for one letter and Huffman's code in Chapter 5, and arithmetic codes in Chapter 13 [@coverthomas2006]. Yury Polyanskiy and Yihong Wu study codes of variable length in their Chapter 10 and universal codes in Chapter 13 [@polyanskiywu2025].

## Lean

Mathlib defines `InformationTheory.IsPrefixFree` and `InformationTheory.IsUniquelyDecodable` for sets of words. It proves that a prefix-free code without the empty word is uniquely decodable (`InformationTheory.IsPrefixFree.isUniquelyDecodable`). It also has the inequalities of Kraft and McMillan as `InformationTheory.IsPrefixFree.finsetSum_one_div_card_pow_length_le_one` and `InformationTheory.IsUniquelyDecodable.finsetSum_one_div_card_pow_length_le_one` [@mathlib2026]. The converse of Kraft's inequality, Huffman's theorem and arithmetic codes were not found there.
