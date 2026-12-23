---
title: Tính đầy đủ
source: content/N7-functional-analysis/01-banach-spaces/02-bsp-complete.md
source_hash: "ec676683"
translator: agent
reviewed_by: ""
---

Một [[banach-space|không gian Banach]] là một không gian định chuẩn trong đó mỗi dãy Cauchy đều hội tụ (@def:nsp-banach-space). N3 đã chứng minh rằng $C(K)$, $\ell^1$, $\ell^2$ và $\ell^\infty$ là các không gian Banach (@thm:nsp-ck-banach). N3 cũng cho một tiêu chuẩn thường dễ dùng hơn dãy Cauchy: một không gian định chuẩn là đầy đủ khi và chỉ khi mỗi chuỗi hội tụ tuyệt đối đều hội tụ, và khi đó $\lVert \sum x_k \rVert \le \sum \lVert x_k \rVert$ (@thm:nsp-absolute-series).

::: example ex:bsp-geometric-series (Một chuỗi trong $C[0, 1]$)
Cho $u_k(x) = (x/2)^k$ với $k \ge 0$. Khi đó $\lVert u_k \rVert_\infty = 2^{-k}$, và $\sum 2^{-k} = 2$, nên chuỗi hội tụ tuyệt đối trong $C[0, 1]$. Tổng của nó là $f(x) = 2/(2 - x)$. Cận phần đuôi của @thm:nsp-absolute-series cho $\lVert f - s_n \rVert_\infty \le \sum_{k > n} 2^{-k} = 2^{-n}$ với tổng riêng $s_n = \sum_{k \le n} u_k$. Tại $x = 1$, $f(1) - s_n(1) = 2^{-n}$, nên cận này là chính xác. @fig:bsp-absolute-series cho thấy $s_0$ đến $s_3$.
:::

::: figure fig:bsp-absolute-series {fig=n7-bsp-absolute-series width=0.7}
Các tổng riêng $s_n(x) = \sum_{k = 0}^n (x/2)^k$ với $n = 0, 1, 2, 3$ và giới hạn $f(x) = 2/(2 - x)$ của chúng trên $[0, 1]$. Độ chênh $f - s_n$ lớn nhất tại $x = 1$, nơi nó bằng $2^{-n}$.
:::

## Các không gian $\ell^p$

::: theorem thm:bsp-ellp-complete (Các không gian $\ell^p$ là đầy đủ)
Với $1 \le p \le \infty$, $\ell^p$ là một không gian Banach. Các không gian con $c_0$ và $c$ đóng trong $\ell^\infty$, nên chúng cũng là các không gian Banach.
:::

::: proof
Cho $1 \le p < \infty$; N3 đã chứng minh trường hợp $p = \infty$. Cho $x^{(n)} \in \ell^p$ với $\sum_n \lVert x^{(n)} \rVert_p < \infty$. Ta dùng @thm:nsp-absolute-series.

1. Với mỗi vị trí $k$, $|x^{(n)}_k| \le \lVert x^{(n)} \rVert_p$. Vậy chuỗi $\sum_n x^{(n)}_k$ hội tụ trong $\mathbb{R}$. Gọi $y_k$ là tổng của nó, và đặt $s^N = \sum_{n \le N} x^{(n)}$.
2. Cố định $K$ và $N < L$. Bất đẳng thức Minkowski trong $\mathbb{R}^K$ cho
$$ \Big( \sum_{k \le K} \Big| \sum_{N < n \le L} x^{(n)}_k \Big|^p \Big)^{1/p} \le \sum_{N < n \le L} \lVert x^{(n)} \rVert_p \le t_N , \qquad t_N = \sum_{n > N} \lVert x^{(n)} \rVert_p . $$
3. Cho $L \to \infty$, rồi cho $K \to \infty$. Điều này cho $\lVert y - s^N \rVert_p \le t_N$. Với $N = 0$, nó chứng tỏ $y \in \ell^p$. Vì $t_N \to 0$, chuỗi hội tụ về $y$ trong $\ell^p$.

N3 đã chứng minh rằng $c_0$ đóng trong $\ell^\infty$ (@exr:nsp-c0-closed). Với $c$, cho $x^{(n)} \in c$ hội tụ về $x$ trong $\ell^\infty$. Cận $|x_j - x_k| \le 2 \lVert x - x^{(n)} \rVert_\infty + |x^{(n)}_j - x^{(n)}_k|$ chứng tỏ rằng $x$ là một dãy số Cauchy. Một không gian con đóng của một không gian Banach là đầy đủ (@thm:cmpl-closed-subspace).
:::

::: lean thm:bsp-ellp-complete
:::

