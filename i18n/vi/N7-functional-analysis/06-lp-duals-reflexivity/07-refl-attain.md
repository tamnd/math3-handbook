---
title: Phiếm hàm đạt chuẩn của nó
source: content/N7-functional-analysis/06-lp-duals-reflexivity/07-refl-attain.md
source_hash: "803b8810"
translator: agent
reviewed_by: ""
---

Trên hình cầu đơn vị của $L^p$ với $1 < p < \infty$, mỗi phiếm hàm bị chặn có một giá trị lớn nhất, đạt tại hàm chuẩn hóa của @prop:refl-holder-norm. Mục này chỉ ra rằng điều tương tự đúng trong mọi không gian phản xạ. Trong $c_0$, trong $\ell^1$ và trong $C[0, 1]$, điều này sai, và sự tồn tại của điểm gần nhất cũng sai theo.

## Không gian phản xạ

::: proposition prop:refl-attain (Chuẩn được đạt)
Cho $X$ là một không gian phản xạ, và cho $\varphi \in X^*$. Khi đó có một $x \in X$ với $\lVert x \rVert \le 1$ và $\varphi(x) = \lVert \varphi \rVert$.
:::

::: proof
Nếu $\varphi = 0$, lấy $x = 0$. Ngược lại, áp dụng phần 2 của @thm:hahn-norming trong không gian định chuẩn $X^*$ cho vectơ $\varphi$. Ta được một $\Phi \in X^{**}$ với $\lVert \Phi \rVert = 1$ và $\Phi(\varphi) = \lVert \varphi \rVert$. Vì $X$ phản xạ, $\Phi = J x$ với một $x \in X$ nào đó, và $\lVert x \rVert = \lVert \Phi \rVert = 1$ theo @prop:hahn-bidual-isometry. Vậy $\varphi(x) = (J x)(\varphi) = \Phi(\varphi) = \lVert \varphi \rVert$.
:::

::: lean prop:refl-attain
:::

Năm 1964, James chứng minh chiều ngược lại cho các không gian Banach [@james1964]. Nếu mọi phiếm hàm bị chặn trên một không gian Banach đều đạt chuẩn của nó trên hình cầu đơn vị, thì không gian đó phản xạ. Chứng minh này dài, và cuốn sách này không trình bày nó. Chiều đã chứng minh ở trên đủ để chỉ ra rằng một số không gian không phản xạ.

Trong $c_0$, đặt $a_k = 2^{-k}$. Phiếm hàm $\varphi_a(x) = \sum_k 2^{-k} x_k$ có chuẩn $\lVert a \rVert_1 = 1$. Gọi $x^{(n)}$ là dãy có $n$ số hạng đầu bằng $1$ và các số hạng còn lại bằng $0$. Khi đó $\varphi_a(x^{(n)}) = 1 - 2^{-n}$, nên cận trên đúng $1$ được tiến gần tới, nhưng không có $x$ nào trong hình cầu đơn vị của $c_0$ thỏa $\varphi_a(x) = 1$ (@ex:bsp-no-nearest). Trong $\ell^1$, đặt $b_k = 1 - 1/k$. Phiếm hàm $\varphi_b$ có chuẩn $\lVert b \rVert_\infty = 1$, và $|\varphi_b(x)| < \lVert x \rVert_1$ với mọi $x \ne 0$. Cả hai điều này đều suy ra từ @exr:bop-dual-c0-attain. Theo @prop:refl-attain, điều này chứng minh lại rằng $c_0$ và $\ell^1$ không phản xạ.

