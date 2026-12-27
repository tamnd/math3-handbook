---
title: "Lời giải"
source: content/A9-lie-algebras/10-enveloping-pbw/solutions.md
source_hash: "93b3de92"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pbw-opening
1. $xyx = y(x + 1)x = yx^2 + yx$ và $x^2y^2 = y^2(x + 2)^2 = y^2x^2 + 4y^2x + 4y^2$.
2. Đại số đa thức $k[x]$. Mọi móc bằng $0$, và $T(L)$ với $L = kx$ đã là $k[x]$.
3. $\rho(x) = \rho(y) = 0$ và $\rho(z) = 1$. Các tích trong $k$ giao hoán, nên quy tắc đòi hỏi $\rho([M, M]) = 0$, và $[M, M]$ sinh bởi $x$ và $y$.
:::

::: answer chk:pbw-universal
1. $F(\iota([x, y])) = F(\iota(x))F(\iota(y)) - F(\iota(y))F(\iota(x)) = 0$, vì $k$ giao hoán.
2. $S(ef) = S(f)S(e) = (-f)(-e) = fe$. Tương tự $S(fe) = ef$ và $S(h^2) = h^2$, nên $S$ giữ cố định $ef + fe + \tfrac12h^2$.
3. Bằng vô hướng $\varepsilon(u)$ của @ex:pbw-counit. Cả $u \mapsto \varepsilon(u)\,\mathrm{id}$ và tác động đều là các đồng cấu đại số, và chúng trùng nhau trên $\iota(L)$.
:::

::: answer chk:pbw-filtrations
1. $xy - yx - y = 0$ trong $U(L)$. Vậy phần tử này là $2yx^2$. Trong đặc số khác $2$ hạng tử cao nhất của nó là $2\bar y\bar x^2$, có bậc $3$. Trong đặc số $2$ phần tử này bằng $0$ và không có hạng tử cao nhất.
2. $n = 8$ cho $\binom91 = 9$ và $\binom{10}2 = 45$.
3. $\operatorname{gr}_0 A = k$, $\operatorname{gr}_1 A = A/k$ sinh bởi lớp của $t$, và $\operatorname{gr}_p A = 0$ với $p \ge 2$. Vậy $\operatorname{gr} A \cong k[t]/(t^2)$, với $t$ ở bậc $1$.
:::

::: answer chk:pbw-theorem
1. Không gian $U_2(L)$ có số chiều $\binom42 = 6$, và hệ thức duy nhất giữa bảy phần tử là $xy - yx = y$. Vậy bạn có thể bỏ một trong $xy$, $yx$ và $y$, và không bỏ được phần tử nào khác.
2. Mở rộng $x, y$ thành một cơ sở của $L$, với $x < y$ trong thứ tự. Khi đó $xy$ là một đơn thức có thứ tự, nên nó khác $0$. Cho $a\,xy + b\,yx = 0$. Điều này nói rằng $(a + b)xy - b[x, y] = 0$. Phần tử $[x, y]$ là một tổ hợp của các đơn thức có thứ tự độ dài $1$. Vậy $a + b = 0$ và $b[x, y] = 0$. Vậy $xy$ và $yx$ độc lập tuyến tính khi và chỉ khi $[x, y] \neq 0$. Trong trường hợp còn lại chúng bằng nhau.
3. Trong trường hợp $i = j$ của $(C_p)$, và cho $[x_j, x_i] = -[x_i, x_j]$, điều này suy ra từ $[x, x] = 0$.
:::

::: answer chk:pbw-sl2
1. $hf = f(h - 2)$ cho $h^2f = f(h - 2)^2 = fh^2 - 4fh + 4f$. Và $eh = (h - 2)e$ cho $eh^2 = (h - 2)^2e = h^2e - 4he + 4e$.
2. Trên $V(2)$ phần tử $c$ tác động bằng $\tfrac12 \cdot 2 \cdot 4 = 4$, nên $c^2 - 4c$ tác động bằng $0$. Nhưng $c^2 - 4c \neq 0$, vì $c$ và $c^2$ độc lập tuyến tính.
3. Phần tử $h$: nó giao hoán với chính nó, nhưng $[h, e] = 2e \neq 0$. Một phần tử khác là $fe$.
:::

::: answer chk:pbw-free
1. Không gian $kx$ có số chiều $1$, với móc $0$. Nó có tính chất phổ dụng, vì $x$ có thể đi đến một phần tử bất kỳ của $M$.
2. $\ell_1 = 3$, $\ell_2 = \tfrac12(9 - 3) = 3$ và $\ell_3 = \tfrac13(27 - 3) = 8$.
3. $y(xy - yx) - (xy - yx)y = 2yxy - yyx - xyy$.
:::

