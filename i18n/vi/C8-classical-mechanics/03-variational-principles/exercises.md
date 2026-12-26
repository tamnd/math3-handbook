---
title: "Bài tập"
source: content/C8-classical-mechanics/03-variational-principles/exercises.md
source_hash: "b836f8f1"
translator: agent
reviewed_by: ""
---

::: exercise exr:varp-lines {level=1}
Độ dài của một đồ thị $y(x)$, $a \le x \le b$, là $\int_a^b \sqrt{1 + y'^2} \, dx$. Viết phương trình Euler-Lagrange của nó, và chứng tỏ rằng các nghiệm $C^2$ là các hàm $y = mx + c$.
:::

::: exercise exr:varp-oscillator-equation {level=1}
Viết phương trình Euler-Lagrange của $L = \frac12 v^2 - \frac12 x^2$ và tích phân đầu @eq:varp-beltrami của nó. Với những $T > 0$ nào thì có một đường cong dừng với $x(0) = 0$ và $x(T) = 1$, và có bao nhiêu đường như vậy?
:::

::: exercise exr:varp-beltrami {level=1}
Chứng minh @prop:varp-beltrami. Trước hết hãy chứng minh đồng nhất thức @eq:varp-beltrami-identity.
:::

::: exercise exr:varp-total-derivative {level=1}
Cho $F(q, t)$ là $C^2$ trên $\mathbb{R}^n \times \mathbb{R}$, và cho $\tilde{L} = L + \sum_i \frac{\partial F}{\partial q^i} v^i + \frac{\partial F}{\partial t}$. Chứng tỏ rằng $L$ và $\tilde{L}$ có cùng các đường cong dừng. Đừng tính phương trình Euler-Lagrange.
:::

::: exercise exr:varp-catenary {level=2}
Rút ra @eq:varp-catenary từ phương trình Euler-Lagrange của $L = y\sqrt{1 + y'^2}$ với $y > 0$. Chứng tỏ rằng mọi nghiệm là một mẩu của một đường dây xích $y = c\cosh((x - x_0)/c)$ với $c > 0$.
:::

::: exercise exr:varp-half-circles {level=2}
Tìm mọi đường cong dừng $y(x) > 0$ của $\int \sqrt{1 + y'^2}\,/y \, dx$. Chứng tỏ rằng chúng là các cung của các đường tròn có tâm trên trục $x$.
:::

::: exercise exr:varp-fundamental {level=2}
Chứng minh @lem:varp-fundamental. Bắt đầu từ $f^i(t_0) \ne 0$ với một $i$ nào đó và một $t_0$ nào đó có $a < t_0 < b$, và dùng hàm bướu @eq:pou-bump-rn.
:::

::: exercise exr:varp-great-circles {level=2}
Một đường cong trên mặt cầu đơn vị được cho bởi kinh độ $\varphi(\theta)$ như một hàm của góc cực $\theta \in (0, \pi)$. Độ dài của nó là $\int \sqrt{1 + \sin^2\theta \, \varphi'^2} \, d\theta$. Chứng tỏ rằng các đường cong dừng nằm trên các mặt phẳng qua tâm.
:::

::: exercise exr:varp-tautochrone {level=2 source=huygens1673}
Một hạt cườm xuất phát từ trạng thái nghỉ tại tham số $\theta_0 \in [0, \pi)$ của đường xicloit $x = r(\theta - \sin\theta)$, $y = r(1 - \cos\theta)$. Chứng tỏ rằng nó đến điểm thấp nhất $\theta = \pi$ sau thời gian $\pi\sqrt{r/g}$, với mỗi $\theta_0$. Dùng phép thế $w = \cos(\theta/2)$.
:::

::: exercise exr:varp-snell {level=2}
Chứng minh @prop:varp-snell. Chứng tỏ rằng thời gian $T(x)$ lồi ngặt, và xét dấu của $T'(0)$ và $T'(d)$.
:::

::: exercise exr:varp-short-minimum {level=3}
Chứng minh @prop:varp-short-minimum. Với $k \ge 1$ cho $b_k = \frac2T\int_0^T h\sin\frac{k\pi t}{T} \, dt$.

1. Biểu diễn các hệ số cosin của $h'$ theo các $b_k$, và dùng bất đẳng thức Bessel (@prop:cip-bessel) cho $h'$.
2. Chứng tỏ rằng $\int_0^T h^2 \, dt = \frac T2\sum_k b_k^2$ bằng @cor:sw-trigonometric. Mở rộng $h$ thành một hàm lẻ có chu kỳ $2T$.
3. So sánh hai tổng, và xét ba trường hợp.
:::

::: exercise exr:varp-hamilton-principle {level=3}
Chứng minh @thm:varp-hamilton-principle. Cắt $[a, b]$ tại $a = t_0 < t_1 < \dots < t_k = b$ sao cho $\gamma$ đưa mỗi $[t_{i-1}, t_i]$ vào một miền bản đồ. Chứng tỏ rằng các số hạng biên tại $t_1, \dots, t_{k-1}$ triệt tiêu lẫn nhau, dù các bản đồ khác nhau.
:::

::: exercise exr:varp-jacobi-metric {level=3}
Chứng minh @thm:varp-jacobi-metric. Với một biến phân $\gamma_s$ đặt $A = \sqrt{2(E - U(\gamma_s))}$ và $B = \lvert\gamma_s'\rvert_g$. So sánh $\partial_s(AB)$ với $\partial_s\big(\frac12(A^2 + B^2)\big)$ tại $s = 0$.
:::

::: exercise exr:varp-isoperimetric-circle {level=3}
Cho $(x, y)$ là một đường cong $C^2$ kín chính quy có độ dài $\ell$ trong mặt phẳng, bắt đầu và kết thúc tại $P$. Diện tích có dấu của nó là $A = \oint y \, dx$, dương với một đường cong đơn chạy theo chiều kim đồng hồ (@prop:area-line-integral).

1. Cho đường cong là dừng đối với $A$ trong các đường cong kín qua $P$ có độ dài $\ell$. Chứng tỏ bằng @prop:varp-isoperimetric rằng nó là một đường tròn, chạy một hoặc nhiều lần.
2. Chứng minh $\ell^2 \ge 4\pi A$, với đẳng thức khi và chỉ khi đường cong là một đường tròn chạy một lần theo chiều kim đồng hồ. Cắt đường cong thành hai nửa có độ dài $\ell/2$, và dùng @prop:varp-semicircle cho mỗi nửa.
:::

::: exercise exr:varp-bernoulli {level=4 source=bernoulli1696}
Johann Bernoulli đặt ra bài toán đường đoản thời năm 1696. Năm 1697 ông công bố lời giải của mình bằng sự khúc xạ của ánh sáng [@bernoulli1697], và cách dựng của Newton xuất hiện không ghi tên [@newton1697].

1. Một môi trường có các lớp mỏng nằm ngang, và trong lớp tại độ sâu $y$ ánh sáng có tốc độ $\sqrt{2gy}$. Chứng tỏ rằng dọc theo một tia, $\sin\alpha/\sqrt y$ như nhau trong mọi lớp, trong đó $\alpha$ là góc với phương thẳng đứng. Với một tia trơn $y(x)$ trong giới hạn của các lớp mỏng, hãy suy ra $y(1 + y'^2) = 2r$ với một hằng số $r$.
2. Thế $y = r(1 - \cos\theta)$, và tìm ra rằng tia từ gốc tọa độ là một đường xicloit.
3. Newton vẽ một nhịp của một đường xicloit bất kỳ từ $A$ trên đường nằm ngang qua $A$. Đường thẳng $AB$ gặp nhịp này tại $Q$. Sau đó ông co giãn nhịp từ $A$ theo hệ số $AB/AQ$. Chứng minh rằng điều này cho đường đoản thời đến $B$.
4. Lập luận quang học không chứng minh phần nào của @prop:varp-brachistochrone?
:::

::: exercise exr:varp-euler {level=4 source=euler1744b}
Trong phụ lục thứ hai của cuốn sách của mình, Euler lấy một vật trong mặt phẳng có tốc độ $v$ chỉ phụ thuộc vào vị trí của nó, và ông làm cho $\int v \, ds$ nhỏ nhất [@euler1744b, Additamentum II]. Cho một khối lượng đơn vị chuyển động trong một trường xuyên tâm với $v(r) = \sqrt{2(E - U(r))} > 0$.

1. Viết tích phân cho một quỹ đạo $r(\theta)$. Chứng tỏ bằng @prop:varp-beltrami rằng $v\,r^2/\sqrt{r^2 + r'^2}$ không đổi trên các đường cong dừng.
2. Cho $P$ là khoảng cách từ tâm đến tiếp tuyến của quỹ đạo. Chứng tỏ rằng $vP$ không đổi. Đây là kết quả của Euler cho một lực xuyên tâm. So sánh nó với định luật diện tích.
3. Với $U = -1/r$ và một quỹ đạo mà trên đó $r' = 0$ chỉ tại các điểm cô lập, hãy tìm các quỹ đạo từ phần 1 bằng $u = 1/r$.
4. Euler nói rằng nguyên lý không đúng trong một môi trường có lực cản. Giả thiết nào không còn đúng? Dùng lực cản $-kv$ dọc theo đường đi.
:::

::: exercise exr:varp-compute {level=2 compute=true}
Lấy con lắc $q'' = -\sin q$ với $q(0) = 0$ và $q(2) = 1$.

1. Tìm một điểm dừng của tác dụng rời rạc bằng `DiscretePath` với $n = 20$ và $n = 200$. Cho biết $q(1)$ và vận tốc ban đầu $v_h = (q_1 - q_0)/h + \frac h2\sin q_0$.
2. Tìm vận tốc ban đầu của chuyển động bằng phương pháp bắn (@prop:bvp-shooting) với `Shoot`, và so sánh.
3. Chứng tỏ rằng chuyển động là đường cong duy nhất có tác dụng nhỏ nhất giữa hai đầu này.
:::

::: exercise exr:varp-lean-stationary {level=2 lean=true}
Chứng minh trong Lean rằng một cực tiểu của một phiếm hàm là dừng. Ở đây `S` là một hàm trên một không gian vectơ thực các đường cong, và `h` là một hướng. Mathlib có `IsLocalMin.hasDerivAt_eq_zero`.

```lean
example {E : Type*} [AddCommGroup E] [Module ℝ E]
    (S : E → ℝ) (q h : E) (d : ℝ)
    (hmin : IsLocalMin (fun s : ℝ => S (q + s • h)) 0)
    (hd : HasDerivAt (fun s : ℝ => S (q + s • h)) d 0) :
    d = 0 := by
  sorry
```
:::

::: lean exr:varp-lean-stationary
:::
