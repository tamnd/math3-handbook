---
title: "Phủ phổ dụng và sự phân loại"
source: content/G5-algebraic-topology/04-covering-spaces/05-covr-classification.md
source_hash: "e642622c"
translator: agent
reviewed_by: ""
---

Theo @prop:covr-isomorphic, một không gian phủ liên thông đường của $X$ được xác định bởi một nhóm con của $\pi_1(X, x_0)$. Mục này chỉ ra rằng mọi nhóm con đều xuất hiện. Bước chính là nhóm con $1$: một không gian phủ đơn liên. Ta dựng nó từ các lớp đường, dưới một điều kiện địa phương trên $X$.

## Một điều kiện địa phương

::: definition def:covr-slsc (Không gian nửa địa phương đơn liên)
Một không gian $X$ là **nửa địa phương đơn liên** khi mỗi điểm $x \in X$ có một lân cận $U$ sao cho mỗi vòng trong $U$ tại $x$ là đồng luân không trong $X$. Nói cách khác, ánh xạ $\pi_1(U, x) \to \pi_1(X, x)$ cảm sinh bởi phép bao hàm là tầm thường.
:::

Các vòng không cần đồng luân không trong $U$. Một không gian đơn liên, một đa tạp và một đồ thị là nửa địa phương đơn liên.

::: lemma lem:covr-slsc-necessary (Một phủ đơn liên cần điều kiện này)
Cho $X$ liên thông. Nếu $X$ có một không gian phủ đơn liên, thì $X$ là nửa địa phương đơn liên.
:::

::: proof
Cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ với $\tilde{X}$ đơn liên, và cho $x \in X$. Cho $U$ là một lân cận được phủ đều của $x$, và cho $V$ là một lá trên $U$. Thớ trên $x$ khác rỗng, theo @lem:covr-sheets-constant, nên $V$ chứa một điểm $\tilde{x}$ nằm trên $x$. Cho $f$ là một vòng trong $U$ tại $x$. Khi đó $(p|_V)^{-1} \circ f$ là một vòng trong $\tilde{X}$ tại $\tilde{x}$. Nó đồng luân không, bởi một đồng luân $F$ rel $\partial I$ tới vòng hằng, vì $\tilde{X}$ đơn liên. Khi đó $p \circ F$ là một đồng luân rel $\partial I$ từ $f$ tới vòng hằng tại $x$.
:::

::: proposition prop:covr-hawaiian (Bông tai Hawaii)
Với $n \ge 1$, cho $C_n \subseteq \mathbb{R}^2$ là đường tròn bán kính $1/n$ với tâm $(1/n, 0)$, và cho $W = \bigcup_{n \ge 1} C_n$, với tôpô không gian con của $\mathbb{R}^2$. Khi đó $W$ liên thông đường và liên thông đường địa phương, nhưng không nửa địa phương đơn liên. Vậy $W$ không có không gian phủ đơn liên nào.
:::

::: proof
Mỗi đường tròn $C_n$ đi qua $0$, nên $W$ liên thông đường. Một điểm của $C_n$ khác $0$ có một cung nhỏ của $C_n$ làm lân cận trong $W$. Một đĩa mở nhỏ quanh $0$ giao $W$ theo một hợp của các cung đi qua $0$ và của các đường tròn trọn vẹn đi qua $0$, và hợp này liên thông đường. Vậy $W$ liên thông đường địa phương.

Cố định $n$, và cho $r_n \colon W \to C_n$ là ánh xạ đồng nhất trên $C_n$ và là ánh xạ hằng $0$ trên hợp $E_n$ của các đường tròn $C_m$ với $m \ne n$. Tập $E_n$ đóng trong $\mathbb{R}^2$, vì các đường tròn $C_m$ co lại về điểm $0$, điểm này nằm trong $E_n$. Các tập $C_n$ và $E_n$ là đóng, chúng phủ $W$ và chỉ gặp nhau tại $0$, nên $r_n$ liên tục theo @thm:tmap-pasting. Như vậy $r_n$ là một phép co rút của $W$ lên $C_n$. Cho $f_n$ là vòng tại $0$ chạy một lần quanh $C_n$. Nếu $f_n$ đồng luân không trong $W$, thì $r_n \circ f_n = f_n$ sẽ đồng luân không trong $C_n$. Điều này sai, vì $C_n$ là một đường tròn và $f_n$ có bậc $\pm 1$ (@thm:fgrp-circle).

