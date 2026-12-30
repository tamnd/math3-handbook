---
title: "Ví dụ và tính bền vững"
source: content/G27-dimension-and-continua/09-absolute-retracts/05-anrs-examples.md
source_hash: "319e850c"
translator: agent
reviewed_by: ""
---

Định lý của @sec:anrs-ar-ae cho phép ta kiểm tra hai lớp bằng các phép mở rộng. Điều này cho các quy tắc dựng ANR mới từ các ANR cũ, và cho các ví dụ chính.

::: proposition prop:anrs-permanence (Tính bền vững) {lean="none: Mathlib has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
1. Cho $Y$ là một ANR, cho $O \subseteq Y$ là một tập mở và cho $R \subseteq O$ là một co rút của $O$. Khi đó $R$ là một ANR. Nói riêng, mỗi tập mở của một ANR là một ANR.
2. Một co rút của một AR là một AR.
3. Nếu $Y_1$ và $Y_2$ là các ANR thì $Y_1 \times Y_2$ là một ANR. Nếu $Y_1$ và $Y_2$ là các AR thì $Y_1 \times Y_2$ là một AR.
:::

::: proof
Trong mỗi phần, ta dùng @thm:anrs-ar-ae. Cho $A \subseteq X$ là một tập đóng.

*Phần 1.* Cho $\rho \colon O \to R$ là một phép co rút và $f \colon A \to R$ là một ánh xạ. Khi đó $f$ mở rộng thành $F \colon U \to Y$ trên một tập mở $U \supseteq A$. Tập $U' = F^{-1}(O)$ mở trong $X$ và chứa $A$, và $\rho \circ F$ mở rộng $f$ lên $U'$. Với một tập mở $O$, lấy $R = O$ và lấy $\rho$ là ánh xạ đồng nhất.

*Phần 2.* Lấy $O = Y$ trong phần 1. Bây giờ $U = X$, nên $U' = X$.

*Phần 3.* Tích của hai không gian khả mêtric là khả mêtric, với mêtric là giá trị lớn nhất của hai mêtric. Một ánh xạ $f \colon A \to Y_1 \times Y_2$ có các tọa độ $f_1$, $f_2$. Mở rộng $f_i$ thành $F_i$ trên một tập mở $U_i \supseteq A$. Khi đó $(F_1, F_2)$ mở rộng $f$ lên $U_1 \cap U_2$. Với các AR, lấy $U_1 = U_2 = X$.
:::

Một đa diện hữu hạn là một không gian đồng phôi với $|K|$ cho một phức đơn hình hữu hạn $K$ (@def:shom-simplicial-complex) trên một tập hữu hạn $S$. Ở đây $|K|$ là tập các điểm $t \in [0, 1]^S$ với $\sum_s t_s = 1$ có tập mang $\{ s : t_s > 0 \}$ là một đơn hình của $K$, với tôpô của $\mathbb{R}^S$. Với $K$ hữu hạn, đây là tôpô của @def:pcpt-space. Khối lập phương Hilbert là $Q = [0, 1]^{\mathbb{N}}$ với tôpô tích. Nó compact (@thm:tych-tychonoff) và khả mêtric (@cor:metz-separable).

::: theorem thm:anrs-polyhedra (Các ví dụ chính) {lean="none: Mathlib has no absolute retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
1. Mỗi tập lồi khác rỗng của một không gian định chuẩn là một AR.
2. Khối lập phương Hilbert $Q$ là một AR.
3. Mỗi đa diện hữu hạn là một ANR.
4. Nếu $Z$ là một ANR compact khác rỗng thì nón $CZ$ (@prop:htpy-cone-contractible) là một AR.
:::

::: proof
*Phần 1.* @sec:anrs-dugundji chỉ ra rằng một tập như vậy là một AE, và @thm:anrs-ar-ae cho thấy nó là một AR.

*Phần 2.* Cho $f \colon A \to Q$ là một ánh xạ với các tọa độ $f_n \colon A \to [0, 1]$, $n \in \mathbb{N}$. Theo định lý Tietze (@thm:ury-tietze, sau phép đổi biến $u \mapsto 2u - 1$), mỗi $f_n$ mở rộng thành $F_n \colon X \to [0, 1]$. Một ánh xạ vào một tích liên tục khi các tọa độ của nó liên tục, nên $F = (F_n)$ mở rộng $f$. Vậy $Q$ là một AE, do đó là một AR.

*Phần 3.* Cho $K$ là một phức hữu hạn trên $S$. Nếu $S = \emptyset$ thì $|K| = \emptyset$ là một ANR. Trái lại, cho $\Delta$ là phức gồm mọi tập con khác rỗng của $S$. Khi đó $|\Delta|$ lồi trong $\mathbb{R}^S$, nên nó là một AR theo phần 1. Theo @prop:anrs-permanence, chỉ cần có một phép co rút của một tập mở của $|\Delta|$ lên $|K|$.

Liệt kê các đơn hình của $\Delta$ không thuộc $K$ là $\tau_1, \dots, \tau_m$, theo thứ tự chiều giảm dần. Mỗi tập một điểm đều thuộc $K$, nên mỗi $\tau_k$ có chiều $n_k \ge 1$. Cho $P_k$ là tập các điểm của $|\Delta|$ có tập mang không trùng với tập nào trong các tập $\tau_1, \dots, \tau_k$. Vậy $P_0 = |\Delta|$ và $P_m = |K|$.

Một tập chứa $\tau_k$ thì không thuộc $K$, vì $K$ chứa các mặt của các đơn hình của nó. Vậy tập đó là $\tau_k$ hoặc đứng trước $\tau_k$ trong danh sách. Do đó mỗi $P_k$ là $|L_k|$ với một phức $L_k$, và nó đóng trong $|\Delta|$. Đơn hình đóng $\sigma_k$ gồm các điểm có tập mang nằm trong $\tau_k$ thì nằm trong $P_{k - 1}$, và $\sigma_k \cap P_k$ là biên $\partial \sigma_k$ của nó, tức là tập các điểm có một $t_s = 0$ nào đó với $s \in \tau_k$.

Cho $b_k$ là trọng tâm của $\sigma_k$, có cả $n_k + 1$ tọa độ đều bằng $1 / (n_k + 1)$. Với $t \in \sigma_k \setminus \{ b_k \}$, cho $\mu(t) = \min_{s \in \tau_k} t_s$. Khi đó $\mu(t) < 1 / (n_k + 1)$, và ta đặt
$$ p_k(t)_s = \frac{t_s - \mu(t)}{1 - (n_k + 1) \mu(t)} \qquad (s \in \tau_k) . $$
Các tọa độ của $p_k(t)$ đều lớn hơn hoặc bằng $0$, có tổng bằng $1$, và một trong số chúng bằng $0$. Vậy $p_k$ ánh xạ liên tục $\sigma_k \setminus \{ b_k \}$ vào $\partial \sigma_k$, và $p_k(t) = t$ trên $\partial \sigma_k$, nơi $\mu(t) = 0$. Cho $r_k \colon P_{k - 1} \setminus \{ b_k \} \to P_k$ là $p_k$ trên $\sigma_k \setminus \{ b_k \}$ và là ánh xạ đồng nhất trên $P_k$. Hai mảnh đóng gặp nhau tại $\partial \sigma_k$, nơi hai ánh xạ trùng nhau, nên $r_k$ liên tục (@thm:tmap-pasting).

Đặt $V_m = |K|$ và $V_{k - 1} = r_k^{-1}(V_k)$. Bằng quy nạp, $V_k$ mở trong $P_k$ và chứa $|K|$. Vậy $V_{k - 1}$ mở trong $P_{k - 1} \setminus \{ b_k \}$, mà tập này lại mở trong $P_{k - 1}$. Khi đó $V_0$ mở trong $|\Delta|$, và $r_m \circ \dots \circ r_1$ là một phép co rút của $V_0$ lên $|K|$.

*Phần 4.* Cho $j \colon Z \to \ell^\infty(Z)$ là phép nhúng của @thm:anrs-ar-ae, cho $E = \ell^\infty(Z) \times \mathbb{R}$ với chuẩn $\max(\lVert u \rVert, |s|)$, và cho $c(z, t) = ((1 - t) \, j(z), t)$ với $(z, t) \in Z \times I$. Ánh xạ $c$ liên tục, và $c(z, t) = c(z', t')$ khi và chỉ khi $(z, t) = (z', t')$ hoặc $t = t' = 1$. Vậy $c$ cho một song ánh liên tục từ $CZ$ lên $K' = c(Z \times I)$. Không gian $CZ$ compact và $K'$ là Hausdorff, nên đây là một phép đồng phôi (@thm:tcpt-homeomorphism). Ta chỉ ra rằng $K'$ là một AE. Cho $o = (0, 1)$ là đỉnh nón và $D = \max(1, \sup_z \lVert j(z) \rVert)$, một số hữu hạn vì $Z$ compact.

Cho $f \colon A \to K'$ là một ánh xạ. Tọa độ thứ hai $\tau \colon A \to I$ của nó liên tục, và $B = \tau^{-1}(1) = f^{-1}(o)$ đóng trong $X$. Trên $A \setminus B$, công thức $f(a) = ((1 - \tau(a)) \, j(g(a)), \tau(a))$ xác định một ánh xạ $g \colon A \setminus B \to Z$, vì $j^{-1}$ liên tục trên $j(Z)$. Tập $A \setminus B$ đóng trong tập mở $X \setminus B$. Vì $Z$ là một ANE, $g$ mở rộng thành $G \colon V \to Z$ trên một tập mở $V \subseteq X \setminus B$ với $A \setminus B \subseteq V$.

Cho $\tau'$ là $\tau$ trên $A$ và là $1$ trên $X \setminus V$. Hai tập đóng này gặp nhau tại $A \setminus V \subseteq B$, nơi $\tau = 1$. Vậy $\tau'$ liên tục, và định lý Tietze mở rộng nó thành $T \colon X \to I$. Đặt $F(x) = ((1 - T(x)) \, j(G(x)), T(x))$ với $x \in V$ và $F(x) = o$ với $x \notin V$. Khi đó $F = f$ trên $A$, vì $T = 1$ trên $B$. Ánh xạ $F$ liên tục trên tập mở $V$. Với mỗi $y$ ta có $\lVert F(y) - o \rVert \le (1 - T(y)) D$. Vậy tại một điểm $x \notin V$, nơi $T(x) = 1$, ánh xạ $F$ cũng liên tục.
:::

Phần 4 cần tính compact hai lần, cho phép đồng phôi và cho $D$. Nó cũng cần $Z$ là một ANR: nón trên tập Cantor không phải là một ANR (@exr:anrs-cantor-cone). Nón trên $S^n$ là quả cầu $D^{n + 1}$, mà theo phần 1 cũng là một AR.

::: proposition prop:anrs-locally-contractible (Các ANR co rút được địa phương) {lean="none: Mathlib defines LocallyContractibleSpace but has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
Cho $Y$ là một ANR, cho $y \in Y$ và cho $U$ là một lân cận của $y$. Khi đó $y$ có một lân cận $V \subseteq U$ sao cho phép bao hàm $V \to U$ đồng luân với một ánh xạ hằng.
:::

Một không gian có tính chất của mệnh đề tại mỗi điểm là một **không gian co rút được địa phương**.

::: proof
Theo @thm:anrs-ar-ae, ta có thể lấy $Y \subseteq W \subseteq C$, trong đó $C$ là một tập lồi của một không gian định chuẩn, $W$ mở trong $C$ và $r \colon W \to Y$ là một phép co rút. Tập $r^{-1}(\operatorname{int} U)$ mở trong $C$ và chứa $y$. Vậy nó chứa quả cầu $B_C(y, \varepsilon)$ của $C$ với một $\varepsilon > 0$ nào đó. Quả cầu này lồi. Cho $V = B_C(y, \varepsilon) \cap Y$ và $H(v, s) = r((1 - s) v + s y)$ với $v \in V$ và $s \in I$. Khi đó $H$ là một đồng luân trong $U$ từ phép bao hàm của $V$ tới ánh xạ hằng $y$.
:::

Sau đây là các ví dụ mẫu của mục này.

1. Đường tròn $S^1$ là một ANR. Ánh xạ $x \mapsto x / |x|$ là một phép co rút của tập mở $\mathbb{R}^2 \setminus \{ 0 \}$ của AR $\mathbb{R}^2$ lên $S^1$ (@prop:anrs-permanence). Đường tròn không phải là một AR, vì bản sao đóng $S^1 \subseteq D^2$ không phải là một co rút của $D^2$ (@cor:fgrp-no-retraction). Tương tự, mỗi mặt cầu $S^n$ là một ANR.
2. Không gian cái lược của @prop:htpy-comb-no-retraction là hợp của $[0, 1] \times \{ 0 \}$ và các răng $\{ x \} \times [0, 1]$ với $x = 0$ và $x = 1/n$, $n \ge 1$ (@fig:anrs-comb). Nó co rút được. Nó không phải là một ANR, vì nó không co rút được địa phương tại $c = (0, 1)$. Cho $U$ là tập các điểm của không gian cái lược có tọa độ thứ hai lớn hơn $\tfrac12$, và cho $V \subseteq U$ là một lân cận của $c$. Khi đó $V$ chứa một điểm $x_n = (1/n, 1)$ nào đó. Một đồng luân trong $U$ từ phép bao hàm của $V$ tới một ánh xạ hằng $q$ cho các đường đi trong $U$ từ $x_n$ tới $q$ và từ $c$ tới $q$. Nhưng chứng minh của @prop:htpy-comb-no-retraction chỉ ra rằng không có đường đi nào trong $U$ nối $x_n$ với $c$.

::: figure fig:anrs-comb {fig=g27-anrs-comb width=0.75}
Không gian cái lược với các răng tại $x = 0$ và $x = 1/n$ với $n = 1, \dots, 12$. Dải $U$ gồm các điểm có $y > 1/2$ được tô bóng. Mỗi lân cận nhỏ $V$ của $(0, 1)$ (đường tròn) giao các phần trên của răng, và mỗi phần này vừa mở vừa đóng trong $U$.
:::

Hai định lý mà ta không chứng minh làm danh sách dài thêm. Borsuk chứng minh, cho các không gian mêtric compact, rằng hợp của hai ANR đóng là một ANR khi giao của chúng là một ANR, như Hanner nhắc lại [@hanner1951, proof of Theorem 3.3]. Hanner chứng minh, cho các không gian mêtric khả li, rằng một không gian là một ANR khi mỗi điểm của nó có một lân cận là một ANR [@hanner1951, Theorem 3.2]. Trong định nghĩa, Hanner làm việc với các không gian $X$ khả li. Với $Y$ khả li, tập $\operatorname{conv} j(Y)$ khả li, nên chứng minh của @thm:anrs-ar-ae chỉ ra rằng các ANR của ông là các ANR của ta. Nếu chấp nhận định lý Hanner thì mỗi đa tạp khả mêtric khả li, và nói riêng mỗi đa tạp compact, là một ANR, vì $\mathbb{R}^n$ là một AR. Ở đây ta không chứng minh điều này.

::: check chk:anrs-examples
1. Hình vành khăn mở $\{ x \in \mathbb{R}^2 : 1 < |x| < 2 \}$ có phải là một ANR không? Nó có phải là một AR không?
2. Vì sao phần 3 của chứng minh liệt kê các đơn hình $\tau_k$ theo thứ tự chiều giảm dần?
3. Mặt xuyến $S^1 \times S^1$ có phải là một ANR không?
:::
