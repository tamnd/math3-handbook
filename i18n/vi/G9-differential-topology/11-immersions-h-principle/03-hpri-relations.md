---
title: "Quan hệ và nghiệm hình thức"
source: content/G9-differential-topology/11-immersions-h-principle/03-hpri-relations.md
source_hash: "48f97171"
translator: agent
reviewed_by: ""
---

Tính chất là phép dìm là một điều kiện đặt lên các đạo hàm cấp một của một ánh xạ. Ta có thể nói gì về các điều kiện khác thuộc loại này? Mục này đưa chúng vào một ngôn ngữ chung và cho thấy rằng bước đi từ nghiệm hình thức đến nghiệm thực sự có lúc làm được và có lúc thất bại.

## Một điều kiện như một tập các jet

Một điểm của $J^1(M, N)$ là một bộ ba $(x, y, L)$ với $x \in M$, $y \in N$ và một ánh xạ tuyến tính $L \colon T_xM \to T_yN$ (@def:trnv-jet). Một ánh xạ trơn $f \colon M \to N$ cho các điểm $j^1f(x) = (x, f(x), df_x)$.

::: definition def:hpri-relation (Quan hệ cấp một) {lean="none: Mathlib không có đa tạp các jet, nên không có các quan hệ dưới dạng các tập jet"}
Một **quan hệ đạo hàm riêng** cấp một cho các ánh xạ từ $M$ đến $N$ là một tập con $\mathcal{R} \subseteq J^1(M, N)$. Một *nghiệm* của $\mathcal{R}$ là một ánh xạ trơn $f$ sao cho $j^1f(x) \in \mathcal{R}$ với mọi $x \in M$.

Một *nghiệm hình thức* của $\mathcal{R}$ là một cặp $F = (f, A)$ gồm một ánh xạ trơn $f \colon M \to N$ và một đồng cấu phân thớ trơn $A \colon TM \to TN$ trên $f$ sao cho $(x, f(x), A_x) \in \mathcal{R}$ với mọi $x \in M$. Ta gọi $f$ là *ánh xạ nền* của $F$. Cặp $F$ là *holonomic* tại $x$ nếu $A_x = df_x$. Một *đồng luân của các nghiệm hình thức* là một họ $(f_t, A_t)$ gồm các nghiệm hình thức phụ thuộc trơn vào $(x, t)$.
:::

Một nghiệm hình thức holonomic tại mọi điểm chính là một nghiệm. Quan hệ là *mở* nếu $\mathcal{R}$ là một tập con mở của $J^1(M, N)$.

Một số quan hệ có tên riêng. Với quan hệ của các phép dìm $\mathcal{R}_{\mathrm{imm}}$, ánh xạ $L$ đơn ánh, và các nghiệm hình thức của nó là các phép dìm hình thức. Với các phép ngập, $L$ là toàn ánh. Với các hàm $f \colon M \to \mathbb{R}$ không có điểm tới hạn, $L \neq 0$. Ba quan hệ này là mở. Nếu $M$ và $N$ có [[riemannian-metric|mêtric Riemann]] thì điều kiện $|L(v)| < |v|$ với mọi $v \neq 0$ cũng là mở, và các nghiệm của nó là các ánh xạ *rút ngắn*. Điều kiện $|L(v)| = |v|$ không mở. Các nghiệm của nó là các ánh xạ bảo toàn độ dài của mỗi đường cong.

::: definition def:hpri-h-principle (Nguyên lý h) {lean="none: Mathlib không có jet và không có phát biểu nào về đồng luân của các nghiệm hình thức"}
Quan hệ $\mathcal{R}$ thỏa mãn **nguyên lý h** nếu mỗi nghiệm hình thức của $\mathcal{R}$ có thể được nối với một nghiệm hình thức holonomic bằng một đồng luân của các nghiệm hình thức.

- Nguyên lý đúng *ở gần ánh xạ nền* nếu với mỗi nghiệm hình thức $(f, A)$ và mỗi hàm liên tục $\delta \colon M \to (0, \infty)$, có thể chọn các ánh xạ nền $f_t$ của một đồng luân như thế với $|f_t(x) - f(x)| < \delta(x)$. Ở đây $N$ là một đa tạp con của một $\mathbb{R}^K$ nào đó và là một tập con đóng.
- Nguyên lý đúng *tương đối với các tập đóng* nếu có thể chọn đồng luân là hằng ở gần một tập đóng $C \subseteq M$, với mỗi nghiệm hình thức holonomic tại mọi điểm của một lân cận của $C$.
- Nguyên lý đúng *có tham số* nếu điều sau đúng với mỗi đa tạp $P$. Cho $F_p$, $p \in P$, là một họ các nghiệm hình thức trơn theo $(p, x)$. Khi đó có các đồng luân $F_{p,t}$, trơn theo $(p, x, t)$, từ $F_{p,0} = F_p$ đến $F_{p,1}$ holonomic. Trong dạng tương đối, $C$ là một tập con đóng của $P \times M$.
:::

