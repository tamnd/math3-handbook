---
title: Giới hạn từng điểm của các hàm liên tục
source: content/N3-real-analysis/09-baire/05-baire-class-one.md
source_hash: "863ebe97"
translator: agent
reviewed_by: ""
---

Một giới hạn đều của các hàm liên tục là hàm liên tục (@thm:nsp-uniform-limit). Một giới hạn từng điểm thì không nhất thiết. Trong @fig:baire-class-one, các hàm liên tục $f_n(x) = \tfrac{2}{\pi} \arctan(nx)$ hội tụ tại mỗi điểm về một hàm có bước nhảy tại $0$. Baire đặt câu hỏi một giới hạn như vậy có thể tệ đến mức nào. Câu trả lời của ông là nó liên tục tại các điểm của một tập phần dư.

::: figure fig:baire-class-one {fig=n3-baire-class-one width=0.6}
Các hàm liên tục $f_n(x) = \tfrac{2}{\pi} \arctan(nx)$ trên $[-1, 1]$ với $n = 1, 4, 16, 64$. Tại mỗi điểm, chúng hội tụ về hàm bằng $-1$ khi $x < 0$, bằng $0$ tại $0$ và bằng $1$ khi $x > 0$ (nét đậm). Giới hạn liên tục tại mọi điểm trừ $0$.
:::

::: definition def:baire-class-one (Lớp Baire một)
Cho $X$ là một không gian mêtric. Một hàm $f \colon X \to \mathbb{R}$ thuộc **lớp Baire một** khi có các hàm liên tục $f_n \colon X \to \mathbb{R}$ với $f_n(x) \to f(x)$ tại mỗi $x \in X$.
:::

::: lean def:baire-class-one
:::

Baire gọi các hàm liên tục là các hàm lớp không. Một hàm liên tục cũng thuộc lớp một, với $f_n = f$ cho mỗi $n$.

::: example ex:baire-class-one (Các hàm lớp Baire một)
1. Giới hạn trong @fig:baire-class-one thuộc lớp Baire một.
2. Cho $F$ là một tập đóng của một không gian mêtric $X$, và đặt $f_n(x) = \max(0, 1 - n \, d(x, F))$. Mỗi $f_n$ liên tục, với giá trị trong $[0, 1]$. Với $x \in F$, $f_n(x) = 1$. Với $x \notin F$, ta có $d(x, F) > 0$ vì $F$ đóng, và $f_n(x) = 0$ khi $n > 1/d(x, F)$. Vậy hàm chỉ thị $\mathbf{1}_F$ thuộc lớp Baire một. Một ví dụ là hàm $\mathbf{1}_C$ của tập Cantor trong @ex:baire-continuity-sets.
3. Cho $f$ khả vi trên một khoảng mở $I$, và cho $[c, d] \subseteq I$ với $d + \delta \in I$ cho một $\delta > 0$ nào đó. Với $n > 1/\delta$, các hàm $g_n(x) = n \big( f(x + \tfrac1n) - f(x) \big)$ liên tục trên $[c, d]$, và $g_n(x) \to f'(x)$ theo @def:derivative. Vậy $f'$ thuộc lớp Baire một trên $[c, d]$.
:::

Chứng minh định lý Baire về những giới hạn như vậy dùng các tập đóng trên đó các $f_n$ nằm gần nhau.

::: theorem thm:baire-class-one (Định lý Baire về giới hạn của các hàm liên tục)
Cho $X$ là một không gian mêtric đầy đủ, và cho $f \colon X \to \mathbb{R}$ thuộc lớp Baire một. Khi đó tập các điểm mà $f$ liên tục tại đó là một tập $G_\delta$ trù mật của $X$. Đặc biệt nó là tập phần dư.
:::

::: proof
Cho $G_n$ là các tập mở của @thm:baire-continuity-points. Tập các điểm liên tục là $\bigcap_n G_n$, một tập $G_\delta$. Theo @thm:baire-category, nó trù mật nếu mỗi $G_n$ trù mật. Cố định $n$, đặt $\delta = \tfrac{1}{4n}$, và cho $W$ là một tập mở khác rỗng. Ta tìm một điểm của $G_n$ trong $W$.

Giả sử $f_m \to f$ tại mỗi điểm, với mỗi $f_m$ liên tục. Với $N \ge 1$, đặt
$$ F_N = \{ x \in X : |f_m(x) - f_k(x)| \le \delta \text{ với mọi } m, k \ge N \} . $$
Mỗi tập $\{ x : |f_m(x) - f_k(x)| \le \delta \}$ là tập đóng, vì $f_m - f_k$ liên tục. Vậy $F_N$ là tập đóng, vì là một giao của các tập đóng. Tại mỗi $x$, dãy $(f_m(x))$ hội tụ, nên nó là một dãy Cauchy, và $x \in F_N$ với một $N$ nào đó. Vậy $X = \bigcup_N F_N$. Theo phần 3 của @cor:baire-category, tập $\bigcup_N \operatorname{int} F_N$ trù mật, nên nó giao với $W$. Chọn $N$ và một điểm $x_0$ với $x_0 \in W \cap \operatorname{int} F_N$, và một $r > 0$ với $B(x_0, r) \subseteq W \cap F_N$.

