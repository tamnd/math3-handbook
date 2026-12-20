---
title: Hội tụ đều của ánh xạ
source: content/N3-real-analysis/07-normed-spaces/02-nsp-uniform.md
source_hash: "f5204e53"
translator: agent
reviewed_by: ""
---

N1 đã định nghĩa sự hội tụ đều cho các hàm thực trên một tập $D \subseteq \mathbb{R}$. Định nghĩa chỉ dùng khoảng cách $|f_n(x) - f(x)|$ giữa hai giá trị. Vậy nó dùng được cho các ánh xạ từ một tập bất kỳ vào một không gian mêtric bất kỳ, chẳng hạn các đường cong trong $\mathbb{R}^m$, hay các ánh xạ nhận giá trị trong một không gian hàm.

::: definition def:nsp-uniform-convergence (Hội tụ đều)
Cho $X$ là một tập, $(Y, d)$ là một không gian mêtric, và $f_n, f \colon X \to Y$. Dãy $(f_n)$ **hội tụ đều** tới $f$ trên $X$ khi với mỗi $\varepsilon > 0$ có một $N$ sao cho
$$ d\big( f_n(x), f(x) \big) < \varepsilon \quad \text{với mọi } n \ge N \text{ và mọi } x \in X . $$
Dãy [hội tụ điểm]{.idx} tới $f$ khi $f_n(x) \to f(x)$ trong $Y$ với mỗi $x \in X$.
:::

::: lean def:nsp-uniform-convergence
:::

Như trong N1, $N$ phụ thuộc vào $\varepsilon$ chứ không phụ thuộc vào $x$, và sự hội tụ đều kéo theo sự hội tụ điểm tới cùng giới hạn. Với các ánh xạ vào một không gian định chuẩn $Y$, điều kiện trở thành $\sup_{x \in X} \lVert f_n(x) - f(x) \rVert \to 0$. Với các hàm thực bị chặn, nó nói rằng $f_n \to f$ trong không gian $B(X)$ của Chương 1, và do đó trong không gian định chuẩn $B(X)$ của @ex:nsp-normed-spaces.

Vậy trong một không gian các hàm bị chặn với chuẩn sup, hội tụ đều là sự hội tụ của các điểm, và hình cầu $B(f, \varepsilon)$ có thể vẽ ra được. Đó là tập các hàm có đồ thị nằm trong một dải nửa bề rộng $\varepsilon$ quanh đồ thị của $f$, theo nghĩa $\sup |g - f| < \varepsilon$. @fig:nsp-function-ball cho thấy hình cầu này trong $C[0, 1]$.

::: figure fig:nsp-function-ball {fig=n3-nsp-function-ball width=0.6}
Hình cầu bán kính $\varepsilon = 0.15$ quanh $f$ trong $C[0, 1]$ là một ống quanh đồ thị của $f$. Hàm $g$ nằm trong hình cầu. Hàm nét đứt $h$ ra khỏi ống gần $x = 0.7$, nên $\lVert h - f \rVert_\infty > \varepsilon$, mặc dù $h$ gần $f$ tại hầu hết các điểm.
:::

Hai ví dụ dưới đây thất bại theo hai cách khác nhau. Trong ví dụ thứ nhất, giới hạn có bước nhảy. Trong ví dụ thứ hai, giới hạn liên tục, nhưng các hàm chạy ra xa nó.

::: example ex:nsp-two-failures (Hội tụ điểm nhưng không hội tụ đều)
1. Trên $[0, 1]$, đặt $f_n(x) = x^n$. Giới hạn bằng $0$ với $x < 1$ và bằng $1$ với $x = 1$, như trong @fig:nsp-power-functions. Với mỗi $n$, các điểm $x$ gần $1$ có $x^n > \tfrac12$, nên $\sup_{x < 1} |f_n(x) - 0| = 1$. Sự hội tụ không đều trên $[0, 1]$, và cũng không đều trên $[0, 1)$. Trên $[0, a]$ với $a < 1$, sup bằng $a^n \to 0$, và sự hội tụ ở đó là đều.
2. Cho $b$ là hàm lều cao $1$ trên $[0, 1]$, với $b(x) = 1 - |2x - 1|$ ở đó và $b = 0$ ở ngoài, và đặt $f_n(x) = b(x - n)$ trên $\mathbb{R}$. Tại một $x$ cố định, $f_n(x) = 0$ với mọi $n > x$, nên $f_n \to 0$ theo từng điểm. Nhưng $f_n(n + \tfrac12) = 1$, nên $\lVert f_n - 0 \rVert_\infty = 1$ với mỗi $n$. Cái bướu di chuyển sang phải và không bao giờ dẹt xuống, như trong @fig:nsp-moving-bump.
:::

::: figure fig:nsp-power-functions {fig=n3-nsp-power-functions width=0.55}
Các lũy thừa $x$, $x^2$, $x^4$, $x^8$ và $x^{32}$ trên $[0, 1]$. Giới hạn theo từng điểm của chúng bằng $0$ trên $[0, 1)$ và bằng $1$ tại $1$, được vẽ bằng đoạn thẳng đậm và chấm tô kín. Mỗi lũy thừa vượt lên trên $\tfrac12$ trước khi $x$ chạm tới $1$.
:::

::: figure fig:nsp-moving-bump {fig=n3-nsp-moving-bump width=0.8}
Cái bướu di chuyển $f_n(x) = b(x - n)$ với $n = 0, 1, 2, 3$. Tại điểm chấm chấm $x = 2.3$, các giá trị bằng $0$ với $n \ge 3$. Mỗi $f_n$ có chiều cao $1$, nên khoảng cách đều từ $f_n$ tới $0$ bằng $1$.
:::

