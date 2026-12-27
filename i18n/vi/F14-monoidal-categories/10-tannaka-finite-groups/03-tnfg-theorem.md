---
title: "Định lý"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/03-tnfg-theorem.md
source_hash: "83443ed2"
translator: agent
reviewed_by: ""
---

Theo @thm:tnfg-end, một họ tự nhiên là một phần tử của $K[G]$. Những phần tử nào của $K[G]$ cũng thỏa mãn @eq:tnfg-tensor?

::: definition def:tnfg-tensor-automorphism (Tự đẳng cấu tensor)
Cho $F \colon \mathcal{C} \to \mathsf{Vect}_K$ là một hàm tử monoidal mạnh. Một **tự đẳng cấu tensor** của $F$ là một phép biến đổi tự nhiên monoidal khả nghịch $\theta \colon F \Rightarrow F$ (@def:mnct-monoidal-transformation). Các tự đẳng cấu này lập thành một nhóm $\operatorname{Aut}^{\otimes}(F)$ với phép hợp thành.
:::

Hàm tử quên $\omega$ của $\operatorname{Rep}_K(G)$ là monoidal ngặt, nên với $F = \omega$ các điều kiện là các đẳng thức @eq:tnfg-tensor. Mỗi phần tử $g \in G$ cho tự đẳng cấu tensor $\theta_V(v) = gv$.

::: theorem thm:tnfg-tannaka (Định lý Tannaka cho nhóm hữu hạn)
Cho $G$ là một nhóm hữu hạn và $K$ là một trường có đặc số tùy ý. Ánh xạ $G \to \operatorname{Aut}^{\otimes}(\omega)$ đưa $g$ đến tác động của nó là một đẳng cấu nhóm. Mỗi phép biến đổi tự nhiên monoidal $\omega \Rightarrow \omega$ thuộc ảnh của ánh xạ này, nên nó khả nghịch.
:::

::: proof
Tích trong $G$ tác động như hợp thành, nên ánh xạ là một đồng cấu. Cho $\theta$ là một phép biến đổi tự nhiên monoidal $\omega \Rightarrow \omega$, và cho $a \in K[G]$ là phần tử của nó. Họ $\theta_{V \otimes W}$ là tác động của $\Delta(a)$, và $\theta_V \otimes \theta_W$ là tác động của $a \otimes a$. Theo tính duy nhất trong @lem:tnfg-two-variables, đẳng thức thứ nhất của @eq:tnfg-tensor nói rằng $\Delta(a) = a \otimes a$. Đẳng thức thứ hai nói rằng $\varepsilon(a) = 1$. Vậy $a$ là một phần tử kiểu nhóm của $K[G]$, và theo @prop:hpfm-grouplike, các phần tử kiểu nhóm là các phần tử của $G$. Các phần tử $g$ khác nhau của $G$ có tác động khác nhau trên $K[G]$.
:::

Việc đi từ các biểu diễn, cùng với $\omega$ và $\otimes$, đến nhóm được gọi là **phép dựng lại Tannaka**. Tên này cũng dùng cho các đại số Hopf (@thm:tnfg-recognition) và cho các nhóm tổng quát hơn. Phép dựng lại này không cần tính nửa đơn. Với $\mathbb{Z}/p$ trong đặc số $p$, cả $p$ phần tử đều tác động bởi $1$ trên biểu diễn bất khả quy duy nhất, nhưng chúng khác nhau trên $K[G]$ (@exr:tnfg-modular).

