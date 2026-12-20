---
title: Không gian Banach
source: content/N3-real-analysis/07-normed-spaces/03-nsp-banach.md
source_hash: "3dc7a559"
translator: agent
reviewed_by: ""
---

Các kết quả về tính đầy đủ của Chương 3 nói về các không gian mêtric. Phần lớn các không gian ở đó mang một chuẩn, và với những không gian này, tính đầy đủ có tên riêng.

::: definition def:nsp-banach-space (Không gian Banach)
Một **không gian Banach** là một không gian định chuẩn đầy đủ đối với mêtric $d(x, y) = \lVert x - y \rVert$.
:::

::: lean def:nsp-banach-space
:::

Mỗi không gian con đóng của một không gian Banach là một không gian Banach, theo @thm:cmpl-closed-subspace. Hai chuẩn tương đương trên cùng một không gian cho cùng các dãy Cauchy, nên không gian là không gian Banach với cả hai chuẩn hoặc với không chuẩn nào. Định lý tiếp theo tập hợp các không gian Banach của những chương trước và thêm một không gian mới, không gian các hàm liên tục bị chặn trên một không gian mêtric.

::: theorem thm:nsp-ck-banach (Các không gian hàm và không gian dãy là đầy đủ)
Các không gian định chuẩn sau là không gian Banach:

1. không gian $B(X)$ các hàm bị chặn trên một tập $X$, với chuẩn sup;
2. không gian $C_b(X)$ các hàm liên tục bị chặn trên một không gian mêtric $X$, với chuẩn sup;
3. không gian $C(K)$ các hàm liên tục trên một không gian mêtric compact $K$, với chuẩn max;
4. các không gian $\ell^\infty$, $\ell^2$ và $\ell^1$.
:::

::: proof
Phần 1 là @thm:cmpl-bounded-functions. Với phần 2, tổng và bội của các hàm liên tục bị chặn là bị chặn và liên tục, nên $C_b(X)$ là một không gian con của $B(X)$. Cho $f_n \in C_b(X)$ hội tụ tới $f$ trong $B(X)$. Điều này có nghĩa là $f_n \to f$ đều trên $X$, nên $f$ liên tục theo @thm:nsp-uniform-limit. Vậy $C_b(X)$ đóng trong $B(X)$, và nó đầy đủ theo @thm:cmpl-closed-subspace. Phần 3 là phần 2 với $X = K$, vì mỗi hàm liên tục trên $K$ đều bị chặn. Không gian $\ell^\infty$ là $B(X)$ với $X = \{ 1, 2, 3, \dots \}$, và $\ell^2$ đầy đủ theo @prop:cmpl-l2-complete.

Với $\ell^1$, cho $(x^{(n)})$ là một dãy Cauchy, và cho $\varepsilon > 0$. Lấy $N$ với $\lVert x^{(n)} - x^{(m)} \rVert_1 < \varepsilon$ khi $m, n \ge N$. Với mỗi $k$, các số hạng thỏa mãn $|x^{(n)}_k - x^{(m)}_k| \le \lVert x^{(n)} - x^{(m)} \rVert_1$, nên chúng tạo thành một dãy Cauchy các số thực có một giới hạn $x_k$. Cố định $n \ge N$ và một số nguyên $K$. Với $m \ge N$,
$$ \sum_{k = 1}^{K} \big| x^{(n)}_k - x^{(m)}_k \big| < \varepsilon . $$
Cho $m \to \infty$ trong tổng hữu hạn này, rồi cho $K \to \infty$. Ta được $\sum_k |x^{(n)}_k - x_k| \le \varepsilon$. Vậy $x^{(n)} - x$ nằm trong $\ell^1$, và $x = x^{(n)} - (x^{(n)} - x)$ cũng vậy. Ngoài ra $\lVert x^{(n)} - x \rVert_1 \le \varepsilon$ với mọi $n \ge N$, và $x^{(n)} \to x$ trong $\ell^1$.
:::

::: lean thm:nsp-ck-banach
:::

Cùng chứng minh đó chỉ ra rằng $\ell^p$ là một không gian Banach với $1 \le p < \infty$, với chuẩn của @exr:ms-lp-spaces. @exr:nsp-c0-closed chỉ ra rằng $c_0$ là một không gian con đóng của $\ell^\infty$, nên nó cũng là một không gian Banach.