Chữ h là viết tắt của từ homotopy, nghĩa là đồng luân. Nguyên lý này đưa một câu hỏi về đạo hàm về một câu hỏi về các ánh xạ liên tục. Với không gian tham số $P = \mathbb{R}$, nó nói khi nào hai nghiệm có thể được nối với nhau qua các nghiệm, như @sec:hpri-immersions sẽ cho thấy.

## Hai quan hệ thỏa mãn nguyên lý h

::: example ex:hpri-line (Các hàm trên đường thẳng với $f' \neq 0$)
Một nghiệm hình thức là một cặp $(f, a)$ gồm các hàm trơn trên $\mathbb{R}$, trong đó $a$ không có không điểm. Đặt $g(x) = f(0) + \int_0^x a(s) \, ds$. Khi đó $g' = a$, nên $(g, a)$ là holonomic. Đồng luân $\bigl( (1 - t) f + t g, \ a \bigr)$ nối $(f, a)$ với cặp đó. Vậy nguyên lý h đúng. Công thức này cũng dùng được khi có tham số. Nhưng nguyên lý không đúng ở gần ánh xạ nền. Lấy $f(x) = x^2$ và $a = 1$. Mỗi nghiệm đều đơn điệu, nên không có nghiệm nào luôn cách $f$ không quá $1$.
:::

::: example ex:hpri-circle-plane (Các phép dìm từ đường tròn vào mặt phẳng)
Một phép dìm hình thức từ $S^1$ vào $\mathbb{C}$ là một cặp $(f, a)$ gồm các hàm trơn $S^1 \to \mathbb{C}$, trong đó $a$ không có không điểm. Gọi $k$ là bậc của vòng $a/|a|$. Lấy một đường cong đóng chính quy $c$ với $\operatorname{tn}(c) = k$ (@ex:hpri-turning). Viết $a = |a| e^{i\alpha}$ và $c' = |c'| e^{iu}$ với các góc cùng tăng thêm $2\pi k$ sau một chu kỳ. Khi đó $(1 - t)\alpha + tu$ cũng tăng thêm $2\pi k$. Vậy
$$ f_t = (1 - t) f + t c, \qquad a_t = |a|^{1 - t} |c'|^t e^{i((1 - t)\alpha + tu)} $$
là một đồng luân của các phép dìm hình thức từ $(f, a)$ đến cặp holonomic $(c, c')$. Nguyên lý h đúng.

Hai phép dìm hình thức $(f_0, a_0)$ và $(f_1, a_1)$ đồng luân với nhau khi và chỉ khi hai bậc bằng nhau, theo cùng công thức đó và @lem:fgrp-degree-homotopy. Vậy @thm:hpri-whitney-graustein nói rằng: hai phép dìm từ đường tròn vào mặt phẳng đồng luân chính quy với nhau khi và chỉ khi các vi phân của chúng đồng luân với nhau như các phép dìm hình thức.
:::

## Một quan hệ không thỏa mãn nguyên lý h

::: example ex:hpri-circle-functions (Các hàm trên đường tròn với $f' \neq 0$)
Cho $M = S^1$ và $N = \mathbb{R}$, với quan hệ $f' \neq 0$. Cặp hàm hằng $(0, 1)$ là một nghiệm hình thức. Nhưng không có nghiệm nào, vì một hàm trơn trên đường tròn có giá trị lớn nhất, và tại điểm đó $f' = 0$. Nguyên lý h không đúng.

Sự khác nhau so với @ex:hpri-circle-plane nằm ở tập các đạo hàm được phép. Trong mặt phẳng, tập đó là $\mathbb{C} \setminus \{0\}$. Một vòng trong tập này có thể có trung bình $0$, và đạo hàm của một hàm trên đường tròn phải có trung bình $0$. Trong ví dụ này, tập đó là $\mathbb{R} \setminus \{0\}$. Một vòng trong tập này luôn ở một phía của $0$, nên trung bình của nó khác $0$. Các mục tiếp theo biến nhận xét này thành một định lý.
:::

::: pitfall pit:hpri-principle (Nguyên lý h không nói rằng có nghiệm)
Nó nói rằng có nghiệm nếu có nghiệm hình thức. Có thể không có nghiệm hình thức nào. Một phép dìm từ $S^2$ vào $\mathbb{R}^2$ cần các đẳng cấu $T_xS^2 \to \mathbb{R}^2$ phụ thuộc trơn vào $x$, và các đẳng cấu như thế sẽ làm cho $TS^2$ tầm thường. Phân thớ này không tầm thường (@thm:vbd-ts2-nontrivial).
:::

## Chỉ cần nghiệm hình thức liên tục

Các đồng luân thường đến từ tôpô, và khi đó chúng chỉ liên tục. Với các quan hệ mở, điều này không gây hại gì.

::: lemma lem:hpri-smoothing (Các nghiệm hình thức trơn) {lean="none: Mathlib không có jet và không có định lý xấp xỉ cho các ánh xạ vào một đa tạp"}
Giả sử $\mathcal{R} \subseteq J^1(M, N)$ là mở.

1. Cho $(f, A)$ là một cặp gồm một ánh xạ liên tục và một đồng cấu phân thớ liên tục, có giá trị trong $\mathcal{R}$. Giả sử cặp này trơn ở gần một tập đóng $C \subseteq M$. Khi đó có thể nối nó với một nghiệm hình thức trơn qua các cặp liên tục có giá trị trong $\mathcal{R}$. Có thể chọn đồng luân này là hằng ở gần $C$, và sao cho $|f_t - f| < \delta$ với một hàm liên tục cho trước $\delta \colon M \to (0, \infty)$.
2. Nếu có thể nối hai nghiệm hình thức bằng một đồng luân liên tục có giá trị trong $\mathcal{R}$ thì có thể nối chúng bằng một đồng luân của các nghiệm hình thức như trong @def:hpri-relation.
:::

::: proof
*Kế hoạch.* Ta viết $A$ như một ma trận, để $(f, A)$ trở thành một ánh xạ vào một đa tạp. Ta xấp xỉ ánh xạ này và chiếu kết quả trở lại thành các ánh xạ giữa các không gian tiếp xúc.

1. Theo @thm:msrd-whitney, ta có thể lấy $M \subseteq \mathbb{R}^k$ và $N \subseteq \mathbb{R}^K$ là các đa tạp con và là các tập con đóng. Gọi $\pi_x$ là phép chiếu trực giao $\mathbb{R}^k \to T_xM$, và $\kappa_y$ là phép chiếu trực giao từ $\mathbb{R}^K$ lên $T_yN$. Chúng phụ thuộc trơn vào $x$ và $y$. Gọi $E$ là không gian các ánh xạ tuyến tính $\mathbb{R}^k \to \mathbb{R}^K$. Cặp $(f, A)$ cho ánh xạ liên tục
$$ \Psi \colon M \to N \times E, \qquad \Psi(x) = (f(x), A_x \circ \pi_x) , $$
trơn ở gần $C$. Với $(x, y, B) \in M \times N \times E$, đặt $r(x, y, B) = \bigl( x, y, \kappa_y \circ B|_{T_xM} \bigr) \in J^1(M, N)$. Ánh xạ $r$ trơn, và $r(x, \Psi(x)) = (x, f(x), A_x)$. Vậy đồ thị của $\Psi$ nằm trong tập mở $r^{-1}(\mathcal{R})$. Mỗi điểm của $M$ có một lân cận $V_i$ và một số $c_i > 0$ sao cho $(x, z) \in r^{-1}(\mathcal{R})$ nếu $x \in V_i$ và $|z - \Psi(x)| < c_i$. Ta cũng có thể lấy $c_i \leq \delta$ trên $V_i$. Theo @lem:trnv-small-function, có một hàm liên tục $\eta \colon M \to (0, \infty)$ với $\eta \leq \delta$ sao cho $(x, z) \in r^{-1}(\mathcal{R})$ với mọi $z \in N \times E$ có $|z - \Psi(x)| < \eta(x)$. Bây giờ áp dụng @thm:trnv-whitney-approximation cho $\Psi$, với hàm $\eta$ và tập đóng $C$. Định lý này cho một đồng luân $\Psi_t$ từ $\Psi$ đến một ánh xạ trơn, là hằng ở gần $C$. Các jet $r(x, \Psi_t(x))$ nằm trong $\mathcal{R}$, và chúng là đồng luân mà ta muốn có.

2. Cho $(f_t, A_t)$ là đồng luân liên tục. Như trong @cor:trnv-smooth-homotopy, ta làm cho nó là hằng khi $t \leq 1/3$ và khi $t \geq 2/3$, và mở rộng nó ra mọi $t \in \mathbb{R}$. Xét đa tạp $M \times \mathbb{R}$ và quan hệ $\mathcal{R}'$ gồm mọi $((x, t), y, L)$ với $(x, y, L|_{T_xM}) \in \mathcal{R}$. Quan hệ này mở. Các ánh xạ $f_t(x)$, cùng với $A_t$ trên $T_xM$ và $0$ trên hướng của $t$, có giá trị trong $\mathcal{R}'$. Chúng trơn ở gần tập đóng gồm các điểm có $t \leq 0$ hoặc $t \geq 1$. Phần 1 cho một cặp trơn có giá trị trong $\mathcal{R}'$ và có cùng hai đầu. Các hạn chế của cặp này lên $T_xM$ là đồng luân mà ta muốn có.
:::

::: check chk:hpri-relations
1. Hãy viết quan hệ $\partial f / \partial x_1 > 0$ với $f \colon \mathbb{R}^2 \to \mathbb{R}$ như một tập các jet. Nó có mở không? Nguyên lý h có đúng không?
2. Hãy cho một nghiệm hình thức của quan hệ của các phép ngập $S^2 \to \mathbb{R}$, hoặc giải thích tại sao không có nghiệm hình thức nào.
3. Bước nào trong phần 1 của @lem:hpri-smoothing không còn đúng với quan hệ $|L(v)| = |v|$?
:::
