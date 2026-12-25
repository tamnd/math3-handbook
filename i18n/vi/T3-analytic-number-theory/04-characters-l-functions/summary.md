---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/04-characters-l-functions/summary.md
source_hash: "35e1542e"
translator: agent
reviewed_by: ""
---

- Có $\varphi(q)$ đặc trưng modulo $q$, và chúng lập thành một nhóm (@thm:anch-count). Các hệ thức trực giao tách ra một lớp thặng dư (@thm:anch-orthogonality).
- Mỗi đặc trưng được cảm sinh bởi một [[primitive-dirichlet-character|đặc trưng nguyên thủy]] $\chi^*$. Môđun của $\chi^*$ là dẫn tử (@thm:anch-primitive). Một đặc trưng cảm sinh có hàm L của $\chi^*$, bỏ đi các thừa số Euler tại $p \mid q$ (@eq:anch-l-induced).
- Các đặc trưng thực nguyên thủy có môđun lớn hơn $1$ là các $\chi_D$, mỗi biệt thức cơ bản $D$ cho một đặc trưng (@thm:anch-real-characters).
- Với một đặc trưng nguyên thủy, $\sum_n \chi(n) e(\frac{an}{q}) = \bar\chi(a) g(\chi)$ với mọi $a$, và $|g(\chi)| = \sqrt q$ (@thm:anch-gauss-sum). Với $\chi_D$, tổng Gauss là $\sqrt D$ hoặc $i \sqrt{|D|}$ (@cor:anch-real-gauss).
- Với $\chi \neq \chi_0$, một tổng của $\chi(n)$ trên một khoảng có giá trị tuyệt đối nhỏ hơn $2 \sqrt q \log q$ (@thm:anch-polya-vinogradov).
- $L(s, \chi)$ là hàm nguyên với $\chi \neq \chi_0$, và nó là một tổ hợp tuyến tính của $\varphi(q)$ hàm zeta Hurwitz (@prop:anch-continuation). Ở gần $\sigma = 1$, $L$ là $O(\mathcal{L})$ và $L'$ là $O(\mathcal{L}^2)$ (@prop:anch-near-one).
- Với $\chi$ nguyên thủy, $\xi(s, \chi) = W(\chi) \, \xi(1 - s, \bar\chi)$, trong đó $|W(\chi)| = 1$ (@thm:anch-functional-equation), và $W(\chi_D) = 1$ (@cor:anch-real-root-number). Các không điểm trong dải tới hạn đối xứng qua đường tới hạn (@prop:anch-zeros). Với $q > 1$, $\xi(s, \chi)$ là một tích theo các không điểm này, và $\operatorname{Re} B(\chi) = -\sum_\rho \operatorname{Re} \frac1\rho$ (@thm:anch-product). Vậy phần thực của $\frac{L'}{L}$ không chứa $B(\chi)$ (@cor:anch-log-derivative).
- Trên đường tới hạn, $L(s, \chi) = O_\varepsilon((q (|t| + 2))^{1/4 + \varepsilon})$ với $\chi$ nguyên thủy (@prop:anch-convexity).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\chi_0$ | đặc trưng chính modulo $q$ | 4.2 |
| $\chi^*$, $f$ | đặc trưng nguyên thủy cảm sinh $\chi$, và môđun của nó, tức là dẫn tử | 4.3 |
| $\varphi^*(q)$ | số các đặc trưng nguyên thủy modulo $q$ | 4.3 |
| $\chi_D$ | đặc trưng thực nguyên thủy của biệt thức $D$ | 4.4 |
| $g(\chi)$ | tổng Gauss của $\chi$ | 4.5 |
| $L(s, \chi)$ | hàm L của $\chi$ | 4.6 |
| $\zeta(s, a)$ | hàm zeta Hurwitz | 4.6 |
| $\mathcal{L}$ | $\log(q (\lvert t \rvert + 2))$ | 4.6 |
| $a$ | $0$ với một đặc trưng chẵn và $1$ với một đặc trưng lẻ | 4.7 |
| $W(\chi)$ | số gốc của $\chi$ | 4.7 |
| $\theta(t, \chi)$ | hàm theta của $\chi$ | 4.7 |
| $\xi(s, \chi)$ | hàm L đầy đủ | 4.7 |
| $B(\chi)$ | hằng số trong công thức tích | 4.8 |
| $Z(t, \chi)$ | hàm Hardy của $\chi$ | 4.9 |
