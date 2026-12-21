---
title: Lân cận và dãy
source: content/G1-topology/01-spaces-and-bases/03-tsp-neighbourhoods.md
source_hash: "19c744b4"
translator: agent
reviewed_by: ""
---

Trong mục này, $X$ là một không gian tôpô.

::: definition def:tsp-neighbourhood (Lân cận)
Một tập $N \subseteq X$ là một **lân cận** của một điểm $x$ khi có một tập mở $U$ với $x \in U \subseteq N$.
:::

::: lean def:tsp-neighbourhood
:::

Một lân cận không nhất thiết mở, như trong @fig:tsp-neighbourhoods. Trong một không gian mêtric, $N$ là một lân cận của $x$ đúng khi nó chứa một hình cầu $B(x, r)$.

::: figure fig:tsp-neighbourhoods {fig=g1-tsp-neighbourhoods width=0.9}
Bên trái: một tập mở $U$ với $x \in U \subseteq N$, nên $N$ là một lân cận của $x$. Bên phải: hình vuông đóng $S$ không phải là một lân cận của một điểm $x$ trên cạnh của nó, vì mỗi hình tròn quanh $x$ đều đi ra ngoài $S$.
:::

Một tập $U$ mở đúng khi nó là một lân cận của mỗi điểm của nó. Nếu $U$ mở, hãy lấy chính $U$. Ngược lại, với mỗi $x \in U$ hãy chọn một tập mở $U_x$ với $x \in U_x \subseteq U$. Khi đó $U$ là hợp của các tập $U_x$, nên nó mở.

Cho $\mathcal{N}(x)$ là họ các lân cận của $x$. Họ này có bốn tính chất.

1. $X \in \mathcal{N}(x)$, và $x \in N$ với mỗi $N \in \mathcal{N}(x)$.
2. Nếu $N \in \mathcal{N}(x)$ và $N \subseteq M$, thì $M \in \mathcal{N}(x)$.
3. Nếu $N, M \in \mathcal{N}(x)$, thì $N \cap M \in \mathcal{N}(x)$.
4. Mỗi $N \in \mathcal{N}(x)$ chứa một $M \in \mathcal{N}(x)$ là lân cận của mỗi điểm của nó.

Với tính chất 3, hãy lấy giao của hai tập mở; với tính chất 4, hãy lấy $M$ là tập mở $U$ trong định nghĩa. Ngược lại, các họ có bốn tính chất này đến từ đúng một tôpô, nên một tôpô cũng có thể được cho bởi các lân cận của nó. Hausdorff đã bắt đầu từ các lân cận theo cách này (@exr:tsp-hausdorff-axioms).

## Dãy hội tụ

::: definition def:tsp-convergence (Dãy hội tụ)
Một dãy $(x_n)$ trong $X$ **hội tụ** tới một điểm $x$ khi với mỗi lân cận $N$ của $x$ có một $n_0$ với $x_n \in N$ với mọi $n \ge n_0$. Khi đó $x$ là một **giới hạn** của dãy, và ta viết $x_n \to x$.
:::

::: lean def:tsp-convergence
:::

Trong một không gian mêtric, mỗi hình cầu quanh $x$ là một lân cận, và mỗi lân cận chứa một hình cầu, nên đây là @def:mtop-limit. Trong một không gian tổng quát, giới hạn không nhất thiết duy nhất. Trong tôpô thô, lân cận duy nhất của mỗi điểm là $X$, nên mỗi dãy hội tụ tới mỗi điểm. Trong không gian Sierpiński, dãy hằng $1, 1, 1, \dots$ hội tụ tới $1$ và tới $0$.

Một nửa của @thm:mtop-closed-sequential đúng trong mỗi không gian. Cho $F$ đóng, $x_n \in F$ với mỗi $n$ và $x_n \to x$. Nếu $x \notin F$, thì $X \setminus F$ là một lân cận của $x$ không chứa $x_n$ nào. Vậy $x \in F$. Nửa còn lại không đúng.

::: proposition prop:tsp-cocountable-sequences (Dãy trong tôpô đối đếm được)
Cho $\mathbb{R}$ tôpô đối đếm được. Một dãy hội tụ tới $x$ đúng khi $x_n = x$ với mọi $n$ đủ lớn.
:::

::: proof
Một dãy hằng kể từ một chỉ số nào đó thì hội tụ. Ngược lại, cho $x_n \to x$. Tập $C = \{ x_n : x_n \ne x \}$ đếm được, nên $U = \mathbb{R} \setminus C$ mở, và $x \in U$. Vậy $x_n \in U$ với mọi $n$ đủ lớn, và khi đó $x_n = x$.
:::

Vậy trong không gian này, mỗi tập $A$ chứa các giới hạn của các dãy trong $A$. Tuy nhiên, các tập đóng là $\mathbb{R}$ và các tập đếm được, và $[0, 1]$ không đóng. Bao đóng của nó là $\mathbb{R}$, vì mỗi tập mở khác rỗng có phần bù đếm được và gặp $[0, 1]$. Ở đây dãy không tìm được bao đóng. Chương 8 thay chúng bằng lưới và bộ lọc, và những công cụ đó thì tìm được.

::: check chk:tsp-neighbourhoods
1. Trong $\mathbb{R}$, $[0, 1]$ có phải là một lân cận của $1/2$ không? Của $1$ thì sao? $\mathbb{Q}$ có phải là một lân cận của $0$ không?
2. Tìm mọi giới hạn của dãy $0, 1, 0, 1, \dots$ trong không gian Sierpiński.
3. Trong tôpô rời rạc, những dãy nào hội tụ?
:::
