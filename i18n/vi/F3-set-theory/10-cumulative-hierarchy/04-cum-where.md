---
title: Cái gì nằm ở đâu
source: content/F3-set-theory/10-cumulative-hierarchy/04-cum-where.md
source_hash: "9b009107"
translator: agent
reviewed_by: ""
---

Mỗi tập có một hạng, nên mỗi đối tượng của toán học, khi được mã hóa thành một tập, nằm ở một tầng nào đó. Các đối tượng của toán học hằng ngày nằm ở các tầng thấp. Để tìm chúng, ta dùng hai sự kiện. Một tập gồm các tập hữu hạn có hạng nhỏ hơn $n$ là một tập có hạng không quá $n$, và một cặp có hạng lớn hơn hai so với hạng lớn hơn trong hai tọa độ của nó.

*Hạng của một cặp.* Cho $a$ và $b$ là các tập với $\rho = \max(\operatorname{rank}(a), \operatorname{rank}(b))$. Cặp Kuratowski $(a, b) = \{\{a\}, \{a, b\}\}$ của @def:zrel-kuratowski-pair có hạng $\rho + 2$. Theo @prop:cum-rank-properties, phần 3, tập $\{a, b\}$ có hạng $\rho + 1$, tập $\{a\}$ có hạng không quá $\rho + 1$, và cặp có hạng $\rho + 2$.

*Các số tự nhiên.* Mỗi $n \in \omega$ có hạng $n$, theo @prop:cum-rank-properties, phần 4. Vậy $V_\omega$ chứa mỗi số tự nhiên, và $\omega \subseteq V_\omega$. Tập $\omega$ có hạng $\omega$, và $\omega \in V_{\omega + 1}$.

*Các số nguyên.* Mục 2.7 đã dựng $\mathbb{Z}$ như một thương của $\omega \times \omega$. Một cặp số tự nhiên có hạng hữu hạn. Một số nguyên là một lớp các cặp $(m, n)$ với hiệu $m - n$ cố định, một tập vô hạn các cặp có hạng hữu hạn không bị chặn. Vậy mỗi số nguyên có hạng $\omega$, và $\mathbb{Z}$ có hạng $\omega + 1$.

*Các số hữu tỉ và các số thực.* Một cặp số nguyên có hạng $\omega + 2$, nên một số hữu tỉ, tức là một lớp các cặp như thế, có hạng $\omega + 3$, và $\mathbb{Q}$ có hạng $\omega + 4$. Một số thực là một nhát cắt, tức là một tập các số hữu tỉ, nên nó có hạng $\omega + 4$, và $\mathbb{R}$ có hạng $\omega + 5$. Khi đó $\mathbb{R} \in V_{\omega + 6}$, và $\mathcal{P}(\mathbb{R})$ có hạng $\omega + 6$. Một hàm từ $\mathbb{R}$ vào $\mathbb{R}$ là một tập các cặp số thực, nên nó có hạng $\omega + 7$.

Các con số chính xác phụ thuộc vào cách mã hóa, và một cách mã hóa khác cho các số nhỏ khác. @fig:cum-where đặt các tập này vào phân cấp. Phần lớn giải tích và đại số nằm dưới tầng $V_{\omega + \omega}$.

::: figure fig:cum-where {fig=f3-cum-where width=0.75}
Một vài tập của toán học nằm ở đâu. Các số tự nhiên nằm trong $V_\omega$. Tập $\omega$ xuất hiện lần đầu trong $V_{\omega + 1}$, tập $\mathbb{R}$ trong $V_{\omega + 6}$, và $\mathcal{P}(\mathbb{R})$ trong $V_{\omega + 7}$. Tất cả đều nằm dưới tầng $V_{\omega + \omega}$.
:::

Bao nhiêu phần của ZFC đúng trong một tầng? Một công thức $\varphi$ *đúng trong* một lớp $M$, ký hiệu $\varphi^M$, khi nó đúng với mỗi lượng từ $\exists y$ và $\forall y$ được đọc là $\exists y \in M$ và $\forall y \in M$. Một lớp $M$ là một *mô hình* của một danh sách tiên đề khi mỗi tiên đề đúng trong $M$. Các tiên đề của Zermelo năm 1908 là các tiên đề của ZFC không có tiên đề thay thế; ta thêm tiên đề chính quy vào chúng, như Zermelo đã làm năm 1930.

::: proposition prop:cum-zermelo-model (Một mô hình của các tiên đề Zermelo)
Cho $\lambda > \omega$ là một số thứ tự giới hạn. Khi đó $V_\lambda$ là một mô hình của mọi tiên đề của ZFC trừ tiên đề thay thế. Tầng $V_{\omega + \omega}$ không phải là một mô hình của tiên đề thay thế.
:::

::: proof
Ta đi qua từng tiên đề. Tiên đề ngoại diên và tiên đề chính quy đúng trong mỗi tập bắc cầu: hai phần tử của $V_\lambda$ có cùng các phần tử trong $V_\lambda$ thì có cùng các phần tử, vì $V_\lambda$ bắc cầu.

Tiên đề tách: nếu $x \in V_\lambda$ và $y \subseteq x$ thì $\operatorname{rank}(y) \le \operatorname{rank}(x) < \lambda$, nên $y \in V_\lambda$. Tiên đề cặp, tiên đề hợp và tiên đề tập lũy thừa: theo @prop:cum-rank-properties, các tập $\{x, y\}$, $\bigcup x$ và $\mathcal{P}(x)$ có hạng lần lượt không quá $\max(\operatorname{rank}(x), \operatorname{rank}(y)) + 1$, $\operatorname{rank}(x)$ và $\operatorname{rank}(x) + 1$. Mỗi hạng đó nhỏ hơn $\lambda$, vì $\lambda$ là một số thứ tự giới hạn. Tiên đề vô hạn: $\omega \in V_{\omega + 1} \subseteq V_\lambda$. Tiên đề chọn: một hàm chọn trên $x \in V_\lambda$ là một tập các cặp gồm các phần tử của $x$ và các phần tử của các phần tử đó. Vậy hạng của nó không quá $\operatorname{rank}(x) + 2$, và nó thuộc $V_\lambda$.

Với tiên đề thay thế, đặt $\lambda = \omega + \omega$. Mỗi số thứ tự $\omega + n$ thuộc $V_{\omega + \omega}$, theo @prop:cum-rank-properties, phần 4. Ánh xạ $n \mapsto \omega + n$ được định nghĩa bởi một công thức có các lượng từ chạy trên $V_{\omega + \omega}$. Ảnh của nó là $\{\omega + n : n \in \omega\}$, có hạng $\omega + \omega$, nên nó không thuộc $V_{\omega + \omega}$.
:::

Trong ZFC, tiên đề thay thế chứng minh rằng $\{\omega + n : n \in \omega\}$ là một tập, và do đó $\omega + \omega$ tồn tại. Các tiên đề Zermelo không chứng minh được điều này. Không có tiên đề thay thế thì không có số thứ tự von Neumann $\omega + \omega$, và do đó cũng không có tầng $V_{\omega + \omega}$.

::: check chk:cum-where
1. Hạng của cặp $(\omega, 3)$ là gì?
2. $\mathbb{R} \times \mathbb{R}$ có thuộc $V_{\omega + 7}$ không?
3. $V_{\omega + 2}$ có phải là một mô hình của tiên đề tập lũy thừa không? Phần nào của chứng minh của @prop:cum-zermelo-model không còn đúng?
:::