Có những không gian định chuẩn không đầy đủ. Không gian $C[0, 1]$ với $\lVert \cdot \rVert_1$ không đầy đủ, theo @prop:cmpl-l1-incomplete. Không gian $c_{00}$ không đóng trong $\ell^\infty$, theo @chk:nsp-normed, nên nó không đầy đủ. Các đa thức trên $[0, 1]$ với chuẩn sup tạo thành một không gian con của $C[0, 1]$, và các đa thức Taylor $\sum_{k \le n} x^k/k!$ hội tụ đều tới $e^x$ ở đó. Hàm $e^x$ không phải là một đa thức, vì không đạo hàm nào của nó bằng $0$. Vậy không gian con các đa thức không đóng, và nó không đầy đủ. Định lý xấp xỉ Weierstrass của N1 (@thm:weierstrass-approximation) nói nhiều hơn: bao đóng của không gian con này là toàn bộ $C[0, 1]$.

## Chuỗi trong một không gian định chuẩn

Trong một không gian định chuẩn, ta có thể cộng hữu hạn vectơ, và ta có thể lấy giới hạn. Vậy một chuỗi có ý nghĩa. Cho $(x_k)$ là một dãy trong một không gian định chuẩn $V$, với các tổng riêng $s_n = x_1 + \dots + x_n$. Chuỗi $\sum x_k$ [hội tụ]{.idx} khi $(s_n)$ hội tụ trong $V$, và tổng của nó là giới hạn đó. Chuỗi [hội tụ tuyệt đối]{.idx} khi chuỗi số thực $\sum \lVert x_k \rVert$ hội tụ. Trong $\mathbb{R}$, một chuỗi hội tụ tuyệt đối thì hội tụ. Tính chất này của một không gian định chuẩn chính là tính đầy đủ của nó.

::: theorem thm:nsp-absolute-series (Các chuỗi hội tụ tuyệt đối)
Một không gian định chuẩn $V$ là một không gian Banach khi và chỉ khi mỗi chuỗi hội tụ tuyệt đối trong $V$ đều hội tụ trong $V$. Tổng của một chuỗi hội tụ tuyệt đối trong một không gian Banach thỏa mãn
$$ \Big\lVert \sum_{k = 1}^\infty x_k \Big\rVert \le \sum_{k = 1}^\infty \lVert x_k \rVert . $$
:::

::: proof
Cho $V$ đầy đủ, và cho $\sum \lVert x_k \rVert$ hội tụ. Với $m > n$, bất đẳng thức tam giác cho
$$ \lVert s_m - s_n \rVert = \Big\lVert \sum_{k = n+1}^{m} x_k \Big\rVert \le \sum_{k = n+1}^{m} \lVert x_k \rVert \le \sum_{k = n+1}^{\infty} \lVert x_k \rVert . $$
Vế phải là một phần dư của một chuỗi số thực hội tụ, nên nó dần tới $0$ khi $n \to \infty$. Vậy $(s_n)$ là một dãy Cauchy, và nó hội tụ vì $V$ đầy đủ. Bất đẳng thức $\lVert s_n \rVert \le \sum_{k \le n} \lVert x_k \rVert$ đúng với mỗi $n$, và chuẩn là liên tục, nên cận cho tổng suy ra khi $n \to \infty$. Chiều ngược lại là @exr:nsp-absolute-series.
:::

::: lean thm:nsp-absolute-series
:::

Tiêu chuẩn M của N1 (@thm:weierstrass-m-test) chính là định lý này trong không gian Banach $B(X)$. Bây giờ $X$ có thể là một tập bất kỳ, và các hàm có thể là các ánh xạ vào $\mathbb{R}^m$ hay vào một không gian Banach khác.

