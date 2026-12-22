---
title: "Lời giải"
source: content/G7-algebraic-varieties/12-spaces-with-functions/solutions.md
source_hash: "f55f6ec4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vspc-opening
1. Có. Vì $\operatorname{char} k \ne 2$, ta có thể dùng tọa độ $s' = s/2$ trên trang thứ hai. Khi đó $s' = 1/t$, và đây là phép dán của $\mathbb{P}^1$.
2. Các cặp với $f(t) = g(t)$ với mọi $t \ne 0$. Khi đó $f$ và $g$ là cùng một đa thức.
3. Hàm $1/(1 + t)$ có giá trị $1$ tại $t = 0$. Trên trang thứ hai nó là $s/(s + 1)$, với giá trị $0$ tại $s = 0$.
:::

::: answer chk:vspc-spaces
1. Có, không có gì phải thử. Mọi ánh xạ giữa hai không gian như thế đều là một cấu xạ.
2. Đây là phần 1 của @prop:vspc-to-affine với $Y = \mathbb{A}^1$, khi $n = 1$.
3. Tất cả các hàm $Z \to k$. Mỗi điểm của $Z$ là mở trong $Z$, và trên một điểm thì mọi hàm là thu hẹp của một hằng.
:::

::: answer chk:vspc-affine
1. Hai điểm, chẳng hạn $V(x^2 - x) \subseteq \mathbb{A}^1$. Các iđêan tối đại là $k \times 0$ và $0 \times k$.
2. Hypebol $xy = 1$. Ánh xạ $(x, y) \mapsto x$ là một đẳng cấu lên $D(x) = \mathbb{A}^1 \setminus \{ 0 \}$.
3. Lớp của $x$ khác $0$, nhưng bình phương của nó bằng $0$. Một hàm với $f^2 = 0$ chỉ có giá trị $0$, nên $f = 0$.
:::

::: answer chk:vspc-gluing
1. Ta có $\varphi_{20}(u'', v'') = (v''/u'', 1/u'')$ với $u'' \ne 0$. Khi đó $\varphi_{20}(1/v, u/v) = (u, v)$.
2. Tập $\Gamma_{12}$ là rỗng nên nó là đóng, và kết quả là tách. Nó đẳng cấu với hai đường thẳng $y(y - 1) = 0$ trong $\mathbb{A}^2$, nên nó là afin.
3. Trong bước về các mảnh. Tập $\varphi_{ij}(V \cap U_{ij})$ là mở trong $U_{ji}$, và ta cần nó là mở trong $X_j$. Không có điều này, $\psi_i(X_i)$ không nhất thiết là mở trong $X$.
:::

::: answer chk:vspc-complete
1. Cho $X \subseteq \mathbb{A}^n$. Cả $n$ tọa độ đều là các hàm chính quy, nên chúng là hằng theo @prop:vspc-complete.
2. Tích là một đa tạp theo @prop:vspc-separated. Phép chiếu $X \times Y \times T \to T$ là hợp thành của $X \times (Y \times T) \to Y \times T$ và $Y \times T \to T$. Cả hai đều gửi các tập đóng thành các tập đóng.
3. Theo @prop:vspc-curves ta có thể giả sử $C$ là xạ ảnh. Khi đó $C \setminus \{ p \}$ là afin theo @cor:cdiv-affine. Nó có vô hạn điểm, nên một trong các tọa độ của nó không phải là hằng.
:::

::: answer chk:vspc-normal
1. Đường cong $xy = 0$ là khả quy, nên nó không phải là một đa tạp chuẩn tắc. Đường cong $y = x^2$ đẳng cấu với $\mathbb{A}^1$, nên nó là chuẩn tắc.
2. Đặt $t = y/x^2$. Khi đó $t^2 = x$ và $y = t^5$ trên đường cong, nên $t$ là nguyên, và vành là $k[t^2, t^5]$ với trường $k(t)$. Phép chuẩn hóa là $\mathbb{A}^1$ với $\nu(t) = (t^2, t^5)$.
3. Đường cong $\tilde{C}$ là chuẩn tắc, nên nó trơn theo @prop:vspc-codimension-two. Do đó nó đẳng cấu với một đường cong xạ ảnh trơn với trường hàm $k(C)$.
:::

::: answer chk:vspc-quotients
1. Vành các bất biến là $k[t^2]$, nên thương là $\mathbb{A}^1$ với ánh xạ $t \mapsto t^2$.
2. Các đơn thức $x^3$, $x^2y$, $xy^2$, $y^3$.
3. Một đơn thức bậc $d$ được nhân với một lũy thừa của $c$ với số mũ $\pm d$. Vì $k$ vô hạn, chỉ các hằng là bất biến. Chúng không tách được bất kỳ hai quỹ đạo nào.
:::

::: answer chk:vspc-line-bundles
1. Ta có $s_1(s) = s^3 s_0(1/s) = s - s^2$. Các không điểm là các điểm $t = 0$, $t = 1$ và $s = 0$.
2. Tích của các hàm chuyển $(x_j/x_i)^d$ và $(x_j/x_i)^e$ là $(x_j/x_i)^{d + e}$.
3. Gọi $(s_i)$ là lát cắt đó. Khi đó $g_{ij} = s_i \cdot 1 \cdot s_j^{-1}$ với các hàm chính quy $s_i$ không có không điểm. Vậy phân thớ là tầm thường theo phần 2 của @prop:vspc-transition.
:::

## Bài tập

