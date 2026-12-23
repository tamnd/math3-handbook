---
title: "Không gian xạ ảnh n chiều"
source: content/G7-algebraic-varieties/02-projective-varieties/02-pvar-space.md
source_hash: "9f04546a"
translator: agent
reviewed_by: ""
---

## Điểm là đường thẳng

Các đường thẳng đi qua $0$ của Mục 1 có nghĩa với mọi số chiều và trên mọi trường.

::: definition def:pvar-space (Không gian xạ ảnh)
Ta gọi là **không gian xạ ảnh n chiều** $\mathbb{P}^n$ trên $k$ tập các không gian con một chiều của $k^{n + 1}$. Với $a = (a_0, \dots, a_n) \ne 0$ trong $k^{n + 1}$ ta viết $[a]$ hoặc $[a_0 : \dots : a_n]$ cho đường thẳng sinh bởi $a$. Các số $a_0, \dots, a_n$ là các tọa độ thuần nhất của điểm $[a]$.
:::

::: lean def:pvar-space
:::

Vậy một điểm có nhiều vectơ tọa độ. Theo định nghĩa
$$ [a] = [b] \iff b = \lambda a \text{ với một } \lambda \in k, \ \lambda \ne 0 , $$
và $[0 : \dots : 0]$ không phải là một điểm. Trong $\mathbb{P}^2$ trên $\mathbb{C}$ ta có $[2 : 4 : 1] = [4 : 8 : 2] = [1 : 2 : \tfrac12]$. Từng tọa độ riêng lẻ không có nghĩa, nhưng các tỉ số của chúng thì có, và mệnh đề $a_i = 0$ cũng vậy. Không gian $\mathbb{P}^0$ là một điểm. Ta viết $\mathbb{P}^n(K)$ cho cùng tập đó trên một trường $K$ khác, ví dụ $\mathbb{R}$ hoặc một trường hữu hạn $\mathbb{F}_q$. Với $n = 1$, $2$ và $3$ ta thường viết $[s : t]$, $[x : y : z]$ và $[x : y : z : w]$.

## Các mảnh afin chuẩn

Cố định một chỉ số $i$. Nếu $a_i \ne 0$, hãy chia cho nó. Khi đó điểm $[a]$ có đúng một vectơ tọa độ với số $1$ ở vị trí $i$, và $n$ phần tử còn lại là tự do.

::: definition def:pvar-piece (Mảnh afin chuẩn)
Với $i = 0, \dots, n$, ta gọi là **mảnh afin chuẩn** $U_i$ tập các điểm $[a] \in \mathbb{P}^n$ với $a_i \ne 0$. Ánh xạ
$$ \varphi_i : U_i \to \mathbb{A}^n , \qquad [a_0 : \dots : a_n] \longmapsto \left( \frac{a_0}{a_i}, \dots, \frac{a_{i - 1}}{a_i}, \frac{a_{i + 1}}{a_i}, \dots, \frac{a_n}{a_i} \right) , $$
là một song ánh. Ánh xạ ngược của nó đặt số $1$ vào vị trí $i$.
:::

::: lean def:pvar-piece
:::

