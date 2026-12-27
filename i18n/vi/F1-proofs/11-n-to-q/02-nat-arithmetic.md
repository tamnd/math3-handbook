---
title: Phép cộng, phép nhân và thứ tự trên ℕ
source: content/F1-proofs/11-n-to-q/02-nat-arithmetic.md
source_hash: "d119df5a"
translator: agent
reviewed_by: ""
---

Trong mục này, $(\mathbb{N}, 0, s)$ là một hệ Peano, và ta định nghĩa số học của nó. Mỗi phép toán đến từ định lý đệ quy, và mỗi quy tắc đến từ một chứng minh bằng quy nạp. Các chứng minh đều ngắn, nhưng hãy đọc chúng cẩn thận. Trong mỗi chứng minh, phép quy nạp chạy theo một biến, còn các biến khác giữ cố định.

## Phép cộng

Cố định $m \in \mathbb{N}$. Định lý đệ quy (@thm:recursion-theorem) với $X = \mathbb{N}$, $a = m$ và $g = s$ cho đúng một hàm $n \mapsto m + n$ sao cho
$$ m + 0 = m, \qquad m + s(n) = s(m + n) \quad \text{với mỗi } n \in \mathbb{N} . $$ {#eq:nq-add}
Làm như vậy với mỗi $m$, ta định nghĩa được tổng $m + n$ của hai số tự nhiên bất kỳ. Quy tắc thứ hai nói: để cộng thêm một bước, hãy cộng các bước bạn đã có rồi đi thêm một bước. Sau đây là $3 + 2$, với $2 = s(1)$ và $1 = s(0)$:
$$ 3 + 2 = s(3 + 1) = s(s(3 + 0)) = s(s(3)) = s(4) = 5 . $$
@fig:addition-recursion cho thấy bảng các tổng được điền theo cách này, hết cột này đến cột khác.

::: figure fig:addition-recursion {fig=f1-addition-recursion width=0.55}
Các tổng $m + n$ với $m, n$ từ 0 đến 4. Cột được tô bóng là $m + 0 = m$. Mỗi mũi tên là một lần dùng quy tắc $m + s(n) = s(m + n)$: ô tiếp theo là số liền sau của ô trước nó. Các ô có màu là phép tính $3 + 2$.
:::

Với $n = 0$, quy tắc thứ hai cho $m + 1 = m + s(0) = s(m + 0) = s(m)$. Vậy số liền sau của $m$ là $m + 1$, như trong Chương 7. Các quy tắc của @eq:nq-add nói về $m + 0$ và $m + s(n)$, với bước nằm ở bên phải. Bổ đề sau chuyển số 0 và bước sang bên trái.

::: lemma lem:nq-add-left (Số 0 và số liền sau ở bên trái)
Với mọi $m, n \in \mathbb{N}$:

1. $0 + n = n$;
2. $s(m) + n = s(m + n)$.
:::

::: proof
1. Quy nạp theo $n$. Với $n = 0$: $0 + 0 = 0$ theo @eq:nq-add. Nếu $0 + k = k$ thì $0 + s(k) = s(0 + k) = s(k)$.

2. Cố định $m$, và dùng quy nạp theo $n$. Với $n = 0$: $s(m) + 0 = s(m) = s(m + 0)$. Nếu $s(m) + k = s(m + k)$ thì
$$ s(m) + s(k) = s(s(m) + k) = s(s(m + k)) = s(m + s(k)) , $$
trong đó bước đầu và bước cuối dùng @eq:nq-add, còn bước giữa dùng giả thiết quy nạp.
:::

::: lean lem:nq-add-left
:::

::: proposition prop:nat-add-comm (Phép cộng có tính giao hoán)
Với mọi $m, n \in \mathbb{N}$, $m + n = n + m$.
:::

::: proof
Cố định $m$, và dùng quy nạp theo $n$. Với $n = 0$: $m + 0 = m = 0 + m$, theo @eq:nq-add và phần 1 của @lem:nq-add-left. Giả sử $m + k = k + m$. Khi đó
$$ m + s(k) = s(m + k) = s(k + m) = s(k) + m , $$
theo @eq:nq-add, giả thiết quy nạp, và phần 2 của @lem:nq-add-left.
:::

::: lean prop:nat-add-comm
:::

Phép cộng cũng có tính kết hợp: $(k + m) + n = k + (m + n)$. Chứng minh là một phép quy nạp ngắn theo $n$, và nó là @exr:nq-add-assoc. Từ đây trở đi, ta tự do dùng tính kết hợp và tính giao hoán, và bỏ dấu ngoặc trong các tổng.

::: proposition prop:nq-add-cancel (Luật giản ước)
Với mọi $k, m, n \in \mathbb{N}$:

1. nếu $k + m = k + n$ thì $m = n$;
2. nếu $m + n = 0$ thì $m = 0$ và $n = 0$.
:::

::: proof
1. Quy nạp theo $k$. Với $k = 0$, khẳng định là $m = n$, theo phần 1 của @lem:nq-add-left. Giả sử khẳng định đúng với $k$, và cho $s(k) + m = s(k) + n$. Theo @lem:nq-add-left, $s(k + m) = s(k + n)$. Vì $s$ là đơn ánh nên $k + m = k + n$, và giả thiết quy nạp cho $m = n$.

2. Giả sử $n \neq 0$. Theo @lem:nq-zero-or-successor, $n = s(j)$ với một $j$ nào đó, và khi đó $m + n = s(m + j) \neq 0$, vì 0 không là một số liền sau. Vậy $n = 0$, và khi đó $m = m + 0 = 0$.
:::

::: lean prop:nq-add-cancel
:::

Luật giản ước chính là sự kiện mà Chương 6 đã dùng để chứng minh rằng quan hệ của @def:int-pair có tính bắc cầu. Giờ đây nó được chứng minh từ các tiên đề.

## Phép nhân

Cố định $m$. Định lý đệ quy với $X = \mathbb{N}$, $a = 0$ và $g(x) = x + m$ cho một hàm $n \mapsto m \cdot n$ với
$$ m \cdot 0 = 0, \qquad m \cdot s(n) = m \cdot n + m . $$ {#eq:nq-mul}
Vậy phép nhân là phép cộng lặp lại: $2 \cdot 3 = 2 \cdot 2 + 2 = (2 \cdot 1 + 2) + 2 = ((2 \cdot 0 + 2) + 2) + 2 = 6$. Ta viết $mn$ thay cho $m \cdot n$, và như thường lệ, phép nhân được thực hiện trước phép cộng.

::: proposition prop:nq-mul-rules (Các quy tắc của phép nhân)
Với mọi $k, m, n \in \mathbb{N}$:

1. $0 \cdot n = 0$, $\; s(m) \cdot n = mn + n$, và $1 \cdot n = n$;
2. $k(m + n) = km + kn$;
3. $mn = nm$;
4. $(km)n = k(mn)$;
5. nếu $mn = 0$ thì $m = 0$ hoặc $n = 0$.
:::

::: proof
Ta chứng minh phần 2 và phần 5. Phần 1 là một phép quy nạp theo $n$ giống chứng minh của @lem:nq-add-left. Phần 3 là @exr:nq-mul-comm. Phần 4 là một phép quy nạp theo $n$ có dùng phần 2.

*Phần 2.* Cố định $k$ và $m$, và dùng quy nạp theo $n$. Với $n = 0$: $k(m + 0) = km = km + 0 = km + k \cdot 0$. Giả sử $k(m + j) = km + kj$. Khi đó
$$ k(m + s(j)) = k \cdot s(m + j) = k(m + j) + k = km + kj + k = km + k \cdot s(j) . $$
Các bước dùng @eq:nq-add, @eq:nq-mul, giả thiết quy nạp, và lại @eq:nq-mul.

*Phần 5.* Giả sử $m \neq 0$ và $n \neq 0$. Theo @lem:nq-zero-or-successor, $m = s(a)$ và $n = s(b)$ với các $a, b$ nào đó. Khi đó
$$ mn = m \cdot s(b) = mb + m = mb + s(a) = s(mb + a) \neq 0 . $$
:::

::: lean prop:nq-mul-rules
:::

## Thứ tự

::: definition def:nq-nat-order (Thứ tự trên ℕ)
Với $m, n \in \mathbb{N}$, $m \leq n$ nghĩa là $n = m + k$ với một $k \in \mathbb{N}$ nào đó. Ta viết $m < n$ khi $m \leq n$ và $m \neq n$.
:::

::: lean def:nq-nat-order
:::

Đây là định nghĩa mà Chương 7 đã nêu bằng lời. Bây giờ ta chứng minh rằng nó có các tính chất mà bạn chờ đợi.

::: proposition prop:nq-nat-order (ℕ được sắp thứ tự toàn phần)
Quan hệ $\leq$ là một thứ tự toàn phần trên $\mathbb{N}$ (@def:total-order). Với mọi $k, m, n \in \mathbb{N}$:

1. $m < n$ khi và chỉ khi $s(m) \leq n$;
2. nếu $m \leq n$ thì $m + k \leq n + k$ và $mk \leq nk$.
:::

::: proof
Phản xạ: $m = m + 0$. Bắc cầu: nếu $n = m + k$ và $p = n + l$ thì $p = m + (k + l)$. Phản đối xứng: nếu $n = m + k$ và $m = n + l$ thì $m + 0 = m + (k + l)$. Theo luật giản ước, $k + l = 0$, nên $k = l = 0$ theo @prop:nq-add-cancel, và $m = n$.

Toàn phần: cố định $m$, và chứng minh bằng quy nạp theo $n$ rằng $m \leq n$ hoặc $n \leq m$. Với $n = 0$: $m = 0 + m$, nên $0 \leq m$. Giả sử $m \leq n$ hoặc $n \leq m$. Có ba trường hợp.

- Nếu $m \leq n$, chẳng hạn $n = m + k$, thì $s(n) = m + s(k)$, nên $m \leq s(n)$.
- Nếu $n = m$ thì $s(n) = m + 1$, nên $m \leq s(n)$.
- Nếu $n < m$ thì $m = n + k$ với $k \neq 0$. Vậy $k = s(j)$ với một $j$ nào đó, và $m = n + s(j) = s(n) + j$ theo @lem:nq-add-left. Vậy $s(n) \leq m$.

1. Nếu $m < n$ thì $n = m + k$ với $k \neq 0$, nên $k = s(j)$ và $n = s(m) + j$, như trong trường hợp thứ ba. Ngược lại, nếu $n = s(m) + j$ thì $n = m + s(j)$, nên $m \leq n$. Và $n \neq m$, vì $m + s(j) = m + 0$ sẽ cho $s(j) = 0$ theo luật giản ước.

2. Nếu $n = m + j$ thì $n + k = (m + k) + j$ và $nk = mk + jk$, theo phần 2 của @prop:nq-mul-rules.
:::

::: lean prop:nq-nat-order
:::

Phần 1 nói rằng không có số tự nhiên nào nằm thực sự giữa $m$ và $s(m)$. Trong @sec:rationals, ta gặp một thứ tự mà điều ngược lại đúng: giữa hai số bất kỳ luôn có một số thứ ba.

::: check chk:nq-arith
1. Tính $2 \cdot 2$ từ @eq:nq-mul và @eq:nq-add, từng bước một, chỉ dùng $1 = s(0)$, $2 = s(1)$, $3 = s(2)$ và $4 = s(3)$.
2. Chứng minh của @prop:nat-add-comm dùng phần 2 của @lem:nq-add-left ở đâu?
3. Chứng minh rằng $m \leq m + n$ với mọi $m, n$, và $0 \leq n$ với mỗi $n$.
:::
