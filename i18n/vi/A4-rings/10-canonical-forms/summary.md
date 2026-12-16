---
title: Tóm tắt
source: content/A4-rings/10-canonical-forms/summary.md
source_hash: "a6f3b9c0"
translator: agent
reviewed_by: ""
---

- Một toán tử $T$ trên một không gian $V$ có số chiều hữu hạn biến $V$ thành một môđun xoắn hữu hạn sinh $V_T$ trên $F[x]$ (@def:canf-module-of-operator). Các môđun con của nó là các không gian con $T$-bất biến, các môđun con cyclic của nó là các không gian con cyclic, và linh hóa tử của nó là $(m_T)$ (@prop:canf-submodules-invariant, @prop:canf-annihilator-minpoly).
- Với mọi trường, $0 \to F[x]^n \to F[x]^n \to V_A \to 0$ với ánh xạ thứ nhất là $xI - A$ là khớp, nên $xI - A$ biểu diễn $V_A$ (@thm:canf-presentation).
- Dạng chuẩn Smith của $xI - A$ là $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$. Định lý cấu trúc cho $V_A \cong \bigoplus F[x]/(d_i)$, và cơ sở $1, x, \dots$ của mỗi hạng tử cho dạng chính tắc hữu tỉ $C(d_1) \oplus \dots \oplus C(d_s)$, là duy nhất (@thm:canf-rational, @alg:canf-rational).
- $A$ và $B$ đồng dạng khi và chỉ khi $V_A \cong V_B$, khi và chỉ khi $xI - A$ và $xI - B$ có cùng dạng chuẩn Smith. Các nhân tử bất biến là một danh sách đầy đủ các bất biến đồng dạng, và chúng không đổi khi trường lớn lên (@thm:canf-similarity, @prop:canf-field-extension).
- Khi $\chi_A$ tách, mỗi ước sơ cấp $(x - \lambda)^e$ cho một khối Jordan $J_e(\lambda)$, và dạng Jordan tồn tại và duy nhất (@thm:canf-jordan). Số các khối cho $\lambda$ có cỡ ít nhất $k$ là $\operatorname{rank}(A - \lambda I)^{k-1} - \operatorname{rank}(A - \lambda I)^k$ (@prop:canf-block-count, @alg:canf-jordan).
- $\chi_A = d_1 \cdots d_s$ và $m_A = d_s$, nên $\chi_A(A) = 0$ (@thm:canf-cayley-hamilton). $m_A \mid \chi_A \mid m_A^{\,s}$ (@cor:canf-char-min), và $A$ chéo hóa được khi và chỉ khi $m_A$ là tích của các nhân tử tuyến tính phân biệt (@prop:canf-diagonalizable).
- Định lý cấu trúc trên $\mathbb{Z}$ và trên $F[x]$ là một định lý. Số nguyên tố ứng với đa thức bất khả quy, nhóm cyclic ứng với ma trận đồng hành, cấp ứng với $\chi_T$, số mũ ứng với $m_T$, và các nhóm cấp $p^n$ ứng với các ma trận lũy linh cỡ $n \times n$ (@sec:canf-dictionary).
- Trên một trường có $q$ phần tử, có $q^2 + q$ lớp đồng dạng của các ma trận cỡ $2 \times 2$, và $\mathrm{GL}_2$ có $q^2 - 1$ lớp liên hợp (@prop:canf-classes-gl2).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_T$ | môđun trên $F[x]$ của một toán tử $T$ | @sec:canf-module |
| $m_T$ | đa thức tối tiểu của $T$, phần tử sinh của linh hóa tử của $V_T$ | @sec:canf-module |
| $\chi_A$ | đa thức đặc trưng $\det(xI - A)$, tích của các nhân tử bất biến | @sec:canf-cayley-hamilton |
| $J_k(\lambda)$ | khối Jordan cỡ $k$ với giá trị riêng $\lambda$ | @sec:canf-jordan |
| $\mathrm{GL}_n(F)$ | nhóm các ma trận khả nghịch cỡ $n \times n$ trên $F$ | @sec:canf-finite-fields |
