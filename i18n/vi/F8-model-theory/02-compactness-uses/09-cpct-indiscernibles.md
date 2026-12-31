---
title: "Những dãy nhìn ở chỗ nào cũng như nhau"
source: content/F8-model-theory/02-compactness-uses/09-cpct-indiscernibles.md
source_hash: "26d714d2"
translator: agent
reviewed_by: ""
---

Lấy các số hữu tỉ $a_0 < a_1 < a_2 < \cdots$. Không công thức nào trong ngôn ngữ $\{<\}$ thấy được sự khác nhau giữa cặp $(a_0, a_1)$ và cặp $(a_5, a_{70})$. Định lý Ramsey tìm được những dãy như thế ở gần mỗi dãy vô hạn.

## Định nghĩa và ví dụ

::: definition def:cpct-indiscernible (Dãy không phân biệt được)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc, $A \subseteq M$ và $I$ là một thứ tự tuyến tính. Cho $(a_i)_{i \in I}$ là một họ các phần tử của $M$, hoặc một họ các bộ trong $M$ có cùng một độ dài cố định. Họ này là một **dãy không phân biệt được** (indiscernible sequence) trên $A$ nếu
$$ \mathfrak{M} \models \varphi(a_{i_1}, \dots, a_{i_n}) \iff \mathfrak{M} \models \varphi(a_{j_1}, \dots, a_{j_n}) $$
với mọi $n$, mọi $\mathcal{L}(A)$-công thức $\varphi(x_1, \dots, x_n)$, và mọi $i_1 < \dots < i_n$ và $j_1 < \dots < j_n$ trong $I$. Khi không ghi “trên $A$”, ta hiểu là $A = \emptyset$.
:::

::: lean def:cpct-indiscernible
:::

Công thức $x_1 = x_2$ cho thấy các phần tử của dãy hoặc bằng nhau tất cả, hoặc đôi một khác nhau. Một dãy hằng là không phân biệt được, nhưng không có gì thú vị. Định nghĩa chỉ so sánh các bộ theo thứ tự tăng. Nếu sự tương đương đúng với mọi bộ có các chỉ số khác nhau, ta nói rằng dãy là *không phân biệt được theo mọi thứ tự*.

::: example ex:cpct-indiscernibles (Ba ví dụ và một thất bại)

1. Mỗi dãy tăng trong $(\mathbb{Q}, <)$ là không phân biệt được. Theo @thm:dfn-dlo-qe, một công thức tương đương với một công thức không có lượng từ, và công thức không có lượng từ ấy chỉ thấy thứ tự của các thành phần. Dãy này không phải là không phân biệt được theo mọi thứ tự, vì có công thức $x_1 < x_2$.
2. Cho $V$ là một không gian vectơ trên một trường $K$, với một ký hiệu hàm cho mỗi vô hướng. Mỗi dãy $(b_i)$ gồm các phần tử khác nhau của một cơ sở là không phân biệt được theo mọi thứ tự. Nếu $(i_1, \dots, i_n)$ và $(j_1, \dots, j_n)$ là hai bộ chỉ số, trong mỗi bộ các chỉ số khác nhau, thì có một hoán vị của cơ sở đưa $b_{i_s}$ tới $b_{j_s}$ với mỗi $s$. Hoán vị này mở rộng được thành một song ánh tuyến tính (@thm:fld-free-on-basis). Đây là một tự đẳng cấu của cấu trúc, nên nó giữ nguyên chân trị của mỗi công thức.
3. Cho $(t_i)$ là các số phức khác nhau và cùng nhau độc lập đại số trên $\mathbb{Q}$. Trong trường $\mathbb{C}$, chúng không phân biệt được theo mọi thứ tự. Các số này thuộc một cơ sở siêu việt $B$ (@thm:aclo-degree-invariant). Một hoán vị của $B$ cho một tự đẳng cấu của $\mathbb{Q}(B)$, và tự đẳng cấu này mở rộng được thành một tự đẳng cấu của $\mathbb{C}$ (@thm:aclo-uniqueness).
4. Trong $(\mathbb{Z}, <)$, không có dãy không phân biệt được vô hạn nào gồm các phần tử khác nhau. Cho $a_0, a_1, a_2$ là các phần tử của một dãy như vậy, theo thứ tự của $I$. Nếu có đúng $d$ số nguyên nằm hẳn giữa $a_0$ và $a_1$, thì có một công thức nói điều đó, nên điều tương tự đúng với $a_1, a_2$ và với $a_0, a_2$. Nhưng ba số nguyên khác nhau không thể có các khoảng cách đôi một bằng nhau.
:::

## Định lý

Ví dụ cuối cùng cho thấy rằng ta phải chuyển sang một mở rộng sơ cấp.

::: theorem thm:cpct-indiscernibles (Sự tồn tại của dãy không phân biệt được)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc, $A \subseteq M$, $(b_n)_{n \in \mathbb{N}}$ là một dãy trong $M$, và $I$ là một thứ tự tuyến tính. Khi đó có một mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ và một dãy $(a_i)_{i \in I}$ trong $N$ không phân biệt được trên $A$, với tính chất sau. Nếu một $\mathcal{L}(A)$-công thức $\varphi$ đúng trong $\mathfrak{M}$ với mọi bộ $(b_{m_1}, \dots, b_{m_n})$ có $m_1 < \dots < m_n$, thì nó đúng trong $\mathfrak{N}$ với mọi bộ $(a_{i_1}, \dots, a_{i_n})$ có $i_1 < \dots < i_n$ trong $I$.
:::

