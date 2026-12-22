---
title: "Tóm tắt"
source: content/A7-commutative-algebra/10-valuations-dedekind/summary.md
source_hash: "a6752791"
translator: agent
reviewed_by: ""
---

- Một vành định giá $V$ của $K$ chứa $\alpha$ hoặc $\alpha^{-1}$ với mỗi $\alpha \in K$ khác không. Nó là vành địa phương và đóng nguyên, và các iđêan hữu hạn sinh của nó là iđêan chính (@prop:dede-valuation-local). Vành định giá và định giá xác định lẫn nhau (@prop:dede-value-group).
- Với mọi vành con địa phương của một trường, có một vành định giá của trường đó trội hơn nó (@thm:dede-existence). Vậy bao đóng nguyên của một vành trong một trường là một giao của các vành định giá (@cor:dede-intersection).
- Với một miền nguyên Noether địa phương có số chiều $1$, các điều sau là tương đương: nó là một DVR, nó đóng nguyên, iđêan tối đại của nó là iđêan chính, các iđêan khác không của nó là các lũy thừa của iđêan tối đại (@thm:dede-dvr). Một trường là một vành định giá và không phải là một DVR.
- Một miền Dedekind là một miền nguyên Noether đóng nguyên có số chiều không quá $1$. Với một miền nguyên Noether, điều này nghĩa là địa phương hóa tại mỗi iđêan nguyên tố khác không là một DVR (@prop:dede-local). Các trường cũng được tính.
- Bao đóng nguyên của một miền Dedekind trong một mở rộng tách được hữu hạn là một miền Dedekind (@prop:dede-closure). Vậy các vành số nguyên là miền Dedekind.
- Một miền nguyên là miền Dedekind đúng khi các iđêan phân khác không của nó khả nghịch (@thm:dede-invertible). Khi đó chúng tạo thành một nhóm, và mỗi iđêan phân là một tích các lũy thừa của các iđêan nguyên tố với các số mũ $v_{\mathfrak{p}}(I)$ (@thm:dede-factorization).
- Thặng dư và định giá có thể cho trước tại hữu hạn iđêan nguyên tố (@prop:dede-crt). Mọi iđêan có hai phần tử sinh, và phần tử thứ nhất có thể là một phần tử khác không bất kỳ (@prop:dede-two-generators).
- Nhóm lớp là nhóm các iđêan phân khác không chia theo các iđêan phân chính. Nó tầm thường đúng với các miền iđêan chính (@prop:dede-class-trivial). Với $\mathbb{Z}[\sqrt{-5}]$, nó có cấp $2$ (@prop:dede-class-z-sqrt-5).
- Một môđun hữu hạn sinh không xoắn $M \ne 0$ trên một miền Dedekind $R$ là xạ ảnh và đẳng cấu với $R^{n-1} \oplus J$. Hạng $n$ và lớp của $J$ xác định nó (@thm:dede-steinitz).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N(\alpha)$ | chuẩn $a^2 - db^2$ của một phần tử $\alpha = a + b\sqrt d$ của $\mathbb{Z}[\sqrt d]$ | @sec:dede-opening |
| $v(\alpha)$ | giá trị của $\alpha$ dưới một định giá $v$, với $v(0) = \infty$ | @sec:dede-valuation |
| $v_{\mathfrak{p}}(I)$ | số mũ của một iđêan nguyên tố khác không $\mathfrak{p}$ trong $I$, và $v_{\mathfrak{p}}(\alpha) = v_{\mathfrak{p}}(\alpha A)$ | @sec:dede-dedekind, @sec:dede-fractional |
| $[a, b, c]$ | dạng Hermite của một iđêan của $\mathbb{Z}[\sqrt d]$, tức lưới có cơ sở $a$, $b + c\sqrt d$ | @sec:dede-fractional |
| $I^{-1}$ | nghịch đảo $\{\beta \in K : \beta I \subseteq A\}$ của một iđêan phân khác không | @sec:dede-fractional |
| $\operatorname{Cl}(A)$ | nhóm lớp iđêan của một miền Dedekind | @sec:dede-class-group |
| $[I]$ | lớp của một iđêan phân khác không $I$ trong $\operatorname{Cl}(A)$ | @sec:dede-class-group |
| $N(I)$ | chuẩn của một iđêan khác không, tức số phần tử của $A/I$ | @sec:dede-class-group |
| $T(M)$ | môđun con xoắn của $M$ | @sec:dede-modules |
