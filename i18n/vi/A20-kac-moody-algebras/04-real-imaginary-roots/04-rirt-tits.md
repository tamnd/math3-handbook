---
title: "Nón Tits"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/04-rirt-tits.md
source_hash: "47fba6b7"
translator: agent
reviewed_by: ""
---

Trên $\mathfrak{h}$, nhóm $W$ tác động bằng các phép phản xạ qua các siêu phẳng $\langle \alpha_i, h \rangle = 0$. Các ảnh của một buồng đóng lấp đầy một nón lồi, và nón này cho ta biết khi nào $W$ hữu hạn.

## Một dạng thực

Cho $r$ là hạng của $A$, và $m = n - r$. Ánh xạ $\mathfrak{h} \to \mathbb{C}^n$, $h \mapsto (\langle \alpha_i, h \rangle)_i$, là toàn ánh, vì các $\alpha_i$ độc lập tuyến tính. Nó đưa $\alpha_j^\vee$ đến hàng $j$ của $A$, một vectơ thực. Chọn các vectơ thực $v_1, \dots, v_m$ bổ sung các hàng của $A$ thành một tập sinh của $\mathbb{R}^n$, và chọn $h_k \in \mathfrak{h}$ có ảnh $v_k$. Khi đó $\alpha_1^\vee, \dots, \alpha_n^\vee, h_1, \dots, h_m$ là một cơ sở của $\mathfrak{h}$. Thật vậy, có $2n - r = \dim \mathfrak{h}$ phần tử như thế, và nếu $\sum_j c_j\alpha_j^\vee + \sum_k d_kh_k = 0$, thì lấy ảnh ta được $d = 0$, rồi $c = 0$.

Cho $\mathfrak{h}_{\mathbb{R}}$ là bao tuyến tính thực của cơ sở này. Mỗi $\alpha \in Q$ nhận giá trị thực trên $\mathfrak{h}_{\mathbb{R}}$, và $r_i(h) = h - \langle \alpha_i, h \rangle \alpha_i^\vee$ đưa $\mathfrak{h}_{\mathbb{R}}$ vào chính nó. Với một ma trận afin không phân tích được, cơ sở $\alpha_0^\vee, \dots, \alpha_\ell^\vee, d$ của Mục 3.5 thuộc loại này, với $v_1$ là vectơ đơn vị đầu tiên $(1, 0, \dots, 0)$.

::: definition def:rirt-tits (Buồng cơ bản và nón Tits) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
*Buồng cơ bản* là $C = \{h \in \mathfrak{h}_{\mathbb{R}} : \langle \alpha_i, h \rangle \ge 0 \text{ với mọi } i\}$. **Nón Tits** (Tits cone) là $X = \bigcup_{w \in W} w(C)$.
:::

Phần trong của $C$ khác rỗng: ánh xạ $\mathfrak{h}_{\mathbb{R}} \to \mathbb{R}^n$ là toàn ánh, nên có $h$ thỏa $\langle \alpha_i, h \rangle = 1$ với mọi $i$. Với $h \in \mathfrak{h}_{\mathbb{R}}$, cho $M(h)$ là tập các $\alpha \in \Delta_+$ có $\langle \alpha, h \rangle < 0$, và $M^{\mathrm{re}}(h) = M(h) \cap \Delta^{\mathrm{re}}$.

::: lemma lem:rirt-chamber (Hai điểm của buồng) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $h \in C$ và $w \in W$ thỏa $wh \in C$. Khi đó $wh = h$, và $w$ là một tích của các phép phản xạ đơn $r_i$ có $\langle \alpha_i, h \rangle = 0$.
:::

::: proof
Ta dùng quy nạp theo $\ell(w)$. Với $\ell(w) = 0$, không có gì phải chứng minh. Cho $\ell(w) > 0$, và cho $j$ là chữ cái cuối của một từ ngắn nhất của $w$. Khi đó $\ell(wr_j) < \ell(w)$, nên $w\alpha_j$ âm theo @prop:rirt-length. Theo @eq:rirt-pairing, $\langle \alpha_j, h \rangle = \langle w\alpha_j, wh \rangle$. Vế trái $\ge 0$ vì $h \in C$. Vế phải $\le 0$, vì $-w\alpha_j$ là một tổng của các nghiệm đơn với các hệ số $\ge 0$ và $wh \in C$. Vậy $\langle \alpha_j, h \rangle = 0$ và $r_jh = h$. Bây giờ $wr_j$ đưa $h$ đến $wh \in C$, và nó ngắn hơn. Theo giả thiết quy nạp, $wr_jh = h$, và $wr_j$ là một tích của các phép phản xạ cố định $h$. Vậy $wh = wr_jh = h$, và $w = (wr_j)r_j$.
:::

