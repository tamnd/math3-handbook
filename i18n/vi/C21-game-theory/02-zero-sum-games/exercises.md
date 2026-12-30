---
title: "Bài tập"
source: content/C21-game-theory/02-zero-sum-games/exercises.md
source_hash: "edd353ba"
translator: agent
reviewed_by: ""
---

::: exercise exr:zsum-find-saddle {level=1}
Tìm mọi điểm yên ngựa của trò chơi thuần với ma trận
$$ A = \begin{pmatrix} 2 & -1 & 3 \\ 1 & 0 & 1 \\ 4 & -2 & 0 \end{pmatrix} , $$
và giá trị của nó.
:::

::: exercise exr:zsum-hide-four {level=1}
Giải trò trốn tìm với bốn hộp và $d = (1, \frac12, \frac13, \frac14)$. Sau đó chứng minh rằng với mọi $d_1, \dots, d_n > 0$, giá trị là $1 / \sum_i (1/d_i)$, và cả hai người chơi đều chơi $x_i = y_i = (1/d_i) / \sum_k (1/d_k)$.
:::

::: exercise exr:zsum-two-by-two {level=1}
Cho $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ không có điểm yên ngựa trong các chiến lược thuần. Chứng minh rằng $a$ và $d$ cùng lớn hơn $b$ và $c$, hoặc cùng nhỏ hơn. Sau đó chứng minh rằng, với $D = a + d - b - c$,
$$ \mathrm{val}(A) = \frac{a d - b c}{D} , \qquad x = \frac1D (d - c, \, a - b) , \qquad y = \frac1D (d - b, \, a - c) . $$
Áp dụng cho $a = 3$, $b = -1$, $c = -2$, $d = 1$.
:::

::: exercise exr:zsum-skew {level=1}
Giải trò chơi đối xứng
$$ A = \begin{pmatrix} 0 & 1 & -2 \\ -1 & 0 & 3 \\ 2 & -3 & 0 \end{pmatrix} . $$
Chứng minh rằng mỗi người chơi có đúng một chiến lược tối ưu.
:::

::: exercise exr:zsum-degenerate {level=2}
Cho $A = \begin{pmatrix} 1 & -1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix}$. Chứng minh rằng $\mathrm{val}(A) = 0$ và $X^*$ là đoạn thẳng gồm các điểm $(s, s, 1 - 2 s)$ với $0 \le s \le \frac12$.
:::

::: exercise exr:zsum-envelope {level=2}
Giải $A = \begin{pmatrix} 4 & 0 & 2 \\ 0 & 4 & 1 \end{pmatrix}$ bằng bao dưới.
:::

::: exercise exr:zsum-blotto-four {level=2}
Giải trò chơi Đại tá Blotto của @ex:zsum-blotto với $4$ đơn vị cho A và $3$ đơn vị cho B trên hai chiến trường.
:::

::: exercise exr:zsum-affine {level=2}
Chứng minh rằng $\mathrm{val}(a A + c J) = a \, \mathrm{val}(A) + c$ với $a > 0$ và $c$ thực, trong đó $J$ là ma trận toàn số một, và các chiến lược tối ưu không thay đổi. Điều gì xảy ra khi $a < 0$?
:::

::: exercise exr:zsum-statistics {level=2}
Một tham số $\theta$ bằng $0$ hoặc $1$. Ta quan sát một $X \in \{ 0, 1 \}$ với $P(X = 1) = \frac14$ nếu $\theta = 0$ và bằng $\frac34$ nếu $\theta = 1$. Một quy tắc $d$ đoán $\theta$ từ $X$, và rủi ro của nó tại $\theta$ là xác suất đoán sai. Viết bốn quy tắc và các rủi ro của chúng thành một trò chơi trong đó tự nhiên chọn $\theta$ và nhà thống kê chọn một quy tắc, có thể chọn ngẫu nhiên. Tìm giá trị, quy tắc minimax và các tiên nghiệm bất lợi nhất, tức là các chiến lược tối ưu của tự nhiên.
:::

::: exercise exr:zsum-concave-convex {level=2}
Cho $X \subseteq \mathbb{R}^m$ và $Y \subseteq \mathbb{R}^n$ compact và lồi, và cho $u$ liên tục trên $X \times Y$, lõm theo $x$ và lồi theo $y$. Dùng @thm:zsum-sion để chứng minh rằng $u$ có một điểm yên ngựa $(x^*, y^*) \in X \times Y$. Cho một hàm liên tục $u$ trên $[0, 1]^2$, lồi theo $y$, không có điểm yên ngựa.
:::

::: exercise exr:zsum-fp-rps {level=2 compute=true}
Chạy chơi giả tưởng trong trò kéo, búa, bao qua $10^5$ bước, khi có nhiều lựa chọn ngang nhau thì chọn chiến lược thứ nhất. Vẽ $f_A(t)$ theo $t$ trên thang logarit, và ước lượng hệ số góc.
:::

::: exercise exr:zsum-lean-inequality {level=2 lean=true}
Trong Lean với Mathlib, chứng minh bất đẳng thức minimax thuần cho một ma trận hữu hạn: với $A \colon \mathrm{Fin}(m + 1) \to \mathrm{Fin}(n + 1) \to \mathbb{R}$, $\max_i \min_j A_{ij} \le \min_j \max_i A_{ij}$, bằng `Finset.sup'` và `Finset.inf'`.
:::

::: exercise exr:zsum-abs-square {level=3}
Tìm giá trị và các phân phối tối ưu của trò chơi trên hình vuông với $u(x, y) = |x - y|$.
:::

::: exercise exr:zsum-wald-finite {level=2}
Chơi trò chơi của @prop:zsum-wald trên $\{ 1, \dots, n \}$. Chứng minh rằng nó có một điểm yên ngựa trong các chiến lược thuần và có giá trị $0$. Sau đó viết số nguyên $i$ thành điểm $1 - 1/i$ của $[0, 1]$. Vì sao @prop:zsum-wald không mâu thuẫn với @thm:zsum-square-minimax?
:::

::: exercise exr:zsum-continuity {level=2}
Dùng @prop:zsum-value-lipschitz để chứng minh rằng $\mathrm{val}$ liên tục trên các ma trận cỡ $m \times n$. Sau đó cho $A_\varepsilon = \begin{pmatrix} \varepsilon & 0 \\ 0 & 0 \end{pmatrix}$. Tìm $X^*(A_\varepsilon)$ với $\varepsilon > 0$ và $\varepsilon < 0$, và chứng minh rằng $X^*$ không phụ thuộc liên tục vào ma trận.
:::

::: exercise exr:zsum-fictitious-limits {level=2}
Dùng @prop:zsum-robinson để chứng minh rằng mọi điểm giới hạn $(\bar x, \bar y)$ của dãy $(x(t), y(t))$ của chơi giả tưởng đều là một điểm yên ngựa của trò chơi hỗn hợp.
:::

## Cùng trao đổi

1. Trò trốn tìm và trò Blotto là các trò chơi chiến tranh. Hai bên có mục đích đối nghịch còn gặp nhau ở đâu khác nữa, và một mô hình tổng bằng không có công bằng ở đó không?
2. Một chiến lược hỗn hợp tối ưu bảo vệ một người chơi trước một đối thủ khôn ngoan. Nó có tốt trước một đối thủ cẩu thả không?
3. Chơi giả tưởng không cần biết gì về ma trận của người chơi kia ngoài số lần đếm các nước đi của người đó. Đây có phải là một mô hình tốt cho cách con người học một trò chơi không?
