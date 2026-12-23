---
title: Lý thuyết Riesz
source: content/N7-functional-analysis/09-compact-fredholm/04-fred-riesz.md
source_hash: "7585ad1b"
translator: agent
reviewed_by: ""
---

N3 đã chứng minh bổ đề Riesz (@thm:nsp-riesz-lemma). Giả sử không gian định chuẩn $V$ có một không gian con đóng $W \ne V$. Khi đó với mỗi $0 < \theta < 1$ có các vectơ đơn vị có khoảng cách tới $W$ ít nhất là $\theta$. Năm 1918, Riesz dùng bổ đề này để nghiên cứu $z - T$ với một toán tử compact $T$ và một vô hướng $z \ne 0$. Vì $z - T = z (I - T/z)$, và $T/z$ compact, nên chỉ cần xét $I - T$. Trong mục này, $X$ là một không gian Banach và $T \in B(X)$ compact.

## Hạt nhân và ảnh

::: theorem thm:fred-riesz (Định lý Riesz về nhiễu compact của toán tử đồng nhất)
Cho $X$ là một không gian Banach, cho $T \in B(X)$ compact, và cho $z \in \mathbb{K}$ với $z \ne 0$.

1. Hạt nhân của $z - T$ hữu hạn chiều.
2. Ảnh của $z - T$ đóng.
3. Với mỗi $k \ge 1$, $(z - T)^k = z^k (I - T_k)$ với một toán tử compact $T_k$. Vậy các phần 1 và 2 cũng đúng với $(z - T)^k$.
:::

::: proof
Lấy $z = 1$, và đặt $N = \ker(I - T)$.

1. Trên $N$ ta có $T x = x$. Vậy hình cầu đơn vị đóng của $N$ bằng ảnh của nó qua $T$, và nó compact. Theo @cor:nsp-compact-ball, $N$ hữu hạn chiều.
2. Theo @prop:hahn-finite-complemented, $X = N \oplus W$ với một không gian con đóng $W$. Ta khẳng định rằng có một $c > 0$ với $\lVert (I - T) w \rVert \ge c \lVert w \rVert$ với $w \in W$. Nếu không, có các $w_n \in W$ với $\lVert w_n \rVert = 1$ và $(I - T) w_n \to 0$. Một dãy con có $T w_{n_k} \to y$. Khi đó $w_{n_k} = (I - T) w_{n_k} + T w_{n_k} \to y$. Vậy $y \in W$, vì $W$ đóng, và $\lVert y \rVert = 1$. Ngoài ra $(I - T) y = \lim (I - T) w_{n_k} = 0$, nên $y \in N \cap W = \{ 0 \}$, mâu thuẫn. Ảnh của $I - T$ là $(I - T)(W)$, vì $I - T$ bằng $0$ trên $N$. Ảnh này đóng theo @thm:bop-closed-range, áp dụng cho $I - T$ trên không gian Banach $W$.
3. Theo công thức nhị thức, $(I - T)^k = I - T_k$ với $T_k = - \sum_{j=1}^{k} \binom{k}{j} (-T)^j$. Mỗi lũy thừa $T^j$ compact theo @prop:fred-ideal, và $T_k$ cũng vậy.
:::

::: lean thm:fred-riesz
:::

Định lý sai với $z = 0$. Chính toán tử $T$ có thể có ảnh không đóng. Chẳng hạn, ảnh của $D$ trên $\ell^2$ chứa mọi dãy hữu hạn, nên nó trù mật. Nó không chứa $(1, \frac12, \frac13, \ldots)$, vì dãy duy nhất được $D$ biến thành dãy này là $(1, 1, 1, \ldots) \notin \ell^2$.

## Các xích hạt nhân và ảnh

Đặt $N_k = \ker (I - T)^k$ và $R_k = \operatorname{ran} (I - T)^k$, với $N_0 = \{ 0 \}$ và $R_0 = X$. Khi đó
$$ N_0 \subseteq N_1 \subseteq N_2 \subseteq \cdots , \qquad R_0 \supseteq R_1 \supseteq R_2 \supseteq \cdots . $$
Với một ma trận, cả hai xích đều dừng, vì các số chiều bị chặn. Với phép dịch phải trên $\ell^2$, $\operatorname{ran} S^k$ là tập các $x$ với $x_1 = \dots = x_k = 0$, và xích các ảnh không bao giờ dừng. Tính compact loại trừ điều này với $I - T$.

