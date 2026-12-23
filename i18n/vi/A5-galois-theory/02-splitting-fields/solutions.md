---
title: Lời giải
source: content/A5-galois-theory/02-splitting-fields/solutions.md
source_hash: "38ba67da"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:splf-roots
1. Trên $\mathbb{F}_2$, $x^2 + 1 = (x + 1)^2$, nên nó tách được hoàn toàn. Trên $\mathbb{F}_3$ nó nhận các giá trị $1, 2, 2$ tại $0, 1, 2$, nên nó không có nghiệm và không tách được hoàn toàn. Trên $\mathbb{F}_5$, $2^2 = 4 = -1$, nên $x^2 + 1 = (x - 2)(x - 3)$ tách được hoàn toàn.
2. Trên $\mathbb{Q}$: $(x^2 - 2)(x^2 + 2)$. Trên $\mathbb{Q}(\sqrt 2)$: $(x - \sqrt 2)(x + \sqrt 2)(x^2 + 2)$. Trên $\mathbb{Q}(\sqrt 2, i)$: $(x - \sqrt 2)(x + \sqrt 2)(x - i\sqrt 2)(x + i\sqrt 2)$. Nó chỉ tách được hoàn toàn trên trường cuối cùng.
3. Nếu $f = ax^2 + bx + c$, tổng các nghiệm bằng $-b/a$, nên nghiệm kia là $-b/a - \alpha$.
:::

::: answer chk:splf-kronecker
1. Phép bình phương tôn trọng tổng trong đặc số 2, nên $(\beta^2)^3 + \beta^2 + 1 = (\beta^3 + \beta + 1)^2 = 0$.
2. Các nhân tử bất khả quy là $x^2 - 2$ và $x^3 - 2$, nên bước đầu tiên có bậc 2 hoặc 3.
3. Một tích bất kỳ của bốn nhân tử bậc nhất, chẳng hạn $(x - 1)(x - 2)(x - 3)(x - 4)$.
:::

::: answer chk:splf-splitting
1. $x^4 - 5x^2 + 6 = (x^2 - 2)(x^2 - 3)$, với trường phân rã $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có bậc 4.
2. $x^3 - 1 = (x - 1)(x^2 + x + 1)$ có trường phân rã $\mathbb{Q}(\omega)$, và $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$ có trường phân rã $\mathbb{Q}(i)$. Cả hai đều có bậc 2.
3. Không: $\pi$ là số thực và siêu việt trên $\mathbb{Q}$. Có: $a + bi$ là một nghiệm của $x^2 - 2ax + a^2 + b^2 \in \mathbb{R}[x]$.
4. $1.532^2 = 2.347$, và $2.347 - 2 = 0.347$.
:::

::: answer chk:splf-extend
1. Bốn, một cho mỗi nghiệm phức của $x^4 - 2$. Hai trong số đó có ảnh nằm trong $\mathbb{R}$, đó là các đồng cấu gửi $\sqrt[4]{2}$ tới $\pm\sqrt[4]{2}$.
2. $f^\sigma = x^2 + ix - 1$.
3. Hai: $\mathbb{F}_4 = \mathbb{F}_2(\alpha)$, và đa thức tối tiểu $x^2 + x + 1$ có hai nghiệm $\alpha$ và $\alpha + 1$ trong $\mathbb{F}_4$.
:::

::: answer chk:splf-unique
1. $f$ tách được hoàn toàn trên $L$, và $L = K(\alpha_1, \dots, \alpha_n) \subseteq K(\alpha)(\alpha_1, \dots, \alpha_n) \subseteq L$. Vậy $L$ sinh trên $K(\alpha)$ bởi các nghiệm của $f$.
2. Hai: ánh xạ đồng nhất và $\sqrt 2 \mapsto -\sqrt 2$. Cận $[\mathbb{Q}(\sqrt 2) : \mathbb{Q}] = 2$ đạt được, dù các nghiệm của $(x^2 - 2)^2$ không phân biệt. Các nghiệm phân biệt là đủ để có dấu bằng, nhưng không cần thiết.
3. Hai: ánh xạ đồng nhất và $\alpha \mapsto \alpha + 1$.
:::

