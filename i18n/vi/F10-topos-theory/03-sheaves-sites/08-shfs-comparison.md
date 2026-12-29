---
title: "Một topos, nhiều site"
source: content/F10-topos-theory/03-sheaves-sites/08-shfs-comparison.md
source_hash: "605ce202"
translator: agent
reviewed_by: ""
---

Các site khác nhau có thể có cùng các bó. Một bó trên một không gian được xác định bởi các giá trị của nó trên một cơ sở, và một bó trên tập sắp thứ tự bộ phận của @ex:shfs-five được xác định bởi các giá trị của nó trên ba trong năm phần tử. Mục này chứng minh **bổ đề so sánh** (comparison lemma), bổ đề bao gồm cả hai trường hợp, và định nghĩa một topos Grothendieck.

## Site con trù mật

Cho $\mathcal{D}$ là một phạm trù con đầy của $\mathcal{C}$. Với một vật $c$ của $\mathcal{C}$, cho $\mathcal{D}_c$ là sàng các mũi tên đi vào $c$ phân tích qua một vật của $\mathcal{D}$. Với một tập $S$ các mũi tên đi vào một vật của $\mathcal{C}$, chẳng hạn một sàng của $\mathcal{D}$, cho $\langle S \rangle = \{ gh : g \in S \}$ là sàng mà nó sinh ra trong $\mathcal{C}$.