::: solution exr:vspc-two-origins
Một hàm chính quy trên $X$ là một cặp đa thức $f(t)$ và $g(s)$ với $f(t) = g(t)$ với mọi $t \ne 0$, nên $f = g$. Do đó $\mathcal{O}_X(X) = k[t]$. Đa tạp với vành này là $\mathbb{A}^1$, và $\varepsilon : X \to \mathbb{A}^1$ được cho bởi hàm $t$. Nó gửi cả hai gốc đến $0$. Vậy $\varepsilon$ không phải là đơn ánh, và $X$ không phải là afin theo @prop:vspc-affine-test.
:::

::: solution exr:vspc-o-two
Ta có $g_{01} = t^2$ và $g_{10} = s^2$. Các dạng $x_0^2$, $x_0x_1$, $x_1^2$ cho cơ sở $(1, s^2)$, $(t, s)$, $(t^2, 1)$ gồm các cặp $(s_0, s_1)$. Cho $s_0 = a + bt + ct^2$ và $s_1 = as^2 + bs + c$. Lát cắt bằng $0$ tại $t = 0$ khi và chỉ khi $a = 0$, và tại $t = \infty$ khi và chỉ khi $c = 0$. Vậy nó là $b \, (t, s)$ với $b \ne 0$, và lát cắt này không có không điểm nào khác.
:::

::: solution exr:vspc-swap
Đặt $e_1 = x + y$ và $e_2 = xy$. Một đa thức là bất biến khi và chỉ khi các hệ số của $x^ay^b$ và $x^by^a$ luôn bằng nhau. Vậy các bất biến là các tổ hợp tuyến tính của các $(xy)^b$ và của các $(xy)^b(x^m + y^m)$ với $m \ge 1$. Đặt $p_m = x^m + y^m$. Khi đó $p_1 = e_1$, $p_2 = e_1^2 - 2e_2$ và $p_m = e_1p_{m - 1} - e_2p_{m - 2}$ với $m \ge 3$. Vậy mọi bất biến đều thuộc $k[e_1, e_2]$.

Các phần tử $x$ và $y$ là các không điểm của $T^2 - e_1T + e_2$. Vậy $k(x, y)$ là đại số trên $k(e_1, e_2)$, và $e_1, e_2$ độc lập đại số. Vành các bất biến là một vành đa thức hai biến, và thương là $\mathbb{A}^2$ với ánh xạ $(x, y) \mapsto (x + y, xy)$.
:::

::: solution exr:vspc-not-prevariety
Mọi tập đều mở và mọi hàm đều chính quy, nên cả ba điều kiện đều đúng. Nếu $p_1, p_2, \dots$ là các điểm khác nhau của $X$ thì các tập $X \setminus \{ p_1, \dots, p_m \}$ là đóng, và chúng tạo thành một xích vô hạn giảm ngặt. Theo phần 3 của @lem:vspc-prevariety, $X$ không phải là một tiền đa tạp.

Với ví dụ thứ hai, cho $X$ là vô hạn với các tập mở đã cho, và gọi các hàm hằng là chính quy. Điều kiện thứ nhất là rõ ràng. Với điều kiện thứ hai, hai tập mở khác rỗng bất kỳ cắt nhau, nên một hàm là hằng trên mỗi $U_i$ thì là hằng trên hợp. Với điều kiện thứ ba, $D(f)$ là rỗng hoặc là cả tập. Giả sử $X$ là một tiền đa tạp, và cho $U$ là một tập con mở afin khác rỗng. Vành của nó là $k$, nên $U$ là một điểm theo @thm:vspc-affine. Khi đó $X$ là một hợp hữu hạn các điểm, mâu thuẫn.
:::

::: solution exr:vspc-affine-intersection
Theo @prop:vspc-products, $U \times V$ là một tập con mở afin của $X \times X$, và vành của nó được sinh bởi các tích $f(p)g(q)$ với $f \in k[U]$ và $g \in k[V]$. Ánh xạ $\delta : U \cap V \to U \times V$, $p \mapsto (p, p)$, là một cấu xạ. Ảnh $Z = \Delta_X \cap (U \times V)$ của nó là đóng, vì $X$ là tách. Phép chiếu thứ nhất là một cấu xạ $Z \to U \cap V$ và là ánh xạ ngược của $\delta$. Vậy $U \cap V$ đẳng cấu với một tập con đóng của một đa tạp afin, và nó là afin.

Một hàm chính quy trên tập con đóng $Z$ của đa tạp afin $U \times V$ là thu hẹp của một phần tử của $k[U \times V]$. Phần tử này là một tổng hữu hạn các tích $f(p)g(q)$. Trên $U \cap V$ nó trở thành tổng của các tích $f|_{U \cap V} \cdot g|_{U \cap V}$.
:::

::: solution exr:vspc-plane-two-origins
Hai trang $X_1$ và $X_2$ là các tập mở afin. Giao của chúng đẳng cấu với $\mathbb{A}^2 \setminus \{ (0, 0) \}$, vốn không phải là afin theo @prop:mrat-punctured. Vậy kết quả không phải là một đa tạp, và điều kiện không được thỏa mãn là tính tách. Ta cũng thấy điều này trực tiếp: $\Gamma_{12}$ là tập các cặp $(p, p)$ với $p \ne (0, 0)$, và bao đóng của nó chứa cặp gồm hai gốc.
:::

::: solution exr:vspc-same-morphisms
*1 và 2.* Cả hai điều kiện đều nói rằng $\varphi$ là liên tục và $f \circ \varphi$ chính quy trên $\varphi^{-1}(V)$ với mỗi hàm chính quy $f$ trên một tập mở $V$. Vậy chúng là một.

*2 kéo theo 3.* Cho $p \in X$. Theo @prop:mrat-affine-basis có một lân cận mở afin $V$ của $\varphi(p)$. Cho $\iota : V \to \mathbb{A}^m$ là một đẳng cấu lên một tập con đóng, và đặt $U = \varphi^{-1}(V)$. Các tọa độ của $\iota$ là các hàm chính quy trên $V$. Vậy các hợp thành của chúng với $\varphi$ chính quy trên $U$.

