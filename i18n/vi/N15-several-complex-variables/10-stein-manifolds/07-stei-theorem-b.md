---
title: "Các định lý A và B trên một đa tạp Stein"
source: content/N15-several-complex-variables/10-stein-manifolds/07-stei-theorem-b.md
source_hash: "031ef67b"
translator: agent
reviewed_by: ""
---

Một đa tạp Stein là hợp của các khối đa diện $K_\nu$, và mỗi khối đa diện là một đa tạp con đóng ở gần một hộp. Vậy mục trước cho ta cả hai định lý ở gần mỗi $K_\nu$. Việc chuyển sang cả đa tạp là một giới hạn. Một lát cắt ở gần $K_\nu$ không nhất thiết mở rộng được lên $K_{\nu + 1}$. Nhưng nó có thể được xấp xỉ bằng các lát cắt mở rộng được, và khi đó một chuỗi hội tụ thay cho việc mở rộng.

Trong mục này, $X$ là một đa tạp Stein và $\mathcal{F}$ là một bó mạch lạc trên $X$. Nghĩa là $\mathcal{F}$ là một bó các $\mathcal{O}_X$-môđun mạch lạc trong mỗi bản đồ. Ta cố định các tập $P_\nu \subseteq K_\nu \subseteq P_{\nu + 1}$ của @prop:stei-polyhedra.

## Một khối đa diện

::: lemma lem:stei-polyhedron (Các định lý A và B ở gần một khối đa diện) {lean="none: dựa trên thm:stei-box"}
Đặt $K = K_\nu$, và cho $F \in \mathcal{O}(X)^N$ là ánh xạ ứng với tập này trong @prop:stei-polyhedra.

1. Ta có $H^q(K, \mathcal{F}) = 0$ với $q \ge 1$.
2. Có hữu hạn lát cắt ở gần $K$ sinh ra $\mathcal{F}$ ở gần $K$.
3. Nếu $s_1, \dots, s_p$ sinh ra $\mathcal{F}$ ở gần $K$, thì mỗi lát cắt ở gần $K$ là $\sum_i c_is_i$ ở gần $K$ với $c_i$ chỉnh hình ở gần $K$.
4. Mỗi hàm chỉnh hình $c$ ở gần $K$ là $g \circ F$ ở gần $K$, với một hàm $g$ chỉnh hình ở gần $Q^N$.
:::