::: answer chk:pbw-relations
1. Đại số Lie không abel có số chiều $2$. Các lớp của $x$ và $y$ sinh ra không gian, và đại số của @ex:pbw-affine thỏa mãn hệ thức.
2. Các hệ thức cho $x = [x, y] = y$. Vậy $x = [x, x] = 0$ và $y = 0$.
3. $k\langle x, y \rangle/(xy - yx) = k[x, y]$, theo @prop:pbw-relations-envelope.
:::

::: answer chk:pbw-limits
1. $[h, e] = 2e = 0$ và $[h, f] = -2f = 0$, và $h$ giao hoán với chính nó. Vậy $h$ giao hoán với các phần tử sinh.
2. $y^p$ và $x^p - x$. Ta có $(\operatorname{ad} y)^2 = 0$ trên $L$, nên $(\operatorname{ad} y)^p = 0$. Và $\operatorname{ad} x$ có các trị riêng $0$ và $1$, nên $(\operatorname{ad} x)^p = \operatorname{ad} x$. Bây giờ dùng @lem:pbw-p-power.
3. Theo @eq:pbw-weight, $[h, e^m] = 2m\,e^m$. Phần tử này khác $0$ trong đặc số $0$.
:::

## Bài tập

::: solution exr:pbw-ef2
Theo @eq:pbw-eff, $f^2e = ef^2 - 2fh + 2f$. Trong thứ tự mới $fh$ là sai, và $fh = hf + 2f$. Vậy
$$ f^2e = ef^2 - 2hf - 4f + 2f = ef^2 - 2hf - 2f . $$
Trực tiếp từ các quy tắc: $f^2e = f(ef - h) = (ef - h)f - fh = ef^2 - hf - (hf + 2f)$. Kết quả giống nhau.
:::

::: solution exr:pbw-dims
Theo @eq:pbw-dimension với $n = 3$, số chiều là $\binom{p+3}{3} = \tfrac16(p + 1)(p + 2)(p + 3)$. Với $p = 0, \dots, 5$ đây là $1, 4, 10, 20, 35, 56$. Các đơn thức không có $h$ là $f^ae^c$ với $a + c \le 5$. Có $\binom{5+2}{2} = 21$ đơn thức như vậy.
:::

::: solution exr:pbw-abelian
Nếu mọi móc bằng $0$, thì $J$ sinh bởi các phần tử $x \otimes y - y \otimes x$. Đây là iđêan trong định nghĩa của $S(L)$ (@def:talg-symmetric-algebra), nên $U(L) = S(L)$.

Ngược lại, cho $U(L)$ giao hoán. Khi đó $\iota([x, y]) = \iota(x)\iota(y) - \iota(y)\iota(x) = 0$ với mọi $x, y \in L$. Theo @cor:pbw-injective, $\iota$ là đơn ánh, nên $[x, y] = 0$.
:::

::: solution exr:pbw-affine
Lấy thứ tự $y < x$. Theo định lý PBW mỗi phần tử là $z = \sum_b y^bg_b(x)$ với các đa thức $g_b$ duy nhất. Cho $z$ nằm trong tâm. Theo @eq:pbw-affine $xy^b = y^b(x + b)$, nên
$$ 0 = [x, z] = \sum_b b\, y^bg_b(x) . $$
Trong đặc số $0$ điều này cho $g_b = 0$ với $b \ge 1$. Vậy $z = g(x)$ với $g = g_0$. Tiếp theo, $g(x)y = yg(x + 1)$. Vậy $0 = [z, y] = y\bigl(g(x + 1) - g(x)\bigr)$, và $g(x + 1) = g(x)$. Khi đó $g(m) = g(0)$ với mọi số nguyên $m \ge 0$. Đa thức $g - g(0)$ có vô hạn nghiệm, nên $g$ là hằng. Vậy $z \in k$. Các vô hướng nằm trong tâm, nên tâm là $k$.
:::

::: solution exr:pbw-weyl-quotient
*Đẳng cấu.* Ánh xạ tuyến tính $p \mapsto \partial$, $q \mapsto x$, $z \mapsto 1$ bảo toàn các móc, vì $\partial x - x\partial = 1$ và $1$ nằm trong tâm. Vậy nó mở rộng thành một đồng cấu $F \colon U(H) \to A_1(k)$. Nó là toàn ánh, và $F(z - 1) = 0$. Vậy nó cho một đồng cấu $U(H)/(z - 1) \to A_1(k)$. Với thứ tự $q < p < z$ các đơn thức $q^ap^bz^c$ là một cơ sở của $U(H)$. Trong thương, $z = 1$, nên các lớp của $q^ap^b$ sinh ra nó. Chúng đi đến $x^a\partial^b$, và các toán tử này độc lập tuyến tính theo @ex:pbw-weyl-graded. Vậy đồng cấu là đơn ánh.

