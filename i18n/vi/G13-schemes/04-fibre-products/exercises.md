---
title: "Bài tập"
source: content/G13-schemes/04-fibre-products/exercises.md
source_hash: "5d32b3ef"
translator: agent
reviewed_by: ""
---

::: exercise exr:fpr-quadratic-fibres {level=1}
Tìm các thớ của $\operatorname{Spec}\mathbb{Z}[x]/(x^2 - 3)$ trên $2$, $3$, $5$, $11$ và $13$. Cho biết các điểm, các trường thặng dư và các bội của chúng.
:::

::: exercise exr:fpr-characteristics {level=1}
Chứng tỏ rằng $\operatorname{Spec}\mathbb{Q} \times_{\mathbb{Z}} \operatorname{Spec}\mathbb{F}_p = \varnothing$, một lần bằng các điểm và một lần bằng các vành.
:::

::: exercise exr:fpr-basic-intersection {level=1}
Cho $X = \operatorname{Spec} A$ và $f, g \in A$. Tìm $D(f) \times_X D(g)$ từ tích tensor, và so sánh nó với $D(f) \cap D(g)$.
:::

::: exercise exr:fpr-gaussian-field {level=1}
Lược đồ $\operatorname{Spec}\mathbb{C} \times_{\mathbb{Q}} \operatorname{Spec}\mathbb{Q}(i)$ có bao nhiêu điểm? Tìm các trường thặng dư của chúng.
:::

::: exercise exr:fpr-sum-ideals {level=2}
1. Cho $Z = \operatorname{Spec} A/I$ và $Z' = \operatorname{Spec} A/J$ trong $X = \operatorname{Spec} A$. Chứng tỏ rằng $Z \times_X Z' = \operatorname{Spec} A/(I + J)$.
2. Iđêan $I \cap J$ xác định một lược đồ con đóng, gọi là *hợp* của $Z$ và $Z'$. Chứng tỏ rằng nó là ảnh theo nghĩa lược đồ của hợp rời $Z \sqcup Z' \to X$.
3. Trong $\mathbb{A}^2_k$ cho $L_1$, $L_2$ và $D$ là các đường thẳng $x = 0$, $y = 0$ và $x = y$. Lấy giao của $D$ với hợp của $L_1$ và $L_2$, rồi lấy hợp của $D \cap L_1$ và $D \cap L_2$. So sánh hai lược đồ con này.
:::

::: exercise exr:fpr-graph {level=2}
Cho $u, v : X \to Y$ là các $S$-cấu xạ.

1. Chứng tỏ rằng đồ thị của $u$ là phép đổi cơ sở của đường chéo $\Delta_Y : Y \to Y \times_S Y$ dọc theo $u \times \mathrm{id}_Y : X \times_S Y \to Y \times_S Y$.
2. Gọi $E$ là phép đổi cơ sở của $\Delta_Y$ dọc theo $(u, v) : X \to Y \times_S Y$. Chứng tỏ rằng một cấu xạ $h : T \to X$ phân tích qua $E$ khi và chỉ khi $u \circ h = v \circ h$.
3. Cho $Y$ và $S$ là afin. Chứng tỏ rằng $E$ là một lược đồ con đóng của $X$. Hãy nêu một ví dụ trong đó $Y$ là đường thẳng có hai gốc và $E$ không đóng.
:::

::: exercise exr:fpr-pasting {level=2}
Dùng @prop:lim-pasting.