::: proof
Ta dùng hộp $B$ và tập $P'$ của @prop:stei-polyhedra. Đặt $Y = F(P')$, một đa tạp con đóng của $B$, và đồng nhất $P'$ với $Y$. Ở gần mỗi điểm của $Y$, có các tọa độ của $B$ mà trong đó $Y$ được cho bởi điều kiện một số tọa độ bằng không (@eq:hsev-flat). Vậy mỗi hàm chỉnh hình trên $Y$, xét địa phương, là thu hẹp của một hàm chỉnh hình trên $B$, và $\mathcal{O}_Y$ là thu hẹp của $\mathcal{O}_B/\mathcal{I}_Y$ về $Y$. Gọi $\mathcal{G}$ là mở rộng bằng không của $\mathcal{F}|_{P'}$ từ $Y$ lên $B$. Nghĩa là $\mathcal{G}(V) = \mathcal{F}(P' \cap F^{-1}(V))$, và một hàm $g$ trên $V$ tác động như phép nhân với $g \circ F$. Iđêan $\mathcal{I}_Y$ mạch lạc theo @thm:ochr-cartan. Vậy $\mathcal{G}$ là một bó mạch lạc trên $B$, theo @lem:ochr-quotient.

Với $V \subseteq B$ mở, ta có $H^q(V, \mathcal{G}) \cong H^q(P' \cap F^{-1}(V), \mathcal{F})$ theo @prop:drvf-closed, và đẳng cấu này tương thích với các phép thu hẹp. Các hộp $(sQ^\circ)^N$ với $s > 1$ tạo thành một cơ sở các lân cận của $Q^N$. Theo phần 3 của @prop:stei-polyhedra, các ảnh ngược của chúng trong $U$ tạo thành một cơ sở các lân cận của $K$. Do đó $H^q(K, \mathcal{F}) \cong H^q(Q^N, \mathcal{G})$ với mọi $q \ge 0$. Bây giờ các phần 1, 2 và 3 là các phần của @thm:stei-box đối với $\mathcal{G}$ và $Q^N$, với các hệ số $c_i = g_i \circ F$. Phần 4 là dạng này của phần 3 đối với $\mathcal{F} = \mathcal{O}_X$ và phần tử sinh $1$.
:::

## Một chuẩn cho các lát cắt

Để nói về xấp xỉ, ta cần một độ lớn cho các lát cắt của $\mathcal{F}$. Với mỗi $\nu$, ta cố định một bộ $t^{(\nu)} = (t_1, \dots, t_p)$ các lát cắt sinh ra $\mathcal{F}$ ở gần $K_\nu$. Ở đây $p$ phụ thuộc vào $\nu$. Với một lát cắt $s$ ở gần $K_\nu$, đặt
$$ |s|_\nu = \inf \, \max_i \, \sup_{K_\nu}|c_i| , $$ {#eq:stei-norm}
trong đó cận dưới đúng lấy theo mọi biểu diễn $s = \sum_i c_it_i$ ở gần $K_\nu$ với $c_i$ chỉnh hình ở gần $K_\nu$. Theo phần 3 của @lem:stei-polyhedron, có ít nhất một biểu diễn như vậy. Ta có $|s + s'|_\nu \le |s|_\nu + |s'|_\nu$. Bổ đề tiếp theo nói mọi điều ta cần về độ lớn này. Ta không cần biết từ $|s|_\nu = 0$ có suy ra $s = 0$ trên $K_\nu$ hay không.

::: lemma lem:stei-norm (Sự hội tụ của các lát cắt) {lean="none: dựa trên lem:stei-polyhedron và thm:wprp-closure"}
1. Với mỗi $\nu$, có một hằng số $C_\nu$ sao cho $|s|_\nu \le C_\nu|s|_{\nu + 1}$ với mọi lát cắt $s$ ở gần $K_{\nu + 1}$.
2. Cho $s_1, s_2, \dots$ là các lát cắt ở gần $K_\nu$ với $\sum_k|s_k|_\nu < \infty$. Viết $s_k = \sum_i c_{k, i}t_i$ ở gần $K_\nu$ với $\sup_{K_\nu}|c_{k, i}| \le |s_k|_\nu + 2^{-k}$. Khi đó các chuỗi $c_i = \sum_k c_{k, i}$ hội tụ đều trên $P_\nu$. Lát cắt $\sum_i c_it_i$ của $\mathcal{F}$ trên $P_\nu$ không phụ thuộc vào cách chọn các $c_{k, i}$ và các phần tử sinh $t_i$. Ta gọi lát cắt này là $\sum_k s_k$.
3. Giả sử mọi $s_k$ đều là lát cắt ở gần $K_{\nu + 1}$ với $\sum_k|s_k|_{\nu + 1} < \infty$. Khi đó thu hẹp về $P_\nu$ của tổng trên $P_{\nu + 1}$ là tổng trên $P_\nu$.
:::

::: proof
*Phần 1.* Theo phần 3 của @lem:stei-polyhedron, có một ma trận $A$ gồm các hàm chỉnh hình ở gần $K_\nu$ với $t^{(\nu + 1)} = t^{(\nu)}A$. Nếu $s = \sum_i c_it^{(\nu + 1)}_i$ ở gần $K_{\nu + 1}$, thì ở gần $K_\nu$, $s$ có các hệ số $\sum_j A_{ij}c_j$ đối với $t^{(\nu)}$. Vậy ta có thể lấy $C_\nu$ là giá trị lớn nhất của $\sum_j|A_{ij}|$ trên $K_\nu$ theo mọi $i$.

*Phần 2.* Các chuỗi hội tụ đều trên $K_\nu$, vì $\sum_k(|s_k|_\nu + 2^{-k})$ hữu hạn. Vậy các tổng chỉnh hình trên tập mở $P_\nu$. Cho $\tilde t_1, \dots, \tilde t_r$ là các lát cắt khác sinh ra $\mathcal{F}$ trên một tập mở $V \subseteq P_\nu$, và cho $s_k = \sum_j \tilde c_{k, j}\tilde t_j$ trên $V$ với các chuỗi $\tilde c_j = \sum_k \tilde c_{k, j}$ hội tụ đều trên $V$. Gọi $\mathcal{R}$ là hạt nhân của ánh xạ
$$ \mathcal{O}^{p + r} \to \mathcal{F} , \qquad (g, \tilde g) \mapsto \sum_i g_it_i - \sum_j \tilde g_j\tilde t_j \qquad \text{trên } V . $$
Với mỗi $n$, bộ gồm các tổng riêng của mọi $c_i$ và $\tilde c_j$ đến $k = n$ thuộc $\mathcal{R}(V)$, vì cả hai tổ hợp đều là $s_1 + \dots + s_n$. Theo @thm:wprp-closure, một giới hạn đều địa phương của các bộ có mầm trong một môđun con của $\mathcal{O}_x^{p + r}$ cũng có mầm trong môđun con này. Ta dùng điều này trong một bản đồ tại mỗi điểm $x \in V$. Vậy bộ các giới hạn thuộc $\mathcal{R}(V)$, tức là $\sum_i c_it_i = \sum_j \tilde c_j\tilde t_j$ trên $V$.

*Phần 3.* Đây là phần 2 với $V = P_\nu$, trong đó $\tilde t$ và $\tilde c$ là các thu hẹp của $t^{(\nu + 1)}$ và của các hệ số tương ứng.
:::

::: lemma lem:stei-density (Xấp xỉ các lát cắt) {lean="none: dựa trên lem:stei-polyhedron và lem:stei-polynomials"}
Cho $s$ là một lát cắt của $\mathcal{F}$ ở gần $K_\nu$ và $\varepsilon > 0$. Khi đó có một lát cắt $u$ ở gần $K_{\nu + 1}$ với $|s - u|_\nu < \varepsilon$.
:::

::: proof
Bộ $t = t^{(\nu + 1)}$ cũng sinh ra $\mathcal{F}$ ở gần tập nhỏ hơn $K_\nu$. Vậy $s = \sum_i c_it_i$ ở gần $K_\nu$ theo @lem:stei-polyhedron, và $c_i = g_i \circ F$ với $g_i$ chỉnh hình ở gần $Q^N$. Ở đây $F$ là ánh xạ ứng với $K_\nu$, và các thành phần của $F$ chỉnh hình trên cả $X$. Theo @lem:stei-polynomials, có các đa thức $h_i$ với $|h_i - g_i| \le \delta$ trên $Q^N$. Khi đó $h_i \circ F \in \mathcal{O}(X)$, và $u = \sum_i(h_i \circ F)t_i$ là một lát cắt ở gần $K_{\nu + 1}$. Ở gần $K_\nu$ ta có $s - u = \sum_i(c_i - h_i \circ F)t_i$, và $|c_i - h_i \circ F| \le \delta$ trên $K_\nu$. Với $t = t^{(\nu)}A$ như trong chứng minh trước, ta được $|s - u|_\nu \le C_\nu\delta$. Chọn $\delta$ đủ nhỏ.
:::

Với $X = \mathbb{C}$ và $\mathcal{F} = \mathcal{O}$, đây là việc xấp xỉ các hàm chỉnh hình trên một hình vuông bằng các đa thức. Chứng minh tiếp theo mở rộng chứng minh cổ điển của định lý Mittag-Leffler, trong đó người ta cộng vào mỗi phần chính một đa thức làm cho chuỗi hội tụ.

## Cả đa tạp

::: theorem thm:stei-b (Cartan) {lean="none: thư viện không có đa tạp Stein, cũng không có bó giải tích mạch lạc"}
Cho $X$ là một đa tạp Stein và $\mathcal{F}$ là một bó mạch lạc trên $X$.

1. Ta có $H^q(X, \mathcal{F}) = 0$ với mọi $q \ge 1$.
2. Với mỗi $x \in X$, các mầm của các lát cắt toàn cục $s \in \mathcal{F}(X)$ sinh ra thớ $\mathcal{F}_x$ như một $\mathcal{O}_{X, x}$-môđun.
:::

Phần 1 là **định lý B của Cartan**, và phần 2 là **định lý A của Cartan**.

::: proof
Kế hoạch có bốn bước.

1. Đối đồng điều của $X$ được tạo thành từ giới hạn và giới hạn dẫn xuất của đối đồng điều của các $P_\nu$.
2. Ở gần mỗi $K_\nu$, đối đồng điều bằng $0$. Khi đó chỉ còn lại giới hạn dẫn xuất của các nhóm lát cắt $\mathcal{F}(P_\nu)$, với $q = 1$.
3. Giới hạn dẫn xuất này bằng $0$. Ta sửa các lát cắt cho trước bằng các lát cắt mở rộng được xa hơn, để một chuỗi hội tụ.
4. Định lý A suy ra từ Định lý B đối với bó các lát cắt triệt tiêu tại $x$, và từ bổ đề Nakayama.

*Bước 1.* Cho $\mathcal{F} \to \mathcal{E}$ là một giải thức bằng các bó nhão $\mathcal{E}^n$ trên $X$. Các phức $\mathcal{E}(P_\nu)$ tạo thành một tháp. Các ánh xạ của tháp là toàn ánh, vì các $\mathcal{E}^n$ nhão, và giới hạn của tháp là $\mathcal{E}(X)$ theo các tiên đề của bó. Theo @thm:drvf-flasque, các phức này có đối đồng điều $H^q(P_\nu, \mathcal{F})$ và $H^q(X, \mathcal{F})$. Vậy với $q \ge 1$, @thm:drvf-milnor cho ta dãy khớp
$$ 0 \to R^1\lim H^{q - 1}(P_\nu, \mathcal{F}) \to H^q(X, \mathcal{F}) \to \lim H^q(P_\nu, \mathcal{F}) \to 0 . $$ {#eq:stei-milnor}

*Bước 2.* Cho $q \ge 1$ và $\alpha \in H^q(P_{\nu + 1}, \mathcal{F})$. Tập $P_{\nu + 1}$ là một lân cận của $K_\nu$, và $H^q(K_\nu, \mathcal{F}) = 0$ theo @lem:stei-polyhedron. Vậy $\alpha$ bằng $0$ trên một lân cận nào đó của $K_\nu$, và do đó trên $P_\nu$. Ánh xạ $H^q(P_{\nu + 1}, \mathcal{F}) \to H^q(P_\nu, \mathcal{F})$ bằng $0$. Vậy giới hạn của các nhóm này bằng $0$, và giới hạn dẫn xuất của chúng bằng $0$ theo @prop:drvf-mittag-leffler. Theo @eq:stei-milnor, điều này chứng minh $H^q(X, \mathcal{F}) = 0$ với $q \ge 2$, và $H^1(X, \mathcal{F}) = R^1\lim \mathcal{F}(P_\nu)$.

*Bước 3.* Theo @thm:drvf-lim, giới hạn dẫn xuất là đối hạt nhân của ánh xạ $(x_\nu) \mapsto (x_\nu - x_{\nu + 1}|_{P_\nu})$ trên $\prod_\nu \mathcal{F}(P_\nu)$. Vậy giả sử $y_\nu \in \mathcal{F}(P_\nu)$ được cho trước với mọi $\nu$. Ta tìm $x_\nu \in \mathcal{F}(P_\nu)$ với
$$ x_\nu - x_{\nu + 1} = y_\nu \qquad \text{trên } P_\nu . $$ {#eq:stei-lim-one}
Tổng $y_\nu + y_{\nu + 1} + \cdots$ sẽ là một nghiệm, nhưng tổng này không nhất thiết hội tụ. Lát cắt $z_\nu = y_{\nu + 1}$ xác định ở gần $K_\nu$, vì $K_\nu \subseteq P_{\nu + 1}$. Ta chọn lần lượt các lát cắt $v_\nu$ ở gần $K_\nu$. Đặt $v_1 = 0$. Khi đã biết $v_\nu$, @lem:stei-density với $s = v_\nu - z_\nu$ cho ta $v_{\nu + 1}$ ở gần $K_{\nu + 1}$ sao cho
$$ e_\nu = z_\nu - v_\nu + v_{\nu + 1} \qquad \text{thỏa mãn} \qquad |e_\nu|_\mu \le 2^{-\nu} \text{ với } \mu = 1, \dots, \nu . $$ {#eq:stei-small}
Để có điều này, chỉ cần $|e_\nu|_\nu$ nhỏ, theo phần 1 của @lem:stei-norm. Bạn thấy các lát cắt này trong @fig:stei-exhaustion. Cố định $\mu$. Mọi $e_k$ với $k \ge \mu$ là các lát cắt ở gần $K_\mu$, và $\sum_{k \ge \mu}|e_k|_\mu < \infty$. Theo @lem:stei-norm, tổng $E_\mu = \sum_{k \ge \mu}e_k$ là một lát cắt trên $P_\mu$, và $E_\mu - E_{\mu + 1} = e_\mu$ trên $P_\mu$. Đặt
$$ x_\nu = y_\nu + v_\nu + E_\nu \in \mathcal{F}(P_\nu) . $$
Trên $P_\nu$ ta được
$$ x_\nu - x_{\nu + 1} = y_\nu - y_{\nu + 1} + v_\nu - v_{\nu + 1} + e_\nu = y_\nu - y_{\nu + 1} + z_\nu = y_\nu . $$
Vậy giới hạn dẫn xuất bằng $0$, và $H^1(X, \mathcal{F}) = 0$.

*Bước 4.* Cho $x \in X$ và cho $\mathfrak{m} \subseteq \mathcal{O}_X$ là bó các hàm triệt tiêu tại $x$. Trong một bản đồ quanh $x$, bó này được sinh ra bởi các tọa độ, và ở ngoài $x$, nó là $\mathcal{O}_X$. Vậy $\mathfrak{m}\mathcal{F}$ là một bó con kiểu hữu hạn của $\mathcal{F}$, và mạch lạc theo @cor:ochr-calculus. Thương $\mathcal{F}/\mathfrak{m}\mathcal{F}$ có thớ $\mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x$ tại $x$ và thớ $0$ ở mọi điểm khác. Vậy nhóm các lát cắt toàn cục của thương này chính là thớ đó. Theo phần 1, dãy
$$ \mathcal{F}(X) \to \mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x \to H^1(X, \mathfrak{m}\mathcal{F}) = 0 $$ {#eq:stei-values}
là khớp. Do đó có hữu hạn lát cắt toàn cục sinh ra $\mathcal{F}_x$ modulo $\mathfrak{m}_x\mathcal{F}_x$. Vành $\mathcal{O}_{X, x}$ là vành địa phương với iđêan tối đại $\mathfrak{m}_x$, và $\mathcal{F}_x$ hữu hạn sinh. Theo @cor:jrad-lift-generators, các lát cắt này sinh ra $\mathcal{F}_x$.
:::

::: figure fig:stei-exhaustion {fig=n15-stei-exhaustion width=0.95}
Phép sửa trong Bước 3. Lát cắt $v_\nu - z_\nu$ chỉ xác định ở gần $K_\nu$. Lát cắt $v_{\nu + 1}$ xác định ở gần tập lớn hơn $K_{\nu + 1}$ và gần bằng $v_\nu - z_\nu$ trên $K_\nu$. Hiệu $e_\nu$ nhỏ trên $K_\nu$.
:::

Định lý A là một phát biểu về từng thớ. Định lý này không nói rằng có hữu hạn lát cắt toàn cục sinh ra mọi thớ cùng một lúc. Ở gần một tập compact thì hữu hạn lát cắt là đủ, theo @lem:ochr-near.

::: check chk:stei-theorem-b
1. Cho $X = \mathbb{C}$ và cho $\mathcal{F}$ là bó iđêan của tập các số nguyên. Tìm một lát cắt toàn cục sinh ra mỗi thớ.
2. Trong Bước 3, giả sử mọi $y_\nu$ là thu hẹp của các lát cắt toàn cục $Y_\nu \in \mathcal{F}(X)$. Tìm một nghiệm của @eq:stei-lim-one mà không dùng chuỗi nào.
3. Những phần nào của chứng minh dùng giả thiết đa tạp là đa tạp Stein?
:::
