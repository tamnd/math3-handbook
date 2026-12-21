---
title: Bài tập
source: content/G1-topology/02-maps-and-homeomorphisms/exercises.md
source_hash: "40a8e6c9"
translator: agent
reviewed_by: ""
---

::: exercise exr:tmap-finite-maps {level=1}
Cho $X = \{ a, b, c \}$ với các tập mở $\varnothing$, $\{ a \}$, $\{ a, b \}$ và $X$.

1. Xác định ánh xạ nào trong các ánh xạ $X \to X$ sau là liên tục: $f$ đổi chỗ $a$ và $b$ và giữ nguyên $c$; $g$ biến $a, b, c$ thành $a, a, b$; $h$ biến $a, b, c$ thành $a, c, c$.
2. Chứng minh rằng ánh xạ đồng nhất là phép đồng phôi duy nhất $X \to X$.
:::

::: exercise exr:tmap-intervals {level=1}
1. Chứng minh rằng $t \mapsto a + (b - a) t$ là một phép đồng phôi từ $[0, 1]$ lên $[a, b]$ với $a < b$.
2. Chứng minh rằng $t \mapsto t/(1 - t)$ là một phép đồng phôi từ $[0, 1)$ lên $[0, \infty)$.
:::

::: exercise exr:tmap-identity {level=1}
Trên $\mathbb{R}$ lấy tôpô đối hữu hạn, tôpô đối đếm được, tôpô thông thường và tôpô rời rạc. Với những cặp có thứ tự nào trong số chúng thì ánh xạ đồng nhất là liên tục? Dùng nhận xét sau @ex:tmap-sierpinski.
:::

::: exercise exr:tmap-sierpinski {level=1}
Cho $S$ là không gian Sierpiński của @ex:tmap-sierpinski. Chứng minh rằng một ánh xạ $f \colon X \to S$ liên tục đúng khi $f^{-1}(1)$ mở. Suy ra rằng $U \mapsto$ (ánh xạ bằng $1$ trên $U$ và bằng $0$ ngoài $U$) là một song ánh từ các tập mở của $X$ lên các ánh xạ liên tục $X \to S$.
:::

::: exercise exr:tmap-pasting-proof {level=2}
1. Chứng minh @thm:tmap-pasting cho một phủ hữu hạn của $X$ bởi các tập đóng $A_1, \dots, A_k$.
2. Chứng minh nó cho một phủ bất kỳ của $X$ bởi các tập mở $U_i$. Dùng các tập mở.
:::

::: exercise exr:tmap-graph-closed {level=2}
Gọi $Y$ là Hausdorff khi hai điểm phân biệt bất kỳ của $Y$ nằm trong hai tập mở rời nhau; Chương 5 nghiên cứu các không gian này. Cho $X \times Y$ tôpô có cơ sở gồm các tập $U \times V$, với $U$ mở trong $X$ và $V$ mở trong $Y$.

1. Cho $Y$ Hausdorff và $f \colon X \to Y$ liên tục. Chứng minh rằng đồ thị $\{ (x, f(x)) : x \in X \}$ đóng trong $X \times Y$.
2. Cho $S$ là không gian Sierpiński. Chứng minh rằng đồ thị của ánh xạ đồng nhất của $S$ không đóng trong $S \times S$.
:::

::: exercise exr:tmap-closure-image {level=2}
Chứng minh rằng với một ánh xạ $f \colon X \to Y$, các điều sau là tương đương: $f$ liên tục; $f(\overline{A}) \subseteq \overline{f(A)}$ với mỗi $A \subseteq X$; $\overline{f^{-1}(B)} \subseteq f^{-1}(\overline{B})$ với mỗi $B \subseteq Y$.
:::

::: exercise exr:tmap-open-closed-examples {level=2}
Xác định xem mỗi ánh xạ sau có mở không và có đóng không.

1. Ánh xạ $x \mapsto x^2$ từ $\mathbb{R}$ vào $\mathbb{R}$.
2. Ánh xạ $x \mapsto (\cos x, \sin x)$ từ $\mathbb{R}$ lên $S^1$.
3. Ánh xạ $(x, y) \mapsto x + y$ từ $\mathbb{R}^2$ vào $\mathbb{R}$.
:::

