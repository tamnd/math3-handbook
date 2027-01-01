---
title: "Nhóm đồng luân và thớ hóa"
source: content/G11-characteristic-classes/01-classifying-spaces/07-clsp-homotopy-groups.md
source_hash: "b80e1998"
translator: agent
reviewed_by: ""
---

Mục 1.6 đã biến các phân thớ trên các mặt cầu thành các lớp ánh xạ từ các mặt cầu vào các nhóm. Để tính các lớp như vậy, ta cần các nhóm đồng luân bậc cao và dãy khớp của một thớ hóa. Mục này dựng cả hai từ việc nâng các phép đồng luân, và kết thúc với miền ổn định.

## Nhóm đồng luân

Gọi $I^n$ là hình lập phương $[0, 1]^n$ và $\partial I^n$ là biên của nó, với $I^0$ là một điểm và $\partial I^0 = \emptyset$.

::: definition def:clsp-homotopy-groups (Nhóm đồng luân) {lean="none: Mathlib có HomotopyGroup, được định nghĩa bằng các ánh xạ từ hình lập phương là hằng trên biên; chương này không dùng dạng Lean nào"}
Cho $X$ là một không gian với một điểm $x_0$, và cho $n \geq 0$. Tập $\pi_n(X, x_0)$ là tập các lớp đồng luân của các ánh xạ $f \colon I^n \to X$ với $f(\partial I^n) = x_0$, trong đó các phép đồng luân đi qua các ánh xạ như vậy. Khi $n = 0$, đó là tập các thành phần liên thông đường của $X$, với thành phần chứa $x_0$ là điểm gốc. Khi $n \geq 1$, tổng $f + g$ bằng $f(2 s_1, s_2, \dots, s_n)$ khi $s_1 \leq \tfrac12$ và bằng $g(2 s_1 - 1, s_2, \dots, s_n)$ khi $s_1 \geq \tfrac12$.
:::

Một ánh xạ $h \colon X \to Y$ với $h(x_0) = y_0$ cho $h_*[f] = [h f]$. Nếu hai ánh xạ như vậy đồng luân qua các ánh xạ biến $x_0$ thành $y_0$, thì chúng cho cùng một $h_*$. Một dãy ánh xạ giữa các tập có điểm gốc là *khớp* tại một vị trí nếu hai tập sau trùng nhau tại đó: ảnh của ánh xạ đi vào, và tập các phần tử mà ánh xạ đi ra biến thành điểm gốc.

::: proposition prop:clsp-group-laws (Các nhóm đồng luân là các nhóm) {lean="none: Mathlib có cấu trúc nhóm trên HomotopyGroup và tính giao hoán của nó khi n ít nhất bằng 2; chương này không dùng dạng Lean nào"}
Khi $n \geq 1$, phép cộng làm cho $\pi_n(X, x_0)$ thành một nhóm, với ánh xạ hằng là phần tử đơn vị, và mỗi $h_*$ là một đồng cấu. Khi $n = 1$, đây là nhóm của @def:fgrp-fundamental-group. Khi $n \geq 2$, nhóm này là abel.
:::

::: proof
Chứng minh của @thm:fgrp-group cho mỗi phép đồng luân dưới dạng hợp thành của các đường đi với một ánh xạ giữa các tham số. Dùng các công thức đó ở tọa độ thứ nhất, với $s_2, \dots, s_n$ là các tham số thêm. Chúng cho các luật nhóm, và các phép đồng luân giữ $\partial I^n$ tại $x_0$. Ánh xạ $h_*$ là một đồng cấu vì $h(f + g) = h f + h g$.

Cho $n \geq 2$, và gọi $f +_2 g$ là tổng theo tọa độ thứ hai. Tổng này cũng cho các luật nhóm, với cùng phần tử đơn vị $0$. Hai vế của $(f + g) +_2 (h + k) = (f +_2 h) + (g +_2 k)$ là cùng một ánh xạ, ánh xạ bằng $f, g, h, k$ trên bốn phần tư của hình vuông của hai tọa độ đầu. Cùng với $f \simeq f +_2 0$ và $g \simeq 0 +_2 g$, điều này cho $f + g \simeq (f + 0) +_2 (0 + g) \simeq f +_2 g$. Cùng với $f \simeq 0 +_2 f$ và $g \simeq g +_2 0$, nó cho $f + g \simeq (0 + g) +_2 (f + 0) \simeq g +_2 f \simeq g + f$.
:::

## Thớ hóa và dãy khớp

