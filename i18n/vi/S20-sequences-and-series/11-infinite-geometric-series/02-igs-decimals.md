---
title: "Số thập phân vô hạn tuần hoàn"
source: content/S20-sequences-and-series/11-infinite-geometric-series/02-igs-decimals.md
source_hash: "f80311c3"
translator: agent
reviewed_by: ""
---

Ở S6, phép chia nhiều chữ số đã cho các [[repeating-decimal|số thập phân vô hạn tuần hoàn]], chẳng hạn $\frac13 = 0.\overline{3}$. Các chữ số của một số thập phân không có điểm kết thúc là các số hạng của một chuỗi:
$$ 0.d_1d_2d_3\ldots = \frac{d_1}{10} + \frac{d_2}{100} + \frac{d_3}{1000} + \dots $$
Số thập phân biểu thị tổng của chuỗi này. Các tổng riêng của nó là các số thập phân mà ta nhận được khi dừng lại sau $n$ chữ số. Khi các chữ số lặp lại, chuỗi là một chuỗi cấp số nhân, hoặc là một tổng ngắn cộng với một chuỗi cấp số nhân.

Chương 10 đã tìm được $0.333\ldots = \frac13$ trong @ex:inf-thirds và $0.999\ldots = 1$ trong @pit:inf-reach, bằng các tổng riêng. @thm:igs-sum cho cả hai kết quả chỉ trong một dòng. Số thập phân $0.\overline{3}$ có $a = \frac{3}{10}$ và $r = \frac{1}{10}$, nên nó bằng $\frac{3/10}{9/10} = \frac13$. Tương tự, $0.\overline{9} = \frac{9/10}{9/10} = 1$.

## Thêm về $0.\overline{9}$

Lúc đầu, nhiều người không tin rằng $0.\overline{9} = 1$. @pit:inf-reach trả lời ý kiến phản đối “số thập phân không bao giờ tới được 1”. Sau đây là hai ý kiến phản đối khác và các câu trả lời.

1. “$0.\overline{9}$ là số cuối cùng đứng trước 1.” Không có số cuối cùng nào đứng trước 1. Nếu $x < 1$, thì $\frac{x + 1}{2}$ nằm giữa $x$ và 1.
2. “Một số không thể có hai cách viết thập phân.” Nó có thể. Mọi số thập phân hữu hạn, trừ số 0, đều có một dạng thứ hai kết thúc bằng các chữ số 9: $0.5 = 0.4\overline{9}$ và $2.37 = 2.36\overline{9}$.

Một số người còn nói rằng $0.\overline{9}$ “ngày càng gần 1”. Các tổng riêng thay đổi, nhưng tổng là một số cố định, cố định như $\frac13$. Hãy nói “các tổng riêng tiến tới 1, và tổng bằng 1”.

## Mọi số thập phân vô hạn tuần hoàn đều là phân số

Mẹo của @sec:igs-formula cho một phân số một cách nhanh chóng. @fig:igs-shift cho thấy mẹo này với $x = 0.\overline{12}$: nhân với 100 để dịch khối hai chữ số đi một lần, rồi trừ.

::: figure fig:igs-shift {fig=s20-igs-shift width=0.9}
Các chữ số của $100x = 12.121212\ldots$ ở hàng trên và của $x = 0.121212\ldots$ ở hàng dưới. Sau dấu thập phân, hai hàng có cùng các chữ số ở cùng các vị trí, nên chúng triệt tiêu nhau khi ta trừ. Chỉ còn lại $99x = 12$.
:::

Vậy $99x = 12$ và $x = \frac{12}{99} = \frac{4}{33}$. Với chuỗi, $0.\overline{12} = \frac{12}{100} + \frac{12}{100^2} + \dots = \frac{12/100}{1 - 1/100} = \frac{12}{99}$, cùng phân số đó. Chuỗi cho thấy vì sao mẹo này an toàn: tổng tồn tại.

::: example ex:igs-start (Một số thập phân có phần mở đầu)
Trong $0.1\overline{6}$, chữ số 1 không lặp lại. Tách số thập phân: $0.1\overline{6} = \frac{1}{10} + 0.0\overline{6}$. Phần thứ hai là $\frac{6}{100} + \frac{6}{1000} + \dots = \frac{6/100}{9/10} = \frac{6}{90} = \frac{1}{15}$. Vậy $0.1\overline{6} = \frac{1}{10} + \frac{1}{15} = \frac{3 + 2}{30} = \frac16$.
:::

::: theorem thm:igs-fraction (Số thập phân vô hạn tuần hoàn là phân số)
Cho $x = 0.A\overline{B}$, trong đó $A$ là một khối gồm $m \ge 0$ chữ số xuất hiện một lần và $B$ là một khối gồm $k \ge 1$ chữ số lặp lại. Đọc $A$ và $B$ như các số tự nhiên. Khi đó
$$ x = \frac{A}{10^m} + \frac{B}{10^m\left(10^k - 1\right)}, $$
nên $x$ là một phân số của hai số tự nhiên.
:::

::: proof
Khối $A$ cho $\frac{A}{10^m}$. Bản sao thứ nhất của $B$ chiếm các vị trí $m + 1$ đến $m + k$, nên nó cho $\frac{B}{10^{m+k}}$. Mỗi bản sao tiếp theo nằm xa hơn $k$ vị trí, nên nó cho một giá trị nhỏ hơn $10^k$ lần. Các bản sao của $B$ tạo thành một chuỗi cấp số nhân với $a = \frac{B}{10^{m+k}}$ và $r = \frac{1}{10^k}$, và $|r| < 1$. Theo @thm:igs-sum, tổng của chúng là
$$ \frac{B/10^{m+k}}{1 - 1/10^k} = \frac{B}{10^{m+k} - 10^m} = \frac{B}{10^m\left(10^k - 1\right)}. $$
Cộng thêm $\frac{A}{10^m}$. Cả hai phần đều là phân số của các số tự nhiên, nên $x$ cũng vậy.
:::

Với $0.\overline{12}$, ta có $m = 0$, $B = 12$ và $k = 2$, nên $x = \frac{12}{99}$. Một khối $k$ chữ số lặp lại ngay sau dấu thập phân cho mẫu số $99\ldots9$ với $k$ chữ số 9.

S6 đã chứng minh chiều ngược lại: phép chia nhiều chữ số của một phân số hoặc kết thúc hoặc lặp lại (@prop:rep-repeat). Hai kết quả này cùng nói rằng các phân số chính là các số thập phân hữu hạn hoặc vô hạn tuần hoàn. Vậy một số thập phân không kết thúc và cũng không lặp lại thì không phải là một phân số. Một ví dụ là $0.101001000100001\ldots$, với thêm một chữ số 0 trong mỗi khoảng.

::: check chk:igs-decimals
1. Viết $0.\overline{7}$ và $0.\overline{27}$ dưới dạng phân số tối giản.
2. Viết $0.8\overline{3}$ dưới dạng phân số.
3. Viết $1.2\overline{9}$ dưới dạng số thập phân hữu hạn.
:::
