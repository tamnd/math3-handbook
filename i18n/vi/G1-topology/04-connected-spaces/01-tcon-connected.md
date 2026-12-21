---
title: Không gian liên thông
source: content/G1-topology/04-connected-spaces/01-tcon-connected.md
source_hash: "6d68d541"
translator: agent
reviewed_by: ""
---

N3 định nghĩa một phép tách của một không gian mêtric bằng các tập mở (@def:mcon-separation). Định nghĩa này không dùng đến khoảng cách, nên nó dùng được trong mọi không gian tôpô.

::: definition def:tcon-connected (Không gian liên thông)
Cho $X$ là một không gian tôpô. Một phép tách của $X$ là một cặp $(U, V)$ các tập mở khác rỗng rời nhau với $U \cup V = X$. Không gian $X$ là **liên thông** khi nó không có phép tách nào. Một tập con của $X$ là liên thông khi nó liên thông như một không gian con.
:::

::: lean def:tcon-connected
:::

Với một không gian mêtric, đây là @def:mcon-connected, vì hai định nghĩa dùng cùng các tập mở. Theo @def:spq-subspace, một tập con $A$ của $X$ không liên thông đúng khi có các tập mở $U$ và $V$ của $X$ cùng giao $A$, với $A \subseteq U \cup V$ và $A \cap U \cap V = \varnothing$. @fig:tcon-separation vẽ một cặp như thế. Các tập $U$ và $V$ có thể giao nhau bên ngoài $A$.

::: figure fig:tcon-separation {fig=g1-tcon-separation width=0.8}
Một tập con $A$ của mặt phẳng gồm hai mảnh, với các tập mở $U$ và $V$ tách nó. Các tập $U$ và $V$ giao nhau, nhưng không giao nhau trong $A$.
:::

::: proposition prop:tcon-clopen (Tính liên thông qua tập vừa mở vừa đóng và qua ánh xạ)
Với một không gian tôpô $X$, các điều sau tương đương.

1. Không gian $X$ liên thông.
2. Các tập con duy nhất của $X$ vừa mở vừa đóng là $\varnothing$ và $X$.
3. Mỗi ánh xạ liên tục từ $X$ vào không gian rời rạc $\{ 0, 1 \}$ là hằng.
:::

::: proof
Nếu $(U, V)$ là một phép tách thì $U$ mở, và đóng vì là phần bù của $V$. Ngược lại, nếu $U$ vừa mở vừa đóng với $U \ne \varnothing, X$ thì $(U, X \setminus U)$ là một phép tách. Vậy 1 và 2 tương đương. Một ánh xạ liên tục $g \colon X \to \{ 0, 1 \}$ cho tập vừa mở vừa đóng $g^{-1}(0)$, và một tập vừa mở vừa đóng $U$ cho ánh xạ liên tục bằng $0$ trên $U$ và bằng $1$ ngoài $U$. Vậy 2 và 3 tương đương.
:::

::: lean prop:tcon-clopen
:::

Ta gọi một tập vừa mở vừa đóng là một tập clopen. Vài ví dụ:

- Một không gian thô là liên thông, vì các tập mở duy nhất của nó là $\varnothing$ và $X$. Không gian Sierpiński $\{ 0, 1 \}$ với các tập mở $\varnothing$, $\{ 1 \}$ và $\{ 0, 1 \}$ cũng vậy, vì $\{ 1 \}$ không đóng.
- Một không gian rời rạc có từ hai điểm trở lên thì không liên thông, vì mỗi điểm là tập vừa mở vừa đóng.
- Đường thẳng Sorgenfrey không liên thông: tập $[0, \infty)$ là một hợp của các tập cơ sở $[a, b)$, và phần bù $(-\infty, 0)$ của nó cũng vậy.
- Một tập con của $\mathbb{R}$ với tôpô thông thường là liên thông đúng khi nó là một khoảng (@thm:mcon-intervals).