::: definition def:clsp-fibration (Thớ hóa) {lean="none: Mathlib có tính chất nâng đồng luân cho IsCoveringMap; chương này không dùng dạng Lean nào của thớ hóa"}
Cho $p \colon E \to B$ là một ánh xạ, $Z$ là một không gian và $A \subseteq Z$. Ánh xạ $p$ có *tính chất nâng đồng luân* đối với cặp $(Z, A)$ nếu điều sau đúng. Với mỗi ánh xạ $G \colon Z \times I \to B$ và mỗi ánh xạ $\tilde{G}$ trên $Z \times \{ 0 \} \cup A \times I$ thỏa mãn $p \tilde{G} = G$ ở đó, ánh xạ $\tilde{G}$ mở rộng được thành một ánh xạ trên $Z \times I$ với $p \tilde{G} = G$. Khi $A = \emptyset$, ta nói tính chất này đối với $Z$. Một *thớ hóa Hurewicz* có tính chất này đối với mọi không gian $Z$. Một *thớ hóa Serre* có nó đối với mọi hình lập phương $I^m$, $m \geq 0$.
:::

Một *phân thớ* với thớ $F$ là một ánh xạ $p \colon E \to B$ sao cho mỗi điểm của $B$ có một lân cận mở $U$ và một phép đồng phôi $p^{-1}(U) \to U \times F$ trên $U$. Một phân thớ vectơ là một ví dụ, và một ánh xạ phủ với thớ rời rạc cũng vậy.

::: lemma lem:clsp-lifting-cubes (Nâng trên các hình lập phương) {lean="none: Mathlib có tính chất nâng đồng luân cho IsCoveringMap, nhưng không có bổ đề này"}

1. Có một phép đồng phôi $\varphi$ từ $I^m \times I$ lên chính nó với $\varphi(I^m \times \{ 0 \}) = I^m \times \{ 0 \} \cup \partial I^m \times I$.
2. Nếu $p$ có tính chất nâng đồng luân đối với $Z \times I^m$, thì nó có tính chất này đối với cặp $(Z \times I^m, Z \times \partial I^m)$. Vậy một thớ hóa Serre có tính chất này đối với $(I^m, \partial I^m)$, và một thớ hóa Hurewicz có nó đối với $(Z \times I, Z \times \partial I)$.
3. Mỗi phân thớ là một thớ hóa Serre.
:::

::: proof
*Phần 1.* Khi $m = 0$, lấy $\varphi = \mathrm{id}$. Cho $m \geq 1$, đặt $Q = I^m \times I$, và gọi $c$ là tâm của nó. Một điểm $y$ của $\partial Q$ với $y - c = (a, b)$ và $a \neq 0$ bằng $c + (\omega, \tau) / (2 \max(1, |\tau|))$, với $\omega = a / \lVert a \rVert_\infty$ và $\tau = b / \lVert a \rVert_\infty$. Hai điểm có $a = 0$ là hai cực, và $\tau \to \pm \infty$ khi điểm tiến gần đến chúng. Cho $h$ đổi $\tau$ thành $\tau + 2$ và giữ cố định hai cực. Khi đó $h$ là một song ánh liên tục của không gian Hausdorff compact $\partial Q$. Cùng với cực dưới, mặt dưới là tập $\tau \leq -1$, và $I^m \times \{ 0 \} \cup \partial I^m \times I$ là tập $\tau \leq 1$. Đặt $\varphi(c + \lambda (y - c)) = c + \lambda (h(y) - c)$ với $y \in \partial Q$ và $\lambda \in I$. Ánh xạ $(y, \lambda) \mapsto c + \lambda (y - c)$ từ $\partial Q \times I$ lên $Q$ là ánh xạ đóng, nên nó là một ánh xạ thương, và $\varphi$ liên tục theo @thm:spq-quotient-universal. Nó là một song ánh của không gian Hausdorff compact $Q$, nên nó là một phép đồng phôi.

*Phần 2.* Cho $G$ là một ánh xạ trên $Z \times Q$, với một phép nâng $\tilde{G}$ cho trên $Z \times \varphi(I^m \times \{ 0 \})$. Ánh xạ $G (\mathrm{id} \times \varphi)$ có phép nâng $\tilde{G} (\mathrm{id} \times \varphi)$ trên $Z \times I^m \times \{ 0 \}$. Mở rộng nó thành một phép nâng $H$ trên $Z \times Q$. Khi đó $H (\mathrm{id} \times \varphi^{-1})$ là phép nâng ta cần.

