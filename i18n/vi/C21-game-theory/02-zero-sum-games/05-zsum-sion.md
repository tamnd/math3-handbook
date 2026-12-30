---
title: "Định lý minimax Sion"
source: content/C21-game-theory/02-zero-sum-games/05-zsum-sion.md
source_hash: "7106e55f"
translator: agent
reviewed_by: ""
---

Trong trò chơi hỗn hợp của một ma trận, $u(x, y) = x^{\mathsf T} A y$ tuyến tính theo từng biến, và các tập chiến lược là các đơn hình. Chứng minh ở @sec:zsum-minimax dùng cả hai sự kiện này. Định lý Sion chỉ giữ lại những gì chứng minh cần. Người chơi 1 có một tập lồi compact và người chơi 2 có một tập lồi, và lợi ích tựa lõm và nửa liên tục theo $x$, tựa lồi và nửa liên tục theo $y$. Ta theo chứng minh ngắn của Komiya [@komiya1988], với vai trò của hai người chơi đổi chỗ cho nhau. Chứng minh này chỉ dùng tính compact và tính liên thông của một đoạn thẳng.

::: definition def:zsum-semicontinuous (Hàm nửa liên tục và hàm tựa lõm) {lean="none: không dự định nối với Lean"}
Cho $S \subseteq \mathbb{R}^d$ và $f \colon S \to \mathbb{R}$. Hàm $f$ là *nửa liên tục trên* nếu $\limsup_k f(s_k) \le f(s)$ với mọi dãy $s_k \to s$ trong $S$, và là *nửa liên tục dưới* nếu $-f$ nửa liên tục trên. Nếu $S$ lồi, $f$ là *tựa lồi* nếu mỗi tập $\{ s \in S : f(s) \le \alpha \}$ lồi, như trong @def:cvxf-quasiconvex với $f = +\infty$ ngoài $S$, và là *tựa lõm* nếu $-f$ tựa lồi, tức là nếu mỗi tập $\{ f \ge \alpha \}$ lồi.
:::

Một hàm liên tục là nửa liên tục theo cả hai nghĩa, và một hàm lõm là tựa lõm. Một hàm tựa lồi $f$ thỏa $f(z) \le \max(f(a), f(b))$ với mọi $z$ trên đoạn $[a, b]$, vì tập lồi $\{ f \le \max(f(a), f(b)) \}$ chứa $a$ và $b$.

::: proposition prop:zsum-usc (Hàm nửa liên tục trên) {lean="none: không dự định nối với Lean"}
Cho $K \subseteq \mathbb{R}^d$ khác rỗng và compact, và cho $f, g \colon K \to \mathbb{R}$ nửa liên tục trên.

1. Mỗi tập $\{ s \in K : f(s) \ge c \}$ đóng.
2. Hàm $\min(f, g)$ nửa liên tục trên.
3. Hàm $f$ đạt giá trị lớn nhất trên $K$.
:::

::: proof
1. Nếu $f(s_k) \ge c$ và $s_k \to s$, thì $f(s) \ge \limsup_k f(s_k) \ge c$.
2. $\limsup_k \min(f(s_k), g(s_k)) \le \min(\limsup_k f(s_k), \limsup_k g(s_k)) \le \min(f(s), g(s))$.
3. Đặt $M = \sup_K f$, có thể bằng $+\infty$, và chọn $s_k \in K$ với $f(s_k) \to M$. Theo @thm:heine-borel và @thm:bolzano-weierstrass-rn, một dãy con hội tụ đến một $s \in K$ nào đó. Dọc theo dãy con đó, $f(s) \ge \limsup f(s_k) = M$. Vậy $M$ hữu hạn và $f(s) = M$.
:::