::: definition def:shfs-dense-subsite (Site con trù mật) {lean="none: Mathlib có một dạng tổng quát dưới tên CategoryTheory.Functor.IsDenseSubsite, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site. Một phạm trù con đầy $\mathcal{D}$ là *trù mật* đối với $J$ nếu $\mathcal{D}_c$ phủ $c$ với mỗi vật $c$ của $\mathcal{C}$. *Tôpô cảm sinh* $J_{\mathcal{D}}$ trên $\mathcal{D}$ có các sàng phủ
$$ J_{\mathcal{D}}(d) = \{ S \text{ là một sàng trên } d \text{ trong } \mathcal{D} \ : \ \langle S \rangle \in J(d) \} . $$
Với $J_{\mathcal{D}}$, phạm trù $\mathcal{D}$ là một **site con trù mật** của $(\mathcal{C}, J)$.
:::

Với một sàng $R$ trên $c$ trong $\mathcal{C}$, cho $R_{\mathcal{D}}$ là tập các mũi tên trong $R$ có nguồn nằm trong $\mathcal{D}$. Hai sự kiện nối các sàng của $\mathcal{C}$ với các sàng của $\mathcal{D}$.

1. Nếu $R$ phủ $c$, thì $\langle R_{\mathcal{D}} \rangle$ phủ $c$. Cho $f \colon e \to c$ nằm trong $R$. Mỗi mũi tên trong $\mathcal{D}_e$ có dạng $km$ với $k \colon d' \to e$ và $d'$ nằm trong $\mathcal{D}$. Khi đó $fk \in R_{\mathcal{D}}$ và $fkm \in \langle R_{\mathcal{D}} \rangle$, nên $f^* \langle R_{\mathcal{D}} \rangle$ chứa $\mathcal{D}_e$, và nó phủ. Theo tính bắc cầu, $\langle R_{\mathcal{D}} \rangle$ phủ $c$.
2. Nếu $S$ là một sàng trên $d$ trong $\mathcal{D}$, thì $\langle S \rangle_{\mathcal{D}} = S$. Cho $gh$ có nguồn $e$ nằm trong $\mathcal{D}$, với $g \in S$. Vì $\mathcal{D}$ là đầy, $h$ là một mũi tên của $\mathcal{D}$, nên $gh \in S$.

Sự kiện thứ hai cần một phạm trù con đầy, và @exr:shfs-not-full chỉ ra rằng bổ đề so sánh không đúng nếu thiếu điều kiện này.

::: theorem thm:shfs-comparison (Bổ đề so sánh) {lean="none: Mathlib có phép tương đương này dưới tên CategoryTheory.Functor.IsDenseSubsite.sheafEquiv, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site nhỏ, và cho $\mathcal{D}$ là một phạm trù con đầy trù mật đối với $J$.

1. $J_{\mathcal{D}}$ là một tôpô trên $\mathcal{D}$.
2. Phép hạn chế $F \mapsto F|_{\mathcal{D}}$ là một tương đương $\mathsf{Sh}(\mathcal{C}, J) \to \mathsf{Sh}(\mathcal{D}, J_{\mathcal{D}})$.
:::

::: proof
Kế hoạch cho phần 2 là dùng tiêu chuẩn của @thm:eqv-criterion. Mỗi bước kiểm tra một phần tử trên sàng phủ $\mathcal{D}_c$, nơi các giá trị của một bó được xác định bởi các giá trị của nó trên $\mathcal{D}$.

1. $\langle \top_d \rangle$ là cực đại, nên nó phủ. Về tính ổn định, cho $S \in J_{\mathcal{D}}(d)$ và $g \colon d' \to d$ trong $\mathcal{D}$. Sàng $g^* \langle S \rangle$ phủ $d'$, nên $\langle (g^* \langle S \rangle)_{\mathcal{D}} \rangle$ phủ theo sự kiện 1. Một mũi tên $h$ của $(g^* \langle S \rangle)_{\mathcal{D}}$ có $gh \in \langle S \rangle_{\mathcal{D}} = S$ theo sự kiện 2, nên $h \in g^* S$. Vậy $\langle g^* S \rangle$ chứa một sàng phủ. Về tính bắc cầu, cho $S \in J_{\mathcal{D}}(d)$, và cho $R$ là một sàng trên $d$ trong $\mathcal{D}$ với $g^* R \in J_{\mathcal{D}}$ với mỗi $g \in S$. Mỗi mũi tên của $\langle S \rangle$ có dạng $gh$ với $g \in S$. Khi đó $(gh)^* \langle R \rangle = h^* g^* \langle R \rangle \supseteq h^* \langle g^* R \rangle$, và sàng này phủ. Theo tính bắc cầu trong $\mathcal{C}$, $\langle R \rangle$ phủ $d$.

2. *Phép hạn chế cho các bó.* Cho $F$ là một bó trên $\mathcal{C}$, cho $S \in J_{\mathcal{D}}(d)$, và cho $(x_g)_{g \in S}$ là một họ tương thích cho $F|_{\mathcal{D}}$. Với $gh \in \langle S \rangle$, đặt $y_{gh} = x_g \cdot h$. Điều này được định nghĩa tốt: cho $gh = g'h'$ với nguồn $e$. Với $k \colon d'' \to e$ và $d''$ trong $\mathcal{D}$, các mũi tên $hk$ và $h'k$ nằm trong $\mathcal{D}$, vì $\mathcal{D}$ là đầy. Vậy $x_g \cdot hk = x_{ghk} = x_{g'h'k} = x_{g'} \cdot h'k$. Do đó $x_g \cdot h$ và $x_{g'} \cdot h'$ trùng nhau trên $\mathcal{D}_e$, và chúng bằng nhau vì $F$ là tách. Họ tương thích $y$ có đúng một phần tử dán $x$. Khi đó $x \cdot g = x_g$ với $g \in S$, và mỗi $x'$ có tính chất này là một phần tử dán của $y$, nên $x' = x$.

   *Trung thành.* Cho $\alpha, \beta \colon F \to G$ trùng nhau trên $\mathcal{D}$, và cho $x \in F(c)$. Với $f \colon d \to c$ và $d$ trong $\mathcal{D}$, $\alpha(x) \cdot f = \alpha(x \cdot f) = \beta(x \cdot f) = \beta(x) \cdot f$. Vậy $\alpha(x)$ và $\beta(x)$ trùng nhau trên sàng phủ $\mathcal{D}_c$, và chúng bằng nhau.

   *Đầy.* Cho $\theta \colon F|_{\mathcal{D}} \to G|_{\mathcal{D}}$, và cho $x \in F(c)$. Với $fm \in \mathcal{D}_c$, trong đó $f \colon d \to c$ và $d$ nằm trong $\mathcal{D}$, đặt $z_{fm} = \theta(x \cdot f) \cdot m$. Như ở bước thứ nhất, $z$ được định nghĩa tốt, vì $\theta(x \cdot f) \cdot mk = \theta(x \cdot fmk) = \theta(x \cdot f') \cdot m'k$ khi $fm = f'm'$ và $k$ có nguồn nằm trong $\mathcal{D}$. Cho $\alpha(x) \in G(c)$ là phần tử dán của họ tương thích $z$. Với $h \colon c' \to c$ và $k \colon d \to c'$ với $d$ trong $\mathcal{D}$, cả $\alpha(x) \cdot hk$ lẫn $\alpha(x \cdot h) \cdot k$ đều bằng $\theta(x \cdot hk)$. Vậy $\alpha(x) \cdot h = \alpha(x \cdot h)$, và $\alpha$ là một ánh xạ. Với $c = d$ trong $\mathcal{D}$, mũi tên $1_d$ cho $\alpha(x) = \theta(x)$. Vậy $\alpha|_{\mathcal{D}} = \theta$.

   *Toàn ánh cốt yếu.* Cho $G$ là một bó trên $(\mathcal{D}, J_{\mathcal{D}})$. Cho $F(c)$ là tập các họ $(y_f)$, với chỉ số là các mũi tên $f \colon d \to c$ có $d$ trong $\mathcal{D}$, với $y_f \in G(d)$ và $y_f \cdot g = y_{fg}$ với mỗi $g$ trong $\mathcal{D}$. Với $(y \cdot h)_k = y_{hk}$, $F$ là một tiền bó. Với $d$ trong $\mathcal{D}$, ánh xạ tự nhiên $y \mapsto y_{1_d}$ là một song ánh $F(d) \to G(d)$, với nghịch đảo $x \mapsto (x \cdot f)_f$, vì $y_f = y_{1_d} \cdot f$. Vậy $F|_{\mathcal{D}} \cong G$.

   Còn phải chỉ ra rằng $F$ là một bó. Cho $(w_f)_{f \in R}$ là một họ tương thích cho $F$ trên một sàng phủ $R$ của $c$. Với $g \colon d \to c$ và $d$ trong $\mathcal{D}$, đặt $S_g = (g^* R)_{\mathcal{D}}$. Khi đó $\langle S_g \rangle$ phủ theo sự kiện 1, nên $S_g \in J_{\mathcal{D}}(d)$. Với $k \in S_g$, đặt $v_k = (w_{gk})_{1}$, thành phần của $w_{gk}$ tại ánh xạ đồng nhất. Với $m$ trong $\mathcal{D}$, điều kiện tương thích cho $v_k \cdot m = (w_{gk})_m = (w_{gk} \cdot m)_1 = (w_{gkm})_1 = v_{km}$. Vậy $v$ là một họ tương thích cho $G$ trên $S_g$. Cho $y_g$ là phần tử dán của nó.

   Họ $y = (y_g)_g$ nằm trong $F(c)$: với $m \colon d' \to d$ trong $\mathcal{D}$, ta có $S_{gm} = m^* S_g$, và cả $y_g \cdot m$ lẫn $y_{gm}$ đều có hạn chế theo $k \in S_{gm}$ bằng $(w_{gmk})_1$, nên chúng bằng nhau. Nó là một phần tử dán. Với $f \in R$ và $k \colon d \to \operatorname{dom} f$ với $d$ trong $\mathcal{D}$, sàng $S_{fk}$ là cực đại, nên $(y \cdot f)_k = y_{fk} = (w_{fk})_1 = (w_f)_k$. Nó là phần tử dán duy nhất. Nếu $y'$ là một phần tử dán thứ hai, thì với mỗi $g$ và mỗi $k \in S_g$ ta có $y'_g \cdot k = (y' \cdot gk)_1 = (w_{gk})_1 = y_g \cdot k$, nên $y'_g = y_g$.

   Vậy @thm:eqv-criterion kết thúc chứng minh.