*Phần 3.* Cho $G \colon I^m \times I \to B$ là một ánh xạ với một phép nâng tại thời điểm $0$. Không gian $I^m \times I$ là một không gian mêtric compact. Vậy có một số $N$ sao cho $G$ biến mỗi hình lập phương cạnh $1/N$ của lưới vào một tập mở $U$ mà trên đó $E$ là một tích $U \times F$. Ta nâng trên $I^m \times [j/N, (j+1)/N]$ bằng quy nạp theo $j$. Với $j$ cố định, ta nâng trên $C \times [j/N, (j+1)/N]$ cho các mặt $C$ của lưới trong $I^m$, bằng quy nạp theo số chiều $d$ của chúng. Phép nâng đã được cho trên $C \times \{ j/N \} \cup \partial C \times [j/N, (j+1)/N]$. Trên $U \times F$, một phép nâng là một cặp $(G, g)$. Theo phần 1 với $m = d$, sau một phép đổi tọa độ afin, ánh xạ $r = \varphi \circ \mathrm{pr} \circ \varphi^{-1}$ là một phép co rút lên tập này, trong đó $\mathrm{pr}(x, t) = (x, 0)$. Vậy $(G, g \circ r)$ mở rộng phép nâng. Hai mặt có số chiều $d$ gặp nhau theo các mặt có số chiều nhỏ hơn, nên các phép nâng trùng nhau ở đó.
:::

@fig:clsp-lifting cho thấy thứ tự của các bước này.

::: figure fig:clsp-lifting {fig=g11-clsp-lifting width=0.97}
Nâng trên một hình vuông $I^1 \times I$. Lưới có các hình vuông nhỏ, mỗi hình vuông được biến vào một tập mà trên đó phân thớ là một tích. Phép nâng được dựng theo từng dải thời gian. Trong mỗi dải, nó được dựng trước trên các đỉnh của lưới rồi trên các cạnh, mỗi lần từ các phần đã làm xong.
:::

Cho $p \colon E \to B$ là một thớ hóa Serre, $b_0 \in B$, $F = p^{-1}(b_0)$ và $e_0 \in F$. Trong $I^n$, gọi $T = I^{n-1} \times \{ 1 \}$ là mặt trên và $J = I^{n-1} \times \{ 0 \} \cup \partial I^{n-1} \times I$ là hợp của các mặt còn lại. Với $[f] \in \pi_n(B, b_0)$ và $n \geq 1$, phần 2 của @lem:clsp-lifting-cubes cho một phép nâng $\tilde{f} \colon I^n \to E$ của $f$ với $\tilde{f}(J) = e_0$. Phép nâng này biến $T$ vào $F$ và biến $\partial T$ thành $e_0$. Đặt $\partial [f] = [\tilde{f}|_T] \in \pi_{n-1}(F, e_0)$.

::: theorem thm:clsp-homotopy-sequence (Dãy khớp của một thớ hóa) {lean="none: Mathlib có HomotopyGroup; chương này không dùng dạng Lean nào của dãy này"}
Ánh xạ $\partial$ được định nghĩa tốt, và nó là một đồng cấu khi $n \geq 2$. Với phép bao hàm $i \colon F \to E$, dãy
$$ \cdots \to \pi_n(F) \xrightarrow{i_*} \pi_n(E) \xrightarrow{p_*} \pi_n(B) \xrightarrow{\partial} \pi_{n-1}(F) \to \cdots \to \pi_0(F) \xrightarrow{i_*} \pi_0(E) \xrightarrow{p_*} \pi_0(B) $$
là khớp tại mỗi vị trí từ $\pi_0(E)$ trở về bên trái. Nếu $B$ liên thông đường, thì $i_* \colon \pi_0(F) \to \pi_0(E)$ là toàn ánh.
:::

::: proof
*Được định nghĩa tốt.* Cho $f_u$ là một phép đồng luân giữa các ánh xạ từ $(I^n, \partial I^n)$ vào $(B, b_0)$, và cho $\tilde{f}_0, \tilde{f}_1$ là hai phép nâng như trên. Lấy $s_n$ làm thời gian và $(s_1, \dots, s_{n-1}, u)$ làm điểm của một hình lập phương. Khi đó phép nâng đã được cho tại thời điểm $0$ và trên biên của hình lập phương này, bởi $e_0$ và bởi $\tilde{f}_0, \tilde{f}_1$. Phần 2 của @lem:clsp-lifting-cubes mở rộng nó. Tại thời điểm $1$, nó là một phép đồng luân trong $F$ từ $\tilde{f}_0|_T$ đến $\tilde{f}_1|_T$. Khi $n \geq 2$, tọa độ thứ nhất không phải là thời gian, nên $\tilde{f} + \tilde{g}$ là một phép nâng của $f + g$.

