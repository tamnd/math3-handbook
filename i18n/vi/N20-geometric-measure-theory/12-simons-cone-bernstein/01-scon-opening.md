---
title: "Một nón khó thắng"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/01-scon-opening.md
source_hash: "e35128a3"
translator: agent
reviewed_by: ""
---

Cho $k \ge 1$ là một số nguyên. Ta viết các điểm của $\mathbb{R}^{2k+2} = \mathbb{R}^{k+1} \times \mathbb{R}^{k+1}$ dưới dạng các cặp $z = (x, y)$. Tập $\{ \lvert x \rvert = \lvert y \rvert \}$ là một nón. Nó cắt mặt cầu đơn vị theo tích của hai mặt cầu $k$ chiều có bán kính $1/\sqrt2$. @fig:scon-cone cho thấy biên dạng của nó.

::: figure fig:scon-cone {fig=n20-scon-cone width=0.9}
Biên dạng của nón $\lvert x \rvert = \lvert y \rvert$. Mỗi điểm $(u, v)$ của góc phần tư đại diện cho tích của hai mặt cầu, $\lvert x \rvert = u$ và $\lvert y \rvert = v$. (a) Nón là đường chéo. (b) Hai mặt cầu trên điểm $(1/\sqrt2, 1/\sqrt2)$, với $k = 1$.
:::

Nón này có diện tích nhỏ nhất trong tất cả các mặt trùng với nó ở ngoài một hình cầu hay không? Tính đối xứng của nó đưa phép thử đầu tiên về các đường cong trong mặt phẳng. Đặt $u = \lvert x \rvert$ và $v = \lvert y \rvert$. Một đường cong $\gamma$ trong góc phần tư mở $\{ u > 0, v > 0 \}$ ứng với siêu mặt

