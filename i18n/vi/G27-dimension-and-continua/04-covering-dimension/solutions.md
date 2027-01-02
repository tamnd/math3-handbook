---
title: "Lời giải"
source: content/G27-dimension-and-continua/04-covering-dimension/solutions.md
source_hash: "66a61692"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:covd-opening
1. Các điểm nằm trên một cạnh chung của hai viên gạch, trừ các góc nằm bên trong bức tường, và các góc trên mép ngoài của bức tường nơi hai viên gạch gặp nhau. Một góc của một viên gạch nằm bên trong bức tường thì nằm trong ba viên gạch.
2. Một hoặc hai. Điểm $x$ nằm trong $[k/N, (k+1)/N]$ khi và chỉ khi $Nx - 1 \le k \le Nx$. Với $x = k/N$ và $0 < k < N$ có hai số $k$ như vậy, và với các điểm khác có một số.
3. Có. Tại đường thẳng giữa hai hàng, các góc của hàng dưới nằm tại $x \in \mathbb{Z} + a$ và các góc của hàng trên nằm tại $x \in \mathbb{Z} + a \pm \tfrac14$. Vậy không có góc nào của hàng này trùng với một góc của hàng kia. Khi đó một điểm trên đường thẳng đó nằm trong không quá ba hình vuông.
:::

::: answer chk:covd-definition
1. Điểm $1$ nằm trong $[0, 1]$ và $[1, 2]$, điểm $2$ nằm trong $[1, 2]$ và $[2, 3]$, và không có điểm nào nằm trong cả ba tập. Vậy cấp là $1$. Trong họ thứ hai, mỗi điểm của $[0, 1]$ nằm trong các phần tử có cả ba chỉ số, nên cấp là $2$.
2. Một phủ mịn hơn có cấp không quá $-1$ không có điểm nào trong bất kỳ phần tử nào. Nó là một phủ, nên $X$ không có điểm nào.
3. Phủ $\{ I \}$ là phủ mịn hơn có cấp $0$ của chính nó. Nó không chứng minh được gì. Ta cần một phủ không có phần tử nào bằng $I$.
:::

::: answer chk:covd-sums
1. Tập $K_i$ phải đóng, để phần 5 của @lem:covd-shrink-order áp dụng được. Giao của một dãy giảm các tập mở nói chung không mở và cũng không đóng. Giao của các tập đóng thì đóng.
2. Trong khẳng định. Một lân cận $O$ của $x$ chỉ gặp hữu hạn tập $F_\gamma$, nên có một $\gamma$ lớn nhất như vậy nằm dưới $\alpha_0$. Gần $x$, giao $U'_s$ trùng với tập mở $U_{\alpha_1, s}$. Nếu không có điều này, một giao qua vô hạn bước không nhất thiết mở, và điểm $x$ có thể rơi ra khỏi mọi tập.
3. Lấy $F_0 = \{ 0 \}$ và $F_m = \{ 1/m \}$. Mỗi tập là một điểm đóng, có chiều $0$. Họ này không hữu hạn địa phương, vì mỗi lân cận của $0$ chứa mọi $1/m$ với $m$ đủ lớn. Định lý tổng đếm được vẫn cho $\dim X = 0$.
:::

::: answer chk:covd-beta
1. Phần bù của chúng là $\overline{X \setminus U}$ và $\overline{X \setminus V}$. Theo công thức về giao, $\overline{X \setminus U} \cap \overline{X \setminus V} = \overline{(X \setminus U) \cap (X \setminus V)} = \overline{\varnothing} = \varnothing$. Vậy hai tập mở phủ $\beta X$.
2. Có, $E = X \cap [0, \tfrac12]$ đóng trong $X$. Không. Bao đóng của $E$ trong $\beta X$ là một tập đóng trong một không gian compact, nên nó compact. Tập $E$ không compact: các tập mở $(1/m, \tfrac12]$ của $E$ với $m \ge 3$ phủ nó, và không có hữu hạn tập nào trong số đó phủ nó. Vậy bao đóng chứa các điểm của $\beta X \setminus X$.
:::