*Tác động lũy linh.* Cho $V$ là một môđun hữu hạn chiều trên $\mathbb{C}$. Nó là tổng trực tiếp của các không gian riêng suy rộng $V_\lambda$ của $z$. Các toán tử $p$ và $q$ giao hoán với $z$, nên chúng ánh xạ $V_\lambda$ vào chính nó. Trên $V_\lambda$ vết của $z = pq - qp$ là $0$. Nó cũng là $\lambda \dim V_\lambda$. Vậy $V_\lambda = 0$ với $\lambda \neq 0$. Vậy $V = V_0$, và $z$ lũy linh trên đó.
:::

::: solution exr:pbw-modules
1. Theo @thm:talg-universal ánh xạ $\rho \colon L \to \operatorname{End}(V)$ mở rộng thành một đồng cấu $\tilde\rho \colon T(L) \to \operatorname{End}(V)$. Nó đưa $x \otimes y - y \otimes x - [x, y]$ đến $\rho(x)\rho(y) - \rho(y)\rho(x) - \rho([x, y]) = 0$. Vậy nó đưa $J$ đến $0$, và $T(L)/J = U(L)$ tác động lên $V$. Mỗi $\iota(x)$ tác động bằng $\rho(x)$. Các phần tử này sinh ra $U(L)$, nên không có tác động nào khác có tính chất này. Ngược lại, một $U(L)$-môđun trái trở thành một $L$-môđun với $xv = \iota(x)v$, theo @eq:pbw-iota. Với phần 2 của mệnh đề, một không gian con hoặc một ánh xạ tuyến tính tương thích với các phần tử sinh $\iota(x)$ thì tương thích với toàn bộ $U(L)$, và ngược lại.
2. Không gian con $U(L)v$ chứa $v = 1v$ và đóng dưới $L$. Một môđun con chứa $v$ thì đóng dưới $U(L)$, nên nó chứa $U(L)v$. Ánh xạ $u \mapsto uv$ là một đồng cấu từ $U(L)$ lên toàn bộ $U(L)v$. Hạt nhân $I$ của nó là một iđêan trái, nên $U(L)v \cong U(L)/I$.

Với $V(1)$ ta có $ev_0 = 0$, $hv_0 = v_0$ và $f^2v_0 = 0$. Vậy $I$ chứa iđêan trái $I'$ sinh bởi $e$, $h - 1$ và $f^2$. Ta khẳng định rằng $I = I'$. Theo môđun $I'$ một phần tử cơ sở $f^ah^be^c$ bằng $0$ nếu $c \ge 1$. Với $c = 0$ nó đồng dư với $f^a$, vì $h^b - 1$ là một bội trái của $h - 1$. Và $f^a \in I'$ với $a \ge 2$. Vậy $U/I'$ sinh bởi các lớp của $1$ và $f$. Thương $U/I \cong V(1)$ của nó có số chiều $2$. Vậy $I = I'$, và $I$ sinh bởi $e$, $h - 1$ và $f^2$.
:::

::: solution exr:pbw-surjection
Cho $A_p$ là không gian sinh bởi các tích của không quá $p$ phần tử của $V$. Vậy $A_0 = k$ và $A_1 = k + V$. Cho $\bar v$ là lớp của $v \in V$ trong $\operatorname{gr}_1 A$. Lớp của $v_1 \cdots v_p$ trong $\operatorname{gr}_p A$ là $\bar v_1 \cdots \bar v_p$, nên các $\bar v$ sinh ra $\operatorname{gr} A$. Theo giả thiết $vw - wv \in A_1$, nên $\bar v\bar w - \bar w\bar v = 0$ trong $A_2/A_1$. Vậy $\operatorname{gr} A$ giao hoán, và $v \mapsto \bar v$ mở rộng thành một đồng cấu từ $S(V)$ lên toàn bộ $\operatorname{gr} A$.

Với $A = M_2(k)$ và $V = \mathfrak{sl}_2(k)$ giả thiết đúng, vì một hoán tử có vết $0$. Trong đặc số khác $2$ ma trận đơn vị có vết $2 \neq 0$, nên $k \cap V = 0$. Vậy $\dim A_1 = 1 + 3 = 4$ và $A_1 = A$. Vậy $\operatorname{gr}_0 A = k$, $\operatorname{gr}_1 A \cong V$ và $\operatorname{gr}_p A = 0$ với $p \ge 2$. Vậy $\operatorname{gr} A = k \oplus V$ với $V \cdot V = 0$. Nó là thương của $k[f, h, e]$ theo mọi đa thức không có số hạng bậc $0$ và $1$.
:::

::: solution exr:pbw-efk
Từ $hf = fh - 2f = f(h - 2)$ ta được $h^jf = f(h - 2)^j$ khi dùng nó $j$ lần. Vậy $g(h)f = fg(h - 2)$ với mỗi đa thức $g$, và $g(h)f^r = f^rg(h - 2r)$.