*Tại $\pi_n(E)$.* Ánh xạ $p i$ là hằng. Ngược lại, cho $g$ đại diện cho một phần tử của $\pi_n(E)$, và cho $G$ là một phép đồng luân từ $p g$ đến $b_0$ giữ $\partial I^n$ tại $b_0$. Nâng $G$ với phép nâng $g$ tại thời điểm $0$ và $e_0$ trên $\partial I^n \times I$. Tại thời điểm $1$, phép nâng nằm trong $F$, và nó đồng luân với $g$. Khi $n = 0$, nâng một đường đi từ $p(g)$ đến $b_0$.

*Tại $\pi_n(B)$, $n \geq 1$.* Nếu $f = p g$, thì $g$ là một phép nâng với $g(J) = e_0$, nên $\partial [f] = [g|_T] = 0$. Ngược lại, cho $H$ là một phép đồng luân trong $F$ từ $\tilde{f}|_T$ đến $e_0$ giữ $\partial T$ tại $e_0$. Đặt $\tilde{f}$ trên $I^{n-1} \times [0, \tfrac12]$ và $H$ trên $I^{n-1} \times [\tfrac12, 1]$, mỗi ánh xạ theo thời gian riêng của nó. Ánh xạ này biến $\partial I^n$ thành $e_0$, và ảnh của nó qua $p$ là $f$ nối tiếp bởi hằng $b_0$, ánh xạ này đồng luân với $f$.

*Tại $\pi_{n-1}(F)$, $n \geq 1$.* Bản thân phép nâng $\tilde{f}$ là một phép đồng luân trong $E$ từ $e_0$ đến $\tilde{f}|_T$ giữ $\partial T$ tại $e_0$, nên $i_* \partial = 0$. Ngược lại, cho $H \colon I^n \to E$ là một phép đồng luân như vậy từ $e_0$ đến một ánh xạ $g$ vào $F$. Khi đó $p H$ đại diện cho một phần tử của $\pi_n(B)$, và $H$ là một phép nâng của nó với $H(J) = e_0$, nên $\partial [p H] = [g]$.

Nếu $B$ liên thông đường và $e \in E$, thì một phép nâng của một đường đi từ $p(e)$ đến $b_0$ nối $e$ với một điểm của $F$.
:::

Ở cuối dãy, các tập không nhất thiết là nhóm. Tính khớp tại $\pi_0(E)$ nói rằng một thành phần liên thông đường của $E$ nằm trên thành phần chứa $b_0$ khi và chỉ khi nó gặp $F$. Tính khớp tại $\pi_0(F)$ nói rằng ảnh của $\partial \colon \pi_1(B) \to \pi_0(F)$ gồm đúng các thành phần của $F$ nằm trong thành phần chứa $e_0$ của $E$.

Gọi $Y^I$ là không gian các đường đi trong $Y$, với tôpô compact-mở của @def:fsp-compact-open. Theo @thm:fsp-exponential-law, vì $I$ là Hausdorff compact, một ánh xạ $Z \to Y^I$ liên tục khi và chỉ khi ánh xạ $(z, t) \mapsto w_z(t)$ trên $Z \times I$ liên tục.

::: proposition prop:clsp-path-fibration (Mỗi ánh xạ là một thớ hóa sai khác đồng luân) {lean="none: Mathlib có ContinuousMap.compactOpen và Path, nhưng không có phát biểu này"}
Cho $f \colon X \to Y$ là một ánh xạ, đặt $P_f = \{ (x, w) \in X \times Y^I : w(0) = f(x) \}$, và đặt $p(x, w) = w(1)$.

1. Ánh xạ $p \colon P_f \to Y$ là một thớ hóa Hurewicz.
2. Đặt $j(x) = (x, c_{f(x)})$, với $c_y$ là đường đi hằng, và đặt $r(x, w) = x$. Khi đó $r j = \mathrm{id}$, $p j = f$, và $j r \simeq \mathrm{id}$ qua một phép đồng luân giữ cố định mỗi điểm $(x, c_{f(x)})$.
3. Thớ trên $y_0$ là *thớ đồng luân* $F_f = \{ (x, w) : w(0) = f(x), \ w(1) = y_0 \}$. Khi $X$ là một điểm với $f(X) = y_0$, không gian $P_f$ là không gian đường $PY$ gồm các đường đi xuất phát từ $y_0$. Không gian này co rút được, và thớ là không gian vòng $\Omega Y$ gồm các vòng tại $y_0$.
:::

