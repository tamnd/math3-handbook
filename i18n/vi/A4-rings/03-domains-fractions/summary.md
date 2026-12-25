---
title: Tóm tắt
source: content/A4-rings/03-domains-fractions/summary.md
source_hash: "05f0dfe7"
translator: agent
reviewed_by: ""
---

- Một miền nguyên là một vành giao hoán với $1 \neq 0$ và không có ước của không (@def:idom-domain). Trong một miền nguyên ta có thể giản ước một nhân tử khác không (@prop:idom-cancellation), và một đa thức bậc $n$ có nhiều nhất $n$ nghiệm (@prop:idom-roots). $\mathbb{Z}/n$ là một miền nguyên khi và chỉ khi $n$ là số nguyên tố, và một miền nguyên hữu hạn là một trường (@thm:idom-finite-domain-field).
- Vành số nguyên bậc hai $\mathbb{Z}[\sqrt d]$ có chuẩn $N(a + b\sqrt d) = a^2 - db^2$, và $N(xy) = N(x)N(y)$ (@prop:idom-norm-multiplicative). Một phần tử là khả nghịch khi và chỉ khi chuẩn của nó là $\pm 1$. Với $d < 0$ có nhiều nhất bốn phần tử khả nghịch. Các phần tử khả nghịch của $\mathbb{Z}[\sqrt 2]$ là các số $\pm(1 + \sqrt 2)^n$ (@prop:idom-sqrt2-units).
- Với $d < 0$, chuẩn giới hạn các nhân tử của một phần tử vào hữu hạn ứng viên (@alg:idom-factor-norm). Trong $\mathbb{Z}[\sqrt{-5}]$, $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ có hai phân tích khác nhau.
- Đặc số của một miền nguyên là $0$ hoặc một số nguyên tố $p$ (@thm:idom-characteristic). Một miền nguyên hữu hạn có $p^k$ phần tử (@cor:idom-finite-domain-size).
- Trong một vành giao hoán có đặc số nguyên tố $p$, $(a + b)^p = a^p + b^p$. Vậy ánh xạ Frobenius $\operatorname{Fr}(a) = a^p$ là một đồng cấu vành, đơn ánh trên một miền nguyên và toàn ánh trên một trường hữu hạn (@prop:idom-frobenius-hom). Trên $\mathbb{F}_p$ nó là ánh xạ đồng nhất, và đó là định lý Fermat nhỏ (@cor:idom-fermat).
- Với một miền nguyên $R$, các cặp $(a, b)$ với $b \neq 0$ và quan hệ $ad = bc$ cho trường các thương $\operatorname{Frac} R$ (@thm:idom-fraction-field). Nó cho $\mathbb{Q}$ từ $\mathbb{Z}$, $F(x)$ từ $F[x]$ và $\mathbb{Q}(i)$ từ $\mathbb{Z}[i]$. Phép dựng thất bại với các vành có ước của không.
- Mỗi đồng cấu đơn ánh từ một miền nguyên $R$ vào một trường $K$ mở rộng được theo đúng một cách lên $\operatorname{Frac} R$ (@thm:idom-universal). Vậy $\operatorname{Frac} R$ là trường nhỏ nhất chứa $R$ (@cor:idom-smallest-field).
- Với một tập nhân $S$ có $0 \notin S$, vành các thương $S^{-1}R$ chỉ nghịch đảo các phần tử của $S$ (@def:idom-ring-of-fractions). Các ví dụ là $\mathbb{Z}[\tfrac12]$ và $\mathbb{Z}_{(p)}$. Vành $\mathbb{Z}_{(p)}$ có đúng một iđêan tối đại, $p\mathbb{Z}_{(p)}$ (@prop:idom-local).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{Z}[\sqrt d]$ | vành các số $a + b \sqrt{d}$ với $a$ và $b$ nguyên | @sec:idom-quadratic |
| $N(x)$ | chuẩn $a^2 - d b^2$ của $a + b\sqrt{d}$ | @sec:idom-quadratic |
| $\operatorname{char} R$ | đặc số của một vành $R$ | @sec:idom-characteristic |
| $\operatorname{Fr}$ | ánh xạ Frobenius $a \mapsto a^p$ của một vành có đặc số $p$ | @sec:idom-frobenius |
| $\operatorname{Frac} R$ | trường các thương của một miền nguyên $R$ | @sec:idom-fractions |
| $S^{-1}R$ | vành các thương của $R$ với mẫu số trong $S$ | @sec:idom-localization |
| $\mathbb{Z}_{(p)}$ | vành các phân số $a/b$ với $b$ nguyên tố cùng nhau với $p$ | @sec:idom-localization |
