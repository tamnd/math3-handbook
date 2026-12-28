---
title: "Các nhóm unita"
source: content/A15-finite-group-theory/09-classical-groups/06-liet-unitary.md
source_hash: "10993eeb"
translator: agent
reviewed_by: ""
---

Kế hoạch vẫn như cũ, nhưng có hai điều mới. Các phép đẳng cự có thể có định thức khác 1, và có một nhóm không được sinh ra bởi các phép co dịch của nó.

Cho $V = \mathbb{F}_{q^2}^n$ với một dạng Hermite không suy biến $B$. Ta viết $N(a) = a\bar a$ như trong Mục 9.2.

## Các phép co dịch

::: definition def:liet-su-transvection (Phép co dịch unita) {lean="none: không có trong Mathlib"}
Cho $a \in V$ đẳng hướng, và cho $c \in \mathbb{F}_{q^2}^\times$ với $c + \bar c = 0$. Ánh xạ $t_{a,c}(v) = v + cB(a, v)a$ là một **phép co dịch unita** với tâm $\langle a \rangle$. Ta cũng đặt $t_{a,0} = 1$.
:::

Nó là một phép co dịch, nên định thức của nó bằng 1. Nó là một phép đẳng cự, vì $B(t_{a,c}v, t_{a,c}w) - B(v, w) = (c + \bar c)B(v, a)B(a, w) = 0$. Ở đây ta đã dùng $B(a, a) = 0$. Cũng như trước, $t_{a,c}t_{a,d} = t_{a,c+d}$, $gt_{a,c}g^{-1} = t_{ga,c}$ và $t_{ba,c} = t_{a,cb\bar b}$. Có $q$ phần tử $c$ với $c + \bar c = 0$. Vậy với một điểm đẳng hướng $x = \langle a \rangle$, các $t_{a,c}$ tạo thành một nhóm abel $A_x$ cấp $q$, và nhóm này chỉ phụ thuộc vào $x$. Nó chuẩn tắc trong nhóm con ổn định của $x$.

::: proposition prop:liet-su-two (Số chiều hai) {lean="none: không có trong Mathlib"}
$\mathrm{SU}_2(q) \cong \mathrm{SL}_2(q)$, và $\mathrm{SU}_2(q)$ được sinh ra bởi các phép co dịch unita của nó.
:::

::: proof
Cho $(e, f)$ là một cặp hyperbolic của $V$. Chọn $\delta \ne 0$ với $\bar\delta = -\delta$. Tập $W = \{xe + y\delta f : x, y \in \mathbb{F}_q\}$ là một không gian có số chiều 2 trên $\mathbb{F}_q$ và sinh ra $V$. Với $w = xe + y\delta f$ và $w' = x'e + y'\delta f$, ta có $B(w, w') = xy'\delta + yx'\bar\delta = \delta(xy' - yx')$. Vậy trên $W$, dạng này bằng $\delta$ nhân với định thức. Cho $\mathrm{SL}_2(q)$ tác động lên $W$ với cơ sở $e, \delta f$, và mở rộng các ma trận ra $V$. Chúng bảo toàn $B$ trên $W$, và do đó trên $V$. Điều này nhúng $\mathrm{SL}_2(q)$ vào $\mathrm{SU}_2(q)$. Cả hai nhóm có cấp $q(q^2 - 1)$ theo @eq:liet-orders. Vậy chúng bằng nhau.

Một phép co dịch của $W$ có dạng $w \mapsto w + b(xy' - yx')a$ với $a = xe + y\delta f \in W$, $w = x'e + y'\delta f$ và $b \in \mathbb{F}_q$. Đó là $t_{a,c}$ với $c = b\delta^{-1}$, và $\bar c = -c$. Theo @thm:pslq-generate, các phần tử này sinh ra nhóm.
:::

Bây giờ cho $n \ge 3$. Ta gọi $v$ là một *vectơ đơn vị* nếu $B(v, v) = 1$. Một mặt phẳng $\langle v, w \rangle$ với các vectơ đơn vị $v, w$ là không suy biến khi và chỉ khi $N(B(v, w)) \ne 1$, vì ma trận của $B$ trên nó có định thức $1 - B(v, w)B(w, v)$.

