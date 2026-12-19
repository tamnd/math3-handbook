---
title: "Các kiểu hội tụ"
source: content/N6-measure/08-lp-spaces/05-lsp-modes.md
source_hash: "153b09a9"
translator: agent
reviewed_by: ""
---

Một dãy hàm có thể hội tụ tại mỗi điểm, hầu khắp nơi, đều, hoặc trong $L^p$. Hội tụ trong $L^p$ nói rằng $|f_n - f|$ nhỏ trên phần lớn không gian, nhưng nó cho phép một tập xấu nhỏ di chuyển. Ví dụ sau cho thấy điều này đi xa đến đâu.

## Dãy máy đánh chữ

Cắt $[0, 1]$ thành $2$ nửa, rồi thành $4$ phần tư, rồi thành $8$ phần tám, và cứ thế, và liệt kê các mảnh theo thứ tự này: $[0, \frac12], [\frac12, 1], [0, \frac14], [\frac14, \frac12], \dots$. Cho $f_n$ là hàm chỉ thị của mảnh số $n$. @fig:lsp-typewriter cho thấy các mảnh đầu tiên.

::: figure fig:lsp-typewriter {fig=n6-lsp-typewriter width=0.85}
Dãy máy đánh chữ: các hàm chỉ thị $f_1, \dots, f_{14}$ của các mảnh nửa, phần tư và phần tám của $[0, 1]$, mỗi $n$ một hàng. Các mảnh quét ngang $[0, 1]$ hết lần này đến lần khác và ngắn dần. Điểm $x = 0.3$ (nét đứt) nằm trong một mảnh của mỗi lượt quét.
:::

Mảnh số $n$ có độ dài $2^{-k}$, trong đó $2^k \le n + 1 < 2^{k+1}$. Vậy $\lVert f_n \rVert_p = 2^{-k/p} \to 0$ với mọi $p < \infty$. Nhưng mỗi $x \in [0, 1]$ nằm trong một mảnh của mỗi lượt quét, và mỗi lượt quét từ lượt thứ hai trở đi cũng có một mảnh không chứa $x$. Vậy $f_n(x) = 1$ và $f_n(x) = 0$ đều xảy ra với vô hạn $n$, và $f_n(x)$ không hội tụ với $x$ nào. Các mảnh đầu tiên $[0, 2^{-k}]$ của các lượt quét cho một dãy con dần về $0$ tại mọi $x \ne 0$, như @thm:lsp-riesz-fischer nói.

## Hội tụ theo độ đo

Dãy máy đánh chữ có một tính chất yếu hơn hội tụ trong $L^p$: tập nơi $f_n$ xa $0$ có độ đo nhỏ.

::: definition def:lsp-in-measure (Hội tụ theo độ đo)
Cho $f_n$ và $f$ là các hàm hữu hạn hầu khắp nơi. Dãy $(f_n)$ **hội tụ theo độ đo** về $f$ nếu, với mọi $\varepsilon > 0$,
$$ \mu \{ |f_n - f| > \varepsilon \} \to 0 \quad (n \to \infty) . $$
:::

::: proposition prop:lsp-modes (Các kiểu hội tụ)
Cho $f_n$ và $f$ là các hàm hữu hạn hầu khắp nơi.

1. Nếu $\lVert f_n - f \rVert_p \to 0$ với một $1 \le p < \infty$ nào đó, thì $f_n \to f$ theo độ đo.
2. Nếu $\mu(X) < \infty$ và $f_n \to f$ hầu khắp nơi, thì $f_n \to f$ theo độ đo.
3. Nếu $f_n \to f$ hầu khắp nơi và $|f_n| \le g$ với một $g \in L^p$, với $p < \infty$, thì $\lVert f_n - f \rVert_p \to 0$.
:::

