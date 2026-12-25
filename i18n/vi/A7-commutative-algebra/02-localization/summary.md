---
title: "Tóm tắt"
source: content/A7-commutative-algebra/02-localization/summary.md
source_hash: "c99c75b0"
translator: agent
reviewed_by: ""
---

- Địa phương hóa $S^{-1}A$ của một vành bất kỳ gồm các phân số $a/s$, với $a/s = b/t$ khi $u(at - bs) = 0$ với một $u \in S$ nào đó (@def:lclz-localization). Hạt nhân của ánh xạ chính tắc là tập các phần tử bị một $s \in S$ nào đó triệt tiêu. Vành này là vành phổ dụng trong đó các phần tử của $S$ trở thành khả nghịch (@thm:lclz-universal).
- Các trường hợp chính là $A_f$, với $A_f \cong A[x]/(fx - 1)$ (@prop:lclz-away-quotient), và $A_{\mathfrak{p}}$ với một iđêan nguyên tố $\mathfrak{p}$. Chẳng hạn $(\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e$ (@prop:lclz-z12).
- Mọi iđêan của $S^{-1}A$ đều là iđêan mở rộng, và các iđêan nguyên tố của $S^{-1}A$ tương ứng với các iđêan nguyên tố của $A$ không giao với $S$ (@thm:lclz-prime-correspondence). Vậy $\operatorname{Spec} A_f$ là $D(f)$, và $\operatorname{Spec} A_{\mathfrak{p}}$ là tập các iđêan nguyên tố nằm trong $\mathfrak{p}$.
- Vành $A_{\mathfrak{p}}$ là vành địa phương với iđêan tối đại $\mathfrak{p}A_{\mathfrak{p}}$ (@prop:lclz-local), và $\operatorname{ht}\mathfrak{p} = \dim A_{\mathfrak{p}}$ (@prop:lclz-height).
- Phép địa phương hóa môđun là khớp và giao hoán với tổng hữu hạn, giao hữu hạn, thương và căn (@prop:lclz-operations). Địa phương hóa của vành Noether là vành Noether (@prop:lclz-noetherian).
- Tính triệt tiêu, tính đơn ánh, tính toàn ánh, tính khớp và tính rút gọn là các tính chất địa phương (@prop:lclz-exact-local, @prop:lclz-reduced-local). Còn các tính chất là miền nguyên, là vành Noether và là môđun tự do thì không.
- Với một môđun hữu hạn sinh, $\operatorname{Supp} M = V(\operatorname{Ann}(M))$, một tập đóng (@thm:lclz-support). Giá cộng lại dọc theo các dãy khớp (@prop:lclz-support-exact).
- Mỗi iđêan nguyên tố có trường thặng dư $k(\mathfrak{p}) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$, trường các thương của $A/\mathfrak{p}$. Thớ của $\operatorname{Spec} B \to \operatorname{Spec} A$ trên $\mathfrak{p}$ là phổ của $B \otimes_A k(\mathfrak{p})$ (@thm:lclz-fibre).
- Theo bổ đề Nakayama, $M_{\mathfrak{p}}$ cần $\dim_{k(\mathfrak{p})} M_{\mathfrak{p}}/\mathfrak{p}M_{\mathfrak{p}}$ phần tử sinh (@prop:lclz-generators). Nó cần nhiều nhất $j$ phần tử sinh đúng khi $\operatorname{Fitt}_j(M) \not\subseteq \mathfrak{p}$ (@prop:lclz-fitting-generators).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S^{-1}A$ | địa phương hóa của một vành $A$ tại một tập nhân $S$ | @sec:lclz-opening |
| $A_f$ | địa phương hóa của $A$ tại các lũy thừa của $f$ | @sec:lclz-examples |
| $A_{\mathfrak{p}}$ | địa phương hóa của $A$ tại phần bù của một iđêan nguyên tố $\mathfrak{p}$ | @sec:lclz-examples |
| $\operatorname{Supp} M$ | giá của một môđun $M$, các iđêan nguyên tố $\mathfrak{p}$ với $M_{\mathfrak{p}} \ne 0$ | @sec:lclz-support |
| $k(\mathfrak{p})$ | trường thặng dư của một iđêan nguyên tố $\mathfrak{p}$, $A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$ | @sec:lclz-fibres |
