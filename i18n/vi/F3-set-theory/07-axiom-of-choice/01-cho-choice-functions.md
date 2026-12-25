---
title: Hàm chọn
source: content/F3-set-theory/07-axiom-of-choice/01-cho-choice-functions.md
source_hash: "14f9c69c"
translator: agent
reviewed_by: ""
---

Tiên đề chọn nói rằng một hàm nào đó tồn tại, và nó không nói đó là hàm nào. Mục này đặt tên cho các hàm ấy và đưa ra ba dạng khác của tiên đề. Mỗi dạng xuất hiện trong một phần khác nhau của toán học, và bạn có thể dùng dạng nào hợp với chứng minh đang làm.

::: definition def:cho-choice-function (Hàm chọn)
Cho $\mathcal{F}$ là một tập gồm các tập khác rỗng. Một **hàm chọn** cho $\mathcal{F}$ là một hàm $f$ có tập xác định $\mathcal{F}$ sao cho $f(X) \in X$ với mỗi $X \in \mathcal{F}$.
:::

::: lean def:cho-choice-function
:::

Tiên đề chọn (@def:zfc-choice) nói rằng mỗi tập gồm các tập khác rỗng có một hàm chọn. @fig:cho-choice-function cho thấy một hàm chọn cho một họ năm tập. Với nhiều họ, có sẵn một quy tắc, và không cần tiên đề nào. Một họ các tập khác rỗng gồm các số tự nhiên có hàm chọn lấy ra phần tử nhỏ nhất. Một họ hữu hạn có một hàm chọn bằng quy nạp theo số tập của nó, mỗi lần chọn một phần tử. Tiên đề có ý nghĩa với các họ vô hạn không có quy tắc nào, chẳng hạn họ tất cả các tập con khác rỗng của $\mathbb{R}$.

::: figure fig:cho-choice-function {fig=f3-cho-choice-function width=0.85}
Một họ năm tập khác rỗng $X_1, \dots, X_5$ và một hàm chọn $f$. Điểm $f(X_i)$, được tô màu, là điểm mà $f$ chọn từ $X_i$.
:::

::: proposition prop:cho-forms (Các dạng của tiên đề chọn) {lean="none: Lean luôn có tiên đề chọn, nên một sự tương đương trên ZF không có dạng trong Lean, và mỗi dạng là một định lý của Lean"}
Trên ZF, các mệnh đề sau tương đương.

1. Mỗi tập gồm các tập khác rỗng có một hàm chọn.
2. Với mỗi họ $(A_i)_{i \in I}$ các tập khác rỗng, tích $\prod_{i \in I} A_i$ khác rỗng.
3. Mỗi toàn ánh $f \colon A \to B$ có một nghịch đảo phải: một hàm $g \colon B \to A$ với $f(g(b)) = b$ cho mỗi $b \in B$.
4. Với mỗi tập $\mathcal{F}$ gồm các tập khác rỗng đôi một rời nhau, có một tập $S$ sao cho $S \cap X$ có đúng một phần tử với mỗi $X \in \mathcal{F}$.
:::

::: proof
1 kéo theo 2. Cho $c$ là một hàm chọn cho tập $\{A_i : i \in I\}$. Khi đó $i \mapsto c(A_i)$ thuộc tích.

2 kéo theo 3. Với $b \in B$, thớ $f^{-1}[\{b\}]$ khác rỗng, vì $f$ là một toàn ánh. Một phần tử $g$ của tích $\prod_{b \in B} f^{-1}[\{b\}]$ là một hàm với $g(b) \in f^{-1}[\{b\}]$, tức là $f(g(b)) = b$.

3 kéo theo 4. Đặt $A = \bigcup \mathcal{F}$. Mỗi $x \in A$ nằm trong đúng một $X \in \mathcal{F}$, vì các tập rời nhau. Gọi $f(x)$ là tập $X$ đó. Khi đó $f \colon A \to \mathcal{F}$ là một toàn ánh, vì mỗi $X$ khác rỗng. Cho $g$ là một nghịch đảo phải, và cho $S$ là tập giá trị của $g$. Với $X \in \mathcal{F}$, điểm $g(X)$ thuộc $S \cap X$. Nếu $y = g(Y)$ thuộc $S \cap X$ thì $Y = f(y) = X$, nên $y = g(X)$.

4 kéo theo 1. Cho $\mathcal{F}$ là một tập gồm các tập khác rỗng. Các tập $\{X\} \times X$ với $X \in \mathcal{F}$ khác rỗng và đôi một rời nhau. Cho $S$ gặp mỗi tập đó tại một cặp. Khi đó $S$ là một tập các cặp, và nó là một hàm có tập xác định $\mathcal{F}$ với $S(X) \in X$.
:::

Một tập $S$ như trong phần 4 là một tập đại diện của $\mathcal{F}$. Phần 3 là một bài tập của F1, Chương 5, nơi nó được chứng minh bằng tiên đề chọn (@exr:fun-right-inverse-choice). Chứng minh của 2 kéo theo 3 chính là bài tập đó. Theo ngôn ngữ của Chương 6, phần 2 nói rằng một tích các bản số khác không thì khác không.

::: pitfall
Một chứng minh chọn một phần tử từ một tập khác rỗng thì không dùng tiên đề chọn. Nó dùng quy tắc logic cho phép bạn đặt tên cho một phần tử chứng cứ của một mệnh đề tồn tại. Tiên đề chọn xuất hiện khi một chứng minh chọn phần tử từ vô hạn tập cùng một lúc, mà không có quy tắc nào cho biết chọn phần tử nào.
:::

::: check chk:cho-choice-functions
1. Hãy đưa ra một hàm chọn cho họ các tập con khác rỗng của $\mathbb{Z}$, không dùng tiên đề chọn.
2. Hãy đưa ra một hàm chọn cho họ các khoảng mở khác rỗng $(a, b)$ của $\mathbb{R}$, không dùng tiên đề chọn.
3. Chứng minh sau dùng dạng nào của @prop:cho-forms: “mỗi $y \in \mathbb{R}$ với $y \ge 0$ có một căn bậc hai, vậy hãy chọn một căn cho mỗi $y$”? Ở đây tiên đề có cần thiết không?
:::
