---
title: Bổ đề trao đổi
source: content/A1-linear-algebra/05-dimension/02-exchange.md
source_hash: "c68c4ca4"
translator: agent
reviewed_by: ""
---

Một danh sách độc lập và một hệ sinh kéo về hai phía ngược nhau. Một danh sách độc lập không thể quá dài, vì hơn $m$ vectơ của $\mathbb{R}^m$ thì phụ thuộc. Một hệ sinh không thể quá ngắn, vì một vectơ chỉ sinh ra một đường thẳng. Bổ đề trao đổi nói rằng trong mọi không gian vectơ, các danh sách độc lập không bao giờ dài hơn các hệ sinh.

::: theorem thm:exchange (Bổ đề trao đổi)
Cho $\mathbf{u}_1, \dots, \mathbf{u}_m$ là các vectơ độc lập tuyến tính nằm trong $\operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_n)$. Khi đó $m \le n$.
:::

::: proof
Mỗi $\mathbf{u}_j$ là một tổ hợp của các $\mathbf{w}_i$. Viết
$$ \mathbf{u}_j = a_{1j}\mathbf{w}_1 + a_{2j}\mathbf{w}_2 + \dots + a_{nj}\mathbf{w}_n \qquad (j = 1, \dots, m), $$
và gọi $A$ là ma trận cỡ $n \times m$ có các phần tử $a_{ij}$. Giả sử $m > n$. Khi đó $A$ có nhiều cột hơn hàng, và theo @cor:more-unknowns có một $\mathbf{c}$ khác không trong $\mathbb{R}^m$ với $A\mathbf{c} = \mathbf{0}$. Với $\mathbf{c}$ này,
$$ c_1\mathbf{u}_1 + \dots + c_m\mathbf{u}_m = \sum_{j=1}^{m} c_j \sum_{i=1}^{n} a_{ij}\mathbf{w}_i = \sum_{i=1}^{n} \Bigl( \sum_{j=1}^{m} a_{ij}c_j \Bigr) \mathbf{w}_i = \sum_{i=1}^{n} (A\mathbf{c})_i \, \mathbf{w}_i = \mathbf{0} . $$
Đây là một phụ thuộc giữa các $\mathbf{u}_j$, với các hệ số $c_j$ không đồng thời bằng 0. Điều này mâu thuẫn với tính độc lập của chúng, nên $m \le n$.
:::

Chứng minh không đòi hỏi các $\mathbf{w}_i$ độc lập, và cũng không đòi hỏi không gian là $\mathbb{R}^n$. Nó đưa câu hỏi về một hệ thuần nhất gồm $n$ phương trình, mỗi phương trình ứng với một $\mathbf{w}_i$, và $m$ ẩn, mỗi ẩn ứng với một $\mathbf{u}_j$. Ma trận $A$ có thể không duy nhất khi các $\mathbf{w}_i$ phụ thuộc, nhưng chọn $A$ nào cũng được.

::: example ex:exchange-uses (Ba ứng dụng của bổ đề)
1. Mọi $n + 1$ vectơ của $\mathbb{R}^n$ đều phụ thuộc, vì $\mathbf{e}_1, \dots, \mathbf{e}_n$ sinh ra $\mathbb{R}^n$. Đây lại chính là @cor:more-unknowns.
2. Các đa thức $1, x, \dots, x^n$ sinh ra $\mathcal{P}_n$. Do đó mọi $n + 2$ đa thức bậc không quá $n$ đều phụ thuộc. Chẳng hạn, $1 + x$, $x - x^2$, $x^2$ và $5$ phụ thuộc trong $\mathcal{P}_2$, và ta biết điều đó mà không cần tính toán gì.
3. Không có danh sách $n$ vectơ nào sinh ra $\mathcal{P}$. Các đơn thức $1, x, \dots, x^n$, gồm $n + 1$ vectơ, độc lập (@ex:independent-polynomials), nên chúng không thể nằm trong bao tuyến tính của $n$ vectơ.
:::

## Phép trao đổi của Steinitz

Bổ đề mang tên từ một chứng minh cũ hơn, do Ernst Steinitz công bố năm 1913 [@steinitz1913]. Chứng minh đó đưa lần lượt từng vectơ $\mathbf{u}_j$ vào hệ sinh, và ở mỗi bước đưa một vectơ $\mathbf{w}_i$ ra, để danh sách giữ nguyên độ dài và vẫn sinh ra không gian. Mỗi bước dựa trên một tính chất.

Cho $\mathbf{w}_1, \dots, \mathbf{w}_n$ sinh ra không gian $W$, và cho $\mathbf{u} = b_1\mathbf{w}_1 + \dots + b_n\mathbf{w}_n$ với $b_k \neq 0$. Thay $\mathbf{w}_k$ bởi $\mathbf{u}$. Danh sách mới vẫn sinh ra $W$, vì
$$ \mathbf{w}_k = \frac{1}{b_k}\Bigl( \mathbf{u} - \sum_{i \neq k} b_i\mathbf{w}_i \Bigr) $$
thuộc bao tuyến tính của danh sách mới, nên theo @eq:span-extra bao tuyến tính không đổi. @fig:exchange-step vẽ một bước như vậy trong $\mathbb{R}^3$.

