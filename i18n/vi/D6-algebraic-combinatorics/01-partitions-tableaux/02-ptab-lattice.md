---
title: "Phân hoạch và dàn Young"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/02-ptab-lattice.md
source_hash: "6c6dcd86"
translator: agent
reviewed_by: ""
---

Mục này cố định ngôn ngữ của cả cuốn sách. Sau đó nó đặt mọi phân hoạch của mọi số vào một tập sắp thứ tự duy nhất, và đọc một bảng Young chuẩn như một đường đi trong tập đó.

## Biểu đồ

Ta viết một [[integer-partition|phân hoạch]] dưới dạng $\lambda = (\lambda_1, \lambda_2, \dots)$ với $\lambda_1 \geq \lambda_2 \geq \cdots$, và thêm các số không vào cuối khi cần, nên $\lambda_i = 0$ với $i > \ell(\lambda)$. Ở đây $\ell(\lambda)$ là số phần khác $0$. Cỡ của phân hoạch là $\lvert \lambda \rvert = \lambda_1 + \lambda_2 + \cdots$, và $\lambda \vdash n$ có nghĩa là $\lvert \lambda \rvert = n$. Phân hoạch rỗng $\emptyset$ có cỡ $0$. Một lũy thừa chỉ các phần bằng nhau: $(3, 1^2) = (3, 1, 1)$.

[[young-diagram|Biểu đồ Young]] của $\lambda$ (@def:symr-young-diagram) là tập các ô $(i, j)$ với $i \geq 1$ và $1 \leq j \leq \lambda_i$. Số thứ nhất là hàng, và các hàng đi xuống theo trang, như trong một ma trận. A8 cũng gọi chúng là các ô. Ta dùng cùng một chữ cho một phân hoạch và biểu đồ của nó, nên $c \in \lambda$ nói rằng $c$ là một ô của $\lambda$. Một tập hữu hạn các ô là một biểu đồ khi và chỉ khi, cùng với mỗi ô $(i, j)$, nó chứa mọi ô $(i', j')$ với $1 \leq i' \leq i$ và $1 \leq j' \leq j$. Phép đối xứng qua đường chéo chính cho biểu đồ của [[conjugate-partition|phân hoạch liên hợp]] $\lambda'$, và $\lambda'_j$ là độ dài của cột $j$ của $\lambda$.

Mỗi ô $c = (i, j)$ của $\lambda$ có hai số. Độ dài móc của ô (@def:ytab-hook) là

