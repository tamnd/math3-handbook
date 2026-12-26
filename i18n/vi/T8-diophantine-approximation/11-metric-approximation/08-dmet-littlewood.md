---
title: "Các câu hỏi về tích"
source: content/T8-diophantine-approximation/11-metric-approximation/08-dmet-littlewood.md
source_hash: "d4a2f30e"
translator: agent
reviewed_by: ""
---

Với hai số $\alpha$ và $\beta$, định lý Dirichlet làm cho cả $\lVert q\alpha\rVert$ và $\lVert q\beta\rVert$ nhỏ hơn $q^{-1/2}$ với vô hạn $q$. Khi đó $q\lVert q\alpha\rVert\lVert q\beta\rVert < 1$. Tích này có thể nhỏ tùy ý không?

**Giả thuyết Littlewood** nói là có: với mọi số thực $\alpha$ và $\beta$, ta có
$$ \liminf_{q\to\infty}q\,\lVert q\alpha\rVert\,\lVert q\beta\rVert = 0 . $$ {#eq:dmet-littlewood}
Tính đến ngày 2026-12-25, trong các tài liệu đã qua phản biện mà ta biết, chưa có chứng minh và cũng chưa có phản ví dụ. Nếu $\alpha$ không xấp xỉ kém, thì @eq:dmet-littlewood đúng với mọi $\beta$, vì $q\lVert q\alpha\rVert$ có giới hạn dưới $0$. Vậy giả thuyết đúng với hầu mọi cặp, và chỉ các cặp số xấp xỉ kém là đáng kể (@exr:dmet-littlewood-half).

Với $\alpha = \sqrt2$ và $\beta = \sqrt3$, tích có một giá trị nhỏ nhất mới tại $q = 1, 4, 7, 12, 15, 41$ và $10864$. Tại $q = 41$, nó là $0.0099\ldots$, và tại $q = 10864$, nó là $0.0046\ldots$. Không có $q \leq 200000$ nào khác cho giá trị nhỏ hơn.

::: theorem thm:dmet-littlewood-exceptions (Einsiedler, Katok và Lindenstrauss, phát biểu mà không chứng minh) {lean="none: the proof is not in Mathlib"}
Tập các cặp $(\alpha, \beta) \in \mathbb{R}^2$ mà với chúng @eq:dmet-littlewood sai có số chiều Hausdorff $0$.
:::

Chứng minh năm 2006 [@einsiedlerkatoklindenstrauss2006] bàn về các độ đo trên không gian các dàn $SL(3, \mathbb{R})/SL(3, \mathbb{Z})$ bất biến qua mọi ma trận đường chéo. Hãy so sánh với @thm:dmet-winning-dimension: các số xấp xỉ kém tạo thành một tập có số chiều $1$, nên có nhiều cặp số như vậy. Gần như mọi cặp này thỏa mãn giả thuyết.

## Các trọng số

Cho $i, j > 0$ với $i + j = 1$. Gọi $\mathrm{Bad}(i, j)$ là tập các cặp $(\alpha, \beta)$ có một số $c > 0$ sao cho
$$ \max\bigl(\lVert q\alpha\rVert^{1/i}, \lVert q\beta\rVert^{1/j}\bigr) \geq \frac cq \quad \text{với mọi } q \geq 1 . $$ {#eq:dmet-weights}
Với $i = j = \frac12$, đây là các vectơ xấp xỉ kém của mặt phẳng. Schmidt phỏng đoán rằng $\mathrm{Bad}(\frac13, \frac23)$ và $\mathrm{Bad}(\frac23, \frac13)$ có một điểm chung. Nếu chúng không có điểm chung nào, thì giả thuyết Littlewood sẽ đúng.

::: proposition prop:dmet-weights (Một phản ví dụ nằm trong mọi tập) {lean="none: Mathlib has no weighted sets of this kind"}
Nếu $\liminf_{q\to\infty}q\lVert q\alpha\rVert\lVert q\beta\rVert > 0$, thì $(\alpha, \beta) \in \mathrm{Bad}(i, j)$ với mọi $i, j > 0$ có $i + j = 1$.
:::

::: proof
Không có $\lVert q\alpha\rVert$ hay $\lVert q\beta\rVert$ nào là $0$, vì nếu có thì tích sẽ là $0$ với mọi bội của $q$. Vậy có $c > 0$ với $q\lVert q\alpha\rVert\lVert q\beta\rVert \geq c$ với mọi $q \geq 1$. Nếu $\lVert q\alpha\rVert < (\frac cq)^i$ và $\lVert q\beta\rVert < (\frac cq)^j$, thì tích $\lVert q\alpha\rVert\lVert q\beta\rVert$ sẽ nhỏ hơn $\frac cq$, một mâu thuẫn.
:::

::: theorem thm:dmet-schmidt-weights (Badziahin, Pollington và Velani, phát biểu mà không chứng minh) {lean="none: the proof is not in Mathlib"}
Với hữu hạn cặp trọng số $(i_1, j_1), \dots, (i_k, j_k)$, các tập $\mathrm{Bad}(i_1, j_1), \dots, \mathrm{Bad}(i_k, j_k)$ có giao với số chiều Hausdorff $2$.
:::

Kết quả này là từ năm 2011 [@badziahinpollingtonvelani2011]. Vậy con đường này đến một chứng minh của giả thuyết Littlewood đã khép lại.

## Các số trên một đường cong

Trong @thm:dmet-groshev, mọi phần tử của $A$ được chọn tự do. Nếu chúng phụ thuộc vào nhau, chẳng hạn nếu điểm là $(\xi, \xi^2, \dots, \xi^n)$, thì độ đo của đường cong trong $\mathbb{R}^n$ là $0$, và định lý không nói gì.

::: theorem thm:dmet-curve (Kleinbock và Margulis, phát biểu mà không chứng minh) {lean="none: the proof is not in Mathlib"}
Cho $n \geq 1$ và $\varepsilon > 0$. Với hầu mọi số thực $\xi$, chỉ hữu hạn $q \geq 1$ thỏa mãn $\prod_{i=1}^n\lVert q\xi^i\rVert < q^{-1-\varepsilon}$.
:::

Với $\max_i\lVert q\xi^i\rVert < q^{-1/n-\varepsilon}$, đây là một bài toán của Mahler, và Sprindžuk đã giải nó [@sprindzuk1969]. Kleinbock và Margulis chứng minh phát biểu với tích vào năm 1998, cho một lớp rộng các đường cong và mặt [@kleinbockmargulis1998].

::: check chk:dmet-littlewood
1. Chứng minh @eq:dmet-littlewood với $\alpha = \beta$.
2. Cặp $(\sqrt2, 0)$ có thuộc một $\mathrm{Bad}(i, j)$ nào đó không?
3. @thm:dmet-curve nói gì với $n = 1$, và kết quả nào của chương này chứng minh điều đó?
:::
