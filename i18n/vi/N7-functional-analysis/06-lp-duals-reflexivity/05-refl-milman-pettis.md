---
title: Lồi đều kéo theo phản xạ
source: content/N7-functional-analysis/06-lp-duals-reflexivity/05-refl-milman-pettis.md
source_hash: "6941c816"
translator: agent
reviewed_by: ""
---

Mục 6.4 đã chứng minh $L^p$ phản xạ bằng cách tính đối ngẫu và song đối ngẫu của nó. Mục này đưa ra một con đường thứ hai, không cần tính gì cả. Một không gian lồi đều thì phản xạ. Chứng minh cần một vectơ của $X$ trùng với một $\Phi \in X^{**}$ cho trước trên hữu hạn phiếm hàm.

## Bổ đề Helly

::: lemma lem:refl-helly (Bổ đề Helly)
Cho $X$ là một không gian định chuẩn, cho $f_1, \dots, f_n \in X^*$, cho $c_1, \dots, c_n$ là các số thực, và cho $M \ge 0$. Các điều sau tương đương.

1. Với mỗi $\eta > 0$ có một $x \in X$ với $\lVert x \rVert \le M + \eta$ và $f_i(x) = c_i$ với $i = 1, \dots, n$.
2. Với mọi số thực $a_1, \dots, a_n$,
$$ \Big| \sum_{i=1}^n a_i c_i \Big| \le M \, \Big\lVert \sum_{i=1}^n a_i f_i \Big\rVert . $$
:::

::: lean lem:refl-helly
:::

@exr:refl-helly chứng minh bổ đề này.