::: proposition prop:liet-su-generate (Các phần tử sinh của nhóm unita đặc biệt) {lean="none: không có trong Mathlib"}
Cho $n \ge 2$ và $(n, q) \ne (3, 2)$. Khi đó $\mathrm{SU}_n(q)$ được sinh ra bởi các phép co dịch unita của nó.
:::

::: proof
*Kế hoạch chứng minh.* Cho $T$ là nhóm mà các phép co dịch unita sinh ra. Ta chứng minh rằng $T$ bắc cầu trên các vectơ đơn vị. Sau đó ta dùng quy nạp theo $n$ với nhóm con ổn định của một vectơ đơn vị. Với nhóm $\mathrm{SU}_4(2)$, phép quy nạp sẽ cần trường hợp $(3, 2)$, nên nhóm này được xét bằng một lập luận riêng. Trường hợp $n = 2$ đã xong.

*Bước 1: các cặp trong một mặt phẳng không suy biến.* Cho $v, w$ là các vectơ đơn vị trong một mặt phẳng không suy biến $P$. Theo @thm:liet-witt, có một phép đẳng cự $g$ của $P$ chuyển $v$ thành $w$. Nhân $g$ với phép đẳng cự của $P$ giữ cố định $w$ và nhân các vectơ trực giao với $w$ với $\det(g)^{-1}$. Vậy ta có thể lấy $g \in \mathrm{SU}(P)$. Theo @prop:liet-su-two, $g$ là một tích các phép co dịch $t_{a,c}$ với $a \in P$, và chúng cũng xác định trên $V$. Vậy có một phần tử của $T$ chuyển $v$ thành $w$ và giữ cố định mọi vectơ của $P^\perp$. Điều này cũng áp dụng cho $w = \lambda v$ với $N(\lambda) = 1$: lấy $P = \langle v, y \rangle$ với một vectơ đơn vị $y \in \{v\}^\perp$.

*Bước 2: $T$ bắc cầu trên các vectơ đơn vị khi $n \ge 3$ và $(n, q) \ne (3, 2)$.* Cho $v, w$ là các vectơ đơn vị sao cho $\langle v, w \rangle$ là một mặt phẳng suy biến. Nó chứa một vectơ $r \ne 0$ trực giao với cả mặt phẳng. Vậy $r$ đẳng hướng và $w = \lambda v + \rho r$, trong đó $N(\lambda) = 1$ và $\rho \ne 0$. Theo Bước 1, ta có thể thay $v$ bằng $\lambda v$, và ta viết $r$ thay cho $\rho r$. Vậy $w = v + r$ và $B(v, r) = B(r, r) = 0$. Ta tìm một vectơ đơn vị $y$ sao cho $\langle v, y \rangle$ và $\langle w, y \rangle$ không suy biến. Khi đó Bước 1 chuyển $v$ thành $y$ và chuyển $y$ thành $w$. Theo @lem:liet-hyperbolic, có một $f \in \{v\}^\perp$ sao cho $(r, f)$ là một cặp hyperbolic.

Nếu $n \ge 4$, cho $y$ là một vectơ đơn vị trực giao với $v$, $r$ và $f$. Khi đó $B(v, y) = B(w, y) = 0$.

Nếu $n = 3$, thì $q \ge 3$, và có một $\gamma \ne 0$ với $N(\gamma) \ne 1$. Đặt $y = \sigma r + \gamma f$ với $\bar\sigma\gamma + \sigma\bar\gamma = 1$. Một $\sigma$ như thế tồn tại, vì $a \mapsto a + \bar a$ là toàn ánh lên $\mathbb{F}_q$. Khi đó $B(y, y) = 1$, $B(v, y) = 0$ và $B(w, y) = B(r, y) = \gamma$.

*Bước 3: quy nạp.* Cho $n \ge 3$ và $(n, q) \ne (3, 2)$, $(4, 2)$. Cho $v$ là một vectơ đơn vị và $g \in \mathrm{SU}_n(q)$. Theo Bước 2, có một $t \in T$ với $tgv = v$. Khi đó $tg$ biến $\{v\}^\perp$ thành chính nó với định thức 1. Theo giả thiết quy nạp, nó là một tích các phép co dịch $t_{a,c}$ với $a \in \{v\}^\perp$, và các phép này giữ cố định $v$. Vậy $tg \in T$ và $g \in T$.