Trong tổng $\sum_{i=0}^{k-1} f^i(ef - fe)f^{k-1-i}$ các số hạng $f^ief^{k-i}$ triệt tiêu từng cặp, và còn lại $ef^k - f^ke$. Với $[e, f] = h$ và $r = k - 1 - i$,
$$ [e, f^k] = \sum_{i=0}^{k-1} f^ihf^{k-1-i} = \sum_{r=0}^{k-1} f^{k-1}(h - 2r) = f^{k-1}\bigl(kh - k(k - 1)\bigr) = kf^{k-1}(h - k + 1) . $$
:::

::: solution exr:pbw-e2f
1. Phép chuyển vị các ma trận đưa $e \mapsto f$, $f \mapsto e$ và $h \mapsto h$. Nó thỏa mãn $(xy)^T = y^Tx^T$, nên $[x, y]^T = [y^T, x^T]$. Vậy $x \mapsto \iota(x^T)$ là một đồng cấu đại số Lie từ $\mathfrak{sl}_2$ đến $U(\mathfrak{sl}_2)^{\mathrm{op}}$, tức là đại số với tích $u * v = vu$. Theo @thm:pbw-universal nó mở rộng thành một đồng cấu $\tau \colon U(\mathfrak{sl}_2) \to U(\mathfrak{sl}_2)^{\mathrm{op}}$. Vậy $\tau(uv) = \tau(v)\tau(u)$. Ánh xạ $\tau \circ \tau$ là một đồng cấu giữ cố định $e$, $f$, $h$, nên nó là ánh xạ đồng nhất, và $\tau$ là song ánh.
2. Ta áp dụng $\tau$ cho $ef^k - f^ke = kf^{k-1}(h - k + 1)$. Vế trái trở thành $e^kf - fe^k$. Vậy
$$ e^kf - fe^k = k(h - k + 1)e^{k-1} . $$
Với $k = 2$ đây là $2(h - 1)e = 2he - 2e$, như trong @eq:pbw-eef.
:::

::: solution exr:pbw-products
1. Với $x, y \in L$ các phần tử $x \otimes 1$ và $1 \otimes y$ giao hoán. Vậy hoán tử của $x \otimes 1 + 1 \otimes x$ và $y \otimes 1 + 1 \otimes y$ là $[x, y] \otimes 1 + 1 \otimes [x, y]$. Theo @thm:pbw-universal đồng cấu $\Delta$ tồn tại. Trên $V \otimes W$ phần tử $x \in L$ tác động bằng $x \otimes 1 + 1 \otimes x = \Delta(x)$ (@prop:lalg-new-modules). Vậy $u \mapsto \Delta(u)$ và tác động của $U(L)$ là hai đồng cấu $U(L) \to \operatorname{End}(V \otimes W)$ trùng nhau trên $L$. Vậy chúng bằng nhau.
2. Hai số hạng của $\Delta(x)$ giao hoán, nên định lý nhị thức cho
$$ \Delta(x^m) = (x \otimes 1 + 1 \otimes x)^m = \sum_{i=0}^{m} \binom mi x^i \otimes x^{m-i} . $$
Với $a = (a_1, \dots, a_n)$ đặt $x^{(a)} = \frac{x_1^{a_1}}{a_1!} \cdots \frac{x_n^{a_n}}{a_n!}$. Trong đặc số $0$ các phần tử này là một cơ sở của $U(L)$, theo định lý PBW. Công thức cho $\Delta(x^m)$, chia cho $m!$, có các hệ số $1$ trước $\frac{x^i}{i!} \otimes \frac{x^{m-i}}{(m-i)!}$. Nhân theo $n$ chữ cái theo thứ tự:
$$ \Delta(x^{(a)}) = \sum_{b + c = a} x^{(b)} \otimes x^{(c)} . $$
Cho $u = \sum_a u_ax^{(a)}$. Các tích $x^{(b)} \otimes x^{(c)}$ là một cơ sở của $U(L) \otimes U(L)$. Trong $\Delta'(u)$ hệ số của $x^{(b)} \otimes x^{(c)}$ là $u_{b+c}$ khi $b \neq 0$ và $c \neq 0$. Nó là $0$ khi đúng một trong $b$, $c$ bằng $0$. Với $b = c = 0$ nó là $u_0 - u_0 - u_0 = -u_0$. Vậy $\Delta'(u) = 0$ khi và chỉ khi $u_0 = 0$ và $u_a = 0$ với mọi $a$ là tổng của hai vectơ khác không. Đây là các $a$ với $a_1 + \dots + a_n \ge 2$. Còn lại $u = \sum_i u_ix_i \in L$.
:::

::: solution exr:pbw-compute-sl3
`Count` với $d = 8$ và cận $4$ trả về $1, 9, 45, 165, 495$. Đây là $\binom88$, $\binom98$, $\binom{10}8$, $\binom{11}8$ và $\binom{12}8$. Kiểm thử `TestCount` so sánh chúng.

