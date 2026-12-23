---
title: "Lời giải"
source: content/A10-homological-algebra/07-lie-hochschild/solutions.md
source_hash: "4696c8de"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lieh-opening
1. Hệ số của $t$ trong $(a \ast b) \ast c$ là $m_1(a, b)c + m_1(ab, c)$. Trong $a \ast (b \ast c)$, nó là $a\,m_1(b, c) + m_1(a, bc)$. Hiệu là @eq:lieh-opening-cocycle.
2. Với $t < 0$. Khi đó $x^2 - t$ không có nghiệm thực. Với $t > 0$, đại số là $\mathbb{R} \times \mathbb{R}$, và với $t = 0$, nó có $x^2 = 0$.
3. Một ánh xạ song tuyến tính là $m_1(a, b) = abm$ với $m = m_1(1, 1)$. Lấy $\varphi(a) = am$. Khi đó @eq:lieh-opening-coboundary là $abm - abm + abm = abm$.
:::

::: answer chk:lieh-lie
1. Tổng có mười hai tích của $a, b, c$ theo một thứ tự nào đó, có dấu ngoặc. Mỗi thứ tự trong sáu thứ tự xuất hiện hai lần, với dấu ngược nhau.
2. Từ $yx = xy - y = (x - 1)y$, ta có $yx^2 = (x - 1)^2y = x^2y - 2xy + y$.
3. Cho $xm = \lambda(x)m$. Theo @eq:lieh-module, $\lambda([x, y]) = \lambda(x)\lambda(y) - \lambda(y)\lambda(x) = 0$, và mỗi $\lambda$ như vậy cho một môđun. Với $\mathfrak{b}$, điều này là $\lambda(y) = 0$ với $\lambda(x)$ bất kỳ, tức các môđun $k_\lambda$. Với $\mathfrak{sl}_2$, các móc sinh ra cả không gian nếu $2 \neq 0$, nên $\lambda = 0$.
:::