Với $C[0, 1]$, đặt
$$ \varphi(f) = \int_0^{1/2} f(t) \, dt - \int_{1/2}^1 f(t) \, dt . $$
Khi đó $|\varphi(f)| \le \int_0^1 |f| \le \lVert f \rVert_\infty$. Với $n \ge 1$, gọi $h_n$ là hàm bằng $1$ trên $[0, \frac12 - \frac1{2n}]$, bằng $-1$ trên $[\frac12 + \frac1{2n}, 1]$, và tuyến tính ở giữa. Khi đó $\lVert h_n \rVert_\infty = 1$ và $\varphi(h_n) = 1 - \frac1{2n}$, nên $\lVert \varphi \rVert = 1$. Giả sử $\lVert f \rVert_\infty \le 1$ và $\varphi(f) = 1$. Khi đó
$$ \int_0^{1/2} (1 - f) + \int_{1/2}^1 (1 + f) = 1 - \varphi(f) = 0 , $$
và cả hai hàm dưới dấu tích phân đều liên tục và $\ge 0$. Vậy $f = 1$ trên $[0, \frac12]$ và $f = -1$ trên $[\frac12, 1]$, điều này không thể xảy ra tại $\frac12$. Phiếm hàm $\varphi$ không đạt chuẩn của nó. @fig:refl-not-attained minh họa hai trường hợp này.

::: figure fig:refl-not-attained {fig=n7-refl-not-attained width=0.9}
Trái: các giá trị $\varphi_a(x^{(n)}) = 1 - 2^{-n}$ trong $c_0$ với $n = 1, \dots, 8$, nằm dưới chuẩn $1$. Phải: các hàm $h_n$ trong $C[0, 1]$ với $n = 1, 2, 4$, và hàm bậc thang bằng $1$ trên $[0, \frac12)$ và bằng $-1$ trên $[\frac12, 1]$, vốn không liên tục.
:::

## Điểm gần nhất trong một hạt nhân

Một phiếm hàm không đạt chuẩn của nó cho ta một không gian con đóng không có điểm gần nhất.

