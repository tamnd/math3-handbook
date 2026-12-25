---
title: "Ghi chú"
source: content/A7-commutative-algebra/04-primary-decomposition/notes.md
source_hash: "baff9dd1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1905, Lasker chứng minh rằng mọi iđêan của một vành đa thức với hệ số phức hoặc hệ số nguyên đều là giao của hữu hạn iđêan nguyên sơ [@lasker1905]. Chuyên khảo năm 1916 của Macaulay nghiên cứu các phân tích này cho iđêan đa thức, mà ông gọi là các hệ môđula [@macaulay1916]. Chuyên khảo đó cho một chứng minh mới của định lý Lasker rằng một iđêan hạng $r$ sinh bởi $r$ đa thức là không trộn lẫn, chủ đề của @exr:pdec-macaulay. Bài báo năm 1921 của Noether giải phóng lý thuyết khỏi đa thức [@noether1921]. Từ điều kiện dây chuyền tăng, bà suy ra phân tích thành các iđêan bất khả quy và chứng minh rằng các iđêan bất khả quy là nguyên sơ. Bài báo của bà cũng chứng minh rằng các căn và các thành phần cô lập của một phân tích ngắn nhất là duy nhất.

## Đi tiếp từ đây

Chương 7 chứng minh định lý iđêan chính của Krull bằng các lũy thừa ký hiệu của @def:pdec-symbolic-power và các độ dài của Chương 3. Chương 13 tính giao của các iđêan bằng cơ sở Gröbner, bước mà các thuật toán phân tích tổng quát dựa vào. Các iđêan nguyên tố tối tiểu của @sec:prsp-irreducible trở lại ở đây thành các iđêan nguyên tố cô lập. Các giá của @sec:lclz-support trở thành các bao đóng của các iđêan nguyên tố liên kết.

Trong Mathlib [@mathlib2026], một iđêan nguyên sơ là `Ideal.IsPrimary`, với `Ideal.isPrimary_iff`, và căn của nó là nguyên tố theo `Ideal.isPrime_radical`. @lem:pdec-intersection cho hai iđêan là `Ideal.IsPrimary.inf`, và @prop:pdec-maximal-radical là `Ideal.isPrimary_of_isMaximal_radical`. Một môđun con nguyên sơ là `Submodule.IsPrimary`, và một môđun con bất khả quy thỏa `InfIrred`. Phần 2 của @prop:pdec-irreducible-primary là `InfIrred.isPrimary`, và phần 1 suy ra từ `exists_infIrred_decomposition`. Sự tồn tại của phân tích là `IsLasker`, với `Submodule.isLasker` cho các môđun Noether, và `Submodule.IsLasker.exists_isMinimalPrimaryDecomposition` làm cho chúng tối tiểu, theo nghĩa của `Submodule.IsMinimalPrimaryDecomposition`. @thm:pdec-first-uniqueness, ở dạng của @cor:pdec-modules, là `Submodule.IsMinimalPrimaryDecomposition.image_radical_eq_associated_primes`. Thư viện có dạng của @exr:pdec-second-uniqueness cho các tập cô lập là `Submodule.IsMinimalPrimaryDecomposition.comap_localized₀_eq_iInf`. Các iđêan nguyên tố liên kết là `IsAssociatedPrime` và `associatedPrimes`, với `associatedPrimes.nonempty` và `associatedPrimes.finite`. Ở đó $\mathfrak{p}$ là căn của một linh hóa tử $\operatorname{Ann}(x)$. Trên một vành Noether, đây là khái niệm của @def:pdec-associated-prime, theo `isAssociatedPrime_iff`. @thm:pdec-zero-divisors là `biUnion_associatedPrimes_eq_zero_divisors`, và phần 1 của @prop:pdec-ass-exact là `associatedPrimes.subset_of_injective` cùng với `associatedPrimes.subset_union_of_exact`. Một trường hợp của @prop:pdec-ass-decomposition là `associatedPrimes.eq_singleton_of_isPrimary`. Với @thm:pdec-ass-supp, `Ideal.IsMinimalPrimaryDecomposition.minimalPrimes_subset_image_radical` cho một chiều bao hàm đối với iđêan.

## Sách khác

[@atiyahmacdonald1969, Chapter 4] trình bày phân tích nguyên sơ và cả hai định lý duy nhất mà không dùng điều kiện dây chuyền, và [@atiyahmacdonald1969, Chapter 7] bổ sung trường hợp Noether. Chương “Associated Primes and Primary Decomposition” của [@eisenbud1995] xuất phát từ các iđêan nguyên tố liên kết và làm việc với môđun xuyên suốt. [@matsumura1986] trình bày iđêan nguyên tố liên kết và phân tích nguyên sơ của môđun trong vài trang.
