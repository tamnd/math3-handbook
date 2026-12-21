---
title: Dựng các ánh xạ liên tục
source: content/G1-topology/02-maps-and-homeomorphisms/02-tmap-building.md
source_hash: "01e26d91"
translator: agent
reviewed_by: ""
---

Phần lớn các ánh xạ được dựng từ những ánh xạ đơn giản hơn. Mục này đưa ra các quy tắc, giống như trong N3 nhưng có chứng minh ngắn hơn.

::: proposition prop:tmap-composition (Ánh xạ hằng, ánh xạ đồng nhất và ánh xạ hợp)
Mỗi ánh xạ hằng $X \to Y$ và ánh xạ đồng nhất của $X$ đều liên tục. Nếu $f \colon X \to Y$ và $g \colon Y \to Z$ liên tục, thì $g \circ f$ cũng vậy.
:::

::: proof
Một ánh xạ hằng với giá trị $c$ có nghịch ảnh là $X$ hay $\varnothing$, tùy theo $c \in V$ hay không. Ánh xạ đồng nhất có $V$ là nghịch ảnh của $V$. Với $W$ mở trong $Z$, $(g \circ f)^{-1}(W) = f^{-1}(g^{-1}(W))$, và $g^{-1}(W)$ mở, nên nghịch ảnh của nó qua $f$ là mở.
:::

::: lean prop:tmap-composition
:::

Với một tập con $A$ của $X$, các tập $U \cap A$ với $U$ mở trong $X$ tạo thành một tôpô trên $A$. Chương 3 nghiên cứu tôpô này, tôpô con, còn ở đây ta dùng nó cho các phép thu hẹp. Các tập đóng của $A$ là các tập $F \cap A$ với $F$ đóng trong $X$, vì $A \setminus (U \cap A) = (X \setminus U) \cap A$.

Nếu $f \colon X \to Y$ liên tục và $A \subseteq X$, thì thu hẹp $f|_A$ liên tục, vì $(f|_A)^{-1}(V) = f^{-1}(V) \cap A$. Nếu $f(X) \subseteq B \subseteq Y$, thì ánh xạ $f$ với tập đích $B$ liên tục, vì nghịch ảnh của $V \cap B$ là $f^{-1}(V)$. Vậy ta có thể thu nhỏ miền xác định và tập đích của một ánh xạ liên tục, hay mở rộng tập đích, mà vẫn giữ được tính liên tục.

Định lý tiếp theo dán các ánh xạ cho trên những mảnh của $X$, như trong @fig:tmap-pasting.

::: theorem thm:tmap-pasting (Bổ đề dán)
Cho $X = A \cup B$ với $A$ và $B$ đóng trong $X$, và cho $f \colon A \to Y$ và $g \colon B \to Y$ là các ánh xạ liên tục với $f = g$ trên $A \cap B$. Khi đó ánh xạ $h \colon X \to Y$ với $h = f$ trên $A$ và $h = g$ trên $B$ là liên tục. Điều này cũng đúng với một phủ hữu hạn của $X$ bởi các tập đóng, và với một phủ bất kỳ của $X$ bởi các tập mở.
:::

::: proof
Ta chứng minh trường hợp hai tập đóng; @exr:tmap-pasting-proof xét các trường hợp còn lại. Cho $F$ đóng trong $Y$. Khi đó $h^{-1}(F) = f^{-1}(F) \cup g^{-1}(F)$. Tập $f^{-1}(F)$ đóng trong $A$, nên nó bằng $C \cap A$ với một tập đóng $C$ nào đó của $X$, và nó đóng trong $X$ vì là giao của hai tập đóng. Tương tự, $g^{-1}(F)$ đóng trong $X$. Vậy $h^{-1}(F)$ là hợp của hai tập đóng, nên nó đóng.
:::

::: figure fig:tmap-pasting {fig=g1-tmap-pasting width=0.95}
(a) Ánh xạ $x$ trên mảnh đóng $A = [0, 1]$ và $2 - x$ trên mảnh đóng $B = [1, 2]$ trùng nhau tại $1$, và ánh xạ dán được là liên tục. (b) Ánh xạ $0$ trên $A = [0, 1)$ và $1$ trên $B = [1, 2]$: mỗi mảnh đều liên tục, nhưng $A$ không đóng, và ánh xạ dán được nhảy tại $1$.
:::

Bổ đề dán không còn đúng với các phủ đóng vô hạn: các tập $\{ x \}$ đóng trong $\mathbb{R}$ và phủ nó, và mỗi ánh xạ đều liên tục trên mỗi tập đó. Hình (b) của @fig:tmap-pasting cho thấy bổ đề cũng không đúng khi có một mảnh không đóng.

Một tiền cơ sở (@def:tsp-subbasis) cho một phép kiểm tra nhỏ hơn so với một cơ sở.

::: proposition prop:tmap-subbasis-test (Kiểm tra qua tiền cơ sở)
Cho $\mathcal{S}$ là một tiền cơ sở của tôpô của $Y$. Một ánh xạ $f \colon X \to Y$ liên tục đúng khi $f^{-1}(S)$ mở với mỗi $S \in \mathcal{S}$.
:::

::: proof
Điều kiện là cần, vì mỗi $S \in \mathcal{S}$ đều mở. Ngược lại, theo @prop:tsp-subbasis-generates, mỗi tập mở của $Y$ là một hợp của các giao hữu hạn của các phần tử của $\mathcal{S}$. Nghịch ảnh giữ nguyên hợp và giao, nên nghịch ảnh của một tập mở là một hợp của các giao hữu hạn của các tập mở, và nó mở.
:::

::: lean prop:tmap-subbasis-test
:::

Các tia mở $(a, \infty)$ và $(-\infty, b)$ tạo thành một tiền cơ sở của $\mathbb{R}$. Vậy $f \colon X \to \mathbb{R}$ liên tục đúng khi các tập $\{ f > a \}$ và $\{ f < b \}$ mở với mọi $a$ và $b$. @exr:tmap-subbasis-order dùng phép kiểm tra này.

::: check chk:tmap-building
1. Cho $f(x) = x$ với $x \le 0$ và $f(x) = x^2$ với $x \ge 0$. Chứng minh rằng $f \colon \mathbb{R} \to \mathbb{R}$ liên tục.
2. Cho $R$ là $\mathbb{R}$ với các tập mở $\varnothing$, $\mathbb{R}$ và $(a, \infty)$ với $a \in \mathbb{R}$. Chứng minh rằng ánh xạ đồng nhất từ $\mathbb{R}$ với tôpô thông thường vào $R$ là liên tục, còn $x \mapsto -x$ từ $R$ vào $R$ thì không.
3. Phủ $\mathbb{R}$ bởi hai tập rời nhau không mở cũng không đóng, và cho các ánh xạ liên tục trên chúng mà khi dán lại thì được một ánh xạ không liên tục.
:::