Với phần thứ hai, lấy từ $x_ix_jx_l$. Cách thứ nhất gọi `Rewrite` trên $x_ix_j$, nhân với $x_l$ và gọi `Rewrite` lần nữa. Cách thứ hai bắt đầu với $x_jx_l$ và nhân với $x_i$ từ bên trái. Kiểm thử `TestAssociative` kiểm tra rằng hai kết quả trùng nhau với mọi bộ trong $512$ bộ ba. Theo @thm:pbw-theorem điều này phải đúng, vì mọi phần tử này bằng nhau trong $U(\mathfrak{sl}_3)$. Phép tính xác nhận bảng các móc: với một bảng thay phiên vi phạm đồng nhất thức Jacobi, hai kết quả khác nhau ở một bộ ba nào đó.
:::

::: solution exr:pbw-lean
Ánh xạ `UniversalEnvelopingAlgebra.ι K` là một đồng cấu đại số Lie. Vậy `LieHom.map_lie` đưa nó vào bên trong móc, và `Ring.lie_def` viết móc của một vành thành một hoán tử.

```lean
import Mathlib

attribute [local instance 100] LieRing.ofAssociativeRing

example (K L : Type*) [Field K] [LieRing L] [LieAlgebra K L] (x y : L) :
    UniversalEnvelopingAlgebra.ι K ⁅x, y⁆ =
      UniversalEnvelopingAlgebra.ι K x * UniversalEnvelopingAlgebra.ι K y -
        UniversalEnvelopingAlgebra.ι K y * UniversalEnvelopingAlgebra.ι K x := by
  rw [LieHom.map_lie, Ring.lie_def]
```
:::

::: solution exr:pbw-module-on-s
1. Viết $z_f, z_h, z_e$ cho các biến. Ta có $x \cdot 1 = z_x$ và $z_f = f \cdot 1$. Vậy
$$ e \cdot z_f = f \cdot (e \cdot 1) + [e, f] \cdot 1 = f \cdot z_e + h \cdot 1 = z_fz_e + z_h , $$
$$ h \cdot z_f = f \cdot (h \cdot 1) + [h, f] \cdot 1 = z_fz_h - 2z_f . $$
Tiếp theo, $z_f^2 = f \cdot z_f$, và $f \cdot z_M = z_fz_M$ với mọi $M$, vì $f$ là chữ cái đầu tiên. Vậy
$$ e \cdot z_f^2 = f \cdot (e \cdot z_f) + h \cdot z_f = z_f^2z_e + z_fz_h + z_fz_h - 2z_f = z_f^2z_e + 2z_fz_h - 2z_f . $$
Đây là @eq:pbw-eff với các chữ cái giao hoán.
2. Cho $\rho(x)$ là toán tử $s \mapsto x \cdot s$ trên $S(L)$. Giả thiết nói rằng $\rho([x, y]) = \rho(x)\rho(y) - \rho(y)\rho(x)$. Cho $j = [x, [y, z]] + [y, [z, x]] + [z, [x, y]]$. Khi đó $\rho(j)$ là cùng tổng ấy của các hoán tử của các toán tử $\rho(x)$, $\rho(y)$, $\rho(z)$. Các hoán tử của các toán tử thỏa mãn đồng nhất thức Jacobi, nên $\rho(j) = 0$. Vậy $j = j \cdot 1 = \rho(j)1 = 0$. Móc thay phiên theo giả thiết, nên $L$ là một đại số Lie.
:::

::: solution exr:pbw-center-sl2
Theo @thm:pbw-theorem ta có thể đọc $\operatorname{gr} U(\mathfrak{sl}_2)$ là $S = k[f, h, e]$.