::: theorem thm:zsum-sion (Định lý minimax Sion) {lean="none: không dự định nối với Lean"}
Cho $X \subseteq \mathbb{R}^m$ khác rỗng, compact và lồi, cho $Y \subseteq \mathbb{R}^n$ khác rỗng và lồi, và cho $u \colon X \times Y \to \mathbb{R}$. Giả sử $u(\cdot, y)$ nửa liên tục trên và tựa lõm trên $X$ với mỗi $y \in Y$, và $u(x, \cdot)$ nửa liên tục dưới và tựa lồi trên $Y$ với mỗi $x \in X$. Khi đó
$$ \max_{x \in X} \inf_{y \in Y} u(x, y) = \inf_{y \in Y} \max_{x \in X} u(x, y) , $$ {#eq:zsum-sion}
và có một $x^* \in X$ đạt giá trị lớn nhất ở vế trái.
:::

Chứng minh có ba bước. Với $y \in Y$ và $c \in \mathbb{R}$, viết $L_c(y) = \{ x \in X : u(x, y) \ge c \}$; tập này đóng và lồi.

- Hai điểm: nếu không có $x$ nào đạt được $\alpha$ trước cả $y_1$ lẫn $y_2$, thì có một điểm của đoạn $[y_1, y_2]$ giữ mọi $x$ dưới $\alpha$. Bước này dùng tính liên thông của một đoạn thẳng.
- Hữu hạn điểm: điều đó cũng đúng với $y_1, \dots, y_k$, bằng quy nạp theo $k$ với một tập $X$ nhỏ hơn.
- Mọi điểm: các tập $L_c(y)$ với $c = \overline{v}$ có tính chất giao hữu hạn, và tính compact cho một điểm nằm trong tất cả các tập đó.

::: proof
Theo @prop:zsum-usc, mỗi $L_c(y)$ đóng, và mỗi giá trị lớn nhất dưới đây đều tồn tại. Mỗi $L_c(y)$ lồi vì $u(\cdot, y)$ tựa lõm.

*Hai điểm.* Cho $y_1, y_2 \in Y$ và $\alpha \in \mathbb{R}$ với $\max_x \min(u(x, y_1), u(x, y_2)) < \alpha$. Ta chứng minh rằng có $z \in [y_1, y_2]$ với $\max_x u(x, z) < \alpha$. Giả sử điều đó sai, tức là $L_\alpha(z) \neq \emptyset$ với mọi $z$ trên đoạn thẳng. Chọn $\beta$ với $\max_x \min(u(x, y_1), u(x, y_2)) < \beta < \alpha$. Khi đó các tập đóng $A = L_\beta(y_1)$ và $B = L_\beta(y_2)$ rời nhau. Với $z \in [y_1, y_2]$ và mỗi $x$, $u(x, z) \le \max(u(x, y_1), u(x, y_2))$, nên $L_\beta(z) \subseteq A \cup B$. Tập lồi $L_\beta(z)$ nằm trong $A$ hoặc trong $B$. Thật vậy, nếu nó có các điểm $a \in A$ và $b \in B$, thì đoạn thẳng từ $a$ đến $b$ nằm trong $A \cup B$. Khi đó các tham số $t \in [0, 1]$ của các điểm của nó trong $A$ và trong $B$ chia $[0, 1]$ thành hai tập đóng khác rỗng rời nhau, trái với @thm:mcon-intervals.

Viết $z_t = (1 - t) y_1 + t y_2$, và cho $I$ và $J$ là các tập các $t \in [0, 1]$ với $L_\alpha(z_t) \subseteq A$ và với $L_\alpha(z_t) \subseteq B$. Vì $L_\alpha(z_t)$ là một phần khác rỗng của $L_\beta(z_t)$, các tập $I$ và $J$ rời nhau và phủ $[0, 1]$, với $0 \in I$ và $1 \in J$. Ta chứng minh rằng $I$ đóng. Cho $t_k \in I$ và $t_k \to t$, và giả sử $t \in J$. Lấy $x \in L_\alpha(z_t) \subseteq B$. Vì $u(x, \cdot)$ nửa liên tục dưới, $\liminf_k u(x, z_{t_k}) \ge u(x, z_t) \ge \alpha > \beta$, nên $x \in L_\beta(z_{t_k})$ với $k$ lớn. Nhưng $L_\beta(z_{t_k})$ chứa tập khác rỗng $L_\alpha(z_{t_k}) \subseteq A$, nên nó nằm trong $A$, và $x \in A \cap B$, điều này sai. Tương tự, $J$ đóng, và $[0, 1]$ lại bị chia, trái với @thm:mcon-intervals.

*Hữu hạn điểm.* Ta chứng minh bằng quy nạp theo $k$: nếu $y_1, \dots, y_k \in Y$ và $\max_x \min_i u(x, y_i) < \alpha$, thì có $z \in Y$ với $\max_x u(x, z) < \alpha$. Ta chứng minh điều này cùng lúc cho mọi tập lồi compact khác rỗng $X$. Với $k = 1$, lấy $z = y_1$. Cho $k \ge 2$, và đặt $X' = L_\alpha(y_k)$. Nếu $X'$ rỗng, thì $u(x, y_k) < \alpha$ với mọi $x$, và $z = y_k$ thỏa mãn. Nếu không, $X'$ khác rỗng, compact và lồi, và $\min_{i < k} u(x, y_i) < \alpha$ với mỗi $x \in X'$, nên giá trị lớn nhất của hàm này trên $X'$ nhỏ hơn $\alpha$. Theo giả thiết quy nạp cho $X'$, có $y' \in Y$ với $u(x, y') < \alpha$ với mọi $x \in X'$. Khi đó $\min(u(x, y'), u(x, y_k)) < \alpha$ với mọi $x \in X$, và bước hai điểm cho $z$.

