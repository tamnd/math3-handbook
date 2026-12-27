---
title: "Thế nào là một thuật toán tốt"
source: content/C7-combinatorial-optimization/01-graph-problems/03-gopt-good-algorithm.md
source_hash: "a743d233"
translator: agent
reviewed_by: ""
---

## Đa thức và hàm mũ

Giả sử một máy tính thực hiện $10^9$ bước mỗi giây. Với 20 thị trấn có khoảng $6 \cdot 10^{16}$ lộ trình, và mỗi lộ trình một bước thì mất gần hai năm. Một thuật toán $n^3$ bước giải xong 20 thị trấn trong 8000 bước, và 1000 thị trấn trong một giây. @fig:gopt-growth so sánh số lộ trình với ba đa thức.

::: figure fig:gopt-growth {fig=c7-gopt-growth width=0.85}
Số lộ trình $(n-1)!/2$ của $n$ thị trấn (đường liền có chấm) và các đa thức $n^2$ (đường chấm), $n^3$ (đường nét đứt) và $n^5$ (đường liền mảnh), trên thang lôgarit. Số lộ trình vượt $n^2$ tại $n = 6$, vượt $n^3$ tại $n = 7$ và vượt $n^5$ tại $n = 10$.
:::

Một lũy thừa lớn hơn dời điểm cắt sang phải, ngoài ra không thay đổi gì. Vì vậy D12 gọi một thuật toán là nhanh nếu nó chạy trong thời gian đa thức theo kích thước của đầu vào (@def:npc-class-p). Một thuật toán $n^{50}$ bước là đa thức nhưng vô dụng trong thực tế, nên cách gọi này chỉ là một bộ lọc thô. Đổi lại, nó không phụ thuộc vào máy tính.

## Các bước với những số dài

Có hai cách đếm số bước của một thuật toán có chi phí. Bạn có thể đếm các phép tính trên bit. Hoặc bạn có thể đếm các bước số học, trong đó một phép cộng hai số là một bước, dù hai số dài đến đâu. Cách đếm thứ hai gần với một chương trình hơn. Khi nào thì cách đếm này đáng tin?

Hãy bắt đầu với số 2 và bình phương nó, hết lần này đến lần khác.
$$
2, \quad 4, \quad 16, \quad 256, \quad 65536, \quad 4294967296, \quad \dots
$$
Sau $k$ bước, số thu được là $2^{2^k}$, và nó có $2^k + 1$ chữ số nhị phân. Sau 8 bước, nó có 257 chữ số. Sau 40 bước, nó có hơn $10^{12}$ chữ số, nhiều hơn sức chứa của bộ nhớ một máy tính thông thường. Vậy một cận cho số bước số học là chưa đủ. Ta còn cần một cận cho độ dài của các số.

::: definition def:gopt-strongly-polynomial (Thuật toán đa thức mạnh) {lean="none: Mathlib không có mô hình các bước số học với một cận cho kích thước của các số"}
Cho đầu vào của một thuật toán gồm $N$ đối tượng, trong đó mỗi đỉnh, mỗi cạnh, mỗi phần tử và mỗi số hữu tỉ là một đối tượng. Một bước số học là một phép cộng, trừ, nhân, chia hoặc so sánh hai số hữu tỉ. Thuật toán đó là một **thuật toán đa thức mạnh** nếu có các đa thức $p$ và $q$ sao cho

1. số bước số học cùng với mọi bước khác nhiều nhất là $p(N)$;
2. với mỗi đầu vào hữu tỉ có kích thước $L$, mỗi số xuất hiện trong lần chạy có kích thước nhiều nhất là $q(L)$.
:::

Cận trong điều kiện thứ nhất là như nhau với một chi phí bằng 5 và một chi phí bằng năm triệu. Các bước khác là các bước trên địa chỉ, danh sách và đỉnh, như trong máy RAM theo từ của D12 (@def:amz-word-ram).

