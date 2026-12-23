---
title: "Tóm tắt"
source: content/A7-commutative-algebra/12-flatness/summary.md
source_hash: "b64e409f"
translator: agent
reviewed_by: ""
---

- Một môđun $M$ là phẳng đúng khi $I \otimes_A M \to M$ là đơn ánh với mọi iđêan hữu hạn sinh $I$ (@thm:flt-ideal-criterion), và cũng đúng khi mọi hệ thức $\sum_i a_i x_i = 0$ trong $M$ đều tầm thường (@thm:flt-equational).
- Trên một miền iđêan chính hoặc một miền Dedekind, phẳng nghĩa là không xoắn (@prop:flt-pid, @prop:flt-dedekind). Trên $k[x, y]$, iđêan $(x, y)$ không xoắn và không phẳng.
- Tính phẳng là một tính chất địa phương (@prop:flt-local). Các giới hạn thuận và các địa phương hóa của các môđun phẳng là phẳng (@prop:flt-limits).
- Một môđun phẳng hữu hạn sinh trên một vành địa phương là tự do (@thm:flt-local-free). Với các môđun có trình bày hữu hạn, phẳng, xạ ảnh và tự do địa phương là như nhau, và các iđêan Fitting cho biết hạng (@prop:flt-projective).
- Tính phẳng được bảo toàn qua phép đổi cơ sở và phép hợp thành (@prop:flt-base-change). Một đồng cấu phẳng là phẳng trung thành đúng khi nó là toàn ánh trên các phổ (@thm:flt-faithful). Các đồng cấu địa phương phẳng là phẳng trung thành (@cor:flt-local-faithful).
- Các đồng cấu phẳng có tính đi xuống (@thm:flt-going-down). Với các vành địa phương Noether, điều này cho $\dim B = \dim A + \dim B/\mathfrak{m}B$ (@prop:flt-dimension-formula).
- Đầy đủ hóa $I$-adic của một vành Noether là phẳng, và là phẳng trung thành đúng khi $I$ nằm trong căn Jacobson (@prop:flt-completion).
- Họ $xy = t$ là phẳng trên đường thẳng $t$ trong mọi đặc số. Bản đồ của phép nổ $y \mapsto xu$ không phẳng, mặc dù nó không xoắn (@ex:flt-dimension, @ex:flt-families).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu_I$ | ánh xạ $I \otimes_A M \to M$, $a \otimes m \mapsto am$, với một iđêan $I$ | @sec:flt-ideal-criterion |
| $M^+$ | môđun đặc trưng của $M$ | @sec:flt-ideal-criterion |
| $M_{\mathfrak{p}}$ | địa phương hóa của $M$ tại một iđêan nguyên tố $\mathfrak{p}$ | @sec:flt-local |
| $\operatorname{Fitt}_j(M)$ | iđêan Fitting thứ $j$ của $M$, với $\operatorname{Fitt}_{-1}(M) = 0$ | @sec:flt-local |
| $k(\mathfrak{p})$ | trường thặng dư tại $\mathfrak{p}$ | @sec:flt-local |
| $\hat{A}$ | đầy đủ hóa $I$-adic của một vành $A$ | @sec:flt-completion |
| $P_{\mathfrak{p}}$ | đa thức Hilbert của thớ trên một iđêan nguyên tố $\mathfrak{p}$ | @sec:flt-families |