::: answer chk:splf-automorphisms
1. Ánh xạ đồng nhất và phép liên hợp phức $a + bi \mapsto a - bi$.
2. $\rho^2(\theta) = \omega^2\theta$, nên $\rho^2(\theta^2) = \omega^4\theta^2 = \omega\sqrt[3]{4}$. Và $\rho(\omega\theta) = \omega^2\theta$, nên $\kappa\rho(\omega\theta) = \kappa(\omega^2\theta) = \omega\theta$.
3. Không. Nó sẽ gửi $2 = \sqrt 2 \cdot \sqrt 2$ tới $2\sqrt 2 \cdot 2\sqrt 2 = 8$, nhưng nó giữ cố định $2$.
:::

::: answer chk:splf-symmetric
1. $x^2y + xy^2 = xy(x + y) = e_1e_2$.
2. $p_1 = e_1 = 0$, $p_2 = e_1p_1 - 2e_2 = 2$, và $p_3 = e_1p_2 - e_2p_1 + 3e_3 = 3$.
3. $\operatorname{Res}(x^2 - 1, x^2 - 4) = g(1)g(-1) = (-3)(-3) = 9$.
4. Không: đổi chỗ $y$ và $z$ cho $x^2 + y^2 + z^2 - xz$.
:::

## Bài tập

::: solution exr:splf-x2-x-1
Trên $\mathbb{Q}$ các nghiệm là $\omega$ và $\omega^2 = \bar\omega$, nên trường phân rã là $\mathbb{Q}(\omega) = \mathbb{Q}(\sqrt{-3})$, có bậc 2. Trên $\mathbb{F}_2$ nó là $\mathbb{F}_4$, có bậc 2 (@ex:splf-kronecker-f2). Trên $\mathbb{F}_3$, $(x - 1)^2 = x^2 - 2x + 1 = x^2 + x + 1$, vì $-2 = 1$. Vậy đa thức tách được hoàn toàn trên $\mathbb{F}_3$ với nghiệm kép 1.
:::

::: solution exr:splf-two-quadratics
Trường phân rã của $(x^2 - 2)(x^2 - 3)$ là $\mathbb{Q}(\sqrt 2, \sqrt 3)$, có bậc 4. Với $(x^2 - 2)(x^2 - 8)$ các nghiệm là $\pm\sqrt 2$ và $\pm 2\sqrt 2$, đều nằm trong $\mathbb{Q}(\sqrt 2)$, nên bậc là 2. Nhân tử thứ hai không thêm gì, vì $8 = 2 \cdot 2^2$ khác 2 một thừa số là một bình phương.
:::

::: solution exr:splf-sum-squares
Với $x^2 + y^2 + z^2$, hạng tử cao nhất $x^2$ cho $b = (2, 0, 0)$, và $x^2 + y^2 + z^2 - e_1^2 = -2e_2$. Vậy $x^2 + y^2 + z^2 = e_1^2 - 2e_2$. Với $x^2y^2 + x^2z^2 + y^2z^2$, hạng tử cao nhất $x^2y^2$ có $a = (2, 2, 0)$ và $b = (0, 2, 0)$. Vì $e_2^2 = \sum x^2y^2 + 2xyz(x + y + z)$, đáp số là $e_2^2 - 2e_1e_3$.

Với $x^3 - 4x^2 + x + 6$, $e_1 = 4$ và $e_2 = 1$, nên tổng các bình phương của các nghiệm là $16 - 2 = 14$. Với các nghiệm $-1, 2, 3$: $1 + 4 + 9 = 14$.
:::

