---
title: "Độ đo ngoài mêtric"
source: content/N6-measure/13-hausdorff/02-haus-metric-outer.md
source_hash: "26e90d42"
translator: agent
reviewed_by: ""
---

Từ đây $(X, d)$ là một không gian mêtric. [[set-diameter|Đường kính]] của một tập khác rỗng $U \subseteq X$ là $\operatorname{diam} U = \sup\{ d(x, y) : x, y \in U \}$, và $\operatorname{diam} \varnothing = 0$. Khoảng cách giữa hai tập khác rỗng là $\operatorname{dist}(A, B) = \inf\{ d(a, b) : a \in A, b \in B \}$, và $\operatorname{dist}(x, B) = \operatorname{dist}(\{x\}, B)$.

Chương 3 dựng độ đo Lebesgue qua hai bước: một độ đo ngoài trên mọi tập con (@def:omeas-outer-measure), rồi phép thử của Carathéodory (@def:omeas-caratheodory). Ta làm như vậy với các tổng của @sec:haus-thin. Một độ đo của các tập trong một không gian mêtric không có ích gì nếu các tập Borel không qua được phép thử. Tính chất tiếp theo bảo đảm rằng chúng qua được.

::: definition def:haus-metric-outer (Độ đo ngoài mêtric)
Một độ đo ngoài $\mu^*$ trên một không gian mêtric $X$ là một **độ đo ngoài mêtric** nếu $\mu^*(A \cup B) = \mu^*(A) + \mu^*(B)$ với mọi tập khác rỗng $A, B \subseteq X$ có $\operatorname{dist}(A, B) > 0$.
:::

Độ đo đếm là một độ đo ngoài mêtric, vì nó cộng tính trên mọi cặp tập rời nhau. Trên một tập $X$ có ít nhất hai điểm, đặt $\mu^*(E) = 1$ với $E$ khác rỗng và $\mu^*(\varnothing) = 0$. Đây là một độ đo ngoài nhưng không phải độ đo ngoài mêtric: hai điểm $a \ne b$ cho $\mu^*(\{a, b\}) = 1 \ne 2$. Với tập thử $\{a, b\}$, không tập $A$ nào có $a \in A$ và $b \notin A$ qua được phép thử của Carathéodory. Vậy chỉ $\varnothing$ và $X$ là đo được.

::: theorem thm:haus-metric-borel (Carathéodory)
Cho $\mu^*$ là một độ đo ngoài mêtric trên một không gian mêtric $X$. Khi đó mọi tập Borel của $X$ đều $\mu^*$-đo được, và $\mu^*$ là một độ đo trên các tập Borel.
:::

::: proof
Theo @thm:omeas-caratheodory các tập đo được lập thành một σ-đại số, và $\mu^*$ là một độ đo trên σ-đại số đó. Vậy chỉ cần chứng minh rằng mỗi tập đóng $A$ là đo được. Như trong @fig:omeas-split, lấy một tập thử $E$ với $\mu^*(E) < \infty$. Đặt $E_k = \{ x \in E : \operatorname{dist}(x, A) \ge 1/k \}$. Khoảng cách từ nó tới $E \cap A$ ít nhất là $1/k$, nên
$$ \mu^*(E \cap A) + \mu^*(E_k) = \mu^*\big( (E \cap A) \cup E_k \big) \le \mu^*(E) . $$
Còn phải chứng minh $\mu^*(E_k) \to \mu^*(E \setminus A)$. Vì $A$ đóng, $\operatorname{dist}(x, A) > 0$ với $x \notin A$, nên $E \setminus A = E_k \cup \bigcup_{j \ge k} R_j$ với các vành $R_j = \{ x \in E \setminus A : \frac{1}{j+1} \le \operatorname{dist}(x, A) < \frac1j \}$. Nếu $j \ge i + 2$, $x \in R_i$ và $y \in R_j$, thì $d(x, y) \ge \operatorname{dist}(x, A) - \operatorname{dist}(y, A) \ge \frac{1}{i+1} - \frac{1}{i+2} > 0$. Vậy các vành có chỉ số chẵn cách nhau một khoảng dương, và $\sum_{i \le N} \mu^*(R_{2i}) = \mu^*(\bigcup_{i \le N} R_{2i}) \le \mu^*(E)$. Điều này cũng đúng với các chỉ số lẻ, nên $\sum_j \mu^*(R_j) \le 2 \mu^*(E) < \infty$. Khi đó $\mu^*(E \setminus A) \le \mu^*(E_k) + \sum_{j \ge k} \mu^*(R_j)$, và phần đuôi dần tới $0$.
:::

Đây là lời giải của @exr:omeas-metric-outer, vốn chỉ dùng các khoảng cách. @exr:haus-metric-converse chứng minh chiều ngược lại: nếu mọi tập đóng đều đo được, thì $\mu^*$ là độ đo ngoài mêtric.

::: check chk:haus-metric-outer
1. Tìm đường kính của hình vuông đơn vị trong $\mathbb{R}^2$, và khoảng cách giữa $[0, 1]$ và $[2, 3]$ trong $\mathbb{R}$.
2. Các tập $(0, 1)$ và $(1, 2)$ rời nhau. @def:haus-metric-outer có nói gì về chúng không?
3. Chứng minh của @thm:haus-metric-borel dùng việc $A$ đóng ở đâu?
:::
