---
title: "Định lý cấu trúc"
source: content/G17-geometric-group-theory/06-bass-serre-theory/05-bsth-structure.md
source_hash: "370919e0"
translator: agent
reviewed_by: ""
---

Một đồ thị các nhóm cho một nhóm và một cây. Bây giờ ta bắt đầu với một nhóm tác động lên một cây, và từ đó đọc ra đồ thị các nhóm.

## Từ cây trở lại nhóm

Cho $G$ tác động không đảo cạnh lên một cây $T$, với các hướng được $G$ bảo toàn. Đặt $Y = G \backslash T$. Ta chọn ba thứ.

- *Các đỉnh.* Cho $T_0$ là một cây con như trong @lem:bsth-lift. Ảnh $Y_0$ của nó là một cây tối đại của $Y$. Với một đỉnh $v$ của $Y$, gọi $\tilde{v}$ là đỉnh của $T_0$ nằm trên nó, và $G_v$ là nhóm con ổn định của $\tilde{v}$.
- *Các cạnh.* Với một cạnh $e$ của $Y$, chọn một cạnh $\tilde{e}$ của $T$ nằm trên nó và bắt đầu trong $T_0$. Với $e$ trong $Y_0$, ta lấy cạnh nằm trong $T_0$. Gọi $G_e$ là nhóm con ổn định của $\tilde{e}$.
- *Các phần tử.* Điểm cuối của $\tilde{e}$ nằm trong quỹ đạo của $\tilde{w}$ với $w = e_+$. Chọn $t_e \in G$ sao cho điểm cuối này là $t_e\tilde{w}$, với $t_e = 1$ khi $e$ nằm trong $Y_0$.

Nhóm $G_e$ cố định điểm đầu của $\tilde{e}$, nên ta có thể lấy $\alpha_e \colon G_e \to G_{e_-}$ là phép nhúng chính tắc. Nó cũng cố định $t_e\tilde{w}$, nên $\omega_e(c) = t_e^{-1}ct_e$ nằm trong $G_{e_+}$. Đây là một đồ thị các nhóm $(\mathcal{G}, Y)$, và các quan hệ @eq:bsth-relations đúng trong $G$. Vậy có một đồng cấu $\Phi \colon \pi_1(\mathcal{G}, Y_0) \to G$ là phép nhúng chính tắc trên mỗi $G_v$ và đưa chữ cái $t_e$ đến phần tử $t_e$.

::: theorem thm:bsth-structure (Định lý cấu trúc) {lean="none: Mathlib has no graphs of groups"}
Ánh xạ $\Phi$ là một đẳng cấu, và $T$ đẳng cấu với cây Bass-Serre $T(\mathcal{G})$. Nói riêng, nếu $G \backslash T$ là một cạnh $e$ có hai đầu mút khác nhau, thì $G = G_{e_-} *_{G_e} G_{e_+}$. Nếu nó là một khuyên, thì $G$ là một mở rộng HNN của $G_v$.
:::

::: proof
Ta viết $\pi$ cho $\pi_1(\mathcal{G}, Y_0)$, và định nghĩa một ánh xạ $f \colon T(\mathcal{G}) \to T$ bởi $xG_v \mapsto \Phi(x)\tilde{v}$ và $x\alpha_e(G_e) \mapsto \Phi(x)\tilde{e}$. Nó được xác định tốt và bảo toàn các điểm đầu. Nó bảo toàn các điểm cuối, vì $xt_eG_{e_+}$ được đưa đến $\Phi(x)t_e\tilde{w}$, điểm cuối của $\Phi(x)\tilde{e}$. Ngoài ra, $f(xy) = \Phi(x)f(y)$ với $x \in \pi$.