::: proof
1. Theo bất đẳng thức Markov áp dụng cho $|f_n - f|^p$, $\mu\{|f_n - f| > \varepsilon\} \le \varepsilon^{-p} \lVert f_n - f \rVert_p^p \to 0$.
2. Cố định $\varepsilon > 0$. Tại nơi $f_n \to f$, hàm chỉ thị của $\{|f_n - f| > \varepsilon\}$ bằng $0$ khi $n$ lớn. Vậy các hàm chỉ thị này dần về $0$ hầu khắp nơi, và chúng không quá $1$. Theo @cor:mct-bounded tích phân của chúng dần về $0$.
3. Khi đó $|f| \le g$ hầu khắp nơi, và $|f_n - f|^p \le 2^p g^p$. Áp dụng định lý hội tụ bị trội.
:::

Chiều đảo của phần 2 sai (dãy máy đánh chữ), và một dãy con là nhiều nhất ta có thể lấy lại.

::: proposition prop:lsp-riesz-subsequence (Định lý dãy con của Riesz)
Nếu $f_n \to f$ theo độ đo, thì một dãy con của $(f_n)$ hội tụ về $f$ hầu khắp nơi.
:::

::: proof
Chọn $n_1 < n_2 < \cdots$ sao cho tập $A_k = \{|f_{n_k} - f| > 2^{-k}\}$ có $\mu(A_k) < 2^{-k}$. Vì $\sum_k \mu(A_k) < \infty$, bổ đề của Borel và Cantelli (@prop:mct-borel-cantelli) nói rằng hầu hết mọi $x$ chỉ nằm trong hữu hạn $A_k$. Với một $x$ như vậy, tại đó $f$ cũng hữu hạn, $|f_{n_k}(x) - f(x)| \le 2^{-k}$ với mọi $k$ lớn.
:::

## Sơ đồ các kiểu hội tụ

@fig:lsp-modes gom các kéo theo lại. Hội tụ đều cho hội tụ tại mọi điểm, và nếu $\mu(X) < \infty$ cũng cho hội tụ trong $L^p$, vì $\lVert f_n - f \rVert_p \le \mu(X)^{1/p} \sup |f_n - f|$. Ba dãy của Chương 6 làm mất khối lượng cho thấy các mũi tên còn lại không có. Các gai $n \mathbf{1}_{(0, 1/n)}$ hội tụ về $0$ hầu khắp nơi và theo độ đo, nhưng $\lVert f_n \rVert_1 = 1$. Các bệ $\frac1n \mathbf{1}_{[0, n]}$ hội tụ đều về $0$, nhưng $\lVert f_n \rVert_1 = 1$. Các bướu $\mathbf{1}_{[n, n + 1]}$ trên $\mathbb{R}$ hội tụ về $0$ tại mọi điểm, nhưng $m\{f_n > \frac12\} = 1$, nên chúng không hội tụ theo độ đo. Dãy máy đánh chữ hội tụ trong $L^p$ và theo độ đo, nhưng không hội tụ tại điểm nào.

::: figure fig:lsp-modes {fig=n6-lsp-modes width=0.95}
Các kiểu hội tụ. Một mũi tên liền là một kéo theo, kèm điều kiện của nó. Mỗi mũi tên bị gạch là sai, và nhãn của nó gọi tên một phản ví dụ: các gai $n \mathbf{1}_{(0, 1/n)}$, các bệ $\frac1n \mathbf{1}_{[0, n]}$, các bướu $\mathbf{1}_{[n, n + 1]}$ trên $\mathbb{R}$, và dãy máy đánh chữ.
:::

::: check chk:lsp-modes
1. Cho $f_n = \mathbf{1}_{[0, 1/n]}$ trên $[0, 1]$. Có $f_n \to 0$ hầu khắp nơi, theo độ đo, trong $L^1$, trong $L^\infty$ không?
2. Tìm $m\{n \mathbf{1}_{(0, 1/n)} > \varepsilon\}$ với $0 < \varepsilon < n$.
3. Giả thiết nào của phần 2 của @prop:lsp-modes không thỏa với các bướu $\mathbf{1}_{[n, n + 1]}$ trên $\mathbb{R}$?
:::