Không gian $\ell^p$ là $L^p$ của độ đo đếm trên $\mathbb{N}$, nên @thm:bsp-ellp-complete cũng là một trường hợp của định lý Riesz-Fischer (@thm:lsp-riesz-fischer). Định lý đó làm cho mọi $L^p(\mu)$ với $1 \le p \le \infty$ là một không gian Banach, như N3, Chương 13 đã hứa. Không gian $c_{00}$ không đóng trong $\ell^\infty$: bao đóng của nó là $c_0$ (@exr:nsp-c0-closed).

## Bổ sung đầy đủ

Một không gian định chuẩn không đầy đủ nằm trù mật trong một không gian Banach, như $\mathbb{Q}$ nằm trong $\mathbb{R}$.

::: theorem thm:bsp-completion (Bổ sung đầy đủ của một không gian định chuẩn)
Cho $X$ là một không gian định chuẩn. Tồn tại một không gian Banach $\widehat{X}$ và một ánh xạ tuyến tính $\iota \colon X \to \widehat{X}$ với $\lVert \iota x \rVert = \lVert x \rVert$ với mọi $x$ và với $\iota(X)$ trù mật trong $\widehat{X}$. Nếu $(Y, j)$ là một cặp thứ hai như vậy, thì có đúng một song ánh tuyến tính $\varphi \colon \widehat{X} \to Y$ với $\lVert \varphi z \rVert = \lVert z \rVert$ và $\varphi \circ \iota = j$.
:::

::: lean thm:bsp-completion
:::

Chứng minh bắt đầu từ bổ sung đầy đủ mêtric của @thm:cmpl-completion-exists, mà các điểm là các lớp dãy Cauchy của $X$. Tổng và bội được lấy theo từng số hạng, như $(x_n) + (y_n) = (x_n + y_n)$, và chuẩn của lớp của $(x_n)$ là $\lim \lVert x_n \rVert$. Công việc là chứng minh rằng các phép toán này không phụ thuộc vào cách chọn đại diện trong một lớp, và rằng ánh xạ mà phần tính duy nhất của @thm:cmpl-completion-exists cung cấp là tuyến tính. @exr:bsp-completion-proof yêu cầu các chi tiết.

Nếu $X$ là một không gian con trù mật của một không gian Banach $Y$, thì $Y$ cùng với phép bao hàm là một bổ sung đầy đủ của $X$. Chẳng hạn, các đa thức $P$ với chuẩn sup trên $[0, 1]$ không đầy đủ (@exr:nsp-polynomials-incomplete). Theo định lý xấp xỉ Weierstrass (@thm:weierstrass-approximation), $P$ trù mật trong không gian Banach $C[0, 1]$, nên bổ sung đầy đủ của $P$ là $C[0, 1]$. Tương tự, bổ sung đầy đủ của $C[0, 1]$ với chuẩn $\lVert \cdot \rVert_1$ là $L^1[0, 1]$ (@prop:cmpl-l1-incomplete). Thật vậy, hãy mở rộng $f \in L^1[0, 1]$ bằng $0$ lên $\mathbb{R}$, lấy một hàm liên tục $g$ có giá compact gần nó trong $L^1(\mathbb{R})$ (@thm:lsp-dense), và thu hẹp $g$ lên $[0, 1]$.

::: example ex:bsp-c00-completion (Bổ sung đầy đủ của $c_{00}$ trong $\ell^1$)
Xét không gian $c_{00}$ các dãy hữu hạn với chuẩn $\lVert \cdot \rVert_1$. Cho $x^{(n)} = (1, \frac14, \frac19, \ldots, \frac1{n^2}, 0, 0, \ldots)$. Với $m > n$,
$$ \lVert x^{(m)} - x^{(n)} \rVert_1 = \sum_{k = n + 1}^{m} \frac1{k^2} < \sum_{k = n + 1}^{\infty} \frac1{k (k - 1)} = \frac1n , $$
nên $(x^{(n)})$ là một dãy Cauchy. Trong $\ell^1$ nó hội tụ tới $x = (1/k^2)_k$, với $\lVert x - x^{(n)} \rVert_1 < 1/n$. Mọi số hạng của $x$ đều khác không, nên $x \notin c_{00}$, và dãy không có giới hạn trong $c_{00}$. Mỗi $y \in \ell^1$ là giới hạn của các phần cắt cụt của nó, vì $\sum_{k > n} |y_k| \to 0$. Vậy $c_{00}$ trù mật trong không gian Banach $\ell^1$, và bổ sung đầy đủ của nó là $\ell^1$.
:::

::: check chk:bsp-complete
1. Cho $u_k(x) = x^k / k!$ trên $[0, 1]$. Hãy chứng minh rằng $\sum u_k$ hội tụ tuyệt đối trong $C[0, 1]$, và cho một cận của $\lVert e^x - s_n \rVert_\infty$.
2. Không gian $c_{00}$ với chuẩn $\lVert \cdot \rVert_2$ có đầy đủ không? Bổ sung đầy đủ của nó là gì?
3. Trong chứng minh của @thm:bsp-ellp-complete, vì sao ta cho $L \to \infty$ trước $K \to \infty$?
:::