Một thuật toán đa thức mạnh chạy trong thời gian đa thức. Để thấy điều này, hãy để ý rằng $N \le L$. Có nhiều nhất $p(L)$ bước, và mỗi bước làm việc với các số có nhiều nhất $q(L)$ bit. Các cách tính học ở trường, kèm theo việc rút gọn mỗi kết quả bằng thuật toán Euclid, cần số bước trên bit nhiều nhất bằng một đa thức.

Ở đây, làm tròn *không* phải là một bước số học. Với hàm $\lfloor x \rfloor$, một chương trình có thể tách một số dài thành từng bit của nó, và khi đó vài bước trên các số dài có thể làm công việc của rất nhiều bước. Một thuật toán có làm tròn vẫn có thể là đa thức, nhưng @def:gopt-strongly-polynomial không áp dụng cho nó.

- Các thuật toán Dijkstra, Kruskal và Floyd-Warshall (@thm:gra-floyd-warshall) là đa thức mạnh. Chúng cộng và so sánh. Nếu không có chu trình nào có chi phí âm, thì mỗi số trong một lần chạy là tổng của nhiều nhất $2n$ chi phí, nên nó ngắn.
- Thuật toán Euclid tìm ước chung lớn nhất là đa thức. Nó không phải là đa thức mạnh: đầu vào chỉ có 2 số, mà số bước lại tăng theo độ dài của chúng.

## Phép khử giữ cho các số ngắn

Phép khử giải một hệ gồm $n$ phương trình tuyến tính với khoảng $n^3$ bước số học (@prop:elimination-count). Mỗi phần tử trụ kéo theo các phép nhân và phép trừ. Các số có lớn lên như khi bình phương lặp lại không?

::: example ex:gopt-elimination (Ba phần tử trụ)
Cho
$$
A = \begin{pmatrix} 2 & 1 & 1 & 3 \\ 1 & 3 & 2 & 1 \\ 1 & 1 & 4 & 2 \\ 3 & 2 & 1 & 5 \end{pmatrix}.
$$
Phần tử trụ thứ nhất là 2, và các hàng bên dưới trở thành
$$
\begin{pmatrix} 0 & \tfrac{5}{2} & \tfrac{3}{2} & -\tfrac12 \\[2pt] 0 & \tfrac12 & \tfrac72 & \tfrac12 \\[2pt] 0 & \tfrac12 & -\tfrac12 & \tfrac12 \end{pmatrix}, \qquad\text{rồi}\qquad \begin{pmatrix} 0 & 0 & \tfrac{16}{5} & \tfrac35 \\[2pt] 0 & 0 & -\tfrac45 & \tfrac35 \end{pmatrix}, \qquad\text{rồi}\qquad \begin{pmatrix} 0 & 0 & 0 & \tfrac34 \end{pmatrix}.
$$
Ở giai đoạn thứ hai, mẫu số có thể là $2 \cdot 2 \cdot 5 = 20$, nhưng nó chỉ là 5. Các mẫu số đến từ định thức. Định thức của các khối vuông ở góc trên bên trái của $A$ với 1, 2, 3 và 4 hàng là 2, 5, 16 và 12. Các phần tử trụ là các thương $\frac{2}{1}$, $\frac{5}{2}$, $\frac{16}{5}$ và $\frac{12}{16} = \frac34$. Phần tử $-\frac45$ cũng theo quy tắc đó: các hàng 1, 2, 4 và các cột 1, 2, 3 có định thức $-4$.
:::