*Ánh xạ $f$ là đơn ánh.* Theo @lem:bsth-local, chỉ cần xét các cạnh tại một đỉnh, và ta có thể lấy đỉnh $G_v$. Hai cạnh bắt đầu tại đó là $g\alpha_e(G_e)$ và $g'\alpha_{e'}(G_{e'})$ với $g, g' \in G_v$. Nếu $g\tilde{e} = g'\tilde{e}'$, thì $e = e'$ và $g^{-1}g' \in G_e$, nên hai cạnh bằng nhau. Hai cạnh kết thúc tại đó là $gt_e^{-1}\alpha_e(G_e)$ và $g't_{e'}^{-1}\alpha_{e'}(G_{e'})$ với $g, g' \in G_v$. Nếu chúng có cùng ảnh, thì $e = e'$ và $t_eg^{-1}g't_e^{-1} \in G_e$. Vậy $g^{-1}g' \in \omega_e(G_e)$, và một lần nữa hai cạnh bằng nhau.

*Ánh xạ $f$ là toàn ánh.* Giả sử không phải như vậy. Ảnh chứa $T_0$, nên có một cạnh $d$ của $T$ không nằm trong ảnh nhưng có một đầu mút nằm trong ảnh. Sau khi tịnh tiến bởi một phần tử của $\Phi(\pi)$, đầu mút này là $\tilde{v} \in T_0$. Viết $d = g\tilde{e}$ với $g \in G$. Nếu $d$ bắt đầu tại $\tilde{v}$, thì $\tilde{e}$ cũng bắt đầu tại $\tilde{v}$, và $g \in G_v \subseteq \Phi(\pi)$. Nếu $d$ kết thúc tại $\tilde{v} = gt_e\tilde{w}$, thì $\tilde{w} = \tilde{v}$ và $gt_e \in G_v$. Vậy một lần nữa $g \in \Phi(\pi)$. Trong cả hai trường hợp, $d$ nằm trong ảnh, mâu thuẫn.

*Ánh xạ $\Phi$ là một đẳng cấu.* Với $g \in G$, đỉnh $g\tilde{v}$ là $f(xG_v) = \Phi(x)\tilde{v}$ với một $x \in \pi$ nào đó. Vậy $g \in \Phi(x)G_v \subseteq \Phi(\pi)$. Nếu $\Phi(x) = 1$, thì $f(xG_v) = \tilde{v} = f(G_v)$, nên $x \in G_v$. Trên $G_v$, ánh xạ $\Phi$ là đơn ánh, nên $x = 1$.
:::

Nếu mọi nhóm con ổn định đều tầm thường, thì đây là @thm:bsth-free. Định lý này cũng mô tả các nhóm con.

::: corollary cor:bsth-subgroups (Các nhóm con) {lean="none: Mathlib has no graphs of groups"}
Cho $G = \pi_1(\mathcal{G})$, và cho $H \leq G$. Khi đó $H$ là nhóm cơ bản của một đồ thị các nhóm, trong đó các nhóm đỉnh có dạng $H \cap gG_vg^{-1}$ và các nhóm cạnh có dạng $H \cap g\alpha_e(G_e)g^{-1}$. Nếu $H \cap gG_vg^{-1} = 1$ với mọi $g$ và mọi $v$, thì $H$ là tự do.
:::

::: proof
Nhóm $H$ tác động lên $T(\mathcal{G})$, và đây là các nhóm con ổn định. Khẳng định cuối cùng là @thm:bsth-free.
:::

## Các nhóm hữu hạn

::: proposition prop:bsth-finite (Các nhóm hữu hạn cố định một đỉnh) {lean="none: Mathlib has no actions on trees"}
Một nhóm hữu hạn tác động không đảo cạnh lên một cây thì cố định một đỉnh. Vậy mỗi nhóm con hữu hạn của $\pi_1(\mathcal{G})$ nằm trong một liên hợp của một nhóm đỉnh.
:::

::: proof
Lấy một đỉnh $v$. Các đường đi rút gọn giữa các điểm của quỹ đạo của nó tạo thành một cây con hữu hạn được nhóm bảo toàn. Bỏ mọi đỉnh bậc $1$ cùng với các cạnh của chúng, và lặp lại việc này chừng nào còn ít nhất ba đỉnh. Nhóm bảo toàn mỗi cây trong số này. Cuối cùng còn lại một đỉnh hoặc một cạnh. Vì tác động không đảo cạnh, có một đỉnh được cố định.
:::

