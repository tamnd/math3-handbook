---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/03-prime-number-theorem/summary.md
source_hash: "bfe417a2"
translator: agent
reviewed_by: ""
---

- Các phát biểu $\pi(x) \sim \frac{x}{\log x}$, $\theta(x) \sim x$, $\psi(x) \sim x$ và $p_n \sim n \log n$ tương đương với nhau (@prop:anpt-equivalents).
- Từ một số hạng sai số cho $\psi(x)$ ta được một số hạng sai số cho $\pi(x) - \operatorname{li}(x)$ (@prop:anpt-transfer), và $\operatorname{li}(x)$ có một khai triển theo các lũy thừa của $\frac{1}{\log x}$ (@prop:anpt-li-expansion).
- Trên đường thẳng $\sigma = 1$, hàm $-\frac{\zeta'(s)}{\zeta(s)}$ chỉ có cực điểm tại 1 (@lem:anpt-log-derivative). Một không điểm ở đó sẽ mâu thuẫn với $\psi(x) \sim x$ (@prop:anpt-converse).
- Một hàm bị chặn có tích phân hội tụ nếu biến đổi Laplace của nó thác triển được qua đường thẳng $\operatorname{Re} z = 0$ (@thm:anpt-newman). Với $a_n \ge 0$, từ đó ta được $A(x) \sim cx$ (@thm:anpt-tauberian).
- Định lý số nguyên tố là trường hợp $a_n = \Lambda(n)$ (@thm:anpt-prime-number).
- Định lý của Wiener và Ikehara không cần cận nào cho $A(x)$ (@thm:anpt-wiener-ikehara, @prop:anpt-ikehara-smooth).
- Ta có $M(x) = o(x)$, $\sum \frac{\mu(n)}{n} = 0$ và $\sum \frac{\Lambda(n) - 1}{n} = -2\gamma$ (@thm:anpt-mobius).
- Công thức Selberg có một chứng minh sơ cấp (@thm:anpt-selberg), và từ đó có một chứng minh của định lý không dùng số phức.
- Có khoảng $\frac{x \log \log x}{\log x}$ tích của hai số nguyên tố không vượt quá $x$ (@prop:anpt-two-primes).
- Đệ quy của Legendre tìm $\pi(x)$ sau $O(x^{3/4})$ bước (@alg:anpt-prime-count).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{li}(x)$ | tích phân lôgarit, tức tích phân của $1/\log t$ từ 2 đến $x$ | @sec:anpt-opening |
| $M(x)$ | tổng của hàm Möbius $\mu(n)$ trên các $n$ không vượt quá $x$ | @sec:anpt-mobius |