::: proposition prop:rirt-tits (Nón Tits) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
1. Mỗi quỹ đạo của $W$ trong $X$ cắt $C$ tại đúng một điểm.
2. Với $h \in C$, nhóm con ổn định của $h$ trong $W$ được sinh bởi các $r_i$ có $\langle \alpha_i, h \rangle = 0$.
3. Với $h \in \mathfrak{h}_{\mathbb{R}}$, ba điều kiện sau tương đương: $h \in X$; $M(h)$ hữu hạn; $M^{\mathrm{re}}(h)$ hữu hạn.
4. $X$ là một nón lồi.
:::

::: proof
Phần 1 và phần 2 suy ra từ @lem:rirt-chamber.

*Phần 3.* Cho $h = wh_0$ với $h_0 \in C$, và cho $\alpha \in M(h)$. Khi đó $\langle w^{-1}\alpha, h_0 \rangle = \langle \alpha, h \rangle < 0$, nên nghiệm $w^{-1}\alpha$ âm, và $\alpha \in N(w^{-1})$. Vậy $M(h) \subseteq N(w^{-1})$, và tập này hữu hạn theo @prop:rirt-length. Vì $M^{\mathrm{re}}(h) \subseteq M(h)$, còn phải chỉ ra rằng $h \in X$ khi $M^{\mathrm{re}}(h)$ hữu hạn. Ta dùng quy nạp theo $|M^{\mathrm{re}}(h)|$. Nếu không nghiệm đơn nào âm trên $h$, thì $h \in C$. Trong trường hợp còn lại, cho $\langle \alpha_i, h \rangle < 0$. Khi đó $\langle \alpha_i, r_ih \rangle > 0$. Với một nghiệm thực $\alpha \in \Delta_+ \setminus \{\alpha_i\}$, nghiệm $r_i\alpha$ là thực và nằm trong $\Delta_+ \setminus \{\alpha_i\}$ (@lem:rirt-simple-permutes), và $\langle \alpha, r_ih \rangle = \langle r_i\alpha, h \rangle$. Vậy
$$ M^{\mathrm{re}}(r_ih) = r_i\bigl(M^{\mathrm{re}}(h) \setminus \{\alpha_i\}\bigr) , $$
và tập này ít hơn $M^{\mathrm{re}}(h)$ đúng một phần tử. Theo giả thiết quy nạp, $r_ih \in X$, nên $h \in X$.

*Phần 4.* Với $c > 0$, ta có $M(ch) = M(h)$. Nếu $\langle \alpha, h + h' \rangle < 0$, thì $\langle \alpha, h \rangle < 0$ hoặc $\langle \alpha, h' \rangle < 0$, nên $M(h + h') \subseteq M(h) \cup M(h')$. Theo phần 3, $X$ đóng đối với phép cộng và phép nhân với số dương.
:::

