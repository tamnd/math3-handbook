---
title: "Ghi chú"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/notes.md
source_hash: "68fc0c31"
translator: agent
reviewed_by: ""
---

## Lịch sử

Krull chứng minh định lý iđêan chính năm 1928, trong một bài báo về các xích iđêan nguyên tố [@krull1928b]. Chứng minh của ông dùng lũy thừa ký hiệu, như chứng minh trong @sec:kpit-principal. Mười năm sau, ông đưa vào các vành địa phương dưới tên Stellenringe và nghiên cứu chiều của chúng [@krull1938]. Beachy và Weakley theo lập luận của Krull trong các vành không nhất thiết Noether [@beachyweakley1984], như @exr:kpit-krull-argument làm. Vành Noether có chiều vô hạn trong @sec:kpit-examples là của Nagata [@nagata1962].

## Đi tiếp từ đây

Chương 9 chứng minh rằng chiều của một vành địa phương Noether là số phần tử sinh ít nhất của một iđêan định nghĩa. Chương đó gọi các phần tử của @thm:kpit-converse, phần 2, là một hệ tham số. Chương 11 nghiên cứu các vành địa phương có đẳng thức trong @eq:kpit-embedding-bound, tức các vành địa phương chính quy. Chương 12 chứng minh đẳng thức trong @prop:kpit-fibre-dimension cho các ánh xạ phẳng.

Trong Mathlib [@mathlib2026], độ cao của một iđêan là `Ideal.height`, nhận giá trị trong `ℕ∞`. Độ cao của một iđêan nguyên tố cũng là hàm này, vì bản thân định nghĩa độ cao của iđêan nguyên tố là riêng tư. `Ideal.finiteHeight_of_isNoetherianRing` cho tính hữu hạn của độ cao trong một vành Noether. @prop:kpit-avoidance là `Ideal.subset_union_prime`, ở dạng mạnh hơn của @exr:kpit-avoidance. @thm:kpit-principal là `Ideal.height_le_one_of_isPrincipal_of_mem_minimalPrimes`, và @exr:kpit-nonzerodivisor là `Ideal.height_span_singleton_eq_one_of_mem_nonZeroDivisors`. @thm:kpit-height là `Ideal.height_le_card_of_mem_minimalPrimes_span_finset`, cùng với `Ideal.height_le_spanFinrank` và `Ideal.height_le_spanRank` cho số phần tử sinh `Submodule.spanFinrank`. @cor:kpit-local-finite là `ringKrullDim_le_spanFinrank_maximalIdeal`, cùng với `IsLocalRing.maximalIdeal_height_eq_ringKrullDim`. Trường hợp $i = n$ của @exr:kpit-converse-ideals là `Ideal.exists_spanRank_eq_and_height_eq`. @thm:kpit-polynomial là `Polynomial.ringKrullDim_of_isNoetherianRing`, và theo `IsPrincipalIdealRing.ringKrullDim_eq_one`, một miền iđêan chính không phải trường có chiều $1$. Bất đẳng thức của @prop:kpit-fibre-dimension là `Ideal.height_le_height_add_of_liesOver`, và đẳng thức khi có tính đi xuống là `Ideal.height_eq_height_add_of_liesOver_of_hasGoingDown`. @prop:kpit-ufd là `UniqueFactorizationMonoid.iff_forall_isPrincipal_of_height_eq_one`. Chúng tôi không tìm thấy phát biểu của @prop:kpit-height-dim cho các iđêan trong Mathlib.

## Sách khác

[@atiyahmacdonald1969] trình bày định lý này như một phần của lý thuyết chiều cho các vành địa phương Noether. [@eisenbud1995] có một chương về định lý iđêan chính và hệ tham số. [@matsumura1986] có một chương về lý thuyết chiều.