Mỗi lân cận $U$ của $0$ chứa một đĩa quanh $0$ với một bán kính $\varepsilon > 0$ nào đó. Đường tròn $C_n$ nằm trong đĩa bán kính $2/n$ quanh $0$, nên $U$ chứa $C_n$ với $n > 2 / \varepsilon$. Khi đó $f_n$ là một vòng trong $U$ tại $0$ không đồng luân không trong $W$. Vậy $W$ không nửa địa phương đơn liên tại $0$, và @lem:covr-slsc-necessary chỉ ra rằng nó không có không gian phủ đơn liên nào.
:::

Vậy bông tai không phải là một tổng nêm của đếm được đường tròn: gần $0$, một lân cận phải chứa mọi đường tròn trừ hữu hạn đường tròn.

## Phủ phổ dụng

::: theorem thm:covr-universal (Phủ phổ dụng)
Cho $X$ liên thông đường, liên thông đường địa phương và nửa địa phương đơn liên, và cho $x_0 \in X$. Khi đó $X$ có một không gian phủ đơn liên $p \colon \tilde{X} \to X$. Một không gian phủ đơn liên của $X$ là duy nhất sai khác một đẳng cấu, và nó phủ mỗi không gian phủ liên thông đường của $X$.
:::

::: proof
Chứng minh có bốn bước.

1. Ta định nghĩa $\tilde{X}$ là một tập các lớp đường, với một ánh xạ $p$ lên $X$.
2. Ta trang bị cho $\tilde{X}$ một tôpô bằng một cơ sở.
3. Ta chỉ ra rằng $p$ là một ánh xạ phủ.
4. Ta chỉ ra rằng $\tilde{X}$ đơn liên, duy nhất, và là một phủ của mỗi không gian phủ liên thông đường.

*Tập hợp.* Cho $\tilde{X}$ là tập các lớp $[\gamma]$, rel $\partial I$, của các đường $\gamma$ trong $X$ bắt đầu tại $x_0$, và đặt $p[\gamma] = \gamma(1)$. Một đồng luân rel $\partial I$ không di chuyển điểm cuối của một đường, nên $p$ được định nghĩa tốt. Nó là toàn ánh, vì $X$ liên thông đường.

*Một cơ sở của $X$.* Cho $\mathcal{U}$ là tập các tập mở liên thông đường $U \subseteq X$ sao cho mỗi vòng trong $U$ là đồng luân không trong $X$. Một tập con mở liên thông đường của một tập thuộc $\mathcal{U}$ thì thuộc $\mathcal{U}$. Cho $A$ mở và $x \in A$. Cho $U$ là một lân cận của $x$ như trong @def:covr-slsc. Vì $X$ liên thông đường địa phương, có một tập mở liên thông đường $V$ với $x \in V \subseteq U \cap A$. Mỗi vòng trong $V$ tại $x$ là đồng luân không trong $X$, và mỗi vòng trong $V$ tại mỗi điểm khác của $V$ cũng vậy, theo @thm:fgrp-basepoint với một đường trong $V$. Vậy $V \in \mathcal{U}$, và $\mathcal{U}$ là một cơ sở của tôpô của $X$.