::: answer chk:covd-partitions
1. Điểm $\{ \tfrac12 \}$, điểm $\{ \tfrac13 \}$, và đoạn $[\tfrac13, \tfrac23]$, có phần bù là hợp của hai tập mở rời nhau $[0, \tfrac13) \ni 0$ và $(\tfrac23, 1] \ni 1$. Tập rỗng không phải là một vách ngăn, vì $[0, 1]$ liên thông.
2. Cho $y \in S^n$ và $z = y - c$. Với mỗi $i$, $y_i \le 1$ cho $z_i/(1 - c_i) \le 1$, và $y_i \ge -1$ cho $-z_i/(1 + c_i) \le 1$. Tại một chỉ số có $y_i = \pm 1$, một trong hai số này bằng $1$. Vậy $\mu_c(z) = 1$ và $\rho_c(y) = c + z = y$.
3. Ánh xạ $g$ chỉ xấp xỉ $G$, nên nói chung $g \ne f$ trên $A$, và $\rho_c \circ g$ không nhất thiết mở rộng $f$. Hàm $\lambda$ đưa $h$ trở về $G = f$ trên $A$, và ở những nơi khác nó giữ $h$ xa $c$.
:::

::: answer chk:covd-dowker
1. Một điểm $x \in (k, k + 1)$ nằm trong $U_k$ và $U_{k+1}$ và không nằm trong bao đóng $[s - 1, s + 1]$ nào khác, nên nó chỉ nằm trong $F_{\{ k, k+1 \}}$. Số nguyên $k$ chỉ nằm trong $U_k$, và nằm trong các bao đóng của $U_{k-1}$, $U_k$, $U_{k+1}$. Vậy các tập khác rỗng là $F_{\{ k, k+1 \}} = [k, k + 1]$, $F_{\{ k \}} = \{ k \}$ và $F_{\{ k - 1, k, k + 1 \}} = \{ k \}$, với $k \in \mathbb{Z}$.
2. Một lân cận chỉ gặp các $W_t$ với $t$ trong một tập hữu hạn $T_0$ thì chỉ gặp các $W'_s$ với $s \in s(T_0)$. Phủ $(U_s)$ là tùy ý, chẳng hạn gồm mọi khoảng mở của $\mathbb{R}$, và chỉ phủ mịn hơn là hữu hạn địa phương.
3. Điều 2 chỉ cần mỗi điểm nằm trong hữu hạn tập $U_s$. Điều 4 cần tính hữu hạn địa phương, và @lem:covd-locfin-shrink cần phủ đóng $(F_T)$ hữu hạn địa phương.
:::

::: answer chk:covd-epsilon-maps
1. Thớ duy nhất của nó là $[0, 1]$, có đường kính $1$. Vậy nó là một ε-ánh xạ khi và chỉ khi $\varepsilon > 1$.
2. Hai điểm của cùng một hình cầu bán kính $\varepsilon/3$ có khoảng cách nhỏ hơn $2\varepsilon/3$, nên một thớ có đường kính không quá $2\varepsilon/3 < \varepsilon$. Với bán kính $\varepsilon$, ta chỉ được đường kính không quá $2 \varepsilon$.
3. Với các khoảng $J_1 = [0, \tfrac12)$, $J_2 = (\tfrac13, \tfrac56)$, $J_3 = (\tfrac23, 1]$, điểm $(\tfrac25, \tfrac25)$ nằm trong $J_a \times J_b$ với $a, b \in \{ 1, 2 \}$, tức là trong bốn hộp.
:::

::: answer chk:covd-examples
1. Tập $\mathbb{R}$ với tôpô rời rạc, hoặc đường thẳng Sorgenfrey, có chiều $0$. Đường thẳng $\mathbb{R}$ với tôpô thông thường có chiều $1$.
2. Định lý cần các tập đóng. Cả $\mathbb{Q}$ lẫn $\mathbb{R} \setminus \mathbb{Q}$ đều không đóng trong $\mathbb{R}$, và $\mathbb{R} \setminus \mathbb{Q}$ không phải là một hợp đếm được của các tập đóng của $\mathbb{R}$ (Mục 4.3).
:::

::: answer chk:covd-next
1. Các tập $(x - r, x + r) \cap [0, 1]$ với $r > 0$. Biên của một tập như vậy trong $[0, 1]$ là $\{ x - r, x + r \} \cap [0, 1]$, gồm không quá hai điểm, một tập có chiều $0$ khi nó khác rỗng. Tập này khác rỗng khi $r$ nhỏ, vì $[0, 1]$ liên thông.
:::

## Bài tập