*3 kéo theo 2.* Theo phần 1 của @prop:vspc-to-affine, ánh xạ $\varphi : U \to V$ là một cấu xạ, nên nó là một cấu xạ vào $Y$. Các tập $U$ cho mọi điểm $p$ là một phủ mở của $X$. Vậy $\varphi$ là một cấu xạ.
:::

::: solution exr:vspc-ufd
1. Theo @prop:intx-ufd-normal vành $k[X]$ là đóng nguyên. Theo @prop:intx-normal-local các địa phương hóa của nó tại các iđêan tối đại là đóng nguyên, và đây là các vành địa phương của $X$.
2. Vành là $A = k[s^2, st, t^2]$, và đa tạp là chuẩn tắc theo @ex:vspc-cone-normal. Mọi phần tử của $A$ chỉ có các hạng tử bậc chẵn. Cho $st = fg$ với $f, g \in A$. Các bậc của $f$ và $g$ là chẵn với tổng $2$, nên một trong hai là hằng. Vậy $st$ bất khả quy trong $A$, và tương tự $s^2$ và $t^2$ là bất khả quy. Phương trình $(st)^2 = s^2 \cdot t^2$ cho hai cách phân tích, và $st$ không phải là một bội hằng số của $s^2$ hay $t^2$. Vậy $A$ không phải là một miền phân tích duy nhất.
:::

::: solution exr:vspc-quartic
Đa thức $x^3(x + 1)$ không phải là một bình phương trong $k[x]$, nên $y^2 - x^3(x + 1)$ bất khả quy. Gọi $A$ là vành của đường cong và đặt $w = y/x$. Khi đó $w^2 = x^2 + x$, nên $w$ nguyên trên $A$. Đặt $z = w - x$. Khi đó $z^2 + 2zx = x$, và do đó
$$ x = \frac{z^2}{1 - 2z} , \qquad w = z + x , \qquad y = xw . $$
Vậy trường là $k(z)$. Ta chứng tỏ rằng $k[x, w] = k[x, z]$ là vành $R$ gồm các phân thức $f/(1 - 2z)^m$ với $f \in k[z]$. Bao hàm thức $k[x, z] \subseteq R$ là rõ ràng. Nếu $\operatorname{char} k = 2$ thì $R = k[z]$. Nếu $\operatorname{char} k \ne 2$, đặt $e = 1 - 2z$. Khi đó $4z^2 = 1 - 2e + e^2$ và $4x = 1/e - 2 + e$, nên $1/e \in k[x, z]$.

Vành $R$ là một địa phương hóa của $k[z]$, nên nó là đóng nguyên. Nó được sinh trên $A$ bởi phần tử nguyên $w$. Vậy $R = \overline{A}$. Phép chuẩn hóa là đường thẳng với tọa độ $z$, bỏ đi điểm $z = 1/2$ nếu $\operatorname{char} k \ne 2$, và $\nu$ được cho bởi các công thức này.

Trong đặc số $2$ nó là $\mathbb{A}^1$, với $\nu(z) = (z^2, z^3 + z^4)$. Trong mọi đặc số khác nó không đẳng cấu với $\mathbb{A}^1$, vì $1 - 2z$ là một phần tử khả nghịch không phải là hằng. Điểm $x = y = 0$ có $z = 0$ là nghịch ảnh duy nhất.
:::

::: solution exr:vspc-products
*Một nhận xét.* Cho $P$ là một tiền đa tạp trên tập $X' \times Y'$ với tính chất của mệnh đề, và cho $U \subseteq X'$ và $V \subseteq Y'$ là mở. Tập $U \times V$ là mở trong $P$, vì nó là giao của các nghịch ảnh của $U$ và $V$ dưới các phép chiếu. Một ánh xạ $T \to U \times V$ là một cấu xạ khi và chỉ khi nó là một cấu xạ vào $P$. Vậy $U \times V$, xem như một tập con mở của $P$, có tính chất đó đối với $U$ và $V$.

*Xây dựng.* Cho $X = \bigcup_i X_i$ và $Y = \bigcup_j Y_j$ là các phủ mở afin hữu hạn, và cho $P_{ij} = X_i \times Y_j$ là các tích afin. Tập $(X_i \cap X_l) \times (Y_j \cap Y_m)$ là mở trong $P_{ij}$ và trong $P_{lm}$. Theo nhận xét, cả hai cấu trúc trên nó đều có tính chất đó, nên chúng bằng nhau theo tính duy nhất. Vậy ta có thể dán các $P_{ij}$ bằng các ánh xạ đồng nhất của các tập này. Các điều kiện @eq:vspc-inverse và @eq:vspc-triple là rõ ràng. Theo @thm:vspc-gluing ta được một tiền đa tạp trên tập $X \times Y$ mà trong đó mỗi $P_{ij}$ là một tập con mở với cấu trúc của nó.

*Tính chất.* Các phép chiếu là các cấu xạ trên mỗi $P_{ij}$, nên chúng là các cấu xạ. Cho $\alpha : T \to X$ và $\beta : T \to Y$ là các cấu xạ. Các tập $\alpha^{-1}(X_i) \cap \beta^{-1}(Y_j)$ là một phủ mở của $T$. Trên mỗi tập đó, $(\alpha, \beta)$ là một cấu xạ vào $P_{ij}$. Vậy $(\alpha, \beta)$ là một cấu xạ.

*Các tập mở afin.* Cho $U \subseteq X$ và $V \subseteq Y$ là afin và mở. Theo nhận xét, tập con mở $U \times V$ của $X \times Y$ có tính chất đó đối với $U$ và $V$. Theo tính duy nhất nó là tích afin, với vành $k[U] \otimes_k k[V]$.

