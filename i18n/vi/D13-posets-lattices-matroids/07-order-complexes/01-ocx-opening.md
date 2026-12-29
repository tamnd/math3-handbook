---
title: "Một lục giác trong dàn Boole"
source: content/D13-posets-lattices-matroids/07-order-complexes/01-ocx-opening.md
source_hash: "396448a0"
translator: agent
reviewed_by: ""
---

Lấy dàn Boole $B_3$ gồm các tập con của $\{1, 2, 3\}$, rồi bỏ đi phần tử nhỏ nhất $\varnothing$ và phần tử lớn nhất $\{1, 2, 3\}$ của nó. Còn lại sáu tập con: ba tập một phần tử $1$, $2$, $3$ và ba tập hai phần tử $12$, $13$, $23$. Vẽ mỗi tập trong sáu tập này thành một điểm. Vẽ một đường nối hai điểm khi tập này nằm trong tập kia. Mỗi tập một phần tử nằm trong hai tập hai phần tử, nên có sáu đường nối. Hình vẽ là lục giác của @fig:ocx-hexagon.

Bây giờ hãy đếm, với một dấu cho mỗi kích thước. Gán $-1$ cho tập rỗng các điểm, $+1$ cho mỗi điểm và $-1$ cho mỗi đường nối. Tổng là
$$ -1 + 6 - 6 = -1 . $$
Đây là giá trị $\mu(\varnothing, \{1, 2, 3\}) = (-1)^3$ của hàm Möbius trong @thm:mob-boolean. Điều này không phải là tình cờ. Theo định lý Hall (@thm:mob-hall), $\mu(s, t)$ là tổng của các số $(-1)^i c_i$, trong đó $c_i$ là số các xích $s = u_0 < u_1 < \dots < u_i = t$. Ở đây $c_1 = 1$, và một xích có độ dài $2$ hoặc $3$ là một điểm hoặc một đường nối của lục giác, với $s$ và $t$ được thêm vào. Vậy $c_2 = 6$ và $c_3 = 6$.

Với một tập bốn phần tử, phép đếm như vậy cần thêm một hạng tử. Các tập con thực sự khác rỗng của $\{1, 2, 3, 4\}$ là $14$ điểm. Có $36$ cặp gồm một tập nhỏ hơn nằm trong một tập lớn hơn. Có $24$ xích gồm ba tập, mỗi xích ứng với một thứ tự thêm bốn phần tử vào, và mỗi xích như vậy là một tam giác. Các tam giác ghép lại với nhau thành bề mặt của một quả cầu, được vẽ phẳng trong @fig:ocx-sphere. Phép đếm cho
$$ -1 + 14 - 36 + 24 = 1 = \mu_{B_4}(\varnothing, \{1, 2, 3, 4\}) . $$

Vậy phép đếm các xích của Hall là một phép đếm có dấu các mặt của một không gian. Chương này định nghĩa chính xác không gian đó và sử dụng nó. Ta thường có thể cắt, dán, thu nhỏ một không gian hoặc dựng nó từng mảnh một, và mỗi bước như vậy cho ta biết một điều về $\mu$. Ta không bao giờ dùng tôpô: mỗi kết quả là một khẳng định về các họ hữu hạn gồm các tập hữu hạn, với một chứng minh bằng phép đếm.

@sec:ocx-complexes định nghĩa các phức và phép đếm có dấu, tức là *đặc trưng Euler rút gọn*. @sec:ocx-hall chứng minh định lý Hall bằng ngôn ngữ này, và @sec:ocx-faces đi ngược từ các phức về các tập sắp thứ tự. @sec:ocx-dismantling bỏ từng phần tử một, và cho một định lý điểm bất động cho các tập sắp thứ tự. @sec:ocx-shellable dựng một phức từng mảnh một, theo một thứ tự tốt. @sec:ocx-labels và @sec:ocx-lattices gán nhãn cho các quan hệ phủ của một tập sắp thứ tự và đọc $\mu$ từ các nhãn, cho các dàn phân phối của Chương 5 và các dàn nửa môđula của Chương 4. @sec:ocx-ranks đếm các xích đi qua các hạng được chọn.

## Quy ước

Mọi tập sắp thứ tự trong chương này đều hữu hạn. Một tập sắp thứ tự có thể rỗng. Như trong Chương 9 của D2, một xích có $k + 1$ phần tử có độ dài $k$, và $x \lessdot y$ nghĩa là $y$ phủ $x$. Với $s < t$ trong một tập sắp thứ tự $P$, *đoạn mở* $(s, t)$ là tập sắp thứ tự con gồm các phần tử $z$ thỏa mãn $s < z < t$. Đoạn mở này rỗng khi $t$ phủ $s$. Một tập sắp thứ tự có phần tử nhỏ nhất $\hat{0}$ và phần tử lớn nhất $\hat{1}$ được gọi là *bị chặn*. *Phần thực sự* của nó là $\overline{P} = P \setminus \{\hat{0}, \hat{1}\}$, tức là đoạn mở $(\hat{0}, \hat{1})$ khi $\hat{0} \ne \hat{1}$. Một tập sắp thứ tự phân bậc có một hàm hạng $\rho$ như trong @def:mob-graded. Ta viết $\mu(s, t)$ cho hàm Möbius của Chương 9 của D2 và $[n] = \{1, \dots, n\}$.

::: check chk:ocx-opening

1. Liệt kê sáu đường nối của lục giác dưới dạng các cặp tập.
2. Trong $B_4$, có bao nhiêu cặp $S \subset T$ gồm các tập con thực sự khác rỗng với $\lvert S \rvert = 1$ và $\lvert T \rvert = 3$? Kiểm tra rằng ba loại cặp cho tổng cộng $36$ cặp.
3. Có bao nhiêu tam giác trong $24$ tam giác chứa điểm $1$? Có bao nhiêu tam giác chứa điểm $12$?
:::