Mỗi điểm có một tọa độ khác không nào đó, nên $\mathbb{P}^n = U_0 \cup \dots \cup U_n$. Một mảnh bỏ sót những gì? Các điểm với $a_i = 0$. Chúng là các đường thẳng đi qua $0$ trong một không gian $n$ chiều, nên chúng tạo thành một bản sao của $\mathbb{P}^{n - 1}$. Trừ khi nói khác, ta đồng nhất $\mathbb{A}^n$ với $U_0$ bởi
$$ (a_1, \dots, a_n) \longleftrightarrow [1 : a_1 : \dots : a_n] , $$ {#eq:pvar-embedding}
và ta gọi $H_\infty = \{ x_0 = 0 \}$ là *siêu phẳng ở vô cực*. Khi đó
$$ \mathbb{P}^n = \mathbb{A}^n \sqcup H_\infty = \mathbb{A}^n \sqcup \mathbb{A}^{n - 1} \sqcup \dots \sqcup \mathbb{A}^0 . $$ {#eq:pvar-cells}
Trong mặt phẳng với các chữ $x, y, z$ ta lại theo các hình của Mục 1: $(x, y)$ là $[x : y : 1]$, và $z = 0$ là đường thẳng ở vô cực. Đưa tọa độ nào ra vô cực là một lựa chọn, và @fig:pvar-pieces cho thấy lựa chọn đó làm gì với một đường cong.

::: figure fig:pvar-pieces {fig=g7-pvar-pieces width=0.98}
Đường cong $x^2 = yz$ trong ba mảnh afin chuẩn của mặt phẳng. (a) Với $z = 1$ nó là parabol $y = x^2$. (b) Với $y = 1$ nó là parabol $z = x^2$. (c) Với $x = 1$ nó là hypebol $yz = 1$. Các điểm $P = [1 : 1 : 1]$ và $Q = [2 : 4 : 1]$ xuất hiện trong cả ba hình.
:::

::: example ex:pvar-pieces (Một đường cong trong ba mảnh)
Phương trình $x^2 = yz$ không đổi tính đúng sai khi ta nhân $x$, $y$ và $z$ với $\lambda$, vì cả hai vế nhận thừa số $\lambda^2$. Vậy nó xác định một tập các điểm của $\mathbb{P}^2$. Bây giờ cho $k = \mathbb{C}$. Điểm $Q = [2 : 4 : 1]$ nằm trên đường cong. Trong mảnh $z \ne 0$ nó là $(x, y) = (2, 4)$. Trong mảnh $y \ne 0$ ta chia cho $4$, và $Q$ là $(x, z) = (\tfrac12, \tfrac14)$. Trong mảnh $x \ne 0$ nó là $(y, z) = (2, \tfrac12)$. Mảnh thứ nhất bỏ sót điểm $[0 : 1 : 0]$ của đường cong, là gốc tọa độ của hình thứ hai. Mảnh thứ ba bỏ sót $[0 : 1 : 0]$ và $[0 : 0 : 1]$.
:::

## Các không gian con tuyến tính

Với một không gian con $W$ của $k^{n + 1}$ có số chiều $r + 1$, các điểm của $\mathbb{P}^n$ nằm trong $W$ tạo thành một *không gian con tuyến tính* của $\mathbb{P}^n$ có số chiều $r$. Ta viết $\mathbb{P}(W)$ cho nó. Nó là một bản sao của $\mathbb{P}^r$: một cơ sở của $W$ cho các tọa độ thuần nhất. Với $r = 0, 1, 2$ nó là một điểm, một đường thẳng và một mặt phẳng, và với $r = n - 1$ nó là một siêu phẳng, tức tập không điểm của một dạng tuyến tính khác không. Tập rỗng là $\mathbb{P}(0)$, có số chiều $-1$. Hai điểm khác nhau $[a]$ và $[b]$ nằm trên đúng một đường thẳng, là đường thẳng $\mathbb{P}(\operatorname{span}(a, b))$. Các điểm của nó là $[sa + tb]$ với $(s, t) \ne (0, 0)$.

::: proposition prop:pvar-linear (Các không gian con tuyến tính gặp nhau) {lean="none: Mathlib has the dimension formula for subspaces, but no linear subspaces of P^n with the projective dimension and the line through a point that meets two of them"}
Cho $L$ và $M$ là các không gian con tuyến tính của $\mathbb{P}^n$ có các số chiều $r$ và $s$.

1. Nếu $r + s \ge n$ thì $L \cap M$ là một không gian con tuyến tính có số chiều ít nhất $r + s - n$. Nói riêng, nó khác rỗng.
2. Nếu $r + s = n - 1$ và $L \cap M = \emptyset$ thì qua mỗi điểm ngoài $L \cup M$ có đúng một đường thẳng gặp cả $L$ và $M$.
:::

::: proof
@exr:pvar-linear chứng minh phần 2. Với phần 1 cho $L = \mathbb{P}(V)$ và $M = \mathbb{P}(W)$. Một đường thẳng của $k^{n + 1}$ nằm trong $V$ và trong $W$ khi và chỉ khi nó nằm trong $V \cap W$, nên $L \cap M = \mathbb{P}(V \cap W)$. Theo công thức số chiều (A1, @thm:dimension-of-sum),
$$ \dim(V \cap W) = \dim V + \dim W - \dim(V + W) \ge (r + 1) + (s + 1) - (n + 1) = r + s - n + 1 . $$
Vậy $L \cap M$ có số chiều ít nhất $r + s - n$.
:::

Hai đường thẳng trong $\mathbb{P}^2$ gặp nhau, vì $1 + 1 \ge 2$. Một đường thẳng và một mặt phẳng trong $\mathbb{P}^3$ gặp nhau, và hai mặt phẳng trong $\mathbb{P}^3$ có chung một đường thẳng. Hai đường thẳng trong $\mathbb{P}^3$ không nhất thiết gặp nhau, và các đường thẳng không gặp nhau được gọi là *chéo nhau*. Phần 2 nói rằng từ mỗi điểm ngoài hai đường thẳng chéo nhau có một đường thẳng chạm cả hai.

::: pitfall pit:pvar-coordinates (Tọa độ không phải là hàm)
Lấy $k = \mathbb{C}$. Giá trị của $x$ tại $[1 : 2 : 3]$ không phải là $1$, vì $[1 : 2 : 3] = [2 : 4 : 6]$. Tỉ số $x/z$ là một hàm trên mảnh $z \ne 0$. Một đa thức như $x + 1$ không có tập không điểm trong không gian xạ ảnh: nó bằng $0$ tại vectơ $(-1, 0, 0)$ và khác không tại $(1, 0, 0)$, mà cả hai là cùng một điểm.
:::

::: check chk:pvar-space
1. Những mảnh afin chuẩn nào của $\mathbb{P}^2$ trên $\mathbb{C}$ chứa điểm $[0 : 3 : 6]$, và ở đó nó có các tọa độ nào?
2. Tìm điểm chung của các đường thẳng $x + y = z$ và $x + y = 2z$ của $\mathbb{P}^2$.
3. Hai mặt phẳng trong $\mathbb{P}^4$ luôn gặp nhau. Tại ít nhất bao nhiêu điểm? @prop:pvar-linear nói gì về hai mặt phẳng trong $\mathbb{P}^5$?
:::