::: proposition prop:nsp-m-test (Tiêu chuẩn M Weierstrass)
Cho $X$ là một tập, $u_k \in B(X)$, và $M_k$ là các số với $\lVert u_k \rVert_\infty \le M_k$ và $\sum M_k$ hội tụ. Khi đó $\sum u_k$ hội tụ đều trên $X$ tới một hàm bị chặn $f$, và
$$ \Big\lVert f - \sum_{k = 1}^{n} u_k \Big\rVert_\infty \le \sum_{k = n+1}^{\infty} M_k \quad \text{với mỗi } n . $$
Nếu $X$ là một không gian mêtric và mỗi $u_k$ liên tục thì $f$ liên tục.
:::

::: proof
Chuỗi $\sum u_k$ hội tụ tuyệt đối trong $B(X)$, vì $\sum \lVert u_k \rVert_\infty \le \sum M_k$. Không gian $B(X)$ đầy đủ, nên chuỗi hội tụ trong $B(X)$ theo @thm:nsp-absolute-series, và hội tụ trong $B(X)$ là hội tụ đều. Hiệu $f - s_n$ là tổng của chuỗi $\sum_{k > n} u_k$, và cận của @thm:nsp-absolute-series cho cận của phần dư. Nếu mỗi $u_k$ liên tục thì các tổng riêng nằm trong không gian con đóng $C_b(X)$, và giới hạn $f$ của chúng cũng vậy.
:::

::: lean prop:nsp-m-test
:::

::: example ex:nsp-cosine-series (Một chuỗi côsin)
Đặt $u_k(x) = \cos(kx)/k^2$ trên $[0, 2\pi]$. Khi đó $\lVert u_k \rVert_\infty = 1/k^2 = M_k$, và $\sum 1/k^2$ hội tụ. Vậy chuỗi hội tụ đều, và tổng $f$ của nó liên tục. Tổng riêng $s_n$ nằm trong dải nửa bề rộng $t_n = \sum_{k > n} 1/k^2$ quanh $f$. Lý thuyết chuỗi Fourier của N8 cho tổng ở dạng đóng:
$$ f(x) = \sum_{k = 1}^{\infty} \frac{\cos kx}{k^2} = \frac{\pi^2}{6} - \frac{\pi x}{2} + \frac{x^2}{4} \qquad (0 \le x \le 2\pi) . $$
Tại $x = 0$, mọi số hạng đều bằng $M_k$, nên khoảng cách từ $s_n$ tới $f$ bằng $t_n$, và cận của tiêu chuẩn M chính là khoảng cách đúng. @fig:nsp-m-test cho thấy dải với $n = 2$, với $t_2 = \pi^2/6 - \tfrac54 \approx 0.395$.
:::

::: figure fig:nsp-m-test {fig=n3-nsp-m-test width=0.85}
Parabol $f$, tổng của $\sum \cos(kx)/k^2$ trên $[0, 2\pi]$, nằm trong dải nửa bề rộng $t_2 \approx 0.395$. Tổng riêng $s_2$ nằm trong dải và chạm cạnh dưới của dải tại $0$ và $2\pi$. Tổng riêng nét đứt $s_8$, với $t_8 \approx 0.118$, nằm gần $f$ hơn.
:::

Tiêu chuẩn M đòi hỏi sự hội tụ tuyệt đối của các chuẩn. Một số chuỗi hàm hội tụ đều mà không có điều đó, chẳng hạn $\sum (-1)^k x^k/k$ trên $[0, 1]$, có các số hạng với chuẩn $1/k$. Ở đó, tiêu chuẩn chuỗi đan dấu (@thm:alternating-series-test) cho cận phần dư $x^{n+1}/(n+1) \le 1/(n+1)$ tại mỗi điểm.

::: check chk:nsp-banach
1. $\{ f \in C[0, 1] : f(0) = 0 \}$, với chuẩn sup, có phải là một không gian Banach không? $\{ f \in C[0, 1] : f(0) > 0 \}$ có phải là một không gian con không?
2. Dùng tiêu chuẩn M để chỉ ra rằng $\sum_{k \ge 1} x^k/k^2$ hội tụ đều trên $[-1, 1]$. Chặn khoảng cách từ $f$ tới tổng riêng $s_{10}$.
3. Cho $x_k \in \ell^1$ là dãy có số hạng $2^{-k}$ ở vị trí $k$ và $0$ ở những vị trí khác. $\sum x_k$ có hội tụ trong $\ell^1$ không? Tổng của nó là gì?
:::