:::

Theo công thức theo điểm của @thm:kan-pointwise, tiền bó $F$ ở bước cuối là mở rộng Kan phải của $G$ theo $\mathcal{D}^{\mathrm{op}} \to \mathcal{C}^{\mathrm{op}}$. Vậy nghịch đảo của phép hạn chế là phép mở rộng Kan phải.

::: definition def:shfs-grothendieck-topos (Topos Grothendieck) {lean="none: Mathlib không có lớp nào cho một phạm trù tương đương với một phạm trù các bó trên một site nhỏ, và chương này không có liên kết với Lean"}
Một **topos Grothendieck** là một phạm trù tương đương với $\mathsf{Sh}(\mathcal{C}, J)$ với một site nhỏ $(\mathcal{C}, J)$ nào đó.
:::

Bổ đề so sánh cho một cách thay đổi site của một topos Grothendieck. Chương 4 mô tả các topos Grothendieck bằng các tính chất của phạm trù, khi không có site nào cho trước.

## Ba ví dụ

::: example ex:shfs-base (Một cơ sở của một không gian)
Cho $\mathcal{B}$ là một cơ sở của các tập mở của một không gian $X$, và cho $\mathcal{D}$ là phạm trù con đầy của $\mathsf{Open}(X)$ trên $\mathcal{B}$. Mỗi tập mở $U$ là một hợp của các tập mở cơ sở, nên $\mathcal{D}_U$ phủ $U$. Một sàng các tập mở cơ sở trên $V \in \mathcal{B}$ phủ trong tôpô cảm sinh khi và chỉ khi hợp của nó là $V$. Theo @thm:shfs-comparison, các bó trên $X$ là các tiền bó trên $\mathcal{B}$ thỏa mãn điều kiện bó đối với các phủ của các tập mở cơ sở bởi các tập mở cơ sở.
:::