*Bước 4: nhóm $\mathrm{SU}_4(2)$.* Cho $q = 2$, $n = 4$, và cho $T_v$ là nhóm con ổn định của một vectơ đơn vị $v$ trong $T$. Ta khẳng định rằng $T_v$ bắc cầu trên các vectơ đơn vị của $\{v\}^\perp$. Nếu điều này đúng, lấy $g \in \mathrm{SU}_4(2)$ và một vectơ đơn vị $u \in \{v\}^\perp$. Với một phần tử của $T$ và một phần tử của $T_v$, ta đi tới một phần tử giữ cố định $v$ và $u$. Nó tác động lên mặt phẳng $\{u, v\}^\perp$ như một phần tử của $\mathrm{SU}_2(2)$, nên nó thuộc $T$ theo @prop:liet-su-two.

Để chứng minh khẳng định, cho $u, u'$ là các vectơ đơn vị trong $\{v\}^\perp$. Nếu chúng tỉ lệ với nhau hoặc sinh ra một mặt phẳng không suy biến, thì Bước 1 trong không gian $\{v\}^\perp$ chuyển $u$ thành $u'$ và giữ cố định $v$. Nếu không, ta có thể giả sử $u' = u + r$ như trong Bước 2, với $r$ đẳng hướng và trực giao với $u$ và $v$. Ta viết ra một phần tử của $T$ cho việc này. Ta đang ở đặc số 2, và $c = 1$ thỏa mãn $c + \bar c = 0$. Nếu $y$ đẳng hướng và $B(r, y) = 0$, thì $r + y$ cũng đẳng hướng, và $s_y = t_{r+y,1}t_{y,1}t_{r,1}$ là ánh xạ $x \mapsto x + B(y, x)r + B(r, x)y$. Thật vậy, ba vectơ này đôi một trực giao. Vậy $s_y(x) - x$ là tổng của $B(r, x)r$, $B(y, x)y$ và $B(r + y, x)(r + y)$. Cho $\omega \in \mathbb{F}_4$ với $\omega^2 = \omega + 1$, nên $\bar\omega = \omega + 1$ và $N(\omega) = 1$. Các vectơ $y_1 = \omega u + v$ và $y_2 = \bar\omega u + v$ đẳng hướng và trực giao với $r$. Từ $B(r, u) = B(r, v) = 0$, ta được $s_{y_1}s_{y_2}(v) = v + (1 + 1)r = v$ và $s_{y_1}s_{y_2}(u) = u + (\bar\omega + \omega)r = u + r$. Vậy $s_{y_1}s_{y_2}$ là phần tử của $T_v$ mà ta cần.
:::

Trường hợp $(3, 2)$ thật sự là một ngoại lệ. Trong $\mathrm{SU}_3(2)$, một nhóm cấp 216, các phép co dịch chỉ sinh ra một nhóm con cấp 54. Các phép kiểm thử trong chương trình của chúng tôi tính ra con số này, và @exr:liet-psu32 cho thấy nhóm này giải được.

## Các nhóm đơn

