---
title: 'Liên hệ: ngôn ngữ của giới hạn'
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/08-cheb-link-limits.md
source_hash: "5e00a351"
translator: agent
reviewed_by: ""
---

Mục này phát biểu lại các kết quả của chương dưới dạng giới hạn, dành cho bạn đọc của N1. Các chương sau không phụ thuộc vào nó.

## Các khẳng định tiệm cận {#sec:cheb-limits link=N1}

Hai hàm dương $f$ và $g$ là tương đương tiệm cận, viết $f(x) \sim g(x)$, khi $f(x)/g(x)$ dần tới 1 khi $x \to \infty$, theo nghĩa của một [[limit-of-sequence|giới hạn]]. Định lý số nguyên tố được viết là $\pi(x) \sim x/\log x$. Các chặn Chebyshev nói ít hơn: tỉ số $\pi(x)/(x/\log x)$ nằm giữa hai hằng số dương, nhưng có thể dao động. Theo ký hiệu của N1 và D1, $\pi(x) = O(x/\log x)$ và $x/\log x = O(\pi(x))$.

Một xấp xỉ tốt hơn $x/\log x$ là tích phân lôgarit của @rem:cheb-pnt, một [[riemann-integral|tích phân Riemann]] của mật độ Gauss:
$$
\operatorname{li}(x) = \int_2^x \frac{dt}{\log t} .
$$
Tích phân từng phần cho $\operatorname{li}(x) = x/\log x + \int_2^x dt/\log^2 t - 2/\log 2$, và tích phân cuối nhỏ so với $x/\log x$. Vậy $\operatorname{li}(x) \sim x/\log x$, và định lý số nguyên tố có thể viết là $\pi(x) \sim \operatorname{li}(x)$. Tại $x = 10^9$, $x/\log x$ vào khoảng $4.8 \cdot 10^7$, trong khi $\pi(x) = 50847534$ và $\operatorname{li}(x)$ vào khoảng $5.0849 \cdot 10^7$, sai lệch trong phạm vi 0.004 phần trăm.

Chứng minh của @prop:cheb-reciprocals so sánh một tổng với [[harmonic-series|chuỗi điều hòa]], mà các tổng riêng của nó tăng như $\log x$. Tổng $\sum 1/p$ phân kỳ như $\log \log x$, và định lý Mertens nói rằng $\sum_{p \leq x} 1/p - \log \log x$ dần tới giới hạn $M$, nên nó là một [[convergent-sequence|dãy hội tụ]] theo $x = 1, 2, 3, \dots$. Trong cùng ngôn ngữ đó, công thức Legendre cho $v_p(n!) / n \to 1/(p - 1)$, và @prop:cheb-gaps cho $\limsup p_{k + 1}/p_k \leq 2$. Định lý số nguyên tố cải thiện điều này thành $p_{k + 1}/p_k \to 1$.
