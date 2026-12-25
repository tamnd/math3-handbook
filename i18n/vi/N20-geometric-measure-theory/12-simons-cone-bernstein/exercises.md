---
title: "Bài tập"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/exercises.md
source_hash: "80816cde"
translator: agent
reviewed_by: ""
---

Các siêu mặt thuộc lớp $C^\infty$ với một trường pháp tuyến đơn vị, như trong Mục 12.2, và $r$ là khoảng cách từ $0$.

::: exercise exr:scon-torus-cone {level=1}
Tìm diện tích phần của nón $\{ \lvert x \rvert = \lvert y \rvert \} \subset \mathbb{R}^2 \times \mathbb{R}^2$ nằm trong hình cầu đơn vị.
:::

::: exercise exr:scon-cylinder-sphere {level=1}
Tìm $H$ và $\lvert A \rvert^2$ cho mặt cầu bán kính $R$ trong $\mathbb{R}^n$ và cho mặt trụ $S^p \times \mathbb{R}^{q}$ với một mặt cầu bán kính $R$, trong đó $p + q = n - 1$.
:::

::: exercise exr:scon-plane {level=1}
Cho $M$ là mặt phẳng $\mathbb{R}^2 \times \{0\}$ trong $\mathbb{R}^3$, và đặt $\varphi = (1 - \lvert x \rvert^2)^2$ với $\lvert x \rvert < 1$, $\varphi = 0$ ở những nơi khác. Tìm $Q(\varphi)$. So sánh nó với đạo hàm bậc hai của diện tích của đồ thị của $t \varphi$.
:::

::: exercise exr:scon-diagonal-cost {level=1}
Tìm chi phí của đường chéo từ $(1,1)$ tới $0$ và của đoạn thẳng từ $(1, 1)$ tới $(1, 0)$ với mỗi $k \ge 1$. Đường nào rẻ hơn?
:::

::: exercise exr:scon-catenoid-unstable {level=2}
Mặt dây xích là mặt $(\cosh t \cos \alpha, \cosh t \sin \alpha, t)$ trong $\mathbb{R}^3$. Chứng minh rằng $\lvert A \rvert^2 = 2 / \cosh^4 t$, và rằng mặt dây xích là cực tiểu và không ổn định.
:::

::: exercise exr:scon-graphs-stable {level=2}
Cho $M$ là một siêu mặt cực tiểu, trên đó có một hàm $w > 0$ thuộc lớp $C^2$ thỏa mãn $\Delta w + \lvert A \rvert^2 w = 0$. Chứng minh rằng $M$ ổn định. Suy ra rằng đồ thị của một nghiệm của phương trình mặt cực tiểu trên một tập mở là ổn định. Gợi ý: viết $\varphi = w \eta$.
:::

::: exercise exr:scon-product-cone {level=2}
Cho $p, q \ge 1$ và $a, b > 0$ với $a^2 + b^2 = 1$. Với những $a$, $b$ nào thì nón trên $S^p(a) \times S^q(b)$ trong $\mathbb{R}^{p+1} \times \mathbb{R}^{q+1}$ là cực tiểu ở ngoài đỉnh của nó? Ở đây $S^p(a)$ là mặt cầu bán kính $a$.
:::

::: exercise exr:scon-product-curvature {level=2}
Chứng minh rằng $\lvert A \rvert^2 = \frac{p + q}{r^2}$ trên nón cực tiểu của @exr:scon-product-cone.
:::

::: exercise exr:scon-seven {level=2}
Những nón nào trong các nón cực tiểu trên $S^p \times S^q$ với $p + q = 6$ là ổn định? Câu trả lời có cho thấy những nón nào trong số đó có diện tích nhỏ nhất không?
:::

::: exercise exr:scon-hardy {level=2}
Cho $n > 3$, và cho $M \subset \mathbb{R}^n$ là một nón như trong @prop:scon-cone-stability. Chứng minh rằng $\int_M \frac{\varphi^2}{r^2} \le \frac{4}{(n-3)^2} \int_M \lvert \nabla \varphi \rvert^2$ với $\varphi \in C_c^1(M)$. Chứng minh rằng không thể có hằng số nào nhỏ hơn, và rằng dấu bằng chỉ xảy ra với $\varphi = 0$. Lũy thừa nào của $r$ ứng với hằng số này?
:::

