---
title: "Ánh xạ đối ngẫu chuẩn tắc"
source: content/C17-convex-analysis/03-subdifferentials/08-cvsd-duality-mapping.md
source_hash: "97228bad"
translator: agent
reviewed_by: ""
---

Trên một không gian Hilbert, hàm $\frac12 \lVert x \rVert^2$ có gradient $x$, được coi là một phiếm hàm theo [[riesz-frechet-theorem|định lý Riesz-Fréchet]]. Trên $\ell^p$ với $p \ne 2$ không có sự đồng nhất nào như vậy, và dưới vi phân của $\frac12 \lVert \cdot \rVert^2$ thay cho nó. Đó là một ánh xạ từ $X$ vào các tập con của $X^*$, và nó phản ánh tính trơn của chuẩn.

## Định nghĩa

::: proposition prop:cvsd-duality-mapping (Ánh xạ đối ngẫu chuẩn tắc) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian định chuẩn"}
Cho $X$ là một không gian định chuẩn, và cho $J(x) = \partial \bigl( \frac12 \lVert \cdot \rVert^2 \bigr)(x)$. Khi đó với mỗi $x \in X$
$$ J(x) = \{ y \in X^* : \lVert y \rVert = \lVert x \rVert , \ \langle x, y \rangle = \lVert x \rVert^2 \} , $$ {#eq:cvsd-duality}
và $J(x)$ không rỗng.
:::

Ánh xạ đa trị $J$ là **ánh xạ đối ngẫu chuẩn tắc** của $X$.

::: proof
Cho $F = \frac12 \lVert \cdot \rVert^2$. Nếu $y$ thuộc tập @eq:cvsd-duality, thì với mỗi $u$
$$ F(u) - F(x) - \langle u - x, y \rangle \ge \tfrac12 \lVert u \rVert^2 + \tfrac12 \lVert x \rVert^2 - \lVert u \rVert \lVert x \rVert = \tfrac12 (\lVert u \rVert - \lVert x \rVert)^2 \ge 0 . $$
Ngược lại, cho $y \in \partial F(x)$. Các điểm thử $u = s x$ cho $\frac12 (s^2 - 1) \lVert x \rVert^2 - (s - 1) \langle x, y \rangle \ge 0$ với mọi $s \in \mathbb{R}$. Vế trái bằng $0$ tại $s = 1$, nên đạo hàm của nó tại đó bằng $0$, và $\langle x, y \rangle = \lVert x \rVert^2$. Các điểm thử $u = x + t w$ với $t > 0$ cho
$$ \langle w, y \rangle \le \frac{(\lVert x \rVert + t \lVert w \rVert)^2 - \lVert x \rVert^2}{2t} = \lVert x \rVert \lVert w \rVert + \tfrac{t}{2} \lVert w \rVert^2 , $$
và $t \downarrow 0$ cho $\lVert y \rVert \le \lVert x \rVert$. Cùng với $\lVert x \rVert^2 = \langle x, y \rangle \le \lVert y \rVert \lVert x \rVert$, điều này cho $\lVert y \rVert = \lVert x \rVert$, kể cả khi $x = 0$. Với $x = 0$, tập là $\{ 0 \}$. Với $x \ne 0$, phần 2 của @thm:hahn-norming cho $f$ với $\lVert f \rVert = 1$ và $f(x) = \lVert x \rVert$, và $\lVert x \rVert f \in J(x)$.
:::

Theo @eq:cvsd-norm, $J(x) = \lVert x \rVert \, \partial \lVert \cdot \rVert (x)$ với $x \ne 0$. Vậy theo @cor:cvsd-gateaux, với $x \ne 0$, tập $J(x)$ có đúng một phần tử khi và chỉ khi chuẩn khả vi Gâteaux tại $x$.

## Tiêu chuẩn Šmulian

::: theorem thm:cvsd-smulian (Šmulian) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian định chuẩn"}
Cho $X$ là một không gian định chuẩn và $x \ne 0$. Chuẩn khả vi Fréchet tại $x$ khi và chỉ khi mỗi dãy $(y_n)$ trong $X^*$ với $\lVert y_n \rVert = 1$ và $\langle x, y_n \rangle \to \lVert x \rVert$ hội tụ theo chuẩn. Khi đó tất cả các dãy này có cùng giới hạn $D$, là đạo hàm Fréchet của chuẩn tại $x$.
:::

::: proof
"Chỉ khi". Cho $D$ là đạo hàm Fréchet. Theo @cor:cvsd-gateaux, $\partial \lVert \cdot \rVert (x) = \{ D \}$, nên $\lVert D \rVert = 1$ và $\langle x, D \rangle = \lVert x \rVert$. Cho $\eta > 0$, và chọn $\delta > 0$ với $\lVert x + h \rVert - \lVert x \rVert - \langle h, D \rangle \le \eta \lVert h \rVert$ với $\lVert h \rVert \le \delta$. Với $\lVert y \rVert = 1$ và $\lVert h \rVert = \delta$,
$$ \langle h, y - D \rangle = \langle x + h, y \rangle - \langle x, y \rangle - \langle h, D \rangle \le \lVert x \rVert + \eta \delta - \langle x, y \rangle . $$
Supremum theo $h$ cho $\lVert y - D \rVert \le \eta + (\lVert x \rVert - \langle x, y \rangle)/\delta$. Vậy $\limsup_n \lVert y_n - D \rVert \le \eta$ với mỗi $\eta$, và $y_n \to D$.

"Khi". Cho $D \in \partial \lVert \cdot \rVert (x)$, phần tử này tồn tại theo @ex:cvsd-norm. Nếu chuẩn không có đạo hàm Fréchet tại $x$, thì $D$ không phải là đạo hàm Fréchet, nên có một $\eta > 0$ và các $h_n \to 0$ với $h_n \ne 0$ sao cho
$$ \lVert x + h_n \rVert - \lVert x \rVert - \langle h_n, D \rangle \ge \eta \lVert h_n \rVert . $$
Với $n$ lớn, điểm $x + h_n$ khác $0$. Chọn $y_n \in \partial \lVert \cdot \rVert (x + h_n)$, như vậy $\lVert y_n \rVert = 1$ và $\langle x + h_n, y_n \rangle = \lVert x + h_n \rVert$. Khi đó $\lVert x \rVert \ge \langle x, y_n \rangle \ge \lVert x + h_n \rVert - \lVert h_n \rVert$, nên $\langle x, y_n \rangle \to \lVert x \rVert$. Ngoài ra
$$ \langle h_n, y_n - D \rangle = \lVert x + h_n \rVert - \langle x, y_n \rangle - \langle h_n, D \rangle \ge \lVert x + h_n \rVert - \lVert x \rVert - \langle h_n, D \rangle \ge \eta \lVert h_n \rVert , $$
nên $\lVert y_n - D \rVert \ge \eta$. Dãy $D, y_1, D, y_2, \dots$ thỏa mãn giả thiết, nên nó hội tụ, và giới hạn của nó là $D$. Điều này mâu thuẫn với $\lVert y_n - D \rVert \ge \eta$. Cách trộn hai dãy như trên cũng cho thấy mọi giới hạn bằng nhau.
:::

::: proposition prop:cvsd-strictly-convex-dual (Một không gian đối ngẫu lồi ngặt) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian định chuẩn"}
Cho $X$ là một không gian định chuẩn có không gian đối ngẫu $X^*$ là một [[strictly-convex-space|không gian lồi ngặt]]. Khi đó $J(x)$ có đúng một phần tử với mỗi $x$, và chuẩn khả vi Gâteaux tại mỗi $x \ne 0$.
:::

::: proof
Cho $x \ne 0$ và $y, y' \in J(x)$. Tập $J(x)$ lồi, nên $\frac12 (y + y') \in J(x)$. Cả ba phần tử đều có chuẩn $\lVert x \rVert$. Sau khi chia cho $\lVert x \rVert$, phần 1 của @def:bsp-uniformly-convex cho $y = y'$. Với $x = 0$, $J(0) = \{ 0 \}$. Khẳng định cuối cùng là nhận xét sau @prop:cvsd-duality-mapping.
:::