::: proof
*Phần 1.* Cho $G \colon Z \times I \to Y$ là một ánh xạ và $z \mapsto (x(z), w_z)$ là một phép nâng của $G_0$. Đặt $\tilde{G}(z, s) = (x(z), w_{z, s})$, trong đó $w_{z, s}(t) = w_z((1 + s) t)$ khi $(1 + s) t \leq 1$ và $w_{z, s}(t) = G(z, (1 + s) t - 1)$ khi $(1 + s) t \geq 1$. Hai công thức trùng nhau tại những nơi $(1 + s) t = 1$, vì $w_z(1) = G(z, 0)$. Chúng liên tục theo $(z, s, t)$, nên $\tilde{G}$ liên tục. Ngoài ra $w_{z, 0} = w_z$ và $w_{z, s}(1) = G(z, s)$.

*Phần 2.* Phép đồng luân $((x, w), u) \mapsto (x, w_u)$ với $w_u(t) = w(u t)$ nối $j r$ với ánh xạ đồng nhất, và nó giữ cố định mỗi điểm $(x, c_{f(x)})$. *Phần 3* suy ra từ phần 2.
:::

Với $A \subseteq X$ chứa $x_0$, gọi $i \colon A \to X$ là phép bao hàm, và lấy $(x_0, c_{x_0})$ làm điểm gốc của thớ đồng luân $F_i$ của nó trên $x_0$.

::: definition def:clsp-relative-groups (Nhóm đồng luân tương đối) {lean="none: Mathlib có HomotopyGroup; chương này không dùng dạng Lean nào của các nhóm tương đối"}
Với $n \geq 1$, đặt $\pi_n(X, A, x_0) = \pi_{n-1}(F_i, (x_0, c_{x_0}))$.
:::

Theo @prop:clsp-group-laws, đây là một nhóm khi $n \geq 2$ và là nhóm abel khi $n \geq 3$. Theo @thm:fsp-exponential-law, một phần tử là lớp của một ánh xạ $g \colon I^n \to X$ với $g(I^{n-1} \times \{ 0 \}) \subseteq A$ và $g(J') = x_0$, trong đó $J'$ là hợp của các mặt còn lại. Các phép đồng luân đi qua các ánh xạ như vậy.

::: corollary cor:clsp-pair-sequence (Dãy khớp của một cặp) {lean="none: Mathlib có HomotopyGroup; chương này không dùng dạng Lean nào của dãy này"}
Dãy
$$ \cdots \to \pi_n(A) \xrightarrow{i_*} \pi_n(X) \to \pi_n(X, A) \to \pi_{n-1}(A) \to \cdots \to \pi_0(A) \xrightarrow{i_*} \pi_0(X) $$
là khớp tại mỗi vị trí trừ vị trí cuối. Ở đây $\pi_n(X) \to \pi_n(X, A)$ xem một ánh xạ từ $(I^n, \partial I^n)$ như một ánh xạ thuộc loại mới này, và $\pi_n(X, A) \to \pi_{n-1}(A)$ thu hẹp $g$ lên mặt $s_n = 0$.
:::

::: proof
Áp dụng @thm:clsp-homotopy-sequence cho thớ hóa Hurewicz $p \colon P_i \to X$ của @prop:clsp-path-fibration, với thớ $F_i$. Theo phần 2 của mệnh đề đó, $j_*$ và $r_*$ là hai song ánh ngược nhau giữa $\pi_n(A)$ và $\pi_n(P_i)$, vì phép đồng luân giữ cố định điểm gốc. Vì $p j = i$, ánh xạ $p_*$ trở thành $i_*$. Phép bao hàm của $F_i$ nối tiếp bởi $r$ biến $(a, w)$ thành $a = w(0)$, tức là phép thu hẹp lên mặt $s_n = 0$. Với $f$ trong $\pi_n(X)$, phép nâng $\tilde{f}(s', u) = (x_0, t \mapsto f(s', u t))$ bằng $(x_0, c_{x_0})$ trên $J$. Vậy $\partial [f]$ là lớp của $s' \mapsto (x_0, t \mapsto f(s', t))$, và đó là bản thân $f$ xem như một ánh xạ thuộc loại mới.
:::

::: lemma lem:clsp-fibre-disc (Thớ hóa trên các ánh xạ đồng luân) {lean="none: Mathlib có ContinuousMap.Homotopic, nhưng không có bổ đề này"}
Cho $p \colon E \to B$ là một thớ hóa Hurewicz.

