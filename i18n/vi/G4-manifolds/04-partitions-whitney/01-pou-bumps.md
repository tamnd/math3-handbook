---
title: Hàm bướu
source: content/G4-manifolds/04-partitions-whitney/01-pou-bumps.md
source_hash: "ff93a279"
translator: agent
reviewed_by: ""
---

Chương 2 đã dựng một hàm trên một đa tạp bằng $1$ gần một điểm và bằng $0$ ở xa điểm đó (@lem:tgt-bump). Chương này cần nhiều hàm như vậy, và cần kiểm soát được nơi chúng bằng $1$ và nơi chúng bằng $0$. Mục này gom lại các hàm một biến mà từ đó mọi hàm như vậy được tạo ra, cùng các hàm bướu trên $\mathbb{R}^n$.

## Một hàm phẳng tại 0

Đặt
$$ g(t) = \begin{cases} e^{-1/t} , & t > 0 , \\ 0 , & t \le 0 . \end{cases} $$ {#eq:pou-flat}
Với $t > 0$, hàm $g$ dương và trơn, và $g(t) \to 1$ khi $t \to \infty$. Với $t \le 0$, nó bằng $0$. Câu hỏi là điều gì xảy ra tại $t = 0$, nơi hai công thức gặp nhau. N1 đã trả lời câu hỏi này cho hàm $e^{-1/x^2}$ (@ex:tay-flat), và chứng minh đó dùng được ở đây với vài thay đổi nhỏ.

::: lemma lem:pou-flat (Một hàm trơn có mọi đạo hàm bằng 0 tại 0)
Hàm $g$ của @eq:pou-flat trơn trên $\mathbb{R}$, và $g^{(k)}(0) = 0$ với mọi $k \ge 0$. Với $t > 0$,
$$ g^{(k)}(t) = p_k(1/t) \, e^{-1/t} , $$
trong đó $p_0 = 1$ và $p_{k+1}(s) = s^2 \big( p_k(s) - p_k'(s) \big)$. Mỗi $p_k$ là một đa thức bậc $2k$.
:::

::: proof
Với $t > 0$, viết $s = 1/t$, khi đó $ds/dt = -s^2$. Nếu $g^{(k)}(t) = p_k(s) e^{-s}$ thì quy tắc dây chuyền cho
$$ g^{(k+1)}(t) = -s^2 \big( p_k'(s) - p_k(s) \big) e^{-s} = p_{k+1}(s) \, e^{-s} . $$
Bằng quy nạp, điều này chứng minh công thức với $t > 0$, và bậc của $p_{k+1}$ là $2 + \deg p_k$. Với $t < 0$, mọi đạo hàm đều bằng $0$.

Tại $t = 0$, ta chứng minh bằng quy nạp rằng $g^{(k)}(0) = 0$. Với $k = 0$, đây là định nghĩa. Giả sử $g^{(k)}(0) = 0$. Tỉ sai phân bên trái $\big( g^{(k)}(t) - g^{(k)}(0) \big)/t$ bằng $0$ với $t < 0$. Tỉ sai phân bên phải là
$$ \frac{g^{(k)}(t)}{t} = s \, p_k(s) \, e^{-s} \longrightarrow 0 \qquad (t \to 0^+, \ s \to \infty) , $$
vì $e^{s}$ tăng nhanh hơn mọi đa thức theo $s$. Vậy $g^{(k+1)}(0) = 0$. Cùng giới hạn đó cho thấy $g^{(k+1)}(t) \to 0$ khi $t \to 0^+$, nên mỗi đạo hàm liên tục tại $0$.
:::

::: lean lem:pou-flat
:::

Các đa thức đầu tiên là $p_1(s) = s^2$ và $p_2(s) = s^4 - 2s^3$. Vậy $g'(t) = e^{-1/t}/t^2$ và $g''(t) = (1 - 2t) e^{-1/t}/t^4$ với $t > 0$. @fig:pou-bump (a) vẽ $g$, $g'$ và $g''$. Cả ba rời trục hoành tại $0$ chậm đến mức không đạo hàm nào nhận ra được góc gãy.

Chuỗi Taylor của $g$ tại $0$ bằng $0$, còn $g$ khác $0$ với $t > 0$. Vậy $g$ trơn nhưng không giải tích tại $0$. Đây không phải là một khiếm khuyết. Một hàm giải tích trên một khoảng mà triệt tiêu trên một khoảng mở nhỏ hơn thì triệt tiêu trên cả khoảng. Vậy một hàm giải tích không bao giờ có thể bằng $1$ gần một điểm và bằng $0$ gần một điểm khác, và các hàm bướu phải là những hàm trơn không giải tích. Đây là lý do chính khiến lý thuyết đa tạp trơn dùng các hàm trơn chứ không dùng các hàm giải tích.

## Một hàm bậc thang trơn

Từ $g$, ta dựng một hàm trơn đi lên từ $0$ đến $1$ trên $[0, 1]$ và không đổi ở những nơi khác.

::: lemma lem:pou-step (Một hàm bậc thang trơn)
Đặt
$$ h(t) = \frac{g(t)}{g(t) + g(1 - t)} . $$ {#eq:pou-step}
Khi đó $h$ trơn trên $\mathbb{R}$, $h(t) = 0$ với $t \le 0$, $h(t) = 1$ với $t \ge 1$, và $0 < h(t) < 1$ với $0 < t < 1$. Hơn nữa $h(t) + h(1 - t) = 1$ với mọi $t$, và $h$ tăng.
:::

::: proof
Mẫu số dương tại mỗi $t$: với $t > 0$, số hạng $g(t)$ dương, và với $t \le 0$, số hạng $g(1 - t)$ dương. Vậy $h$ là thương của hai hàm trơn với mẫu số không bao giờ bằng $0$, nên nó trơn. Với $t \le 0$, tử số bằng $0$. Với $t \ge 1$, $g(1 - t) = 0$ và $h(t) = 1$. Với $0 < t < 1$, cả hai số hạng đều dương, nên $0 < h(t) < 1$. Tổng $h(t) + h(1 - t)$ có tử số $g(t) + g(1 - t)$, bằng mẫu số. Cuối cùng, $1/h(t) = 1 + g(1 - t)/g(t)$ với $0 < t < 1$, và $g(1 - t)/g(t) = \exp\big( 1/t - 1/(1 - t) \big)$ giảm khi $t$ tăng.
:::

::: lean lem:pou-step
:::

@fig:pou-bump (b) vẽ $h$ và đạo hàm của nó. Đạo hàm này là một hàm trơn dương trên $(0, 1)$ và bằng $0$ ở những nơi khác, với mọi đạo hàm của nó bằng $0$ tại $0$ và tại $1$.

## Hàm bướu trên không gian Euclid

Với $0 < r < R$, đặt
$$ b_{r,R}(\mathbf{x}) = h\Big( \frac{R^2 - \lVert \mathbf{x} \rVert^2}{R^2 - r^2} \Big) , \qquad \mathbf{x} \in \mathbb{R}^n . $$ {#eq:pou-bump-rn}
Đây là hàm trong chứng minh của @lem:tgt-bump, với $R = 2r$. Nó trơn, vì là hợp của $h$ với một đa thức. Đối số của $h$ ít nhất bằng $1$ khi $\lVert \mathbf{x} \rVert \le r$ và nhiều nhất bằng $0$ khi $\lVert \mathbf{x} \rVert \ge R$. Vậy $b_{r,R} = 1$ trên quả cầu đóng $\bar{B}_r$ và $b_{r,R} = 0$ bên ngoài quả cầu mở $B_R$, và $0 \le b_{r,R} \le 1$ ở mọi nơi. @fig:pou-bump (c) vẽ $b_{1,2}$ trên $\mathbb{R}^2$.

::: figure fig:pou-bump {fig=g4-pou-bump width=1.0}
(a) Hàm phẳng $g(t) = e^{-1/t}$ của @eq:pou-flat cùng hai đạo hàm đầu tiên $g'$ và $g''$ của nó, tất cả bằng $0$ với $t \le 0$. (b) Hàm bậc thang trơn $h$ của @eq:pou-step và đạo hàm $h'$ của nó. (c) Hàm bướu $b_{1,2}$ của @eq:pou-bump-rn trên $\mathbb{R}^2$, bằng $1$ trên đĩa bán kính $1$ và bằng $0$ bên ngoài đĩa bán kính $2$.
:::

Một bản tịnh tiến $b_{r,R}(\mathbf{x} - \mathbf{a})$ bằng $1$ trên $\bar{B}_r(\mathbf{a})$ và bằng $0$ bên ngoài $B_R(\mathbf{a})$. Giá của $b_{r,R}$, tức bao đóng của tập nơi nó khác $0$ (@def:ury-support), là quả cầu đóng $\bar{B}_R$. Với các hàm này, ta có thể đặt tên cho đối tượng tổng quát.

::: definition def:pou-bump (Hàm bướu)
Cho $M$ là một đa tạp trơn, $A \subseteq M$ là một tập đóng, và $U \supseteq A$ là một tập mở. Một **hàm bướu** cho $A$ có giá trong $U$ là một hàm trơn $\psi \colon M \to [0, 1]$ với $\psi = 1$ trên $A$ và $\operatorname{supp} \psi \subseteq U$.
:::

::: lean def:pou-bump
:::

Vậy $b_{r,R}$ là một hàm bướu cho $\bar{B}_r$ có giá trong mỗi tập mở chứa $\bar{B}_R$, chẳng hạn trong $B_{R'}$ với $R' > R$. Hàm của @lem:tgt-bump là một hàm bướu cho một lân cận đóng của một điểm, có giá trong một lân cận mở $W$ cho trước. Trên một đa tạp, các hàm bướu cho điểm đến từ các hàm bướu trên $\mathbb{R}^n$ qua một bản đồ. Các hàm bướu cho tập đóng bất kỳ cần nhiều bản đồ cùng lúc, và @prop:pou-cutoff dựng chúng bằng một phân hoạch đơn vị.

Giá đóng vai trò quan trọng trong chứng minh rằng các hàm như vậy trơn trên toàn $M$. Một hàm $\psi$ trơn trên một tập mở $U$ và bằng $0$ bên ngoài một tập đóng $K \subseteq U$ thì trơn trên $M$: các tập mở $U$ và $M \setminus K$ phủ $M$. Hàm $\psi$ trơn trên mỗi tập đó. Chứng minh của @lem:tgt-bump dùng điều này với $K$ compact, để $K$ đóng vì $M$ là không gian Hausdorff. Ta dùng nó nhiều lần dưới đây và gọi nó là quy tắc dán theo giá.

::: check chk:pou-bumps
1. Tính $p_3$, và kiểm tra rằng $\deg p_3 = 6$.
2. Chứng minh rằng $t \mapsto h(2t + 1) \, h(1 - 2t)$ là một hàm trơn trên $\mathbb{R}$, bằng $1$ tại $t = 0$ và bằng $0$ bên ngoài $(-1/2, 1/2)$. Nó bằng $1$ ở đâu?
3. Vì sao $\lVert \mathbf{x} \rVert \mapsto h(2 - \lVert \mathbf{x} \rVert)$ trơn trên $\mathbb{R}^n$, mặc dù $\lVert \mathbf{x} \rVert$ không trơn tại $\mathbf{0}$?
:::
