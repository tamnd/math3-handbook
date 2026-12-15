---
title: Tóm tắt
source: content/P1-probability/10-laws-of-large-numbers/summary.md
source_hash: "ccb328ed"
translator: agent
reviewed_by: ""
---

- Một dãy $X_n$ hội tụ theo xác suất về $X$ khi $\mathbb{P}(|X_n - X| > \varepsilon) \to 0$ với mọi $\varepsilon > 0$. Nó hội tụ hầu chắc chắn khi $X_n(\omega) \to X(\omega)$ ngoài một biến cố có xác suất 0, và hội tụ theo phân phối khi $F_{X_n}(x) \to F_X(x)$ tại mọi điểm liên tục của $F_X$ (@def:convergence-in-probability, @def:almost-sure-convergence, @def:convergence-in-distribution).
- Hội tụ hầu chắc chắn kéo theo hội tụ theo xác suất, và hội tụ theo xác suất kéo theo hội tụ theo phân phối (@prop:as-implies-probability, @prop:lln-probability-implies-distribution). Chiếc máy đánh chữ và phép lật cho thấy các chiều ngược lại không đúng. Nếu $\sum_n \mathbb{P}(|X_n - X| > \varepsilon) < \infty$ với mọi $\varepsilon$ thì sự hội tụ là hầu chắc chắn (@lem:lln-fast-convergence).
- Luật yếu: với các biến i.i.d. có kỳ vọng $\mu$ và phương sai $\sigma^2$, $\mathbb{P}(|\overline{X}_n - \mu| \ge \varepsilon) \le \frac{\sigma^2}{n\varepsilon^2}$, nên trung bình mẫu hội tụ về $\mu$ theo xác suất (@thm:weak-law).
- Cận Chernoff $\mathbb{P}(X \ge a) \le e^{-ta} \, \mathbb{E}[e^{tX}]$ với $t \ge 0$ cho các đuôi giảm theo hàm mũ của $n$ (@thm:chernoff-bound). Với các biến độc lập có giá trị trong $[a, b]$, bất đẳng thức Hoeffding cho $\mathbb{P}(|\overline{X}_n - \mu| \ge \varepsilon) \le 2e^{-2n\varepsilon^2/(b - a)^2}$ (@thm:hoeffding), và các khoảng sai số có nửa độ rộng $(b - a)\sqrt{\ln(2/\delta)/(2n)}$.
- Luật mạnh: với các biến i.i.d. có kỳ vọng hữu hạn, $\overline{X}_n \to \mu$ hầu chắc chắn (@thm:strong-law). Với mômen bậc bốn hữu hạn, chứng minh là bất đẳng thức Markov cho $(S_n - n\mu)^4$ cùng với bổ đề Borel và Cantelli (@thm:strong-law-fourth-moment). Tần suất hội tụ về xác suất (@cor:lln-frequency).
- Tích phân Monte Carlo ước lượng $\int_a^b g$ bằng $(b - a)$ nhân với trung bình của $g$ tại $n$ điểm có phân phối đều, với sai số cỡ $\frac{1}{\sqrt n}$ ở mọi số chiều (@alg:monte-carlo).
- Đa thức Bernstein là một kỳ vọng: $B_n f(x) = \mathbb{E}[f(\frac{S_n}{n})]$ với $S_n$ có phân phối nhị thức. Luật yếu, đều theo $x$, chứng minh rằng $B_n f \to f$ đều (@prop:bernstein-polynomials).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\xrightarrow{\mathbb{P}}$ | $X_n \xrightarrow{\mathbb{P}} X$: dãy $X_n$ hội tụ theo xác suất về $X$ | @sec:lln-modes |
| $\xrightarrow{\text{h.c.c.}}$ | $X_n \xrightarrow{\text{h.c.c.}} X$: dãy $X_n$ hội tụ hầu chắc chắn về $X$ | @sec:lln-modes |
| $\xrightarrow{d}$ | $X_n \xrightarrow{d} X$: dãy $X_n$ hội tụ theo phân phối về $X$ | @sec:lln-modes |
| $\overline{X}_n$ | trung bình mẫu $\frac1n (X_1 + \cdots + X_n)$ của $n$ biến đầu tiên | @sec:lln-weak-law |