1. Nếu $f_0 \simeq f_1 \colon Z \to B$, thì $f_0^* E$ và $f_1^* E$ tương đương đồng luân thớ: có các ánh xạ trên $Z$ theo cả hai chiều sao cho các hợp thành của chúng đồng luân với các ánh xạ đồng nhất qua các ánh xạ trên $Z$.
2. Nếu $B$ co rút được và $F = p^{-1}(b_0)$, thì $E$ tương đương đồng luân thớ với $B \times F$.
3. Cho $A \subseteq U \subseteq B$, và cho $D \colon U \times I \to U$ là một phép đồng luân với $D_0 = \mathrm{id}$, $D_1(U) \subseteq A$ và $D_t(A) \subseteq A$ với mọi $t$. Khi đó phép bao hàm $p^{-1}(A) \to p^{-1}(U)$ là một tương đương đồng luân.
:::

::: proof
*Phần 1.* Việc nâng $f \circ G$ trong $E$ cho thấy một phân thớ kéo lùi của $p$ là một thớ hóa Hurewicz. Vậy cho $p \colon E \to Z \times I$ là một thớ hóa như vậy, với $q = \mathrm{pr}_Z \circ p$ và $E_s = p^{-1}(Z \times \{ s \})$. Nâng $(e, t) \mapsto (q(e), t)$ trên $E_0 \times I$, bắt đầu bằng phép bao hàm, thành $\Lambda$, và đặt $L = \Lambda_1 \colon E_0 \to E_1$. Nâng $(e, t) \mapsto (q(e), 1 - t)$ trên $E_1 \times I$ thành $\Lambda'$, và đặt $M = \Lambda'_1$. Bây giờ nâng $K(e, u, t) = (q(e), (1 - u)(1 - |2t - 1|))$ trên $E_0 \times I \times I$, với thời gian $t$. Tại $t = 0$ và tại $u = 1$, phép nâng là $e$. Tại $u = 0$, nó là $\Lambda(e, 2t)$ rồi đến $\Lambda'(L(e), 2t - 1)$. Phần 2 của @lem:clsp-lifting-cubes cho phép nâng, và tại $t = 1$ nó là một phép đồng luân trên $Z$ từ $M L$ đến ánh xạ đồng nhất. Tương tự, $L M \simeq \mathrm{id}$ trên $Z$.

*Phần 2.* Áp dụng phần 1 cho ánh xạ đồng nhất của $B$ và ánh xạ hằng $b_0$, có các phân thớ kéo lùi là $E$ và $B \times F$.

*Phần 3.* Ánh xạ $p^{-1}(U) \to U$ là một thớ hóa Hurewicz. Nâng $D \circ (p \times \mathrm{id})$ thành $\tilde{D}$ trên $p^{-1}(U) \times I$ với $\tilde{D}_0 = \mathrm{id}$. Khi đó $\tilde{D}_1$ lấy giá trị trong $p^{-1}(A)$, và $\tilde{D}$ là một phép đồng luân từ ánh xạ đồng nhất đến $\tilde{D}_1$. Vì $D_t(A) \subseteq A$, các ánh xạ $\tilde{D}_t$ giữ $p^{-1}(A)$ trong chính nó. Vậy $\tilde{D}_1$ là một nghịch đảo đồng luân của phép bao hàm.
:::

## Miền ổn định

Ta dùng $\pi_i(S^m) = 0$ với $1 \leq i < m$. Một ánh xạ từ $(I^i, \partial I^i)$ vào $(S^m, x_0)$ là một ánh xạ từ thương $I^i / \partial I^i \cong S^i$ biến điểm $\partial I^i$ thành $x_0$. Cho $S^i$ và $S^m$ cấu trúc ô gồm một điểm và một ô nữa. Theo @thm:cell-approximation, một ánh xạ biến điểm thành điểm thì đồng luân, qua một phép đồng luân giữ cố định điểm đó, với một ánh xạ tế bào. Một ánh xạ tế bào biến $S^i$ vào khung $i$ chiều của $S^m$, và khung này là một điểm. Gọi $G(k)$ là $\mathrm{O}(k)$ hoặc $\mathrm{U}(k)$, được nhúng vào $G(k + 1)$ bởi $A \mapsto A \oplus 1$.

