---
title: Định lý hội tụ đơn điệu
source: content/N6-measure/06-convergence-theorems/02-mct-monotone.md
source_hash: "c29d3b5e"
translator: agent
reviewed_by: ""
---

Bắt đầu với một ví dụ trong đó các hàm tăng. Cho $f(x) = x^{-1/2}$ trên $(0, 1]$, và cắt nó ở độ cao $n$: $f_n = \min(f, n)$. @fig:mct-monotone cho thấy $f_1, \dots, f_4$ dâng lên lấp đầy diện tích dưới $f$.

::: figure fig:mct-monotone {fig=n6-mct-monotone width=0.8}
Hàm $f(x) = x^{-1/2}$ trên $(0, 1]$ (nét đứt) và các hàm cắt $f_n = \min(f, n)$ của nó với $n = 1, 2, 3, 4$. Hàm cắt $f_n$ có đỉnh phẳng $n$ trên $(0, n^{-2})$ và trùng với $f$ trên $[n^{-2}, 1]$. Diện tích của nó là $2 - \frac1n$, và các diện tích tăng tới $2$, diện tích dưới $f$.
:::

Đỉnh phẳng của $f_n$ có diện tích $n \cdot n^{-2} = \frac1n$, và phần còn lại có diện tích $\int_{n^{-2}}^{1} x^{-1/2} \, dx = 2 - \frac2n$. Vậy $\int f_n = 2 - \frac1n$. Giới hạn $2$ là tích phân Riemann suy rộng của $f$, và định lý dưới đây nói rằng nó cũng là $\int f \, dm$.

## Định lý