*Các nhân tử bất khả quy.* Cho $X$ và $Y$ bất khả quy, và lấy mọi $X_i$ và $Y_j$ khác rỗng. Chúng bất khả quy, nên $P_{ij}$ bất khả quy theo @thm:avar-product. Hai tập $P_{ij}$ và $P_{lm}$ cắt nhau, vì $X_i \cap X_l$ và $Y_j \cap Y_m$ khác rỗng. Cho $W$ và $W'$ là các tập con mở khác rỗng của $X \times Y$. Khi đó $W$ cắt một $P = P_{ij}$ nào đó, và $W'$ cắt một $P' = P_{lm}$ nào đó. Trong tập bất khả quy $P$ các tập mở $W \cap P$ và $P \cap P'$ cắt nhau, nên $W$ cắt $P'$. Trong tập bất khả quy $P'$ các tập mở $W \cap P'$ và $W' \cap P'$ cắt nhau. Vậy $W \cap W' \ne \emptyset$.
:::

::: solution exr:vspc-cyclic-three
*Vành.* Vì $\omega^2 = \omega^{-1}$, một đơn thức $x^ay^b$ là bất biến khi và chỉ khi $a \equiv b \pmod 3$. Khi đó nó là một lũy thừa của $xy$ nhân với một lũy thừa của $x^3$ hoặc của $y^3$. Vậy vành các bất biến là $k[x^3, y^3, xy]$.

Cho $\alpha : k[u, v, w] \to k[x, y]$ là đồng cấu với $u \mapsto x^3$, $v \mapsto y^3$, $w \mapsto xy$. Đa thức $uv - w^3$ thuộc hạt nhân. Modulo $uv - w^3$, mỗi đa thức là một tổ hợp tuyến tính của các đơn thức $u^aw^c$ với $a \ge 0$ và $v^bw^c$ với $b \ge 1$. Các ảnh $x^{3a + c}y^c$ và $x^cy^{3b + c}$ của chúng là các đơn thức khác nhau, nên chúng độc lập tuyến tính. Vậy hạt nhân được sinh bởi $uv - w^3$, và thương là mặt $uv = w^3$.

*Các điểm kỳ dị.* Hạt nhân là iđêan của mặt, nên ta dùng các đạo hàm của $uv - w^3$. Chúng là $v$, $u$ và $-3w^2$. Vì $\operatorname{char} k \ne 3$, cả ba chỉ cùng bằng $0$ tại gốc tọa độ, và gốc nằm trên mặt. Vậy gốc tọa độ là điểm kỳ dị duy nhất.

*Tính chuẩn tắc.* Mặt phẳng là chuẩn tắc, và sau @thm:vspc-quotient ta đã chứng tỏ rằng thương của một đa tạp afin chuẩn tắc là chuẩn tắc.
:::

::: solution exr:vspc-picard-pn
Ánh xạ là một đồng cấu, vì tích của các hàm chuyển của $\mathcal{O}(d)$ và $\mathcal{O}(e)$ cho $\mathcal{O}(d + e)$.

*Đơn ánh.* Cho $\mathcal{O}(d)$ là tầm thường. Khi đó $\mathcal{O}(-d)$ cũng là tầm thường. Hằng số $1$ là một lát cắt của phân thớ tầm thường, nên cả hai phân thớ đều có một lát cắt khác $0$. Theo @prop:vspc-sections ta có $d \ge 0$ và $-d \ge 0$, nên $d = 0$.

*Cấp dọc theo một dạng.* Cho $P$ là một dạng bất khả quy. Một phần tử khác không $g \in k(\mathbb{P}^n)$ là một thương $a/b$ của hai dạng cùng bậc không có nhân tử chung. Gọi $v_P(g)$ là số mũ của $P$ trong $a$ trừ đi số mũ của $P$ trong $b$. Khi đó $v_P(gg') = v_P(g) + v_P(g')$. Nếu $g$ chính quy và không có không điểm trên một tập mở cắt $V(P)$ thì $v_P(g) = 0$, vì cả $a$ và $b$ đều không triệt tiêu tại một điểm nào của tập này. Ngược lại, cho $v_P(g) = 0$ với mọi $P$ mà $V(P)$ cắt tập mở $U$. Khi đó $a$ và $b$ không có không điểm trên $U$. Vậy $g$ chính quy và không có không điểm trên $U$.

*Toàn ánh.* Cho $\mathcal{L}$ có các hàm chuyển $g_{ij}$ đối với phủ $U_1, \dots, U_r$. Chúng là các phần tử khác không của $k(\mathbb{P}^n)$. Cho $P$ là một dạng bất khả quy, và cho $U_i$ và $U_j$ cắt $V(P)$. Vì $V(P)$ bất khả quy, $U_i \cap U_j$ cũng cắt $V(P)$. Vậy $v_P(g_{ij}) = 0$, và từ $g_{i1} = g_{ij}g_{j1}$ ta được $v_P(g_{i1}) = v_P(g_{j1})$. Gọi $n_P$ là số chung này với mọi $i$ mà $U_i$ cắt $V(P)$. Chỉ có hữu hạn $n_P$ khác $0$. Đặt
$$ F = \prod_P P^{n_P} , \qquad d = \sum_P n_P \deg P . $$
Bây giờ dùng phủ bởi các tập $U_i \cap \{ x_a \ne 0 \}$, với $a = 0, \dots, n$, và các hàm $h_{ia} = g_{i1} \, x_a^d/F$. Chúng có bậc $0$. Nếu $V(P)$ cắt $U_i \cap \{ x_a \ne 0 \}$ thì $P$ không phải là một bội của $x_a$, và $v_P(h_{ia}) = v_P(g_{i1}) - n_P = 0$. Vậy $h_{ia}$ chính quy và không có không điểm trên tập này. Trên các phần giao
$$ g_{ij} = \frac{g_{i1}}{g_{j1}} = h_{ia} \Bigl( \frac{x_b}{x_a} \Bigr)^d h_{jb}^{-1} . $$
Các nhân tử ở giữa là các hàm chuyển của $\mathcal{O}(d)$. Vậy $\mathcal{L} \cong \mathcal{O}(d)$ theo @prop:vspc-transition.
:::