::: solution exr:splf-aut-quadratic
Một $\mathbb{Q}$-tự đẳng cấu gửi $\sqrt d$ tới một nghiệm của $x^2 - d$, tức là tới $\pm\sqrt d$. Cả hai lựa chọn đều cho tự đẳng cấu theo @thm:splf-aut-bound, vì $\mathbb{Q}(\sqrt d)$ là trường phân rã của $x^2 - d$, có bậc 2, với các nghiệm phân biệt. Chúng là ánh xạ đồng nhất và $a + b\sqrt d \mapsto a - b\sqrt d$. Theo cùng cách đó, $\mathbb{F}_4$ là trường phân rã của $x^2 + x + 1$ trên $\mathbb{F}_2$, với các nghiệm phân biệt $\alpha, \alpha + 1$, nên $\operatorname{Aut}(\mathbb{F}_4/\mathbb{F}_2)$ có hai phần tử. Ánh xạ $\beta \mapsto \beta^2$ tôn trọng tích, và tôn trọng tổng vì $2 = 0$. Nó là đơn ánh, và vì vậy là song ánh trên một tập hữu hạn. Nó gửi $\alpha$ tới $\alpha^2 = \alpha + 1$, nên nó là phần tử khác ánh xạ đồng nhất.
:::

::: solution exr:splf-x4-minus-2
1. $x^4 - 2$ bất khả quy theo tiêu chuẩn Eisenstein tại 2, nên $[\mathbb{Q}(\delta) : \mathbb{Q}] = 4$. Trường $\mathbb{Q}(\delta)$ nằm trong $\mathbb{R}$ còn $i$ thì không, nên $x^2 + 1$ là đa thức tối tiểu của $i$ trên $\mathbb{Q}(\delta)$. Theo công thức tháp, bậc là $4 \cdot 2 = 8$.
2. Các nghiệm của $x^4 - 2$ phân biệt, nên $\lvert\operatorname{Aut}(L/\mathbb{Q})\rvert = 8$ theo @thm:splf-aut-bound. Mỗi $\sigma$ gửi $\delta$ tới một nghiệm của $x^4 - 2$ và $i$ tới một nghiệm của $x^2 + 1$, và các giá trị này xác định $\sigma$ (@prop:splf-roots-permuted). Có $4 \cdot 2 = 8$ cặp, nên mỗi cặp đều xảy ra.
3. Hai đỉnh của hình vuông kề nhau khi tỉ số của chúng là $\pm i$. Nếu $\gamma'/\gamma = \pm i$, thì $\sigma(\gamma')/\sigma(\gamma) = \sigma(\pm i) = \pm i$. Vậy $\sigma$ giữ các đỉnh kề nhau vẫn kề nhau, và tác động như một phép đối xứng của hình vuông. Điều này cho một đồng cấu đơn ánh vào $D_4$, một nhóm cấp 8, nên nó là một đẳng cấu. Phép quay là $\delta \mapsto i\delta$, $i \mapsto i$, và phép liên hợp phức là một phép phản xạ.
:::

::: solution exr:splf-x6-minus-1
$x^6 - 1 = (x - 1)(x + 1)(x^2 + x + 1)(x^2 - x + 1)$, với các nghiệm $\pm 1$, $\omega, \omega^2$ và $-\omega, -\omega^2$. Tất cả đều nằm trong $\mathbb{Q}(\omega)$, và trường phân rã chứa $\omega$. Vậy nó là $\mathbb{Q}(\omega)$, có bậc 2.

Với $x^6 + 3$, cho $\gamma = \sqrt[6]{3}\,e^{\pi i/6}$. Khi đó $\gamma^6 = 3e^{\pi i} = -3$, và $\gamma^3 = \sqrt 3\, i = \sqrt{-3}$. Vậy $\omega = (-1 + \sqrt{-3})/2$ nằm trong $\mathbb{Q}(\gamma)$, và mọi căn bậc sáu của đơn vị $\pm 1, \pm\omega, \pm\omega^2$ cũng vậy. Các nghiệm của $x^6 + 3$ là $\gamma$ nhân với các số này, nên trường phân rã là $\mathbb{Q}(\gamma)$. Nó có bậc 6, vì $x^6 + 3$ bất khả quy theo tiêu chuẩn Eisenstein tại 3. Một nghiệm cho cả sáu nghiệm.
:::

