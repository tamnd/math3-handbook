---
title: "Bất biến Hasse"
source: content/T5-local-fields/11-hilbert-symbol/06-lqfm-hasse.md
source_hash: "a221f0bc"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{Q}_2$, hạng và biệt thức không quyết định lớp của một dạng. Các dạng $\langle 1, 1, 1 \rangle$ và $\langle 1, -1, -1 \rangle$ đều có hạng $3$ và biệt thức $1$. Dạng thứ hai đẳng hướng, còn dạng thứ nhất thì không. Ta cần thêm một bất biến nữa, và ký hiệu Hilbert cho bất biến đó.

Từ đây trở đi, $K$ là một trường địa phương có đặc số khác $2$.

::: theorem thm:lqfm-hasse-invariant (Tích của các ký hiệu) {lean="none: chứng minh cần bổ đề xích, mà thư viện này chưa phát biểu"}
Cho $\langle a_1, \dots, a_n \rangle$ và $\langle b_1, \dots, b_n \rangle$ là các dạng tương đương trên một trường địa phương $K$ có đặc số khác $2$. Khi đó
$$ \prod_{i < j}(a_i, a_j) = \prod_{i < j}(b_i, b_j) . $$ {#eq:lqfm-hasse}
:::

::: definition def:lqfm-hasse (Bất biến Hasse)
Cho $Q \cong \langle a_1, \dots, a_n \rangle$ là một dạng toàn phương không suy biến trên một trường địa phương $K$ có đặc số khác $2$. **Bất biến Hasse** của $Q$ là dấu
$$ \varepsilon(Q) = \prod_{i < j}(a_i, a_j) . $$ {#eq:lqfm-epsilon}
Với $n = 1$, tích này không có nhân tử nào, và $\varepsilon(Q) = 1$.
:::

::: proof of=thm:lqfm-hasse-invariant
Theo @lem:lqfm-chain, chỉ cần so sánh hai dạng khác nhau một bước của một xích. Tích trong @eq:lqfm-hasse không thay đổi nếu ta đổi chỗ hai hệ số, vì ký hiệu đối xứng. Vậy ta có thể đưa các hệ số thay đổi lên các vị trí đầu tiên.

Nếu một hệ số thay đổi một nhân tử bình phương thì không ký hiệu nào thay đổi. Bây giờ cho $\langle a_1, a_2 \rangle \cong \langle b_1, b_2 \rangle$, và cho các hệ số còn lại là $c_3, \dots, c_n$ trong cả hai dạng. Ta đặt $c = c_3 \cdots c_n$. Theo @thm:lqfm-symbol, ta có
$$ \prod_{i < j}(a_i, a_j) = (a_1, a_2) \cdot (a_1a_2, c) \cdot \prod_{3 \leq i < j}(c_i, c_j) , $$
và điều tương tự đúng với dạng kia. Nhân tử cuối cùng như nhau trong hai tích. Nhân tử ở giữa cũng như nhau, vì cả $a_1a_2$ và $b_1b_2$ đều là biệt thức của dạng hạng $2$. Nhân tử đầu tiên bằng $1$ khi và chỉ khi $\langle a_1, a_2 \rangle$ biểu diễn $1$. Điều này chỉ phụ thuộc vào lớp của dạng. Vậy $(a_1, a_2) = (b_1, b_2)$.
:::

::: lean def:lqfm-hasse
:::

Nhân tử ở giữa cần quy tắc nhân tính theo từng biến. Với dấu trong @pit:lqfm-any-field trên $\mathbb{Q}$, chứng minh không còn đúng ở chỗ đó.

::: example ex:lqfm-hasse-values (Một số bất biến Hasse)
1. Ta có $\varepsilon(H) = (1, -1) = 1$, trên mọi $K$.
2. Với $\langle 1, 1, 1 \rangle$, mọi ký hiệu đều bằng $1$. Với $\langle 1, -1, -1 \rangle$, ký hiệu duy nhất có thể bằng $-1$ là $(-1, -1)$. Trên $\mathbb{Q}_2$, nó bằng $-1$. Vậy hai dạng ở đầu mục này có các bất biến khác nhau.
3. Trên $\mathbb{Q}_p$ với $p$ lẻ, mỗi dạng khả nghịch đều có $\varepsilon = 1$, vì ký hiệu của hai phần tử khả nghịch bằng $1$.
4. Xét xích trong @fig:lqfm-chain trên $\mathbb{Q}_2$. Dạng thứ nhất có $\varepsilon = 1$. Với $\langle 2, 3, 6 \rangle$, các ký hiệu là $(2, 3) = -1$, $(2, 6) = -1$ và $(3, 6) = 1$, có tích bằng $1$. Với $\langle 5, 30, 6 \rangle$, các ký hiệu là $(5, 30) = -1$, $(5, 6) = -1$ và $(30, 6) = 1$. Từng ký hiệu riêng lẻ thay đổi, còn tích thì không.
:::

## Các quy tắc tính toán

Bất biến của một tổng trực giao không phải là tích của các bất biến. Có một nhân tử điều chỉnh đến từ các biệt thức.

::: proposition prop:lqfm-hasse-rules (Tổng và bội) {lean="none: chứng minh cần tính bất biến của bất biến Hasse, mà thư viện này chưa phát biểu"}
Cho $Q$ và $Q'$ là các dạng không suy biến trên $K$, cho $Q$ có hạng $n$, và cho $c \in K^\times$. Khi đó
$$ \varepsilon(Q \perp Q') = \varepsilon(Q)\,\varepsilon(Q')\,\bigl( d(Q), d(Q') \bigr) , $$ {#eq:lqfm-hasse-sum}
$$ d(cQ) = c^n d(Q) , \qquad \varepsilon(cQ) = \varepsilon(Q) \cdot (c, -1)^{\frac{n(n - 1)}2} \cdot \bigl( c, d(Q) \bigr)^{n - 1} . $$ {#eq:lqfm-hasse-scale}
:::

::: proof
Cho $Q = \langle a_1, \dots, a_n \rangle$ và $Q' = \langle b_1, \dots, b_m \rangle$. Các cặp hệ số của $Q \perp Q'$ là các cặp trong $Q$, các cặp trong $Q'$ và các cặp hỗn hợp. Tích của các ký hiệu hỗn hợp $(a_i, b_j)$ là $(a_1 \cdots a_n, b_1 \cdots b_m)$. Đây là quy tắc thứ nhất.

Với $cQ = \langle ca_1, \dots, ca_n \rangle$, ta có $(ca_i, ca_j) = (c, c)(c, a_ia_j)(a_i, a_j)$, trong đó $(c, c) = (c, -1)$. Có $\frac{n(n - 1)}2$ cặp. Trong tích của mọi $a_ia_j$, mỗi $a_i$ xuất hiện $n - 1$ lần.
:::

::: example ex:lqfm-remove-one (Tách ra một biến)
Cho $Q \cong \langle a \rangle \perp Q'$. Khi đó $d(Q') = a\,d(Q)$, và theo quy tắc thứ nhất ta có
$$ \varepsilon(Q') = \varepsilon(Q) \cdot \bigl( a, a\,d(Q) \bigr) . $$ {#eq:lqfm-remove-one}
Vậy các bất biến của $Q'$ chỉ phụ thuộc vào $a$ và vào các bất biến của $Q$. Bằng cách tương tự, ta có thể bỏ đi một bản sao của $H$. Từ $Q \cong H \perp Q'$, ta được $d(Q') = -d(Q)$ và $\varepsilon(Q') = \varepsilon(Q) \cdot \bigl( -1, -d(Q) \bigr)$.
:::

::: example ex:lqfm-multiple (Một dạng và bội của nó)
Dạng $Q = \langle 1, 1, 3 \rangle$ trên $\mathbb{Q}_2$ có $d = 3$ và $\varepsilon = 1$. Với $3Q \cong \langle 3, 3, 1 \rangle$, quy tắc cho $d(3Q) = 3^3 \cdot 3 = 1$ và $\varepsilon(3Q) = 1 \cdot (3, -1)^3 \cdot (3, 3)^2 = -1$. Kết quả này khớp với giá trị tính trực tiếp $(3, 3) = (3, -1) = -1$. Vậy $3Q$ không tương đương với $Q$. Nó cũng không tương đương với $\langle 1, 1, 1 \rangle$, vì dạng này có $d = 1$ và $\varepsilon = 1$.
:::

::: pitfall pit:lqfm-conventions (Hai quy ước)
Một số sách lấy tích trên mọi $i \leq j$, với cả các ký hiệu $(a_i, a_i)$. Ta viết $\tilde\varepsilon(Q)$ cho tích đó. Hai bất biến này khác nhau một nhân tử $(-1, d(Q))$. Ta theo Serre và lấy $i < j$ [@serre1973, Chương IV]. Trước khi dùng một công thức trong một cuốn sách, hãy xem $\langle -1 \rangle$ trên $\mathbb{Q}_2$. Với $i < j$, bất biến của nó là $1$, và với $i \leq j$, bất biến đó là $-1$. Trong @exr:lqfm-other-convention, các kết quả của chương này được viết theo quy ước kia.
:::

::: check chk:lqfm-hasse
1. Tính $d$ và $\varepsilon$ của $\langle 1, 3, 5, 7 \rangle$ trên $\mathbb{Q}_2$, $\mathbb{Q}_3$ và $\mathbb{Q}_5$.
2. Tìm $\varepsilon(H^m)$ trên $\mathbb{Q}_2$ với $m = 1, 2, 3, 4$.
3. Cho $n$ lẻ. Chứng tỏ rằng có đúng một lớp $c$ trong $K^\times/K^{\times 2}$ với $d(cQ) = 1$.
:::