::: solution exr:vspc-line-quotient
Cho $\pi : \mathbb{P}^1 \to Y = \mathbb{P}^1/G$ là thương của @exr:vspc-orbit-space. Đa tạp $Y$ là ảnh của $\mathbb{P}^1$. Vậy nó bất khả quy, và nó là đầy đủ theo @prop:vspc-complete. Nó được phủ bởi các thương afin $W/G$ với các tập mở $W \subseteq \mathbb{P}^1$. Vành $k[W]$ hữu hạn trên $k[W]^G$, nên $\dim Y = 1$. Vì $W$ là chuẩn tắc, $W/G$ là chuẩn tắc, và theo @prop:vspc-codimension-two $Y$ là trơn. Theo @prop:vspc-curves $Y$ đẳng cấu với một đường cong xạ ảnh trơn.

Cấu xạ $\pi$ là trội, và $Y$ không phải là một điểm. Theo @cor:mrat-luroth $Y$ song hữu tỉ với $\mathbb{P}^1$, nên $k(Y) \cong k(\mathbb{P}^1)$. Theo phần 3 của @cor:cdiv-fields ta có $Y \cong \mathbb{P}^1$.

Với $t \mapsto \omega t$, nhóm biến cả hai trang của $\mathbb{P}^1$ thành chính chúng. Các vành bất biến trên chúng là $k[t^n]$ và $k[s^n]$ với $s = 1/t$. Vậy $Y$ được dán từ hai đường thẳng với các tọa độ $T = t^n$ và $S = s^n$ theo $S = 1/T$. Ánh xạ thương là $[x_0 : x_1] \mapsto [x_0^n : x_1^n]$.
:::

::: solution exr:vspc-bijective
Cho $V \subseteq Y$ là một tập mở afin khác rỗng mà $U = \varphi^{-1}(V)$ là afin và $B = k[U]$ hữu hạn trên $A = k[V]$. Chỉ cần chứng tỏ rằng $U \to V$ là một đẳng cấu, vì các tập $V$ như thế phủ $Y$. Ánh xạ $A \to B$ là đơn ánh, vì $\varphi$ là toàn ánh. Gọi $K \subseteq L$ là các trường các thương. Mở rộng này là hữu hạn, và nó tách được vì $\operatorname{char} k = 0$.

Theo định lý phần tử nguyên thủy (A5, @thm:sepn-primitive-element) ta có $L = K(b)$, và sau khi nhân với một phần tử của $A$ ta có thể lấy $b \in B$. Đa thức tối tiểu $f$ của $b$ trên $K$ có các hệ số trong $A$, vì $A$ là đóng nguyên (@lem:intx-minpoly). Gọi $m$ là bậc của nó và $c \in A$ là biệt thức của nó, khác $0$. Hữu hạn phần tử sinh của $B$ trên $A$ là các đa thức theo $b$ với hệ số trong $K$. Vậy có $h \in A$, $h \ne 0$, với $B_h = A_h[b] \cong A_h[T]/(f)$.

Chọn $q \in V$ với $c(q)h(q) \ne 0$. Các điểm của $U$ trên $q$ là các đồng cấu $B_h \to k$ mở rộng ánh xạ lấy giá trị $A_h \to k$ tại $q$. Chúng ứng với các không điểm của đa thức $f_q \in k[T]$ mà các hệ số là các giá trị tại $q$. Biệt thức của $f_q$ là $c(q) \ne 0$, nên có $m$ điểm. Vì $\varphi$ là song ánh, $m = 1$ và $L = K$. Vậy $B$ nguyên trên $A$ và chứa trong $K$. Vì $A$ là đóng nguyên, $B = A$, và $U \to V$ là một đẳng cấu.

*Các ví dụ.* Phép chuẩn hóa $\mathbb{A}^1 \to V(y^2 - x^3)$, $t \mapsto (t^2, t^3)$, là hữu hạn và song ánh với nguồn chuẩn tắc, nhưng nó không phải là một đẳng cấu. Trong đặc số $p$, ánh xạ $\mathbb{A}^1 \to \mathbb{A}^1$, $t \mapsto t^p$, là hữu hạn và song ánh giữa các đa tạp chuẩn tắc. Nó không phải là một đẳng cấu, vì $k[t^p] \ne k[t]$.
:::

::: solution exr:vspc-hironaka
1. Trên trang $u_1 = 1$ đặt $b = u_2$. Phương trình là $a_2 = a_1b$, nên trang này là một đồ thị trên không gian với các tọa độ $(a_1, b, a_3)$. Trên trang $u_2 = 1$ đặt $c = u_1$. Khi đó $a_1 = a_2c$, và các tọa độ là $(a_2, c, a_3)$. Các trang được dán theo $c = 1/b$, $a_2 = a_1b$. Bên ngoài đường thẳng ta có $[u_1 : u_2] = [a_1 : a_2]$, nên ở đó $\beta$ có ánh xạ ngược $a \mapsto (a, [a_1 : a_2])$. Trên một điểm của đường thẳng, mọi $[u_1 : u_2]$ đều được phép.