::: figure fig:exchange-step {fig=a1-exchange-step width=0.9}
Một bước trao đổi. (a) Các vectơ $\mathbf{w}_1$ và $\mathbf{w}_2$ sinh ra mặt phẳng $W$, và $\mathbf{u} = \mathbf{w}_1 + \mathbf{w}_2$ nằm trong đó. (b) Hệ số của $\mathbf{w}_1$ khác 0, nên $\mathbf{u}$ thế chỗ $\mathbf{w}_1$, và $\mathbf{u}$, $\mathbf{w}_2$ sinh ra cùng mặt phẳng đó.
:::

Bây giờ lấy $\mathbf{u}_1, \dots, \mathbf{u}_m$ độc lập trong $W$. Viết $\mathbf{u}_1$ thành tổ hợp của các $\mathbf{w}_i$. Các hệ số không đồng thời bằng 0, vì $\mathbf{u}_1 \neq \mathbf{0}$, nên một $\mathbf{w}_i$ có thể ra và $\mathbf{u}_1$ vào. Sau $j$ bước, danh sách gồm $\mathbf{u}_1, \dots, \mathbf{u}_j$ và $n - j$ vectơ trong các $\mathbf{w}_i$, và nó sinh ra $W$. Viết $\mathbf{u}_{j+1}$ thành tổ hợp của danh sách này. Nếu mọi hệ số ở các $\mathbf{w}_i$ còn lại đều bằng 0, thì $\mathbf{u}_{j+1}$ sẽ là tổ hợp của $\mathbf{u}_1, \dots, \mathbf{u}_j$, điều mà @prop:independence-criterion không cho phép. Vậy còn một $\mathbf{w}_i$ có hệ số khác không, và nó nhường chỗ cho $\mathbf{u}_{j+1}$. Mỗi bước cần một $\mathbf{w}_i$ ra, nên số bước không thể vượt quá số các $\mathbf{w}_i$, và $m \le n$.

Chứng minh của Steinitz cho nhiều hơn một phép đếm: sau bước cuối, các $\mathbf{u}_j$ cùng với $n - m$ vectơ trong các $\mathbf{w}_i$ sinh ra $W$. Đây là dạng của bổ đề mà @sec:bases dùng để bổ sung một danh sách thành một cơ sở. Chứng minh thứ nhất ngắn hơn, vì @cor:more-unknowns đã làm phần việc chính ở Chương 2.

::: example ex:exchange-run (Phép trao đổi trong $\mathbb{R}^3$)
Cho $\mathbf{w}_1, \mathbf{w}_2, \mathbf{w}_3 = \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$, và cho $\mathbf{u}_1 = (1, 1, 0)$ và $\mathbf{u}_2 = (0, 1, 1)$. Trước hết $\mathbf{u}_1 = \mathbf{e}_1 + \mathbf{e}_2$, nên $\mathbf{u}_1$ thay thế $\mathbf{e}_1$, và $\mathbf{u}_1, \mathbf{e}_2, \mathbf{e}_3$ sinh ra $\mathbb{R}^3$. Tiếp theo $\mathbf{u}_2 = 0\mathbf{u}_1 + \mathbf{e}_2 + \mathbf{e}_3$. Hệ số của $\mathbf{e}_2$ khác 0, nên $\mathbf{u}_2$ thay thế $\mathbf{e}_2$. Danh sách $\mathbf{u}_1, \mathbf{u}_2, \mathbf{e}_3$ sinh ra $\mathbb{R}^3$, và nó gồm hai vectơ đã cho cùng một vectơ chính tắc.
:::

Thư viện Lean của cuốn sách chứng minh @thm:exchange qua Mathlib, nơi so sánh độ dài của một danh sách độc lập với lực lượng của một tập sinh. Phát biểu trùng với phát biểu trong bài, cho các danh sách đánh chỉ số bởi `Fin m` và `Fin n`.

::: lean thm:exchange
:::

::: check chk:exchange
1. Bốn vectơ của $\mathbb{R}^3$ có thể độc lập không? Hai vectơ có thể sinh ra $\mathbb{R}^3$ không?
2. Các vectơ $\mathbf{u}_1, \mathbf{u}_2, \mathbf{u}_3$ nằm trong bao tuyến tính của $\mathbf{w}_1, \mathbf{w}_2$. Bổ đề trao đổi nói gì về chúng?
3. Trong @ex:exchange-run, $\mathbf{u}_2$ có thể thay thế $\mathbf{e}_3$ thay vì $\mathbf{e}_2$ không? Nó có thể thay thế $\mathbf{u}_1$ không?
:::
