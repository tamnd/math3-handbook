---
title: "Ghi chú"
source: content/A7-commutative-algebra/03-noetherian-artinian/notes.md
source_hash: "23eaa591"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1921 của Noether đặt điều kiện dây chuyền tăng làm nền móng cho lý thuyết iđêan [@noether1921]. Năm 1927, Artin chuyển lý thuyết các đại số hữu hạn chiều sang các vành thỏa cả hai điều kiện dây chuyền. Năm 1935, Akizuki chứng minh rằng một vành giao hoán có đơn vị $1$ thỏa điều kiện dây chuyền giảm thì cũng thỏa điều kiện dây chuyền tăng [@akizuki1935]. Hopkins năm 1939 với các iđêan trái và Levitzki năm 1940 với các iđêan phải chứng minh cùng kết quả đó cho các vành không nhất thiết giao hoán [@hopkins1939; @levitzki1940]. Năm 1950, Cohen chỉ ra rằng các iđêan nguyên tố quyết định một vành có là Noether hay không [@cohen1950]. Bài báo của ông cũng nghiên cứu các vành $A$ mà $A/I$ là Artin với mọi iđêan $I \neq 0$. Chứng minh @thm:nart-akizuki bằng xích @eq:nart-chain theo Atiyah và Macdonald [@atiyahmacdonald1969, Chapters 6 and 8].

## Đi tiếp từ đây

Chương 4 tách các iđêan $(x^2, xy)$ và $(x^2, xy, y^3)$ của chương này thành các mảnh nguyên sơ, và hóa ra một iđêan có căn tối đại là iđêan nguyên sơ. Chương 7 chứng minh định lý iđêan chính của Krull bằng độ dài của một vành địa phương Artin. Chương 9 nghiên cứu độ dài của $A/\mathfrak{q}^n$ như một hàm theo $n$, mà @exr:nart-powers tính cho một vành đa thức. Các vành phân bậc của chương đó được sinh trên một vành Artin. Chương 11 xét không gian $\mathfrak{m}/\mathfrak{m}^2$ của @fig:nart-fat-points như không gian đối tiếp xúc của một vành địa phương.

Trong Mathlib [@mathlib2026], các vành này là `IsNoetherianRing` và `IsArtinianRing`. Phần 3 của @prop:nart-stability là `Polynomial.isNoetherianRing` và `MvPolynomial.isNoetherianRing` cùng với các thương, và phần 2 là `IsLocalization.isNoetherianRing`. Quy nạp Noether là `IsNoetherian.induction`. @thm:nart-cohen là `IsNoetherianRing.of_prime`, và @prop:nart-principal-primes là `IsPrincipalIdealRing.of_prime`. @prop:nart-primes-maximal là instance `IsArtinianRing.isMaximal_of_isPrime`, và tính lũy linh của căn là `IsArtinianRing.isNilpotent_jacobson`. @thm:nart-akizuki là `isArtinianRing_iff_isNoetherianRing_krullDimLE_zero`. Với @thm:nart-structure, `IsArtinianRing.equivPi` xử lý các vành Artin rút gọn, tức là các tích của các trường, còn `MaximalSpectrum.toPiLocalizationEquiv` cho tích các địa phương hóa trong trường hợp tổng quát. Độ dài là `Module.length`, và @prop:nart-finite-algebra bắt đầu từ `IsArtinianRing.of_finite`. Với @cor:nart-discrete, thư viện có `PrimeSpectrum.discreteTopology_iff_finite_and_krullDimLE_zero`. Tính hữu hạn của các iđêan nguyên tố tối tiểu là `minimalPrimes.finite_of_isNoetherianRing`.

## Sách khác

[@atiyahmacdonald1969, Chapters 6 to 8] trình bày các điều kiện dây chuyền, vành Noether và vành Artin, cùng với định lý cấu trúc. [@eisenbud1995, Section 2.4] trình bày các vành và môđun có độ dài hữu hạn, cùng với định lý cấu trúc cho vành Artin. [@matsumura1986] trình bày định lý Akizuki và định lý Cohen cùng nhau.
