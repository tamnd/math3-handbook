---
title: "Phần đường chéo và phần lũy linh"
source: content/A9-lie-algebras/05-semisimple-weyl/01-ssla-opening.md
source_hash: "68519b1c"
translator: agent
reviewed_by: ""
---

Hai quan sát về các môđun nhỏ dẫn đến hai định lý của chương này.

## Hai loại phần tử trong $\mathfrak{sl}_2$

Theo @eq:ssla-vm, $h$ có các trị riêng $m, m - 2, \dots, -m$ trên $V(m)$, và $e$ đưa mỗi $v_i$ đến một bội của $v_{i-1}$. Vậy $h$ là đường chéo và $e^{m+1} = 0$ trên mọi $V(m)$. Các phần tử khác cũng như vậy.

::: example ex:ssla-sl2-types (Mọi phần tử của $\mathfrak{sl}_2$ có một loại)
Cho $x \in \mathfrak{sl}_2(\mathbb{C})$. Đa thức đặc trưng của nó là $t^2 + \det x$, nên $x^2 = -(\det x) I$.

1. Nếu $\det x \neq 0$, thì $x$ có hai trị riêng khác nhau $\pm\lambda$. Vậy $x = g(\lambda h)g^{-1}$ với một ma trận khả nghịch $g$, và $x$ chéo hóa được. Chẳng hạn, $e + f$ có các trị riêng $\pm 1$.
2. Nếu $\det x = 0$, thì $x^2 = 0$, và $x$ lũy linh.

Vậy một phần tử của $\mathfrak{sl}_2$ chéo hóa được hoặc lũy linh, và chỉ $0$ là cả hai. Bây giờ lấy $x = e + h$ trên $V(2)$. Theo @eq:ssla-vm ma trận của nó là
$$ \begin{bmatrix} 2 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & -2 \end{bmatrix} . $$
Nó có ba trị riêng khác nhau $2, 0, -2$, nên nó cũng chéo hóa được. Loại không đổi khi đi từ $V(1)$ đến $V(2)$.
:::

Trong $\mathfrak{sl}_3$ một phần tử có thể không thuộc loại nào. Khi đó nó có hai phần.

::: example ex:ssla-sl3-parts (Hai phần của một ma trận trong $\mathfrak{sl}_3$)
Cho
$$ x = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & -2 \end{bmatrix} \in \mathfrak{sl}_3(\mathbb{C}) . $$
Đa thức đặc trưng của nó là $(t - 1)^2(t + 2)$. Theo [[jordan-chevalley-decomposition|phân tích Jordan-Chevalley]] (A2, @thm:minp-jordan-chevalley) ta viết $x = s + n$ với $s$ chéo hóa được, $n$ lũy linh và $sn = ns$. Phần $s$ là một đa thức theo $x$. Ta cần một đa thức $p$ với $p(t) - 1$ chia hết cho $(t - 1)^2$ và $p(-2) = -2$. Lựa chọn $p(t) = 1 - \tfrac13(t - 1)^2$ dùng được, vì $1 - \tfrac13 \cdot 9 = -2$. Vậy
$$ s = I - \tfrac13(x - I)^2 = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & -2 \end{bmatrix}, \qquad n = x - s = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix} . $$
Ta kiểm tra các khẳng định. Tích $(s - I)(s + 2I)$ bằng $0$, nên $s$ chéo hóa được với các trị riêng $1, 1, -2$. Ngoài ra $n^2 = 0$ và $sn = E_{12} = ns$. Ma trận $s$ không phải là đường chéo của $x$, một nhầm lẫn mà A2 đã cảnh báo (@pit:minp-diagonal-part).
:::

Cả hai phần có vết $0$, nên cả hai nằm trong $\mathfrak{sl}_3$ (@fig:ssla-jordan). Điều này đúng với mọi $x \in \mathfrak{sl}_n(\mathbb{C})$: $n$ lũy linh, nên $\operatorname{tr} n = 0$, và khi đó $\operatorname{tr} s = \operatorname{tr} x = 0$.