## Các không gian $L^p$

Cho $\mu$ là một độ đo, $1 < p < \infty$ và $q = p/(p - 1)$. Theo @thm:refl-lp-dual, ta đồng nhất $L^p(\mu)^*$ với $L^q(\mu)$. Với $u \ne 0$ trong $L^p(\mu)$, cho
$$ g = \lVert u \rVert_p^{2 - p} \, \lvert u \rvert^{p - 1} \operatorname{sign} u . $$
Khi đó $\int u g \, d\mu = \lVert u \rVert_p^{2 - p} \lVert u \rVert_p^p = \lVert u \rVert_p^2$, và vì $(p - 1) q = p$ và $(2 - p) q + p = q$,
$$ \lVert g \rVert_q^q = \lVert u \rVert_p^{(2 - p) q} \int \lvert u \rvert^p \, d\mu = \lVert u \rVert_p^q . $$
Vậy $g \in J(u)$. Theo @prop:bsp-clarkson, không gian $L^q(\mu)$ lồi đều, do đó lồi ngặt, và @prop:cvsd-strictly-convex-dual cho $J(u) = \{ g \}$. Hàm `DualityLp` tính $J$ trên $\ell^p$ trong hữu hạn chiều.

```go file=examples/C17/subdifferential/examples.go region=duality
norm := 0.0
for _, v := range x {
    norm += math.Pow(math.Abs(v), p)
}
norm = math.Pow(norm, 1/p)
j := make([]float64, len(x))
for i, v := range x {
    j[i] = math.Copysign(math.Pow(norm, 2-p)*math.Pow(math.Abs(v), p-1), v)
}
return j
```