::: solution exr:covd-finite
Trong một không gian $T_1$, các điểm là tập đóng, nên trong một không gian $T_1$ hữu hạn, mỗi tập là một hợp hữu hạn của các điểm đóng, và do đó nó đóng. Vậy mỗi tập cũng mở, và $X$ rời rạc. Không gian này chuẩn tắc, vì các tập đóng rời nhau là mở. Các tập mở $\{ x \}$ làm mịn mỗi phủ mở, với cấp $0$. Vì $X \ne \varnothing$, ta có $\dim X = 0$.

Trong $S$, tập mở duy nhất chứa $0$ là $S$. Vậy mỗi phủ mở chứa $S$, và $\{ S \}$ là một phủ mịn hơn mở có cấp $0$. Không gian này liên thông: các tập mở của nó là $\varnothing$, $\{ 1 \}$ và $S$, và $\{ 1 \}$ không đóng. Điểm $1$ không đóng, nên $S$ không phải là $T_1$. Trong tập sách này, các không gian chuẩn tắc đều là $T_1$, nên $S$ không chuẩn tắc, và @def:covd-dim không áp dụng cho nó.
:::

::: solution exr:covd-discrete
Một không gian rời rạc là $T_1$, và mỗi tập đều vừa mở vừa đóng, nên không gian này chuẩn tắc. Các tập một điểm của nó làm mịn mỗi phủ mở, với cấp $0$, nên $\dim X = 0$ khi $X \ne \varnothing$.

Cho $X$ là một không gian Hausdorff compact có một cơ sở gồm các tập vừa mở vừa đóng, nên $X$ chuẩn tắc (@thm:sax-compact-normal). Cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn. Mỗi điểm có một lân cận vừa mở vừa đóng nằm trong một $U_i$ nào đó, và theo tính compact, có hữu hạn lân cận như vậy, $C_1, \dots, C_r$, phủ $X$. Đặt $D_j = C_j \setminus (C_1 \cup \dots \cup C_{j-1})$. Mỗi $D_j$ vừa mở vừa đóng, vì là một tổ hợp Boole hữu hạn của các tập vừa mở vừa đóng. Các $D_j$ đôi một rời nhau, chúng phủ $X$, và $D_j \subseteq C_j$ nằm trong một $U_i$ nào đó. Các tập $D_j$ khác rỗng tạo thành một phủ mịn hơn mở hữu hạn có cấp $0$. Vậy $\dim X = 0$ khi $X \ne \varnothing$.
:::

::: solution exr:covd-circle
Đường tròn là một không gian mêtric compact, nên nó chuẩn tắc. Các nửa đường tròn $A^+ = S^1 \cap \{ v \ge 0 \}$ và $A^- = S^1 \cap \{ v \le 0 \}$ là các tập đóng. Ánh xạ $(u, v) \mapsto u$ đưa mỗi nửa đường tròn đồng phôi lên $[-1, 1]$, vì nó là một song ánh liên tục từ một không gian compact lên một không gian Hausdorff (@thm:tcpt-homeomorphism). Vậy $\dim A^\pm = 1$ theo @ex:covd-interval và @exr:covd-invariance. Định lý tổng (@thm:covd-countable-sum) cho $\dim S^1 \le 1$, và @prop:covd-closed cho $\dim S^1 \ge \dim A^+ = 1$.
:::

::: solution exr:covd-invariance
Cho $\dim Y \le n$, và cho $(U_i)$ là một phủ mở hữu hạn của $X$. Các tập $h(U_i)$ tạo thành một phủ mở hữu hạn của $Y$, có một phủ mịn hơn mở hữu hạn $(W_j)$ có cấp không quá $n$. Các tập $h^{-1}(W_j)$ mở, phủ $X$, và $h^{-1}(W_j) \subseteq U_i$ khi $W_j \subseteq h(U_i)$. Một điểm $x$ nằm trong $h^{-1}(W_j)$ khi và chỉ khi $h(x) \in W_j$, nên cấp không đổi. Do đó $\dim X \le \dim Y$, và $h^{-1}$ cho bất đẳng thức ngược lại.

Mỗi ánh xạ từ một không gian rời rạc đều liên tục, nên ánh xạ đồng nhất $\mathbb{R}_d \to \mathbb{R}$ là một song ánh liên tục. Nhưng $\dim \mathbb{R}_d = 0$ theo @exr:covd-discrete và $\dim \mathbb{R} = 1$ theo @ex:covd-line. Vậy một song ánh liên tục có thể làm tăng chiều, và ánh xạ đồng nhất theo hướng ngược lại không liên tục.
:::