::: exercise exr:tmap-subbasis-order {level=2}
1. Cho $f, g \colon X \to \mathbb{R}$ liên tục. Dùng @prop:tmap-subbasis-test để chứng minh rằng $\max(f, g)$ và $\min(f, g)$ liên tục.
2. Gọi $f \colon X \to \mathbb{R}$ là nửa liên tục dưới khi mỗi tập $\{ f > a \}$ đều mở. Chứng minh rằng supremum của một họ bất kỳ các hàm liên tục, nếu nó hữu hạn tại mỗi điểm, là nửa liên tục dưới, và nó không nhất thiết liên tục.
:::

::: exercise exr:tmap-lean {level=2 lean=true}
Trong Mathlib, `Continuous f` nói rằng một ánh xạ `f : X → Y` giữa hai không gian tôpô là liên tục, và `IsClosed s` nói rằng `s` là tập đóng. Hãy chứng minh trong Lean rằng $f$ liên tục đúng khi nghịch ảnh của mỗi tập đóng là tập đóng, và rằng hợp của hai ánh xạ liên tục là ánh xạ liên tục.
:::

::: lean exr:tmap-lean
:::

::: exercise exr:tmap-initial-proof {level=3}
1. Chứng minh @thm:tmap-initial-universal.
2. Cho $\mathcal{T}'$ là một tôpô trên $X$ sao cho, với mỗi không gian $Z$, một ánh xạ $g \colon Z \to (X, \mathcal{T}')$ liên tục đúng khi mỗi $f_i \circ g$ liên tục. Chứng minh rằng $\mathcal{T}'$ là tôpô đầu. Dùng các ánh xạ đồng nhất của $X$.
:::

::: exercise exr:tmap-cofinite {level=3}
Cho $\mathbb{R}_f$ là $\mathbb{R}$ với tôpô đối hữu hạn.

1. Chứng minh rằng một ánh xạ $\mathbb{R}_f \to \mathbb{R}_f$ liên tục đúng khi nó là ánh xạ hằng hoặc mỗi thớ $f^{-1}(y)$ của nó đều hữu hạn. Suy ra rằng mỗi ánh xạ đa thức đều liên tục.
2. Chứng minh rằng mỗi ánh xạ liên tục từ $\mathbb{R}_f$ vào $\mathbb{R}$ với tôpô thông thường đều là ánh xạ hằng.
:::

::: exercise exr:tmap-interval-not-homeomorphic {level=3}
Dùng sự kiện một tập con của $\mathbb{R}$ là liên thông đúng khi nó là một khoảng (@thm:mcon-intervals), và một phép đồng phôi giữ nguyên các tập liên thông.

1. Chứng minh rằng $(0, 1)$ và $[0, 1)$ không đồng phôi. Hãy bỏ đi một điểm ở mỗi tập.
2. Chứng minh rằng $[0, 1)$ và $[0, 1]$ không đồng phôi.
3. Chứng minh rằng $\mathbb{R}$ và $\mathbb{R}^2$ không đồng phôi.
:::

::: exercise exr:tmap-embedding-criterion {level=3}
Cho $f \colon X \to Y$ là đơn ánh liên tục.

1. Chứng minh rằng $f$ là một phép nhúng khi nó mở hoặc đóng.
2. Cho $r \colon Y \to X$ liên tục với $r \circ f = \mathrm{id}_X$. Chứng minh rằng $f$ là một phép nhúng, và nói chung $f$ không mở.
:::

::: exercise exr:tmap-frechet {level=4 source=frechet1906}
Trong luận án của mình, Fréchet nghiên cứu những tập trong đó một số dãy có giới hạn. Ông đặt hai quy tắc: một dãy hằng $x, x, \dots$ có giới hạn $x$, và mỗi dãy con của một dãy có giới hạn $x$ cũng có giới hạn $x$. Ông gọi chúng là các lớp (L). Gọi một tập $A$ của một lớp như vậy là đóng khi nó chứa giới hạn của mọi dãy gồm các điểm của nó.

1. Chứng minh rằng phần bù của các tập đóng tạo thành một tôpô.
2. Chứng minh rằng một ánh xạ giữa hai lớp (L) giữ nguyên giới hạn thì liên tục đối với các tôpô này.
3. Trên $\mathbb{R}$, lấy các giới hạn của tôpô đối đếm được. Chứng minh rằng tôpô của phần 1 là rời rạc, không phải đối đếm được.
:::