Các chứng minh của N3 cho ảnh, hợp và bao đóng dùng các ánh xạ vào $\{ 0, 1 \}$ và bao đóng, nên chúng chuyển sang được. Đây là dạng mà ta dùng.

::: theorem thm:tcon-image (Ảnh liên tục)
Cho $f \colon X \to Y$ liên tục và cho $A \subseteq X$ liên thông. Khi đó $f(A)$ liên thông.
:::

::: proof
Cho $g \colon f(A) \to \{ 0, 1 \}$ liên tục. Khi đó $g \circ f$ liên tục trên $A$, nên nó là hằng, và $g$ là hằng vì mỗi điểm của $f(A)$ có dạng $f(a)$.
:::

::: lean thm:tcon-image
:::

Vậy tính liên thông là một tính chất tôpô: một không gian đồng phôi với một không gian liên thông thì liên thông. Một thương của một không gian liên thông là liên thông, vì nó là ảnh của ánh xạ thương. Đường tròn, mặt xuyến và mặt phẳng xạ ảnh của Chương 3 liên thông vì lý do này.

::: theorem thm:tcon-union (Hợp của các tập liên thông)
1. Cho $(A_i)_{i \in I}$ là các tập con liên thông của $X$ có một điểm chung $p$. Khi đó $\bigcup_i A_i$ liên thông.
2. Cho $A_1, A_2, \dots$ là các tập con liên thông của $X$ với $A_n \cap A_{n+1} \ne \varnothing$ với mỗi $n$. Khi đó $\bigcup_n A_n$ liên thông.
:::

::: proof
Với phần 1, cho $g$ là một ánh xạ liên tục từ $B = \bigcup_i A_i$ vào $\{ 0, 1 \}$. Trên mỗi $A_i$, nó là hằng với giá trị $g(p)$, nên nó là hằng trên $B$. Phần 2 là @exr:tcon-union-proof.
:::

::: lean thm:tcon-union
:::

@fig:tcon-chain vẽ hai phần này. Ở phần 2, các tập không nhất thiết có một điểm chung.

::: figure fig:tcon-chain {fig=g1-tcon-chain width=0.95}
(a) Các tập liên thông có một điểm chung $p$. (b) Một xích các tập liên thông trong đó mỗi tập giao tập kế tiếp. Trong cả hai trường hợp, hợp là liên thông.
:::

::: theorem thm:tcon-closure (Bao đóng)
Cho $A$ là một tập con liên thông của $X$ và cho $A \subseteq B \subseteq \overline{A}$. Khi đó $B$ liên thông.
:::

::: proof
Cho $g \colon B \to \{ 0, 1 \}$ liên tục, và giả sử $g$ nhận giá trị $0$ trên $A$ và không là hằng trên $B$. Tập $W = g^{-1}(1)$ mở trong $B$, nên $W = B \cap U$ với một tập mở $U$ của $X$. Một điểm $b \in W$ nằm trong $\overline{A}$, nên tập mở $U$ quanh $b$ giao $A$. Tại một điểm của $A \cap U$, giá trị của $g$ là $1$, điều này sai. Vậy $g$ là hằng trên $B$.
:::

::: lean thm:tcon-closure
:::

Chứng minh trong N3 dùng dãy. Ở đây ta dùng tập mở, vì trong một không gian tôpô, dãy không nhất thiết tìm được bao đóng.

::: check chk:tcon-connected
1. Tập $\{ 0, 1 \}$ với các tập mở $\varnothing$, $\{ 0 \}$, $\{ 1 \}$, $\{ 0, 1 \}$ có liên thông không? Còn với các tập mở $\varnothing$, $\{ 0 \}$, $\{ 0, 1 \}$ thì sao?
2. Cho $X$ liên thông và cho $f \colon X \to \mathbb{R}$ liên tục. Chứng tỏ rằng $f(X)$ là một khoảng.
3. Chứng tỏ rằng hợp của hai đường tròn của hình số tám là liên thông.
:::
