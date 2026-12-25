---
title: Ghi chú
source: content/A6-modules/13-central-simple-algebras/notes.md
source_hash: "713fcb38"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hamilton tìm ra các quaternion năm 1843 và mô tả chúng năm 1844 [@hamilton1844]. Năm 1878, Frobenius chỉ ra rằng $\mathbb{R}$, $\mathbb{C}$ và $\mathbb{H}$ là các đại số chia thực duy nhất [@frobenius1878], và đó là @thm:csa-frobenius. Năm 1905, Wedderburn chứng minh @thm:csa-little-wedderburn [@wedderburn1905]. Dickson đưa ra một chứng minh trong cùng năm đó. Chứng minh bằng phương trình lớp trong @sec:csa-little-wedderburn là chứng minh của Witt năm 1931 [@witt1931].

Năm 1927, Skolem chứng minh @thm:csa-skolem-noether [@skolem1927], và năm 1933 Noether tìm lại định lý này, trong cách tiếp cận các đại số qua môđun của bà [@noether1933]. Năm 1929, Brauer định nghĩa nhóm các lớp đại số [@brauer1929] và nghiên cứu các trường phân rã của chúng, như trong @exr:csa-brauer1929. Năm 1932, Brauer, Hasse và Noether chứng minh rằng mỗi đại số chia tâm trên một trường số đều là cyclic [@brauerhassenoether1932], và Albert tìm ra cùng kết quả đó trong công trình chung với Hasse.

## Đi tiếp từ đây

A10 tính $\operatorname{Br}(L/k) \cong H^2(G, L^\times)$ bằng đối đồng điều Galois, và T6 tìm các nhóm Brauer của các trường địa phương và các trường toàn cục. A8 dùng @thm:csa-little-wedderburn và @thm:csa-skolem-noether cho các biểu diễn trên những trường không đóng đại số. Chương 14 chỉ ra rằng tương đương Brauer là tương đương Morita: $A$ và $M_n(A)$ có cùng các môđun.

Trong Mathlib [@mathlib2026], `QuaternionAlgebra R a b c` có $i^2 = a + bi$ và $j^2 = c$, nên $(a, b)_k$ là `ℍ[k, a, 0, b]`, viết gọn là `ℍ[k, a, b]`. `Quaternion.normSq` là chuẩn của `ℍ[R]`, tức trường hợp $a = b = -1$ của @eq:csa-norm, và `Quaternion.instDivisionRing` làm cho `ℍ[R]` thành một vành chia trên một trường được sắp. `Algebra.IsCentral` và `IsSimpleRing` cho @def:csa-central-simple, và `Subalgebra.centralizer` là @def:csa-centralizer. `IsBrauerEquivalent` là @def:csa-brauer-equivalence, và `BrauerGroup K` là tập các lớp, nhưng vẫn chưa có luật nhóm của @thm:csa-brauer-group. Thể hiện `littleWedderburn` là @thm:csa-little-wedderburn. Tìm trong Mathlib, ta không thấy định lý Skolem-Noether, định lý tâm hóa tử kép hay định lý Frobenius nào.

## Sách khác

[@lam2001] xử lý các vành chia trong Chương 5: định lý nhỏ Wedderburn, các đại số quaternion và các đại số cyclic, và các trường con tối đại cùng định lý Skolem-Noether và định lý tâm hóa tử kép.
