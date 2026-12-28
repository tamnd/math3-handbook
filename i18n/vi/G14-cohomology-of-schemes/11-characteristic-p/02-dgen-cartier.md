---
title: "Đặc số p và Cartier"
source: content/G14-cohomology-of-schemes/11-characteristic-p/02-dgen-cartier.md
source_hash: "7337c4fa"
translator: agent
reviewed_by: ""
---

Trong mục này, $k$ là một trường bất kỳ có đặc số $p > 0$. Như trong Chương 10, một lược đồ trơn trên $k$ là tách và có kiểu hữu hạn trên $k$.

## Cấu xạ Frobenius tương đối

Trên mỗi lược đồ $X$ trên $k$, ánh xạ $y \mapsto y^p$ của các hàm là một đồng cấu vành. Cùng với ánh xạ đồng nhất trên các điểm, nó cho ta một cấu xạ $X \to X$, gọi là cấu xạ Frobenius tuyệt đối. Cấu xạ này gửi một hằng số $c$ đến $c^p$, nên nó không phải là một cấu xạ trên $k$. Ta sửa điều này bằng cách thay đổi đích.

::: definition def:dgen-frobenius (Cấu xạ Frobenius tương đối) {lean="none: Mathlib có ánh xạ Frobenius của một vành, và ta không tìm thấy cấu xạ Frobenius tương đối của một lược đồ"}
Cho $X$ là một lược đồ trên $k$. *Lược đồ xoắn* $X'$ là phép đổi cơ sở của $X$ dọc theo đồng cấu $k \to k$, $c \mapsto c^p$. Với một hàm $y$ trên một tập mở $U \subset X$, ta viết $y'$ cho hàm kéo lùi của $y$ lên $U'$. **Cấu xạ Frobenius tương đối** của $X$ là cấu xạ $F : X \to X'$ trên $k$ với
$$ F^\ast(y') = y^p . $$ {#eq:dgen-frobenius}
:::

Với $X = \operatorname{Spec} B$ afin, điều này nói rằng $X' = \operatorname{Spec} B'$ với $B' = B \otimes_k k$, trong đó $k$ ở bên phải là một đại số trên $k$ bởi $c \mapsto c^p$. Ta có $y' = y \otimes 1$ và $(cy)' = c^py'$ với $c \in k$. Ánh xạ $F^\ast(y \otimes c) = cy^p$ được xác định tốt, vì $(ay)^pc = y^p \cdot a^pc$. Nó tuyến tính trên $k$. Các ánh xạ này trùng nhau trên các tập afin nhỏ hơn, nên chúng dán lại được.

Nếu $X \subset \mathbb{A}^n$ được cho bởi các đa thức $g_j(z_1, \dots, z_n)$ thì $X' \subset \mathbb{A}^n$ được cho bởi các đa thức có hệ số là lũy thừa bậc $p$ của các hệ số của $g_j$. Cấu xạ $F$ gửi $(z_1, \dots, z_n)$ đến $(z_1^p, \dots, z_n^p)$. Với $k = \mathbb{F}_p$, ta có $X' = X$.

@fig:dgen-frobenius cho thấy $F$ và phép chiếu $W : X' \to X$ với $W^\ast y = y'$.

::: figure fig:dgen-frobenius {fig=g14-dgen-frobenius width=0.95}
Lược đồ $X$, lược đồ xoắn $X'$ của nó và cấu xạ Frobenius tương đối $F$. Hình vuông bên phải là một hình vuông tích thớ trên ánh xạ $c \mapsto c^p$ của $k$. Hợp thành $W \circ F$ là cấu xạ Frobenius tuyệt đối của $X$. Mũi tên xiên nói rằng $F$ là một cấu xạ trên $k$. Các mũi tên nét đứt cho thấy các ảnh của một hàm $y$ qua $W^\ast$ và $F^\ast$.
:::

::: lemma lem:dgen-twist (Các tính chất của lược đồ xoắn) {lean="none: phát biểu nói về các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ trơn trên $k$.

1. Cấu xạ $F$ là hữu hạn và là một phép đồng phôi.
2. Vi phân của phức $F_\ast\Omega^\bullet_X$ là tuyến tính trên $\mathcal{O}_{X'}$.
3. Lược đồ $X'$ trơn trên $k$, và $\dim_k H^j(X', \Omega^i_{X'}) = \dim_k H^j(X, \Omega^i_X)$ với mọi $i$ và $j$.
:::

::: proof
*Phần 1.* Cho $X = \operatorname{Spec} B$. Mỗi $y \in B$ là một nghiệm của $T^p - F^\ast(y')$. Vậy $B$ là nguyên trên $B'$, và nó hữu hạn vì nó có kiểu hữu hạn trên $k$. Lấy $W^\ast$ trước rồi đến $F^\ast$, ta được hợp thành $y \mapsto y^p$ trên $B$. Theo thứ tự ngược lại, ta được
$$ \Bigl(\sum_\nu c_\nu y_\nu^p\Bigr)' = \sum_\nu c_\nu^p (y_\nu')^p = \Bigl(\sum_\nu c_\nu y_\nu'\Bigr)^p , $$
tức là ánh xạ lũy thừa bậc $p$ của $B'$. Một iđêan nguyên tố chứa $y$ khi và chỉ khi nó chứa $y^p$. Vậy cả hai hợp thành đều là ánh xạ đồng nhất trên các điểm, và $F$ cùng $W$ là các phép đồng phôi nghịch đảo của nhau.

*Phần 2.* Với các hàm $y$, các hằng số $c$ và các dạng $\omega$, ta có $d(cy^p\omega) = cy^p\,d\omega$, vì $d(y^p) = py^{p-1}\,dy = 0$.

*Phần 3.* Tính trơn và $\Omega^i$ tương thích với phép đổi cơ sở (@prop:smo-permanence, @prop:smo-sheaf-rules). Theo @thm:cech-flat-base-change, nhóm $H^j(X', \Omega^i_{X'})$ là $H^j(X, \Omega^i_X) \otimes_k k$ dọc theo $c \mapsto c^p$.
:::

Nếu $k$ hoàn chỉnh thì $c \mapsto c^p$ là một đẳng cấu, và $W$ cũng vậy. Khi đó $X'$ là lược đồ $X$ với một ánh xạ khác đến $\operatorname{Spec} k$. Nhưng $X$ và $X'$ không nhất thiết đẳng cấu trên $k$ (@exr:dgen-twist).

## Định lý Cartier

Theo @lem:dgen-twist, phức $F_\ast\Omega^\bullet_X$ gồm các $\mathcal{O}_{X'}$-môđun tựa mạch lạc và các ánh xạ tuyến tính. Trên một tập afin $U'$, một lát cắt của bó đối đồng điều $\mathcal{H}^i(F_\ast\Omega^\bullet_X)$ của nó là một dạng đóng bậc $i$ trên $U$ modulo các dạng khớp. Tích của các dạng cảm sinh một tích của các bó này.

::: theorem thm:dgen-cartier (Cartier) {lean="none: Mathlib không có phức các bó dạng vi phân trên một lược đồ"}
Cho $X$ trơn trên một trường $k$ có đặc số $p$. Có đúng một họ các ánh xạ $\mathcal{O}_{X'}$-tuyến tính
$$ C^{-1} : \Omega^i_{X'} \to \mathcal{H}^i(F_\ast\Omega^\bullet_X) , \qquad i \geq 0 , $$ {#eq:dgen-cartier}
với $C^{-1}(1) = 1$, với $C^{-1}(\omega \wedge \eta) = C^{-1}(\omega) \wedge C^{-1}(\eta)$, và với
$$ C^{-1}(dy') = [y^{p-1}\,dy] \quad \text{với mỗi hàm } y \text{ trên một tập mở của } X . $$ {#eq:dgen-cartier-one}
Tất cả các ánh xạ này đều là đẳng cấu.
:::

Ánh xạ $C^{-1}$ là **đẳng cấu Cartier** của $X$. Nghịch đảo của nó được gọi là $C$.

::: example ex:dgen-line-three (Đường thẳng với $p = 3$)
Cho $B = k[z]$. Khi đó $B' = k[z']$ và $F^\ast z' = z^3$. Định lý khẳng định rằng $\ker d = k[z^3]$, và rằng các lớp của $z^2\,dz$, $z^5\,dz$, $z^8\,dz$ và cứ thế tiếp tục là một cơ sở của đối hạt nhân của $d$. Đây là @eq:dgen-line. Ta có
$$ C^{-1}\bigl((z'^2 - z' + 1)\,dz'\bigr) = [(z^6 - z^3 + 1)z^2\,dz] = [(z^8 - z^5 + z^2)\,dz] . $$
Theo chiều ngược lại, lấy $\omega = (z^8 + z^7 + 2z^2 + z)\,dz$. Các dạng $z^7\,dz = d(2z^8)$ và $z\,dz = d(2z^2)$ là khớp. Vậy $C([\omega]) = (z'^2 + 2)\,dz'$. Với một đa thức trong đặc số $p$ bất kỳ, ta giữ các số mũ $mp - 1$ và gửi $z^{mp-1}\,dz$ đến $z'^{m-1}\,dz'$.
:::

Kế hoạch của chứng minh: (1) Ta định nghĩa $C^{-1}$ ở bậc $1$ bằng một phép suy dẫn. (2) Các tích cho ta mọi bậc. (3) Với không gian afin, ta tính cả hai vế bằng công thức Künneth. (4) Với $X$ tổng quát, ta so sánh với không gian afin bằng các tọa độ étale. Khi đọc lần đầu, bạn có thể bỏ qua bước 4, bước khó nhất.

Ở các bước 1 và 2, ta cần một cách mô tả các ánh xạ đi ra từ $\Omega^1_{X'}$. Cho $U = \operatorname{Spec} B$ là một tập mở trong $X$, và $M$ là một môđun trên $B'$. Các ánh xạ $B'$-tuyến tính $\phi : \Omega_{B'/k} \to M$ tương ứng với các ánh xạ $\delta : B \to M$ thỏa mãn
$$ \delta(x + y) = \delta(x) + \delta(y) , \quad \delta(xy) = x'\delta(y) + y'\delta(x) , \quad \delta(c) = 0 \text{ với } c \in k , $$ {#eq:dgen-derivation}
bởi $\delta(y) = \phi(dy')$. Thật vậy, cho trước $\delta$, ánh xạ $y \otimes c \mapsto c\,\delta(y)$ trên $B' = B \otimes_k k$ được xác định tốt, vì $\delta(ay) = a^p\delta(y)$ với $a \in k$. Nó là một phép suy dẫn trên $k$, nên nó phân tích qua $\Omega_{B'/k}$.

::: proof {of=thm:dgen-cartier}
*Bước 1: bậc 1.* Gọi $\delta(y)$ là lớp của $y^{p-1}\,dy$. Dạng này đóng. Nó thỏa mãn @eq:dgen-derivation. Thứ nhất, $(xy)^{p-1}\,d(xy) = x^p \cdot y^{p-1}\,dy + y^p \cdot x^{p-1}\,dx$, và $x'$ tác động như $x^p$. Thứ hai, $dc = 0$. Với tổng, ta lấy đa thức
$$ P(x, y) = \frac{(x + y)^p - x^p - y^p}{p} = \sum_{0 < i < p} \frac{1}{p}\binom{p}{i}x^iy^{p-i} \in \mathbb{Z}[x, y] . $$ {#eq:dgen-sum-polynomial}
Trong các dạng trên $\mathbb{Z}[x, y]$, ta có $p\,dP = p(x + y)^{p-1}\,d(x + y) - px^{p-1}\,dx - py^{p-1}\,dy$, và ở đó ta có thể giản ước $p$. Vậy trong $\Omega_{B/k}$,
$$ (x + y)^{p-1}\,d(x + y) - x^{p-1}\,dx - y^{p-1}\,dy = dP(x, y) , $$ {#eq:dgen-sum-exact}
và các lớp cộng với nhau. Ta được một ánh xạ $B'$-tuyến tính $C^{-1}$ ở bậc $1$ với @eq:dgen-cartier-one. Các ánh xạ này giao hoán với phép thu hẹp lên các tập afin nhỏ hơn.

*Bước 2: các tích.* Mỗi dạng $\omega$ bậc $1$ có $\omega \wedge \omega = 0$. Vậy ánh xạ $(\omega_1, \dots, \omega_i) \mapsto C^{-1}(\omega_1) \wedge \dots \wedge C^{-1}(\omega_i)$ là thay phiên, và nó cho ta $C^{-1}$ trên $\Omega^i_{X'} = \Lambda^i\Omega^1_{X'}$. Cách dựng này bảo toàn các tích, và nó là cách duy nhất, vì các dạng $dy'$ sinh ra $\Omega^1_{X'}$.

*Bước 3: không gian afin.* Cho $B = k[z_1, \dots, z_n]$. Với $n = 0$, cả hai vế là $k$ ở bậc $0$. Với $n = 1$, khẳng định là @eq:dgen-line: ánh xạ $C^{-1}$ gửi cơ sở $z'^m$ của $B'$ đến cơ sở $z^{mp}$ của $\ker d$. Nó gửi cơ sở $z'^m\,dz'$ đến các lớp của $z^{mp+p-1}\,dz$, một cơ sở của $\operatorname{coker} d$. Với $n > 1$, phức $\Omega^\bullet_{B/k}$ là tích tensor trên $k$ của các phức ứng với từng biến, với dấu $d(\omega \wedge \eta) = d\omega \wedge \eta + (-1)^i\omega \wedge d\eta$. Theo @thm:exto-kunneth, các tích của các lớp cơ sở của các nhân tử là một cơ sở của đối đồng điều. Sai khác dấu, chúng là ảnh của các tích của các $z_\nu'^m$ và các $z_\nu'^m\,dz_\nu'$, và các tích này là một cơ sở của $\bigoplus_i \Omega^i_{B'/k}$.

*Bước 4: tọa độ étale.* Khẳng định có tính địa phương trên $X$. Theo @thm:smo-etale-local, ta có thể giả sử $X = \operatorname{Spec} B$ với một đồng cấu étale $g : A = k[z_1, \dots, z_n] \to B$. Xét
$$ \theta : \tilde{B} = B' \otimes_{A'} A \to B , \qquad b \otimes a \mapsto F^\ast(b)\,g(a) . $$ {#eq:dgen-square}
Ta chỉ ra rằng $\theta$ là một đẳng cấu.

Thứ nhất, $\theta$ là étale. Ta dùng tính chất nâng của @thm:smo-lifting. Cho $T$ là một $\tilde{B}$-đại số, $I \subset T$ là một iđêan với $I^2 = 0$, và $B \to T/I$ là một đồng cấu trên $\tilde{B}$. Vì $A \to B$ là étale, có đúng một phép nâng $B \to T$ trên $A$. Hợp thành với $\theta$, nó cho ta một đồng cấu thứ hai $\tilde{B} \to T$ trên $A$, trùng với đồng cấu đã cho modulo $I$. Ánh xạ $A \to \tilde{B}$ cũng là étale, vì nó là phép đổi cơ sở của $A' \to B'$. Vậy hai đồng cấu này bằng nhau, và phép nâng là tuyến tính trên $\tilde{B}$.

Thứ hai, $\operatorname{Spec} B \to \operatorname{Spec}\tilde{B}$ là song ánh. Lũy thừa bậc $p$ của mỗi phần tử của $\tilde{B}$ nằm trong ảnh của $B'$. Vậy một iđêan nguyên tố của $\tilde{B}$ được xác định bởi nghịch ảnh của nó trong $B'$, và $\operatorname{Spec}\tilde{B} \to \operatorname{Spec} B'$ là đơn ánh. Hợp thành của nó với $\operatorname{Spec} B \to \operatorname{Spec}\tilde{B}$ là song ánh $F$.

Thứ ba, cho $\mathfrak{q} \subset B$ là iđêan nguyên tố nằm trên $\mathfrak{r} \subset \tilde{B}$. Trường $\kappa(\mathfrak{q})$ là hữu hạn và tách được trên $\kappa(\mathfrak{r})$, và $\mathfrak{r}B_\mathfrak{q} = \mathfrak{q}B_\mathfrak{q}$ (@prop:smo-unramified). Nhưng lũy thừa bậc $p$ của mỗi phần tử của $\kappa(\mathfrak{q})$ nằm trong $\kappa(\mathfrak{r})$. Vậy hai trường này bằng nhau. Theo phần 1 của @lem:dgen-twist, $B$ hữu hạn trên $B'$, do đó hữu hạn trên $\tilde{B}$. Chỉ có một iđêan nguyên tố nằm trên $\mathfrak{r}$, nên $B_\mathfrak{r} = B_\mathfrak{q}$ là một môđun hữu hạn trên $\tilde{B}_\mathfrak{r}$, và $B_\mathfrak{r}/\mathfrak{r}B_\mathfrak{r} = \kappa(\mathfrak{r})$. Theo bổ đề Nakayama, $1$ sinh ra $B_\mathfrak{r}$. Các ánh xạ étale là phẳng (@cor:flm-smooth-locus), nên $B_\mathfrak{r}$ là tự do (@thm:flt-local-free), và hạng của nó là $1$. Vậy $\tilde{B}_\mathfrak{r} \to B_\mathfrak{r}$ là một đẳng cấu với mọi $\mathfrak{r}$.

Bây giờ $\Omega^i_{B/k} = B \otimes_A \Omega^i_{A/k} = B' \otimes_{A'} \Omega^i_{A/k}$. Vi phân của $\Omega^\bullet_{B/k}$ là tuyến tính trên $B'$, nên nó là $1 \otimes d$. Vành $B'$ là phẳng trên $A'$. Do đó đối đồng điều của $\Omega^\bullet_{B/k}$ là $B' \otimes_{A'} H^i(\Omega^\bullet_{A/k})$. Ta cũng có $\Omega^i_{B'/k} = B' \otimes_{A'} \Omega^i_{A'/k}$. Cả $C^{-1}$ của $B$ lẫn $1 \otimes C^{-1}$ của $A$ đều bảo toàn các tích và gửi $dz_\nu'$ đến $[z_\nu^{p-1}\,dz_\nu]$. Vậy chúng bằng nhau, và theo bước 3 chúng là các đẳng cấu.
:::

Chứng minh này cho thấy thêm một điều nhỏ. Vành $A$ là tự do trên $A'$ với cơ sở gồm mọi $z_1^{e_1}\cdots z_n^{e_n}$ với $0 \leq e_\nu < p$. Vậy với $X$ thuần có số chiều $n$, bó $F_\ast\mathcal{O}_X$ là tự do địa phương hạng $p^n$ trên $\mathcal{O}_{X'}$. Katz chứng minh định lý này cho một lược đồ trơn trên một lược đồ cơ sở bất kỳ có đặc số $p$ [@katz1970, Định lý 7.2]. Ta không chứng minh điều này và không dùng nó.

Với một dạng đóng $\omega$ bậc $1$, ta viết $C(\omega)$ cho ảnh của lớp của nó. Khi đó $C(\omega) = 0$ khi và chỉ khi $\omega$ khớp địa phương, và
$$ C(y^p\omega) = y'\,C(\omega) , \qquad C(y^{p-1}\,dy) = dy' . $$ {#eq:dgen-cartier-rules}

## Một con số cho các đường cong bậc ba

Cho $p$ lẻ. Cho $f \in k[x]$ là một đa thức bậc ba không có nghiệm bội trong một bao đóng đại số của $k$. Gọi $E$ là đường cong xạ ảnh trơn $y^2 = f(x)$. Như trong @ex:cech-double-cover, nó được dán từ hai đường cong afin,
$$ U : y^2 = f(x) , \qquad V : v^2 = u^4f(1/u) , \qquad u = x^{-1}, \quad v = x^{-2}y . $$ {#eq:dgen-elliptic-cover}
Ở đó $u^4f(1/u)$ là $u$ nhân với một đa thức có bậc nhiều nhất là $3$ và khác $0$ tại $u = 0$. Vậy có đúng một điểm $O$ của $E$ nằm ngoài $U$.

::: proposition prop:dgen-hasse (Hệ số Hasse) {lean="none: phát biểu dùng đối đồng điều của một bó trên một đường cong và đẳng cấu Cartier, mà Mathlib không có"}
Gọi $c$ là hệ số của $x^{p-1}$ trong $f(x)^{(p-1)/2}$.

1. Nhóm $H^1(E, \mathcal{O}_E)$ có cơ sở $[y/x]$, một lớp ứng với phủ $U$, $V$. Ánh xạ mà $g \mapsto g^p$ cảm sinh trên nhóm này gửi $[y/x]$ đến $c \cdot [y/x]$.
2. Trên tập mở $U_y \subset U$ gồm các điểm có $y \neq 0$, ta có $C\bigl(\frac{dx}{y}\bigr) = c \cdot \frac{dx'}{y'}$. Vậy $\frac{dx}{y}$ khớp địa phương trên $U_y$ khi và chỉ khi $c = 0$.
3. Nếu $k = \mathbb{F}_p$ thì số điểm thỏa mãn $\#E(\mathbb{F}_p) \equiv 1 - c$ modulo $p$.
:::

::: proof
*Phần 1.* Vành $\mathcal{O}(U \cap V)$ có cơ sở $x^m$, $yx^m$ với $m \in \mathbb{Z}$ trên $k$. Các hàm trên $U$ có cơ sở $x^m$, $yx^m$ với $m \geq 0$. Các hàm trên $V$ có cơ sở $u^m = x^{-m}$, $vu^m = yx^{-2-m}$ với $m \geq 0$. Chỉ thiếu $yx^{-1}$. Ánh xạ lũy thừa bậc $p$ là một đồng cấu của bó vành, nên nó tác động trên các đối xích Čech. Ta có
$$ \Bigl(\frac{y}{x}\Bigr)^p = \frac{y \cdot f(x)^{(p-1)/2}}{x^p} . $$
Gọi $a_l$ là hệ số của $x^l$ trong $f^{(p-1)/2}$. Vế phải là tổng của các hạng tử $a_l\,yx^{l-p}$, và chỉ $l - p = -1$ mới cho một lớp khác $0$.

*Phần 2.* Theo @eq:dgen-cartier-rules,
$$ C\Bigl(\frac{dx}{y}\Bigr) = C\Bigl(\frac{y^{p-1}\,dx}{y^p}\Bigr) = \frac{1}{y'}\,C\bigl(f(x)^{(p-1)/2}\,dx\bigr) . $$
Theo quy tắc ở cuối @ex:dgen-line-three, ta giữ các số mũ $mp - 1$. Bậc của $f^{(p-1)/2}$ là $\frac{3}{2}(p - 1) < 2p - 1$. Vậy chỉ có $m = 1$ xuất hiện, với $C(c\,x^{p-1}\,dx) = c\,dx'$. Trên $U'_y$, các hàm $2$ và $y'$ là khả nghịch, nên phương trình của $E'$ làm cho $dy'$ trở thành một bội của $dx'$. Vì $E'$ trơn, $dx'$ sinh ra bó khả nghịch $\Omega^1$ ở đó. Vậy $\frac{dx'}{y'}$ khác $0$ tại mọi điểm của $U'_y$.

*Phần 3.* Cho $x \in \mathbb{F}_p$. Số các $y \in \mathbb{F}_p$ với $y^2 = f(x)$ là $1$ nếu $f(x) = 0$, là $2$ nếu $f(x)$ là một bình phương khác $0$, và là $0$ trong các trường hợp còn lại. Vậy nó là $1 + f(x)^{(p-1)/2}$ modulo $p$. Vì $\mathbb{F}_p^\times$ là cyclic, tổng của $x^l$ theo $x \in \mathbb{F}_p$ là $-1$ nếu $l > 0$ và $p - 1$ chia hết $l$. Trong các trường hợp còn lại, tổng này là $0$, kể cả với $l = 0$. Mọi $l$ xuất hiện đều nhỏ hơn $2(p - 1)$. Vậy modulo $p$, số điểm là
$$ 1 + \sum_{x \in \mathbb{F}_p}\bigl(1 + f(x)^{(p-1)/2}\bigr) \equiv 1 + 0 + a_{p-1} \cdot (-1) = 1 - c . $$
:::

::: example ex:dgen-hasse (Bảy đường cong)
Với $p = 5$ và $f = x^3 + x + 1$, ta có $f^2 = x^6 + 2x^4 + 2x^3 + x^2 + 2x + 1$. Vậy $c = 2$, và số điểm là $\equiv -1 \equiv 4$. Trong @ex:rrsf-points, ta đã đếm được $N = 9$ điểm. Chương trình sau tìm $c$, và một hàm thứ hai của gói đếm các điểm.

```go file=examples/G14/cartier/cartier.go region=hasse
// Hasse returns the coefficient of x^(p-1) in f^((p-1)/2) modulo the odd
// prime p. The number f[i] is the coefficient of x^i.
func Hasse(f []int, p int) int {
    power := []int{1}
    for range (p - 1) / 2 {
        next := make([]int, len(power)+len(f)-1)
        for i, a := range power {
            for j, b := range f {
                next[i+j] = (next[i+j] + a*b) % p
            }
        }
        power = next
    }
    if len(power) < p {
        return 0
    }
    return (power[p-1]%p + p) % p
}
```

Với bảy đường cong $y^2 = x^3 + ax + b$ của @ex:rrsf-points, chương trình cho ta:

| $p$ | $5$ | $5$ | $7$ | $7$ | $11$ | $13$ | $13$ |
|---|---|---|---|---|---|---|---|
| $(a, b)$ | $(1, 1)$ | $(0, 1)$ | $(1, 1)$ | $(1, 0)$ | $(1, 1)$ | $(1, 1)$ | $(0, 1)$ |
| $c$ | $2$ | $0$ | $3$ | $0$ | $9$ | $9$ | $2$ |
| $N$ | $9$ | $6$ | $5$ | $8$ | $14$ | $18$ | $12$ |

Trong mỗi cột, ta có $N \equiv 1 - c$ modulo $p$. Với $(7; (1, 0))$, ta thấy $c = 0$ mà không cần chương trình: $f^3 = x^3(x^2 + 1)^3$ chỉ có các số mũ lẻ, và $p - 1 = 6$ là số chẵn.
:::

Một đường cong $E$ với $c = 0$ được gọi là siêu kỳ dị. Cuốn sách về đường cong eliptic (T4) nghiên cứu các đường cong này.

::: check chk:dgen-cartier

1. Tính $C$ của $(1 + z)^4\,dz$ với $p = 5$ và với $p = 3$.
2. Cho $u$ là một hàm khả nghịch trên $X$. Chỉ ra rằng $\frac{du}{u}$ đóng và $C\bigl(\frac{du}{u}\bigr) = \frac{du'}{u'}$.
3. Tìm $c$ với $y^2 = x^3 - x$ trên $\mathbb{F}_3$, và đếm các điểm.
4. Chứng minh của @thm:dgen-cartier dùng giả thiết $X$ trơn ở đâu?
:::