::: solution exr:splf-aut-fourth-root
Cho $\delta = \sqrt[4]{2}$. Một $\mathbb{Q}$-tự đẳng cấu gửi $\delta$ tới một nghiệm của $x^4 - 2$ trong $\mathbb{Q}(\delta) \subset \mathbb{R}$, tức là tới $\pm\delta$. Theo @thm:splf-extension với $\alpha' = -\delta$, có một đẳng cấu $\mathbb{Q}(\delta) \to \mathbb{Q}(-\delta) = \mathbb{Q}(\delta)$ với $\delta \mapsto -\delta$. Vậy nhóm có cấp 2. Tự đẳng cấu $\delta \mapsto -\delta$ gửi $a + b\delta + c\delta^2 + d\delta^3$ tới $a - b\delta + c\delta^2 - d\delta^3$. Vậy nó giữ cố định đúng $\mathbb{Q}(\delta^2) = \mathbb{Q}(\sqrt 2)$.
:::

::: solution exr:splf-f2-cubic
1. $x^3 + x + 1$ nhận giá trị 1 tại 0 và tại 1, nên nó không có nghiệm trong $\mathbb{F}_2$. Một đa thức bậc ba không có nghiệm thì bất khả quy, nên $[L : \mathbb{F}_2] = 3$ và $L$ có $2^3 = 8$ phần tử. Theo @ex:splf-kronecker-f2, các nghiệm $\beta$, $\beta^2$ và $\beta^4 = \beta^2 + \beta$ của nó phân biệt và nằm trong $L$. Vậy $L$ là trường phân rã.
2. $\phi$ tôn trọng tích, và tôn trọng tổng vì $(a + b)^2 = a^2 + b^2$ trong đặc số 2. Nó là đơn ánh, do đó là song ánh, và nó giữ cố định 0 và 1. Nhóm $L^\times$ có cấp 7, nên $\gamma^7 = 1$ với $\gamma \neq 0$, và $\phi^3(\gamma) = \gamma^8 = \gamma$ với mọi $\gamma$. Vì $\phi(\beta) = \beta^2 \neq \beta$, $\phi$ có cấp 3. Theo @thm:splf-aut-bound nhóm có cấp không quá 3, nên nó là $\{1, \phi, \phi^2\}$.
:::

::: solution exr:splf-newton-cubes
Với $p_1 = e_1$ và $p_2 = e_1^2 - 2e_2$,
$$ p_3 = e_1p_2 - e_2p_1 + 3e_3 = e_1^3 - 3e_1e_2 + 3e_3 , $$
như trong @ex:splf-sum-cubes. Khi đó
$$ p_4 = e_1p_3 - e_2p_2 + e_3p_1 - 4e_4 = e_1^4 - 4e_1^2e_2 + 4e_1e_3 + 2e_2^2 - 4e_4 . $$
Với $n = 3$ hãy đặt $e_4 = 0$.
:::

::: solution exr:splf-resultant-sextic
Một chương trình trong module `examples` làm việc này:

```text
f := poly.New(-2, 0, 1)
g := symmetric.Bivariate{poly.New(-3, 0, 0, 1), poly.New(0, 0, -3), poly.New(0, 3), poly.New(-1)}
h, err := symmetric.ResultantY(f, g)
```

Nó in ra các hệ số $1, -36, 12, -6, -6, 0, 1$ từ $y^0$ tới $y^6$, đó là phép kiểm thử `TestResultantSum`. Theo @prop:splf-resultant-sum với $\alpha = \sqrt 2$ và $\beta = \sqrt[3]{3}$, $h$ là monic với nghiệm $\gamma = \sqrt 2 + \sqrt[3]{3}$. Theo @ex:fext-sqrt2-cbrt3, $\gamma$ có bậc 6 trên $\mathbb{Q}$. Đa thức tối tiểu của nó chia hết $h$ và có cùng bậc, nên nó bằng $h$. Đây là đa thức của @exr:fext-sqrt2-cbrt3-minpoly, và $h$ bất khả quy vì một đa thức tối tiểu thì bất khả quy. Kết thức chỉ cần một định thức cỡ 5 cho mỗi giá trị trong 7 giá trị của $y$, và không cần phép tính nào trong $\mathbb{Q}(\sqrt 2, \sqrt[3]{3})$.
:::