2. *Phép nổ trên $V_3$.* Lấy $z = 1$ và các tọa độ $x, y, w$. Phép nổ thứ nhất có các trang sau:
   - trang I với các tọa độ $(x, y, w_1)$ và $w = xw_1$,
   - trang II với các tọa độ $(w, y, x_1)$ và $x = wx_1$, trong đó $x_1 = 1/w_1$.

   Các điểm của $c_2$ có $y = w = 0$. Với $x \ne 0$, nghịch ảnh nằm trên trang I và được cho bởi $y = w_1 = 0$. Bao đóng là đường thẳng $y = w_1 = 0$ của trang I, và nó không cắt trang II. Phép nổ thứ hai thay trang I bằng các trang sau:
   - trang $\mathrm{I}'$ với các tọa độ $(x, y, w_2)$ và $w_1 = yw_2$,
   - trang $\mathrm{I}''$ với các tọa độ $(x, w_1, y_1)$ và $y = w_1y_1$, trong đó $y_1 = 1/w_2$.

   Gọi $X_3$ là kết quả, với các trang II, $\mathrm{I}'$ và $\mathrm{I}''$, và gọi $X_1$ và $X_2$ là các kết quả trên $V_1$ và $V_2$. Gọi $X_4$ là trang $V_4 = \{ w \ne 0 \}$, không cắt đường thẳng nào.

   *Dán.* Ta so sánh $X_3$ và $X_1$ trên $V_3 \cap V_1$, nơi $x \ne 0$ và $z \ne 0$. Trong ba đường thẳng, chỉ $c_2$ có điểm ở đó. Trên tập này $X_3$ là tập các cặp $(p, [v_1 : v_2])$ với $yv_2 = w_1v_1$. Ở đây $w = xw_1$ với $x \ne 0$, nên với $[v_1' : v_2'] = [v_1 : xv_2]$ đây là phương trình $yv_2' = wv_1'$. Với $X_1$ ta tìm được cùng phương trình đó, sai khác một phép đổi như thế. Vậy có một đẳng cấu trên $V_3 \cap V_1$, và nó là ánh xạ đồng nhất bên ngoài $c_2$. Nó là đẳng cấu duy nhất, vì cả hai bên đều là đa tạp và phần bên ngoài $c_2$ là trù mật. Các phần giao khác cũng như thế, và trên $V_i \cap V_4$ không có gì thay đổi. Điều kiện @eq:vspc-triple đúng, vì các đẳng cấu là duy nhất. Theo @thm:vspc-gluing ta được một tiền đa tạp $X$ với một cấu xạ $\psi : X \to \mathbb{P}^3$. Các trang của nó đều là các bản sao của $\mathbb{A}^3$ và đôi một cắt nhau, nên $X$ bất khả quy và trơn, có số chiều $3$.

   *Tính tách.* Tập $B$ là một tập con đóng của $\mathbb{A}^3 \times \mathbb{P}^1$, nên nó là một đa tạp. Ta dùng lập luận của @thm:vspc-normalization: một tiền đa tạp với một cấu xạ vào một đa tạp là tách nếu các phần trên một phủ mở là tách. Vậy $X_1$, $X_2$, $X_3$ là các đa tạp, và do đó $X$ cũng là một đa tạp.

   *Tính đầy đủ.* Gọi một cấu xạ $M \to N$ giữa các đa tạp là *tốt* nếu $M \times T \to N \times T$ gửi các tập đóng thành các tập đóng với mỗi đa tạp $T$. Vì $\mathbb{P}^1$ là đầy đủ, phép chiếu $\mathbb{A}^3 \times \mathbb{P}^1 \to \mathbb{A}^3$ là tốt, và $\beta$ cũng vậy, vì $B$ là đóng. Hợp thành của các cấu xạ tốt là tốt, và tính chất này có thể được thử trên một phủ mở của $N$. Vậy $\psi$ là tốt. Vì $\mathbb{P}^3$ là đầy đủ, $X$ là đầy đủ.

3. Ta mô tả các phần của các thớ trên $X_3$. Điểm $q_3$ là $x = y = w = 0$. Trên trang II thớ của nó là $w = y = 0$, với tọa độ $x_1$. Trên trang $\mathrm{I}'$ thớ là $x = y = 0$, với tọa độ $w_2$. Trên trang $\mathrm{I}''$ thớ là $x = 0$ và $w_1y_1 = 0$, hai đường thẳng cắt nhau. Vậy thớ gồm hai đường cong.
   - Đường cong $l_1^0$ là $x = y_1 = 0$ trên trang $\mathrm{I}''$ và $w = y = 0$ trên trang II, với $x_1 = 1/w_1$.
   - Đường cong $m$ là $x = w_1 = 0$ trên trang $\mathrm{I}''$ và $x = y = 0$ trên trang $\mathrm{I}'$, với $w_2 = 1/y_1$.

   Mỗi đường cong là một bản sao của $\mathbb{P}^1$. Thớ trên điểm $x = e$ của $c_2$, với $e \ne 0$, là $x = e$, $w_1 = 0$ trên trang $\mathrm{I}''$ và $x = e$, $y = 0$ trên trang $\mathrm{I}'$. Đây là một đường cong $l_2$, và với $e = 0$ cùng các phương trình đó cho $m$. Thớ trên điểm $y = e$ của $c_1$, với $e \ne 0$, là $x = 0$, $w_1y_1 = e$ trên trang $\mathrm{I}''$. Đây là một đường cong $l_1$, và với $e = 0$ các phương trình cho $l_1^0 \cup m$.