1. Cho $z$ nằm trong tâm, có bậc $n$ và hạng tử cao nhất $s \in S^n$. Với $x, y_1, \dots, y_n \in \mathfrak{sl}_2$ quy tắc tích cho
$$ [x, y_1 \cdots y_n] = \sum_{i=1}^{n} y_1 \cdots [x, y_i] \cdots y_n . $$
Lớp của vế phải trong $\operatorname{gr}_n$ là $D_x(y_1 \cdots y_n)$. Vậy với mỗi $u \in U_n(\mathfrak{sl}_2)$ lớp của $[x, u]$ trong $\operatorname{gr}_n$ là $D_x$ của lớp của $u$. Với $u = z$ điều này cho $D_x(s) = 0$. Lấy $x = e$ và $x = h$.
2. Ta có $D_h(f^ah^be^c) = 2(c - a)f^ah^be^c$. Trong đặc số $0$ một đa thức bị $D_h$ triệt tiêu chỉ có các đơn thức với $a = c$. Vậy nó là một đa thức theo $h$ và $fe$. Vì $fe = \tfrac12w - \tfrac14h^2$, nó là một đa thức $P(h, w)$, và $h$ và $w$ độc lập đại số. Tiếp theo, $D_e(e) = 0$, $D_e(h) = -2e$ và $D_e(f) = h$. Vậy $D_e(w) = 2he + \tfrac12 \cdot 2h \cdot (-2e) = 0$, và
$$ D_e(P(h, w)) = -2e\, \frac{\partial P}{\partial h}(h, w) . $$
Nếu biểu thức này bằng $0$, thì $\partial P/\partial h = 0$. Trong đặc số $0$ điều này nói rằng $P$ là một đa thức chỉ theo $w$.
3. Phần tử $c$ nằm trong tâm: $[h, c] = 0$ theo @eq:pbw-weight, vì $c = 2fe + h + \tfrac12h^2$. Với $e$,
$$ [e, c] = 2he - 2e + \tfrac12(-2eh - 2he) = 2he - 2e - (2he - 2e) = 0 . $$
Ở đây ta đã dùng $[e, fe] = he$, $[e, h] = -2e$ và $eh = he - 2e$. Phản tự đẳng cấu $\tau$ của @exr:pbw-e2f giữ cố định $c$ và đưa $e$ đến $f$, nên $[f, c] = 0$ cũng đúng. Hạng tử cao nhất của $c$ là $w$. Bây giờ cho $z$ nằm trong tâm và có bậc $n$. Ta chứng tỏ $z \in k[c]$ bằng quy nạp theo $n$. Với $n = 0$ nó là một vô hướng. Với $n \ge 1$ hạng tử cao nhất của nó thuần nhất bậc $n$ và là một đa thức theo $w$, và $w$ có bậc $2$. Vậy $n$ chẵn, và hạng tử cao nhất là $\alpha w^{n/2}$ với $\alpha \in k$. Khi đó $z - \alpha c^{n/2}$ nằm trong tâm và bằng $0$ hoặc có bậc nhỏ hơn. Theo quy nạp nó nằm trong $k[c]$, nên $z$ cũng vậy.
:::

::: solution exr:pbw-witt
1. Cho $w$ là một từ có độ dài $m \ge 1$. Các phép dịch vòng giữ cố định $w$ lập thành một nhóm con của $\mathbb{Z}/m$. Vậy nó sinh bởi một ước $d$ của $m$, và $w = v^{m/d}$, trong đó $v$ là từ gồm $d$ chữ cái đầu tiên. Cho $w = u^r$ với $u$ nguyên thủy có độ dài $d'$. Phép dịch vòng $d'$ chỗ giữ cố định $w$, nên $d$ chia hết $d'$. Vậy $u$ là một lũy thừa của $v$, và $u = v$ vì $u$ nguyên thủy. Một $u$ như vậy tồn tại: lấy một từ ngắn nhất mà $w$ là một lũy thừa của nó. Vậy $w$ là một lũy thừa của đúng một từ nguyên thủy.

Cho $q_d$ là số các từ nguyên thủy có độ dài $d$. Ta đã chứng tỏ $n^m = \sum_{d \mid m} q_d$ với mọi $m \ge 1$. Theo @eq:pbw-witt các số $d\,\ell_d$ thỏa mãn cùng các phương trình ấy. Các phương trình này lần lượt xác định các số. Vậy $q_m = m\,\ell_m$.

Nếu $w$ nguyên thủy, thì $d = m$. Vậy $m$ phép dịch vòng của nó cho các từ khác nhau, và các từ ấy cũng nguyên thủy. Vậy các từ nguyên thủy có độ dài $m$ chia thành $q_m/m = \ell_m$ lớp sai khác một phép dịch vòng.

2. Với $n = 2$ mỗi lớp có một từ đại diện là: $x$, $y$ với $m = 1$; $xy$ với $m = 2$; $xxy$, $xyy$ với $m = 3$; $xxxy$, $xxyy$, $xyyy$ với $m = 4$. Từ $xyxy$ không nguyên thủy. Điều này cho $2, 1, 2, 3$. Với $n \ge 2$ từ $xy^{m-1}$ chứa chữ cái $x$ một lần, nên nó nguyên thủy, và $\ell_m > 0$. Với một số nguyên tố $q$, @eq:pbw-witt nói rằng $q\,\ell_q + \ell_1 = n^q$ với $\ell_1 = n$. Vậy $n^q - n = q\,\ell_q$ chia hết cho $q$.
:::

