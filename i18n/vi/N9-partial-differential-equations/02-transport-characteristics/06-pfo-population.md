---
title: "Một quần thể có cấu trúc tuổi"
source: content/N9-partial-differential-equations/02-transport-characteristics/06-pfo-population.md
source_hash: "f21720c9"
translator: agent
reviewed_by: ""
---

Cho $u(a, t)$ là mật độ của một quần thể theo tuổi: $\int_{a_1}^{a_2} u(a, t) \, da$ là số cá thể có tuổi giữa $a_1$ và $a_2$ vào thời điểm $t$. Sau một năm, mọi cá thể còn sống đều già thêm một tuổi. Vậy mật độ được mang dọc theo trục tuổi với tốc độ $1$. Nếu các cá thể ở tuổi $a$ chết với tốc độ $\mu(a)$ thì
$$ u_t + u_a = -\mu(a) u , \qquad a > 0 , \; t > 0 . $$ {#eq:pfo-age}
Tại thời điểm $0$, mật độ $u(a, 0) = g(a)$ đã biết. Có một biên thứ hai, tại tuổi $a = 0$. Các cá thể đi vào qua biên đó bằng sự sinh ra, và số lượt sinh phụ thuộc vào chính quần thể:
$$ u(0, t) = \int_0^\infty \beta(a) u(a, t) \, da , $$ {#eq:pfo-births}
trong đó $\beta(a)$ là tốc độ sinh của một cá thể ở tuổi $a$.

Các đường đặc trưng là các đường thẳng $a - t = \text{const}$, tức là các đường đời của các cá thể. @fig:pfo-ages cho thấy chúng xuất phát trên hai trục khác nhau. Một đường nằm trên đường chéo thuộc về một cá thể sinh ra sau thời điểm $0$, và một đường nằm dưới đường chéo thuộc về một cá thể đã sống vào thời điểm $0$. Dọc theo mỗi đường, $z' = -\mu(a)z$. Đặt
$$ S(a) = \exp \Big( -\int_0^a \mu(s) \, ds \Big) , $$
là tỉ lệ cá thể mới sinh sống đến tuổi $a$.

::: figure fig:pfo-ages {fig=n9-pfo-ages width=0.7}
Các đường đời trong mặt phẳng $(a, t)$. Dưới đường chéo $a = t$, chúng xuất phát từ quần thể ban đầu tại $t = 0$. Trên đường chéo, chúng xuất phát từ các lượt sinh tại $a = 0$. Mỗi đường là tập các cá thể có cùng một thời điểm sinh $t - a$.
:::

::: proposition prop:pfo-population (Tuổi và tăng trưởng) {lean="none: Mathlib has no solution of the age-structured population model with the renewal equation"}
Cho $\mu, \beta \colon [0, \infty) \to [0, \infty)$, với $\mu$ liên tục. Cho $\beta$ bị chặn và liên tục từng khúc, bằng không ngoài một đoạn $[0, A]$ nào đó, với $\int \beta > 0$.

1. Cho $u$ là một nghiệm $C^1$ của @eq:pfo-age trên $[0, \infty) \times [0, \infty)$ với $u(a, 0) = g(a)$, và đặt $B(t) = u(0, t)$. Khi đó
$$ u(a, t) = \begin{cases} g(a - t) \, \dfrac{S(a)}{S(a - t)} & \text{nếu } a \ge t , \\ B(t - a) \, S(a) & \text{nếu } a < t . \end{cases} $$ {#eq:pfo-age-solution}
2. Cho $r \in \mathbb{R}$, và cho $w \in C^1([0, \infty))$ với $w(0) = 1$. Hàm $e^{rt}w(a)$ thỏa mãn @eq:pfo-age và @eq:pfo-births khi và chỉ khi $w(a) = e^{-ra}S(a)$ và
$$ \int_0^\infty e^{-ra} \beta(a) S(a) \, da = 1 . $$ {#eq:pfo-lotka}
3. Phương trình @eq:pfo-lotka có đúng một nghiệm thực $r_0$. Nghiệm này dương, bằng không hay âm tùy theo $R_0 - 1$ dương, bằng không hay âm, trong đó $R_0 = \int_0^\infty \beta(a) S(a) \, da$.
4. Đặt $w_0(a) = e^{-r_0 a} S(a)$. Giả sử $u$ như trong phần 1 và thỏa mãn @eq:pfo-births, và $c_1 w_0 \le g \le c_2 w_0$ với các hằng số $0 \le c_1 \le c_2$. Khi đó $c_1 e^{r_0 t}w_0(a) \le u(a, t) \le c_2 e^{r_0 t}w_0(a)$ với mọi $a, t \ge 0$.
:::

::: proof
Phần 1. Dọc theo một đường đời, hàm $z(s) = u(a_0 + s, t_0 + s)$ thỏa mãn $z' = -\mu(a_0 + s)z$, nên $z(s) = z(0) \frac{S(a_0 + s)}{S(a_0)}$. Với $a \ge t$, lấy $(a_0, t_0) = (a - t, 0)$ và $s = t$. Với $a < t$, lấy $(a_0, t_0) = (0, t - a)$ và $s = a$, rồi dùng $S(0) = 1$.

Phần 2. Với $u = e^{rt} w(a)$, phương trình @eq:pfo-age trở thành $w' = -(r + \mu(a))w$. Với $w(0) = 1$, nghiệm của nó là $w = e^{-ra}S(a)$. Khi đó @eq:pfo-births chia cho $e^{rt}$ chính là @eq:pfo-lotka.

Phần 3 và 4 là @exr:pfo-population.
:::

Số $R_0$ là số lượt sinh trung bình của một cá thể mới sinh trong suốt cuộc đời của nó. Phần 4 nói rằng quần thể tăng như $e^{r_0 t}$ khi nó xuất phát giữa hai bội dương của $w_0$. Vậy tốc độ tăng trưởng đến từ một phương trình duy nhất @eq:pfo-lotka cho một số, và ta không phải giải @eq:pfo-age.

::: example ex:pfo-constant-death (Tốc độ chết không đổi)
Cho $\mu > 0$ là hằng, nên $S(a) = e^{-\mu a}$. Trước hết cho $\beta = \beta_0$ là hằng ở mọi tuổi. Hàm $\beta$ này không bằng không ở các tuổi lớn, nhưng tích phân trong @eq:pfo-lotka hội tụ khi $r > -\mu$, và phương trình có dạng $\frac{\beta_0}{r + \mu} = 1$. Vậy $r_0 = \beta_0 - \mu$, tức là sinh trừ chết.

Bây giờ cho sự sinh chỉ xảy ra giữa tuổi $15$ và $45$, với $\beta = 0.1$ mỗi năm trong khoảng đó, và cho $\mu = 0.01$ mỗi năm. Khi đó
$$ R_0 = 0.1 \, \frac{e^{-0.15} - e^{-0.45}}{0.01} = 2.2308 . $$
Một lượt sinh kéo theo hơn hai lượt sinh, nhưng chỉ sau khoảng $30$ năm. Với $\sigma = r + 0.01$, phương trình @eq:pfo-lotka là $0.1 (e^{-15\sigma} - e^{-45\sigma}) = \sigma$. Nghiệm dương của nó là $\sigma = 0.03845$, nên $r_0 = 0.0284$. Quần thể tăng theo thừa số $e^{r_0} = 1.0289$ mỗi năm, và nó tăng gấp đôi sau $\frac{\log 2}{r_0} = 24.4$ năm.
:::

Hai công thức trong @eq:pfo-age-solution phải khớp với nhau trên đường chéo $a = t$. Một nghiệm $C^1$ có $g(0) = B(0)$, nên $g(0) = \int \beta g$. Nó cũng cần $g'(0) + \mu(0)g(0) = \int \beta(a) \big( g'(a) + \mu(a)g(a) \big) \, da$. Điều kiện này đến từ @eq:pfo-age tại $(0, 0)$ và đạo hàm của @eq:pfo-births tại $t = 0$. Nếu quần thể ban đầu không thỏa mãn điều kiện thứ nhất, $u$ có bước nhảy qua đường chéo, và bước nhảy đi lên dọc theo đường đời của cá thể mới sinh đầu tiên. Mục tiếp theo nói một hàm như vậy vẫn là nghiệm theo nghĩa nào, cho phương trình $u_t + b \cdot \nabla u = 0$ trên toàn không gian.

::: check chk:pfo-population
1. Cho $\mu = 0$ và không có ai sinh ra sau $t = 0$. Hỏi $u(a, t)$ bằng bao nhiêu?
2. Cho $\mu$ là hằng và $\beta = \beta_0$ ở mọi tuổi, và cho tổng $P(t) = \int_0^\infty u \, da$ hữu hạn. Lấy tích phân @eq:pfo-age theo $a$, với một nghiệm có $u \to 0$ khi $a \to \infty$ và có các tích phân lấy đạo hàm được, rồi tìm $P(t)$.
3. Tốc độ sinh $\beta$ tăng gấp đôi ở mọi tuổi. Hỏi $r_0$ có tăng gấp đôi không?
:::