::: solution exr:covd-rationals
Cả hai không gian đều là không gian mêtric, nên chúng chuẩn tắc. Cho $Z$ là một trong hai không gian đó, và cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn của $Z$, với $U_i = O_i \cap Z$ cho các tập mở $O_i$ của $\mathbb{R}$.

Với mỗi $z \in Z$, chọn $i$ sao cho $z \in U_i$, rồi chọn một khoảng $(a, b) \ni z$ nằm trong $O_i$ sao cho $a, b \notin Z$. Với $Z = \mathbb{R} \setminus \mathbb{Q}$, lấy $a, b$ hữu tỉ. Với $Z = \mathbb{Q}$, lấy $a = z - \sqrt{2}/m$ và $b = z + \sqrt{2}/m$ với một $m$ lớn; các đầu mút này vô tỉ. Vì $a, b \notin Z$, tập $(a, b) \cap Z = [a, b] \cap Z$ vừa mở vừa đóng trong $Z$. Chỉ có đếm được tập như vậy xuất hiện: với $\mathbb{R} \setminus \mathbb{Q}$, có đếm được khoảng có các đầu mút hữu tỉ, và $\mathbb{Q}$ đếm được. Viết các tập đó là $C_1, C_2, \dots$, mỗi tập nằm trong một $U_i$ nào đó, và đặt $D_j = C_j \setminus (C_1 \cup \dots \cup C_{j-1})$. Các tập này vừa mở vừa đóng, đôi một rời nhau, chúng phủ $Z$, và mỗi tập nằm trong một $U_i$ nào đó.

Bây giờ ta nhóm chúng lại. Với mỗi $j$, chọn $i(j)$ với $D_j \subseteq U_{i(j)}$, và đặt $V_i = \bigcup \{ D_j : i(j) = i \}$. Các $V_i$ mở, đôi một rời nhau, chúng phủ $Z$, và $V_i \subseteq U_i$. Các tập $V_i$ khác rỗng tạo thành một phủ mịn hơn mở hữu hạn có cấp $0$, nên $\dim Z = 0$.
:::

::: solution exr:covd-finite-union
Cho $n = \max_j \dim F_j$. Mỗi $F_j$ đóng trong không gian chuẩn tắc $X$, nên nó chuẩn tắc. Định lý tổng (@thm:covd-countable-sum), với tập cuối cùng được lặp lại, cho $\dim X \le n$. Mỗi $F_j$ là một không gian con đóng, nên $\dim F_j \le \dim X$ theo @prop:covd-closed, và $n \le \dim X$. Nếu có một $\dim F_j$ vô hạn thì @prop:covd-closed cũng cho $\dim X = \infty$.

Các tập phải đóng. Với $F_1 = \mathbb{Q}$ và $F_2 = \mathbb{R} \setminus \mathbb{Q}$, ta có $\dim F_1 = \dim F_2 = 0$ theo @exr:covd-rationals, và $\dim \mathbb{R} = 1$.
:::

::: solution exr:covd-zero-dim
Cho $\dim X = 0$, và cho $A$ và $B$ là các tập đóng rời nhau. Khi đó $(X \setminus B, X \setminus A)$ là một phủ mở. Theo phần 3 của @lem:covd-shrink-order, phủ này có một phủ co mở $(V_1, V_2)$ có cấp $0$, nên $V_1 \cap V_2 = \varnothing$ và $V_1 \cup V_2 = X$. Khi đó $C = V_1 = X \setminus V_2$ vừa mở vừa đóng. Vì $V_2 \subseteq X \setminus A$, ta được $A \subseteq C$, và $C = V_1 \subseteq X \setminus B$.

Ngược lại, giả sử điều kiện đúng. Cho $(A_1, B_1)$ là một cặp tập đóng rời nhau, và $C$ là một tập vừa mở vừa đóng với $A_1 \subseteq C$ và $C \cap B_1 = \varnothing$. Khi đó $L = \varnothing$ là một vách ngăn giữa $A_1$ và $B_1$, với $X \setminus L = C \cup (X \setminus C)$. Vậy @thm:covd-partitions với $n = 0$ cho $\dim X \le 0$, và $\dim X = 0$ vì $X \ne \varnothing$.
:::