$$ M_\gamma = \{ (x, y) \in \mathbb{R}^{k+1} \times \mathbb{R}^{k+1} : (\lvert x \rvert, \lvert y \rvert) \in \gamma \}. $$ {#eq:scon-rotation}

::: proposition prop:scon-weight (Diện tích là độ dài có trọng số) {lean="none: Mathlib has no area of a submanifold"}
Cho $\gamma$ là một đường cong đơn ánh $t \mapsto (u(t), v(t))$ thuộc lớp $C^1$ trên một khoảng mở $I$, có giá trị trong góc phần tư mở. Khi đó

$$ \mathcal{H}^{2k+1}(M_\gamma) = \bigl( (k+1) \, \omega_{k+1} \bigr)^2 \int_I (uv)^k \sqrt{u'^2 + v'^2} \, dt . $$ {#eq:scon-weighted-length}
:::

::: proof
Số $(k+1) \omega_{k+1}$ là diện tích của mặt cầu đơn vị $S^k$. Ánh xạ $\Phi(t, \alpha, \beta) = (u(t) \alpha, v(t) \beta)$ từ $I \times S^k \times S^k$ lên $M_\gamma$ là đơn ánh. Ta dùng công thức diện tích (@thm:arco-area) trong các bản đồ địa phương của các mặt cầu. Đạo hàm của $\Phi$ đưa hướng của $t$ thành $(u' \alpha, v' \beta)$, một vectơ có độ dài $\sqrt{u'^2 + v'^2}$. Nó nhân các vectơ tiếp xúc với mặt cầu thứ nhất với $u$ và các vectơ tiếp xúc với mặt cầu thứ hai với $v$. Ba ảnh này đôi một trực giao, vì $\alpha$ trực giao với các vectơ tiếp xúc của $S^k$ tại $\alpha$. Vậy Jacobi là $u^k v^k \sqrt{u'^2 + v'^2}$. Tích phân trên hai mặt cầu cho hằng số.
:::

Ta gọi $\int_\gamma (uv)^k \, ds$ là *chi phí* của đường cong. Một mặt trùng với nón khi $\lvert x \rvert \ge 1$, $\lvert y \rvert \ge 1$ được cho bởi một đường cong từ $(1, 1)$ tới đỉnh hoặc tới một trong hai trục. Tại một điểm $(a, 0)$ của một trục, mặt cầu thứ hai co lại thành một điểm, nên mặt khép kín ở đó.

::: example ex:scon-diagonal (Chi phí của đường chéo và mật độ của nón)
Đường chéo từ $(1, 1)$ tới $0$ là $t \mapsto (t, t)$ với $0 < t < 1$. Chi phí của nó là

$$ \int_0^1 t^{2k} \sqrt2 \, dt = \frac{\sqrt2}{2k + 1} . $$ {#eq:scon-diagonal}

Đó là $0.4714$ với $k = 1$, $0.2828$ với $k = 2$ và $0.2020$ với $k = 3$. Phần của nón trong hình cầu đơn vị ứng với $0 < t < 1/\sqrt2$ và có chi phí $\frac{2^{-k}}{2k+1}$. Vậy diện tích của nó là $\bigl( (k+1) \omega_{k+1} \bigr)^2 \frac{2^{-k}}{2k+1}$. Ta chia cho diện tích $\omega_{2k+1}$ của đĩa phẳng có cùng số chiều và được mật độ của nón tại đỉnh:

$$ \frac{\bigl( (k+1) \, \omega_{k+1} \bigr)^2}{2^k \, (2k+1) \, \omega_{2k+1}} = \frac{\pi}{2}, \quad \frac32, \quad \frac{15\pi}{32} \qquad \text{với } k = 1, 2, 3 . $$ {#eq:scon-density}

Viết dưới dạng thập phân, các số này là $1.571$, $1.500$ và $1.473$. Một điểm trơn của một mặt có mật độ $1$, nên đỉnh không phải là một điểm trơn.
:::

Bây giờ ta tìm các đường cong rẻ hơn. Đoạn thẳng từ $(1, 1)$ tới $(a, 0)$ là $t \mapsto (1 - (1-a) t, 1 - t)$ với $0 < t < 1$, và chi phí của nó là $\sqrt{1 + (1-a)^2} \int_0^1 (1 - (1-a)t)^k (1-t)^k \, dt$. Với $k = 1$, tích phân là $\frac12 - \frac{1-a}{6} = \frac{2+a}{6}$. Với $a = \frac12$, chi phí là

$$ \frac{5}{12} \cdot \frac{\sqrt5}{2} = 0.4658 , $$

và số này nhỏ hơn $0.4714$. Vậy với $k = 1$, nón trong $\mathbb{R}^4$ không có diện tích nhỏ nhất. Bảng dưới đây cho các đường cong rẻ nhất mà một máy tính tìm được. Mục 12.9 mô tả phương pháp.

| $k$ | $n = 2k+2$ | đường chéo | đoạn thẳng tới $(\frac12, 0)$ | đường cong rẻ nhất tìm được | điểm cuối của nó |
|---|---|---|---|---|---|
| $1$ | $4$ | $0.47140$ | $0.46585$ | $0.46268$ | $(0.636, 0)$ |
| $2$ | $6$ | $0.28284$ | $0.28883$ | $0.28281$ | $(0.314, 0)$ |
| $3$ | $8$ | $0.20203$ | $0.20863$ | $0.20203$ | $(0, 0)$ |

Với $k = 2$, chương trình không tìm được đoạn thẳng nào tới một trục mà rẻ hơn đường chéo, nhưng một đường cong thắng với cách biệt $0.00003$. Với $k = 3$, nó không tìm được đường cong nào rẻ hơn. Một bảng số không phải là một chứng minh, vì hiệu với $k = 2$ nhỏ ngang với sai số của một phép tính thô. Điều này dẫn tới ba câu hỏi.

- Trong những số chiều nào, một biến đổi nhỏ có thể thắng được nón? Biến phân bậc hai của diện tích trả lời câu hỏi này (Mục 12.2).
- Có nón *nào* với một điểm kỳ dị cô lập có thể có diện tích nhỏ nhất trong $\mathbb{R}^n$ với $n$ nhỏ không? Câu trả lời là không với $n \le 7$ (Mục 12.3 đến 12.5).
- Nón có thắng khi $k = 3$ không, trước mọi mặt chứ không chỉ trước các đường cong? Câu trả lời là có (Mục 12.6).

Con số $8$ khi đó quyết định một câu hỏi trông có vẻ khác: những hàm nào trên toàn bộ $\mathbb{R}^m$ có đồ thị với diện tích nhỏ nhất (Mục 12.7)?

::: check chk:scon-opening
1. Siêu mặt nào của $\mathbb{R}^4$ ứng với đoạn thẳng $\{ 1 \} \times (0, 1)$ trong góc phần tư, và diện tích của nó là bao nhiêu?
2. Vì sao chi phí của một đường cong được nhân với $\lambda^{2k+1}$ nếu ta phóng đường cong theo tỉ lệ $\lambda$?
3. Đoạn thẳng từ $(1,1)$ tới $(1, 0)$ có chi phí bao nhiêu với $k = 1$? Hãy so sánh nó với đường chéo.
:::
