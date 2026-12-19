---
title: Các mô hình không chuẩn
source: content/F2-logic/10-peano-arithmetic/04-pa-nonstandard.md
source_hash: "1523c263"
translator: agent
reviewed_by: ""
---

Chương 8 đã dựng một mô hình của $\operatorname{Th}(\mathfrak{N})$ không đẳng cấu với $\mathfrak{N}$. Mục này tìm thứ tự của mỗi mô hình đếm được thuộc loại này, chỉ dùng các tiên đề của $\mathsf{PA}$.

## Phần tử chuẩn và phần tử không chuẩn

::: definition def:pa-standard-element (Phần tử chuẩn)
Cho $\mathfrak{M}$ là một mô hình của $\mathsf{PA}$. Một phần tử của $M$ là *chuẩn* khi nó là giá trị $\bar{n}^{\mathfrak{M}}$ của một số hạng số, và là *không chuẩn* trong trường hợp ngược lại. Tập các phần tử chuẩn là *phần chuẩn* của $\mathfrak{M}$. Mô hình là *không chuẩn* khi nó có một phần tử không chuẩn.
:::

::: lean def:pa-standard-element
:::

::: proposition prop:pa-standard-initial (Phần chuẩn là một đoạn đầu)
Cho $\mathfrak{M} \models \mathsf{PA}$.

1. Ánh xạ $n \mapsto \bar{n}^{\mathfrak{M}}$ là đơn ánh và giữ $0$, $S$, $+$, $\cdot$ và $<$.
2. Nếu $b < \bar{n}^{\mathfrak{M}}$, thì $b$ là chuẩn. Mỗi phần tử không chuẩn nằm trên mỗi phần tử chuẩn.
3. $\mathfrak{M} \cong \mathfrak{N}$ khi và chỉ khi $\mathfrak{M}$ không phải là không chuẩn.
:::

::: proof
Phần 1 là @prop:pa-numerals. Trong phần 2, $b$ là một trong các giá trị của $\bar{0}, \dots, \overline{n - 1}$, theo phần 3 của @prop:pa-numerals. Nếu $c$ không chuẩn và $n \in \mathbb{N}$, thì $c \neq \bar{n}^{\mathfrak{M}}$, và nếu $c < \bar{n}^{\mathfrak{M}}$ thì $c$ sẽ là chuẩn. Vậy $\bar{n}^{\mathfrak{M}} < c$ theo phần 2 của @prop:pa-order. Với phần 3: nếu mỗi phần tử đều chuẩn, ánh xạ của phần 1 là toàn ánh, nên nó là một đẳng cấu. Nếu $h \colon \mathfrak{N} \to \mathfrak{M}$ là một đẳng cấu, thì $h(n) = \bar{n}^{\mathfrak{M}}$ bằng quy nạp theo $n$, nên mỗi phần tử đều chuẩn.
:::

Vậy một mô hình của $\mathsf{PA}$ bắt đầu bằng một bản sao của $\mathbb{N}$, và các phần tử không chuẩn của nó, nếu có, nằm trên bản sao này. Chúng tồn tại nhờ tính compact.

::: theorem thm:pa-nonstandard-exists (Mô hình không chuẩn tồn tại)
Cho $T$ là một tập câu của $\mathcal{L}_A$ đúng trong $\mathfrak{N}$, chẳng hạn $\mathsf{PA}$ hay $\operatorname{Th}(\mathfrak{N})$. Khi đó $T$ có một mô hình không chuẩn đếm được.
:::

::: proof
Đây là chứng minh của @prop:lsk-nonstandard-n với $T$ thay cho $\operatorname{Th}(\mathfrak{N})$. Thêm một hằng $c$, và đặt $T' = T \cup \{ \bar{n} < c : n \in \mathbb{N} \}$. Một phần hữu hạn của $T'$ chỉ nhắc tới $\bar{n} < c$ với $n \leq m$, và $\mathfrak{N}$ với $c = m + 1$ là một mô hình của nó. Theo @thm:lsk-compactness và @cor:henk-countable-model, $T'$ có một mô hình đếm được. Trong mô hình đó, $c$ nằm trên mỗi phần tử chuẩn, nên nó không chuẩn.
:::