::: solution exr:covd-graph
Không gian $\lvert K \rvert$ là mêtric, nên nó chuẩn tắc (@thm:sax-metric-normal). Mỗi đơn hình đóng compact, nên nó đóng. Các đơn hình đóng phủ $\lvert K \rvert$. Chúng tạo thành một họ hữu hạn địa phương. Cho $t \in \lvert K \rvert$.

1. Nếu $t$ nằm bên trong cạnh $\{ u, v \}$, đặt $r = \min(t_u, t_v) > 0$. Một điểm $t'$ với $d(t, t') < r$ có $t'_u > 0$ và $t'_v > 0$, nên tập mang của nó là $\{ u, v \}$. Hình cầu $B(t, r)$ chỉ gặp $\lvert \{ u \} \rvert$, $\lvert \{ v \} \rvert$ và $\lvert \{ u, v \} \rvert$.
2. Nếu $t$ là đỉnh $v$, một điểm $t'$ với $d(t, t') < 1$ có $\lvert 1 - t'_v \rvert < 1$, nên $t'_v > 0$. Khi đó một đơn hình đóng gặp $B(t, 1)$ thì chứa $v$. Có hữu hạn đơn hình như vậy, vì $v$ nằm trên hữu hạn cạnh.

Một cạnh đóng đồng phôi với $[0, 1]$, qua ánh xạ $t \mapsto t_v$ của @lem:covd-polyhedron, và một đỉnh là một điểm. Vậy mỗi đơn hình đóng có chiều không quá $1$, và @cor:covd-locfin-sum cho $\dim \lvert K \rvert \le 1$. Một cạnh đóng có chiều $1$, nên @prop:covd-closed cho $\dim \lvert K \rvert = 1$.
:::

::: solution exr:covd-open-stars
1. Một điểm $t$ nằm trong $\operatorname{St} v$ khi và chỉ khi $t_v > 0$, nên số sao mở chứa nó bằng số đỉnh của tập mang của nó. Tập mang là một đơn hình. Vậy không có điểm nào nằm trong nhiều sao mở hơn số đỉnh của một đơn hình. Ngược lại, nếu $\sigma$ có $p + 1$ đỉnh thì trọng tâm của nó, với $t_v = 1/(p + 1)$ cho $v \in \sigma$, nằm trong $p + 1$ sao mở. Vậy cấp bằng số đỉnh lớn nhất của một đơn hình trừ đi một.
2. Mỗi sao mở là mở trong $\lvert N(\mathcal{U}) \rvert$, và $\varphi$ liên tục (@thm:pcpt-nerve-map), nên các tập $\varphi^{-1}(\operatorname{St} s)$ mở. Chúng phủ $X$, vì có một tọa độ của $\varphi(x)$ dương. Theo phần 3 của @thm:pcpt-nerve-map, $\varphi^{-1}(\operatorname{St} s) \subseteq U_s$. Một đơn hình của thần kinh là một tập các phần tử có một điểm chung, nên nó có không quá $n + 1$ đỉnh. Khi đó theo phần 1, một điểm của $\lvert N(\mathcal{U}) \rvert$ nằm trong không quá $n + 1$ sao mở. Do đó một điểm $x$ nằm trong không quá $n + 1$ tập $\varphi^{-1}(\operatorname{St} s)$.
:::

::: solution exr:covd-open-union
Theo @lem:ury-shrinking, có một phủ mở $(V_j)$ của $X$ với $\overline{V_j} \subseteq G_j$, trong đó dấu gạch ngang trên chỉ bao đóng trong $X$. Đặt $F_j = \overline{V_j}$. Khi đó $F_j$ đóng trong $X$, nên nó là một không gian con chuẩn tắc, và các tập $F_j$ phủ $X$. Ngoài ra $F_j = F_j \cap G_j$ đóng trong $G_j$, và tôpô của $F_j$ như một không gian con của $G_j$ trùng với tôpô của nó như một không gian con của $X$. Theo @prop:covd-closed trong không gian chuẩn tắc $G_j$, ta có $\dim F_j \le \dim G_j \le n$. Định lý tổng (@thm:covd-countable-sum) cho $\dim X \le n$.
:::

::: solution exr:covd-grid-compute
Với $m = 3$, chương trình cho các cấp của phủ lưới là $1, 3, 7, 15$ và các cấp của phủ gạch là $1, 2, 3, 4$ với $n = 1, 2, 3, 4$. Các phép thử `TestGridOrder` và `TestBrickOrder` kiểm tra cả hai danh sách.

