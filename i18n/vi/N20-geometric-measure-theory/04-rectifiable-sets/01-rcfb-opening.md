---
title: "Hai tập có cùng độ dài"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/01-rcfb-opening.md
source_hash: "bb7c9b7d"
translator: agent
reviewed_by: ""
---

Một tập dài bao nhiêu? Độ đo Hausdorff cho câu trả lời với mọi tập con của mặt phẳng. Nhưng hai tập có cùng độ dài có thể trông khác nhau ở các tỉ lệ nhỏ. Chương này xét các tập có độ dài hữu hạn, và các tập có diện tích hữu hạn trong số chiều $m$. Ta tìm những tập trông giống một đường thẳng hoặc một mặt phẳng tại hầu hết mọi điểm của chúng.

Hãy bắt đầu với một đường cong. Đường cong Koch là tập hút của bốn phép đồng dạng với tỉ số $\frac13$. Bước thứ $k$ của nó là một đường gấp khúc gồm $4^k$ đoạn thẳng, có độ dài $(\frac43)^k$. Đường cong này có số chiều $\log 4/\log 3 = 1.2619$ theo @thm:haus-self-similar, và mọi cung của nó chứa một bản sao nhỏ của cả đường cong. Vậy mọi cung có độ dài vô hạn theo @thm:haus-jump. Một đường cong không nhất thiết có độ dài, và không phần nhỏ nào của đường cong này có độ dài.

Bây giờ lấy một tập có độ dài.

::: definition def:rcfb-four-corner (Tập bốn góc)
Gọi $C$ là tập mọi số $\sum_{j \ge 1} a_j 4^{-j}$ với các chữ số $a_j \in \{0, 3\}$. **Tập Cantor bốn góc** là $F = C \times C \subset \mathbb{R}^2$.
:::

Chữ $F$ có ý nghĩa này trong cả chương. Nói cách khác: chia hình vuông đơn vị thành $16$ hình vuông bằng nhau và giữ lại bốn hình vuông ở các góc. Làm như vậy trong mỗi hình vuông đã giữ lại, lặp lại mãi. Sau $k$ bước có $4^k$ hình vuông đóng cạnh $4^{-k}$, đó là các *hình vuông mức $k$*. Hợp của chúng là *bước* $F_k$, và $F = \bigcap_k F_k$ compact. @fig:rcfb-opening cho thấy ba bước bên cạnh đường cong Koch. Tập $F$ là tập hút của bốn phép đồng dạng với tỉ số $\frac14$. Với mỗi hình vuông $Q$ mức $k$, phần $F \cap Q$ là một bản sao của $F$ với tỉ số $4^{-k}$.

::: example ex:rcfb-two-bounds (Độ dài của tập bốn góc)
*Chặn từ trên.* Có $4^k$ hình vuông mức $k$ phủ $F$, và mỗi hình vuông có đường kính $\sqrt2 \cdot 4^{-k}$. Ở đây $s = 1$ và $\omega_1 2^{-1} = 1$, nên hằng số trong @eq:hcov-hausdorff là $1$. Tổng các đường kính là $\sqrt2$ với mọi $k$. Do đó $\mathcal{H}^1(F) \le \sqrt2 = 1.4142\ldots$

*Chặn từ dưới.* Ánh xạ $h(x, y) = x + 2y$ có hằng số Lipschitz $\sqrt5$, theo bất đẳng thức Cauchy-Schwarz. Với các chữ số $a, b \in \{0, 3\}$, số $a + 2b$ nhận bốn giá trị $0, 3, 6, 9$, tức là $3c$ với $c \in \{0, 1, 2, 3\}$. Vậy ta có
$$ h(F) = \Big\{ 3 \sum_{j \ge 1} c_j 4^{-j} : c_j \in \{0, 1, 2, 3\} \Big\} = [0, 3] , $$ {#eq:rcfb-onto}
vì mọi số của $[0, 1]$ có một khai triển trong cơ số $4$. Theo @prop:haus-lipschitz ta được $3 = \mathcal{H}^1(h(F)) \le \sqrt5 \, \mathcal{H}^1(F)$, do đó $\mathcal{H}^1(F) \ge \frac{3}{\sqrt5} = 1.3416\ldots$
:::

Vậy $F$ có độ dài dương và hữu hạn, và có số chiều $1$. Một đoạn thẳng có độ dài $\mathcal{H}^1(F)$ có cùng độ đo. Điều gì phân biệt hai tập này?

Câu trả lời thứ nhất là một chiếc kính lúp. Ở gần một điểm trong, đoạn thẳng luôn trông giống một đường thẳng. Tập $F$ trông như cũ sau khi được phóng to $4^k$ lần: lại là bốn góc, và không bao giờ là một đường thẳng. Câu trả lời thứ hai là một cái bóng. Một đoạn thẳng có bóng với độ dài dương theo mọi hướng trừ một hướng. Ta sẽ thấy rằng $F$ có bóng với độ dài $0$ theo hầu hết mọi hướng, mặc dù bóng của nó theo hướng $(1, 2)$ là cả một đoạn.

Kết quả chính của chương nói rằng hai ví dụ này là điển hình. Mọi tập có độ đo $\mathcal{H}^m$ hữu hạn là hợp của hai phần. Phần thứ nhất được phủ, sai khác một tập có độ đo không, bằng một số đếm được các mặt lớp $C^1$, và nó có mặt phẳng tiếp xúc hầu khắp nơi. Phần thứ hai cắt mỗi mặt như vậy theo một tập có độ đo không.

::: check chk:rcfb-opening
1. Tập $F$ cần bao nhiêu hình vuông mức $k$, và tổng các cạnh của chúng là bao nhiêu?
2. Vì sao @eq:rcfb-onto không chứng tỏ rằng $\mathcal{H}^1(F) \ge 3$?
3. Tìm một đường thẳng qua gốc tọa độ sao cho hình chiếu của $F$ lên đó là một tập có độ đo không.
:::