::: exercise exr:scon-catenoid-identity {level=2}
Chứng minh rằng $\lvert \nabla A \rvert^2 = 2 \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2$ trên một mặt cực tiểu trong $\mathbb{R}^3$ ở nơi $A \ne 0$. Sau đó thử @thm:scon-simons-identity trên mặt dây xích.
:::

::: exercise exr:scon-log-cutoff {level=2}
Chứng minh định lý Bernstein với $m = 2$ mà không dùng nón: hãy dùng tính ổn định của đồ thị, cận cho diện tích trong @prop:mnsr-density, và hàm $\varphi$ với $\varphi = 1$ khi $r \le R$, $\varphi = 2 - \frac{\log r}{\log R}$ khi $R \le r \le R^2$ và $\varphi = 0$ khi $r \ge R^2$.
:::

::: exercise exr:scon-least-cost {level=2 compute=true}
Tính chi phí nhỏ nhất của một đường đi từ $(1, 1)$ tới một trục với $k = 1, 2, 3$ trên các lưới có $N = 20$, $40$ và $80$. Khoảng cách tới giá trị thu được từ phương trình của đường cong lớn đến mức nào?
:::

::: exercise exr:scon-field-three {level=2}
Chứng minh rằng với $k = 3$, vế phải của @eq:scon-divergence-field là $3 (u^2 - v^2)^3 (u^2 + v^2)$. Ở gần nón, $\operatorname{div} \xi$ có dáng điệu như thế nào?
:::

::: exercise exr:scon-exponents {level=3}
Cho $n \ge 2$ là một số thực. Chứng minh rằng có các số $a > \frac{5-n}{2} > b$ với $a^2 < 2$ và $b^2 < 2$ khi và chỉ khi $\lvert n - 5 \rvert < 2 \sqrt2$. Chứng minh rằng điều này tương đương với $n - 2 > \frac{(n-3)^2}{4}$.
:::

::: exercise exr:scon-field-fails {level=3}
Cho $k = 2$. Tại những điểm nào $\operatorname{div} \xi$ trong @lem:scon-subcalibration có dấu sai? Một trường khác có thể sửa được chứng minh không?
:::

::: exercise exr:scon-lean {level=3 lean=true}
Chứng minh trong Lean rằng $n - 2 > \frac{(n-3)^2}{4}$ với số thực $n$ thỏa mãn $3 \le n \le 7$, và rằng điều này sai với $n = 8$.
:::

::: exercise exr:scon-ssy {level=4 source=schoensimonyau1975}
Cho $M \subset \mathbb{R}^n$ là một siêu mặt cực tiểu ổn định, $n \ge 3$.

1. Chứng minh rằng $\lvert \nabla A \rvert^2 \ge \bigl( 1 + \frac{2}{n-1} \bigr) \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2$ ở nơi $A \ne 0$.
2. Chứng minh rằng $\int_M \lvert A \rvert^4 \zeta^4 \le C \int_M \lvert \nabla \zeta \rvert^4$ với mọi $\zeta \in C_c^1(M)$ có $\zeta \ge 0$, trong đó $C$ chỉ phụ thuộc vào $n$.
3. Cho $n = 3$ hoặc $n = 4$, cho $M$ là đóng trong $\mathbb{R}^n$ và $\mathcal{H}^{n-1}(M \cap B(0, R)) \le C R^{n-1}$ với mọi $R \ge 1$. Chứng minh rằng mỗi thành phần liên thông của $M$ là một siêu phẳng.
:::

## Cùng trao đổi

1. Nón có diện tích nhỏ nhất trong $\mathbb{R}^8$ nhưng không có diện tích nhỏ nhất trong $\mathbb{R}^6$. Điều gì trở nên đắt hơn ở gần đỉnh khi số chiều tăng lên?
2. Chứng minh của @thm:scon-simons cần một trường, còn chứng minh của @thm:scon-regularity cần một chuỗi dài các định lý. Vì sao chứng minh rằng một mặt có diện tích nhỏ nhất lại dễ hơn chứng minh rằng mọi mặt như vậy đều trơn?
3. Một máy tính tìm thấy rằng không đường cong nào trong một lớp lớn thắng được đường chéo. Bạn cần những gì để biến điều này thành một chứng minh?

Dự án: lập một bảng các nón trên $S^p \times S^q$ với $2 \le p + q \le 7$. Tính chi phí của tia thẳng và chi phí nhỏ nhất với trọng số $u^p v^q$, và đánh dấu những nón nào qua được phép thử tính ổn định.