::: proposition prop:clsp-stable-groups (Đồng luân ổn định của các nhóm cổ điển) {lean="none: Mathlib có Matrix.unitaryGroup và HomotopyGroup, nhưng không có phát biểu này"}
Cho $i \geq 1$. Ánh xạ $\pi_i(\mathrm{O}(k)) \to \pi_i(\mathrm{O}(k + 1))$ là một đẳng cấu khi $i < k - 1$ và là toàn ánh khi $i = k - 1$. Ánh xạ $\pi_i(\mathrm{U}(k)) \to \pi_i(\mathrm{U}(k + 1))$ là một đẳng cấu khi $i < 2k$ và là toàn ánh khi $i = 2k$.
:::

::: proof
Gọi $S$ là mặt cầu đơn vị của $\mathbb{F}^{k+1}$, và đặt $q(A) = A \mathbf{e}_{k+1}$. Với $w \in S$, chọn $A_w \in G(k + 1)$ với $A_w \mathbf{e}_{k+1} = w$. Trên $U_w = \{ v \in S : \operatorname{Re} \langle w, v \rangle > 0 \}$, ánh xạ $\sigma(v) = T(w, v) A_w$ của Mục 1.6 thỏa mãn $q \sigma(v) = v$. Một ma trận giữ cố định $\mathbf{e}_{k+1}$ có dạng $B \oplus 1$ với $B \in G(k)$. Vậy $A \mapsto (q(A), \sigma(q(A))^{-1} A)$ là một phép đồng phôi từ $q^{-1}(U_w)$ lên $U_w \times G(k)$, với nghịch đảo $(v, B) \mapsto \sigma(v) B$. Vậy $q$ là một phân thớ với thớ $G(k)$ trên $\mathbf{e}_{k+1}$. Theo @lem:clsp-lifting-cubes và @thm:clsp-homotopy-sequence, dãy
$$ \pi_{i+1}(S) \to \pi_i(G(k)) \to \pi_i(G(k + 1)) \to \pi_i(S) $$
là khớp, và nó gồm các nhóm. Mặt cầu $S$ là $S^k$ hoặc $S^{2k+1}$. Ánh xạ ở giữa là toàn ánh nếu $\pi_i(S) = 0$, và là đơn ánh nếu $\pi_{i+1}(S) = 0$.
:::

Khi $i = 0$, nhóm $\mathrm{U}(k)$ liên thông đường và $\mathrm{O}(k)$ có hai thành phần $\det = \pm 1$, theo @lem:clsp-groups. Vì $I^i$ liên thông đường, ta có $\pi_i(\mathrm{O}(k), I) = \pi_i(SO(k), I)$ với $i \geq 1$.

::: example ex:clsp-s3-bundles (Phân thớ trên mặt cầu $S^3$)
Theo @thm:clsp-clutching, chúng là các lớp ánh xạ $S^2 \to \mathrm{U}(k)$ hoặc $S^2 \to SO(k)$. Nhận xét sau @lem:clsp-groups, với $S^2$ thay cho $S^1$, biến các lớp này thành các phần tử của $\pi_2$. Một phủ là một phân thớ với thớ rời rạc. Vậy @thm:clsp-homotopy-sequence, áp dụng với $\mathbb{R} \to S^1$, cho $\pi_2(\mathrm{U}(1)) = \pi_2(SO(2)) = 0$, và áp dụng với phủ $S^3 \to SO(3)$ của @prop:covr-so3, nó cho $\pi_2(SO(3)) \cong \pi_2(S^3) = 0$. Theo @prop:clsp-stable-groups, $\pi_2(\mathrm{U}(k)) = 0$ và $\pi_2(SO(k)) = 0$ với mọi $k$. Vậy mỗi phân thớ phức và mỗi phân thớ thực có định hướng trên $S^3$ đều tầm thường.
:::

::: proposition prop:clsp-stable-range (Phân thớ trong miền ổn định) {lean="none: Mathlib có Topology.CWComplex và VectorBundle, nhưng không có phát biểu này"}
Cho $X$ là một phức CW có số chiều $d$, và cho $E$ và $E'$ là hai phân thớ hạng $k$ trên $X$.

1. Nếu $d < k$ với phân thớ thực, hoặc $d < 2k$ với phân thớ phức, thì $E \cong E_1 \oplus \varepsilon^1$ với một phân thớ $E_1$ nào đó.
2. Nếu $d < k$ với phân thớ thực, hoặc $d \leq 2k$ với phân thớ phức, thì $E \oplus \varepsilon^1 \cong E' \oplus \varepsilon^1$ kéo theo $E \cong E'$.
:::

