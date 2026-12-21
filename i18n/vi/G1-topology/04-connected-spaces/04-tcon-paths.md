---
title: Đường đi
source: content/G1-topology/04-connected-spaces/04-tcon-paths.md
source_hash: "e5d14367"
translator: agent
reviewed_by: ""
---

Một đường đi trong một không gian tôpô $X$ là một ánh xạ liên tục $\gamma \colon [0, 1] \to X$. Nó nối điểm đầu $\gamma(0)$ với điểm cuối $\gamma(1)$ của nó. Đây là @def:mcon-path-connected với một không gian tôpô thay cho một không gian mêtric.

::: definition def:tcon-path-connected (Không gian liên thông đường)
Một không gian tôpô $X$ là **liên thông đường** khi hai điểm bất kỳ của $X$ được nối bởi một đường đi trong $X$.
:::

::: lean def:tcon-path-connected
:::

Mỗi tập con lồi của $\mathbb{R}^n$ là liên thông đường, nhờ các đoạn thẳng. Không gian Sierpiński $\{ 0, 1 \}$, với các tập mở $\varnothing$, $\{ 1 \}$ và $\{ 0, 1 \}$, là liên thông đường. Ánh xạ $\gamma$ với $\gamma(0) = 0$ và $\gamma(t) = 1$ với $t > 0$ là liên tục, vì $\gamma^{-1}(\{ 1 \}) = (0, 1]$ mở trong $[0, 1]$.

::: definition def:tcon-path-component (Thành phần liên thông đường)
Cho $X$ là một không gian tôpô. Với $x, y \in X$, viết $x \simeq y$ khi có một đường đi trong $X$ nối $x$ với $y$. Các lớp của quan hệ này là các **thành phần liên thông đường** của $X$.
:::

::: lean def:tcon-path-component
:::

Quan hệ này là một quan hệ tương đương (@exr:tcon-path-relation). Một đường đi hằng nối $x$ với $x$, đường đi $t \mapsto \gamma(1 - t)$ chạy ngược lại dọc theo $\gamma$, và hai đường đi có chung một đầu mút được nối với nhau nhờ bổ đề dán (@thm:tmap-pasting).

::: theorem thm:tcon-paths (Đường đi và tính liên thông)
1. Một không gian liên thông đường là liên thông.
2. Mỗi thành phần liên thông đường của $X$ nằm trong một thành phần liên thông của $X$.
3. Một ảnh liên tục của một không gian liên thông đường là liên thông đường.
:::

::: proof
Với phần 1, cho $X$ liên thông đường và khác rỗng, và cố định $a \in X$. Với mỗi $x \in X$, có một đường đi $\gamma_x$ nối $a$ với $x$, và ảnh của nó liên thông theo @thm:tcon-image, vì $[0, 1]$ liên thông. Mọi ảnh này đều chứa $a$, và hợp của chúng là $X$, nên $X$ liên thông theo @thm:tcon-union. Phần 2 suy ra từ đó, vì một thành phần liên thông đường là liên thông đường. Với phần 3, nếu $\gamma$ nối $x$ với $y$ trong $X$ thì $f \circ \gamma$ nối $f(x)$ với $f(y)$.
:::

::: lean thm:tcon-paths
:::

Chiều ngược của phần 1 không đúng. Đường cong sin của nhà tôpô trong @fig:tcon-opening là liên thông nhưng không liên thông đường (@prop:mcon-sine-curve). Các thành phần liên thông đường của nó là đồ thị $G$ và đoạn thẳng $J$, còn thành phần liên thông duy nhất của nó là cả không gian. Thành phần liên thông đường $G$ không đóng. Vậy các thành phần liên thông đường, khác với các thành phần liên thông, không nhất thiết đóng.

Không gian cái lược cho một ví dụ thứ hai, với một bài học khác. Cho $B = [0, 1] \times \{ 0 \}$, cái sống lược, và cho $T_0 = \{ 0 \} \times [0, 1]$ và $T_n = \{ 1/n \} \times [0, 1]$ với $n \ge 1$, các răng lược. Không gian cái lược là $K = B \cup T_0 \cup \bigcup_{n \ge 1} T_n$.

::: proposition prop:tcon-comb (Không gian cái lược)
1. Không gian cái lược $K$ là liên thông đường.
2. Không gian cái lược bị xóa $D = K \setminus (\{ 0 \} \times (0, 1))$ là liên thông nhưng không liên thông đường.
:::

::: proof
Với phần 1, mỗi điểm của $K$ nằm trên một răng, và răng đó chạy xuống tới sống lược. Vậy một đường đi xuống theo răng rồi dọc theo sống lược nối điểm đó với $(0, 0)$. Với phần 2, $D = A \cup \{ (0, 1) \}$ với $A = B \cup \bigcup_{n \ge 1} T_n$. Đây là không gian $C$ của @exr:mcon-comb, bài tập này chứng tỏ rằng $A$ liên thông đường, rằng $D$ liên thông, và rằng không có đường đi nào trong $D$ nối $(0, 1)$ với một điểm của $A$.
:::

@fig:tcon-comb vẽ cả hai không gian. Các thành phần liên thông đường của $D$ là $\{ (0, 1) \}$ và $A$.

::: figure fig:tcon-comb {fig=g1-tcon-comb width=0.95}
(a) Không gian cái lược $K$: sống lược, răng $T_0$ tại $0$ và các răng $T_n$ tại $1/n$. Một đường đi chạy xuống theo một răng rồi dọc theo sống lược. (b) Không gian cái lược bị xóa $D$: răng $T_0$ bị bỏ đi trừ hai đầu mút của nó. Không có đường đi nào rời khỏi điểm $(0, 1)$.
:::

::: check chk:tcon-paths
1. Chứng tỏ rằng đường tròn $S^1$ là liên thông đường.
2. Hợp của hai trục tọa độ của mặt phẳng có liên thông đường không? Còn hợp của hai nửa đường thẳng mở $\{ (x, 0) : x > 0 \}$ và $\{ (0, y) : y > 0 \}$ thì sao?
3. Chứng tỏ rằng một không gian liên thông đường có từ hai điểm trở lên thì không là một không gian rời rạc.
:::