Tính bằng tay cho phủ lưới: một điểm $x$ nằm trong khoảng mở $(k - 1, k + 1)$ khi và chỉ khi $\lvert x - k \rvert < 1$. Nếu $x$ không phải là số nguyên thì điều này đúng với hai số nguyên $k$, và trái lại thì đúng với một số nguyên. Vậy một điểm nằm trong không quá $2^n$ khối lập phương mở, và một điểm không có tọa độ nguyên nào, chẳng hạn $(\tfrac12, \dots, \tfrac12)$, nằm trong $2^n$ khối như vậy. Cấp là $2^n - 1$.

Với các viên gạch trong mặt phẳng: một điểm nằm bên trong một hàng thì nằm trong không quá hai viên gạch của hàng đó. Một điểm trên đường thẳng giữa hai hàng nằm trong không quá hai viên gạch của mỗi hàng. Hàng trên được dịch đi $\tfrac12$, nên một góc của hàng dưới nằm bên trong một cạnh của một viên gạch ở hàng trên. Điều tương tự đúng với một góc của hàng trên. Vậy không có điểm nào nằm trong nhiều hơn ba viên gạch, và một góc nằm trong ba viên gạch. Cấp là $2$. Chương trình tìm tập lớn nhất gồm các viên gạch đôi một gặp nhau. Các hộp như vậy có một điểm chung, theo định lý Helly trên đường thẳng áp dụng cho từng tọa độ: hữu hạn khoảng đôi một gặp nhau thì có một điểm chung. Để chứng minh, cho $J$ là một khoảng có đầu mút trái lớn nhất và $J'$ là một khoảng có đầu mút phải nhỏ nhất. Khi các đầu mút bằng nhau, một đầu mở được tính là lớn hơn nếu ở bên trái và nhỏ hơn nếu ở bên phải. Khi đó mỗi khoảng chứa $J \cap J'$, và tập này khác rỗng.
:::

::: solution exr:covd-epsilon-compacta
Cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn của $X$, với một số Lebesgue $\lambda$ (@thm:cpt-lebesgue-number). Bổ đề áp dụng được, vì $X$ compact dãy (@thm:cpt-sequential-equivalence). Cho $f \colon X \to Y_\lambda$ là một λ-ánh xạ. Vì $X$ compact và $Y_\lambda$ Hausdorff, $f$ là một ánh xạ đóng (@thm:tcpt-homeomorphism). Vậy $Y = f(X)$ đóng trong $Y_\lambda$, và $\dim Y \le n$ theo @prop:covd-closed. Phần còn lại là nửa sau của chứng minh của @thm:covd-epsilon-maps, giữ nguyên từng chữ. Các tập $O_i = Y \setminus f(X \setminus U_i)$ mở, chúng phủ $Y$ vì mỗi thớ nằm trong một $U_i$ nào đó, và $f^{-1}(O_i) \subseteq U_i$. Các nghịch ảnh của một phủ mịn hơn mở hữu hạn của $(O_i)$ có cấp không quá $n$ tạo thành một phủ mịn hơn mở hữu hạn của $(U_i)$ có cấp không quá $n$. Vậy $\dim X \le n$.
:::

::: solution exr:covd-product-polyhedra
1. Trang bị cho $\lvert K \rvert \times \lvert L \rvert$ khoảng cách $\max(d, d)$. Đây là một không gian mêtric, nên nó chuẩn tắc, và nó compact. Nó là hợp của hữu hạn tập $\lvert \sigma \rvert \times \lvert \tau \rvert$, và các tập này compact, do đó đóng. Như trong @lem:covd-polyhedron, $\lvert \sigma \rvert$ đồng phôi với tập đóng $D_p \subseteq [0, 1]^p$ và $\lvert \tau \rvert$ đồng phôi với $D_q \subseteq [0, 1]^q$, với $p \le n$ và $q \le m$. Vậy $\lvert \sigma \rvert \times \lvert \tau \rvert$ đồng phôi với tập đóng $D_p \times D_q$ của $[0, 1]^{p+q}$ (@prop:spq-product-closure), và chiều của nó không quá $p + q \le n + m$ theo @cor:covd-cube và @prop:covd-closed. Định lý tổng cho $\dim (\lvert K \rvert \times \lvert L \rvert) \le n + m$.
2. Ánh xạ $f \times g$ liên tục. Thớ của nó trên $(u, v)$ là $f^{-1}(u) \times g^{-1}(v)$. Với khoảng cách $\max(d_X, d_Y)$, đường kính của thớ này là số lớn hơn trong hai đường kính của $f^{-1}(u)$ và $g^{-1}(v)$, nên nó nhỏ hơn $\varepsilon$.
3. Cho $\dim X \le n$ và $\dim Y \le m$. Theo @thm:covd-epsilon-maps, có các ε-ánh xạ $f$ và $g$ vào các đa diện $\lvert K \rvert$ và $\lvert L \rvert$ có chiều lần lượt không quá $n$ và $m$. Theo phần 2, $f \times g$ là một ε-ánh xạ vào compactum $\lvert K \rvert \times \lvert L \rvert$, và theo phần 1, compactum này có chiều không quá $n + m$. Theo @exr:covd-epsilon-compacta, $\dim (X \times Y) \le n + m$. Phần 1 dùng @cor:covd-cube, mà chương này chứng minh bằng @prop:covd-product. Vậy con đường này đưa định lý về tích cho các compactum về các khối lập phương, nhưng nó không thay thế được chứng minh bằng vách ngăn.
:::