::: proposition prop:refl-no-nearest (Khoảng cách đến một hạt nhân)
Cho $X$ là một không gian định chuẩn, cho $\varphi \in X^*$ với $\varphi \ne 0$, và cho $x_0 \in X$ với $\varphi(x_0) \ne 0$. Khi đó
$$ \operatorname{dist}(x_0, \ker \varphi) = \frac{|\varphi(x_0)|}{\lVert \varphi \rVert} , $$ {#eq:refl-kernel-distance}
và có một $z \in \ker \varphi$ với $\lVert x_0 - z \rVert = \operatorname{dist}(x_0, \ker \varphi)$ khi và chỉ khi $\varphi$ đạt chuẩn của nó trên hình cầu đơn vị.
:::

::: proof
Với $z \in \ker \varphi$, ta có $|\varphi(x_0)| = |\varphi(x_0 - z)| \le \lVert \varphi \rVert \, \lVert x_0 - z \rVert$. Vậy khoảng cách ít nhất là $|\varphi(x_0)| / \lVert \varphi \rVert$. Cho $u \in X$ với $\lVert u \rVert \le 1$ và $\varphi(u) \ne 0$, và đặt $z = x_0 - \frac{\varphi(x_0)}{\varphi(u)} u$. Khi đó $\varphi(z) = 0$ và $\lVert x_0 - z \rVert \le |\varphi(x_0)| / |\varphi(u)|$. Vì $|\varphi(u)|$ có thể gần $\lVert \varphi \rVert$ tùy ý, @eq:refl-kernel-distance đúng. Nếu $\varphi(u) = \lVert \varphi \rVert$, thì $z$ này là một điểm gần nhất.

Ngược lại, cho $z \in \ker \varphi$ là một điểm gần nhất, và đặt $d = \lVert x_0 - z \rVert > 0$. Khi đó $u = (x_0 - z)/d$ thỏa $\lVert u \rVert = 1$ và $|\varphi(u)| = |\varphi(x_0)| / d = \lVert \varphi \rVert$. Một trong hai vectơ $u$ và $-u$ đạt chuẩn.
:::

::: lean prop:refl-no-nearest
:::

Trong một không gian phản xạ, mỗi điểm có một điểm gần nhất trong mỗi hạt nhân. Với $C[0, 1]$ và $\varphi$ ở trên, đặt $x_0(t) = 2 - 4t$. Khi đó $\varphi(x_0) = 1$, nên khoảng cách từ $x_0$ đến $\ker \varphi$ là $1$, và không có điểm nào của $\ker \varphi$ nằm ở khoảng cách $1$. Chứng minh trên cho ta các điểm $n_k = x_0 - c_k h_k$ của $\ker \varphi$, với $c_k = 1 / \varphi(h_k)$ và $\lVert x_0 - n_k \rVert = c_k \to 1$. @fig:refl-no-nearest minh họa các điểm này.

::: figure fig:refl-no-nearest {fig=n7-refl-no-nearest width=0.8}
Hàm $x_0(t) = 2 - 4t$ và các điểm $n_k = x_0 - c_k h_k$ của $\ker \varphi$ trong $C[0, 1]$ với $k = 2, 4, 8$. Khoảng cách từ chúng đến $x_0$ là $\frac43$, $\frac87$ và $\frac{16}{15}$. Dải tô bóng chứa các hàm ở khoảng cách không quá $1$ từ $x_0$, và không có $n_k$ nào nằm trọn trong dải đó.
:::

## Điểm gần đạt cực đại trên $C[0, 1]$

Cho $w$ là một hàm bậc thang trên $[0, 1]$, và đặt $\varphi_w(f) = \int_0^1 f w$ trên $C[0, 1]$. Khi đó $\lVert \varphi_w \rVert \le \int_0^1 |w|$. Hàm bậc thang $\operatorname{sgn} w$ sẽ đạt cận này, nhưng nó không liên tục. Trung bình của $\operatorname{sgn} w$ trên các khoảng ngắn là liên tục, và gần $\operatorname{sgn} w$ trừ ở gần các bước nhảy của $w$.

::: algorithm alg:refl-attain (Điểm gần đạt cực đại của một phiếm hàm trên $C[0, 1]$)
1. cho một hàm bậc thang $w$ trên $[0, 1]$, một số nguyên $n \ge 1$ và số điểm $m$
2. mở rộng $w$ ra ngoài $[0, 1]$ bằng các giá trị của nó tại hai đầu mút
3. với mỗi $t$, đặt $f_n(t)$ là trung bình của $\operatorname{sgn} w$ trên $[t - \frac1{2n}, t + \frac1{2n}]$
4. trả về $\int_0^1 |w|$ và $\varphi_w(f_n)$, cả hai tính bằng công thức trung điểm với $m$ điểm
:::

```go file=examples/N7/lpdual/lpdual.go region=attain
h := 1 / (2 * float64(n))
total, value := 0.0, 0.0
for j := 0; j < m; j++ {
    t := (float64(j) + 0.5) / float64(m)
    w := step(cuts, vals, t)
    total += math.Abs(w) / float64(m)
    value += sgnMean(cuts, vals, t-h, t+h) * w / float64(m)
}
return total, value
```

Mỗi $f_n$ liên tục với $\lVert f_n \rVert_\infty \le 1$, và $f_n \to \operatorname{sgn} w$ tại mỗi điểm không phải là bước nhảy. Theo định lý hội tụ bị trội, $\varphi_w(f_n) \to \int_0^1 |w|$, nên $\lVert \varphi_w \rVert = \int_0^1 |w|$. Với $w = 1$ trên $[0, \frac12)$ và $w = -1$ trên $[\frac12, 1]$, hàm $f_n$ chính là $h_n$ ở trên, và chương trình trả về độ chênh $\int_0^1 |w| - \varphi_w(f_n) = \frac1{2n}$.

::: check chk:refl-attain
1. Trong $\ell^2$, đặt $b = e_1 + e_2$ và $x_0 = e_1$. Tìm điểm gần nhất với $x_0$ trong $\ker \varphi_b$.
2. Phiếm hàm $f \mapsto \int_0^1 t f(t) \, dt$ có đạt chuẩn của nó trên hình cầu đơn vị của $C[0, 1]$ không?
3. Với $\varphi$ của mục này, tìm khoảng cách từ $x_0(t) = t$ đến $\ker \varphi$ trong $C[0, 1]$. Khoảng cách này có được đạt không?
:::
