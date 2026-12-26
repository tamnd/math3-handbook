---
title: Bộ ký hiệu và biểu đồ
source: content/F14-monoidal-categories/03-string-diagrams/02-strd-diagrams.md
source_hash: "865760ff"
translator: agent
reviewed_by: ""
---

Ta cần viết ra những gì để một người khác vẽ được cùng một hình? Ta cần các sợi, các hộp, và chỗ của mỗi hộp.

Trong chương này, một *từ* là một dãy hữu hạn các chữ không có dấu ngoặc, tức là một dãy chữ theo nghĩa của @def:mlch-word. Từ rỗng là $()$. Ta viết $p \, q$ cho từ $p$ rồi tới từ $q$, và viết $S^*$ cho tập hợp mọi từ gồm các chữ của một tập hợp $S$.

::: definition def:strd-signature (Bộ ký hiệu monoidal)
Một **bộ ký hiệu monoidal** $\Sigma$ gồm một tập hợp $S$, có các phần tử gọi là các *chữ*, một tập hợp $B$, có các phần tử gọi là các *hộp*, và hai ánh xạ $s, t \colon B \to S^*$. Từ $s(f)$ là *nguồn* của hộp $f$ và $t(f)$ là *đích* của nó. Ta viết $f \colon s(f) \to t(f)$.
:::

Nguồn của $f$ liệt kê các sợi đi vào $f$ từ phía trên, và đích liệt kê các sợi rời nó ở phía dưới. Cả hai từ đều có thể rỗng. Một hộp $s \colon () \to ()$ biểu thị một vô hướng.

::: example ex:strd-signature (Hai bộ ký hiệu)
1. Bộ ký hiệu của một vị nhóm có một chữ $a$ và hai hộp $m \colon a \, a \to a$ và $i \colon () \to a$, ứng với phép nhân và đơn vị.
2. Cho các ví dụ của mục này, ta lấy các chữ $a$, $b$, $c$ và các hộp $f \colon a \, b \to c$, $g \colon c \to b \, a$ và $k \colon a \to ()$.
:::

Nếu một hộp $a \to a$ được áp dụng cho từ $a \, a$, ta phải nói nó được áp dụng cho chữ $a$ nào. Vậy mỗi bước trong danh sách của ta nêu một hộp và mọi sợi ở bên cạnh nó.

::: definition def:strd-diagram (Tầng, biểu đồ)
Cho $\Sigma$ là một bộ ký hiệu monoidal. Một *tầng* là một bộ ba $(u, f, v)$ gồm một hộp $f$ và hai từ $u, v \in S^*$. Nguồn của nó là từ $u \, s(f) \, v$ và đích của nó là $u \, t(f) \, v$. Một **biểu đồ dây** $d \colon p \to q$ trên $\Sigma$ là một dãy hữu hạn các tầng $l_1, \dots, l_n$ khớp với nhau. Nghĩa là nguồn của $l_1$ là $p$, nguồn của mỗi $l_{i+1}$ là đích của $l_i$, và đích của $l_n$ là $q$. Với $n = 0$, điều này nghĩa là $p = q$, và ta viết $1_p$ cho biểu đồ này, không có tầng nào.
:::

Trong *hình* của một biểu đồ, mỗi tầng là một dải nằm ngang, với tầng thứ nhất ở trên cùng. Trong dải của $(u, f, v)$, các sợi của $u$ chạy xuống ở bên trái hộp $f$, và các sợi của $v$ ở bên phải. Trên đường biên giữa hai dải, ta đọc được một từ, như trong @fig:strd-layers.

::: figure fig:strd-layers {fig=f14-strd-layers width=0.9}
Biểu đồ của @ex:strd-three với ba tầng của nó. Các đường đứt nét cắt hình thành các dải, và từ ở bên phải mỗi đường liệt kê các sợi mà đường đó gặp. Cột bên phải cho các tầng.
:::

::: example ex:strd-three (Ba hộp)
Với các hộp $f$, $g$ và $k$ của @ex:strd-signature, ta lấy biểu đồ $a \, b \, c \to c \, b$ có các tầng $((), f, c)$, $(c, g, ())$, $(c \, b, k, ())$. Các từ trên các đường biên là $a \, b \, c$, rồi $c \, c$, rồi $c \, b \, a$, rồi $c \, b$. Hộp $f$ không chạm hai hộp kia, nên nó có thể được áp dụng muộn hơn. Điều này cho thêm hai danh sách:
$$ (a \, b, g, ()) , \ \bigl( (), f, b \, a \bigr) , \ (c \, b, k, ()) \qquad \text{và} \qquad (a \, b, g, ()) , \ (a \, b \, b, k, ()) , \ \bigl( (), f, b \bigr) . $$
Hộp $k$ dùng sợi $a$ mà $g$ tạo ra, nên $k$ luôn đi sau $g$. Ba danh sách này là tất cả các thứ tự có thể có.
:::

Ta cần ba phép toán trên các biểu đồ.

- *Hợp thành.* Với $d \colon p \to q$ và $e \colon q \to r$, gọi $e \circ d \colon p \to r$ là biểu đồ gồm các tầng của $d$, rồi tới các tầng của $e$.
- *Các sợi ở bên trái.* Với một từ $x$ và $d \colon p \to q$, gọi $x \cdot d \colon x \, p \to x \, q$ là biểu đồ có một tầng $(x \, u, f, v)$ ứng với mỗi tầng $(u, f, v)$ của $d$.
- *Các sợi ở bên phải.* Cũng như vậy, $d \cdot y \colon p \, y \to q \, y$ có các tầng $(u, f, v \, y)$.

Các quy tắc $x \cdot (e \circ d) = (x \cdot e) \circ (x \cdot d)$, $(x \, x') \cdot d = x \cdot (x' \cdot d)$ và $(x \cdot d) \cdot y = x \cdot (d \cdot y)$ đúng, và hai quy tắc đầu cũng đúng cho phía bên phải. Hai vế là cùng một danh sách các tầng.

::: check chk:strd-diagrams
1. Trên bộ ký hiệu của một vị nhóm, viết biểu đồ $a \to a$ mà trước tiên đặt $i$ ở bên trái sợi rồi áp dụng $m$.
2. Nguồn của biểu đồ $(a, m, a)$, $((), m, a)$, $((), m, ())$ là từ nào, và đích của nó là từ nào?
3. Trong danh sách nào của @ex:strd-three thì $k$ đứng cao hơn $f$?
:::
