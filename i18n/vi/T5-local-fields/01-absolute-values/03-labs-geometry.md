---
title: "Đĩa và tam giác"
source: content/T5-local-fields/01-absolute-values/03-labs-geometry.md
source_hash: "957f5c98"
translator: agent
reviewed_by: ""
---

## Tam giác

Trong mục này, $K$ là một trường có giá trị tuyệt đối phi Archimedes. Khoảng cách $\lvert x - y \rvert$ của nó là một [[ultrametric|siêu mêtric]]. Ba điểm $x, y, z$ của $K$ tạo thành một tam giác với các cạnh $\lvert x - y \rvert$, $\lvert y - z \rvert$ và $\lvert x - z \rvert$. Theo @eq:padl-isosceles, trong một tổng của hai số hạng có độ lớn khác nhau, số hạng lớn hơn quyết định độ lớn của tổng. Ta dùng điều này cho $x - z = (x - y) + (y - z)$. Nếu hai cạnh khác nhau thì cạnh thứ ba bằng cạnh lớn hơn trong hai cạnh đó. Vậy trong mỗi tam giác, hai cạnh dài nhất bằng nhau, và chỉ cạnh ngắn nhất là tự do (@fig:labs-triangles).

::: figure fig:labs-triangles {fig=t5-labs-triangles width=0.95}
Ba tam giác cùng với độ dài các cạnh. Bên trái: các số $0$, $4$ và $6$ với khoảng cách $2$-adic. Ở giữa: các số $0$, $1$ và $2$ với khoảng cách $3$-adic. Bên phải: các hàm $0$, $1$ và $1 + t$ trong $\mathbb{F}_3((t))$ với khoảng cách $3^{-\operatorname{ord}_0(f - g)}$.
:::

::: example ex:labs-triangles (Ba tam giác)
Các điểm của @fig:labs-triangles có các khoảng cách sau.

- Trong $\mathbb{Q}$ với $\lvert x \rvert_2$, các điểm $0$, $4$, $6$ có các hiệu $4$, $2$, $6$ với các độ lớn $\frac14$, $\frac12$, $\frac12$.
- Trong $\mathbb{Q}$ với $\lvert x \rvert_3$, các điểm $0$, $1$, $2$ có các hiệu $1$, $1$, $2$, và cả ba độ lớn đều là $1$.
- Trong $\mathbb{F}_3((t))$ với $c = 3$, các điểm $0$, $1$, $1 + t$ có các hiệu $1$, $t$, $1 + t$ với các độ lớn $1$, $\frac13$, $1$.

Với khoảng cách $2$-adic, không có tam giác nào có ba cạnh bằng nhau. @sec:labs-valuation giải thích vì sao.
:::

Các tổng có nhiều số hạng tuân theo cùng quy tắc. Nếu một số hạng của $x_1 + \dots + x_n$ lớn hơn mọi số hạng khác thì độ lớn của tổng là độ lớn của số hạng này. Nếu tổng là $0$ và không phải mọi số hạng đều bằng $0$ thì có ít nhất hai số hạng đạt độ lớn lớn nhất. Ta thường dùng quy tắc ở dạng cuối cùng này.

## Đĩa

Với $a \in K$ và một số thực $r > 0$, ta viết
$$ D(a, r) = \{x \in K : \lvert x - a \rvert \leq r\} , \qquad D^{-}(a, r) = \{x \in K : \lvert x - a \rvert < r\} . $$ {#eq:labs-discs}
Tập thứ nhất là *đĩa đóng* và tập thứ hai là *đĩa mở* với bán kính $r$.

::: proposition prop:labs-discs (Đĩa trong một trường phi Archimedes)
Cho $K$ là một trường có giá trị tuyệt đối phi Archimedes.

1. Mọi điểm của một đĩa đều là tâm: nếu $b \in D(a, r)$ thì $D(b, r) = D(a, r)$. Điều này cũng đúng với các đĩa mở.
2. Hai đĩa bất kỳ, mở hoặc đóng, hoặc rời nhau, hoặc đĩa này chứa đĩa kia.
3. Mọi đĩa, mở hoặc đóng, đều vừa là tập mở vừa là tập đóng của $K$.
4. Cho $A$ và $B$ là hai đĩa rời nhau. Khi đó $\lvert a - b \rvert$ là cùng một số với mọi $a \in A$ và $b \in B$.
:::

::: proof
1. Cho $\lvert b - a \rvert \leq r$. Nếu $\lvert x - a \rvert \leq r$ thì $\lvert x - b \rvert \leq \max(\lvert x - a \rvert, \lvert a - b \rvert) \leq r$. Vậy $D(a, r) \subseteq D(b, r)$, và do tính đối xứng, hai đĩa bằng nhau. Với các đĩa mở, ta viết $<$ thay cho $\leq$.

2. Cho $c$ là một điểm chung của hai đĩa. Theo phần 1, $c$ là tâm của cả hai. Vậy mỗi đĩa là tập tất cả các $x$ sao cho $\lvert x - c \rvert$ nằm trong một khoảng $[0, r]$ hoặc $[0, r)$. Trong hai khoảng như vậy, khoảng này chứa khoảng kia.

3. Cho $A$ là một đĩa bán kính $r$. Nếu $c \in A$ thì $D^{-}(c, r) \subseteq A$ theo phần 1, nên $A$ là mở. Nếu $c \notin A$ thì $D^{-}(c, r)$ rời $A$. Thật vậy, nếu không thì hai tập có một điểm chung $d$, và phần 1 cho $c \in D^{-}(c, r) = D^{-}(d, r) \subseteq A$. Vậy phần bù của $A$ là mở, và $A$ là đóng.

4. Cho $a, a' \in A$ và $b \in B$, và gọi $r$ là bán kính của $A$. Vì $a$ là tâm của $A$ và $b \notin A$, ta có $\lvert a - a' \rvert < \lvert a - b \rvert$ trong cả hai trường hợp, đĩa đóng và đĩa mở. Vậy $\lvert a' - b \rvert = \lvert (a' - a) + (a - b) \rvert = \lvert a - b \rvert$. Bằng cách tương tự, ta có thể thay đổi $b$ trong $B$.
:::