Cho $A$ là một ma trận afin không phân tích được. Mỗi $r_i$ cố định $\delta$, vì $\langle \delta, \alpha_i^\vee \rangle = 0$, và cố định $K$, vì $\langle \alpha_i, K \rangle = 0$. Cho $h = wh_0 \in X$ với $h_0 \in C$. Khi đó $\langle \delta, h \rangle = \langle \delta, h_0 \rangle = \sum_i a_i\langle \alpha_i, h_0 \rangle \ge 0$, và đẳng thức chỉ xảy ra nếu mọi $\langle \alpha_i, h_0 \rangle$ bằng $0$. Khi ấy $h_0$ nằm trong $\mathfrak{c} \cap \mathfrak{h}_{\mathbb{R}} = \mathbb{R}K$ (@prop:kmal-centre). Trong trường hợp đó $h = h_0$. Vậy
$$ X \subseteq \{h \in \mathfrak{h}_{\mathbb{R}} : \langle \delta, h \rangle > 0\} \cup \mathbb{R}K . $$ {#eq:rirt-affine-tits}
Mục 4.7 chứng minh đẳng thức. Theo phần 3 của mệnh đề, chỉ các nghiệm thực là quan trọng. Chẳng hạn, không bội dương nào của $\delta$ nằm trong $M(h)$ khi $\langle \delta, h \rangle > 0$.

Với $A_1^{(1)}$, dùng các tọa độ $x_i = \langle \alpha_i, h \rangle$ trên $\mathfrak{h}_{\mathbb{R}}$ modulo $\mathbb{R}K$. Khi đó $r_0(x_0, x_1) = (-x_0, x_1 + 2x_0)$ và $r_1(x_0, x_1) = (x_0 + 2x_1, -x_1)$. Trên đường thẳng $x_0 + x_1 = 1$ với tham số $s = x_1$, chúng là $s \mapsto 2 - s$ và $s \mapsto -s$. Hai phép phản xạ này của đường thẳng sinh ra các phép tịnh tiến theo $2\mathbb{Z}$, và các ảnh của $C$ là các nón trên các đoạn $[k, k + 1]$. @fig:rirt-tits cho thấy trường hợp này, đặt giữa một trường hợp hữu hạn và một trường hợp hyperbolic.

::: figure fig:rirt-tits {fig=a20-rirt-tits width=0.95}
Các ảnh của buồng cơ bản $C$ (tô bóng) trong các tọa độ $x_i = \langle \alpha_i, h \rangle$. (a) $A_2$: sáu buồng lấp đầy mặt phẳng. (b) $A_1^{(1)}$ modulo $\mathbb{R}K$: các buồng là các nón trên các đoạn $[k, k + 1]$ của đường thẳng $x_0 + x_1 = 1$, và chúng tiến gần đến đường thẳng $x_0 + x_1 = 0$. (c) $(2, -3; -3, 2)$: các cạnh tiến gần đến hai tia có hệ số góc vô tỉ $(-3 \pm \sqrt5)/2$. Hình (b) và hình (c) chỉ vẽ hữu hạn buồng trong số vô hạn buồng.
:::

::: corollary cor:rirt-finite-weyl (Khi nào $W$ hữu hạn) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Với một ma trận Cartan suy rộng $A$, phân tích được hay không, các điều kiện sau tương đương: $A$ thuộc kiểu hữu hạn; $W$ hữu hạn; $X = \mathfrak{h}_{\mathbb{R}}$.
:::

::: proof
*Kiểu hữu hạn cho $W$ hữu hạn.* Theo @thm:gcmx-form, áp dụng cho mỗi khối không phân tích được, $A = DB$ với $D$ là ma trận đường chéo dương, và $B$ đối xứng xác định dương. Đặt $(\alpha_i \mid \alpha_j) = b_{ij}$ trên bao tuyến tính thực của $\Pi$. Vì $b_{ii} = 2/d_i$, ta được $2(\lambda \mid \alpha_i)/(\alpha_i \mid \alpha_i) = \langle \lambda, \alpha_i^\vee \rangle$ với $\lambda = \alpha_j$, và do đó với mọi $\lambda$ trong bao tuyến tính. Vậy $r_i$ là phép phản xạ trực giao theo $\alpha_i$, và $W$ giữ nguyên dạng này. Khi đó $W$ hoán vị tập các $\lambda \in Q$ có $(\lambda \mid \lambda) \le \max_i (\alpha_i \mid \alpha_i)$. Tập này hữu hạn, vì dạng xác định dương, và nó chứa $\Pi$. Theo @prop:rirt-length, một phần tử của $W$ cố định mỗi $\alpha_i$ thì bằng $1$. Vậy $W$ hữu hạn.

*$W$ hữu hạn cho $X = \mathfrak{h}_{\mathbb{R}}$.* Khi đó $\Delta^{\mathrm{re}} = W\Pi$ hữu hạn, và phần 3 của @prop:rirt-tits áp dụng được cho mọi $h$.

*$X = \mathfrak{h}_{\mathbb{R}}$ cho kiểu hữu hạn.* Lấy $h$ có $\langle \alpha_i, h \rangle > 0$ với mọi $i$. Khi đó $M(-h) = \Delta_+$, nên $\Delta_+$ hữu hạn theo @prop:rirt-tits. Cho $J$ là tập chỉ số của một khối không phân tích được. Nếu $|J| = 1$, khối ấy là $(2)$. Cho $|J| \ge 2$, và cho $\theta$ là một nghiệm dương có chiều cao lớn nhất với giá nằm trong $J$. Với $i, j \in J$ được nối với nhau, dây $\alpha_j$ qua $\alpha_i$ có $p = 0$ và $q = -a_{ji} > 0$ (@prop:rirt-string), nên $\alpha_i + \alpha_j$ là một nghiệm. Vậy $\theta$ không phải là nghiệm đơn. Với $i \in J$, $\theta + \alpha_i$ không phải là nghiệm, nên $q = 0$ và $\langle \theta, \alpha_i^\vee \rangle = p \ge 0$. Nếu giá của $\theta$ không phải là $J$, thì có một $i \in J$ nằm ngoài giá và được nối với giá, vì sơ đồ của $A_J$ liên thông, và khi ấy $\langle \theta, \alpha_i^\vee \rangle < 0$. Vậy giá của $\theta$ là $J$. Với $\theta_J$ là vectơ các hệ số, ta có $A_J\theta_J \ge 0$ và $\theta_J > 0$. Theo @def:gcmx-types, $A_J$ không thuộc kiểu bất định. Nếu $A_J$ thuộc kiểu afin, thì $A_J\theta_J = 0$, nên $p = 0$ với mỗi $i \in J$. Với $i \notin J$ cũng có $p = 0$, vì $\alpha_i$ không có mặt trong giá. Vậy $[f_i, \mathfrak{g}_\theta] = 0$ với mọi $i$, và @lem:kmal-vacuum cho $\mathfrak{g}_\theta = 0$, điều này sai. Theo @thm:gcmx-trichotomy, $A_J$ thuộc kiểu hữu hạn.
:::

::: check chk:rirt-tits
Với $A_1^{(1)}$, trong các tọa độ ở trên, tìm $h_0 \in C$ và $w \in W$ sao cho $wh_0 = (-1, 3)$.
:::
