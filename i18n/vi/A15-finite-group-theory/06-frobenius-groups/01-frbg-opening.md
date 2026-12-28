---
title: "Chín điểm được di chuyển theo hai cách"
source: content/A15-finite-group-theory/06-frobenius-groups/01-frbg-opening.md
source_hash: "2389485b"
translator: agent
reviewed_by: ""
---

Chín điểm của @fig:frbg-opening là các phần tử của trường $\mathbb{F}_9 = \{s + ti : s, t \in \mathbb{F}_3\}$, trong đó $i^2 = -1$. Tám phần tử khác 0 của nó tạo thành một nhóm cyclic, sinh bởi $1 + i$. Bốn trong số đó là bình phương, đó là $1$, $-1$, $i$ và $-i$. Bốn phần tử còn lại là $\pm 1 \pm i$.

## Hai nhóm ánh xạ

Nhóm thứ nhất rất quen thuộc. Nó gồm mọi ánh xạ $x \mapsto ax + b$ với $a \ne 0$. Trong nhóm thứ hai, dạng của ánh xạ phụ thuộc vào $a$.

$$
\begin{aligned} G_1 &= \{x \mapsto ax + b : a, b \in \mathbb{F}_9, \ a \ne 0\}, \\ G_2 &= \{x \mapsto ax + b : a \text{ là bình phương}\} \cup \{x \mapsto ax^3 + b : a \text{ không là bình phương}\} . \end{aligned}
$$ {#eq:frbg-two-groups}

Trong $G_2$, số $a$ cũng khác 0. Phép lập phương là một tự đẳng cấu của trường, vì $(x + y)^3 = x^3 + y^3$ trong đặc số 3. Ngoài ra $x^9 = x$ với mọi $x$.

$G_2$ có đóng dưới phép hợp thành không? Lấy hợp thành của hai ánh xạ thuộc dạng thứ hai:
$$
c(ax^3 + b)^3 + d = ca^3x^9 + cb^3 + d = (ca^3)x + (cb^3 + d) .
$$
Nếu $a$ và $c$ không là bình phương, thì $ca^3$ là một bình phương, và kết quả có dạng thứ nhất. Tương tự, một ánh xạ thuộc dạng thứ nhất và một ánh xạ thuộc dạng thứ hai có hợp thành thuộc dạng thứ hai. Vậy $G_2$ là một tập hữu hạn các hoán vị đóng dưới phép hợp thành, nên nó là một nhóm. Cả hai nhóm có $8 \cdot 9 = 72$ phần tử.

## Hai nhóm có gì chung

Lấy hai điểm khác nhau $x_1, x_2$ và hai điểm khác nhau $y_1, y_2$. Có bao nhiêu phần tử của nhóm gửi $x_1$ tới $y_1$ và $x_2$ tới $y_2$? Đặt $u = x_1 - x_2$ và $v = y_1 - y_2$.

Trong $G_1$, ta cần $v = au$. Vậy $a = v/u$, rồi $b = y_1 - ax_1$. Có đúng một ánh xạ như thế. Trong $G_2$, ta cần $v = au$ với $a$ là bình phương, hoặc $v = au^3$ với $a$ không là bình phương. Các số $v/u$ và $v/u^3$ sai khác nhau một nhân tử là bình phương $u^2$. Vậy cả hai đều là bình phương hoặc cả hai đều không là bình phương. Nếu chúng là bình phương, chỉ dạng thứ nhất có thể xảy ra, còn nếu không, chỉ dạng thứ hai có thể xảy ra. Một lần nữa, có đúng một ánh xạ.

Vậy trong mỗi nhóm, có đúng một phần tử đưa một cặp có thứ tự cho trước gồm hai điểm khác nhau tới một cặp như thế cho trước.

## Hai nhóm khác nhau ở đâu

Xét các phần tử giữ cố định điểm 0. Trong $G_1$, chúng là các ánh xạ $x \mapsto ax$. Chúng tạo thành một nhóm cyclic cấp 8, sinh bởi $x \mapsto (1 + i)x$. Trong $G_2$, chúng là các ánh xạ $x \mapsto ax$ với $a$ là bình phương và $x \mapsto ax^3$ với các $a$ còn lại. Bình phương của một ánh xạ loại thứ hai là $x \mapsto a \cdot a^3x = a^4x$. Vì $a$ không là bình phương, ta có $a^4 = -1$. Vậy cả bốn ánh xạ loại thứ hai có cấp 4. Các ánh xạ $x \mapsto \pm ix$ cũng có cấp 4, và chỉ $x \mapsto -x$ có cấp 2. Nhóm có một phần tử cấp 2 và sáu phần tử cấp 4, nên nó là nhóm quaternion $Q_8$.

@fig:frbg-opening cho thấy các phần tử sinh của cả hai nhóm con ổn định. Các nhóm $G_1$ và $G_2$ không đẳng cấu với nhau. Nhóm thứ nhất có các phần tử cấp 8, còn nhóm thứ hai không có phần tử nào như thế.

## Các ánh xạ không có điểm bất động

Những ánh xạ nào di chuyển cả chín điểm? Các phép tịnh tiến $x \mapsto x + b$ với $b \ne 0$ có tính chất này. Ngoài chúng và phép đồng nhất, mọi ánh xạ khác có đúng một điểm bất động. Với $x \mapsto ax + b$ và $a \ne 1$, điểm này là $b/(1 - a)$. Với $x \mapsto ax^3 + b$, phương trình là $x - ax^3 = b$. Vế trái cộng tính theo $x$. Nếu nó bằng 0 với một $x \ne 0$ nào đó, thì $ax^2 = 1$, và khi đó $a$ là một bình phương. Vậy ánh xạ $x \mapsto x - ax^3$ là đơn ánh trên chín điểm, nên nó là song ánh. Có đúng một nghiệm.

Phép đếm cho kết quả như nhau trong cả hai nhóm.

| Loại phần tử | Số lượng |
| --- | --- |
| phép đồng nhất | 1 |
| không có điểm bất động | 8 |
| có đúng một điểm bất động | $9 \cdot 7 = 63$ |

Có chín điểm, và mỗi điểm được giữ cố định bởi bảy phần tử khác 1. Trong cả hai nhóm, các phần tử không có điểm bất động cùng với phép đồng nhất tạo thành một nhóm con, đó là nhóm các phép tịnh tiến.

Đây có phải chỉ là một sự tình cờ của các công thức? Nếu hai hoán vị di chuyển mọi điểm, tích của chúng vẫn có thể có một điểm bất động. Trong $S_4$ trên bốn điểm, ba tích của hai chuyển vị rời nhau và sáu 4-chu trình di chuyển mọi điểm. Cùng với phép đồng nhất, ta có 10 phần tử. Không có nhóm con nào của $S_4$ có cấp 10, vì 10 không phải là ước của 24.

$G_1$ và $G_2$ khác với $S_4$ ở điểm nào? Trong hai nhóm này, chỉ phép đồng nhất giữ cố định hai điểm. Điều kiện này là đủ. Trong một nhóm bắc cầu hữu hạn mà chỉ phép đồng nhất giữ cố định hai điểm, các phần tử không có điểm bất động cùng với phép đồng nhất tạo thành một nhóm con. Đây là định lý của Frobenius trong A8 (@thm:bpq-frobenius-kernel). Chứng minh của nó dùng các đặc trưng, và định lý này là điểm xuất phát của chương.

## Ba câu hỏi

Gọi $N$ là nhóm con gồm các phép tịnh tiến và $H$ là nhóm con ổn định của 0. Các câu hỏi của chương nói về những cặp như thế trong trường hợp tổng quát.

1. Những nhóm nào có thể xuất hiện làm $H$? Ta đã thấy một nhóm cyclic và một nhóm quaternion (Mục 6.4).
2. Những nhóm nào có thể xuất hiện làm $N$? Trong ví dụ của ta, $N$ là abel (Mục 6.6).
3. Xét hai cặp có thứ tự bất kỳ, mỗi cặp gồm hai điểm khác nhau. Trong những nhóm nào luôn có đúng một phần tử đưa cặp thứ nhất tới cặp thứ hai (Mục 6.7)?

::: check chk:frbg-opening
1. Tìm điểm bất động của ánh xạ $x \mapsto (1 + i)x^3 + 1$.
2. $G_1$ và $G_2$ có chung những phần tử nào? Có bao nhiêu phần tử như thế?
3. Cho $D_n$ tác động lên các đỉnh của một đa giác đều có $n \ge 3$ đỉnh. Với những $n$ nào thì các phần tử không có đỉnh bất động, cùng với phép đồng nhất, tạo thành một nhóm con?
:::