::: lean prop:labs-discs
:::

Các từ "mở" và "đóng" trong tên gọi cho biết ta lấy bất đẳng thức nào. Trong tôpô, cả hai loại đều vừa mở vừa đóng. Theo phần 4, các khoảng trống trong @fig:labs-discs là có thật.

::: figure fig:labs-discs {fig=t5-labs-discs width=0.6}
Các đĩa trong $\mathbb{Z}_3$ có bán kính $1$, $\frac13$, $\frac19$ và $\frac{1}{27}$. Mỗi đĩa chứa ba đĩa có bán kính tiếp theo. $27$ đĩa nhỏ nhất được vẽ thành các chấm, và các số là tên của các lớp modulo $9$. Hai đĩa thì lồng nhau hoặc rời nhau.
:::

Sau đây là ba hệ quả.

*Không có mảnh liên thông.* Cho $a \neq b$ là hai điểm của một tập $M \subseteq K$. Đĩa $D^{-}(a, \lvert a - b \rvert)$ chứa $a$ và không chứa $b$, và nó vừa mở vừa đóng. Vậy $M$ không liên thông. Các tập con liên thông khác rỗng của $K$ chỉ là các tập gồm một điểm.

*Dãy Cauchy.* Một dãy $(x_n)$ trong $K$ là một dãy Cauchy ngay khi $\lvert x_{n + 1} - x_n \rvert \to 0$, vì
$$ \lvert x_{n + m} - x_n \rvert \leq \max_{0 \leq i < m} \lvert x_{n + i + 1} - x_{n + i} \rvert . $$ {#eq:labs-cauchy}
Trong $\mathbb{R}$, các tổng riêng của $1 + \frac12 + \frac13 + \cdots$ cho thấy điều kiện này không đủ. Vậy trong một trường đầy đủ với giá trị tuyệt đối phi Archimedes, một chuỗi $\sum x_n$ hội tụ khi và chỉ khi $x_n \to 0$.

*Sai số không cộng dồn.* Một tổng dài của các số gần đúng có sai số không vượt quá sai số lớn nhất của các số hạng.

::: pitfall pit:labs-radius (Từ một đĩa không suy ra được tâm và bán kính của nó)
Trong $\mathbb{Q}_3$, các đĩa $D(0, 1)$, $D(7, 1)$ và $D(0, 2)$ là cùng một tập, $\mathbb{Z}_3$, và $D^{-}(0, 3)$ cũng vậy. Mọi độ lớn khác không là một lũy thừa của $3$, nên bán kính có thể tăng từ $1$ tới một số bất kỳ nhỏ hơn $3$. Khi nói về bán kính của một đĩa trong một trường như vậy, ta muốn nói tới khoảng cách lớn nhất giữa hai điểm của đĩa. Với $\mathbb{Z}_3$, khoảng cách này là $1$.
:::

## Cây các đĩa

Ta lấy các đĩa của $\mathbb{Z}_3$ có bán kính $1, \frac13, \frac19, \dots$. Đĩa có bán kính $3^{-n}$ và tâm $a$ là lớp $a + 3^n\mathbb{Z}_3$. Nó tách thành ba lớp của $a$, $a + 3^n$ và $a + 2 \cdot 3^n$ modulo $3^{n + 1}$. Vậy dưới mỗi nút có ba nút (@fig:labs-tree).

Với mỗi bán kính, một số $x \in \mathbb{Z}_3$ thuộc đúng một đĩa. Các đĩa này tạo thành một đường đi xuống từ đỉnh, và $x$ là điểm chung duy nhất của tất cả các đĩa đó. Các chữ số của $x$ cho biết đường đi theo nhánh nào trong ba nhánh. Vậy các điểm của $\mathbb{Z}_3$ là các đường đi vô hạn (@thm:padl-expansion).

::: figure fig:labs-tree {fig=t5-labs-tree width=0.95}
Các đĩa của $\mathbb{Z}_3$ xuống tới bán kính $\frac{1}{27}$. Các nhãn trên các nhánh là các chữ số, và ở bước cuối cùng chỉ có chữ số của đường đậm được ghi. Đường này ứng với $x = \frac14$, và nó đi qua các lớp của $1$ modulo $3$, của $7$ modulo $9$ và của $7$ modulo $27$.
:::

::: example ex:labs-path (Đường đi của $\frac14$)
Ta cần các lớp của $x = \frac14$ modulo $3$, $9$ và $27$. Từ $4 \cdot 1 \equiv 1 \pmod 3$ và $4 \cdot 7 = 28 \equiv 1 \pmod{27}$, ta thấy $x \equiv 1 \pmod 3$ và $x \equiv 7 \pmod{27}$. Vì $7 = 1 + 2 \cdot 3 + 0 \cdot 9$, các chữ số đầu là $1, 2, 0$. Chữ số tiếp theo là $2$, vì $4 \cdot 61 = 244 = 3 \cdot 81 + 1$ và $61 = 7 + 2 \cdot 27$. Mọi chữ số sau đó suy ra từ
$$ \tfrac14 = 1 + 3 \cdot \frac{2}{1 - 9} = 1 + 2 \cdot 3 + 2 \cdot 3^3 + 2 \cdot 3^5 + \cdots . $$
:::

Cây cho thấy các khoảng cách. Cho $x \neq y$ trong $\mathbb{Z}_3$. Hai đường đi có một nút chung cuối cùng, và đây là đĩa nhỏ nhất chứa cả hai số. Bán kính của nó là $\lvert x - y \rvert$. Quy tắc cho tam giác là một khẳng định về ba đường đi.

::: example ex:labs-cluster (Bốn số trong cây)
Lấy $1$, $4$, $10$ và $28$. Các hiệu là $28 - 1 = 27$, rồi $10 - 1 = 9$ và $28 - 10 = 18$, và cuối cùng là $4 - 1 = 3$, $10 - 4 = 6$ và $28 - 4 = 24$. Các độ lớn $3$-adic là $\frac{1}{27}$, rồi $\frac19$ cho cả hai hiệu tiếp theo, rồi $\frac13$ cho cả ba hiệu cuối. Vậy $1$ và $28$ gần nhau nhất. Số $10$ nhập với chúng ở bán kính $\frac19$, và $4$ nhập với ba số đó ở bán kính $\frac13$.
:::

Với cả trường $\mathbb{Q}_3$, cây còn đi lên phía trên. Đĩa $\mathbb{Z}_3$ là một trong ba đĩa trong $\frac13\mathbb{Z}_3$, đĩa này lại là một trong ba đĩa trong $\frac19\mathbb{Z}_3$, và cứ tiếp tục như vậy. Khi đó mọi nút có một nút kề ở phía trên và ba nút kề ở phía dưới.

Trường $\mathbb{F}_3((t))$ cho cùng một cây. Các đĩa của nó là các tập $f + t^n\mathbb{F}_3[[t]]$, trong đó $\mathbb{F}_3[[t]]$ là vành các chuỗi lũy thừa, và một chuỗi $a_0 + a_1t + a_2t^2 + \cdots$ là đường đi với các chữ số $a_0, a_1, a_2, \dots$. Vậy cây không phân biệt được $\mathbb{Q}_3$ với $\mathbb{F}_3((t))$. Khác biệt nằm ở phép cộng. Trong $\mathbb{F}_3((t))$, các chữ số được cộng từng cặp modulo $3$, còn trong $\mathbb{Q}_3$ có số nhớ. Với $c = 3$, hai trường đẳng cự với nhau khi xem như các không gian mêtric.

::: check chk:labs-geometry
1. Trong các đĩa $D(1, \frac19)$, $D(10, \frac19)$, $D(4, \frac13)$ và $D(5, \frac13)$ của $\mathbb{Q}_3$, những đĩa nào bằng nhau, lồng nhau hoặc rời nhau?
2. Có thể có nhiều nhất bao nhiêu điểm của $\mathbb{Q}_5$ đôi một cách nhau một khoảng bằng $1$?
3. Cho $x_1 + x_2 + x_3 = 0$ trong một trường có giá trị tuyệt đối phi Archimedes với $\lvert x_1 \rvert = 5$ và $\lvert x_2 \rvert = 1$. Tìm $\lvert x_3 \rvert$.
:::