Cho $\Phi \in X^{**}$, cho $f_1, \dots, f_n \in X^*$, và đặt $c_i = \Phi(f_i)$. Khi đó điều kiện 2 đúng với $M = \lVert \Phi \rVert$, vì $\big| \sum_i a_i \Phi(f_i) \big| = \big| \Phi \big( \sum_i a_i f_i \big) \big| \le \lVert \Phi \rVert \, \big\lVert \sum_i a_i f_i \big\rVert$. Vậy với mỗi $\eta > 0$, có một $x \in X$ thỏa
$$ \lVert x \rVert \le \lVert \Phi \rVert + \eta \quad \text{và} \quad f_i(x) = \Phi(f_i) \ \text{ với } i = 1, \dots, n . $$ {#eq:refl-helly-bidual}
Một vectơ của song đối ngẫu trùng với một vectơ của $X$ có chuẩn gần như bằng nó trên mỗi tập hữu hạn phiếm hàm. Chương 7 biến điều này thành một phát biểu về một tôpô trên $X^{**}$. Trong một không gian phản xạ, ta có thể lấy $x$ với $\Phi = J x$ và $\eta = 0$.

## Môđun lồi

Tính lồi đều (@def:bsp-uniformly-convex) đòi hỏi một số $\delta > 0$ với mỗi $\varepsilon \in (0, 2]$. Số lớn nhất như vậy đo độ tròn của hình cầu đơn vị.

::: definition def:refl-modulus (Môđun lồi)
Cho $X$ là một không gian định chuẩn với $X \ne \{ 0 \}$. **Môđun lồi** của $X$ là hàm
$$ \delta_X(\varepsilon) = \inf \Big\{ 1 - \Big\lVert \frac{x + y}{2} \Big\rVert : \lVert x \rVert \le 1, \ \lVert y \rVert \le 1, \ \lVert x - y \rVert \ge \varepsilon \Big\} \qquad (0 < \varepsilon \le 2) . $$
:::

::: lean def:refl-modulus
:::

Vậy $X$ lồi đều khi và chỉ khi $\delta_X(\varepsilon) > 0$ với mỗi $\varepsilon \in (0, 2]$. Với một không gian Hilbert, @ex:bsp-l2-uniformly-convex cho $\delta_X(\varepsilon) \ge 1 - \sqrt{1 - \varepsilon^2/4}$. Nếu số chiều ít nhất là $2$, mỗi cặp vectơ đơn vị với $\lVert x - y \rVert = \varepsilon$ cho dấu bằng, theo đẳng thức hình bình hành. Với $\mathbb{R}^2$ và $\lVert \cdot \rVert_\infty$, các điểm $(1, 1)$ và $(1, -1)$ có trung điểm $(1, 0)$ nằm trên mặt cầu đơn vị, nên $\delta_X(\varepsilon) = 0$ với mỗi $\varepsilon \le 2$. @fig:refl-uniform-convex cho thấy hai trường hợp này với $\varepsilon = 1$.

::: figure fig:refl-uniform-convex {fig=n7-refl-uniform-convex width=0.9}
Hai vectơ đơn vị $x$ và $y$ cách nhau $1$, và trung điểm $m$ của chúng. Bên trái: trong hình tròn, $m$ nằm ở độ sâu $\delta_X(1)$ dưới mặt cầu, trên đường tròn nét đứt. Trung điểm của mỗi cặp vectơ đơn vị cách nhau $1$ đều nằm trên đường tròn này. Bên phải: trong hình vuông, $x = (1, \frac12)$ và $y = (1, -\frac12)$ có trung điểm $(1, 0)$ nằm trên mặt cầu.
:::

Với $\ell^p$ trên mặt phẳng, môđun lồi không có công thức đơn giản khi $p < 2$, nhưng một chương trình có thể tìm ra nó. Trong một không gian có số chiều ít nhất là $2$, cận dưới đúng không đổi khi chỉ lấy trên các cặp vectơ đơn vị với $\lVert x - y \rVert = \varepsilon$ [@goebelkirk1990]. Trên mặt phẳng, một vectơ $x$ của mặt cầu đơn vị và một góc quay dọc theo mặt cầu đến vectơ $y$ cách nó $\varepsilon$ mô tả một cặp như vậy.

::: algorithm alg:refl-modulus (Môđun lồi của $\ell^p$ trên mặt phẳng)
1. cho $1 < p < \infty$, $0 < \varepsilon < 2$ và một số $K$ các góc
2. với $k = 0, \dots, K - 1$, gọi $x$ là vectơ đơn vị của $\lVert \cdot \rVert_p$ theo hướng của góc $\theta_k = 2 \pi k / K$
3. tìm bằng phương pháp chia đôi góc $u \in (0, \pi)$ sao cho vectơ đơn vị $y$ theo hướng $\theta_k + u$ có $\lVert x - y \rVert_p = \varepsilon$
4. trả về số nhỏ nhất trong các số $1 - \lVert (x + y)/2 \rVert_p$
:::

```go file=examples/N7/lpdual/lpdual.go region=modulus
best := 1.0
for k := 0; k < K; k++ {
    t := 2 * math.Pi * float64(k) / float64(K)
    x := unit(p, t)
    lo, hi := 0.0, math.Pi // the distance from x grows with the turn u
    for range 60 {
        mid := (lo + hi) / 2
        if norm(p, sub(x, unit(p, t+mid))) < eps {
            lo = mid
        } else {
            hi = mid
        }
    }
    y := unit(p, t+hi)
    best = math.Min(best, 1-norm(p, mid2(x, y)))
}
return best
```

Với $p = 2$ và $\varepsilon = 1$, chương trình trả về $0.13397$, giá trị $1 - \sqrt3/2$ của công thức cho không gian Hilbert, như trong @ex:bsp-delta-numbers. @fig:refl-modulus cho thấy môđun lồi với bốn giá trị của $p$. Hình cầu của $\ell^2$ là tròn nhất trong số đó, và các môđun lồi với $p = 3$ và $p = 4$ nhỏ hơn.

::: figure fig:refl-modulus {fig=n7-refl-modulus width=0.8}
Môđun lồi $\delta_X(\varepsilon)$ của $\ell^p$ trên mặt phẳng, tính bằng @alg:refl-modulus, với $p = 1.5$, $2$, $3$ và $4$. Mỗi đường cong bằng $0$ tại $\varepsilon = 0$ và bằng $1$ tại $\varepsilon = 2$.
:::

## Định lý Milman-Pettis

Trong một không gian lồi đều, hai vectơ của hình cầu đơn vị mà tại đó một phiếm hàm có chuẩn $1$ nhận giá trị gần $1$ thì gần nhau. Trung điểm của chúng có chuẩn gần $1$, nên nó không nằm quá sâu dưới mặt cầu, và @def:refl-modulus chặn khoảng cách giữa chúng.

::: theorem thm:refl-milman-pettis (Không gian lồi đều thì phản xạ)
Không gian Banach lồi đều nào cũng phản xạ.
:::

::: lean thm:refl-milman-pettis
:::

Đây là **định lý Milman-Pettis** [@milman1938; @pettis1939]. Chứng minh dưới đây theo [@brezis2011, Section 3.7].

::: proof
Cho $X$ lồi đều, và cho $\Phi \in X^{**}$ với $\lVert \Phi \rVert = 1$. Vì $J(X)$ đóng trong $X^{**}$ (@prop:hahn-bidual-isometry), ta chỉ cần tìm, với mỗi $\varepsilon \in (0, 2]$, một $x_0 \in X$ với $\lVert \Phi - J x_0 \rVert \le 2 \varepsilon$.

Đặt $\delta = \delta_X(\varepsilon) > 0$. Chọn $f_0 \in X^*$ với $\lVert f_0 \rVert = 1$ và $\Phi(f_0) > 1 - \delta$, rồi chọn $\eta \in (0, 1)$ với $\Phi(f_0) > (1 + \eta)(1 - \delta)$. Cho $x, y \in X$ với $\lVert x \rVert, \lVert y \rVert \le 1 + \eta$ và $f_0(x) = f_0(y) = \Phi(f_0)$. Khi đó $f_0 \big( (x + y)/2 \big) > (1 + \eta)(1 - \delta)$, nên
$$ \Big\lVert \frac{x + y}{2(1 + \eta)} \Big\rVert > 1 - \delta . $$
Theo định nghĩa của $\delta$, các vectơ $x/(1 + \eta)$ và $y/(1 + \eta)$ của hình cầu đơn vị cách nhau một khoảng $< \varepsilon$. Vậy $\lVert x - y \rVert < (1 + \eta) \varepsilon \le 2 \varepsilon$.

Theo @eq:refl-helly-bidual với $f_0$, có một $x_0$ với $\lVert x_0 \rVert \le 1 + \eta$ và $f_0(x_0) = \Phi(f_0)$. Bây giờ cho $f \in X^*$. Theo @eq:refl-helly-bidual với $f_0$ và $f$, có một $x_f$ với $\lVert x_f \rVert \le 1 + \eta$, $f_0(x_f) = \Phi(f_0)$ và $f(x_f) = \Phi(f)$. Khi đó $\lVert x_f - x_0 \rVert < 2 \varepsilon$, và
$$ |\Phi(f) - f(x_0)| = |f(x_f - x_0)| \le 2 \varepsilon \lVert f \rVert . $$
Vậy $\lVert \Phi - J x_0 \rVert \le 2 \varepsilon$.
:::

Vectơ $x_0$ không phụ thuộc vào $f$. Đây là chỗ tính lồi đều được dùng: mọi vectơ trùng với $\Phi$ tại $f_0$ đều nằm gần nhau.

Theo định lý Clarkson (@prop:bsp-clarkson), $L^p(\mu)$ lồi đều với $1 < p < \infty$. Vậy định lý Milman-Pettis chứng minh lại rằng $L^p(\mu)$ phản xạ, không cần @thm:refl-lp-dual. Mỗi không gian Hilbert đều lồi đều, nên nó cũng phản xạ. Chiều ngược lại không đúng. Mặt phẳng với $\lVert \cdot \rVert_\infty$ phản xạ, nhưng không lồi đều.

::: check chk:refl-milman-pettis
1. Cho $X = c_0$, cho $\Phi \in c_0^{**}$ được cho bởi $\mathbf{1} \in \ell^\infty$ như trong @prop:refl-c0-bidual, và cho $f_i = \varphi_{e_i}$ với $i = 1, \dots, n$. Tìm một vectơ $x$ như trong @eq:refl-helly-bidual với $\eta = 0$.
2. Tìm $\delta_X(1)$ cho mặt phẳng với $\lVert \cdot \rVert_1$.
3. Chứng minh của @thm:refl-milman-pettis dùng giả thiết $X$ đầy đủ ở đâu?
:::