::: theorem thm:mct-monotone (Định lý hội tụ đơn điệu)
Cho $f_1, f_2, \dots$ là các hàm đo được $X \to [0, \infty]$ với $f_1 \le f_2 \le \cdots$, và cho $f = \lim_n f_n$. Khi đó
$$ \int f \, d\mu = \lim_{n \to \infty} \int f_n \, d\mu . $$ {#eq:mct-monotone}
:::

Đây là **định lý hội tụ đơn điệu**. Giới hạn $f$ tồn tại tại mọi điểm, là giới hạn của một dãy tăng trong $[0, \infty]$, và nó đo được theo @thm:mfn-limits. Cả hai vế của @eq:mct-monotone có thể bằng $\infty$.

::: proof
Vì $f_n \le f_{n + 1} \le f$, các tích phân $\int f_n$ tăng và không vượt quá $\int f$. Vậy $L = \lim_n \int f_n$ tồn tại trong $[0, \infty]$, và $L \le \int f$.

Với bất đẳng thức kia ta dựng các hàm đơn giản nằm dưới các $f_n$. Theo @thm:mfn-simple-approx, mỗi $f_n$ có các hàm bậc thang $\varphi_{n, 1} \le \varphi_{n, 2} \le \cdots$, là các hàm đơn giản với $0 \le \varphi_{n, k} \le f_n$ và $\varphi_{n, k} \to f_n$ khi $k \to \infty$. Đặt
$$ \psi_k = \max(\varphi_{1, k}, \varphi_{2, k}, \dots, \varphi_{k, k}). $$
Mỗi $\psi_k$ là một hàm đơn giản, và $\psi_k \le \psi_{k + 1}$, vì mỗi $\varphi_{n, k} \le \varphi_{n, k + 1}$. Với $n \le k$ ta có $\varphi_{n, k} \le f_n \le f_k$, nên $\psi_k \le f_k \le f$. Bây giờ cố định $n$. Với $k \ge n$, $\psi_k \ge \varphi_{n, k}$, nên $\lim_k \psi_k \ge f_n$. Điều này đúng với mọi $n$, nên $\lim_k \psi_k \ge f$, và cùng với $\psi_k \le f$ ta được $\psi_k \to f$.

Vậy các hàm đơn giản $\psi_k$ tăng tới $f$. Theo @thm:lint-simple-increasing, $\int \psi_k \to \int f$. Vì $\int \psi_k \le \int f_k \le L$, ta được $\int f \le L$.
:::

Định lý chỉ cần các $f_n$ tăng; chúng có thể tăng một lượng bất kỳ. Nếu các $f_n$ chỉ tăng hầu khắp nơi, hãy đặt tất cả chúng bằng $0$ trên tập không mà tại đó thứ tự không đúng. Theo @prop:lint-zero-ae không tích phân nào thay đổi, nên @eq:mct-monotone vẫn đúng với mọi $f$ đo được với $f = \lim_n f_n$ hầu khắp nơi.

Các dãy của @sec:mct-escape không tăng, và định lý không áp dụng cho chúng. Một dãy giảm cũng có thể làm mất khối lượng: $\mathbf{1}_{[n, \infty)}$ giảm tới $0$, nhưng mọi tích phân đều bằng $\infty$ (@exr:mct-decreasing).

## Chuỗi các hàm không âm

Các tổng riêng của một chuỗi có các số hạng không âm thì tăng, nên định lý tích phân các chuỗi như vậy từng số hạng.

::: proposition prop:mct-series
Cho $g_1, g_2, \dots$ là các hàm đo được $X \to [0, \infty]$. Khi đó
$$ \int \sum_{k=1}^{\infty} g_k \, d\mu = \sum_{k=1}^{\infty} \int g_k \, d\mu . $$ {#eq:mct-series}
:::

::: proof
Các tổng riêng $S_n = g_1 + \dots + g_n$ đo được và tăng tới $\sum_k g_k$. Theo @thm:lint-additive, $\int S_n = \sum_{k \le n} \int g_k$. Cho $n \to \infty$ và dùng @thm:mct-monotone.
:::

::: example ex:mct-series-geometric
Trên $[0, 1)$, $\sum_{k=0}^{\infty} x^k = \frac{1}{1 - x}$. Các số hạng không âm và $\int_0^1 x^k \, dx = \frac1{k + 1}$, nên @eq:mct-series cho $\int_{[0, 1)} \frac{dx}{1 - x} = \sum_k \frac1{k + 1} = \infty$. Định lý cũng tính được các tích phân vô hạn.
:::

## Độ đo có mật độ

::: proposition prop:mct-density-measure
Cho $g : X \to [0, \infty]$ đo được, và đặt
$$ \nu(A) = \int_A g \, d\mu \qquad (A \in \mathcal{A}). $$
Khi đó $\nu$ là một độ đo trên $\mathcal{A}$, với $\nu(A) = 0$ mỗi khi $\mu(A) = 0$, và với mọi hàm đo được $f : X \to [0, \infty]$
$$ \int f \, d\nu = \int f g \, d\mu . $$ {#eq:mct-density}
:::

::: proof
$\nu(\varnothing) = 0$. Nếu $A_1, A_2, \dots$ rời nhau với hợp là $A$, thì $g \mathbf{1}_A = \sum_k g \mathbf{1}_{A_k}$, và @prop:mct-series cho $\nu(A) = \sum_k \nu(A_k)$. Nếu $\mu(A) = 0$, thì $g \mathbf{1}_A = 0$ hầu khắp nơi, nên $\nu(A) = 0$ theo @prop:lint-zero-ae.

Với $f = \mathbf{1}_A$, @eq:mct-density chính là định nghĩa của $\nu$. Cả hai vế tuyến tính theo $f$ (@thm:lint-additive), nên nó đúng với các hàm đơn giản $f \ge 0$. Với $f$ tổng quát, lấy các hàm bậc thang $\varphi_k \uparrow f$ của nó. Khi đó $\varphi_k g \uparrow f g$, và áp dụng @thm:mct-monotone cho cả hai vế ta được @eq:mct-density.
:::

Ta nói $\nu$ là **độ đo có mật độ** $g$ đối với $\mu$, và viết $\nu = g \cdot \mu$. Chẳng hạn, $g(x) = e^{-x}$ trên $[0, \infty)$ cho luật mũ của P1, và $\nu([0, t]) = 1 - e^{-t}$. Chương 9 hỏi những độ đo nào có mật độ, và câu trả lời là định lý của Radon và Nikodym.

::: check chk:mct-monotone
1. Tìm $\int_0^1 \min(x^{-1/3}, n) \, dx$ và giới hạn của nó.
2. Chứng minh của @thm:mct-monotone dùng điều kiện mỗi $\varphi_{n, k} \le \varphi_{n, k + 1}$ ở đâu?
3. Cho $\nu = g \cdot m$ với $g = 2 \cdot \mathbf{1}_{[0, 1]}$. Tìm $\nu([\frac12, 3])$ và $\int x \, d\nu$.
:::