Chẳng hạn, một phần tử có cấp hữu hạn trong $\mathbb{Z}/2 * \mathbb{Z}/3$ là liên hợp của một lũy thừa của $s$ hoặc của $u$. Và một đồ thị các nhóm không xoắn có nhóm cơ bản không xoắn.

## Tích tự do

::: theorem thm:bsth-kurosh (Định lý Kurosh về nhóm con) {lean="none: Mathlib has no theorem on the subgroups of a free product"}
Cho $G$ là tích tự do của các nhóm $G_i$, $i \in I$, và cho $H \leq G$. Với mỗi $i$, cho $R_i$ là một tập đại diện của các lớp kề kép $HgG_i$, với $1 \in R_i$. Khi đó có một nhóm con tự do $F_0 \leq H$ sao cho $H$ là tích tự do của $F_0$ và của các liên hợp trong $H$ của các nhóm $H \cap gG_ig^{-1}$ với $i \in I$ và $g \in R_i$. Ta có thể sắp xếp để chính các nhóm $H \cap G_i$ nằm trong số các nhân tử.
:::

::: proof
Nhóm $G$ là nhóm cơ bản của đồ thị các nhóm sau. Một tâm với nhóm tầm thường được nối với một đỉnh cho mỗi $i$, với nhóm $G_i$. Mọi nhóm cạnh đều tầm thường. Gọi $T$ là cây của nó, và gọi $c$ là đỉnh nằm trên tâm và được nối với mọi đỉnh $G_i$.

Ta áp dụng @thm:bsth-structure cho tác động của $H$ lên $T$. Mọi nhóm cạnh đều tầm thường, nên các quan hệ duy nhất là $t_e = 1$ với các cạnh của cây tối đại. Vậy $H$ là tích tự do của các nhóm đỉnh và của nhóm tự do $F_0$ trên các chữ cái $t_e$ còn lại. Các nhóm đỉnh là các nhóm con ổn định của các đỉnh của $T_0$. Với các ảnh tịnh tiến của $c$, chúng tầm thường. Đỉnh $gG_i$ có nhóm con ổn định $H \cap gG_ig^{-1}$. Hai đỉnh $gG_i$ và $g'G_i$ nằm trong cùng một quỹ đạo của $H$ khi và chỉ khi $HgG_i = Hg'G_i$, và khi đó các nhóm con ổn định của chúng liên hợp với nhau trong $H$.

Các đỉnh $G_i$ nằm trong các quỹ đạo khác nhau, và $c$ nối chúng. Vậy các đỉnh này cùng với $c$ tạo thành một cây con chứa không quá một đỉnh của mỗi quỹ đạo, và ta có thể chọn $T_0$ sao cho nó chứa cây con này.
:::

Đây là **định lý Kurosh về nhóm con**. Chẳng hạn, cho $H$ là hạt nhân của ánh xạ $\mathbb{Z}/2 * \mathbb{Z}/3 \to \mathbb{Z}/2 \times \mathbb{Z}/3$. Ánh xạ này là đơn ánh trên cả hai nhân tử, nên $H$ chỉ có phần tử chung $1$ với mỗi liên hợp của chúng. Vậy $H$ là tự do.

::: check chk:bsth-structure
1. Cho $G$ tác động lên một cây với một quỹ đạo đỉnh và hai quỹ đạo cạnh, và giả sử các nhóm con ổn định của các cạnh đều tầm thường. Nhóm $G$ có dạng nào?
2. Xét ánh xạ $\mathbb{Z}/2 * \mathbb{Z}/2 * \mathbb{Z}/2 \to \mathbb{Z}/2$ đơn ánh trên mỗi nhân tử, và gọi $H$ là hạt nhân của nó. Nhóm $H$ là nhóm nào?
3. Nhóm $\mathbb{Z}^2$ có là một nhóm con của một tích tự do của các nhóm hữu hạn không?
:::