*Một cơ sở của $\tilde{X}$.* Với $U \in \mathcal{U}$ và một đường $\gamma$ từ $x_0$ với $\gamma(1) \in U$, đặt
$$ U_{[\gamma]} = \{ [\gamma \cdot \eta] : \eta \text{ is a path in } U \text{ with } \eta(0) = \gamma(1) \} . $$ {#eq:covr-basic-set}
Ba sự kiện sau được suy ra.

1. Ánh xạ $p$ là một song ánh từ $U_{[\gamma]}$ lên $U$. Nó là toàn ánh, vì $U$ liên thông đường. Cho $\eta$ và $\eta'$ là các đường trong $U$ từ $\gamma(1)$ có cùng điểm cuối. Vòng $\eta \cdot \bar{\eta}'$ nằm trong $U$, nên nó đồng luân không trong $X$, và $\eta \simeq \eta'$ rel $\partial I$. Như vậy $[\gamma \cdot \eta] = [\gamma \cdot \eta']$.
2. Nếu $[\gamma'] \in U_{[\gamma]}$, thì $U_{[\gamma']} = U_{[\gamma]}$. Thật vậy, cho $\gamma' \simeq \gamma \cdot \eta$ với $\eta$ trong $U$. Khi đó $[\gamma' \cdot \mu] = [\gamma \cdot (\eta \cdot \mu)]$ và $[\gamma \cdot \nu] = [\gamma' \cdot (\bar{\eta} \cdot \nu)]$ với các đường $\mu$ và $\nu$ trong $U$.
3. Cho $[\gamma''] \in U_{[\gamma]} \cap V_{[\gamma']}$. Lấy $O \in \mathcal{U}$ với $\gamma''(1) \in O \subseteq U \cap V$. Theo sự kiện 2, $O_{[\gamma'']} \subseteq U_{[\gamma'']} = U_{[\gamma]}$, và theo cùng cách đó $O_{[\gamma'']} \subseteq V_{[\gamma']}$.

Theo sự kiện 3, các tập $U_{[\gamma]}$ tạo thành một cơ sở của một tôpô trên $\tilde{X}$, và ta trang bị cho $\tilde{X}$ tôpô này.

*Ánh xạ $p$ là một ánh xạ phủ.* Cho $U \in \mathcal{U}$. Các tập $V \in \mathcal{U}$ với $V \subseteq U$ tạo thành một cơ sở của $U$. Các tập $V_{[\gamma']}$ với các $V$ như vậy và $[\gamma'] \in U_{[\gamma]}$ nằm trong $U_{[\gamma]}$, theo sự kiện 2, và theo sự kiện 3 chúng tạo thành một cơ sở của $U_{[\gamma]}$. Song ánh $U_{[\gamma]} \to U$ của sự kiện 1 biến $V_{[\gamma']}$ lên $V$, và tạo ảnh của $V$ là hợp của các tập $V_{[\gamma']}$ với $[\gamma'] \in U_{[\gamma]}$ và $\gamma'(1) \in V$. Vậy song ánh này và nghịch đảo của nó biến tập mở thành tập mở, và nó là một phép đồng phôi. Tạo ảnh $p^{-1}(U)$ là hợp của các tập $U_{[\gamma]}$ với $\gamma(1) \in U$. Hai tập trong số đó hoặc bằng nhau hoặc rời nhau: một điểm chung $[\gamma'']$ cho $U_{[\gamma]} = U_{[\gamma'']} = U_{[\gamma']}$, theo sự kiện 2. Vậy $U$ được phủ đều, và $p$ là một ánh xạ phủ, vì $\mathcal{U}$ phủ $X$.

*Không gian $\tilde{X}$ đơn liên.* Đặt $\tilde{x}_0 = [c]$, lớp của đường hằng tại $x_0$. Với một đường $\gamma$ từ $x_0$ và $t \in I$, đặt $\gamma_t(s) = \gamma(t s)$. Đường $\tilde{\gamma}(t) = [\gamma_t]$ trong $\tilde{X}$ liên tục: nếu $\gamma$ biến một khoảng $J$ quanh $t_0$ vào một tập $U \in \mathcal{U}$, thì với $t \in J$, $[\gamma_t]$ nằm trong $U_{[\gamma_{t_0}]}$, và ở đó $\tilde{\gamma} = (p|_{U_{[\gamma_{t_0}]}})^{-1} \circ \gamma$. Vậy $\tilde{\gamma}$ là phép nâng của $\gamma$ từ $\tilde{x}_0$, và nó kết thúc tại $[\gamma]$. Điều này chỉ ra rằng $\tilde{X}$ liên thông đường. Nếu $\gamma$ là một vòng và phép nâng $\tilde{\gamma}$ của nó là một vòng, thì $[\gamma] = \tilde{\gamma}(1) = [c]$. Theo @prop:covr-injective, $p_* \pi_1(\tilde{X}, \tilde{x}_0)$ tầm thường, và vì $p_*$ là đơn ánh, $\tilde{X}$ đơn liên.

*Tính duy nhất.* Hai không gian phủ đơn liên có cùng nhóm con $1$, nên chúng đẳng cấu theo @prop:covr-isomorphic. Cho $p' \colon (\tilde{X}', \tilde{x}_0') \to (X, x_0)$ là một ánh xạ phủ liên thông đường. Không gian $\tilde{X}$ đơn liên và liên thông đường địa phương, nên $p$ có một phép nâng $r \colon (\tilde{X}, \tilde{x}_0) \to (\tilde{X}', \tilde{x}_0')$ qua $p'$, theo @cor:covr-simply-connected-lift. Ánh xạ $r$ là toàn ánh: với $x' \in \tilde{X}'$, lấy một đường $\gamma$ từ $\tilde{x}_0'$ tới $x'$, và cho $\tilde{\gamma}$ là phép nâng của $p' \circ \gamma$ lên $\tilde{X}$ từ $\tilde{x}_0$. Khi đó $r \circ \tilde{\gamma}$ và $\gamma$ là các phép nâng của $p' \circ \gamma$ qua $p'$ từ $\tilde{x}_0'$, nên chúng bằng nhau (@prop:covr-unique-lift), và $x' = r(\tilde{\gamma}(1))$.

Ánh xạ $r$ là một ánh xạ phủ. Cho $x' \in \tilde{X}'$. Vì $X$ liên thông đường địa phương, $p'(x')$ có một lân cận mở liên thông đường $U$ được phủ đều bởi $p$ và bởi $p'$. Cho $V'$ là lá của $p'$ trên $U$ chứa $x'$. Mỗi lá $V$ của $p$ trên $U$ liên thông đường, nên $r(V)$ nằm trong một lá của $p'$ trên $U$. Nếu lá này là $V'$, thì $p' \circ r = p$ cho $r|_V = (p'|_{V'})^{-1} \circ p|_V$, một phép đồng phôi từ $V$ lên $V'$. Vậy $r^{-1}(V')$ là hợp của các lá $V$ này, và $V'$ được phủ đều bởi $r$.
:::

Không gian phủ của định lý là **phủ phổ dụng** của $X$. Với đường tròn nó là đường thẳng, với mặt xuyến là mặt phẳng, với $\mathbb{R}P^n$ với $n \ge 2$ là mặt cầu $S^n$, và với hình số tám là cây $\Gamma$. Theo @thm:covr-deck-group, $\pi_1(X, x_0)$ là nhóm biến đổi phủ của phủ phổ dụng, nên nó tác động lên $\tilde{X}$, và theo chứng minh của định lý nó tác động bởi $\varphi_g [\gamma] = [g \cdot \gamma]$.

## Sự phân loại

::: theorem thm:covr-classification (Phân loại các không gian phủ)
Cho $X$ liên thông đường, liên thông đường địa phương và nửa địa phương đơn liên, và cho $x_0 \in X$.

1. Với mỗi nhóm con $H$ của $\pi_1(X, x_0)$ có một ánh xạ phủ $p_H \colon (X_H, \tilde{x}_H) \to (X, x_0)$ với $X_H$ liên thông đường và $p_{H*} \pi_1(X_H, \tilde{x}_H) = H$.
2. Quy tắc $p \mapsto p_* \pi_1(\tilde{X}, \tilde{x}_0)$ là một song ánh từ các lớp của các không gian phủ liên thông đường $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$, sai khác các đẳng cấu giữ điểm gốc, tới các nhóm con của $\pi_1(X, x_0)$.
3. Khi không có điểm gốc, nó là một song ánh từ các lớp của các không gian phủ liên thông đường sai khác đẳng cấu tới các lớp liên hợp của các nhóm con của $\pi_1(X, x_0)$.

Số lá của $X_H$ là chỉ số của $H$, và $X_H$ chuẩn tắc đúng khi $H$ chuẩn tắc.
:::

::: proof
Các phần 2 và 3 suy ra từ phần 1 và @prop:covr-isomorphic, và các khẳng định cuối suy ra từ @prop:covr-sheets và @thm:covr-deck-group. Ta chứng minh phần 1 qua ba bước.

1. Trong nhóm biến đổi phủ của phủ phổ dụng, ta lấy nhóm $D_H$ ứng với $H$, và ta chỉ ra rằng nó tác động bởi một tác động phủ.
2. Ta chỉ ra rằng ánh xạ $p_H \colon \tilde{X} / D_H \to X$ là một ánh xạ phủ.
3. Ta chỉ ra rằng một vòng nâng lên thành một vòng trong $\tilde{X} / D_H$ đúng khi lớp của nó nằm trong $H$.

Cho $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ là phủ phổ dụng, và với $[g] \in \pi_1(X, x_0)$ cho $\varphi_g$ là phép biến đổi phủ với $\varphi_g(\tilde{x}_0) = \tilde{x}_0 \cdot [g]$, như trong @thm:covr-deck-group. Tập $D_H = \{ \varphi_h : [h] \in H \}$ là một nhóm các phép biến đổi phủ. Tác động của nó lên $\tilde{X}$ là một tác động phủ. Để thấy điều này, cho $U$ là một tập mở liên thông đường được phủ đều, và cho $V$ là một lá trên $U$. Các lá trên $U$ là các thành phần liên thông đường của $p^{-1}(U)$, và một phép biến đổi phủ $\varphi$ biến tập liên thông đường $V$ vào một trong số chúng, chẳng hạn $V'$. Vì $p \circ \varphi = p$, tập $\varphi(V)$ được biến lên $U$, và $p$ là đơn ánh trên $V'$, nên $\varphi(V) = V'$. Nếu $\varphi(V) = V$, thì với $v \in V$ các điểm $\varphi(v)$ và $v$ nằm trong $V$ và có cùng ảnh, nên $\varphi(v) = v$ và $\varphi = \mathrm{id}$. Vậy các lá $\varphi(V)$, $\varphi \in D_H$, đôi một rời nhau.

Đặt $X_H = \tilde{X} / D_H$ với ánh xạ thương $q$, một ánh xạ phủ theo @thm:covr-orbit, và đặt $\tilde{x}_H = q(\tilde{x}_0)$. Vì $p \circ \varphi = p$, ánh xạ $p$ phân tích thành $p = p_H \circ q$ với một ánh xạ $p_H \colon X_H \to X$, ánh xạ này liên tục theo @thm:spq-quotient-universal. Nó là một ánh xạ phủ: với $U$ và $V$ như trên, $p_H^{-1}(U)$ là hợp của các tập $q(V')$ với các lá $V'$ trên $U$. Hai tập trong số này hoặc bằng nhau hoặc rời nhau, vì $q(V') = q(V'')$ đúng khi $V'' = \varphi(V')$ với một $\varphi \in D_H$ nào đó. Ánh xạ $q$ là đơn ánh, liên tục và mở trên $V'$, và $p_H \circ q = p$ biến $V'$ đồng phôi lên $U$, nên $p_H$ biến $q(V')$ đồng phôi lên $U$.

Cho $f$ là một vòng tại $x_0$ và cho $\tilde{f}$ là phép nâng của nó lên $\tilde{X}$ từ $\tilde{x}_0$. Khi đó $q \circ \tilde{f}$ là phép nâng của nó lên $X_H$ từ $\tilde{x}_H$. Nó là một vòng đúng khi $\tilde{x}_0 \cdot [f] = \tilde{f}(1)$ nằm trong quỹ đạo của $\tilde{x}_0$ dưới $D_H$, tức là khi $\tilde{x}_0 \cdot [f] = \tilde{x}_0 \cdot [h]$ với một $[h] \in H$ nào đó. Nhóm con ổn định của $\tilde{x}_0$ tầm thường, vì $\tilde{X}$ đơn liên, nên điều này có nghĩa là $[f] \in H$. Theo @prop:covr-injective, $p_{H*} \pi_1(X_H, \tilde{x}_H) = H$.
:::

Sự tương ứng này đảo ngược thứ tự. Nếu $H_1 \subseteq H_2$, thì tiêu chuẩn nâng cho một ánh xạ $X_{H_1} \to X_{H_2}$ trên $X$, và nhóm con lớn hơn thuộc về không gian phủ nhỏ hơn. Nhóm con $1$ thuộc về phủ phổ dụng, và cả nhóm thuộc về chính $X$. Đây là khuôn mẫu của tương ứng Galois của các trường, và trong cả hai lý thuyết các nhóm con chuẩn tắc cho các đối tượng có nhiều đối xứng nhất. @fig:covr-galois cho thấy khuôn mẫu này với đường tròn.

::: figure fig:covr-galois {fig=g5-covr-galois width=0.9}
Sự phân loại cho đường tròn. (a) Một số nhóm con của $\pi_1(S^1) = \mathbb{Z}$, với $0$ ở trên cùng và $\mathbb{Z}$ ở dưới cùng, và một đoạn thẳng cho mỗi phép bao hàm mà không có nhóm con nào của danh sách nằm giữa. (b) Các không gian phủ tương ứng: đường thẳng $\mathbb{R}$ cho $0$, đường tròn với $z \mapsto z^n$ cho $n \mathbb{Z}$, và chính $S^1$ cho $\mathbb{Z}$. Đoạn thẳng đi xuống từ $n \mathbb{Z}$ tới $d \mathbb{Z}$ với $d$ chia hết $n$ là ánh xạ $z \mapsto z^{n/d}$.
:::

::: example ex:covr-classification-examples (Các không gian phủ của những không gian quen thuộc)
Các nhóm con của $\pi_1(S^1) = \mathbb{Z}$ là $0$ và $n \mathbb{Z}$ với $n \ge 1$. Vậy mỗi không gian phủ liên thông đường của đường tròn đẳng cấu với $\mathbb{R} \to S^1$ hoặc với $z \mapsto z^n$. Với $n \ge 2$, nhóm $\pi_1(\mathbb{R}P^n) = \mathbb{Z}/2$ có hai nhóm con, nên $\mathbb{R}P^n$ có hai không gian phủ liên thông đường: chính nó và $S^n$. Các nhóm con chỉ số $k$ trong $\pi_1(T^2) = \mathbb{Z}^2$ là các lưới con chỉ số $k$, và mỗi lưới con cho một mặt xuyến với một ánh xạ phủ $k$ lá tới $T^2$. Chẳng hạn dàn sinh bởi $(2, 0)$ và $(0, 3)$ cho ánh xạ $(x, y) \mapsto (2 x, 3 y)$ của mặt phẳng, đọc trên $\mathbb{R}^2 / \mathbb{Z}^2$, với $6$ lá (@exr:covr-torus-six).
:::

::: check chk:covr-classification
1. Không gian con $\{ (x, \sin(1/x)) : 0 < x \le 1 \} \cup (\{ 0 \} \times [-1, 1])$ của mặt phẳng có nửa địa phương đơn liên không? Nó có liên thông đường địa phương không?
2. Không gian thấu kính $L(6, 1)$ có bao nhiêu không gian phủ liên thông đường, sai khác đẳng cấu, và mỗi không gian có bao nhiêu lá?
3. Trong @fig:covr-galois, không gian phủ nào nằm giữa đường thẳng và ánh xạ $z \mapsto z^2$, và ánh xạ của nó tới đường tròn của $z \mapsto z^2$ là gì?
:::