::: solution exr:splf-lean-algebraic
Định lý nhận hai trường làm đối số tường minh:

```lean
example (K L : Type*) [Field K] [Field L] [Algebra K L] [FiniteDimensional K L] :
    Algebra.IsAlgebraic K L := by
  exact Algebra.IsAlgebraic.of_finite K L
```

Một trường phân rã là hữu hạn theo @prop:splf-degree-bound, nên nó là một mở rộng đại số, như @sec:splf-splitting đã nói.
:::

::: solution exr:splf-extension-count
Cho $L_k = K(\gamma_1, \dots, \gamma_k)$, nên $L_0 = K$ và $L_r = L$. Ta chứng minh bằng quy nạp theo $k$ rằng có không quá $[L_k : K]$ đồng cấu $L_k \to M$ giữ cố định $K$. Với $k = 0$ có một đồng cấu. Mỗi đồng cấu $\rho \colon L_k \to M$ thu hẹp thành một đồng cấu trên $L_{k-1}$. Cố định $\rho_0 \colon L_{k-1} \to M$; nó là một đẳng cấu lên ảnh $\rho_0(L_{k-1})$ của nó. Cho $m$ là đa thức tối tiểu của $\gamma_k$ trên $L_{k-1}$. Theo @thm:splf-extension, các mở rộng của $\rho_0$ lên $L_k = L_{k-1}(\gamma_k)$ tương ứng với các nghiệm phân biệt của $m^{\rho_0}$ trong $M$. Vậy có không quá $\deg m = [L_k : L_{k-1}]$ mở rộng như vậy. Do đó số đồng cấu cho $L_k$ không quá $[L_{k-1} : K][L_k : L_{k-1}] = [L_k : K]$, theo công thức tháp.
:::

::: solution exr:splf-uniqueness-tower
1. $f$ tách được hoàn toàn trên $L$, và $L = K(\alpha_1, \dots, \alpha_n) \subseteq E(\alpha_1, \dots, \alpha_n) \subseteq L$.
2. Ảnh $\sigma(E)$ là một trường nằm giữa $K$ và $L$, nên theo phần 1, $L$ là một trường phân rã của $f$ trên $E$ và trên $\sigma(E)$. Vì $f$ có hệ số trong $K$, $f^\sigma = f$. Bây giờ hãy áp dụng @thm:splf-uniqueness cho đẳng cấu $\sigma \colon E \to \sigma(E)$, với $L$ ở cả hai vai trò.
3. Ở đây $E = \mathbb{Q}(\sqrt[3]{2})$ và $[L : E] = 2$. Các nghiệm của $x^3 - 2$ phân biệt, nên phần 3 của @thm:splf-uniqueness cho đúng hai mở rộng. Theo ký hiệu của @prop:splf-cbrt2-s3, chúng là $\rho$ và $\rho\kappa$.
:::

::: solution exr:splf-symmetric-induction
Với $n = 1$, mọi đa thức theo $x_1$ là một đa thức theo $e_1 = x_1$. Cho $n \geq 2$. Mỗi phần thuần nhất của một đa thức đối xứng là đối xứng, nên ta có thể lấy $p$ thuần nhất bậc $d$, và lập luận bằng quy nạp theo $d$. Trường hợp $d = 0$ là rõ ràng.

