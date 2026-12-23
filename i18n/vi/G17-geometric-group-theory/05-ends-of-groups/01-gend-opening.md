---
title: "Đi ra vô cực"
source: content/G17-geometric-group-theory/05-ends-of-groups/01-gend-opening.md
source_hash: "e306871e"
translator: agent
reviewed_by: ""
---

Cho $X$ là một đồ thị với tập đỉnh $V$, và cho $K \subseteq V$ là một tập hữu hạn. Ta viết $X \setminus K$ cho đồ thị còn lại khi bỏ đi các đỉnh của $K$ và mọi cạnh tại các đỉnh đó. Đồ thị này tách thành các thành phần liên thông, và ta xem một thành phần như tập các đỉnh của nó. Một số thành phần hữu hạn, một số vô hạn. Ta hỏi có bao nhiêu thành phần vô hạn.

::: example ex:gend-first (Ba nhóm)
**Các số nguyên.** Cho $X$ là đồ thị Cayley của $\mathbb{Z}$ với phần tử sinh $1$, và đặt $K = \{ -n, \dots, n \}$. Khi đó $X \setminus K$ có hai thành phần, gồm các số lớn hơn $n$ và các số nhỏ hơn $-n$. Mỗi tập hữu hạn nằm trong một tập $K$ như vậy. Do đó một tập hữu hạn không bao giờ để lại nhiều hơn hai thành phần vô hạn.

**Lưới điểm trong mặt phẳng.** Cho $X$ là đồ thị Cayley của $\mathbb{Z}^2$, và cho $K$ là hình vuông $[-n, n]^2$ gồm các điểm. Ở ngoài $K$, bạn có thể đi vòng quanh hình vuông, nên $X \setminus K$ liên thông. Với vành $K = \{ (p, q) : \max(|p|, |q|) = n \}$ thì có hai thành phần, nhưng một trong hai là phần bên trong của vành, và nó hữu hạn.

**Nhóm tự do.** Cho $X$ là đồ thị Cayley của $F_2$ với cơ sở $a, b$, tức là cây $T_4$. Đặt $K = B(n)$. Với mỗi phần tử $g$ có độ dài $n + 1$, các phần tử có từ rút gọn bắt đầu bằng $g$ tạo thành một thành phần. Mỗi phần tử ở ngoài $B(n)$ thuộc một trong các thành phần này. Có $4 \cdot 3^n$ từ rút gọn có độ dài $n + 1$, nên có $4 \cdot 3^n$ thành phần vô hạn.
:::

Cây này có vô số đầu, vì số $4 \cdot 3^n$ không bị chặn. Liệu một nhóm có thể để lại đúng ba thành phần vô hạn, với mỗi tập hữu hạn đủ lớn? Một đồ thị thì có thể: hãy nối ba tia tại một điểm. Nhưng một đồ thị Cayley trông như nhau khi nhìn từ mỗi đỉnh của nó, và @fig:gend-three cho thấy vì sao điều này loại trừ số $3$.

::: figure fig:gend-three {fig=g17-gend-three width=0.95}
Ba đầu cho một đầu thứ tư. Bên trái, một tập hữu hạn $K$ để lại ba thành phần vô hạn. Bên phải, một phần tử $g$ của nhóm đưa $K$ ra xa vào trong thành phần thứ nhất $C$, tức là phần ở bên phải đường nét đứt. Quanh $gK$ lại có ba thành phần vô hạn. Một thành phần chứa $K$, và hai thành phần kia, $D_1$ và $D_2$, nằm trong $C$. Vậy $K$ và $gK$ cùng nhau để lại ít nhất bốn thành phần.
:::

::: example ex:gend-generators (Các phần tử sinh khác)
Lấy $\mathbb{Z}$ với các phần tử sinh $1$ và $2$. Bây giờ việc bỏ đi đỉnh $0$ không tách đồ thị, vì cạnh từ $-1$ đến $1$ vẫn còn. Việc bỏ đi $\{ 0, 1 \}$ thì tách đồ thị, và các đoạn lớn hơn để lại hai thành phần vô hạn như trước. Vậy một tập $K$ riêng lẻ nói lên rất ít. Điều quan trọng là dáng điệu với mọi tập hữu hạn đủ lớn.
:::

Trong các Mục 5.2 đến 5.4, ta bỏ đi các tập đỉnh hữu hạn, vì cách này hợp với mêtric. Từ Mục 5.5 trở đi, ta bỏ đi các tập cạnh hữu hạn, vì cạnh dễ đếm hơn. Trong một đồ thị hữu hạn địa phương, cả hai cách cho cùng các đầu. Lý do là một tập đỉnh hữu hạn chỉ có hữu hạn cạnh, và một tập cạnh hữu hạn chỉ có hữu hạn đầu mút.

::: check chk:gend-opening
1. Đồ thị Cayley của $\mathbb{Z}$ với các phần tử sinh $1$ và $3$ có bao nhiêu thành phần vô hạn sau khi bạn bỏ đi $0$, $1$ và $2$?
2. Bỏ một đỉnh khỏi đồ thị Cayley của $\mathbb{Z}/2 * \mathbb{Z}/3$ (@exr:wmet-triangle-tree). Còn lại bao nhiêu thành phần?
3. Tìm một tập đỉnh hữu hạn của đồ thị Cayley của $\mathbb{Z}^2$ sao cho khi bỏ nó đi thì còn lại đúng năm thành phần.
:::