::: solution exr:covd-sorgenfrey
1. Không gian $\mathbb{R}_{\ell}$ chuẩn tắc (@sec:sax-normal). Một khoảng $[a, b)$ là mở, và nó đóng, vì phần bù của nó là hợp của hai tập mở $(-\infty, a)$ và $[b, \infty)$. Cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn. Với mỗi $x$, chọn $b_x > x$ sao cho $[x, b_x)$ nằm trong một $U_i$ nào đó. Vì $\mathbb{R}_{\ell}$ là một không gian Lindelöf (@prop:sax-sorgenfrey), có đếm được khoảng trong số này, $C_1, C_2, \dots$, phủ nó. Các tập $D_j = C_j \setminus (C_1 \cup \dots \cup C_{j-1})$ vừa mở vừa đóng, đôi một rời nhau, chúng phủ $\mathbb{R}_{\ell}$, và mỗi tập nằm trong một $U_i$ nào đó. Nhóm chúng lại theo một tập $U_i$ được chọn, như trong lời giải của @exr:covd-rationals, ta được một phủ mịn hơn mở hữu hạn có cấp $0$. Vậy $\dim \mathbb{R}_{\ell} = 0$.
2. Cho $W$ là hợp của các khoảng mở $(x, b_x)$ của $\mathbb{R}$, với $x \in Z$. Đường thẳng $\mathbb{R}$ thỏa tiên đề đếm được thứ hai, nên $W$ là một không gian Lindelöf (@thm:sax-second-countable), và có đếm được khoảng $(x, b_x)$ phủ $W$. Cho $E$ là tập các $x \in Z$ có $x \notin W$. Với $x < y$ trong $E$, ta có $y \notin (x, b_x)$, nên $y \ge b_x$, và các khoảng $(x, b_x)$ với $x \in E$ đôi một rời nhau. Mỗi khoảng chứa một số hữu tỉ, nên $E$ đếm được. Các tập $[x, b_x) \cap Z$ ứng với đếm được khoảng đã chọn cho $W$, cùng với các tập ứng với $x \in E$, phủ $Z$. Vậy $Z$ là một không gian Lindelöf. Nó chính quy, vì là không gian con của một không gian chính quy (@prop:sax-products), nên nó chuẩn tắc (@thm:sax-lindelof-normal). Các tập $[x, b_x) \cap Z$ vừa mở vừa đóng trong $Z$, và phần 1 áp dụng được trong $Z$, giữ nguyên từng chữ. Vậy $\dim Z = 0$.
:::

::: solution exr:covd-ostrand
Cho $\dim X \le n$, và cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn. Cho $(W_1, \dots, W_r)$ là một phủ mịn hơn mở hữu hạn có cấp không quá $n$, và với mỗi $t$, chọn $s(t)$ với $W_t \subseteq U_{s(t)}$. Cho $(\varphi_1, \dots, \varphi_r)$ là một phân hoạch đơn vị phụ thuộc $(W_t)$ (@thm:ury-partition), nên $\varphi_t(x) > 0$ kéo theo $x \in W_t$. Với một tập khác rỗng $T \subseteq \{ 1, \dots, r \}$, đặt
$$ O_T = \{ x : \varphi_t(x) > 0 \text{ và } \varphi_t(x) > \varphi_u(x) \text{ với mọi } t \in T, \ u \notin T \} . $$
Ta kiểm tra ba điều.