::: proof
*Kế hoạch.* Ta dựng một lát cắt gồm các vectơ đơn vị theo từng ô. Vật cản trên mỗi ô là một ánh xạ từ một mặt cầu vào một mặt cầu có số chiều lớn hơn.

*Mở rộng trên một ô.* Cho $C$ là $D^n$ hoặc $D^n \times I$, một tập lồi compact với tâm $c$. Cho $G$ là một phân thớ hạng $r$ trên $C$ với một mêtric. Theo @cor:clsp-homotopy-equivalence và quá trình Gram-Schmidt, nó có một khung trực chuẩn. Vậy một lát cắt $s$ gồm các vectơ đơn vị trên $\partial C$ là một ánh xạ từ $\partial C$ vào mặt cầu đơn vị $S$ của $\mathbb{F}^r$. Miền xác định của nó là một mặt cầu có số chiều $n - 1$ hoặc $n$. Nếu số chiều này nhỏ hơn $\dim S$, thì @cor:cell-spheres-homotopy cho một phép đồng luân $H$ từ $s$ đến một ánh xạ hằng. Khi đó $c + \lambda (y - c) \mapsto H(y, 1 - \lambda)$ mở rộng $s$ lên $C$, và nó liên tục như trong chứng minh của @lem:clsp-lifting-cubes. Khi $C = D^0$, lấy một vectơ đơn vị bất kỳ.

*Phần 1.* Chọn một mêtric trên $E$ (@prop:clsp-metric). Dựng một lát cắt $s$ gồm các vectơ đơn vị trên các khung $n$ chiều $X^n$, $n \leq d$, qua các ánh xạ đặc trưng $\Phi_\alpha \colon D^n \to X$. Ở đây $\dim S - (n - 1)$ bằng $k - n > 0$ hoặc $2k - n > 0$. Lát cắt trên $X^n$ liên tục theo phần 3 của @lem:cw-topology. Ánh xạ $(x, t) \mapsto t s(x)$ là một đẳng cấu từ $\varepsilon^1$ lên ảnh của nó. Như trong chứng minh của @prop:clsp-complement, ảnh này là một phân thớ con. Khi đó phần 3 của @prop:clsp-metric cho $E \cong \varepsilon^1 \oplus E_1$.

*Phần 2.* Cho $u \colon E \oplus \varepsilon^1 \to E' \oplus \varepsilon^1$ là một đẳng cấu, và trang bị cho $E' \oplus \varepsilon^1$ mêtric tổng của một mêtric trên $E'$ và mêtric chính tắc. Các lát cắt $s_1 = (0, 1)$ và $s_0 = u(0, 1) / |u(0, 1)|$ cho một lát cắt trên $X \times \{ 0, 1 \}$ của phân thớ kéo lùi lên $X \times I$. Mở rộng nó trên các tập $\Phi_\alpha(D^n) \times I$, với $C = D^n \times I$. Ở đây $\dim S - n$ bằng $k - n > 0$ hoặc $2k + 1 - n > 0$. Theo @thm:fsp-exponential-law và phần 3 của @lem:cw-topology, một ánh xạ trên $X \times I$ là liên tục nếu nó liên tục trên mỗi $D^n \times I$. Như trong phần 1, phần bù trực giao $s^\perp$ là một phân thớ trên $X \times I$. Không gian $X$ là paracompact Hausdorff theo @prop:clsp-cw-paracompact, nên phần 2 của @thm:clsp-homotopy cho $s_0^\perp \cong s_1^\perp = E'$. Phân thớ $u^{-1}(s_0^\perp)$ gặp $0 \oplus \varepsilon^1 = u^{-1}(\operatorname{span} s_0)$ chỉ tại $0$. Vậy phép chiếu lên $E$ là đơn ánh trên mỗi thớ của nó, và nó là một đẳng cấu lên $E$ theo @lem:vbd-fibrewise-iso. Do đó $E \cong s_0^\perp \cong E'$.
:::

::: check chk:clsp-homotopy-groups

1. Với phủ $\mathbb{R} \to S^1$ có thớ $\mathbb{Z}$ trên $1$, ánh xạ $\partial \colon \pi_1(S^1) \to \pi_0(\mathbb{Z})$ chạm tới những phần tử nào của $\pi_0(\mathbb{Z})$?
2. Trong chứng minh của @prop:clsp-stable-groups, điều kiện $\operatorname{Re} \langle w, v \rangle > 0$ được dùng ở đâu?
3. Vì sao phần 2 của @prop:clsp-stable-range cho phép $d = 2k$ với phân thớ phức, còn phần 1 thì không?
:::