1. Một hoán vị của $x_1, \dots, x_{n-1}$ giữ cố định $p$ và giao hoán với việc đặt $x_n = 0$, nên $\bar p$ đối xứng. Các $\bar e_k$ với $k < n$ là các đa thức đối xứng sơ cấp theo $n - 1$ biến, và $\bar e_n = 0$. Theo quy nạp theo $n$, $\bar p = \bar q(\bar e_1, \dots, \bar e_{n-1})$, và khi chỉ giữ lại các số hạng có trọng số $d$ trong $\bar q$, ta có thể giả sử $\bar q(e_1, \dots, e_{n-1})$ thuần nhất bậc $d$.
2. $r = p - \bar q(e_1, \dots, e_{n-1})$ đối xứng và thuần nhất bậc $d$, và đặt $x_n = 0$ cho $\bar p - \bar p = 0$. Vậy mọi đơn thức của $r$ đều chứa $x_n$. Vì $r$ đối xứng, mọi đơn thức chứa mọi $x_i$, nên $r = e_n r'$. Đa thức $r'$ đối xứng: $e_n\,\pi r' = \pi r = r = e_n r'$, và $e_n$ không phải là ước của không.
3. $r'$ bằng không hoặc thuần nhất bậc $d - n < d$, nên theo quy nạp nó là một đa thức theo các $e_k$. Khi đó $p = \bar q(e_1, \dots, e_{n-1}) + e_n r'$ cũng vậy.
:::

::: solution exr:splf-degree-divides
Ta chứng minh bằng quy nạp theo $n$ rằng với mọi trường $K$ và mọi $f \in K[x]$ bậc $n$, trường phân rã $L$ có $[L : K] \mid n!$. Với $n = 1$, $L = K$. Cho $n \geq 2$.

Nếu $f$ bất khả quy, cho $\alpha \in L$ là một nghiệm. Khi đó $[K(\alpha) : K] = n$, và $L$ là một trường phân rã trên $K(\alpha)$ của $f/(x - \alpha)$, có bậc $n - 1$. Theo quy nạp $[L : K(\alpha)]$ chia hết $(n - 1)!$, nên $[L : K]$ chia hết $n \cdot (n - 1)! = n!$.

Nếu $f = gh$ với $\deg g = k$ và $1 \le k < n$, cho $E \subseteq L$ là trường sinh trên $K$ bởi các nghiệm của $g$. Nó là một trường phân rã của $g$, nên $[E : K] \mid k!$. Và $L$ sinh trên $E$ bởi các nghiệm của $h$, nên nó là một trường phân rã của $h$ trên $E$, và $[L : E] \mid (n - k)!$. Vậy $[L : K]$ chia hết $k!\,(n - k)!$, và số này chia hết $n!$ vì hệ số nhị thức $\binom{n}{k}$ là một số nguyên.
:::

::: solution exr:splf-sylvester
1. Cho $\gamma = \alpha_i = \beta_j$. Các đa thức $u = g/(x - \gamma)$ và $v = -f/(x - \gamma)$ có bậc $n - 1$ và $m - 1$, không đồng thời bằng không, và thỏa mãn $uf + vg = 0$. Các hàng của $S$ là các vectơ hệ số của $x^{n-1}f, \dots, f$ và $x^{m-1}g, \dots, g$. Vậy các hệ số của $u$ và $v$ cho một quan hệ phụ thuộc tuyến tính khác không giữa các hàng, và $\det S = 0$.
2. Trên $\mathbb{Q}$, $\det S$ là một đa thức theo các $\alpha_i$ và $\beta_j$, triệt tiêu khi $\alpha_i = \beta_j$. Vậy $\alpha_i - \beta_j$ chia hết nó, theo định lý về nghiệm và nhân tử đối với biến $\alpha_i$. Các nhân tử $\alpha_i - \beta_j$, gồm $mn$ nhân tử, là bất khả quy và đôi một không liên kết, nên tích của chúng chia hết $\det S$.
3. Phần tử của $S$ ở hàng $r$ và cột $c$ là một hệ số có bậc $c - r$ theo các nghiệm, với các hàng của $f$, và có bậc $c - (r - n)$ với các hàng của $g$. Vậy mỗi tích trong khai triển của $\det S$ có bậc $\sum_c c - \sum_{r < n} r - \sum_{r < m} r$, tức là $mn$. Tích $\prod(\alpha_i - \beta_j)$ cũng có bậc $mn$, nên $\det S = c\prod(\alpha_i - \beta_j)$ với $c$ là một hằng số. Khi mọi $\alpha_i = 0$, $f = x^m$, và $n$ hàng đầu của $S$ là các vectơ đơn vị. Khi đó $\det S$ là định thức của một khối tam giác với $b_0$ trên đường chéo, bằng $b_0^m = (-1)^{mn}(\beta_1 \cdots \beta_n)^m$. Tích nhận cùng giá trị này, và giá trị đó khác không, nên $c = 1$. Với $f$ và $g$ có hệ số cao nhất $a$ và $b$, cả hai vế nhận thêm thừa số $a^nb^m$.
:::

