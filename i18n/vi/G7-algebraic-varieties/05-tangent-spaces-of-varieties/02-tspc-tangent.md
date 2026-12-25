---
title: "Không gian tiếp xúc"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/02-tspc-tangent.md
source_hash: "1a46a1bf"
translator: agent
reviewed_by: ""
---


## Các phần tuyến tính

Cho $p = (p_1, \dots, p_n) \in \mathbb{A}^n$ và $f \in k[x_1, \dots, x_n]$. Các [[formal-derivative|đạo hàm hình thức]] của $f$ tại $p$ cho một dạng tuyến tính trên $k^n$, phần tuyến tính của $f$ tại $p$:
$$ d_pf(v) = \sum_{i = 1}^n \frac{\partial f}{\partial x_i}(p) \, v_i , \qquad f(p + tv) = f(p) + t \, d_pf(v) + t^2(\dots) . $$ {#eq:tspc-linear-part}
Công thức thứ hai đúng trong mọi đặc số. Chỉ cần kiểm tra nó cho các đơn thức, và ở đó nó là quy tắc tích (A5, @prop:sepn-derivative-rules). Nó cũng cho $d_p(fg) = f(p) \, d_pg + g(p) \, d_pf$.

::: definition def:tspc-tangent (Không gian tiếp xúc)
Cho $X \subseteq \mathbb{A}^n$ là một đa tạp afin và $p \in X$. Ta gọi **không gian tiếp xúc Zariski** của $X$ tại $p$ là không gian vectơ
$$ T_pX = \{ v \in k^n : d_pf(v) = 0 \text{ với mọi } f \in I(X) \} . $$
:::

::: lean def:tspc-tangent
:::

Vậy $v \in T_pX$ nói rằng mọi phương trình của $X$ có ít nhất một không điểm kép tại $t = 0$ trên đường thẳng $p + tv$. Ta vẽ $T_pX$ như không gian con afin $p + T_pX$, nhưng nó là một không gian vectơ với gốc tại $p$. Ta nói gọn là *không gian tiếp xúc*.

Cho $f_1, \dots, f_m$ sinh ra $I(X)$. Với $f = \sum_j g_jf_j$ quy tắc tích cho $d_pf = \sum_j g_j(p) \, d_pf_j$, vì $f_j(p) = 0$. Vậy các phương trình $d_pf_j(v) = 0$ của các phần tử sinh là đủ, và
$$ T_pX = \ker J(p) , \quad \dim T_pX = n - \operatorname{rank} J(p) , \quad J = \left( \frac{\partial f_j}{\partial x_i} \right) . $$ {#eq:tspc-kernel}

::: pitfall pit:tspc-generators (Các phương trình chỉ cắt ra tập hợp)
Đường thẳng $y = 0$ chỉ gặp parabol $y = x^2$ tại gốc tọa độ. Vậy $X = V(y, \, y - x^2) = \{ 0 \}$. Phần tuyến tính của cả hai đa thức tại $0$ là $y$, và chúng để lại đường thẳng $k \times \{ 0 \}$. Nhưng một điểm có iđêan $(x, y)$, và $T_0X = 0$. Hai đa thức này sinh ra $(y, x^2)$, nhỏ hơn $I(X)$. Trước khi bạn dùng @eq:tspc-kernel, hãy kiểm tra rằng các đa thức của bạn sinh ra $I(X)$.
:::

Với một siêu mặt $X = V(f)$ có $f$ bất khả quy ta có $I(X) = (f)$ (@prop:avar-hypersurface). Vậy $T_pX$ là siêu phẳng $d_pf = 0$, hoặc là cả $k^n$ nếu mọi đạo hàm riêng của $f$ triệt tiêu tại $p$.

::: example ex:tspc-sl (Vết bằng không)
Cho $X = \mathrm{SL}_n(k) \subseteq \mathbb{A}^{n^2}$, tập không điểm của $\det - 1$, và cho $p$ là ma trận đơn vị $E$. Trong khai triển của $\det(E + tA)$ chỉ tích của đường chéo có các số hạng bậc $1$ theo $t$. Mỗi tích khác có ít nhất hai thừa số nằm ngoài đường chéo. Vậy
$$ \det(E + tA) = 1 + t \, \operatorname{tr} A + t^2(\dots) , \qquad d_E(\det - 1) = \operatorname{tr} . $$
Do đó $T_EX \subseteq \{ A : \operatorname{tr} A = 0 \}$, một không gian có số chiều $n^2 - 1$. Ta không cần biết rằng $\det - 1$ sinh ra $I(X)$. Mỗi thành phần của $X$ có số chiều $n^2 - 1$ (@exr:vdim-sl), và theo @eq:tspc-dim-bound bên dưới một không gian tiếp xúc không bao giờ nhỏ hơn đa tạp. Vậy $T_E \mathrm{SL}_n(k)$ là không gian các ma trận có vết $0$, trong mọi đặc số.
:::

## Không cần tọa độ

Định nghĩa dùng phép nhúng vào $\mathbb{A}^n$. A7 có một không gian không cần tọa độ: [[zariski-cotangent-space|không gian đối tiếp xúc]] $\mathfrak{m}_p/\mathfrak{m}_p^2$ của vành địa phương $\mathcal{O}_{X,p}$, tức là các hàm triệt tiêu tại $p$ sai khác các tích của hai hàm như thế (@fig:tspc-cotangent). Các phần tử của nó phải là các dạng tuyến tính trên $T_pX$.

::: figure fig:tspc-cotangent {fig=g7-tspc-cotangent width=0.95}
Các đường mức gần $p$ trên một đường cong $X$ trong mặt phẳng. Bên trái: một hàm trong $\mathfrak{m}_p$ có phần tuyến tính khác không trên $T_pX$. Nó thay đổi ở bậc nhất dọc theo $X$. Bên phải: một đa thức không có phần tuyến tính tại $p$, vậy lớp của nó nằm trong $\mathfrak{m}_p^2$. Dọc theo $X$ nó chỉ thay đổi ở bậc hai.
:::

Một *phép đạo hàm tại $p$* là một ánh xạ $k$-tuyến tính $D : \mathcal{O}_{X,p} \to k$ với $D(fg) = f(p)D(g) + g(p)D(f)$. Các phép đạo hàm tại $p$ lập thành một không gian vectơ. Một ví dụ là đạo hàm theo một hướng $v$.

::: theorem thm:tspc-cotangent (Vectơ tiếp xúc không cần tọa độ) {lean="none: Mathlib has the cotangent space of a local ring, but no local ring of a variety at a point to compare with the tangent space of the Lean files"}
Cho $X \subseteq \mathbb{A}^n$ là một đa tạp afin, $p \in X$, và cho $\mathfrak{m}_p$ là iđêan tối đại của $\mathcal{O}_{X,p}$.

1. Các phần tuyến tính xác định một đẳng cấu $\mathfrak{m}_p/\mathfrak{m}_p^2 \to (T_pX)^*$, $g/h \mapsto d_pg/h(p)$. Nói riêng $\dim T_pX = \dim \mathfrak{m}_p/\mathfrak{m}_p^2$, chiều nhúng $\operatorname{edim} \mathcal{O}_{X,p}$ của A7 (@def:rlr-edim).
2. Với $v \in T_pX$ ánh xạ $D_v(g/h) = d_p g(v)/h(p) - g(p) \, d_ph(v)/h(p)^2$ là một phép đạo hàm tại $p$. Ánh xạ $v \mapsto D_v$ là một đẳng cấu từ $T_pX$ lên không gian các phép đạo hàm tại $p$.
:::

::: proof
Ở đây $g$ và $h$ là các đa thức với $h(p) \ne 0$, và $\mathcal{O}_{X,p}$ là địa phương hóa của $k[X]$ tại iđêan tối đại của $p$ (@prop:mrat-local-ring). Đặt $W = \{ d_pf : f \in I(X) \} \subseteq (k^n)^*$. Đó là một không gian con tuyến tính, và $T_pX$ là tập các không điểm chung của $W$.

*Phần 1, ánh xạ.* Cho $g/h = g'/h'$ trong $\mathcal{O}_{X,p}$ với $g(p) = g'(p) = 0$. Khi đó có một đa thức $e$ với $e(p) \ne 0$ và $e(gh' - g'h) \in I(X)$. Phần tuyến tính của đa thức này tại $p$ là $e(p)(h'(p) \, d_pg - h(p) \, d_pg')$, và nó triệt tiêu trên $T_pX$. Vậy $d_pg/h(p)$ và $d_pg'/h'(p)$ trùng nhau trên $T_pX$, và ánh xạ $\mathfrak{m}_p \to (T_pX)^*$ được xác định đúng đắn. Nó tuyến tính. Theo quy tắc tích nó bằng $0$ trên các tích của hai phần tử của $\mathfrak{m}_p$, vậy nó bằng $0$ trên $\mathfrak{m}_p^2$.

*Phần 1, toàn ánh.* Hàm $x_i - p_i$ biến thành tọa độ thứ $i$ của $k^n$, thu hẹp trên $T_pX$. Mỗi dạng tuyến tính trên không gian con $T_pX$ là một tổ hợp của các dạng này.

*Phần 1, đơn ánh.* Cho $g/h$ biến thành $0$. Khi đó $d_pg$ triệt tiêu trên $T_pX$. Một dạng tuyến tính triệt tiêu trên các không điểm chung của $W$ thì nằm trong $W$ (A2, @prop:dual-annihilator-match). Vậy $d_pg = d_pf$ với một $f \in I(X)$ nào đó. Đa thức $g - f$ không có hạng tử tự do và không có số hạng tuyến tính tại $p$. Vậy nó là một tổng các tích của hai đa thức triệt tiêu tại $p$. Vì $f = 0$ trong $\mathcal{O}_{X,p}$, ta được $g/h \in \mathfrak{m}_p^2$.

*Phần 2.* Công thức của $D_v$ là quy tắc thương. Một cách viết khác là $D_v(\varphi) = \ell_v(\varphi - \varphi(p))$ với $\varphi \in \mathcal{O}_{X,p}$, trong đó $\ell_v$ là giá trị của dạng tuyến tính ở phần 1 tại $v$. Vậy $D_v$ được xác định đúng đắn và tuyến tính. Viết $\varphi = \varphi(p) + \alpha$ và $\psi = \psi(p) + \beta$ với $\alpha, \beta \in \mathfrak{m}_p$. Khi đó $\varphi\psi - \varphi(p)\psi(p) = \varphi(p)\beta + \psi(p)\alpha + \alpha\beta$, và $\ell_v(\alpha\beta) = 0$. Đó là quy tắc của một phép đạo hàm.

Đảo lại, cho $D$ là một phép đạo hàm tại $p$. Từ $1 = 1 \cdot 1$ ta được $D(1) = 2D(1)$, vậy $D$ bằng $0$ trên các hằng. Quy tắc tích cho $D = 0$ trên $\mathfrak{m}_p^2$. Vậy $D(\varphi) = \ell(\varphi - \varphi(p))$ với đúng một dạng tuyến tính $\ell$ trên $\mathfrak{m}_p/\mathfrak{m}_p^2$. Theo phần 1, $\mathfrak{m}_p/\mathfrak{m}_p^2$ là không gian đối ngẫu của $T_pX$. Một không gian hữu hạn chiều là đối ngẫu kép của chính nó, vậy $\ell = \ell_v$ với đúng một $v \in T_pX$.
:::

Với đỉnh của mặt nón, $I(X)$ được sinh bởi $xz - y^2$, vậy $T_oX = k^3$, và các lớp của $x, y, z$ là một cơ sở của $\mathfrak{m}_o/\mathfrak{m}_o^2$. A7 đã tìm thấy đúng điều này trong @ex:rlr-cone.

Không gian $\mathfrak{m}_p/\mathfrak{m}_p^2$ chỉ phụ thuộc vào vành địa phương. Vậy bây giờ ta có thể định nghĩa không gian tiếp xúc của một đa tạp tựa xạ ảnh $X$ tại $p$ là không gian đối ngẫu của $\mathfrak{m}_p/\mathfrak{m}_p^2$, hoặc là không gian các phép đạo hàm tại $p$. Một điểm có một lân cận mở afin $U$ trong $X$ (@prop:mrat-affine-basis), và $\mathcal{O}_{U,p} = \mathcal{O}_{X,p}$. Vậy với mỗi phép nhúng của $U$ vào một không gian afin, $T_pX$ là không gian của @def:tspc-tangent. Một đẳng cấu $X \to Y$ với $p \mapsto q$ cho $T_pX \cong T_qY$. Nếu $Y \subseteq X$ là đóng và $p \in Y$ thì có thêm phương trình đúng trên $Y$, và do đó $T_pY \subseteq T_pX$.

Chiều Krull của $\mathcal{O}_{X,p}$ là số chiều lớn nhất của một thành phần của $X$ đi qua $p$. Thật vậy, các xích iđêan nguyên tố của $\mathcal{O}_{X,p}$ là các xích tập con đóng bất khả quy chứa $p$. Theo @thm:vdim-trdeg mỗi thành phần $Z$ đi qua $p$ có một xích độ dài $\dim Z$ kết thúc tại $p$. Ta viết $\dim_p X$ cho con số này, số chiều của $X$ tại $p$. Với một vành địa phương Noether ta có $\dim \le \operatorname{edim}$ (A7, @prop:rlr-dim-edim), vậy
$$ \dim T_pX \ge \dim_p X \qquad \text{với mọi } p \in X . $$ {#eq:tspc-dim-bound}

::: check chk:tspc-tangent
1. Tìm các không gian tiếp xúc của $V(xy)$ tại $(0, 0)$ và tại $(1, 0)$.
2. Cho $X = \mathbb{A}^n$. Phép đạo hàm nào tại $p$ ứng với $e_i$, và lớp nào trong $\mathfrak{m}_p/\mathfrak{m}_p^2$ là đối ngẫu với nó?
3. Ba trục tọa độ trong $\mathbb{A}^3$ và ba đường thẳng đi qua $0$ trong $\mathbb{A}^2$ đều trông như ba đường thẳng đi qua một điểm. Dùng các không gian tiếp xúc, hãy chứng tỏ rằng hai đa tạp này không đẳng cấu.
:::
