---
title: Hệ số nhị thức trung tâm
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/03-cheb-central.md
source_hash: "6bcd6a1c"
translator: agent
reviewed_by: ""
---

Số $\binom{2n}{n}$ là phần tử ở giữa của hàng $2n$ trong tam giác Pascal. Nó là một công cụ tốt để đếm số nguyên tố vì hai lý do. Độ lớn của nó gần với $4^n$, và các ước nguyên tố của nó đều không vượt quá $2n$, mỗi ước có số mũ nhỏ.

::: proposition prop:cheb-central-bounds (Độ lớn của hệ số trung tâm)
Với mọi $n \geq 1$,
$$
\frac{4^n}{2n} \leq \binom{2n}{n} < 4^n .
$$
:::

::: proof
Theo định lý nhị thức (@thm:binomial-theorem), $2n + 1$ số $\binom{2n}{k}$ có tổng bằng $(1 + 1)^{2n} = 4^n$. Tất cả chúng đều dương, nên $\binom{2n}{n} < 4^n$. Với cận dưới, gộp hai số hạng ở hai đầu $\binom{2n}{0} + \binom{2n}{2n} = 2$ thành một số hạng. Còn lại $2n$ số hạng có tổng $4^n$, và số hạng lớn nhất trong chúng ít nhất bằng trung bình $4^n/(2n)$ của chúng. Số hạng lớn nhất là $\binom{2n}{n}$, vì $\binom{2n}{k + 1}/\binom{2n}{k} = (2n - k)/(k + 1) \geq 1$ với $k < n$. Nó cũng ít nhất bằng 2.
:::

::: lean prop:cheb-central-bounds
:::

Vậy $\log \binom{2n}{n}$ nằm giữa $n \log 4 - \log 2n$ và $n \log 4$. Với $n = 30$, các cận là $1.9 \cdot 10^{16}$ và $1.2 \cdot 10^{18}$, và $\binom{60}{30} = 118264581564861424$ nằm giữa chúng.

## Các ước nguyên tố của nó

Theo công thức Legendre, số mũ của $p$ trong $\binom{2n}{n} = (2n)!/(n!)^2$ là
$$
v_p \binom{2n}{n} = \sum_{k \geq 1} \left( \left\lfloor \frac{2n}{p^k} \right\rfloor - 2 \left\lfloor \frac{n}{p^k} \right\rfloor \right) .
$$
Với $y$ thực, $\lfloor 2y \rfloor - 2\lfloor y \rfloor$ bằng 0 hoặc 1: nó bằng 1 khi phần lẻ của $y$ ít nhất bằng $1/2$. Vậy mỗi số hạng của tổng bằng 0 hoặc 1, và nó bằng 0 khi $p^k > 2n$.

::: proposition prop:cheb-central-primes (Các số nguyên tố trong hệ số trung tâm)
Cho $n \geq 1$, cho $p$ là một số nguyên tố và đặt $N = \binom{2n}{n}$.

1. $p^{v_p(N)} \leq 2n$. Nói riêng, mọi ước nguyên tố của $N$ đều không vượt quá $2n$.
2. Nếu $p > \sqrt{2n}$, thì $v_p(N) \leq 1$.
3. Nếu $n < p \leq 2n$, thì $v_p(N) = 1$.
4. Nếu $n \geq 3$ và $2n/3 < p \leq n$, thì $p \nmid N$.
:::

::: proof
(1) Chỉ những $k$ với $p^k \leq 2n$ mới có thể cho một số hạng bằng 1, và có nhiều nhất $v$ giá trị $k$ như vậy khi $p^{v} \leq 2n < p^{v + 1}$. Vậy $v_p(N) \leq v$ và $p^{v_p(N)} \leq p^v \leq 2n$.

(2) Nếu $p^2 > 2n$, chỉ $k = 1$ mới có thể cho một số hạng bằng 1.

(3) Ở đây $p^2 > 2n$, $\lfloor 2n/p \rfloor = 1$ và $\lfloor n/p \rfloor = 0$, nên tổng bằng $1$.

(4) Ở đây $1 \leq n/p < 3/2$, nên $\lfloor n/p \rfloor = 1$ và $\lfloor 2n/p \rfloor = 2$, và số hạng ứng với $k = 1$ bằng 0. Ngoài ra $p > 2n/3 \geq 2$, nên $p \geq 3$ và $p^2 \geq 3p > 2n$. Vậy các số hạng khác cũng bằng 0.
:::

::: lean prop:cheb-central-primes
:::

@fig:cheb-central minh họa các sự kiện này với $n = 30$. Các số nguyên tố từ 31 đến 59 mỗi số xuất hiện một lần. Các số nguyên tố 23 và 29 nằm trong $(20, 30]$ và không xuất hiện. Các số nguyên tố đến $\sqrt{60} < 8$ có thể xuất hiện với lũy thừa cao hơn, nhưng $2^4 = 16$, lũy thừa lớn nhất trong số đó, vẫn nhỏ hơn 60.

::: figure fig:cheb-central {fig=t1-cheb-central width=0.9}
Phân tích thành thừa số của $\binom{60}{30}$: một cột có chiều cao $\log p^{v_p}$ cho mỗi số nguyên tố $p \leq 60$. Không cột nào vượt quá đường nét đứt $\log 60$. Các số nguyên tố trong $(20, 30]$ không chia hết $\binom{60}{30}$, và mỗi số nguyên tố trong $(30, 60]$ chia hết nó đúng một lần.
:::

Theo ngôn ngữ của $\theta$ và $\pi$, mệnh đề và các cận cho hai ước lượng. Theo (3), tích các số nguyên tố trong $(n, 2n]$ chia hết $N$, nên
$$
\theta(2n) - \theta(n) \leq \log N < n \log 4 .
$$
Theo (1), $N \leq (2n)^{\pi(2n)}$, nên $\pi(2n) \log 2n \geq \log N \geq n \log 4 - \log 2n$. @sec:cheb-bounds biến các ước lượng này thành các cận Chebyshev.

::: check chk:cheb-central
1. Phân tích $\binom{20}{10} = 184756$ thành thừa số nguyên tố, và kiểm tra từng phần của @prop:cheb-central-primes.
2. Vì sao $\binom{2n}{n}$ chẵn với mọi $n \geq 1$?
3. Những số nguyên tố $p \leq 100$ nào chia hết $\binom{100}{50}$ nhiều hơn một lần?
:::