::: example ex:fred-chains-example (Các xích dừng sau ba bước)
Trên $\ell^2$ cho
$$ T x = \Big( x_1 + x_2, \ x_2 + x_3, \ x_3, \ \frac{x_4}{4}, \ \frac{x_5}{5}, \ \ldots \Big) . $$
Toán tử $T$ là tổng của một toán tử hạng $3$ và một toán tử đường chéo với các phần tử dần về $0$, nên $T$ compact. Khi đó $(I - T) x = (-x_2, -x_3, 0, \frac34 x_4, \frac45 x_5, \ldots)$. Trên ba tọa độ đầu, $I - T$ biến $e_3 \mapsto -e_2 \mapsto e_1 \mapsto 0$. Trên các tọa độ còn lại, nó là đường chéo với các phần tử $1 - 1/n \ge \frac34$, nên khả nghịch ở đó. Vậy $\dim N_k = k$ với $k \le 3$ và $\dim N_k = 3$ với $k \ge 3$. Ảnh $R_k$ gồm các $x$ với $x_j = 0$ khi $3 - k < j \le 3$, và nó có đối chiều $\min(k, 3)$. @fig:fred-chains vẽ hai xích này.
:::

::: figure fig:fred-chains {fig=n7-fred-chains width=0.95}
Các xích của @ex:fred-chains-example. Trái: $\dim N_k$ theo $k$. Phải: đối chiều của $R_k$ theo $k$. Cả hai tăng thêm $1$ sau mỗi bước cho tới $k = 3$, rồi giữ không đổi.
:::

::: proposition prop:fred-chains (Các xích dừng)
Cho $X$ là một không gian Banach và cho $T \in B(X)$ compact. Có các số nguyên $p, q \ge 0$ với $N_k = N_p$ với mỗi $k \ge p$ và $R_k = R_q$ với mỗi $k \ge q$.
:::

::: proof
Nếu $N_k = N_{k+1}$ với một $k$ nào đó, thì $N_{k+1} = N_{k+2}$. Thật vậy, với $x \in N_{k+2}$, vectơ $(I - T) x$ nằm trong $N_{k+1} = N_k$, nên $x \in N_{k+1}$. Vậy chỉ cần chỉ ra rằng $N_k = N_{k+1}$ với một $k$ nào đó. Giả sử không phải vậy. Mỗi $N_k$ đóng, và $N_k \ne N_{k+1}$. Theo @thm:nsp-riesz-lemma, có các $x_k \in N_{k+1}$ với $\lVert x_k \rVert = 1$ và khoảng cách tới $N_k$ ít nhất là $\frac12$. Với $j < k$,
$$ T x_k - T x_j = x_k - \big( (I - T) x_k + x_j - (I - T) x_j \big) . $$
Vectơ trong ngoặc nằm trong $N_k$: $(I - T) x_k \in N_k$, $x_j \in N_{j+1} \subseteq N_k$ và $(I - T) x_j \in N_j \subseteq N_k$. Vậy $\lVert T x_k - T x_j \rVert \ge \frac12$, và $(T x_k)$ không có dãy con hội tụ nào. Điều này mâu thuẫn với tính compact của $T$.

Với các ảnh, $R_k = R_{k+1}$ cho $R_{k+1} = (I - T) R_k = (I - T) R_{k+1} = R_{k+2}$. Mỗi $R_k$ đóng theo @thm:fred-riesz. Nếu $R_k \ne R_{k+1}$ với mọi $k$, lấy $x_k \in R_k$ với $\lVert x_k \rVert = 1$ và khoảng cách tới $R_{k+1}$ ít nhất là $\frac12$. Với $j > k$, cùng đẳng thức đó vẫn đúng, và giờ vectơ trong ngoặc nằm trong $R_{k+1}$. Một lần nữa $\lVert T x_k - T x_j \rVert \ge \frac12$, mâu thuẫn.
:::

::: lean prop:fred-chains
:::

Phần ghi chú của Chương 7 trong N3 đã báo trước các toán tử compact của Riesz. @thm:fred-riesz và @prop:fred-chains là cốt lõi của **lý thuyết Riesz-Schauder**, và Mục 9.5 bổ sung phần của Schauder, tức toán tử liên hợp. @exr:fred-riesz1918 chỉ ra rằng hai xích dừng tại cùng một chỉ số $p$, và $X = N_p \oplus R_p$.

::: check chk:fred-riesz
1. Cho $T = \frac12 I$ trên một không gian Banach vô hạn chiều, và cho $z = \frac12$. Tìm hạt nhân của $z - T$. Vì sao điều này không mâu thuẫn với @thm:fred-riesz?
2. Trong @ex:fred-chains-example, tìm một vectơ của $N_2$ không nằm trong $N_1$.
3. Cho $T$ compact với $T^2 = 0$. Tìm toán tử $T_2$ của @thm:fred-riesz.
:::