::: figure fig:ssla-jordan {fig=a9-ssla-jordan width=0.9}
Ma trận $x$ của @ex:ssla-sl3-parts là tổng của phần chéo hóa được $s$ và phần lũy linh $n$ của nó. Các phần tử khác không được tô nền. Cả ba ma trận có vết $0$, nên tổng vẫn nằm trong $\mathfrak{sl}_3$.
:::

## Các phần có thể phụ thuộc vào môđun

Với một đại số Lie không nửa đơn, loại của một phần tử là một tính chất của môđun chứ không phải của phần tử.

::: example ex:ssla-line-types (Một đường thẳng và ba môđun)
Cho $L = \mathbb{C}x$ là đại số Lie có số chiều $1$. Mọi toán tử trên một không gian $V$ biến $V$ thành một môđun trên $L$: cho $x$ tác động bằng toán tử này. Trên $V = \mathbb{C}^2$ lần lượt lấy
$$ \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \qquad \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, \qquad \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} . $$
Cùng một $x$ tác động bằng một toán tử chéo hóa được, rồi bằng một toán tử lũy linh. Trong môđun thứ ba các phần của toán tử là $I$ và $E_{12}$. Không phần nào là một bội của toán tử, nên ảnh của $L$ không chứa chúng.
:::

Điều này cho câu hỏi thứ nhất của chương. Cho $L$ nửa đơn và $x \in L$. Có phải $x$ có hai phần ngay trong $L$, được định nghĩa không cần môđun nào, và trở thành hai phần của $x$ trên mọi môđun không?

## Mọi môđun có tách được không?

Câu hỏi thứ hai nói về các môđun con.

::: example ex:ssla-v1-v1 (Một tích tensor tách được)
Cho $V = V(1) \otimes V(1)$ trên $\mathbb{C}$, với tác động $x(v \otimes w) = xv \otimes w + v \otimes xw$. Đặt
$$ w = v_0 \otimes v_1 - v_1 \otimes v_0 . $$
Từ $ev_0 = 0$ và $ev_1 = v_0$ ta được $ew = v_0 \otimes v_0 - v_0 \otimes v_0 = 0$, và $fw = v_1 \otimes v_1 - v_1 \otimes v_1 = 0$. Vậy cũng có $hw = [e, f]w = 0$, và đường thẳng $\mathbb{C}w$ là một môđun con đẳng cấu với $V(0)$.

Không gian $U$ sinh bởi $v_0 \otimes v_0$, $v_0 \otimes v_1 + v_1 \otimes v_0$ và $v_1 \otimes v_1$ cũng là một môđun con. Toán tử $f$ đưa vectơ thứ nhất đến vectơ thứ hai, và vectơ thứ hai đến $2 v_1 \otimes v_1$. Với các tên $v_0, v_1, v_2$ cho ba vectơ, đây là @eq:ssla-vm với $m = 2$. Vậy $U \cong V(2)$, và
$$ V(1) \otimes V(1) \cong V(0) \oplus V(2) . $$
:::

Ở đây đường thẳng $\mathbb{C}w$ có một phần bù. Trong môđun thứ hai của @ex:ssla-line-types, đường thẳng $\mathbb{C}e_1$ là một môđun con không có phần bù, vì nó là đường thẳng riêng duy nhất của $E_{12}$. Câu hỏi thứ hai như sau. Mọi môđun con của một môđun của một đại số nửa đơn có phần bù không?

Câu trả lời cho cả hai câu hỏi là có, trên $\mathbb{C}$ và trong số chiều hữu hạn. Ta trả lời câu thứ nhất trong Mục 5.2 cho chính $L$ và trong Mục 5.6 cho các môđun của nó. Mục 5.5 trả lời câu thứ hai.

::: check chk:ssla-opening
1. Tìm phần chéo hóa được và phần lũy linh của $\begin{bmatrix} 2 & 0 & 0 \\ 0 & -1 & 5 \\ 0 & 0 & -1 \end{bmatrix}$.
2. $e - f$ có chéo hóa được trên $\mathbb{C}$ không? Nó có lũy linh không?
3. Tìm một ma trận $x \in \mathfrak{b}_2$ có hai phần cùng nằm trong $\mathfrak{b}_2$ và cùng khác không.
:::