4. *Các phân thớ đường trên $\mathbb{A}^2$ là tầm thường.* Cho $g_{ij}$ là các hàm chuyển đối với một phủ $U_1, \dots, U_r$ của $\mathbb{A}^2$. Như trong lời giải của @exr:vspc-picard-pn, với các đa thức bất khả quy $P$ thay cho các dạng, ta được $F = \prod P^{n_P}$ sao cho $h_i = g_{i1}/F$ chính quy và không có không điểm trên $U_i$. Khi đó $g_{ij} = h_ih_j^{-1}$.

   *Các đường cong $l_2$ và $m$.* Cho $S_2 \subseteq X_3$ là mặt đóng với $w_1 = 0$ trên trang $\mathrm{I}''$ và $y = 0$ trên trang $\mathrm{I}'$. Nó có hai trang $\mathbb{A}^2$ với các tọa độ $(x, y_1)$ và $(x, w_2)$, và $w_2 = 1/y_1$. Trên mỗi trang $\mathcal{L}$ là tầm thường. Vậy $\mathcal{L}|_{S_2}$ được cho bởi một hàm không có không điểm với $w_2 \ne 0$. Các phần tử khả nghịch của $k[x, w_2, w_2^{-1}]$ là các $\gamma w_2^b$ với $\gamma \in k$, $\gamma \ne 0$. Lấy $\mathrm{I}'$ là trang thứ nhất và $\mathrm{I}''$ là trang thứ hai. Hàm chuyển là $\gamma w_2^b$, và thu hẹp lên mỗi đường cong $x = e$ là $\mathcal{O}(b)$. Vậy mọi $l_2$ này và $m$ đều có bậc $b$.

   *Các đường cong $l_1$ và $l_1^0$.* Cho $S_1 \subseteq X_3$ là mặt đóng với $w = 0$ trên trang II và $x = 0$ trên các trang $\mathrm{I}'$ và $\mathrm{I}''$. Ba trang của nó là các bản sao của $\mathbb{A}^2$ với các tọa độ $(y, x_1)$, $(y, w_2)$ và $(w_1, y_1)$, và $\mathcal{L}$ là tầm thường trên mỗi trang đó. Các trang $\mathrm{I}''$ và II cắt nhau ở nơi $w_1 \ne 0$, nên
   $$ g_{\mathrm{I}'',\mathrm{II}} = \gamma_1 w_1^a , \qquad g_{\mathrm{I}',\mathrm{I}''} = \gamma_2 w_2^{b'} $$
   với các hằng số $\gamma_1, \gamma_2 \ne 0$. Trên $l_1^0$ hàm thứ nhất là hàm chuyển từ $x_1 = 1/w_1$ đến $w_1$, nên bậc là $a$. Trên $m$ hàm thứ hai cho bậc $b'$, nên $b' = b$. Bây giờ $w_1 = yw_2$, và @eq:vspc-cocycle cho
   $$ g_{\mathrm{I}',\mathrm{II}} = \gamma_1\gamma_2 \, y^a \, w_2^{a + b} . $$
   Đường cong $l_1$ với $y = e \ne 0$ nằm trên các trang $\mathrm{I}'$ và II, và $x_1 = 1/(ew_2)$. Vậy bậc của $\mathcal{L}$ trên nó là $a + b$ với mỗi $e$.

   Vậy công thức đúng cho các điểm của $c_1$ trong $V_3$. Các đường cong $l_2$ trên $c_2 \cap V_3$ bao gồm mọi $l_2$, vì các điểm của $c_2$ không nằm trên đường nào khác có $x \ne 0$ và $z \ne 0$. Điều tương tự đúng cho $c_1$, với $y \ne 0$ và $z \ne 0$.

5. Cách xây dựng không thay đổi nếu ta hoán vị vòng quanh các chỉ số $1, 2, 3$. Vậy có các đường cong $l_2^0$ trên điểm chung của $c_2$ và $c_3$, và $l_3^0$ trên điểm chung của $c_3$ và $c_1$. Với $d_i = \deg(\mathcal{L}|_{l_i})$ và $d_i^0 = \deg(\mathcal{L}|_{l_i^0})$ ta có
   $$ d_1 = d_1^0 + d_2 , \qquad d_2 = d_2^0 + d_3 , \qquad d_3 = d_3^0 + d_1 . $$
   Vậy $d_1^0 + d_2^0 + d_3^0 = 0$ với mỗi phân thớ đường $\mathcal{L}$ trên $X$.

   Giả sử $X$ là một đa tạp con đóng của một $\mathbb{P}^N$ nào đó, và cho $\mathcal{L}$ là thu hẹp của $\mathcal{O}(1)$. Cho $l \subseteq X$ là một đường cong với $l \cong \mathbb{P}^1$. Có một dạng tuyến tính triệt tiêu tại một điểm của $l$ mà không triệt tiêu tại một điểm khác. Nó cho một lát cắt của $\mathcal{L}|_l$ có một không điểm và khác $0$. Với $d < 0$ phân thớ $\mathcal{O}(d)$ không có lát cắt nào như thế, và với $d = 0$ các lát cắt là các hằng. Vậy $\deg(\mathcal{L}|_l) \ge 1$. Khi đó $d_1^0 + d_2^0 + d_3^0 \ge 3$, mâu thuẫn. Vậy $X$ không phải là xạ ảnh.
:::

::: solution exr:vspc-orbit-space
*Các quỹ đạo trong các tập mở afin.* Cho $X \subseteq \mathbb{P}^n$ với bao đóng $\overline{X}$, đặt $Z = \overline{X} \setminus X$, và cho $O = \{ p_1, \dots, p_r \}$ là một quỹ đạo. Tập $Z$ là đóng. Với mỗi $i$ điểm $p_i$ không nằm trong tập đóng $Z \cup (O \setminus \{ p_i \})$. Vậy có một dạng $F_i$ triệt tiêu trên tập này mà không triệt tiêu tại $p_i$. Ta nhân $F_i$ với một lũy thừa của một dạng tuyến tính khác $0$ tại $p_i$, sao cho mọi $F_i$ có cùng bậc, ít nhất là $1$. Khi đó $F = F_1 + \dots + F_r$ triệt tiêu trên $Z$ và không triệt tiêu tại điểm nào của $O$. Theo @prop:mrat-veronese ta có thể xem $F$ như một dạng tuyến tính. Vậy phần bù của $V(F)$ trong $\mathbb{P}^n$ là afin, và $U = \overline{X} \setminus V(F)$ cũng là afin. Nó là một tập con mở của $X$ chứa $O$.

Các tập $gU$ với $g \in G$ là afin và mở, và chúng chứa $gO = O$. Theo @exr:vspc-affine-intersection $W = \bigcap_{g \in G} gU$ là afin. Nó chứa $O$, và $G$ biến nó thành chính nó.

*Một tiền đa tạp.* Cho $\pi : X \to X/G$ là ánh xạ đến các quỹ đạo. Một tập $V$ là mở nếu $\pi^{-1}(V)$ là mở, và $f : V \to k$ là chính quy nếu $f \circ \pi$ là chính quy. Ba điều kiện của @def:vspc-space đúng, vì chúng đúng trên $X$. Mọi phủ mở của $X$ có một phủ con hữu hạn, nên hữu hạn tập $W_1, \dots, W_r$ như trên phủ $X$. Vì $\pi^{-1}(\pi(W_i)) = W_i$, tập $\pi(W_i)$ là mở. Theo phần 3 của @thm:vspc-quotient nó là đa tạp afin $W_i/G$. Vậy $X/G$ là một tiền đa tạp.

*Tính tách.* Gọi $\Delta$ là đường chéo của $X/G$. Nghịch ảnh của nó trong $X \times X$ là hợp các đồ thị của hữu hạn phần tử $g \in G$, nên nghịch ảnh này là đóng. Ánh xạ $W_i \times W_j \to \pi(W_i) \times \pi(W_j)$ là toàn ánh, và $k[W_i] \otimes_k k[W_j]$ là một đại số hữu hạn trên $k[W_i]^G \otimes_k k[W_j]^G$. Vậy ánh xạ này là hữu hạn và gửi các tập đóng thành các tập đóng (@prop:vdim-finite). Phần của $\Delta$ trong $\pi(W_i) \times \pi(W_j)$ là ảnh của nghịch ảnh của nó, nên phần đó là đóng. Các tập này phủ tích, và $\Delta$ là đóng.

*Phần 4.* Chứng minh của phần 4 của @thm:vspc-quotient chỉ dùng việc các thớ là các quỹ đạo và phần 3, mà bây giờ phần này là định nghĩa. Vậy nó đúng ở đây.
:::

::: solution exr:vspc-sign-invariants
Đầu vào là $n = (2, 2)$ với các hàng $(1, 1, 0)$ và $(0, 1, 1)$. Chương trình trả về $(2, 0, 0)$, $(0, 2, 0)$, $(0, 0, 2)$ và $(1, 1, 1)$. Với $u = x^2$, $v = y^2$, $w = z^2$ và $m = xyz$ ta có $m^2 = uvw$. Vành $k[x, y, z]$ hữu hạn trên vành các bất biến, nên vành này có số chiều $3$. Do đó hạt nhân của ánh xạ từ vành đa thức theo $u, v, w, m$ là một iđêan nguyên tố có độ cao $1$. Nó chứa $m^2 - uvw$, vốn bất khả quy vì $uvw$ không phải là một bình phương. Vậy không có hệ thức nào khác.

Với mọi phép đổi dấu, các phần tử sinh là $x^2, y^2, z^2$, không có hệ thức nào, và thương là $\mathbb{A}^3$.
:::

::: solution exr:vspc-lean
Đa thức $\prod_{g \in G} (T - gb)$ có hệ số cao nhất $1$, và $b$ là một không điểm, do nhân tử ứng với $g = 1$. Một phần tử $h \in G$ hoán vị các nhân tử, nên nó cố định các hệ số.

```lean
import Mathlib.RingTheory.Invariant.Basic

example {G B : Type*} [Group G] [Finite G] [CommRing B] [MulSemiringAction G B] (b : B) :
    ∃ f : Polynomial (FixedPoints.subring B G), f.Monic ∧ Polynomial.aeval b f = 0 := by
  have : Fintype G := Fintype.ofFinite G
  have hs : ((MulSemiringAction.charpoly G b).coeffs : Set B) ⊆ FixedPoints.subring B G := by
    intro c hc
    obtain ⟨n, -, rfl⟩ := Polynomial.mem_coeffs_iff.mp hc
    exact fun g => MulSemiringAction.smul_coeff_charpoly b n g
  refine ⟨(MulSemiringAction.charpoly G b).toSubring _ hs, ?_, ?_⟩
  · exact (Polynomial.monic_toSubring _ _ hs).mpr (MulSemiringAction.monic_charpoly G b)
  · have h : ((MulSemiringAction.charpoly G b).toSubring _ hs).map
        (algebraMap (FixedPoints.subring B G) B) = MulSemiringAction.charpoly G b :=
      Polynomial.map_toSubring _ _ hs
    rw [Polynomial.aeval_def, ← Polynomial.eval_map, h, MulSemiringAction.eval_charpoly]
```

Trong Mathlib đa thức này có tên `MulSemiringAction.charpoly`. Khẳng định `hs` nói rằng mọi hệ số của nó được $G$ cố định, nên `toSubring` có thể chuyển đa thức đến vành con.
:::
