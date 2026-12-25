---
title: "Theo đuổi cơ sở"
source: content/C6-signal-processing/09-sparse-representations/08-sprs-basis-pursuit.md
source_hash: "cfb1fb7d"
translator: agent
reviewed_by: ""
---

Số $\lVert x \rVert_0$ không lồi theo $x$. Chuẩn 1 thì lồi, và nó cũng ưu tiên các vectơ thưa. @fig:sprs-balls cho thấy lý do: ta phóng to quả cầu của một chuẩn cho đến khi nó chạm đường thẳng gồm các nghiệm của một phương trình. Quả cầu của chuẩn 1 có các đỉnh nằm trên các trục, và nó thường chạm bằng một đỉnh.

::: figure fig:sprs-balls {fig=c6-sprs-balls width=0.95}
Các quả cầu nhỏ nhất của chuẩn 1, chuẩn Euclid và chuẩn max chạm đường thẳng $x_1 + 2x_2 = 2$. Chúng chạm nó tại $(0, 1)$, $(0.4, 0.8)$ và $(\frac23, \frac23)$. Chỉ điểm thứ nhất có một thành phần $0$.
:::

::: definition def:sprs-basis-pursuit (Theo đuổi cơ sở)
Cho $A$ là một từ điển và $y \in \mathbb{K}^m$. **Theo đuổi cơ sở** là bài toán
$$ \text{cực tiểu hóa } \lVert x \rVert_1 \quad \text{với ràng buộc} \quad Ax = y . $$ {#eq:sprs-basis-pursuit}
:::

::: lean def:sprs-basis-pursuit
:::

Nó có nghiệm với mọi $y$: có một biểu diễn $z$ nào đó, và có thể giới hạn việc tìm vào tập compact các $x$ với $Ax = y$ và $\lVert x \rVert_1 \le \lVert z \rVert_1$. Với $\mathbb{K} = \mathbb{R}$, nó là một quy hoạch tuyến tính. Viết $x = u - v$ với $u, v \ge 0$ và giải
$$ \text{cực tiểu hóa } \sum_j (u_j + v_j) \quad \text{với ràng buộc} \quad Au - Av = y , \ \ u, v \ge 0 . $$ {#eq:sprs-lp}
Trong một nghiệm, $u_j$ và $v_j$ không cùng dương, vì nếu không ta có thể trừ số nhỏ hơn khỏi cả hai. Vậy $\sum_j (u_j + v_j) = \lVert x \rVert_1$ (@exr:sprs-lp). Phương pháp đơn hình kết thúc tại một điểm cực biên, và ở đó các cột ứng với các thành phần dương độc lập tuyến tính (@prop:lpsx-bfs-extreme). Vậy nó trả về một nghiệm $x$ có nhiều nhất $m$ thành phần khác không.

## Một chứng chỉ

Làm sao chứng minh rằng một $x$ cho trước là nghiệm của theo đuổi cơ sở? Một vectơ $\nu \in \mathbb{R}^m$ là đủ. Với $x$ thực, cho $\operatorname{sign}(x_S)$ là vectơ gồm dấu của các thành phần có chỉ số trong $S$.

::: proposition prop:sprs-dual-certificate (Chứng chỉ đối ngẫu) {lean="none: the dual certificate needs the optimality conditions of basis pursuit as a linear program with the subgradient of the 1-norm, which Mathlib does not have"}
Cho $\mathbb{K} = \mathbb{R}$, $y = Ax$ và $S = \operatorname{supp} x$. Giả sử các cột của $A_S$ độc lập tuyến tính, và có một vectơ $\nu \in \mathbb{R}^m$ với
$$ A_S^{\mathsf T} \nu = \operatorname{sign}(x_S) \quad \text{và} \quad |\langle a_j, \nu \rangle| < 1 \ \text{ với } j \notin S . $$ {#eq:sprs-certificate}
Khi đó $x$ là nghiệm duy nhất của theo đuổi cơ sở đối với $y$.
:::

Một vectơ như vậy là một **chứng chỉ đối ngẫu** cho $x$. Kế hoạch của chứng minh rất ngắn. Mọi $z$ với $Az = y$ thỏa mãn $\langle \nu, y \rangle = \sum_j z_j \langle a_j, \nu \rangle \le \lVert z \rVert_1$, và với $z = x$ hai vế bằng nhau. @exr:sprs-certificate hỏi các chi tiết và tính duy nhất. Với $\le$ thay cho $<$, $x$ vẫn là một nghiệm, nhưng có thể không phải là nghiệm duy nhất.

::: example ex:sprs-certificate (Hai vectơ có cùng giá)
Cho các cột của $A$ là $a_1 = (1, 0)$, $a_2 = (0, 1)$ và $a_3 = \frac15 (3, 4)$.

Trước hết cho $x = (1, 0, 1)$. Ta cần $\langle a_1, \nu \rangle = 1$ và $\langle a_3, \nu \rangle = 1$. Vậy $\nu_1 = 1$ và $\frac35 + \frac45 \nu_2 = 1$, và ta được $\nu = (1, \frac12)$. Khi đó $\langle a_2, \nu \rangle = \frac12 < 1$. Vậy $\nu$ là một chứng chỉ đối ngẫu, và $x$ là nghiệm duy nhất của theo đuổi cơ sở đối với $y = Ax = (\frac85, \frac45)$.

Bây giờ cho $x = (-1, 0, 1)$. Ta cần $\nu_1 = -1$ và $-\frac35 + \frac45 \nu_2 = 1$, nên $\nu = (-1, 2)$, và $\langle a_2, \nu \rangle = 2$ quá lớn. Thực ra $y = Ax = (-\frac25, \frac45)$ có biểu diễn $(-\frac25, \frac45, 0)$ với chuẩn 1 là $\frac65$, còn $\lVert x \rVert_1 = 2$. Theo đuổi cơ sở không tìm ra $x$ này.
:::

Vậy các dấu cũng quan trọng, không chỉ có giá.

## Khôi phục nhờ độ kết hợp

::: theorem thm:sprs-basis-pursuit (Khôi phục chính xác bằng theo đuổi cơ sở) {lean="none: the exact recovery by basis pursuit with the coherence needs the null space property from the bound on null vectors, which the Lean files state only in part"}
Cho $A$ là một từ điển trên $\mathbb{R}$ hoặc $\mathbb{C}$ có độ kết hợp $\mu > 0$, và cho $k = \lVert x \rVert_0 < \frac12 \big( 1 + \frac1\mu \big)$. Khi đó $x$ là nghiệm duy nhất của theo đuổi cơ sở đối với $y = Ax$. Nó cũng là biểu diễn thưa nhất duy nhất của $y$.
:::

::: proof
Cho $Az = Ax$ với $z \ne x$, và cho $h = z - x$. Khi đó $Ah = 0$ và $h \ne 0$. Cho $S = \operatorname{supp} x$. Với $j \in S$ ta có $|x_j + h_j| \ge |x_j| - |h_j|$, và với $j \notin S$ ta có $|x_j + h_j| = |h_j|$. Vậy
$$ \lVert z \rVert_1 \ge \lVert x \rVert_1 - \sum_{j \in S} |h_j| + \sum_{j \notin S} |h_j| = \lVert x \rVert_1 + \lVert h \rVert_1 - 2 \sum_{j \in S} |h_j| . $$ {#eq:sprs-bp-step}
Theo @lem:sprs-null-vector, $\sum_{j \in S} |h_j| \le \frac{k\mu}{1 + \mu} \lVert h \rVert_1$. Điều kiện cho $k$ nói rằng $k\mu < \frac12 (1 + \mu)$. Vậy tổng này nhỏ hơn $\frac12 \lVert h \rVert_1$, và $\lVert z \rVert_1 > \lVert x \rVert_1$. Khẳng định cuối là @thm:sprs-uniqueness.
:::

Chứng minh chỉ cần một điều: mỗi $h$ khác không trong không gian null có ít hơn một nửa chuẩn 1 của nó trên $S$. Chương 10 biến điều này thành một định nghĩa và kiểm tra nó cho các ma trận ngẫu nhiên.

Vậy dưới cùng một điều kiện, phương pháp tham lam, theo đuổi cơ sở và phép tìm vét cạn cho cùng một kết quả. @fig:sprs-recovery cho thấy một thí nghiệm với $128$ xung và côsin trong $\mathbb{R}^{64}$. Với mỗi $k$ chúng tôi tạo $50$ vectơ ngẫu nhiên có $k$ thành phần khác không, với dấu ngẫu nhiên và độ lớn từ $1$ đến $2$, và đưa $y = Ax$ cho cả hai phương pháp.

::: figure fig:sprs-recovery {fig=c6-sprs-recovery width=0.72}
Tỉ lệ các vectơ mà mỗi phương pháp tìm được trong số $50$ vectơ ngẫu nhiên, theo số $k$ các thành phần khác không, với $64$ xung và $64$ côsin. Đường đứt nét đánh dấu $k = 3$, giới hạn của hai định lý.
:::

Cả hai phương pháp tìm được mọi vectơ với $k \le 9$, gấp ba lần giới hạn của các định lý. Với $k = 20$, phương pháp tham lam tìm được $23$ trong số $50$ vectơ, còn theo đuổi cơ sở vẫn tìm được tất cả. Với $k = 25$, các số này là $0$ và $26$. Thứ tự này không phải là một quy luật. Với các thành phần có độ lớn $1, \frac45, (\frac45)^2, \dots$ và $k = 25$, phương pháp tham lam tìm được cả $50$ vectơ, còn theo đuổi cơ sở tìm được $31$ (@exr:sprs-compute).

Nếu $y$ có nhiễu, ràng buộc $Ax = y$ quá chặt. Khi thay ràng buộc bằng một số hạng phạt, bài toán trở thành [[lasso]] (@def:prox-lasso). @sec:cpsr-stable cho cận của sai số với dạng có ràng buộc $\lVert Az - y \rVert \le \varepsilon$, và chỉ ra hai dạng liên hệ với nhau thế nào.

::: check chk:sprs-basis-pursuit
1. Theo đuổi cơ sở trả về gì nếu các cột của $A$ là một cơ sở trực chuẩn?
2. Cho $\nu$ thỏa mãn @eq:sprs-certificate đối với $x$. Nó còn là chứng chỉ cho những vectơ nào khác?
3. Cho $\mathbb{K} = \mathbb{R}$, và cho $x$ là nghiệm duy nhất của theo đuổi cơ sở đối với $y = Ax$. Chứng tỏ rằng các cột của $A_S$ với $S = \operatorname{supp} x$ độc lập tuyến tính.
:::