::: solution exr:pbw-no-zero-divisors
1. Cho $uv = 1$. Theo @cor:pbw-domain $\deg u + \deg v = \deg 1 = 0$. Vậy $\deg u = 0$, và $u \in U_0(L) = k$ là một vô hướng khác không. Các vô hướng khác không có nghịch đảo.
2. Với $a = (a_1, \dots, a_n)$ cho $x^a = x_1^{a_1} \cdots x_n^{a_n}$, và cho $\lvert a \rvert$ là tổng của các $a_i$. Viết $a < b$ nếu $\lvert a \rvert < \lvert b \rvert$, hoặc nếu các tổng bằng nhau và $a_i < b_i$ ở vị trí $i$ đầu tiên mà chúng khác nhau. Đây là một thứ tự toàn phần, và $a < b$ kéo theo $a + c < b + c$. Theo @prop:pbw-surjection, khi đổi thứ tự các chữ cái trong một tích, tích ấy thay đổi một phần tử có bậc nhỏ hơn. Vậy
$$ x^ax^b = x^{a+b} + \text{các số hạng } x^c \text{ với } \lvert c \rvert < \lvert a \rvert + \lvert b \rvert . $$
Cho $u, v \neq 0$ có các số hạng lớn nhất $\alpha x^a$ và $\beta x^b$. Với mọi cặp số hạng khác, $x^{a'}$ của $u$ và $x^{b'}$ của $v$, ta có $a' + b' < a + b$. Vậy mọi số hạng của $x^{a'}x^{b'}$ nhỏ hơn $x^{a+b}$. Vậy $x^{a+b}$ có hệ số $\alpha\beta \neq 0$ trong $uv$. Nó là một phần tử cơ sở, nên $uv \neq 0$.
:::

::: solution exr:pbw-poincare
Ta viết $x_1x_2 \cdots x_m$ cho tensor $x_1 \otimes x_2 \otimes \cdots \otimes x_m$. Cho $\pi_m \colon T^m(L) \to T^m(L)$ là trung bình theo tất cả $m!$ hoán vị của các nhân tử. Nó tồn tại trong đặc số $0$. Các giá trị của nó đối xứng, và nó giữ cố định các phần tử đối xứng.

1. Lũy thừa $x^m$ là đối xứng. Ngược lại, $\Sigma$ sinh bởi các phần tử $\pi_m(x_1 \cdots x_m)$. Ta khẳng định rằng
$$ m!\, \pi_m(x_1 \cdots x_m) = \sum_{A \subseteq \{1, \dots, m\}} (-1)^{m - \lvert A \rvert} \Bigl(\sum_{i \in A} x_i\Bigr)^m . $$
Khai triển vế phải thành các từ $x_{i_1} \cdots x_{i_m}$, và cho $B = \{i_1, \dots, i_m\}$. Từ này xuất hiện một lần với mỗi $A \supseteq B$, nên hệ số của nó là $\sum_{A \supseteq B} (-1)^{m - \lvert A \rvert}$. Nó bằng $(1 - 1)^{m - \lvert B \rvert}$. Nó là $0$ trừ khi $B$ là toàn bộ tập hợp, và khi đó nó là $1$. Vậy chỉ còn lại đúng $m!$ từ có mọi chỉ số khác nhau. Đây là vế trái.
2. Ta dùng quy nạp theo bậc. Với bậc $0$ mọi phần tử là vô hướng, và chúng nằm trong $\Sigma$. Cho $t = x_1 \cdots x_m$. Nếu $t'$ có được từ $t$ bằng cách đổi chỗ hai phần tử kề nhau $x, y$, thì $t - t' = u(xy - yx)v \equiv u[x, y]v$ theo môđun $J$. Đây là một phần tử của $T^{m-1}(L)$. Mọi hoán vị là một tích của các phép đổi chỗ như vậy. Vậy $t - \pi_m(t)$ đồng dư theo môđun $J$ với một phần tử của $T^{m-1}(L)$. Theo quy nạp phần tử này đồng dư với một phần tử của $\Sigma$, và $\pi_m(t) \in \Sigma$.
3. Cho $t$ và $t'$ trong $\Sigma$ đồng dư theo môđun $J$, và giả sử $s = t - t' \neq 0$. Viết $s = s_0 + \dots + s_m$ với các $s_i \in T^i(L)$ đối xứng và $s_m \neq 0$. Ảnh của $s$ trong $U(L)$ là $0$, nên ảnh của $s_m$ trong $\operatorname{gr}_m U(L)$ là $0$. Ảnh này là $\varphi(\bar s_m)$, trong đó $\bar s_m$ là lớp của $s_m$ trong $S^m(L)$. Theo @thm:pbw-theorem $\varphi$ là đơn ánh, nên $\bar s_m = 0$. Vậy $s_m$ là một tổ hợp của các phần tử $u(xy - yx)v$. Phép lấy trung bình $\pi_m$ đưa mỗi phần tử ấy đến $0$. Vậy $s_m = \pi_m(s_m) = 0$, mâu thuẫn.

Với $t = ef$ ta có $ef - fe \equiv h$, nên
$$ ef = \tfrac12(ef + fe) + \tfrac12(ef - fe) \equiv \tfrac12(ef + fe) + \tfrac12h . $$
:::

::: solution exr:pbw-witt-construction
Ta bỏ dấu $\otimes$, và “từ” có nghĩa là một tích của các phần tử cơ sở của $L$.