::: example ex:tnfg-s3 (Sáu điểm của nhóm tam giác)
Cho $G = S_3$, $K = \mathbb{C}$ và $\zeta = e^{2 \pi i / 3}$. Các biểu diễn bất khả quy là $K$, biểu diễn dấu $L$ và mặt phẳng $V$ với cơ sở $e_1, e_2$. Một 3-chu trình $c$ tác động lên $V$ bởi $e_1 \mapsto \zeta e_1$ và $e_2 \mapsto \zeta^{-1} e_2$, còn một chuyển vị $t$ đổi chỗ $e_1$ và $e_2$. Theo định lý Maschke, một họ tự nhiên được cho bởi $\theta_K$, $\theta_L$ và $\theta_V$. Giả sử $\theta$ là monoidal. Khi đó $\theta_K = 1$. Đặt $\theta_L = b$, và cho $\theta_V$ có ma trận $\begin{pmatrix} p & q \\ r & s \end{pmatrix}$. Phép phân tích $V \otimes V \cong K \oplus L \oplus V$ (@ex:rphf-fusion-s3) cho các phương trình. Đường thẳng của $e_1 \otimes e_2 + e_2 \otimes e_1$ là tầm thường, và đường thẳng của $e_1 \otimes e_2 - e_2 \otimes e_1$ là $L$. Ánh xạ $V \to V \otimes V$ với $e_1 \mapsto e_2 \otimes e_2$ và $e_2 \mapsto e_1 \otimes e_1$ là một ánh xạ giữa các biểu diễn. Ta áp dụng @eq:tnfg-natural cho ba ánh xạ này, với $\theta_V \otimes \theta_V$ trên $V \otimes V$, và so sánh các hệ số:
$$ ps + qr = 1 , \qquad ps - qr = b , \qquad s^2 = p , \quad p^2 = s , \quad q^2 = r , \quad r^2 = q , \quad qs = 0 , \quad pr = 0 . $$ {#eq:tnfg-s3-equations}
Nếu $q = 0$ thì $r = 0$ và $ps = 1$. Vậy $p^3 = 1$, $s = p^2$ và $b = 1$. Nếu $q \neq 0$ thì $s = 0$ và $p = s^2 = 0$. Vậy $qr = 1$, $q^3 = 1$, $r = q^2$ và $b = -1$. Ánh xạ thứ nhất còn cho $pq = 0$ và $rs = 0$, và cả hai đẳng thức này đúng trong cả hai trường hợp. Mỗi loại có ba nghiệm (@fig:tnfg-s3). Ba nghiệm đầu là $1, c, c^2$, và các nghiệm còn lại là $t, ct, c^2 t$.
:::

::: figure fig:tnfg-s3 {fig=f14-tnfg-s3 width=0.95}
Sáu nghiệm của @eq:tnfg-s3-equations. Bên trái: $q = r = 0$, và $p$ chạy khắp các căn bậc ba của $1$. Bên phải: $p = s = 0$, và $q$ chạy khắp các căn bậc ba của $1$.
:::

Gói `examples/F14/tannaka` giải các phương trình tuyến tính @eq:tnfg-natural cho các ma trận trên một trường hữu hạn, rồi đếm các họ thỏa mãn @eq:tnfg-tensor. Với $S_3$ trên $\mathbb{F}_7$, chương trình thử tất cả $7^6$ phần tử của $K[S_3]$ và tìm được 6. Với $Q_8$ trên $\mathbb{F}_5$, chương trình thử $5^8$ phần tử và tìm được 8.

```go file=examples/F14/tannaka/tannaka.go region=monoidal
for a := range vectors(len(g.Mul), g.P) { // a[x] is the coefficient of x
    sum, ok := 0, true
    for x := range a {
        sum += a[x]
        for y := range a { // a ⊗ a = Δ(a) at x ⊗ y
            ok = ok && (x == y && a[x]*a[x]%g.P == a[x] || x != y && a[x]*a[y] == 0)
        }
    }
    if ok && sum%g.P == 1 {
        found = append(found, slices.Clone(a))
    }
}
```

## Đại số các hàm

Có một chứng minh thứ hai dùng được cả cho các hàm tử khác $\omega$. Ta cần chứng minh ấy trong @sec:tnfg-fibre-functors.

Các hàm $f \colon G \to K$ lập thành một đại số giao hoán $K^G$. Nhóm tác động lên đại số này bởi $(gf)(x) = f(xg)$. Phép nhân $m \colon K^G \otimes K^G \to K^G$ và đơn vị $u \colon K \to K^G$ là các ánh xạ giữa các biểu diễn. Với một biểu diễn $V$ và một dạng tuyến tính $\xi \in V^*$, đặt
$$ c_\xi \colon V \to K^G , \qquad c_\xi(v)(x) = \xi(xv) . $$ {#eq:tnfg-coefficient}
Ánh xạ $c_\xi$ là *ánh xạ hệ số* của $\xi$, và các giá trị $c_\xi(v)$ của nó là các *hệ số ma trận* của $V$.

::: lemma lem:tnfg-coefficients (Các ánh xạ hệ số)
Cho $V$ và $W$ thuộc $\operatorname{Rep}_K(G)$, với $\xi \in V^*$ và $\zeta \in W^*$.

1. Ánh xạ $c_\xi$ là một ánh xạ giữa các biểu diễn, nó tuyến tính theo $\xi$, và $c_\xi(v)(1) = \xi(v)$.
2. Ta có $c_\zeta \circ f = c_{\zeta \circ f}$ với mỗi ánh xạ giữa các biểu diễn $f \colon V \to W$.
3. Ta có $c_{\xi \otimes \zeta} = m \circ (c_\xi \otimes c_\zeta)$, và $c_1 = u$ với $V = K$ và $\xi = 1$.
4. Với $V = K^G$ và dạng tuyến tính $\operatorname{ev}_1(f) = f(1)$, ánh xạ $c_{\operatorname{ev}_1}$ là ánh xạ đồng nhất.
:::

::: proof
1. Ta có $c_\xi(gv)(x) = \xi(xgv) = c_\xi(v)(xg)$, và đây là $(g \, c_\xi(v))(x)$. Phần còn lại thấy được từ công thức.
2. Ta có $\zeta(x f(v)) = \zeta(f(xv))$.
3. Ta có $(\xi \otimes \zeta)(xv \otimes xw) = \xi(xv) \, \zeta(xw)$, và $c_1(1)(x) = 1$.
4. Ta có $\operatorname{ev}_1(xf) = (xf)(1) = f(x)$.
:::

Cho $F \colon \operatorname{Rep}_K(G) \to \mathsf{Vect}_K$ là một hàm tử monoidal mạnh $K$-tuyến tính với cấu trúc $(\varphi, \varphi_0)$. Theo @prop:hpfm-lax-monoid, không gian $F(K^G)$ là một đại số, với phép nhân $F(m) \circ \varphi$ và đơn vị $F(u) \varphi_0(1)$.

::: proposition prop:tnfg-points (Phép biến đổi là điểm)
Cho $G$ là một nhóm hữu hạn, $K$ là một trường, và $F \colon \operatorname{Rep}_K(G) \to \mathsf{Vect}_K$ là một hàm tử monoidal mạnh $K$-tuyến tính. Ánh xạ $\eta \mapsto \operatorname{ev}_1 \circ \eta_{K^G}$ là một song ánh từ các phép biến đổi tự nhiên monoidal $\eta \colon F \Rightarrow \omega$ đến các đồng cấu đại số $\chi \colon F(K^G) \to K$. Mỗi $\eta$ như thế là một đẳng cấu, và
$$ \xi(\eta_V(y)) = \chi(F(c_\xi)(y)) \qquad \text{với } y \in F(V) \text{ và } \xi \in V^* . $$ {#eq:tnfg-point-formula}
:::

::: proof
*Từ $\eta$ đến $\chi$.* Cho $\eta$ là monoidal và đặt $\chi = \operatorname{ev}_1 \circ \eta_{K^G}$. Theo @eq:mnct-transformation và theo tính tự nhiên đối với $m$ và $u$, ánh xạ $\eta_{K^G} \colon F(K^G) \to K^G$ là một đồng cấu đại số. Vậy $\chi$ cũng là một đồng cấu đại số. Theo tính tự nhiên đối với $c_\xi$, ta được $\chi(F(c_\xi)(y)) = \operatorname{ev}_1 ( c_\xi(\eta_V(y)) ) = \xi(\eta_V(y))$, và đây là @eq:tnfg-point-formula. Công thức này cho giá trị của mọi $\xi$ tại $\eta_V(y)$, nên $\chi$ xác định $\eta$.

*Từ $\chi$ đến $\eta$.* Cho $\chi$ là một đồng cấu đại số. Vì $F$ là $K$-tuyến tính nên vế phải của @eq:tnfg-point-formula tuyến tính theo $\xi$. Vậy công thức này định nghĩa một vectơ $\eta_V(y) \in V$, và vectơ ấy phụ thuộc tuyến tính vào $y$. Ta kiểm tra ba điều kiện.

- *Tính tự nhiên.* Với $f \colon V \to W$ và $\zeta \in W^*$, phần 2 của @lem:tnfg-coefficients cho $\zeta(\eta_W(F(f) y)) = \chi(F(c_{\zeta \circ f})(y)) = \zeta(f(\eta_V(y)))$.
- *Tích tensor.* Cho $y \in F(V)$ và $z \in F(W)$. Theo phần 3 và theo tính tự nhiên của $\varphi$,
$$ \begin{aligned} (\xi \otimes \zeta)\bigl( \eta_{V \otimes W} \varphi(y \otimes z) \bigr) &= \chi\bigl( F(m) \, F(c_\xi \otimes c_\zeta) \, \varphi(y \otimes z) \bigr) \\ &= \chi\bigl( F(m) \, \varphi( F(c_\xi) y \otimes F(c_\zeta) z ) \bigr) . \end{aligned} $$
Đây là giá trị của $\chi$ tại tích của $F(c_\xi) y$ và $F(c_\zeta) z$, nên bằng $\xi(\eta_V(y)) \, \zeta(\eta_W(z))$. Các dạng $\xi \otimes \zeta$ sinh ra không gian đối ngẫu của $V \otimes W$, nên $\eta_{V \otimes W} \circ \varphi = \eta_V \otimes \eta_W$.
- *Đơn vị.* Ta có $\eta_K(\varphi_0(1)) = \chi(F(u) \varphi_0(1)) = 1$, vì $F(u) \varphi_0(1)$ là đơn vị của $F(K^G)$.

Với $V = K^G$ và $\xi = \operatorname{ev}_1$, phần 4 cho $\operatorname{ev}_1(\eta_{K^G}(y)) = \chi(y)$. Vậy từ $\eta$ ta trở lại được $\chi$, và hai ánh xạ là nghịch đảo của nhau.

*Tính khả nghịch.* Mỗi vật của $\operatorname{Rep}_K(G)$ có một vật đối ngẫu trái, nên $\eta$ là một đẳng cấu theo @thm:rgpv-transformation-iso.
:::

*Chứng minh thứ hai của @thm:tnfg-tannaka.* Lấy $F = \omega$. Khi đó $F(K^G)$ là đại số $K^G$. Đại số này có cơ sở gồm các hàm $\delta_x$ với $\delta_x(x) = 1$ và $\delta_x(y) = 0$ khi $y \neq x$. Các hàm này là lũy đẳng, tổng của chúng bằng 1, và $\delta_x \delta_y = 0$ khi $x \neq y$. Vậy một đồng cấu $\chi \colon K^G \to K$ đưa đúng một hàm trong số đó đến $1$, ta gọi hàm ấy là $\delta_g$, và đưa các hàm còn lại đến $0$. Do đó $\chi(f) = f(g)$. Theo @eq:tnfg-point-formula, họ của $\chi$ thỏa mãn $\xi(\theta_V(v)) = c_\xi(v)(g) = \xi(gv)$ với mọi $\xi$, nên $\theta_V(v) = gv$.

Với một nhóm vô hạn, $\operatorname{Aut}^{\otimes}(\omega)$ có thể lớn hơn nhóm: xem @exr:tnfg-infinite cho $\mathbb{Z}$. Với các nhóm compact, một điều kiện nữa làm cho định lý đúng trở lại, còn Chương 11 xuất phát từ chính nhóm $\operatorname{Aut}^{\otimes}(\omega)$.

::: check chk:tnfg-theorem
1. Những phương trình nào đối với $a = \sum_g a_g g$ nói rằng $a$ có kiểu nhóm? Hãy giải chúng mà không dùng @prop:hpfm-grouplike.
2. Với $F = \omega$, cho $\chi(f) = f(g)$. Xem như một ánh xạ giữa các hàm, $\eta_{K^G}$ là gì?
:::
