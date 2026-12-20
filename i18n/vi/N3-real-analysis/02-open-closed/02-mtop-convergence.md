---
title: Dãy hội tụ
source: content/N3-real-analysis/02-open-closed/02-mtop-convergence.md
source_hash: "bdd2d6dc"
translator: agent
reviewed_by: ""
---

Một dãy trong $X$ là một danh sách $x_1, x_2, x_3, \dots$ các điểm của $X$, viết là $(x_n)$. N1 định nghĩa giới hạn của một dãy số bằng khoảng cách $|a_n - L|$ (@def:sequence-limit). Cùng định nghĩa đó dùng được với khoảng cách của $X$.

::: definition def:mtop-limit (Giới hạn của một dãy)
Một dãy $(x_n)$ trong $X$ hội tụ về $x \in X$ khi $d(x_n, x) \to 0$: với mỗi $\varepsilon > 0$ có một $N$ với $d(x_n, x) < \varepsilon$ với mọi $n \ge N$. Khi đó điểm $x$ là **giới hạn** của dãy, và ta viết $x_n \to x$ hoặc $\lim_{n \to \infty} x_n = x$.
:::

::: lean def:mtop-limit
:::

Nói cách khác, mỗi hình cầu $B(x, \varepsilon)$ chứa mọi số hạng $x_n$ kể từ một chỉ số nào đó trở đi. Vì mỗi tập mở chứa $x$ đều chứa một hình cầu quanh $x$, một dạng tương đương là: mỗi tập mở chứa $x$ đều chứa $x_n$ với mọi $n$ đủ lớn. Dạng này chỉ dùng các tập mở mà không dùng con số nào, và Chương 5 cùng G1 xây dựng dựa trên nó.

::: proposition prop:mtop-limit-unique (Giới hạn là duy nhất)
Một dãy trong một không gian mêtric có nhiều nhất một giới hạn. Một dãy hội tụ thì bị chặn.
:::

::: proof
Cho $x_n \to x$ và $x_n \to y$. Với mỗi $n$, $d(x, y) \le d(x, x_n) + d(x_n, y)$, và vế phải dần tới 0. Vậy $d(x, y) \le \varepsilon$ với mỗi $\varepsilon > 0$, suy ra $d(x, y) = 0$ và $x = y$. Nếu $x_n \to x$, có một $N$ với $d(x_n, x) < 1$ với $n \ge N$. Hữu hạn số hạng đứng trước $x_N$ có khoảng cách hữu hạn tới $x$, nên mọi số hạng nằm trong một hình cầu $B(x, R)$ với $R = 1 + \max_{n < N} d(x_n, x)$.
:::

::: lean prop:mtop-limit-unique
:::

Chứng minh tính duy nhất dùng tính dương: $d(x, y) = 0$ chỉ khi $x = y$. Một hàm tuân theo hai quy tắc còn lại nhưng có $d(x, y) = 0$ với một cặp $x \ne y$ nào đó cho phép một dãy có hai giới hạn.

## Sự hội tụ trong các ví dụ

::: example ex:mtop-convergence (Sự hội tụ trong các không gian của Chương 1)
1. Trong $\mathbb{R}^m$ với $d_\infty$, một dãy hội tụ khi và chỉ khi mỗi tọa độ hội tụ, vì $|x_{n,k} - x_k| \le d_\infty(x_n, x)$ với mỗi tọa độ $k$, và $d_\infty(x_n, x)$ là số lớn nhất trong $m$ số như vậy. Theo @eq:ms-plane-comparison và dạng của nó cho $\mathbb{R}^m$, các mêtric $d_1$ và $d_2$ cho cùng các dãy hội tụ.
2. Trong mêtric rời rạc, $x_n \to x$ khi và chỉ khi $x_n = x$ với mọi $n$ đủ lớn: hình cầu $B(x, \tfrac12)$ là $\{x\}$.
3. Trong $\mathbb{Q}$ với khoảng cách 2-adic, $2^n \to 0$, vì $|2^n|_2 = 2^{-n}$. Trên đường thẳng, cùng dãy đó không có giới hạn.
4. Trong $B(X)$ với khoảng cách đều, $f_n \to f$ là sự hội tụ đều trên $X$. Các hàm $x^n$ hội tụ về $0$ trong $B([0, \tfrac12])$, vì $d_\infty(x^n, 0) = 2^{-n}$.
:::

Trong $\ell^\infty$, cũng như trong $\mathbb{R}^m$, một dãy hội tụ thì hội tụ theo từng tọa độ. Viết $x_n = (x_{n,1}, x_{n,2}, \dots)$ cho các số hạng của một dãy trong $\ell^\infty$. Nếu $x_n \to x$, thì $|x_{n,k} - x_k| \le d_\infty(x_n, x)$ với mỗi $k$, nên $x_{n,k} \to x_k$ với mỗi $k$. Điều ngược lại không đúng. Cho $e^{(n)}$ là dãy có số 1 ở vị trí $n$ và 0 ở mọi vị trí khác, như trong @ex:ms-sequence-spaces. Mỗi tọa độ của $e^{(n)}$ bằng 0 khi $n$ lớn hơn vị trí của tọa độ đó, nên các tọa độ hội tụ về các tọa độ của $0$. Nhưng $d_\infty(e^{(n)}, 0) = 1$ với mọi $n$, và $e^{(n)}$ không hội tụ về $0$. Nó hoàn toàn không có giới hạn: một giới hạn sẽ có các tọa độ của $0$, nên nó sẽ là $0$. Cùng dãy đó cho thấy điều tương tự trong $\ell^1$ và $\ell^2$. Khi có vô hạn tọa độ, sự hội tụ theo từng tọa độ là một điều kiện yếu hơn sự hội tụ theo mêtric.

## Dãy con

Một dãy con của $(x_n)$ là một dãy $(x_{n_k})$ với $n_1 < n_2 < n_3 < \cdots$ (@def:subsequence). Như trong N1, nếu $x_n \to x$ thì mỗi dãy con hội tụ về $x$, vì $n_k \ge k$. Một dãy có hai dãy con hội tụ về hai điểm khác nhau thì không có giới hạn. Trong $\mathbb{R}$, định lý Bolzano-Weierstrass cho mỗi dãy bị chặn một dãy con hội tụ (@thm:bolzano-weierstrass). Trong một không gian mêtric, điều này có thể sai: $e^{(n)}$ bị chặn trong $\ell^\infty$, và vì $d_\infty(e^{(m)}, e^{(n)}) = 1$ với $m \ne n$, không dãy con nào của nó hội tụ. Chương 4 nghiên cứu các không gian trong đó mỗi dãy có một dãy con hội tụ.

::: check chk:mtop-convergence
1. Trong mặt phẳng với $d_1$, hãy tìm giới hạn của $x_n = (1/n, \, 2 - 1/n^2)$ và một $N$ với $d_1(x_n, (0, 2)) < 0.01$ với $n \ge N$.
2. Trong $\ell^\infty$, dãy $x_n = (1/n, 1/n, 1/n, \dots)$ có hội tụ không? Còn $y_n = (1/n, 1/(2n), 1/(3n), \dots)$ thì sao?
3. Trong $\mathbb{Q}$ với khoảng cách 3-adic, hãy tìm giới hạn của $1 + 3 + 9 + \dots + 3^{n-1}$.
:::