Trên $B(x_0, r)$, ta có $|f_m - f_N| \le \delta$ với mọi $m \ge N$. Cho $m \to \infty$: khi đó $|f - f_N| \le \delta$ trên $B(x_0, r)$. Hàm $f_N$ liên tục tại $x_0$, nên có một $r' \le r$ với $|f_N(y) - f_N(x_0)| < \delta$ khi $y \in B(x_0, r')$. Với $y, z \in B(x_0, r')$,
$$ |f(y) - f(z)| \le |f(y) - f_N(y)| + |f_N(y) - f_N(x_0)| + |f_N(x_0) - f_N(z)| + |f_N(z) - f(z)| < 4 \delta = \tfrac1n . $$
Vậy $x_0 \in G_n \cap W$, và $G_n$ trù mật.
:::

Chứng minh chỉ dùng tính đầy đủ thông qua @cor:baire-category, nên định lý đúng trong mỗi không gian Baire. Áp dụng cho các tập con đóng của $X$, nó cho một phép thử cho lớp một (@exr:baire-class-one-closed).

## Đạo hàm

Ví dụ thứ ba ở trên cho một sự kiện về đạo hàm không nhắc tới giới hạn.

::: corollary cor:baire-derivative (Các điểm liên tục của một đạo hàm)
Cho $f$ khả vi trên một khoảng mở $I$. Khi đó $f'$ liên tục tại mỗi điểm của một tập $G_\delta$ trù mật của $I$. Đặc biệt $f'$ liên tục tại không đếm được điểm của mỗi khoảng con.
:::

::: proof
Theo @thm:baire-continuity-points, áp dụng cho $f' \colon I \to \mathbb{R}$, các điểm liên tục của $f'$ tạo thành một tập $G_\delta$ của $I$. Cho $(c', d')$ là một khoảng mở nằm trong $I$ với $c' < d'$, và chọn $c < d$ với $[c, d] \subseteq (c', d')$. Theo phần thứ ba của @ex:baire-class-one, thu hẹp của $f'$ lên $[c, d]$ thuộc lớp Baire một, và $[c, d]$ đầy đủ. Theo @thm:baire-class-one, thu hẹp này liên tục tại các điểm của một tập trù mật của $[c, d]$, nên liên tục tại một điểm nào đó của $(c, d)$. Tại một điểm của khoảng mở $(c, d)$, tính liên tục của thu hẹp chính là tính liên tục của $f'$. Vậy mỗi khoảng con chứa một điểm liên tục của $f'$, và tập các điểm đó trù mật. Nó không đếm được trong mỗi khoảng con theo @exr:baire-dense-g-delta.
:::

::: example ex:baire-derivatives (Đạo hàm và các điểm liên tục của chúng)
1. Cho $f(x) = x^2 \sin(1/x)$ khi $x \ne 0$ và $f(0) = 0$, như trong @pit:fs-chord-straddle. Khi đó $f'(0) = 0$, và $f'(x) = 2x \sin(1/x) - \cos(1/x)$ khi $x \ne 0$. Đạo hàm tồn tại tại mọi điểm, và nó gián đoạn tại $0$, vì $\cos(1/x)$ nhận các giá trị $1$ và $-1$ gần $0$. Nó liên tục tại mỗi $x \ne 0$, phù hợp với @cor:baire-derivative.
2. Hàm Dirichlet $\mathbf{1}_{\mathbb{Q}}$ không liên tục tại điểm nào (@prop:cont-dirichlet). Theo @thm:baire-class-one, nó không thuộc lớp Baire một trên $\mathbb{R}$. Vậy nó không phải là một giới hạn từng điểm của các hàm liên tục, và theo @cor:baire-derivative, nó không phải là đạo hàm của một hàm nào trên $\mathbb{R}$.
:::

Định lý Darboux cho một tính chất khác của đạo hàm: chúng nhận mọi giá trị nằm giữa hai giá trị của chúng (@prop:darboux). Hàm Dirichlet cũng không qua được phép thử này. Hệ quả của mục này có bản chất khác. Nó cho phép đạo hàm có bước nhảy tại nhiều điểm, nhưng chỉ tại các điểm của một tập gầy.

Hàm Dirichlet là một giới hạn của các giới hạn của các hàm liên tục. Với mỗi $x$,
$$ \mathbf{1}_{\mathbb{Q}}(x) = \lim_{m \to \infty} \lim_{n \to \infty} \big( \cos(m! \, \pi x) \big)^{2n} . $$
Nếu $x = p/q$ thì $m! \, x$ là một số nguyên khi $m \ge q$, và giới hạn bên trong bằng $1$. Nếu $x$ vô tỉ thì $m! \, x$ không bao giờ là số nguyên, $|\cos(m! \, \pi x)| < 1$, và giới hạn bên trong bằng $0$. Baire xếp những hàm như vậy vào lớp hai, và các lớp tiếp tục qua mọi số thứ tự đếm được [@kechris1995].

::: check chk:baire-class-one
1. Tìm các hàm liên tục $f_n$ trên $\mathbb{R}$ hội tụ tại mỗi điểm về hàm bằng $1$ tại $0$ và bằng $0$ ở chỗ khác.
2. Trong chứng minh của @thm:baire-class-one, vì sao tập $F_N$ là tập đóng?
3. Hàm $\mathbf{1}_{\mathbb{Z}}$ có phải là đạo hàm của một hàm trên $\mathbb{R}$ không? Hãy dùng @prop:darboux.
:::