1. $O_T$ mở, vì là một giao hữu hạn của các tập mở $\{ \varphi_t > 0 \}$ và $\{ \varphi_t > \varphi_u \}$. Ngoài ra $O_T \subseteq W_t$ với mỗi $t \in T$.
2. Nếu $T \ne T'$ và $\lvert T \rvert = \lvert T' \rvert$ thì $O_T \cap O_{T'} = \varnothing$. Chọn $t \in T \setminus T'$ và $t' \in T' \setminus T$. Trên $O_T$ ta có $\varphi_t > \varphi_{t'}$, và trên $O_{T'}$ ta có $\varphi_{t'} > \varphi_t$.
3. Mỗi $x$ nằm trong $O_{P(x)}$, trong đó $P(x) = \{ t : \varphi_t(x) > 0 \}$. Tập này khác rỗng vì các giá trị có tổng bằng $1$, và $\varphi_t(x) > 0 = \varphi_u(x)$ với $t \in P(x)$ và $u \notin P(x)$. Ngoài ra $x \in W_t$ với mỗi $t \in P(x)$, nên $\lvert P(x) \rvert \le n + 1$.

Với $i = 1, \dots, n + 1$ và $s = 1, \dots, k$, đặt
$$ V_{i, s} = \bigcup \{ O_T : \lvert T \rvert = i, \ s(\min T) = s \} . $$
Các tập này mở, và $V_{i, s} \subseteq W_{\min T} \subseteq U_s$ theo điều 1. Với $i$ cố định, các tập $V_{i, s}$ và $V_{i, s'}$ với $s \ne s'$ là hợp của các tập $O_T$ ứng với những tập $T$ khác nhau có $i$ phần tử, nên chúng rời nhau theo điều 2. Theo điều 3, một điểm $x$ nằm trong $V_{i, s}$ với $i = \lvert P(x) \rvert$ và $s = s(\min P(x))$. Vậy các tập $V_{i, s}$ phủ $X$.

Ngược lại, giả sử các họ đó tồn tại với mỗi phủ mở hữu hạn. Các tập $V_{i, s}$, được đánh chỉ số bởi các cặp $(i, s)$, tạo thành một phủ mịn hơn mở hữu hạn của $(U_s)$. Một điểm nằm trong không quá một tập của mỗi họ, nên nằm trong không quá $n + 1$ tập. Vậy cấp không quá $n$, và $\dim X \le n$.
:::

::: solution exr:covd-order-lean
Một hướng: cho $s$ có $n + 2$ phần tử, và cho $x$ nằm trong mọi $U_i$ với $i \in s$. Khi đó $s$ là một tập con của tập các chỉ số của những phần tử chứa $x$, và tập này có không quá $n + 1$ phần tử. Hướng kia: nếu $x$ nằm trong nhiều hơn $n + 1$ phần tử thì trong số đó có $n + 2$ phần tử mà giao của chúng chứa $x$. Chứng minh này đã được biên dịch với Mathlib trên server3, không có lỗi.

```lean
import Mathlib

open Classical in
theorem covd_order_iff {ι X : Type*} [Fintype ι] (U : ι → Set X) (n : ℕ) :
    (∀ x, (Finset.univ.filter (fun i => x ∈ U i)).card ≤ n + 1) ↔
      ∀ s : Finset ι, s.card = n + 2 → (⋂ i ∈ s, U i) = ∅ := by
  constructor
  · intro h s hs
    ext x
    simp only [Set.mem_iInter, Set.mem_empty_iff_false, iff_false]
    intro hx
    have hsub : s ⊆ Finset.univ.filter (fun i => x ∈ U i) := by
      intro i hi
      simp [hx i hi]
    have h1 := Finset.card_le_card hsub
    have h2 := h x
    omega
  · intro h x
    by_contra hlt
    push_neg at hlt
    obtain ⟨t, ht, htc⟩ :=
      Finset.exists_subset_card_eq (s := Finset.univ.filter (fun i => x ∈ U i))
        (n := n + 2) (by omega)
    have he := h t htc
    have hx : x ∈ ⋂ i ∈ t, U i := by
      simp only [Set.mem_iInter]
      intro i hi
      have := ht hi
      simpa using this
    rw [he] at hx
    exact hx
```
:::