$$
h(c) = (\lambda_i - j) + (\lambda'_j - i) + 1 ,
$$ {#eq:ptab-hook}

và số nội dung của ô là $j - i$. Số nội dung không đổi dọc theo mỗi đường chéo; Chương 4 cần đến nó. Một ô của $\lambda$ là một góc nếu $\lambda$ bỏ đi ô đó vẫn là một biểu đồ. Một ô nằm ngoài $\lambda$ là thêm được nếu $\lambda$ cùng với ô đó là một biểu đồ.

## Thứ tự

::: definition def:ptab-young-lattice (Dàn Young) {lean="none: Mathlib có thứ tự theo sự chứa nhau trên YoungDiagram, nhưng không có xích hay hạng cho thứ tự đó"}
**Dàn Young** $\mathbb{Y}$ là tập mọi phân hoạch, với mọi cỡ $n \geq 0$, được sắp thứ tự theo sự chứa nhau của biểu đồ. Vậy $\mu \subseteq \lambda$ có nghĩa là $\mu_i \leq \lambda_i$ với mọi $i$. Một xích bão hòa từ $\mu$ đến $\lambda$ là một dãy phân hoạch $\mu = \lambda^{(0)}, \lambda^{(1)}, \dots, \lambda^{(r)} = \lambda$ trong đó mỗi phân hoạch phủ phân hoạch đứng ngay trước nó. Độ dài của xích là $r$.
:::

Trong A8, cùng tập sắp thứ tự này đã cho các bậc của các đặc trưng của $S_n$ (@sec:symr-lattice). Ở đó $\lambda$ phủ $\mu$ khi $\lambda$ có thêm một ô so với $\mu$. Điều này khớp với quan hệ phủ trong thứ tự chứa nhau. Giả sử $\mu \subset \lambda$ và $\lvert \lambda \rvert \geq \lvert \mu \rvert + 2$. Lấy hàng $i$ đầu tiên có $\mu_i < \lambda_i$. Khi đó, nếu $i > 1$ thì $\mu_{i-1} = \lambda_{i-1} \geq \lambda_i > \mu_i$, nên có thể thêm ô $(i, \mu_i + 1)$ vào $\mu$. Kết quả nằm ngặt giữa $\mu$ và $\lambda$.

Một dãy lá phiếu có hình dạng $\lambda$ là một từ trên các chữ $1, 2, \dots$ có $\lambda_i$ chữ $i$ với mỗi $i$. Từ đó phải thỏa mãn một điều kiện: với mỗi $i \geq 1$, mỗi phần đầu của từ có số chữ $i$ ít nhất bằng số chữ $i + 1$. Thứ tự A, B, A, C, A, B là dãy lá phiếu $1\,2\,1\,3\,1\,2$ có hình dạng $(3, 2, 1)$.

::: proposition prop:ptab-chains (Xích, bảng Young và dãy lá phiếu) {lean="none: một phát biểu về xích các biểu đồ; Mathlib có SemistandardYoungTableau nhưng không có bảng Young chuẩn và không có dãy lá phiếu"}

1. $\mathbb{Y}$ là một dàn. Supremum của $\lambda$ và $\mu$ là hợp $\lambda \cup \mu$ của hai biểu đồ, và infimum là giao $\lambda \cap \mu$. Các hàng của chúng là $\max(\lambda_i, \mu_i)$ và $\min(\lambda_i, \mu_i)$.
2. Nếu $\mu \subseteq \lambda$ thì có một xích bão hòa từ $\mu$ đến $\lambda$, và mỗi xích như vậy có độ dài $\lvert \lambda \rvert - \lvert \mu \rvert$.
3. Các xích bão hòa từ $\emptyset$ đến $\lambda$, các bảng Young chuẩn có hình dạng $\lambda$ và các dãy lá phiếu có hình dạng $\lambda$ tương ứng song ánh với nhau. Bước $k$ của xích thêm ô của $\lambda$ chứa số $k$, và chữ thứ $k$ là hàng của ô này.
:::

::: proof
Với phần 1, dãy các số $\max(\lambda_i, \mu_i)$ không tăng, và dãy các số $\min(\lambda_i, \mu_i)$ cũng vậy. Vậy cả hai đều là phân hoạch. Biểu đồ của chúng là hợp và giao. Hợp là tập ô nhỏ nhất chứa cả hai biểu đồ, nên nó là supremum. Tương tự, giao là infimum.

Với phần 2, mỗi bước của một xích bão hòa thêm một ô, nên độ dài là $\lvert \lambda \rvert - \lvert \mu \rvert$. Nếu $\mu \neq \lambda$, ta đã thấy ở trên rằng có thể thêm một ô nào đó của $\lambda$ vào $\mu$. Ta lặp lại việc này cho đến khi đạt tới $\lambda$.

Với phần 3, cho một xích từ $\emptyset$ đến $\lambda$, và viết $k$ vào ô được thêm ở bước $k$. Các ô chứa số nhiều nhất là $k$ tạo thành biểu đồ $\lambda^{(k)}$. Nếu một ô $c$ nằm bên phải $c'$ trong hàng của nó hoặc bên dưới $c'$ trong cột của nó, thì mỗi biểu đồ chứa $c$ đều chứa $c'$. Vậy số trong ô $c'$ nhỏ hơn, và bảng Young là chuẩn. Ngược lại, cho $T$ là một bảng Young chuẩn có hình dạng $\lambda$. Các ô chứa số nhiều nhất là $k$ tạo thành một biểu đồ, vì các số bên trái một ô và các số bên trên ô đó đều nhỏ hơn. Các biểu đồ này cho một xích, và hai ánh xạ là nghịch đảo của nhau.

Bây giờ hãy đọc hàng của các ô được thêm ở các bước $1, 2, \dots$ của một xích. Trong $k$ chữ đầu tiên, chữ $i$ xuất hiện đúng $\lambda^{(k)}_i$ lần. Vậy điều kiện về dãy lá phiếu nói rằng $\lambda^{(k)}_i \geq \lambda^{(k)}_{i+1}$ với mọi $i$ và $k$. Đó là điều kiện để mỗi $\lambda^{(k)}$ là một phân hoạch.
:::

Ta viết $f^\lambda$ cho số bảng Young chuẩn có hình dạng $\lambda$, với $f^\emptyset = 1$. Theo phần 3, đó là số xích bão hòa từ $\emptyset$ đến $\lambda$. Ô chứa số $n$ là một góc, nên với $\lvert \lambda \rvert = n \geq 1$

$$
f^\lambda = \sum_{\mu} f^\mu , \qquad \text{tổng lấy trên mọi } \mu \text{ mà } \lambda \text{ phủ.}
$$ {#eq:ptab-recurrence}

@fig:ptab-lattice vẽ các phân hoạch nhỏ nhất cùng với các quan hệ phủ giữa chúng.

::: figure fig:ptab-lattice {fig=d6-ptab-lattice width=0.95}
Dàn Young đến cỡ 5. Mỗi đường nối thêm một ô. Đoạn từ $(2)$ đến $(3, 2)$ được vẽ bằng màu. Đoạn này có sáu phần tử và ba xích bão hòa, mỗi xích có độ dài 3.
:::

Một xích không nhất thiết bắt đầu tại $\emptyset$. Ba xích từ $(2)$ đến $(3, 2)$ thêm ba ô: một ô ở hàng thứ nhất và hai ô ở hàng thứ hai. Thứ tự các bước là tự do, chỉ trừ một điều kiện: ô $(2, 1)$ đến trước ô $(2, 2)$. Các ô $(1, 1)$ và $(1, 2)$ không đóng vai trò gì trong phép đếm này. Mục tiếp theo bỏ chúng đi.

::: check chk:ptab-lattice
1. Tìm supremum và infimum của $(4, 1, 1)$ và $(3, 3)$, cùng với cỡ của chúng.
2. Viết xích và dãy lá phiếu của bảng Young $125|34$.
3. Có bao nhiêu xích bão hòa từ $(1)$ đến $(3, 1)$?
:::
