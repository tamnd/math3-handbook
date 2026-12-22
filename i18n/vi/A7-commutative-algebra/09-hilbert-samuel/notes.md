---
title: "Ghi chú"
source: content/A7-commutative-algebra/09-hilbert-samuel/notes.md
source_hash: "6ef38f0c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1890 của Hilbert chứa định lý cơ sở và lý thuyết syzygy của ông [@hilbert1890]. Như một ứng dụng, bài báo cho định lý đứng sau chương này. Với một iđêan thuần nhất $I$, hãy đếm các điều kiện tuyến tính độc lập để một dạng bậc $n$ nằm trong $I$. Với $n$ đủ lớn, số các điều kiện này là một đa thức theo $n$. Số này là hàm Hilbert của thương theo $I$. Chứng minh của ông giải iđêan bằng các môđun tự do, một con đường mà A10 đi theo. Phép quy nạp theo các phần tử sinh dùng ở đây ngắn hơn và đúng trên một vành Artin. Krull dựng lý thuyết số chiều của các vành địa phương từ các xích iđêan nguyên tố vào năm 1938 [@krull1938]. Bài báo năm 1943 của Chevalley nghiên cứu tôpô và đầy đủ hóa của một vành địa phương [@chevalley1943]. Samuel định nghĩa bội của một iđêan định nghĩa qua độ dài của các thương theo các lũy thừa của nó, và dùng bội cho giao của các đa tạp [@samuel1951]. Các bài giảng của Serre viết cùng số này thành một tổng đan dấu các độ dài của các môđun đồng điều, và định nghĩa các bội giao bằng Tor [@serre1965].

## Đi tiếp từ đây

A6 kết thúc chương về độ dài với nhận xét rằng độ dài đo các bội. @prop:hsam-plane-curve giữ lời hứa đó. Chương 11 nghiên cứu các vành địa phương có đẳng thức trong @eq:hsam-embedding, tức là các vành chính quy, và chúng có bội $1$. Chương 13 tính hàm Hilbert từ các iđêan khởi đầu. A16 nghiên cứu các vành Cohen-Macaulay, trong đó $e(\mathfrak{q}, A) = \ell(A/\mathfrak{q})$ với các iđêan $\mathfrak{q}$ sinh bởi các hệ tham số. Bậc của một đa tạp xạ ảnh và định lý Bézout trong G7 đến từ đa thức Hilbert.

Trong Mathlib [@mathlib2026], một vành phân bậc là `GradedRing`, và là `GradedAlgebra` khi ở trên một vành cơ sở. Một iđêan thuần nhất là `Ideal.IsHomogeneous`, hoặc một phần tử của `HomogeneousIdeal`, và một dạng là `MvPolynomial.IsHomogeneous`. Đa thức của một chuỗi $p(t)/(1 - t)^d$ là `Polynomial.hilbertPoly`, cùng với `Polynomial.existsUnique_hilbertPoly`. Tệp này cũng cho bậc của nó, `Polynomial.natDegree_hilbertPoly_of_ne_zero_of_rootMultiplicity_lt`, như trong phần 3 của @thm:hsam-hilbert. Độ dài là `Module.length`, nhận giá trị trong `ℕ∞`, và nó cộng tính theo `Module.length_eq_add_of_exact`. Iđêan tối đại và trường thặng dư là `IsLocalRing.maximalIdeal` và `IsLocalRing.ResidueField`. Bất đẳng thức @eq:hsam-embedding là `ringKrullDim_le_spanFinrank_maximalIdeal`, trong đó vế phải là số phần tử sinh ít nhất của $\mathfrak{m}$. Đẳng thức $\dim A = \delta(A)$ có ở đó bằng ngôn ngữ độ cao. Hãy áp dụng `Ideal.exists_finset_card_eq_height_of_isNoetherianRing` và `Ideal.height_le_iff_exists_minimalPrimes` cho $\mathfrak{m}$, cùng với `IsLocalRing.maximalIdeal_height_eq_ringKrullDim`. Phần 3 của @prop:hsam-hypersurface là `ringKrullDim_quotient_span_singleton_succ_eq_ringKrullDim`. Chúng tôi không tìm thấy định lý Hilbert cho môđun, hàm Hilbert-Samuel, hệ tham số hay bội của một vành địa phương trong thư viện, nên các phần này sẽ là mới.

## Sách khác

[@atiyahmacdonald1969, Chapter 11] đi theo cùng con đường này trong vài trang. Chương “Dimension and Hilbert-Samuel Polynomials” của [@eisenbud1995] cho nhiều ví dụ từ hình học. [@matsumura1986, Section 14] đi xa hơn với các hệ tham số và bội, và so sánh một iđêan với các iđêan tham số nằm trong nó.
