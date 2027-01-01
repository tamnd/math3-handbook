---
title: Một con bọ quay lại sau mỗi ba năm
source: content/C23-mathematical-biology/03-structured-populations/01-popm-opening.md
source_hash: "26e77e23"
translator: agent
reviewed_by: ""
---

Năm 1941, Harro Bernardelli mô tả một quần thể bọ cánh cứng có ba lớp tuổi [@bernardelli1941]. Ta lấy các con số từ bài viết của Boardman và các đồng tác giả [@boardman2007, page 6]. Một nửa số con cái sống sót từ năm thứ nhất sang năm thứ hai. Một phần ba số con đó sống sót từ năm thứ hai sang năm thứ ba. Trong năm thứ ba, mỗi con cái đẻ trung bình sáu con cái, rồi chết. Một quần thể như vậy có ổn định ở một tỉ lệ cố định giữa con non và con già không, như một quần thể chỉ có một lớp ổn định ở một mức tăng trưởng bình quân đầu cá thể cố định?

## Lần đếm mỗi năm

Ta chỉ đếm các con cái, và đếm chúng mỗi năm một lần, sau các lần sinh của năm đó. Gọi $n_1(t)$, $n_2(t)$ và $n_3(t)$ là số con cái trong năm thứ nhất, năm thứ hai và năm thứ ba của chúng tại lần đếm của năm $t$. Các con cái do những con già đẻ ra nằm trong lớp thứ nhất một năm sau. Những con sống sót của lớp thứ nhất và lớp thứ hai lên một lớp. Vậy
$$ n(t + 1) = L \, n(t) , \qquad L = \begin{pmatrix} 0 & 0 & 6 \\ 1/2 & 0 & 0 \\ 0 & 1/3 & 0 \end{pmatrix} , \qquad n(t) = \begin{pmatrix} n_1(t) \\ n_2(t) \\ n_3(t) \end{pmatrix} . $$ {#eq:popm-beetle}
Các con số là các giá trị trung bình, nên chúng không cần là số nguyên. Mô hình không có yếu tố ngẫu nhiên; @sec:popm-random-environment thêm các năm ngẫu nhiên.

## Ba năm đưa mọi điểm xuất phát trở lại

Nhân ma trận với chính nó:
$$ L^2 = \begin{pmatrix} 0 & 2 & 0 \\ 0 & 0 & 3 \\ 1/6 & 0 & 0 \end{pmatrix} , \qquad L^3 = L^2 L = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:popm-beetle-cube}
Vậy $n(t + 3) = n(t)$ với mọi điểm xuất phát và mọi $t$. Quần thể không tăng lên và cũng không bị tuyệt chủng, nhưng nó cũng không đứng yên.

::: example ex:popm-beetle-sixty (Sáu mươi con trong mỗi lớp)
Boardman và các đồng tác giả xuất phát với 60 con cái trong mỗi lớp [@boardman2007, page 7]. Theo @eq:popm-beetle, ba lần đếm tiếp theo là
$$ \begin{pmatrix} 60 \\ 60 \\ 60 \end{pmatrix} \to \begin{pmatrix} 360 \\ 30 \\ 20 \end{pmatrix} \to \begin{pmatrix} 120 \\ 180 \\ 10 \end{pmatrix} \to \begin{pmatrix} 60 \\ 60 \\ 60 \end{pmatrix} . $$
Các tổng là 180, 410, 310 và 180. Tỉ lệ giữa các tuổi thay đổi mỗi năm, và nó quay lại sau ba năm.
:::

## Chỉ một phân bố tuổi giữ nguyên

Gọi $N(t) = n_1(t) + n_2(t) + n_3(t)$ là tổng, và gọi $p(t) = n(t) / N(t)$ là vectơ các tỉ phần, tức là phân bố tuổi. Ma trận $L$ khả nghịch, vì $L^3 = I$, nên $n(t) \ne 0$ với mọi $t$ khi $n(0) \ne 0$.

::: example ex:popm-beetle-fixed (Phân bố cố định)
Cho $n(0) \ge 0$ với $n(0) \ne 0$. Khi đó $p(t)$ hội tụ khi $t \to \infty$ khi và chỉ khi $n(0)$ là một bội của $(6, 3, 1)$. Trong trường hợp đó, $p(t) = (0.6, 0.3, 0.1)$ với mọi $t$.

*Chứng minh.* Dãy $p(t)$ có chu kỳ 3, vì $n(t + 3) = n(t)$. Một dãy tuần hoàn chỉ hội tụ khi nó là dãy hằng. Vậy giả sử $p(1) = p(0)$. Khi đó $L n(0) = c \, n(0)$ với $c = N(1)/N(0) > 0$. Áp dụng $L$ thêm hai lần: $n(0) = L^3 n(0) = c^3 n(0)$, nên $c = 1$ và $L n(0) = n(0)$. Viết theo tọa độ, điều này nói rằng $n_1 = 6 n_3$, $n_2 = n_1/2$ và $n_3 = n_2/3$, nên $n(0) = n_3 (6, 3, 1)$. Ngược lại, $L (6, 3, 1) = (6, 3, 1)$, nên điểm xuất phát này giữ nguyên các tỉ phần của nó.
:::

Các trị riêng của $L$ giải thích điều này. Đa thức đặc trưng là $\det(zI - L) = z^3 - 1$, nên các trị riêng là $1$, $e^{2\pi i/3}$ và $e^{-2\pi i/3}$. Cả ba đều có môđun 1. Không trị riêng nào có môđun lớn hơn các trị riêng khác, nên không có một hướng duy nhất nào chiếm ưu thế.

## Trung bình qua ba năm

