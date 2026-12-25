---
title: "Tóm tắt"
source: content/A7-commutative-algebra/04-primary-decomposition/summary.md
source_hash: "d5c3514d"
translator: agent
reviewed_by: ""
---

- Một iđêan có căn tối đại là nguyên sơ (@prop:pdec-maximal-radical). Một lũy thừa của một iđêan nguyên tố không nhất thiết nguyên sơ: trên nón $xy = z^2$, iđêan $\mathfrak{p} = (x, z)$ có $\mathfrak{p}^2 = (x) \cap \mathfrak{m}^2$ (@prop:pdec-power-not-primary).
- Lũy thừa ký hiệu $\mathfrak{p}^{(n)}$ là iđêan $\mathfrak{p}$-nguyên sơ nhỏ nhất chứa $\mathfrak{p}^n$ (@prop:pdec-symbolic).
- Một phân tích nguyên sơ tối tiểu có các căn đôi một khác nhau và không có mảnh thừa. Trên một vành Noether, mọi iđêan $I \neq A$ đều có một phân tích như vậy (@prop:pdec-minimal-exists).
- Định lý duy nhất thứ nhất: các căn của một phân tích tối tiểu của $I$ là các iđêan nguyên tố trong số các $\operatorname{rad}(I : x)$. Do đó chúng chỉ phụ thuộc vào $I$ (@thm:pdec-first-uniqueness).
- Trên một vành Noether, $\operatorname{Ass} M$ khác rỗng khi $M \neq 0$, hữu hạn khi $M$ hữu hạn sinh, và hợp của nó là tập các ước của không trên $M$ (@prop:pdec-ass-nonempty, @prop:pdec-ass-finite, @thm:pdec-zero-divisors).
- Các iđêan nguyên tố liên kết hành xử tốt dọc theo dãy khớp và địa phương hóa (@prop:pdec-ass-exact). Các phần tử tối tiểu của $\operatorname{Ass} M$ và $\operatorname{Supp} M$ trùng nhau (@thm:pdec-ass-supp).
- Các căn của một phân tích tối tiểu của $I$ lập thành $\operatorname{Ass}(A/I)$ (@prop:pdec-ass-decomposition). Các căn cô lập là các iđêan nguyên tố tối tiểu của $I$ (@prop:pdec-isolated-minimal).
- Định lý duy nhất thứ hai: thành phần tại một iđêan nguyên tố cô lập $\mathfrak{p}$ là phép co của $I A_{\mathfrak{p}}$ (@thm:pdec-second-uniqueness). Các thành phần tại các iđêan nguyên tố nhúng có thể di chuyển, như với $(x^2, xy)$.
- Mọi môđun con thực sự của một môđun Noether đều là giao của các môđun con bất khả quy, và chúng là nguyên sơ (@prop:pdec-irreducible-primary). Vậy các môđun con có phân tích nguyên sơ, với các căn là $\operatorname{Ass}(M/N)$ (@cor:pdec-modules).
- Một iđêan đơn thức tách thành $(I, uv) = (I, u) \cap (I, v)$ với các đơn thức $u$, $v$ không có biến chung (@prop:pdec-monomial), và @alg:pdec-monomial biến điều này thành một phân tích tối tiểu.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(I : x)$ | thương iđêan, gồm các $a$ với $ax \in I$ | @sec:pdec-primary |
| $\mathfrak{p}^{(n)}$ | lũy thừa ký hiệu thứ $n$ của một iđêan nguyên tố $\mathfrak{p}$ | @sec:pdec-primary |
| $\operatorname{Ass} M$ | tập các iđêan nguyên tố liên kết của một môđun $M$ | @sec:pdec-associated |
