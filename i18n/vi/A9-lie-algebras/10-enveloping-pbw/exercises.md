---
title: "Bài tập"
source: content/A9-lie-algebras/10-enveloping-pbw/exercises.md
source_hash: "ccd68f00"
translator: agent
reviewed_by: ""
---

::: exercise exr:pbw-ef2 {level=1}
Dùng cơ sở PBW của $U(\mathfrak{sl}_2)$ cho thứ tự kia, $e < h < f$. Viết $f^2e$ trong cơ sở đó. Kiểm tra kết quả của bạn với @eq:pbw-eff.
:::

::: exercise exr:pbw-dims {level=1}
Chứng tỏ rằng $\dim U_p(\mathfrak{sl}_2)$ là $1, 4, 10, 20, 35, 56$ với $p = 0, \dots, 5$. Trong $56$ đơn thức có bao nhiêu đơn thức không chứa $h$?
:::

::: exercise exr:pbw-abelian {level=1}
Cho $L$ là abel. Chứng tỏ từ các định nghĩa rằng $U(L) = S(L)$. Ngược lại, chứng tỏ rằng $L$ là abel nếu $U(L)$ giao hoán.
:::

::: exercise exr:pbw-affine {level=2}
Cho $k$ có đặc số $0$, và cho $L$ có cơ sở $x, y$ với $[x, y] = y$. Chứng tỏ rằng tâm của $U(L)$ là $k$.
:::

::: exercise exr:pbw-weyl-quotient {level=2}
Cho $H$ là đại số Heisenberg với cơ sở $p, q, z$, $[p, q] = z$ và $z$ nằm trong tâm. Trong đặc số $0$ chứng tỏ rằng $U(H)/(z - 1) \cong A_1(k)$, với $p \mapsto \partial$ và $q \mapsto x$. Suy ra rằng $z$ tác động lên mọi môđun hữu hạn chiều của $H$ bằng một ánh xạ lũy linh, với $k = \mathbb{C}$.
:::

::: exercise exr:pbw-modules {level=2}
1. Chứng minh @prop:pbw-modules mà không dùng tính chất phổ dụng: cho $T(L)$ tác động lên $V$, và chứng tỏ rằng $J$ tác động bằng $0$.
2. Cho $V$ là một $L$-môđun và $v \in V$. Chứng tỏ rằng môđun con nhỏ nhất chứa $v$ là $U(L)v$, và rằng nó đẳng cấu với $U(L)/I$ với một iđêan trái $I$. Với $L = \mathfrak{sl}_2(\mathbb{C})$, tìm các phần tử sinh của $I$ cho [[primitive-vector|vectơ nguyên thủy]] $v_0$ của $V(1)$.
:::

::: exercise exr:pbw-surjection {level=2}
Cho một đại số $A$ sinh bởi một không gian con $V$ với $vw - wv \in k + V$ với mọi $v, w \in V$. Lọc $A$ theo độ dài của các tích các phần tử của $V$. Chứng tỏ rằng $\operatorname{gr} A$ là một thương của $S(V)$. Tìm $\operatorname{gr} A$ cho $A = M_2(k)$ với $V = \mathfrak{sl}_2(k)$, trong đặc số khác $2$.
:::

::: exercise exr:pbw-efk {level=2}
Chứng minh $[e, f^k] = kf^{k-1}(h - k + 1)$ trong $U(\mathfrak{sl}_2)$ mà không dùng quy nạp: trước hết chứng tỏ rằng $g(h)f = fg(h - 2)$ với mỗi đa thức $g$, rồi dùng $[e, f^k] = \sum_{i=0}^{k-1} f^i[e, f]f^{k-1-i}$.
:::

::: exercise exr:pbw-e2f {level=2}
1. Chứng tỏ rằng $U(\mathfrak{sl}_2)$ có một phản tự đẳng cấu $\tau$ với $\tau(e) = f$, $\tau(f) = e$ và $\tau(h) = h$.
2. Suy ra một quy tắc cho $e^kf - fe^k$ từ @exr:pbw-efk, và so sánh với @eq:pbw-eef.
:::

::: exercise exr:pbw-products {level=2}
Cho $\Delta \colon U(L) \to U(L) \otimes U(L)$ là đồng cấu với $\Delta(x) = x \otimes 1 + 1 \otimes x$ với $x \in L$.

1. Chứng minh rằng $\Delta$ tồn tại, và rằng $u \in U(L)$ tác động lên $V \otimes W$ bằng $\Delta(u)$.
2. Tìm $\Delta(x^m)$. Trong đặc số $0$ cho $x_1, \dots, x_n$ là một cơ sở của $L$, và đặt $\Delta'(u) = \Delta(u) - u \otimes 1 - 1 \otimes u$. Chứng tỏ rằng $\Delta'(u) = 0$ khi và chỉ khi $u \in L$.
:::

::: exercise exr:pbw-compute-sl3 {level=2 compute=true}
Dùng các hàm Go `Count` và `Rewrite`. Tìm số các đơn thức có thứ tự của $U(\mathfrak{sl}_3)$ có bậc không quá $m = 0, \dots, 4$, và so sánh với $\binom{m+8}{8}$. Sau đó kiểm tra rằng hai cách viết lại $x_ix_jx_l$, bắt đầu với cặp bên trái hoặc bắt đầu với cặp bên phải, cho cùng kết quả với mọi bộ trong $8^3$ bộ ba phần tử cơ sở.
:::

::: exercise exr:pbw-lean {level=2 lean=true}
Trong Mathlib, móc của một vành kết hợp dùng được nhờ dòng `attribute [local instance]` dưới đây. Chứng minh @eq:pbw-iota bằng `LieHom.map_lie` và `Ring.lie_def`.