1. Cho $S' \to S$ là một cấu xạ gửi $s'$ đến $s$, và cho $X$ là một $S$-lược đồ. Chứng tỏ rằng $(X_{S'})_{s'} = X_s \times_{\kappa(s)} \operatorname{Spec}\kappa(s')$.
2. Mô tả thớ của $X \times_S Y \to Y$ trên $y \in Y$.
3. Cho một tính chất của các cấu xạ được bảo toàn khi đổi cơ sở và khi lấy hợp thành. Chứng tỏ rằng với các $S$-cấu xạ $u : X \to X'$ và $v : Y \to Y'$ có tính chất đó, $u \times v$ cũng có tính chất này.
:::

::: exercise exr:fpr-chart-of-blowup {level=2}
Cho $k$ là một trường và $f : \mathbb{A}^2_k \to \mathbb{A}^2_k$ là cấu xạ $(x, y) \mapsto (x, xy)$. Cho $P$ là một điểm của đích, đóng hay không đóng, với các tọa độ $a, b \in \kappa(P)$. Tìm thớ trên $P$. Ảnh của $f$ là gì? Ảnh này là mở, là đóng, hay không mở cũng không đóng?
:::

::: exercise exr:fpr-surjective {level=2}
1. Chứng tỏ rằng một phép đổi cơ sở của một cấu xạ toàn ánh là toàn ánh.
2. Cho $S' \to S$ là toàn ánh, và cho $X_{S'} \to S'$ là toàn ánh. Chứng tỏ rằng $X \to S$ là toàn ánh.
3. Tìm một cấu xạ là song ánh trên các điểm và có một phép đổi cơ sở sang một lược đồ khác rỗng sao cho mọi thớ đều có hai điểm.
:::

::: exercise exr:fpr-universally-injective {level=3}
Một cấu xạ $f : X \to S$ là *đơn ánh phổ dụng* nếu mỗi phép đổi cơ sở của $f$ là đơn ánh.

1. Chứng tỏ rằng $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{R}$ là đơn ánh nhưng không phải là đơn ánh phổ dụng.
2. Chứng tỏ rằng các điều kiện sau tương đương. (a) Cấu xạ $f$ là đơn ánh phổ dụng. (b) Với mỗi trường $K$, ánh xạ $X(K) \to S(K)$ là đơn ánh. (c) Cấu xạ $f$ là đơn ánh, và với mỗi $x \in X$ và $a \in \kappa(x)$ có $n \ge 0$ với $a^{q^n} \in \kappa(f(x))$. Ở đây $q$ là đặc số của $\kappa(x)$ nếu đặc số này dương, và $q = 1$ trong trường hợp còn lại.
:::

::: exercise exr:fpr-dvr-ideal {level=3}
Cho $R$ là một vành định giá rời rạc với trường các thương $K$. Cho $X = \operatorname{Spec} R$, với điểm tổng quát $\eta$ và điểm đóng $x$.

1. Chứng tỏ rằng $\mathcal{I}(X) = 0$, $\mathcal{I}(\{\eta\}) = K$ và $\mathcal{I}(\varnothing) = 0$ xác định một bó iđêan trong $\mathcal{O}_X$.
2. Tìm các thớ của bó $\mathcal{O}_X/\mathcal{I}$ và tập $Z$ các điểm mà tại đó chúng khác $0$. Chứng tỏ rằng $Z$ cùng với thu hẹp của bó này không phải là một lược đồ.
3. Tìm mọi bó iđêan trên $X$ là hạt nhân của $\mathcal{O}_X \to i_*\mathcal{O}_Z$ với một phép nhúng đóng $i : Z \to X$.
:::

::: exercise exr:fpr-separable {level=3}
Cho $K$ là một trường mở rộng hữu hạn của $k$. Chứng tỏ rằng $K \otimes_k \overline{k}$ là rút gọn khi và chỉ khi $K$ là tách được trên $k$. Chứng tỏ rằng số điểm của $\operatorname{Spec}(K \otimes_k \overline{k})$ là bậc tách được $[K : k]_s$. Vành này là gì với $k = \mathbb{F}_p(t)$ và $K = k(t^{1/p})$?
:::

::: exercise exr:fpr-rational-connected {level=3}
Cho $X$ là một lược đồ liên thông trên một trường $k$ với một điểm $k$-hữu tỉ $x_0$. Chứng tỏ rằng $X$ là liên thông hình học. Trước hết hãy chứng tỏ rằng $X_K \to X$ là một ánh xạ mở với mỗi trường mở rộng $K$ của $k$, và là một ánh xạ đóng nếu $K$ là đại số trên $k$.
:::

::: exercise exr:fpr-circle-line {level=3}
Cho $C$ là đường tròn $x^2 + y^2 = 1$ trên $\mathbb{Q}$.

1. Dùng @eq:fpr-circle-lines để chứng tỏ rằng $C$ đẳng cấu với $\mathbb{P}^1_{\mathbb{Q}}$ bỏ đi một điểm đóng có trường thặng dư $\mathbb{Q}(i)$.
2. Chứng tỏ rằng $C$ không đẳng cấu với một lược đồ con mở nào của $\mathbb{A}^1_{\mathbb{Q}}$, nhưng $C_{\mathbb{Q}(i)}$ đẳng cấu với một lược đồ con mở của $\mathbb{A}^1_{\mathbb{Q}(i)}$.
:::

::: exercise exr:fpr-thickenings {level=3}
Cho $k$ là một trường, $T = \bigsqcup_{n \ge 1}\operatorname{Spec} k[x]/(x^n)$, và $g : T \to \mathbb{A}^1_k$ là cấu xạ bằng phép nhúng đóng trên mỗi mảnh. Chứng tỏ rằng $\mathbb{A}^1_k$ là lược đồ con đóng duy nhất của $\mathbb{A}^1_k$ mà $g$ phân tích qua. Bao đóng của $g(T)$ là gì? Chứng minh của @prop:fpr-image không còn đúng ở chỗ nào?
:::

::: exercise exr:fpr-field-dimension {level=4 source=sharp1977}
Cho $K$ và $L$ là các trường mở rộng của $k$ với các bậc siêu việt $m$ và $n$, hữu hạn hoặc vô hạn. Chứng tỏ rằng $\dim(K \otimes_k L) = \min(m, n)$, trong đó số chiều là $\infty$ nếu $m$ và $n$ đều vô hạn. So sánh với số chiều của $\mathbb{A}^1_k \times_k \mathbb{A}^1_k$ và các điểm của nó trên cặp gồm hai điểm tổng quát.
:::

::: exercise exr:fpr-frequencies {level=2 compute=true}
Dùng @alg:fpr-fibre cho $f = x^3 - x - 1$ và mọi số nguyên tố $p < 1000$ khác $23$. Mỗi hình dạng trong ba hình dạng của thớ xuất hiện bao nhiêu lần? So sánh các tần số với số phần tử của ba kiểu chu trình trong nhóm $S_3$.
:::

::: exercise exr:fpr-lean {level=2 lean=true}
Phát biểu và chứng minh @lem:fpr-affine trong Lean. Mathlib đã biết rằng tích tensor là một hình vuông đối tích thớ của các vành giao hoán.
:::

::: lean exr:fpr-lean
:::

## Cùng trao đổi

1. Giải thích cho một người bạn vì sao một tích của hai đường thẳng có những điểm không phải là các cặp. Dùng một cặp số siêu việt.
2. “Số nghiệm modulo $4$” và “thớ trên $2$” đều đến từ đường tròn $C$. Mỗi bên biết điều gì mà bên kia không biết?
3. Hai đường tròn có tâm khác nhau trong mặt phẳng trên $\mathbb{R}$ có thể cắt nhau tại hai điểm, tiếp xúc nhau hoặc không cắt nhau. Các giao của chúng, xem như các lược đồ, khác nhau thế nào, và chúng có điểm gì chung?

Dự án: vẽ các thớ của $\operatorname{Spec}\mathbb{Z}[x]/(f)$ với ba đa thức bậc $4$ trên các số nguyên tố nhỏ hơn $100$. Tìm các số nguyên tố có thớ không rút gọn, và so sánh chúng với biệt thức.