::: answer chk:lieh-complex
1. $d(1 \otimes x \wedge y) = x \otimes y - y \otimes x - 1 \otimes [x, y]$. Ánh xạ $d$ tiếp theo cho $xy - yx - [x, y] = 0$ trong $U$.
2. Theo @eq:lieh-low, $(df)(e, f', h) = -f(h, h) + f([e, h], f') - f([f', h], e)$, trong đó $f'$ là phần tử cơ sở của $\mathfrak{sl}_2$. Đây là $0 - 2f(e, f') - 2f(f', e) = 0$.
3. Nó là $1$. Mọi vi phân là $0$, và $C^n$ có số chiều $1$.
:::

::: answer chk:lieh-low
1. Lấy $x \mapsto x$, $y \mapsto 0$, $z \mapsto z$. Các phép suy dẫn trong có giá trị trong $kz$, nên phép suy dẫn này không là phép suy dẫn trong.
2. Có, với tác động tầm thường, vì $H^2(\mathfrak{b}, k) = 0$ theo @ex:lieh-affine.
3. Một lát cắt $s$ trên một phần tử cơ sở $x$ là một đồng cấu, vì $[s(x), s(x)] = 0$. Một phép suy dẫn được cho bởi một $f(x) \in M$ bất kỳ. Vậy $H^1(\mathfrak{g}, M) = M/xM$.
:::

::: answer chk:lieh-whitehead
1. Ở đây $e = E_{12}$, $f = E_{21}$ và $h = E_{11} - E_{22}$. Vậy $ef + fe = 1$ và $h^2 = 1$, và $c = \tfrac32 = \tfrac12 \cdot 1 \cdot 3$.
2. Theo @cor:lieh-reducible, $M$ là một tổng các môđun đơn. Tổng của các môđun tầm thường là $M^{\mathfrak{sl}_2}$, và các môđun khác không có đối đồng điều.
3. Nó dùng rằng $\lambda, \lambda + 2, \lambda + 4, \dots$ khác nhau, rằng $m + 1 \neq 0$, và rằng $m(m + 2) \neq 0$ với $m \geq 1$.
:::

::: answer chk:lieh-hochschild
1. $(b^2m)(a, a') = a(a'm - ma') - (aa'm - maa') + (am - ma)a' = 0$.
2. Bậc $0$ gồm các $f$ với $af = fa$ với mọi $a$. Đó là các đồng cấu của các $A$-môđun.
3. Với $e = (1, 0)$, ta có $D(e) = 2eD(e)$. Trong mỗi nhân tử, đây là $d = 2d$ hoặc $d = 0$. Vậy $D(e) = 0$, và $D(1) = 0$. Do đó $HH^1(k \times k) = 0$.
:::

::: answer chk:lieh-deformation
1. Tích là $(m, a)(n, b) = (mb + an, ab)$. Nó có tính kết hợp vì $M$ là một song môđun, và $(0, 1)$ là phần tử đơn vị.
2. Tích $a \ast b = ab + tm_1(a, b)$ có tính kết hợp mà không cần số hạng nào khác. Vậy nó là một biến dạng hình thức với $m_i = 0$ với $i \geq 2$.
3. $HH^2(k) = 0$, nên mọi biến dạng tương đương với tích của $k[t]/(t^2)$.
:::

::: answer chk:lieh-forms
1. Các hoán tử sinh ra $kE_{12}$. Vậy $\dim HH_0 = 2$.
2. Dạng $a_0\,da_1$ đi đến lớp của $a_0 \otimes a_1$.
3. Ở đây $x^2 - 1 = (x - 1)^2$. Vậy đại số đẳng cấu với $k[x]/(x^2)$, và mọi số chiều là $2$.
:::

::: answer chk:lieh-semisimple
1. $\mathfrak{r}$ là tập các ma trận vô hướng, và $\mathfrak{s} = \mathfrak{sl}_n$.
2. Không. Với $v \in \mathfrak{r}$, các phần tử $a + [a, v]$ với $a \in \mathfrak{s}$ lập thành một đại số con khác có cùng tính chất.
:::

## Lời giải

::: solution exr:lieh-abelian
Cả hai tổng trong @eq:lieh-ce là $0$. Vậy $H^q(\mathfrak{g}, k) = C^q(\mathfrak{g}, k)$ có số chiều $\binom{n}{q}$.
:::

::: solution exr:lieh-d-squared
Đặt $f = dm$, nên $f(x) = xm$. Khi đó $(df)(x, y) = x(ym) - y(xm) - [x, y]m = 0$ theo @eq:lieh-module. Số hạng thứ ba của $df$ có móc. Không có nó, tổng là $0$ chỉ khi các tác động của $x$ và $y$ giao hoán.
:::

::: solution exr:lieh-center
Cho $m$ giao hoán với mọi ma trận. Từ $E_{ij}m = mE_{ij}$, ta có $m_{jl} = 0$ với $l \neq j$ và $m_{jj} = m_{ii}$. Vậy $m$ là một ma trận vô hướng, và $HH^0(M_n(k)) = k$.
:::

::: solution exr:lieh-kxk
Ta có $e' \ast e' = e + t(\alpha + \beta e) + 2te(\gamma + \delta e) = e + t(\alpha + (\beta + 2\gamma + 2\delta)e)$. Đây là $e'$ khi $\gamma = \alpha$ và $\delta = -\beta - 2\alpha$. Ánh xạ với $1 \mapsto 1$ và $e \mapsto e'$ là một phép tương đương từ tích với $m_1 = 0$ đến $\ast$.
:::

::: solution exr:lieh-commutator
Với mọi ma trận, các móc có vết $0$. Hơn nữa, $E_{ij} = [E_{ii}, E_{ij}]$ với $i \neq j$ và $E_{ii} - E_{jj} = [E_{ij}, E_{ji}]$. Vậy các móc sinh ra không gian các ma trận có vết $0$, và $\dim H^1 = 1$. Trong đại số thứ hai, $[E_{ij}, E_{jl}] = E_{il}$ với $l - i \geq 2$, và mỗi $E_{il}$ như vậy là một móc. Vậy $\dim H^1 = n - 1$, số các $E_{i,i+1}$.
:::

::: solution exr:lieh-inner
Cho $a = E_{rs}$. Vì $aD(E_{i1}) = D(aE_{i1}) - D(a)E_{i1}$, ta có
$$ ab = \sum_i D(E_{rs}E_{i1})E_{1i} - D(a)\sum_i E_{i1}E_{1i} = D(E_{r1})E_{1s} - D(a) . $$
Ngoài ra, $ba = \sum_i D(E_{i1})E_{1i}E_{rs} = D(E_{r1})E_{1s}$. Vậy $ba - ab = D(a)$. Các phép suy dẫn là $M_n(k)$ modulo tâm, có số chiều $n^2 - 1$.
:::

::: solution exr:lieh-euler
Tổng đan dấu của các số chiều của đối đồng điều của một phức có số chiều hữu hạn bằng tổng đan dấu của các số hạng của nó. Vậy nó là $\dim M \cdot \sum_q (-1)^q\binom{n}{q} = \dim M \cdot (1 - 1)^n = 0$ với $n \geq 1$.
:::

::: solution exr:lieh-affine
Cho $w$ là một cơ sở của $k_1$. Lấy đối chu trình với $f(x, y) = w$. Khi đó $[x, w] = w$, $[y, w] = 0$ và $[x, y] = y + w$. Một phép chẻ có $s(x) = x + \beta w$ và $s(y) = y + \alpha w$. Nhưng $[s(x), s(y)] = y + w + \alpha w$ không là $s(y)$. Vậy không có phép chẻ nào.
:::

::: solution exr:lieh-trace
Như trong @exr:lieh-commutator, không gian $[A, A]$ là hạt nhân của vết. Vết là toàn ánh lên $k$, nên $HH_0(M_n(k)) \cong k$. Với $k[G]$, các phần tử $gh - hg$ sinh ra $[A, A]$. Với $u = gh$, đây là $u - g^{-1}ug$. Vậy $HH_0(k[G])$ có một phần tử cơ sở cho mỗi lớp liên hợp của $G$.
:::

::: solution exr:lieh-product
Cho $C = A \times B$. Khi đó $C^e$ là tích của các vành $A^e$, $B^e$, $A \otimes B^{\mathrm{op}}$ và $B \otimes A^{\mathrm{op}}$. Một môđun trên một tích các vành là một tích các môđun, và $\operatorname{Ext}$ được tính trong từng nhân tử. Môđun $C$ là $A$ trên nhân tử thứ nhất, $B$ trên nhân tử thứ hai, và $0$ trên hai nhân tử còn lại.
:::

::: solution exr:lieh-truncated
Ở đây $A^e = k[x, y]/(x^m, y^m)$ có số chiều $m^2$. Cho $v = \sum_{i=0}^{m-1} x^iy^{m-1-i}$, nên $(x - y)v = x^m - y^m = 0$. Thương $A^e/(x - y) = A$ có số chiều $m$, nên hạt nhân của $x - y$ có số chiều $m$. Nó chứa $(v)$. Vì $xv = yv$, iđêan $(v)$ là không gian sinh bởi các $y^jv$, và chúng độc lập với $j < m$, vì hệ số của $x^{m-1}$ trong $y^jv$ là $y^j$. Vậy hạt nhân của $x - y$ là $(v)$. Hạt nhân của $v$ có số chiều $m^2 - m$ và chứa $(x - y)$, vốn có cùng số chiều. Do đó $\cdots \xrightarrow{v} A^e \xrightarrow{x - y} A^e \to A$ là một giải thức. Trên $A$, phần tử $x - y$ tác động như $0$, và $v$ như $mx^{m-1}$.

Nếu $m \neq 0$ trong $k$, thì $mx^{m-1}$ có hạt nhân $(x)$ với số chiều $m - 1$ và ảnh có số chiều $1$. Vậy các số chiều là $m, m - 1, m - 1, \dots$. Nếu $m = 0$ trong $k$, mọi số chiều là $m$. Vậy mọi số chiều bằng nhau đúng khi đặc số của $k$ chia hết $m$.
:::

::: solution exr:lieh-obstructed
Cho $D$ và $E$ là các phép suy dẫn của $S$, và $f(a, b) = D(a)E(b)$. Khi đó
$$ (bf)(a, b, c) = aD(b)E(c) - D(ab)E(c) + D(a)E(bc) - D(a)E(b)c = 0 . $$
Ánh xạ $m_1$ là tổng của hai ánh xạ như vậy, vì $y\,\partial/\partial y$ là một phép suy dẫn. Đặt $\{a, b\} = m_1(a, b) - m_1(b, a)$. Khi đó $\{x, y\} = 1$, $\{y, z\} = y$ và $\{x, z\} = 0$.

Cho $\ast$ là một tích kết hợp modulo $t^3$ với $m_1$ này. Hoán tử $[a, b] = a \ast b - b \ast a$ thỏa đồng nhất thức Jacobi. Vì $[a, b] = t\{a, b\} + t^2(\cdots)$, hệ số của $t^2$ cho đồng nhất thức Jacobi với $\{\ ,\ \}$. Nhưng
$$ \{\{x, y\}, z\} + \{\{y, z\}, x\} + \{\{z, x\}, y\} = \{1, z\} + \{y, x\} + 0 = -1 . $$
Đây là một mâu thuẫn.
:::

::: solution exr:lieh-char-p
Trong đặc số $p$, ta có $e(v^p) = pu v^{p-1} = 0$, và cũng có $e(u^p) = 0$. Tương tự, $f$ và $h$ tác động như $0$ lên $u^p$ và $v^p$. Vậy $W$ là tầm thường. Giả sử $V = W \oplus W'$ với một môđun con $W'$. Viết $u^{p-1}v = w + w'$. Khi đó $ew' = e(u^{p-1}v) - ew = u^p$. Vậy $u^p \in W' \cap W = 0$, một mâu thuẫn. Theo chứng minh của @cor:lieh-reducible, $H^1(\mathfrak{sl}_2, \operatorname{Hom}_k(V/W, W)) \neq 0$.
:::

::: solution exr:lieh-morita
Cho $B = M_r(A)$. Với một $A$-song môđun $M$, ta cho tương ứng $B$-song môđun $M_r(M)$ các ma trận có phần tử trong $M$. Với một $B$-song môđun $N$, ta cho tương ứng $A$-song môđun $E_{11}NE_{11}$. Vì $\sum_i E_{i1}E_{1i} = 1$, một phần tử của $N$ được cho bởi các thành phần $E_{1i}nE_{j1} \in E_{11}NE_{11}$ của nó. Vậy hai hàm tử là các tương đương ngược nhau. Chúng là khớp, chúng giữ các môđun xạ ảnh, và $A$ đi đến $B$. Vậy $\operatorname{Ext}^n_{A^e}(A, A) \cong \operatorname{Ext}^n_{B^e}(B, B)$.
:::

::: solution exr:lieh-poisson
Một ánh xạ $\{a, b\}$ là phép suy dẫn theo từng biến là $\sum_{i,j} \{x_i, x_j\}\,\partial_ia\,\partial_jb$. Đây là một tổng các ánh xạ $D(a)E(b)$, nên nó là một đối chu trình theo lời giải của @exr:lieh-obstructed. Nếu mọi $c_{ij} = \{x_i, x_j\}$ là hằng, cho $\mu$ là phép nhân của $S$, và $P = \sum c_{ij}\,\partial_i \otimes \partial_j$ trên $S \otimes S$. Đặt $a \ast b = \mu\exp(\tfrac{t}{2}P)(a \otimes b)$. Các toán tử $\partial_i$ giao hoán và là các phép suy dẫn, nên cả $(a \ast b) \ast c$ và $a \ast (b \ast c)$ là tích của ba nhân tử của $\exp(\tfrac{t}{2}(P_{12} + P_{13} + P_{23}))(a \otimes b \otimes c)$, trong đó $P_{rs}$ tác động lên các nhân tử $r$ và $s$. Với một móc tổng quát, định lý nói rằng có thể chọn $m_2, m_3, \dots$ sao cho mọi lớp cản trở là $0$. Theo lời giải của @exr:lieh-obstructed, đồng nhất thức Jacobi là cần cho bước đầu tiên.
:::

::: solution exr:lieh-happel
Các hệ thức đưa mỗi từ về một bội của $1$, $x$, $y$ hoặc $yx$. Chúng độc lập, như ta thấy từ các ma trận của các phép nhân trái trên một không gian với cơ sở này. Cho $J$ là iđêan $(x, y)$. Nó là lũy linh, và $A/J = k$. Giả sử $k$ có một giải thức xạ ảnh hữu hạn. Các môđun xạ ảnh có số chiều hữu hạn trên $A$ là tự do, và ta có thể lấy giải thức tối tiểu, với $d(P_n) \subseteq JP_{n-1}$. Cho $P_n \neq 0$ là số hạng cuối cùng. Vì $k$ không là xạ ảnh, $n \geq 1$. Với $s = yx$, ta có $sJ = 0$, nên $d(se) = sd(e) = 0$ với một phần tử cơ sở $e$ của $P_n$. Điều này mâu thuẫn với tính đơn ánh của $d$. Vậy chiều toàn cục là vô hạn.

Các phần tử $1$ và $yx$ nằm trong tâm. Với $m = \alpha x + \beta y$, ta có $my - ym = -\alpha(q + 1)yx$ và $xm - mx = -\beta(q + 1)yx$. Vì $q \neq -1$, đây là $0$ chỉ với $\alpha = \beta = 0$. Vậy $\dim HH^0(A) = 2$.

Ví dụ của bài báo là chính đại số $A$ này. Các tác giả chứng minh rằng $HH^n(A)$ có số chiều $2$, $2$ và $1$ với $n = 0, 1, 2$, và rằng nó là $0$ với $n \geq 3$. Vậy đối đồng điều dừng lại, nhưng $A$ có chiều toàn cục vô hạn.
:::

::: solution exr:lieh-nilpotent
Các số chiều với $q = 0, \dots, 4$ là như nhau trên cả bốn trường.

| Đại số | $\dim H^q(\mathfrak{g}, k)$ |
| --- | --- |
| abel | 1, 4, 6, 4, 1 |
| $\mathfrak{h} \oplus k$ | 1, 3, 4, 3, 1 |
| $[x, y] = z$, $[x, z] = w$ | 1, 2, 2, 2, 1 |

Các số với $q$ và $4 - q$ bằng nhau. Tổng có dấu là $0$, như trong @exr:lieh-euler.
:::

::: solution exr:lieh-lean
Một phần tử của môđun con `maxTrivSubmodule` là một phần tử bất biến. Với $x \in \mathfrak{g}$, ta có $x f(m) = f(xm) = f(0) = 0$, và chứng minh nói điều này trong ba bước.

```lean
import Mathlib

variable {R L M N : Type*} [CommRing R] [LieRing L] [LieAlgebra R L]
  [AddCommGroup M] [Module R M] [LieRingModule L M] [LieModule R L M]
  [AddCommGroup N] [Module R N] [LieRingModule L N] [LieModule R L N]

theorem map_invariants (f : M →ₗ⁅R,L⁆ N) {m : M}
    (hm : m ∈ LieModule.maxTrivSubmodule R L M) :
    f m ∈ LieModule.maxTrivSubmodule R L N := by
  rw [LieModule.mem_maxTrivSubmodule] at hm ⊢
  intro x
  rw [← LieModuleHom.map_lie, hm x, map_zero]
```
:::