1. Quy tắc tuyến tính theo $u$, $x$, $y$, $v$, và nó nói rằng $\sigma$ đưa $u(xy - yx - [x, y])v$ đến $0$. Vậy $\sigma(J) = 0$, và $\sigma$ cho một ánh xạ tuyến tính $U(L) \to A$. Nó đưa các đơn thức có thứ tự đến các phần tử cơ sở khác nhau của $A$. Vậy các đơn thức có thứ tự độc lập tuyến tính. Chúng sinh ra không gian theo @prop:pbw-surjection, và phần còn lại của chứng minh của @thm:pbw-theorem không thay đổi.
2. Trên $T^0(L)$ và $T^1(L)$ mọi từ đều tăng, nên $\sigma$ đã được cho, và không có điều kiện nào. Cho $m \ge 2$, và cho $\sigma$ đã được định nghĩa trên các bậc nhỏ hơn $m$ với quy tắc ấy.

*Độ lệch.* Với một từ $w = u\,ab\,v$ có độ dài $m$ và $a$ ở vị trí $i$, cho $s_iw = u\,ba\,v$. Đặt $\delta_i(w) = \sigma(u[a, b]v)$, và số hạng này đã biết. Ta cần $\sigma(w) = \sigma(s_iw) + \delta_i(w)$. Với một đường đi gồm các phép đổi chỗ bắt đầu ở $w$, độ lệch của đường đi là tổng các $\delta_i$ của các bước của nó. Ta muốn định nghĩa $\sigma(w)$ như sau. Lấy một đường đi từ $w$ đến từ tăng $w_0$ có cùng các chữ cái. Cho $\sigma(w)$ là dãy của $w_0$ cộng với độ lệch của đường đi. Ta phải chứng tỏ rằng độ lệch không phụ thuộc vào đường đi.

*Các đường đi có cùng hoán vị.* Hai tích của các $s_i$ cho cùng một hoán vị thì biến đổi được thành nhau bằng ba hệ thức. Vậy chỉ cần so sánh hai vế của mỗi hệ thức, từ một điểm đầu $w$ bất kỳ.

Với $s_i^2 = 1$: $\delta_i(w) + \delta_i(s_iw) = \sigma(u[a, b]v) + \sigma(u[b, a]v) = 0$.

Với $s_is_j = s_js_i$ cho $w = u\,ab\,v\,cd\,v'$, với $a$ ở vị trí $i$ và $c$ ở vị trí $j$. Theo quy tắc ở bậc $m - 1$
$$ \delta_i(w) - \delta_i(s_jw) = \sigma(u[a, b]v\,cd\,v') - \sigma(u[a, b]v\,dc\,v') = \sigma(u[a, b]v[c, d]v') . $$
Tương tự $\delta_j(w) - \delta_j(s_iw)$ có giá trị này. Vậy $\delta_i(w) + \delta_j(s_iw) = \delta_j(w) + \delta_i(s_jw)$, và hai đường đi có cùng độ lệch.

Với hệ thức cuối cùng cho $w = u\,abc\,v$. Ta chỉ viết phần ở giữa. Đường đi $abc \to bac \to bca \to cba$ có độ lệch ứng với $[a, b]c + b[a, c] + [b, c]a$. Đường đi $abc \to acb \to cab \to cba$ có độ lệch ứng với $a[b, c] + [a, c]b + c[a, b]$. Theo quy tắc ở bậc $m - 1$ hiệu là $\sigma$ của
$$ u\bigl([[a, b], c] + [b, [a, c]] + [[b, c], a]\bigr)v . $$
Vì $[b, [a, c]] = [[c, a], b]$, tổng trong ngoặc bằng $0$ theo đồng nhất thức Jacobi.

*Các đường đi có hoán vị khác nhau.* Hai đường đi từ $w$ đến $w_0$ khác nhau một hoán vị của các vị trí giữ cố định $w_0$. Trong $w_0$ các chữ cái bằng nhau đứng cạnh nhau. Vậy hoán vị này là một tích của các phép đổi chỗ hai chữ cái kề nhau và bằng nhau. Một phép đổi chỗ như vậy tại $w_0$ có độ lệch $\sigma(u[x, x]v) = 0$. Vậy mọi đường đi từ $w$ đến $w_0$ có cùng độ lệch, và $\sigma(w)$ được xác định tốt.

*Quy tắc.* Với $w = w_0$ lấy đường đi rỗng. Vậy một từ tăng đi đến dãy của nó. Một đường đi từ $s_iw$ đến $w_0$, với bước từ $w$ đến $s_iw$ ở phía trước, là một đường đi từ $w$. Vậy $\sigma(w) = \sigma(s_iw) + \delta_i(w)$. Đây là quy tắc cho các từ, và nó mở rộng ra mọi $u, x, y, v$ bằng tính tuyến tính.
:::