::: lean thm:pa-nonstandard-exists
:::

## Các khối

Cố định một mô hình không chuẩn $\mathfrak{M}$ của $\mathsf{PA}$. Một phần tử không chuẩn $c$ nằm trên $\bar{n}$, nên theo Q8 và @prop:pa-add-commutative, $c = d + \bar{n}$ với một phần tử $d$, phần tử này duy nhất nhờ luật giản ước. Ta viết $c - \bar{n}$ cho $d$. Viết $a \sim b$ khi $b = a + \bar{n}$ hoặc $a = b + \bar{n}$ với một $n \in \mathbb{N}$ nào đó: hai phần tử cách nhau một khoảng hữu hạn. Các lớp của $\sim$ là các *khối* của $\mathfrak{M}$.

::: lemma lem:pa-blocks (Các khối)
Cho $\mathfrak{M}$ là một mô hình không chuẩn của $\mathsf{PA}$.

1. $\sim$ là một quan hệ tương đương, và phần chuẩn là một trong các lớp của nó.
2. Cho $c$ không chuẩn. Ánh xạ $k \mapsto c + \bar{k}$ với $k \geq 0$ và $k \mapsto c - \overline{(-k)}$ với $k < 0$ là một đẳng cấu thứ tự từ $(\mathbb{Z}, <)$ lên khối của $c$.
3. Nếu $a < b$ và $a \not\sim b$, thì $a' < b'$ với mỗi $a' \sim a$ và mỗi $b' \sim b$.
:::

::: proof
1. $a = a + \bar{0}$, định nghĩa có tính đối xứng, và $(a + \bar{m}) + \bar{n} = a + \overline{m + n}$ theo tính kết hợp và @prop:pa-numerals. Các phần tử chuẩn là $0 + \bar{n}$.
2. Ánh xạ giữ thứ tự theo phần 5 của @prop:pa-order. Mỗi $b \sim c$ là $c + \bar{n}$ hoặc $c - \bar{n}$, nên ánh xạ là toàn ánh. Không có phần tử nào nằm hẳn giữa $c + \bar{k}$ và $c + \overline{k + 1} = S(c + \bar{k})$, theo phần 3 của @prop:pa-order.
3. Trước hết, $a + \bar{n} < b$ với mỗi $n$. Nếu không, $a < b \leq a + \bar{n}$, nên $b = a + S(z)$ với $S(z) \leq \bar{n}$. Khi đó $S(z)$ là chuẩn theo @prop:pa-standard-initial, và $a \sim b$. Giờ $a' \leq a + \bar{m}$ và $b' \geq b - \bar{n}$ với một $m$ và $n$ nào đó, trong đó $b$ không chuẩn vì nó nằm trên $a$ trong một khối khác. Nếu $b - \bar{n} \leq a + \bar{m}$, thì $b \leq a + \overline{m + n}$, điều đã bị loại trừ. Vậy $a' \leq a + \bar{m} < b - \bar{n} \leq b'$.
:::

Theo phần 3, các khối được sắp thứ tự: một khối nằm dưới một khối khác khi mọi phần tử của nó đều nằm dưới. Phần chuẩn là khối nhỏ nhất. @fig:pa-z-blocks cho thấy một phần tử không chuẩn và hai khối quanh nó.

::: figure fig:pa-z-blocks {fig=f2-pa-z-blocks width=0.95}
Ba khối của một mô hình không chuẩn. Khối của $c$ chứa $\dots, c - 1, c, c + 1, \dots$, một bản sao của $\mathbb{Z}$. Dưới nó là khối của $d$, trong đó $c = d + d$ hoặc $c = d + d + 1$, và trên nó là khối của $c + c$. Giữa hai khối bất kỳ trong số đó có vô hạn khối.
:::

## Kiểu thứ tự

