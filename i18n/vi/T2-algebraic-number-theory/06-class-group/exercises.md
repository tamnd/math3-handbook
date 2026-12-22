---
title: "Bài tập"
source: content/T2-algebraic-number-theory/06-class-group/exercises.md
source_hash: "bb341c75"
translator: agent
reviewed_by: ""
---


::: exercise exr:fcls-minus-7 {level=1}
Chứng tỏ rằng $\mathbb{Q}(\sqrt{-7})$ có số lớp $1$.
:::

::: exercise exr:fcls-minus-6 {level=1}
Chứng tỏ rằng $\mathbb{Q}(\sqrt{-6})$ có số lớp $2$. Cho cả hai nửa của chứng minh.
:::

::: exercise exr:fcls-minus-two {level=1}
Từ @thm:fcls-cubes, suy ra rằng $(\pm5, 3)$ là các nghiệm nguyên duy nhất của $x^2 + 2 = y^3$. So sánh chứng minh này với chứng minh của @prop:dio-mordell-minus-two.
:::

::: exercise exr:fcls-minus-163 {level=1}
Chứng tỏ rằng $M_K < 9$ với $K = \mathbb{Q}(\sqrt{-163})$, và rằng $h_K = 1$.
:::

::: exercise exr:fcls-generators {level=2}
Chứng minh @prop:fcls-generators.
:::

::: exercise exr:fcls-minus-21 {level=2}
Chứng tỏ rằng nhóm lớp của $\mathbb{Q}(\sqrt{-21})$ là $\mathbb{Z}/2 \times \mathbb{Z}/2$.
:::

::: exercise exr:fcls-minus-47 {level=2}
Cho $K = \mathbb{Q}(\sqrt{-47})$ và $\omega = \frac12(1 + \sqrt{-47})$. Dùng các số $\omega$ và $4 + \omega$ để chứng tỏ rằng $\operatorname{Cl}(K)$ là nhóm cyclic cấp $5$.
:::

::: exercise exr:fcls-minus-146 {level=2}
Trường $\mathbb{Q}(\sqrt{-146})$ có số lớp $16$. Tìm mọi nghiệm nguyên của $x^2 + 146 = y^3$.
:::

::: exercise exr:fcls-cbrt-2 {level=2}
Chứng tỏ rằng $\mathbb{Q}(\sqrt[3]{2})$ có số lớp $1$.
:::

::: exercise exr:fcls-sqrt-82 {level=2}
Cho $K = \mathbb{Q}(\sqrt{82})$ và $\mathfrak{p}_3 = (3, 1 + \sqrt{82})$.

1. Dùng các số $1 + \sqrt{82}$ và $10 + \sqrt{82}$ để chứng tỏ rằng $[\mathfrak{p}_3]$ sinh ra $\operatorname{Cl}(K)$ và rằng $[\mathfrak{p}_3]^4 = 1$.
2. Dùng phần tử khả nghịch $9 + \sqrt{82}$ và @lem:fcls-real-generator để chứng tỏ rằng cấp của $[\mathfrak{p}_3]$ là $4$.
3. Vì sao không đồng dư nào cho chuẩn $\pm9$ chứng minh được phần 2?
:::

::: exercise exr:fcls-hurwitz {level=3}
Chứng minh @lem:fcls-hurwitz với giá trị của $T$ trong @eq:fcls-hurwitz-constant.
:::

::: exercise exr:fcls-all-principal {level=3}
Chứng minh @cor:fcls-all-principal. Viết $\operatorname{Cl}(K)$ thành một tích các nhóm cyclic, và lấy một căn cho mỗi nhân tử.
:::

::: exercise exr:fcls-fails-26 {level=3}
Cho $d = 26 = 3 \cdot 3^2 - 1$.