Một *định thức con* của một ma trận là định thức của một phần vuông của nó: bạn chọn $k$ hàng và $k$ cột, theo thứ tự bất kỳ. Với $k = 0$, nó bằng 1. Định thức con của một ma trận có các phần tử ngắn thì ngắn. Nếu mọi phần tử là số nguyên có giá trị tuyệt đối nhiều nhất $B$, với $B \ge 1$, thì công thức của @thm:det-formula có $k!$ tích, mỗi tích gồm $k$ phần tử, nên
$$
\lvert \det \rvert \le k!\, B^k \le (kB)^k ,
$$ {#eq:gopt-det-size}
và kích thước nhiều nhất là $k \log_2(kB) + 3$ bit.

::: theorem thm:gopt-gauss (Phép khử là đa thức mạnh) {lean="none: Mathlib không có phép khử với một cận cho kích thước của các phần tử"}
Cho $A$ là một ma trận hữu tỉ cỡ $m \times n$ và $r = \min(m, n)$. Phép khử có đổi hàng đưa $A$ về dạng bậc thang với nhiều nhất $2mnr + mn$ bước số học. Sau mỗi phần tử trụ, mỗi phần tử của ma trận là thương của hai định thức con của $A$. Vậy phép khử là đa thức mạnh.
:::

::: proof
*Phần 1: số bước.* Thuật toán đi lần lượt qua các cột. Trong mỗi cột, nó so sánh với 0 các phần tử nằm dưới những hàng trụ trước đó. Việc này cần nhiều nhất $m$ phép so sánh, và $mn$ phép cho tất cả các cột. Nếu tìm thấy một phần tử khác không, nó đưa hàng của phần tử đó lên và lấy phần tử đó làm phần tử trụ. Sau đó mỗi hàng trong số ít hơn $m$ hàng bên dưới nhận một phép chia để có hệ số nhân, rồi nhiều nhất $n - 1$ phép nhân và $n - 1$ phép trừ. Như vậy một phần tử trụ cần ít hơn $2mn$ bước. Có nhiều nhất $r$ phần tử trụ.

*Phần 2: các phần tử.* Xét ma trận sau $k$ phần tử trụ. Gọi $i_1, \dots, i_k$ là số thứ tự trong $A$ của các hàng trụ, theo thứ tự của các phần tử trụ, và $j_1 < \dots < j_k$ là các cột trụ. Gọi $p_1, \dots, p_k$ là các phần tử trụ. Lấy một hàng không phải hàng trụ, có số thứ tự $i$ trong $A$, và một cột $j$. Gọi $x$ là phần tử hiện nằm ở hàng và cột này.

Xét phần vuông của ma trận hiện tại với các hàng $i_1, \dots, i_k, i$ và các cột $j_1, \dots, j_k, j$, theo thứ tự này. Thuật toán chỉ thay đổi hàng $i_l$ bằng cách cộng vào đó các bội của các hàng $i_1, \dots, i_{l-1}$, và chỉ thay đổi hàng $i$ bằng cách cộng vào đó các bội của $i_1, \dots, i_k$. Vậy các phép biến đổi không ra khỏi những hàng này. Chúng không làm thay đổi định thức của phần vuông (@thm:det-elimination), và nó vẫn bằng định thức của cùng phần vuông đó trong $A$. Dưới mỗi phần tử trụ, các phần tử đều bằng 0, nên phần vuông là ma trận tam giác trên với đường chéo $p_1, \dots, p_k, x$. Theo @prop:triangular-det, định thức của nó là $p_1 \cdots p_k\, x$. Cùng lập luận đó, bỏ đi hàng $i$ và cột $j$, cho một phần vuông có định thức $p_1 \cdots p_k \ne 0$. Do đó
$$
x = \frac{\det A[i_1, \dots, i_k, i;\ j_1, \dots, j_k, j]}{\det A[i_1, \dots, i_k;\ j_1, \dots, j_k]} ,
$$ {#eq:gopt-entry}
trong đó các dấu ngoặc vuông liệt kê các hàng và các cột. Các phần tử của một hàng trụ không thay đổi sau khi hàng đó đã có phần tử trụ, nên chúng có dạng này với một $k$ nhỏ hơn.

*Phần 3: kích thước.* Trước hết, cho $A$ có các phần tử nguyên với giá trị tuyệt đối nhiều nhất $B$, trong đó $B \ge 1$. Tử số và mẫu số trong @eq:gopt-entry có nhiều nhất $r$ hàng, nên theo @eq:gopt-det-size mỗi định thức có nhiều nhất $r \log_2(rB) + 3$ bit. Thương ở dạng tối giản không dài hơn. Một hệ số nhân là thương của hai phần tử trong cùng một cột, và hai phần tử này có cùng mẫu số trong @eq:gopt-entry. Vậy nó cũng là thương của hai định thức con. Một tích mà thuật toán đem trừ là hiệu của một phần tử trước và sau bước đó, nên kích thước của nó có một cận cùng loại. Vì $r$, $\log_2 B$ và $\log_2 r$ đều nhiều nhất bằng kích thước $L$ của đầu vào, tất cả các cận này là đa thức theo $L$.

Với các phần tử hữu tỉ, gọi $D$ là tích của tất cả các mẫu số. Nó có nhiều nhất $L$ bit, và $DA$ là một ma trận nguyên mà các phần tử có nhiều nhất $2L$ bit. Phép khử của $DA$ có cùng các hệ số nhân, và các phần tử của nó bằng $D$ lần các phần tử ứng với $A$. Vậy các phần tử ứng với $A$ cũng có kích thước đa thức.
:::

Một chương trình còn phải giữ các số ở dạng tối giản. Nếu không, tử số và mẫu số có thể lớn lên như khi bình phương lặp lại, dù số mà chúng biểu diễn vẫn ngắn. @fig:gopt-squaring cho thấy cả hai lần chạy với một ma trận 8 hàng. Các phần tử của ma trận là các chữ số, do chương trình tạo ra bằng một bộ sinh nhỏ. Ở dạng tối giản, phần tử dài nhất có 37 bit. Không rút gọn, nó có 27809 bit. Trong @exr:gopt-fractions, bạn tìm ra lý do. Việc rút gọn một phân số cần thuật toán Euclid. Đó là một lượng công việc đa thức trên các bit, và số bước số học không tính đến nó. Trong @exr:gopt-bareiss, bạn thấy một phép khử chỉ dùng số nguyên và không cần ước chung.

::: figure fig:gopt-squaring {fig=c7-gopt-squaring width=0.85}
Số bit của số dài nhất sau $k$ bước, trên thang lôgarit. Đường nét đứt có hình vuông: bình phương lặp lại số 2, với 257 bit sau 8 bước. Đường chấm có hình tam giác: phép khử một ma trận $8 \times 8$ mà không rút gọn phân số, với 27809 bit sau 7 phần tử trụ. Đường liền có chấm: cùng phép khử đó ở dạng tối giản, với nhiều nhất 37 bit. Với phân số, tử số và mẫu số được tính chung.
:::

Phép khử cho nhiều hơn dạng bậc thang. Hãy áp dụng nó cho ma trận $[A \mid b]$ để giải $Ax = b$, và đặt các ẩn không có phần tử trụ bằng 0. Khi đó các ẩn còn lại lần lượt hiện ra, từ hàng cuối đi lên. Theo quy tắc Cramer, chúng là thương của các định thức con của $[A \mid b]$ với cùng một mẫu số $d$. Các phần tử của một hàng cũng có một mẫu số chung $d'$. Vậy mọi tổng riêng của các tích có mẫu số $d d'$, và tử số của chúng cũng ngắn. Do đó hạng, một nghiệm, định thức và ma trận nghịch đảo của một ma trận hữu tỉ đều có thuật toán đa thức mạnh.

Có phải mọi bài toán có thuật toán đa thức đều có thuật toán đa thức mạnh không? Với bài toán quy hoạch tuyến tính, chưa có thuật toán đa thức mạnh nào được biết trong một bài báo đã qua bình duyệt. Phần ghi chú của Chương 2 cho biết tình hình vào tháng 12 năm 2026.

::: check chk:gopt-good-algorithm
1. Một thuật toán tìm số lớn nhất trong $n$ số bằng $n - 1$ phép so sánh. Nó có phải là đa thức mạnh không?
2. Một chương trình đọc một danh sách $x_1, \dots, x_n$ và bắt đầu với $y = 2$. Ở vòng $i$, nó gán cho $y$ giá trị mới $y \cdot y + x_i$. Điều kiện nào của định nghĩa không được thỏa mãn?
3. Trong @ex:gopt-elimination, hãy viết phần tử $\frac72$ của giai đoạn thứ nhất dưới dạng thương của hai định thức con của $A$.
:::