Cho $\mathbb{Q} \times \mathbb{Z}$ thứ tự trong đó $(p, k) < (p', k')$ khi $p < p'$, hoặc $p = p'$ và $k < k'$. Đây là một bản sao của $\mathbb{Z}$ cho mỗi số hữu tỉ, với các bản sao xếp theo thứ tự của $\mathbb{Q}$. Cho $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$ là thứ tự với $\mathbb{N}$ đứng trước và $\mathbb{Q} \times \mathbb{Z}$ nằm trên nó.

::: theorem thm:pa-order-type (Kiểu thứ tự của một mô hình không chuẩn đếm được)
Cho $\mathfrak{M}$ là một mô hình không chuẩn đếm được của $\mathsf{PA}$. Khi đó $(M, <^{\mathfrak{M}})$ đẳng cấu với $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$.
:::

::: proof
Cho $B$ là tập các khối khác phần chuẩn, sắp thứ tự như trên. Nó đếm được và khác rỗng. Ta chỉ ra rằng nó là một thứ tự trù mật không có điểm đầu mút.

*Không có khối nhỏ nhất.* Cho $c$ không chuẩn. Theo @prop:pa-division, $c = d + d$ hoặc $c = d + d + \bar{1}$ với một $d$ nào đó. Khi đó $d$ không chuẩn, vì tổng của các phần tử chuẩn là chuẩn. Nếu $d \sim c$, thì $c = d + \bar{n}$ với một $n$ nào đó, và luật giản ước cho $d = \bar{n}$ hoặc $d + \bar{1} = \bar{n}$. Cả hai đều làm $d$ là chuẩn. Vậy khối của $d$ nằm dưới khối của $c$.

*Không có khối lớn nhất.* Nếu $c + c = c + \bar{n}$, thì $c = \bar{n}$ theo luật giản ước. Vậy $c + c \not\sim c$, và khối của $c + c$ nằm trên khối của $c$.

*Tính trù mật.* Cho $a < b$ nằm trong hai khối không chuẩn khác nhau, và cho $b = a + e$. Khi đó $e$ không chuẩn, vì $a \not\sim b$. Viết $e = f + f$ hoặc $e = f + f + \bar{1}$, và đặt $d = a + f$. Như ở bước đầu, $f$ không chuẩn. Giờ $d = a + f$, và $b = d + f$ hoặc $b = d + f + \bar{1}$. Vậy $d$ nằm trên $a$ một khoảng không chuẩn và nằm dưới $b$ một khoảng không chuẩn, và khối của nó nằm hẳn giữa các khối của chúng.

Theo định lý Cantor (@thm:dfn-cantor), có một đẳng cấu $g \colon (\mathbb{Q}, <) \to B$. Chọn một phần tử $c_p$ trong khối $g(p)$ cho mỗi $p \in \mathbb{Q}$. Gửi $n \in \mathbb{N}$ tới $\bar{n}^{\mathfrak{M}}$ và $(p, k)$ tới phần tử của $g(p)$ cho bởi phần 2 của @lem:pa-blocks với $c = c_p$. Ánh xạ này là một song ánh, vì mỗi phần tử nằm trong đúng một khối. Nó giữ thứ tự bên trong mỗi khối theo @lem:pa-blocks, và giữa các khối nhờ cách chọn $g$.
:::

Chứng minh chỉ dùng $\mathsf{PA}$ qua các luật của phép cộng, thứ tự và phép chia cho $\bar{2}$. Với các mô hình không đếm được, các khối vẫn tạo thành một thứ tự trù mật không có điểm đầu mút, nhưng nó không còn là một bản sao của $\mathbb{Q}$ nữa.

::: check chk:pa-nonstandard
1. Cho $c$ không chuẩn. Chứng minh rằng $c - \bar{1}$ không chuẩn. Có phần tử không chuẩn nhỏ nhất không?
2. Trong chứng minh của @thm:pa-order-type, tại sao tổng của hai phần tử chuẩn là chuẩn?
3. Cho $c$ không chuẩn. $c$ và $c \cdot c$ có nằm trong cùng một khối không?
:::