*Mọi điểm.* Cho $\overline{v}$ là vế phải của @eq:zsum-sion. Nó nhỏ hơn $+\infty$. Nếu $\overline{v} = -\infty$, thì theo @eq:zsum-lower-upper, $\inf_y u(x, y) = -\infty$ với mọi $x$, và cả hai vế bằng $-\infty$. Cho $\overline{v}$ hữu hạn. Với $y_1, \dots, y_k \in Y$, ta có $\max_x \min_i u(x, y_i) \ge \overline{v}$, vì nếu không, bước trước cho $z$ với $\max_x u(x, z) < \overline{v}$. Một điểm cực đại của $\min_i u(\cdot, y_i)$ nằm trong $L_{\overline{v}}(y_1) \cap \dots \cap L_{\overline{v}}(y_k)$. Vậy các tập đóng $L_{\overline{v}}(y)$, $y \in Y$, có [[finite-intersection-property|tính chất giao hữu hạn]] trong tập compact $X$, và theo @prop:cpt-fip, có một $x^*$ nằm trong tất cả các tập đó. Khi đó $\overline{v} \le \inf_y u(x^*, y) \le \underline{v} \le \overline{v}$.
:::

Với một ma trận $A$, hàm $x^{\mathsf T} A y$ trên $\Delta_m \times \Delta_n$ thỏa mọi giả thiết, nên @thm:zsum-sion chứng minh lại @thm:zsum-minimax. Định lý cũng cho các điểm yên ngựa trong các chiến lược thuần. Cho $X$ và $Y$ compact và lồi, và cho $u$ liên tục, lõm theo $x$ và lồi theo $y$. Khi đó, theo định lý và dạng của nó cho người chơi 2, cả hai người chơi đều có chiến lược tối ưu, và @prop:zsum-saddle cho một điểm yên ngựa (@exr:zsum-concave-convex).

Không thể bỏ tính compact, tính nửa liên tục hay tính tựa lõm. Trên $X = Y = [0, \infty)$, hàm $u(x, y) = x - y$ tuyến tính, nhưng $\underline{v} = -\infty$ và $\overline{v} = +\infty$: tính compact không còn. Sion đưa ra một ví dụ trên $[0, 1]^2$ trong đó chỉ một tính nửa liên tục không còn [@sion1958, Remark 3.6]: đặt $u(x, y) = 0$ nếu $y = 0$ và $x < \frac12$, hoặc $y = 1$ và $x \ge \frac12$, và $u(x, y) = 1$ trong các trường hợp còn lại. Mọi $x$ đều nhận $0$ trước $y = 0$ hoặc $y = 1$, nên $\underline{v} = 0$, và mọi $y$ đều cho phép $1$, nên $\overline{v} = 1$. Tính tựa lõm và tính tựa lồi vẫn đúng, và $u(x, \cdot)$ nửa liên tục dưới, nhưng $u(\cdot, 1)$ không nửa liên tục trên tại $x = \frac12$. Cuối cùng, $u(x, y) = (x - y)^2$ trên $[0, 1]^2$ liên tục và lồi theo $y$, nhưng không tựa lõm theo $x$, và $\underline{v} = 0 < \frac14 = \overline{v}$.

::: remark rem:zsum-sion-mathlib (Định lý Sion trong Mathlib)
Mathlib có định lý này dưới tên `Sion.exists_isSaddlePointOn`, trong các không gian vectơ tôpô, với chứng minh của Komiya. Trong đó, biến thứ nhất là biến được cực tiểu hóa, cả hai tập đều compact, và kết luận là một điểm yên ngựa theo nghĩa của `IsSaddlePointOn`. Bất đẳng thức minimax của @eq:zsum-lower-upper là `iSup₂_iInf₂_le_iInf₂_iSup₂`, cho các giá trị trong một thứ tự tuyến tính đầy đủ như `EReal`.
:::

::: check chk:zsum-sion
1. Hàm $\lceil x \rceil$ trên $[0, 2]$ là nửa liên tục trên hay nửa liên tục dưới? Nó có tựa lõm không?
2. Chứng minh dùng tính compact của $X$ ở đâu?
:::