```lean
import Mathlib

attribute [local instance 100] LieRing.ofAssociativeRing

example (K L : Type*) [Field K] [LieRing L] [LieAlgebra K L] (x y : L) :
    UniversalEnvelopingAlgebra.ι K ⁅x, y⁆ =
      UniversalEnvelopingAlgebra.ι K x * UniversalEnvelopingAlgebra.ι K y -
        UniversalEnvelopingAlgebra.ι K y * UniversalEnvelopingAlgebra.ι K x := by
  sorry
```
:::

::: exercise exr:pbw-module-on-s {level=3}
1. Với $\mathfrak{sl}_2$ và $f < h < e$, tính $e \cdot z_f$, $e \cdot z_f^2$ và $h \cdot z_f$ trong môđun của @lem:pbw-module-on-s.
2. Cho $L$ là một không gian vectơ với một móc song tuyến tính thay phiên. Giả sử một ánh xạ song tuyến tính $L \times S(L) \to S(L)$ thỏa mãn $x \cdot 1 = x$ và $x \cdot (y \cdot s) - y \cdot (x \cdot s) = [x, y] \cdot s$. Chứng tỏ rằng $L$ là một đại số Lie.
:::

::: exercise exr:pbw-center-sl2 {level=3}
Đây là một chứng minh thứ hai của @prop:pbw-center-sl2, trên một trường bất kỳ có đặc số $0$. Với $x \in \mathfrak{sl}_2$ cho $D_x$ là phép suy dẫn của $S = k[f, h, e]$ với $D_x(y) = [x, y]$ với $y \in \mathfrak{sl}_2$.

1. Chứng tỏ rằng hạng tử cao nhất của một phần tử thuộc tâm của $U(\mathfrak{sl}_2)$ bị $D_e$ và $D_h$ triệt tiêu.
2. Chứng tỏ rằng một đa thức bị $D_e$ và $D_h$ triệt tiêu là một đa thức theo $w = 2fe + \tfrac12h^2$.
3. Suy ra rằng tâm là $k[c]$.
:::

::: exercise exr:pbw-witt {level=3}
Cho $X$ có $n$ phần tử.

1. Một từ được gọi là nguyên thủy nếu nó không phải là một lũy thừa $v^r$ của một từ ngắn hơn, $r \ge 2$. Chứng tỏ rằng $m\ell_m$ là số các từ nguyên thủy có độ dài $m$. Vậy $\ell_m$ đếm chúng sai khác một phép dịch vòng.
2. Liệt kê các lớp như vậy với $n = 2$ và $m \le 4$, và kiểm tra $2, 1, 2, 3$. Suy ra rằng $\ell_m > 0$ với $n \ge 2$, và rằng $n^q \equiv n$ theo môđun $q$ với một số nguyên tố $q$.
:::

::: exercise exr:pbw-no-zero-divisors {level=3}
Cho $L \neq 0$.

1. Chứng tỏ rằng các phần tử duy nhất của $U(L)$ có nghịch đảo hai phía là các vô hướng khác không.
2. Chứng tỏ theo một cách thứ hai rằng $U(L)$ không có ước của không khi $\dim L = n$ hữu hạn: sắp thứ tự các vectơ số mũ $(a_1, \dots, a_n)$ của cơ sở PBW trước hết theo tổng rồi theo thứ tự từ điển, và nhân các số hạng lớn nhất.
:::

::: exercise exr:pbw-poincare {level=4 source=poincare1900a}
Cho $k$ có đặc số $0$. Một phần tử của $T^m(L)$ là đối xứng nếu mọi hoán vị của các nhân tử giữ cố định nó. Cho $\Sigma \subseteq T(L)$ là không gian sinh bởi các phần tử đối xứng ở mọi bậc.

1. Chứng tỏ rằng $\Sigma$ sinh bởi các lũy thừa $x^m$ với $x \in L$.
2. Chứng tỏ rằng mọi $t \in T(L)$ đồng dư theo môđun $J$ với một phần tử của $\Sigma$. Không dùng định lý nào của chương này.
3. Dùng định lý PBW, chứng tỏ rằng phần tử này là duy nhất. Tìm nó cho $t = ef$ trong $T(\mathfrak{sl}_2)$.
:::

::: exercise exr:pbw-witt-construction {level=4 source=witt1937a}
Cho $L$ có một cơ sở với tập chỉ số có thứ tự toàn phần, và cho $A$ là không gian vectơ có một cơ sở gồm các dãy chỉ số $i_1 \le i_2 \le \dots \le i_p$, $p \ge 0$. Ta gọi chúng là các dãy tăng. Bài tập này cho một chứng minh thứ hai của định lý PBW: có một ánh xạ tuyến tính $\sigma \colon T(L) \to A$ đưa mỗi từ tăng đến dãy của nó và thỏa mãn
$$ \sigma(u \otimes x \otimes y \otimes v) - \sigma(u \otimes y \otimes x \otimes v) = \sigma(u \otimes [x, y] \otimes v) . $$

1. Chứng tỏ rằng một ánh xạ $\sigma$ như vậy kéo theo định lý.
2. Dựng $\sigma$ bằng quy nạp theo bậc. Dùng sự kiện rằng $S_m$ sinh bởi các chuyển vị $s_i = (i\ i{+}1)$ với các hệ thức $s_i^2 = 1$, $s_is_j = s_js_i$ với $|i - j| \ge 2$, và $s_is_{i+1}s_i = s_{i+1}s_is_{i+1}$.
:::
