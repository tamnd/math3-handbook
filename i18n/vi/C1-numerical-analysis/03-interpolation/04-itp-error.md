---
title: Sai số của phép nội suy
source: content/C1-numerical-analysis/03-interpolation/04-itp-error.md
source_hash: "42f077e5"
translator: agent
reviewed_by: ""
---

Nội suy $e^{x}$ tại năm điểm $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$. Sai số lớn nhất trên $[0, 1]$ là $5.3 \cdot 10^{-5}$. Con số này từ đâu ra, và 20 điểm có tốt hơn không? Công thức sai số trả lời cả hai câu hỏi. Nó có cùng hình dạng với phần dư Taylor (@thm:taylor-lagrange), với đa thức nút thay cho $(x - a)^{n + 1}$.

## Công thức sai số

::: theorem thm:itp-error (Sai số của phép nội suy đa thức) {lean="none: chứng minh cần định lý Rolle n + 1 lần cho hàm sai số, và nó dài"}
Cho $f \in C^{n + 1}[a, b]$, cho $x_0, \dots, x_n$ là các điểm phân biệt của $[a, b]$ và cho $p_n \in \mathcal{P}_n$ nội suy $f$ tại các điểm đó. Với mỗi $x \in [a, b]$, có một $\xi$ trong khoảng nhỏ nhất chứa $x$ và các nút, với
$$ f(x) - p_n(x) = \frac{f^{(n + 1)}(\xi)}{(n + 1)!} \, \ell(x) . $$ {#eq:itp-error}
:::

::: proof
Tại một nút, cả hai vế đều bằng $0$. Trong trường hợp khác, thêm $x$ làm một nút $x_{n + 1}$. Theo dạng Newton (@prop:itp-newton), đa thức nội suy tại $x_0, \dots, x_n, x$ là $p_n(t) + f[x_0, \dots, x_n, x] \, \ell(t)$, và tại $t = x$ nó bằng $f(x)$. Vậy $f(x) - p_n(x) = f[x_0, \dots, x_n, x] \, \ell(x)$, và @thm:itp-divided-mean thay tỉ sai phân bằng $f^{(n + 1)}(\xi)/(n + 1)!$.
:::

Lấy các giá trị lớn nhất trên $[a, b]$ cho cận
$$ \lVert f - p_n \rVert_\infty \le \frac{\lVert f^{(n + 1)} \rVert_\infty}{(n + 1)!} \, \lVert \ell \rVert_\infty . $$ {#eq:itp-error-bound}
Thừa số thứ nhất chỉ phụ thuộc vào $f$; thừa số thứ hai chỉ phụ thuộc vào các nút. Một phản ví dụ: với $f(x) = \lvert x \rvert$ trên $[-1, 1]$, định lý không nói gì, vì $f'$ không tồn tại tại $0$. @sec:itp-runge chỉ ra rằng sai số vẫn tiến đến $0$ trên các nút tốt, nhưng chỉ như $1/n$.

## Các nút cách đều

::: proposition prop:itp-ell-equispaced (Đa thức nút của các nút cách đều) {lean="none: chứng minh dài: một phép đếm các thừa số của đa thức nút trên mỗi khoảng con"}
Với các nút $x_j = a + jh$, $j = 0, \dots, n$, trong đó $h = (b - a)/n$, và $x \in [a, b]$,
$$ \lvert \ell(x) \rvert \le \frac{n! \, h^{n + 1}}{4} . $$
:::

::: proof
Cho $x \in [x_i, x_{i + 1}]$. Khi đó $\lvert (x - x_i)(x - x_{i + 1}) \rvert \le h^2/4$. Với $k < i$ ta có $\lvert x - x_k \rvert \le (i + 1 - k) h$, và với $k > i + 1$ ta có $\lvert x - x_k \rvert \le (k - i) h$. Vậy $\lvert \ell(x) \rvert \le \frac{h^2}{4} h^{n - 1} (i + 1)! \, (n - i)!$. Cuối cùng $(i + 1)! \, (n - i)! = (n + 1)!/\binom{n + 1}{i + 1} \le n!$, vì hệ số nhị thức ít nhất bằng $n + 1$.
:::

Với $e^{x}$ trên $[0, 1]$ và $n = 4$, @eq:itp-error-bound và mệnh đề cho $e/(4 \cdot 5 \cdot 4^{5}) = 1.3 \cdot 10^{-4}$, so với giá trị thật $5.3 \cdot 10^{-5}$. Với $n = 19$, cận nhỏ hơn $10^{-27}$: mọi đạo hàm của $e^{x}$ đều không quá $e$, và $(n + 1)!$ thắng. Với hàm Runge, các đạo hàm tăng như $n! \, 5^{n}$, và cận tiến ra vô cùng.

## Sai số nằm ở đâu

Cận của @prop:itp-ell-equispaced đến từ các khoảng ở hai đầu. Ở giữa, $\lvert \ell \rvert$ nhỏ hơn nhiều, như @fig:itp-node-polynomial cho thấy với 12 nút.

::: figure fig:itp-node-polynomial {fig=c1-itp-node-polynomial width=0.9}
Độ lớn $\lvert \ell(x) \rvert$ của đa thức nút trên $[-1, 1]$, trên thang lũy thừa của mười, với 12 nút cách đều (màu đen) và 12 điểm Chebyshev (màu nhấn). Các vòm của nút cách đều tăng từ $3 \cdot 10^{-5}$ ở giữa đến $6 \cdot 10^{-3}$ ở các khoảng hai đầu. Vòm Chebyshev cao nhất, ở giữa, đạt $2^{-10} \approx 10^{-3}$, và các vòm thấp dần về hai đầu.
:::

Lý thuyết thế vị làm điều này trở nên chính xác [@trefethen2019, Chapter 12]. Với $n + 1$ nút cách đều trong $[-1, 1]$ và $x$ nằm giữa các nút, $\lvert \ell(x) \rvert$ hành xử như $e^{n \phi(x)}$ với
$$ \phi(x) = \frac{1}{2} \int_{-1}^{1} \log \lvert x - t \rvert \, dt = \frac{(1 + x) \log(1 + x) + (1 - x) \log(1 - x)}{2} - 1 . $$
Vậy $\phi(0) = -1$ và $\phi(\pm 1) = \log 2 - 1$: các khoảng hai đầu lớn hơn phần giữa một thừa số gần $2^{n}$. Cùng công thức đó với $x$ phức cho miền mà $f$ phải giải tích. Phép nội suy trên các nút cách đều hội tụ tại $x$ khi $f$ giải tích bên trong đường mức của $\phi$ đi qua $x$. Hàm Runge có các cực điểm tại $\pm i/5$, với $\phi(i/5) = \phi(0.7267)$. Vậy các đa thức nội suy của nó hội tụ với $\lvert x \rvert < 0.7267$ và phân kỳ bên ngoài. Với các điểm Chebyshev, thế vị tương ứng là hằng số trên $[-1, 1]$. Vậy không vòm nào lớn hơn một vòm khác một thừa số tăng theo hàm mũ của $n$, và $\lvert \ell(x) \rvert \le 2^{1 - n}$ ở mọi điểm.

::: pitfall pit:itp-error-unknown
Cận @eq:itp-error-bound cần $\lVert f^{(n + 1)} \rVert_\infty$, đại lượng hiếm khi biết được. Đừng hiểu một $\lVert \ell \rVert_\infty$ nhỏ là một sai số nhỏ: các đạo hàm cấp $n + 1$ có thể tăng nhanh hơn $(n + 1)!$, như với hàm Runge.
:::

::: check chk:itp-error
1. Chặn sai số của phép nội suy tuyến tính của $f$ giữa $x_0$ và $x_1 = x_0 + h$ bằng $\lVert f'' \rVert_\infty$.
2. Dùng @eq:itp-error để chặn sai số của đa thức nội suy bậc hai của $\sin$ tại $0, \frac{\pi}{4}, \frac{\pi}{2}$, với @prop:itp-ell-equispaced.
3. Vì sao công thức sai số là chính xác, với $f^{(n + 1)}$ là hằng số, khi $f \in \mathcal{P}_{n + 1}$?
:::