::: example ex:shfs-rational (Các khoảng có đầu mút hữu tỉ)
Cho $\mathcal{D}$ là tập sắp thứ tự bộ phận các khoảng mở $(a, b)$ với $a < b$ hữu tỉ. Nó trù mật trong $\mathsf{Open}(\mathbb{R})$, vì một tập mở khác rỗng $U$ là hợp của các khoảng hữu tỉ nằm trong nó. Tập rỗng không nằm trong $\mathcal{D}$, nhưng $\mathcal{D}_\varnothing$ là sàng rỗng, và sàng này phủ tập rỗng. Vậy $\mathsf{Sh}(\mathbb{R})$ tương đương với các bó trên một tập sắp thứ tự bộ phận đếm được, dù $\mathbb{R}$ có không đếm được tập mở.
:::

::: example ex:shfs-poset-dense (Một tập sắp thứ tự bộ phận có một phần trù mật)
Cho $\mathcal{C}$ là một tập sắp thứ tự bộ phận hữu hạn với tôpô $J_X$ của @thm:gtop-finite-poset, và cho $\mathcal{D} = X$ xem như một tập sắp thứ tự bộ phận con đầy. Sàng $\mathcal{D}_p$ được sinh bởi $X \cap {\downarrow} p$, nên nó phủ $p$, và $X$ là trù mật. Một sàng $S$ trên $x \in X$ trong $X$ có $\langle S \rangle \supseteq X \cap {\downarrow} x$ chỉ khi $S$ chứa $x$. Vậy chỉ các sàng cực đại phủ, và
$$ \mathsf{Sh}(\mathcal{C}, J_X) \simeq \mathsf{PSh}(X) . $$
Trong @ex:shfs-five, hạn chế của $\mathbf{a} P$ là tiền bó trên $X = \{y, x_1, x_2\}$ với các kích thước $1, 2, 2$. Chứng minh ở trên dựng lại $\mathbf{a} P(c)$ dưới dạng các họ trên $X \cap {\downarrow} c$, và có $1 \cdot 2 \cdot 2 = 4$ họ như thế. @fig:shfs-comparison chỉ ra tập sắp thứ tự bộ phận cùng với $X$ và các sàng phủ $\mathcal{D}_p$.
:::

::: figure fig:shfs-comparison {fig=f10-shfs-comparison width=0.95}
Tập sắp thứ tự bộ phận $y < d < x_1, x_2 < c$ của @ex:shfs-five, với phần đầy $X = \{y, x_1, x_2\}$ được tô màu. Với hai giai đoạn $d$ và $c$ nằm ngoài $X$, các mũi tên từ $X$ sinh ra sàng phủ $\mathcal{D}_p$ được vẽ bằng màu: $y \to d$, và $y, x_1, x_2 \to c$. Chương trình kiểm tra rằng mỗi sàng như thế phủ đối với $J_X$.
:::

::: check chk:shfs-comparison
1. Trong @ex:shfs-poset-dense, lấy $X$ là toàn bộ tập sắp thứ tự bộ phận. Bổ đề so sánh nói gì?
2. Cho $X = \varnothing$ trong @ex:shfs-poset-dense. $\varnothing$ có trù mật không? $\mathsf{Sh}(\mathcal{C}, J_\varnothing)$ là gì?
3. Tập sắp thứ tự bộ phận các khoảng mở $(a, b)$ với $a < b$ thực, cùng với $\varnothing$, có trù mật trong $\mathsf{Open}(\mathbb{R})$ không?
:::