::: lean thm:cpct-indiscernibles
:::

Nói riêng, nếu các $b_n$ đôi một khác nhau, thì các $a_i$ cũng vậy.

::: proof
*Bước 1, các ký hiệu mới.* Lấy các tên của các phần tử của $M$ và một hằng mới $d_i$ cho mỗi $i \in I$.

*Bước 2, các câu.* Cho $\Sigma$ là hợp của ba tập:

1. sơ đồ sơ cấp $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$;
2. mọi câu $\varphi(d_{i_1}, \dots, d_{i_n})$ với $i_1 < \dots < i_n$, trong đó $\varphi$ là một $\mathcal{L}(A)$-công thức đúng với mọi bộ tăng lấy từ $(b_n)$;
3. mọi câu $\varphi(d_{i_1}, \dots, d_{i_n}) \leftrightarrow \varphi(d_{j_1}, \dots, d_{j_n})$ với $i_1 < \dots < i_n$, $j_1 < \dots < j_n$ và một $\mathcal{L}(A)$-công thức $\varphi$.

*Bước 3, một phần hữu hạn.* Phần ấy chứa hữu hạn hằng $d_i$, với các chỉ số $i_1 < \dots < i_q$. Cho $\varphi_1, \dots, \varphi_p$ là các công thức trong các câu thuộc loại thứ ba của nó, và cho $\varphi_s$ có $n_s$ biến.

*Bước 4, một mô hình của phần hữu hạn.* Cho $k \geq 1$ là một số không nhỏ hơn mỗi $n_s$. Tô màu một tập $\{m_1 < \dots < m_k\}$ các số tự nhiên bằng tập mọi $s$ có
$$ \mathfrak{M} \models \varphi_s(b_{m_1}, \dots, b_{m_{n_s}}) . $$
Có nhiều nhất $2^p$ màu. Theo @thm:cpct-infinite-ramsey, có một tập thuần nhất vô hạn $H$. Cho $m_1 < \dots < m_{n_s}$ thuộc $H$. Ta có thể thêm các phần tử lớn hơn của $H$ cho tới khi có đủ $k$ phần tử. Vậy màu chung của các tập con $k$ phần tử của $H$ quyết định $\varphi_s$ có đúng với $(b_{m_1}, \dots, b_{m_{n_s}})$ hay không, và câu trả lời là như nhau với mọi bộ tăng trong $H$. Bây giờ cho $h_1 < \dots < h_q$ là các phần tử của $H$, và cho $d_{i_1}, \dots, d_{i_q}$ các giá trị $b_{h_1}, \dots, b_{h_q}$. Khi đó $\mathfrak{M}_M$ với các giá trị này thỏa mãn phần hữu hạn: các câu loại thứ hai đúng nhờ cách chọn các công thức, các câu loại thứ ba đúng nhờ cách chọn $H$.

Theo tính compact, tập $\Sigma$ có một mô hình. Theo @prop:mstr-diagram, ta có thể lấy mô hình ấy là một mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$, và $a_i$ là giá trị của $d_i$.
:::

Nếu các $b_n$ là các bộ có cùng một độ dài cố định, thì vẫn chứng minh ấy dùng được, với mỗi $d_i$ là một bộ hằng.

::: example ex:cpct-far-apart (Các số tách xa nhau)
Cho $\mathfrak{M} = (\mathbb{N}, <)$, $b_n = n$ và $I = \mathbb{Z}$. Định lý cho một mở rộng sơ cấp với các phần tử $\cdots < a_{-1} < a_0 < a_1 < \cdots$. Như trong phần thứ tư của @ex:cpct-indiscernibles, hai phần tử trong số đó không bao giờ có khoảng cách hữu hạn. Vậy có vô hạn phần tử nằm giữa $a_i$ và $a_{i + 1}$, mặc dù khoảng cách giữa $b_n$ và $b_{n + 1}$ là 1. Dãy mới giữ lại những gì đúng với mọi bộ tăng của dãy cũ, nhưng không giữ lại những gì đúng với các phần tử kề nhau.
:::

Chương 11 đi thêm một bước. Chương ấy dựng những mô hình trong đó mỗi phần tử là giá trị của một hạng thức tại một dãy như vậy, và khi đó các tự đẳng cấu của $I$ cho các tự đẳng cấu của mô hình.

::: check chk:cpct-indiscernibles

1. Dãy $1, 2, 3, \dots$ có phải là không phân biệt được trong $(\mathbb{Q}, <)$ không? Còn trong $(\mathbb{Q}, <, +)$ thì sao?
2. Một dãy là không phân biệt được trên $A$, và $A' \subseteq A$. Dãy ấy có phải là không phân biệt được trên $A'$ không? Một phần tử của một dãy gồm các phần tử khác nhau có thể thuộc $A$ không, nếu $I$ có ít nhất hai phần tử?
3. Chứng minh của @thm:cpct-indiscernibles dùng ở chỗ nào việc $k$ không nhỏ hơn mỗi $n_s$?
:::