Ví dụ thứ nhất không thể hội tụ đều, vì giới hạn đều của các ánh xạ liên tục là liên tục. Chứng minh của N1 chuyển sang nguyên văn.

::: theorem thm:nsp-uniform-limit (Giới hạn đều của các ánh xạ liên tục)
Cho $X$ và $Y$ là các không gian mêtric, và cho $f_n \colon X \to Y$ hội tụ đều tới $f$. Nếu mỗi $f_n$ liên tục tại $a \in X$ thì $f$ liên tục tại $a$. Nói riêng, giới hạn đều của các ánh xạ liên tục là một ánh xạ liên tục.
:::

::: proof
Cho $\varepsilon > 0$. Chọn $n$ với $d(f_n(x), f(x)) < \varepsilon/3$ với mọi $x \in X$. Vì $f_n$ liên tục tại $a$ nên có một $\delta > 0$ với $d(f_n(x), f_n(a)) < \varepsilon/3$ khi $d(x, a) < \delta$. Với những $x$ như vậy, bất đẳng thức tam giác cho
$$ d\big( f(x), f(a) \big) \le d\big( f(x), f_n(x) \big) + d\big( f_n(x), f_n(a) \big) + d\big( f_n(a), f(a) \big) < \varepsilon . $$
:::

::: lean thm:nsp-uniform-limit
:::

Tính liên tục tại $a$ chỉ cần các giá trị gần $a$. Vậy định lý cũng đúng khi mỗi điểm của $X$ có một hình cầu trên đó $f_n \to f$ đều. Chuỗi hình học $\sum x^k$ hội tụ đều trên $[-r, r]$ với mỗi $r < 1$, vì phần dư sau số hạng $x^n$ không vượt quá $r^{n+1}/(1 - r)$ ở đó. Nó không hội tụ đều trên $(-1, 1)$, vì tổng $1/(1 - x)$ của nó không bị chặn ở đó. Mỗi điểm của $(-1, 1)$ nằm trong một $[-r, r]$ nào đó, nên tổng liên tục trên $(-1, 1)$.

Để chỉ ra rằng một dãy hội tụ đều mà không biết giới hạn của nó, ta cần một điều kiện Cauchy.

::: definition def:nsp-uniformly-cauchy (Dãy Cauchy đều)
Cho $X$ là một tập và $(Y, d)$ là một không gian mêtric. Một dãy ánh xạ $f_n \colon X \to Y$ là một **dãy Cauchy đều** khi với mỗi $\varepsilon > 0$ có một $N$ sao cho
$$ d\big( f_n(x), f_m(x) \big) < \varepsilon \quad \text{với mọi } m, n \ge N \text{ và mọi } x \in X . $$
:::

::: lean def:nsp-uniformly-cauchy
:::

::: proposition prop:nsp-uniformly-cauchy (Các dãy Cauchy đều thì hội tụ)
Cho $X$ là một tập và $Y$ là một không gian mêtric đầy đủ. Một dãy ánh xạ $f_n \colon X \to Y$ hội tụ đều tới một ánh xạ nào đó khi và chỉ khi nó là Cauchy đều.
:::

::: proof
Nếu $f_n \to f$ đều, lấy $N$ với $d(f_n(x), f(x)) < \varepsilon/2$ khi $n \ge N$, và dùng bất đẳng thức tam giác. Ngược lại, cho $(f_n)$ là Cauchy đều. Với mỗi $x$, dãy $(f_n(x))$ là một dãy Cauchy của $Y$, nên nó có một giới hạn $f(x)$ vì $Y$ đầy đủ. Cho $\varepsilon > 0$, và lấy $N$ như trong định nghĩa. Cố định $n \ge N$ và $x \in X$. Với mỗi $m \ge N$,
$$ d\big( f_n(x), f(x) \big) \le d\big( f_n(x), f_m(x) \big) + d\big( f_m(x), f(x) \big) < \varepsilon + d\big( f_m(x), f(x) \big) . $$
Số hạng cuối dần tới $0$ khi $m \to \infty$, nên $d(f_n(x), f(x)) \le \varepsilon$. Điều này đúng với mọi $n \ge N$ và mọi $x$, nên $f_n \to f$ đều.
:::

::: lean prop:nsp-uniformly-cauchy
:::

Chứng minh này là chứng minh của @thm:cmpl-bounded-functions với $\mathbb{R}$ được thay bằng $Y$. Các ánh xạ không cần bị chặn, và tính đầy đủ của $Y$ thay cho tính đầy đủ của $\mathbb{R}$. Đường cong Hilbert của @exr:mcont-hilbert-curve là một giới hạn đều kiểu này, của các ánh xạ từ $[0, 1]$ vào không gian đầy đủ $\mathbb{R}^2$.

::: check chk:nsp-uniform
1. Đặt $f_n(x) = x/(1 + n x^2)$ trên $\mathbb{R}$. Tìm $\lVert f_n \rVert_\infty$, và xác định xem $f_n \to 0$ đều hay không.
2. Đặt $\gamma_n(t) = \big( t, \tfrac1n \sin(n t) \big)$ với $t \in [0, 1]$, một ánh xạ vào $\mathbb{R}^2$ với $d_2$. $\gamma_n$ có hội tụ đều không? Tới đâu?
3. Cái bướu di chuyển của @ex:nsp-two-failures có là Cauchy đều không?
:::