::: solution exr:splf-lagrange
1. 3-chu trình $\alpha_1 \to \alpha_2 \to \alpha_3 \to \alpha_1$ gửi $t$ tới $\alpha_2 + \omega\alpha_3 + \omega^2\alpha_1 = \omega^2 t$, và $t'$ tới $\omega t'$. Phép đổi chỗ $\alpha_2$ và $\alpha_3$ hoán đổi $t$ và $t'$. Các phép này sinh ra $S_3$, nên mỗi hoán vị gửi $t$ tới $\omega^k t$ hoặc $\omega^k t'$, và $t^3$ tới $t^3$ hoặc $t'^3$.
2. Khai triển với $\omega + \omega^2 = -1$ cho $tt' = \sum\alpha_i^2 - \sum_{i<j}\alpha_i\alpha_j = p_2 - e_2 = e_1^2 - 3e_2 = -3p$. Vì $e_1 = 0$, $t + t' = 2\alpha_1 - \alpha_2 - \alpha_3 = 3\alpha_1$. Vậy
$$ t^3 + t'^3 = (t + t')^3 - 3tt'(t + t') = 27\alpha_1^3 + 27p\alpha_1 = 27(\alpha_1^3 + p\alpha_1) = -27q . $$
3. $t^3$ và $t'^3$ có tổng $-27q$ và tích $(tt')^3 = -27p^3$. Vậy chúng là các nghiệm của $z^2 + 27qz - 27p^3$, và $\alpha_1 = (t + t')/3$ với $t = \sqrt[3]{t^3}$ và $t' = -3p/t$. Nhận xét sâu sắc của Lagrange là biểu thức $t^3$ chỉ nhận hai giá trị dưới tác động của $S_3$, nên nó thỏa mãn một phương trình bậc hai trên $K$. Chương 8 biến điều này thành phương pháp giải bằng căn thức.
:::

::: solution exr:splf-newton-arithmetica
1. Tổng là $p_m - e_1p_{m-1} + \dots + (-1)^ne_np_{m-n} = 0$, với $p_0 = n$. Với $m = n$ số hạng cuối là $(-1)^n n\,e_n$, và với $m > n$ các số hạng có $e_k$, $k > n$, bằng không. Đây là hằng đẳng thức cho $p_m$.
2. Đặt $x_{m+1} = \dots = x_n = 0$ biến mỗi $e_k$ và $p_k$ thành cùng đa thức theo $x_1, \dots, x_m$, và biến $e_k$ thành 0 với $k > m$. Vậy $P$ trở thành hằng đẳng thức cho $p_m$ theo $m$ biến, và nó bằng 0 theo phần 1 với $n = m$.
3. Cho $P \neq 0$ đối xứng bậc $m < n$, và $c\,x^a$ là một số hạng với $c \neq 0$. Có không quá $m$ biến xuất hiện trong $x^a$. Một hoán vị chuyển chúng vào $x_1, \dots, x_m$, và $P$ có số hạng đã hoán vị với cùng hệ số $c$. Đặt $x_{m+1}, \dots, x_n$ bằng 0 giữ nguyên số hạng đó, nên kết quả khác 0.
4. Với $e = (6, 11, 6)$ và $p_2, p_3, p_4 = 14, 36, 98$: $p_5 = 6 \cdot 98 - 11 \cdot 36 + 6 \cdot 14 = 276$ và $p_6 = 6 \cdot 276 - 11 \cdot 98 + 6 \cdot 36 = 794$. Tính trực tiếp, $1 + 32 + 243 = 276$ và $1 + 64 + 729 = 794$.
:::
