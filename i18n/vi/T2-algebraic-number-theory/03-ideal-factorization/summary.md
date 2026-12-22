---
title: "Tóm tắt"
source: content/T2-algebraic-number-theory/03-ideal-factorization/summary.md
source_hash: "47a5b06d"
translator: agent
reviewed_by: ""
---

- $\mathcal{O}_K$ là một miền Dedekind, nên mọi iđêan khác không là tích của các nguyên tố của $K$ theo đúng một cách. Mỗi nguyên tố của $K$ chứa một số nguyên tố, và trường thặng dư của nó hữu hạn (@prop:idfn-primes).
- Chứa là chia hết (@prop:idfn-divides). Tổng là ước chung lớn nhất, và giao là bội chung nhỏ nhất.
- $\operatorname{N}\mathfrak{a}$ là số phần tử của $\mathcal{O}_K/\mathfrak{a}$ (@def:idfn-norm). Nó là giá trị tuyệt đối của định thức của một cơ sở (@prop:idfn-norm-determinant), nó là $\lvert\operatorname{N}(\alpha)\rvert$ với $\mathfrak{a} = (\alpha)$ (@prop:idfn-norm-principal), và nó có tính nhân (@thm:idfn-norm-multiplicative).
- Chỉ có hữu hạn iđêan có chuẩn nhỏ hơn một chặn cho trước (@prop:idfn-finite).
- Mỗi iđêan có một ma trận ở dạng chuẩn Hermite (@def:idfn-hermite). Tổng, tích, giao và thương là các phép rút gọn hàng (@alg:idfn-ideal). Trong một trường bậc hai có thể liệt kê mọi iđêan (@prop:idfn-quadratic-ideals).
- $\operatorname{Cl}(K)$ là nhóm các iđêan modulo các iđêan chính, ở cuối một dãy khớp bắt đầu bằng các phần tử khả nghịch (@prop:idfn-exact). Nếu $\mathfrak{a}^m$ là iđêan chính và cấp của $\operatorname{Cl}(K)$ hữu hạn và nguyên tố cùng nhau với $m$, thì $\mathfrak{a}$ là iđêan chính (@lem:idfn-power-principal).
- Với một trường bậc hai ảo, mỗi lớp có một iđêan có chuẩn nhiều nhất $\sqrt{\lvert d_K\rvert/3}$ (@prop:idfn-class-bound). Các nhóm lớp cho $-5$, $-13$ và $-26$ có các cấp $2$, $2$ và $6$.
- Với nhiều nhất hai lớp, mọi cách phân tích của một số nguyên thành các phần tử bất khả quy có cùng độ dài (@thm:idfn-carlitz).
- Một iđêan có một lũy thừa là iđêan chính $\mathfrak{a}^m = (\alpha)$ gồm các bội trong $\mathcal{O}_K$ của số $\sqrt[m]{\alpha}$ thuộc một trường lớn hơn (@thm:idfn-ideal-numbers).
- $y^2 + 5 = x^3$ không có nghiệm nguyên. Với $y^2 + 26 = x^3$ nhóm lớp giải thích vì sao chứng minh đầu tiên bỏ sót $(3, \pm 1)$ (@prop:idfn-two-equations).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $v_{\mathfrak{p}}(\mathfrak{a})$ | số mũ của nguyên tố $\mathfrak{p}$ trong iđêan phân $\mathfrak{a}$ | @sec:idfn-dedekind |
| $\operatorname{N}\mathfrak{a}$ | chuẩn của iđêan $\mathfrak{a}$ | @sec:idfn-norm |
| $\operatorname{Cl}(K)$ | nhóm lớp iđêan của $K$ | @sec:idfn-classes |
| $[\mathfrak{a}]$ | lớp của iđêan phân $\mathfrak{a}$ | @sec:idfn-classes |
| $\mathfrak{a}\mathcal{O}_L$ | iđêan của $\mathcal{O}_L$ sinh bởi $\mathfrak{a}$ | @sec:idfn-ideal-numbers |
