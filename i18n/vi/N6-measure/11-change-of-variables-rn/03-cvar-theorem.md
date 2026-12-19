---
title: "Định lý đổi biến"
source: content/N6-measure/11-change-of-variables-rn/03-cvar-theorem.md
source_hash: "df8d60df"
translator: agent
reviewed_by: ""
---

Một vi phôi $\varphi : U \to V$ giữa các tập mở của $\mathbb{R}^n$ là một song ánh sao cho $\varphi$ và $\varphi^{-1}$ thuộc lớp $C^1$ (@def:diffeomorphism). Ánh xạ của @fig:cvar-opening là một ví dụ, với $U = \{ x > 0 \}$ và $V$ là mặt phẳng bỏ đi nửa đường thẳng $\{ (u, 0) : u \le 0 \}$.

::: theorem thm:cvar-change-of-variables (Đổi biến)
Cho $U, V \subseteq \mathbb{R}^n$ là tập mở, và cho $\varphi : U \to V$ là một vi phôi lớp $C^1$.

1. Với mọi tập đo được $E \subseteq U$, $m(\varphi(E)) = \int_E |\det D\varphi| \, dm$.
2. Với mọi hàm đo được $f : V \to [0, \infty]$,
$$ \int_V f \, dm = \int_U (f \circ \varphi) \, |\det D\varphi| \, dm . $$ {#eq:cvar-cov}
3. Một hàm đo được $f : V \to \mathbb{R}$ khả tích trên $V$ khi và chỉ khi $(f \circ \varphi) |\det D\varphi|$ khả tích trên $U$, và khi đó @eq:cvar-cov đúng.
:::

::: proof
Kế hoạch có bốn bước. Độ đo $E \mapsto m(\varphi(E))$ có một mật độ $g$. Các khối lập phương nhỏ và @prop:cvar-cube-image cho $g \le |\det D\varphi|$. Hội tụ đơn điệu chuyển bất đẳng thức sang các hàm. Áp dụng cùng bất đẳng thức đó cho $\varphi^{-1}$, ta được dấu bằng.

*Một độ đo.* Với tập đo được $E \subseteq U$, đặt $\nu(E) = m(\varphi(E))$, được xác định nhờ @cor:cvar-c1-measurable. Vì $\varphi$ là đơn ánh, $\nu$ là một độ đo. Nếu $m(E) = 0$, thì $\nu(E) = 0$, nên $\nu \ll m$. Một tập compact $K \subseteq U$ có ảnh compact $\varphi(K)$, nên $\nu(K) < \infty$, và $U$ là hợp đếm được của các tập compact. Vậy $\nu$ là σ-hữu hạn, và theo @thm:radn-radon-nikodym có một hàm đo được $g : U \to [0, \infty)$ với $\nu(E) = \int_E g \, dm$ cho mọi tập đo được $E \subseteq U$.

*Mật độ không vượt quá $|\det D\varphi|$.* Cho $K \subseteq U$ compact. Khi đó $g \mathbf{1}_K$ khả tích trên $\mathbb{R}^n$, vì $\nu(K) < \infty$, và theo @thm:ldiff-lebesgue-differentiation hầu hết mọi điểm là một điểm Lebesgue của nó. Phần trong của một họ đếm được các tập $K$ như vậy phủ $U$, và với $x$ thuộc phần trong của $K$, các khối lập phương nhỏ quanh $x$ nằm trong $K$. Các khối lập phương $Q(x, s)$ nằm trong các hình cầu $B(x, \sqrt{n} s)$ và lấp đầy một phần cố định của chúng, nên chúng co lại đều về $x$ khi $s \to 0$ (@def:ldiff-shrink-nicely). Vậy theo @prop:ldiff-nicely và @prop:cvar-cube-image, với hầu hết mọi $x \in U$ và mọi $\varepsilon > 0$,
$$ g(x) = \lim_{s \to 0} \frac{1}{s^n} \int_{Q(x, s)} g \, dm = \lim_{s \to 0} \frac{m(\varphi(Q(x, s)))}{s^n} \le |\det D\varphi(x)| + \varepsilon . $$
Vậy $g \le |\det D\varphi|$ hầu khắp nơi, và
$$ m(\varphi(E)) \le \int_E |\det D\varphi| \, dm \qquad \text{với mọi tập đo được } E \subseteq U . $$ {#eq:cvar-half}

*Các hàm.* Cho $f \ge 0$ đo được trên $V$. Tập $\{ f \circ \varphi > t \}$ là $\varphi^{-1}(\{ f > t \})$, tập này đo được theo @cor:cvar-c1-measurable cho $\varphi^{-1}$. Với $f = \mathbf{1}_{\varphi(E)}$ ta có $f \circ \varphi = \mathbf{1}_E$, nên @eq:cvar-half nói rằng $\int_V f \le \int_U (f \circ \varphi) |\det D\varphi|$. Điều này đúng với $f$ đơn giản theo tính tuyến tính, và với mọi hàm đo được $f \ge 0$ theo định lý hội tụ đơn điệu (@thm:mct-monotone).

*Dấu bằng.* Ánh xạ ngược $\psi = \varphi^{-1} : V \to U$ cũng là một vi phôi lớp $C^1$. Theo quy tắc dây chuyền $D\varphi(\psi(y)) \, D\psi(y) = I$, nên $|\det D\varphi(\psi(y))| \, |\det D\psi(y)| = 1$. Áp dụng bất đẳng thức cho $\psi$ và cho hàm $h = (f \circ \varphi) |\det D\varphi|$ trên $U$:
$$ \int_U (f \circ \varphi) |\det D\varphi| \, dm \le \int_V (h \circ \psi) |\det D\psi| \, dm = \int_V f \, dm . $$
Vậy @eq:cvar-cov đúng với $f \ge 0$, và phần 1 là trường hợp $f = \mathbf{1}_{\varphi(E)}$. Với phần 3, áp dụng phần 2 cho $|f|$, $f^+$ và $f^-$.
:::

Với $f$ liên tục trên một tập compact đo được Jordan $D$, cả hai vế là các tích phân Riemann. Tích phân Riemann trên $D$ là tích phân của $f \mathbf{1}_D$ trên một hộp. Chứng minh của @thm:lint-riemann đúng cho các hộp trong $\mathbb{R}^n$, và cùng với @prop:omeas-jordan nó chứng tỏ rằng các tích phân Riemann này bằng các tích phân Lebesgue. Vậy @thm:cvar-change-of-variables chứa @thm:change-of-variables của N2. Mật độ $g$ trong chứng minh là đạo hàm Radon-Nikodym $\frac{d\nu}{dm}$, và chứng minh cho thấy $\frac{d\nu}{dm} = |\det D\varphi|$.

::: example ex:cvar-square-map
Với ánh xạ $\varphi(x, y) = (x^2 - y^2, 2xy)$ ta có $\det D\varphi(x, y) = 4(x^2 + y^2)$. Nó là đơn ánh trên $\{ x > 0 \}$. Vậy với $Q = [0.5, 1.5] \times [0, 1]$,
$$ m(\varphi(Q)) = \int_{0.5}^{1.5} \int_0^1 4(x^2 + y^2) \, dy \, dx = 4 \Big( \frac{1.5^3 - 0.5^3}{3} + \frac13 \Big) = \frac{17}{3} . $$
:::

@alg:cvar-image-area kiểm tra số này bằng cách đếm các điểm của một lưới mịn nằm trong $\varphi(Q)$.

::: algorithm alg:cvar-image-area (Diện tích của một ảnh bằng cách đếm)
1. cho $\varphi$, hình vuông $Q$, một hộp $W$ cạnh $a$ chứa $\varphi(Q)$, và $k \ge 1$
2. chia $W$ thành $k^2$ hình vuông cạnh $h = a / k$, và cho $c$ là số các tâm của chúng nằm trong $\varphi(Q)$
3. trả về $c h^2$, và so sánh nó với tổng trung điểm của $|\det D\varphi|$ trên $Q$
:::

Một tâm $(u, v)$ nằm trong $\varphi(Q)$ khi căn bậc hai của nó với $x > 0$ nằm trong $Q$.

```go file=examples/N6/jacobian/jacobian.go region=area
for i := range n {
    for j := range n {
        u := u0 + (float64(i)+0.5)*h
        v := v0 + (float64(j)+0.5)*h
        if InImage(u, v) {
            count++
        }
    }
}
```

::: check chk:cvar-theorem
1. Cho $\varphi(x) = 2x$ trên $\mathbb{R}^n$. Tìm $\int f(2x) \, dx$ theo $\int f$.
2. Trong chứng minh, vì sao $\nu \ll m$?
3. Hàm $\varphi(x) = x^3$ có phải là một vi phôi lớp $C^1$ của $\mathbb{R}$ không?
:::