Cho $n \ge 3$, cho $(r, f)$ là một cặp hyperbolic, và cho $u$ là một vectơ đơn vị trực giao với $r$ và $f$. Với $\alpha, s \in \mathbb{F}_{q^2}$ sao cho $N(\alpha) + s + \bar s = 0$, cho $h_{\alpha,s}$ là ánh xạ tuyến tính với $r \mapsto r$, $u \mapsto u - \bar\alpha r$ và $f \mapsto f + \alpha u + sr$, và là ánh xạ đồng nhất trên $\{r, f, u\}^\perp$. Nó bảo toàn $B$. Chẳng hạn, giá trị của $B$ tại ảnh của $f$ là $N(\alpha) + s + \bar s = 0$, và giá trị của ảnh này với ảnh của $u$ là $\alpha - \alpha = 0$. Vậy $h_{\alpha,s} \in \mathrm{SU}_n(q)$. Với mỗi $\alpha$ có một $s$, vì $s \mapsto s + \bar s$ là toàn ánh lên $\mathbb{F}_q$. Thêm một tính toán nữa cho $h_{\alpha,s}h_{\beta,t} = h_{\alpha+\beta,\,s+t-\bar\alpha\beta}$. Ta so sánh tích này với tích theo thứ tự ngược lại. Vì $h_{0,c} = t_{r,c}$, ta được
$$
[h_{\alpha,s}, h_{\beta,t}] = t_{r,c} \qquad \text{với } c = \bar\beta\alpha - \bar\alpha\beta .
$$ {#eq:liet-su-commutator}

::: theorem thm:liet-su-simple (Các nhóm unita đơn) {lean="none: không có trong Mathlib"}
Cho $n \ge 2$. Nhóm $\mathrm{PSU}_n(q)$ là một nhóm đơn không abel, trừ $\mathrm{PSU}_2(2)$, $\mathrm{PSU}_2(3)$ và $\mathrm{PSU}_3(2)$.
:::

::: proof
*Trường hợp $n = 2$.* Đẳng cấu của @prop:liet-su-two biến các vô hướng $\pm 1$ thành $\pm 1$. Vậy $\mathrm{PSU}_2(q) \cong \mathrm{PSL}_2(q)$, và đây là @thm:pslq-simple với các ngoại lệ $q = 2, 3$ của nó.

*Trường hợp $n \ge 3$.* Cho $G = \mathrm{SU}_n(q)$ tác động lên tập $X$ các điểm đẳng hướng. Ta kiểm tra các giả thiết của @lem:pslq-iwasawa.

*Nguyên thủy.* Trước hết xét các cặp có thứ tự gồm hai điểm đẳng hướng không thẳng hàng. Theo @thm:liet-witt, có một phép đẳng cự $g$ chuyển $(x, y)$ thành $(x', y')$. Không gian $\{x', y'\}^\perp$ không suy biến và khác 0. Vậy có một phép đẳng cự giữ cố định $x'$ và $y'$ và nhân một vectơ đơn vị của không gian này với $\det(g)^{-1}$. Sau phép hiệu chỉnh này, $\det g = 1$. Vậy $G$ bắc cầu trên các cặp ấy. Với $n = 3$, chỉ số Witt bằng 1, nên không có hai điểm khác nhau nào thẳng hàng. Khi đó $G$ là 2-bắc cầu trên $X$, và nó nguyên thủy theo @prop:prim-two-transitive.

Cho $n \ge 4$, và xét các điểm thẳng hàng khác nhau. Một lần nữa, với mỗi định thức $d$ có $N(d) = 1$, ta cần một phép đẳng cự có định thức ấy và giữ cố định hai điểm $\langle e_1 \rangle$ và $\langle e_2 \rangle$. Theo @lem:liet-hyperbolic, có các cặp hyperbolic trực giao với nhau $(e_1, f_1)$ và $(e_2, f_2)$. Ánh xạ với $e_1 \mapsto ae_1$ và $f_1 \mapsto \bar a^{-1}f_1$, và là ánh xạ đồng nhất trên $\{e_1, f_1\}^\perp$, là một phép đẳng cự có định thức $a\bar a^{-1} = a^{1-q}$. Các lũy thừa $a^{1-q}$ tạo thành một nhóm con cấp $(q^2 - 1)/(q - 1) = q + 1$ của nhóm cyclic $\mathbb{F}_{q^2}^\times$. Vậy chúng là tất cả các $d$ với $N(d) = 1$. Bây giờ ta áp dụng được @lem:liet-primitive.

*Hạt nhân.* Cho $g \in G$ giữ cố định mỗi điểm đẳng hướng. Lấy một cơ sở như trong @thm:liet-hermitian, với các cặp hyperbolic $(e_i, f_i)$ và, khi $n$ lẻ, một vectơ đơn vị $u$. Các $e_i$ và $f_i$ này được nhân với các vô hướng. Nếu $c \ne 0$ và $c + \bar c = 0$, thì $e_i + cf_i$ đẳng hướng, nên các vô hướng của $e_i$ và $f_i$ bằng nhau. Các vectơ $e_1 + e_i$ cũng đẳng hướng. Vậy $g$ có cùng một vô hướng $\lambda$ trên mọi vectơ này. Khi $n$ lẻ, cho $a + \bar a = -1$. Khi đó $e_1 + af_1 + u$ đẳng hướng, và $gu = \lambda u$. Vậy $g$ là một ma trận vô hướng. Các ma trận vô hướng giữ cố định mọi điểm.

*Nhóm con $A_x$.* Nó là nhóm abel và chuẩn tắc trong nhóm con ổn định của $x$. Các nhóm liên hợp của nó là tất cả các nhóm $A_y$ với $y \in X$. Chúng sinh ra $G$ theo @prop:liet-su-generate, vì $(n, q) \ne (3, 2)$.

*Hoàn hảo.* Lấy $\alpha = 1$ trong @eq:liet-su-commutator. Khi đó $c = \bar\beta - \beta$. Ánh xạ $\beta \mapsto \bar\beta - \beta$ là cộng tính với hạt nhân $\mathbb{F}_q$. Vậy nó có $q$ giá trị, và đó là tất cả các $c$ với $c + \bar c = 0$. Do đó $A_x \le G'$ với $x = \langle r \rangle$. Vì $G'$ chuẩn tắc, nó chứa mọi $A_y$, và vậy $G' = G$.

*Các ngoại lệ.* $\mathrm{PSU}_2(2)$ và $\mathrm{PSU}_2(3)$ là các nhóm giải được $\mathrm{PSL}_2(2)$ và $\mathrm{PSL}_2(3)$. Nhóm $\mathrm{PSU}_3(2)$ có cấp 72. Theo các định lý Sylow, nó có một hoặc bốn 3-nhóm con Sylow. Nếu chỉ có một, thì đó là một nhóm con chuẩn tắc cấp 9. Nếu có bốn, thì nhóm hoán vị chúng một cách bắc cầu. Hạt nhân của tác động này là một nhóm con chuẩn tắc, và nó không phải là 1 cũng không phải là toàn bộ nhóm, vì $72 > 4!$. Vậy $\mathrm{PSU}_3(2)$ không phải là nhóm đơn.
:::

::: example ex:liet-psu33 (Hai mươi tám điểm)
Cho $q = 3$ và $n = 3$. Có $(27 + 1)(9 - 1)/(9 - 1) = 28$ điểm đẳng hướng trong mặt phẳng xạ ảnh trên $\mathbb{F}_9$. Hai điểm trong số đó sinh ra một mặt phẳng không suy biến của $V$, và mặt phẳng này chứa $q + 1 = 4$ điểm đẳng hướng. Vậy 28 điểm nằm trên $28 \cdot 27/(4 \cdot 3) = 63$ *cát tuyến (secant line)* như thế, và mỗi điểm nằm trên $27/3 = 9$ cát tuyến. @fig:liet-unitary cho thấy chúng.

Nhóm $\mathrm{SU}_3(3) = \mathrm{PSU}_3(3)$ cấp 6048 là 2-bắc cầu trên 28 điểm. Có 27 phần tử $h_{\alpha,s}$, chúng giữ cố định $\langle r \rangle$ và chuyển $\langle f \rangle$ tới 27 điểm còn lại.
:::

::: figure fig:liet-unitary {fig=a15-liet-unitary width=0.92}
Tất cả 28 điểm đẳng hướng với $q = 3$, nằm trên bốn vòng tròn, mỗi vòng có bảy điểm, sao cho phép quay $1/7$ vòng tròn ứng với một phần tử cấp 7 của $\mathrm{SU}_3(3)$. Mỗi bức trong chín bức tranh cho thấy một cát tuyến dưới dạng một tứ giác với bốn điểm của nó. Các ảnh của chín cát tuyến này qua các phép quay là toàn bộ 63 cát tuyến.
:::

::: check chk:liet-unitary
1. Không gian $\mathbb{F}_{q^2}^3$ với một dạng Hermite có bao nhiêu điểm đẳng hướng, và có bao nhiêu cát tuyến?
2. Vì sao trong số chiều 3 không có cặp điểm đẳng hướng khác nhau nào thẳng hàng?
3. Bước nào trong chứng minh của @thm:liet-su-simple không dùng được cho $\mathrm{PSU}_3(2)$?
:::