Với $p = \frac32$ và $x = (1, 4)$, ta được $q = 3$, $\lVert x \rVert_{3/2} = (1 + 8)^{2/3} = 3^{4/3} = 4.326749$ và
$$ J(x) = 3^{2/3} (1, 2) = (2.080084, 4.160168) , \qquad \langle x, J(x) \rangle = 3^{8/3} = 18.720754 = \lVert x \rVert^2 . $$
@fig:cvsd-duality-mapping cho thấy hình cầu bán kính $\lVert x \rVert$ và đường thẳng $\langle u, J(x) \rangle = \lVert x \rVert^2$, chạm hình cầu tại $x$. Vectơ $J(x)$ vuông góc với đường thẳng này và không song song với $x$.

::: figure fig:cvsd-duality-mapping {fig=c17-cvsd-duality-mapping width=0.6}
Hình cầu $\lVert u \rVert_{3/2} \le \lVert x \rVert$ trong $\mathbb{R}^2$ với $x = (1, 4)$, đường thẳng tựa $\langle u, J(x) \rangle = \lVert x \rVert^2$ tại $x$, và hướng của $J(x) = 3^{2/3}(1, 2)$ tại $x$ (mũi tên). Hướng của $x$ (nét đứt) khác với hướng này.
:::

Trên $L^1[0, 1]$, ánh xạ $J$ có nhiều giá trị. Như trong @ex:cvsd-ell-one, với $u \ne 0$
$$ J(u) = \{ \lVert u \rVert_1 g : g \in L^\infty , \ g = \operatorname{sign} u \text{ khi } u \ne 0 , \ \lvert g \rvert \le 1 \text{ khi } u = 0 \} . $$
Với $u = \mathbf{1}_{[0, 1/2]}$, các giá trị của $g$ trên $(\frac12, 1]$ được chọn tự do trong $[-1, 1]$.

## Khi nào $J$ là toàn ánh

::: proposition prop:cvsd-onto (Toàn ánh khi và chỉ khi không gian phản xạ) {lean="none: chứng minh dùng định lý James, mà Mathlib không có"}
Cho $X$ là một không gian Banach. Mỗi $y \in X^*$ thuộc $J(x)$ với một $x \in X$ nào đó khi và chỉ khi $X$ phản xạ.
:::

::: proof
"Khi". Cho $y \ne 0$. Theo @prop:refl-attain, có một $x_0$ với $\lVert x_0 \rVert \le 1$ và $\langle x_0, y \rangle = \lVert y \rVert$, nên $\lVert x_0 \rVert = 1$. Khi đó $x = \lVert y \rVert x_0$ có $\lVert x \rVert = \lVert y \rVert$ và $\langle x, y \rangle = \lVert x \rVert^2$, nên $y \in J(x)$. Ngoài ra $0 \in J(0)$.

"Chỉ khi". Cho $y \ne 0$ thuộc $J(x)$. Khi đó $x \ne 0$ và $\langle x / \lVert x \rVert, y \rangle = \lVert y \rVert$, nên $y$ đạt chuẩn của nó trên $\overline{B}_X$. Điều này đúng với mỗi $y$, nên $X$ phản xạ theo @thm:csep-james. Chỉ chiều này dùng định lý James, mà Chương 1 phát biểu không kèm chứng minh [@james1964].
:::

Không gian $c_0$ cho một ví dụ mà điều này không đúng. Không gian đối ngẫu của nó là $\ell^1$, và $y = (2^{-n})$ có $\lVert y \rVert_1 = 1$. Với $x \in c_0$ có $\lVert x \rVert_\infty \le 1$, có một $\lvert x_n \rvert$ nhỏ hơn $1$, vì $x_n \to 0$, nên $\sum 2^{-n} x_n < 1$. Vậy $y$ không đạt được chuẩn của nó, và $y$ không thuộc $J(x)$ nào.

::: check chk:cvsd-duality-mapping
1. Trên $\mathbb{R}^2$ với chuẩn $\max(\lvert x_1 \rvert, \lvert x_2 \rvert)$, tìm $J(1, 0)$ và $J(1, 1)$.
2. Tính $J(1, 1)$ trên $\ell^4$ trong $\mathbb{R}^2$, và kiểm tra @eq:cvsd-duality.
3. Chứng tỏ rằng $J(t x) = t J(x)$ với mỗi số thực $t$.
:::