1. Tính các nghiệm của $x^2 + 26 = y^3$ mà @eq:fcls-cubes-solution cho.
2. Cặp $(1, 3)$ là một nghiệm khác. Giả thiết nào của @thm:fcls-cubes không đúng, và câu nào của chứng minh là sai với cặp này?
3. Cho $d > 1$ không có nhân tử bình phương với $d \not\equiv 3 \pmod 4$. Chứng tỏ rằng mỗi nghiệm nguyên của $x^2 + d = y^3$ không được cho bởi @eq:fcls-cubes-solution cho một lớp có cấp $3$ trong $\operatorname{Cl}(\mathbb{Q}(\sqrt{-d}))$.
:::

::: exercise exr:fcls-zeta-11 {level=3}
Cho $K = \mathbb{Q}(\zeta)$ với $\zeta = \zeta_{11}$. Cận Minkowski của nó là $58.96\ldots$.

1. Chứng tỏ rằng các iđêan nguyên tố có chuẩn nhiều nhất là $58$ là $(1 - \zeta)$ và mười iđêan nguyên tố trên $23$.
2. Chứng tỏ rằng $1 + \zeta + \zeta^3$ có chuẩn $23$.
3. Chứng tỏ rằng $h_K = 1$.
:::

::: exercise exr:fcls-nagell {level=3 source=nagell1922}
Cho $m \geq 2$, cho $D = 2^{m+2} - 1$ không có nhân tử bình phương, và cho $K = \mathbb{Q}(\sqrt{-D})$.

1. Chứng tỏ rằng $\alpha = \frac12(1 + \sqrt{-D})$ là một số nguyên của $K$ có chuẩn $2^m$, và rằng $(\alpha) = \mathfrak{p}^m$ với một iđêan nguyên tố $\mathfrak{p}$ trên $2$.
2. Chứng tỏ rằng $[\mathfrak{p}]$ có cấp $m$ trong $\operatorname{Cl}(K)$.
3. Đọc ra một cận dưới cho các số lớp của các trường với $m = 2, 3, 5$, và so sánh với các giá trị đúng $2$, $3$, $5$.
:::

::: exercise exr:fcls-cohen-lenstra {level=4 source=cohenlenstra1984}
Cohen và Lenstra đặt giả thuyết rằng với một số nguyên tố lẻ $p$, tỉ lệ của các trường bậc hai ảo có $p \mid h_K$, xếp theo $\lvert d_K\rvert$, tiến tới
$$ c_p = 1 - \prod_{k=1}^\infty\Bigl( 1 - \frac{1}{p^k} \Bigr) . $$
Chưa có trường hợp nào của giả thuyết này được chứng minh.

1. Chứng tỏ rằng $\frac1p < c_p < \frac{1}{p - 1}$, và tính $c_3$, $c_5$ và $c_7$ đến ba chữ số thập phân.
2. Tính các tỉ lệ thực sự với $\lvert d_K\rvert < 10^3$ và $\lvert d_K\rvert < 10^4$, và so sánh.
3. Số nguyên tố $2$ bị để ra ngoài là có lý do. Chứng tỏ rằng với một trường bậc hai ảo $K$, số $h_K$ là chẵn nếu có ít nhất hai số nguyên tố chia hết $d_K$.
:::

::: exercise exr:fcls-compute {level=2 compute=true}
Viết một chương trình cho @alg:fcls-class-group. Tính các nhóm lớp của mọi trường bậc hai $\mathbb{Q}(\sqrt d)$ với $d$ không có nhân tử bình phương và $\lvert d\rvert \leq 200$. Những nhóm nào trong số đó không cyclic? Kiểm tra các cấp bằng một cách thứ hai.
:::

::: exercise exr:fcls-lean {level=2 lean=true}
Chứng minh trong Lean rằng iđêan $(2, 1 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ không phải là iđêan chính. Trong Mathlib, vành này là `ℤ√(-5)`, một phần tử là một cặp số nguyên, và `Zsqrtd.norm_mul` nói rằng chuẩn có tính nhân.

```lean
import Mathlib.NumberTheory.Zsqrtd.Basic
import Mathlib.RingTheory.PrincipalIdealDomain

example : ¬ (Ideal.span {(2 : ℤ√(-5)), ⟨1, 1⟩}).IsPrincipal := by
  sorry
```
:::