Lần đếm không ổn định, nhưng trung bình của nó qua ba năm thì ổn định. Với mọi điểm xuất phát,
$$ \frac{1}{3} \big( n(0) + n(1) + n(2) \big) = \frac{1}{3} (I + L + L^2) \, n(0) = \frac{n_1(0) + 2 n_2(0) + 6 n_3(0)}{18} \begin{pmatrix} 6 \\ 3 \\ 1 \end{pmatrix} . $$ {#eq:popm-beetle-mean}
Để kiểm tra điều này, cộng $I$, $L$ và $L^2$ từ @eq:popm-beetle và @eq:popm-beetle-cube. Ba cột của tổng là $(1, 1/2, 1/6)$, $(2, 1, 1/3)$ và $(6, 3, 1)$. Mỗi cột là một bội của $(6, 3, 1)$, với các hệ số $1/6$, $1/3$ và $1$.

Các trọng số $1$, $2$ và $6$ có một ý nghĩa. Một con cái trong năm thứ ba của nó có 6 con cái ở lần đếm tiếp theo. Một con cái trong năm thứ hai sống thêm một năm với xác suất $1/3$ rồi đẻ 6 con cái, nên nó có giá trị bằng 2 con cái. Một con mới sinh có giá trị bằng $\frac{1}{2} \cdot \frac{1}{3} \cdot 6 = 1$ con cái. Vậy tổng có trọng số $V(t) = n_1(t) + 2 n_2(t) + 6 n_3(t)$ đếm số con cái mà lần đếm của năm $t$ sẽ sinh ra. Nó không thay đổi từ năm này sang năm khác:
$$ V(t + 1) = 6 n_3(t) + 2 \cdot \frac{n_1(t)}{2} + 6 \cdot \frac{n_2(t)}{3} = V(t) . $$
Các trọng số này là các giá trị sinh sản của @sec:popm-growth.

## Một năm thứ hai có sinh đẻ

Bây giờ ta đổi một con số. Cho mỗi con cái trong năm thứ hai cũng đẻ một con cái. Ma trận mới là
$$ \tilde L = \begin{pmatrix} 0 & 1 & 6 \\ 1/2 & 0 & 0 \\ 0 & 1/3 & 0 \end{pmatrix} , \qquad \det(zI - \tilde L) = z^3 - \frac{z}{2} - 1 . $$ {#eq:popm-beetle-two}
Đa thức có một lần đổi dấu trong các hệ số, nên nó có đúng một nghiệm dương, $\lambda = 1.16537$. Tích của ba nghiệm là 1, nên hai nghiệm kia có môđun $\lambda^{-1/2} = 0.9264$. Bây giờ nghiệm dương có môđun lớn hơn các nghiệm khác.

::: example ex:popm-beetle-forget (Con bọ đã đổi quên điểm xuất phát của nó)
Xuất phát với một con cái mới sinh, $n(0) = (1, 0, 0)$. Các tổng với $t = 0, 1, \dots, 12$ là

| $t$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $N(t)$ | 1 | 0.5 | 0.667 | 1.25 | 0.833 | 1.292 | 1.667 |
| $t$ | 7 | 8 | 9 | 10 | 11 | 12 | |
| $N(t)$ | 1.479 | 2.125 | 2.406 | 2.542 | 3.328 | 3.677 | |

Tại $t = 12$, các tỉ phần là $(0.6161, 0.3144, 0.0694)$. Vectơ riêng của $\lambda$ có tổng các phần tử bằng 1 là $w = (0.6444, 0.2765, 0.0791)$, và các tỉ phần dần tới nó. Mỗi năm, khoảng cách tới $w$ được nhân với khoảng $0.9264/1.16537 = 0.795$. Theo @thm:popm-growth, mọi điểm xuất phát đều quên phân bố tuổi của nó theo cách này. Hàm `Leslie` của phần ví dụ dựng cả hai ma trận, và phép thử `TestBeetle` kiểm tra $L^3 = I$, nghiệm $\lambda$ và các tỉ phần.
:::

Điều gì đã thay đổi? Trong $L$, mỗi con cái được sinh ra đúng ba năm sau mẹ của nó. Một dòng dõi chỉ đi qua lớp thứ nhất tại các bội của 3 năm. Trong $\tilde L$, một con cái có thể làm mẹ ở tuổi 2 hoặc ở tuổi 3, và ước chung lớn nhất của 2 và 3 là 1. @prop:popm-primitive chứng minh rằng ước số này quyết định vấn đề cho mọi ma trận Leslie.

::: pitfall pit:popm-fixed-not-stable (Một phân bố cố định nhưng không hút)
Con bọ có một vectơ dương $w = (6, 3, 1)$ với $L w = w$. Ta dễ muốn nói rằng mọi điểm xuất phát đều dần tới phân bố này. Điều đó sai: từ $(1, 0, 0)$, các tỉ phần là $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$ rồi lại như vậy. Một vectơ riêng dương của một ma trận có các phần tử $\ge 0$ chỉ hút các điểm xuất phát khác nếu trị riêng của nó có môđun lớn hơn hẳn môđun của mọi trị riêng khác. Với $L$, cả ba trị riêng đều có môđun 1.
:::

::: check chk:popm-opening
1. Cho con bọ của @eq:popm-beetle xuất phát với 100 con cái mới sinh. Tìm $n(1)$, $n(2)$ và $n(3)$.
2. Chỉ ra rằng $V(t) = n_1 + 2 n_2 + 6 n_3$ không phải là hằng số với $\tilde L$. Những lớp nào làm nó tăng?
3. Kiểm tra từ các hệ số của $z^3 - z/2 - 1$ rằng hai nghiệm phức của nó có môđun $\lambda^{-1/2}$.
:::
