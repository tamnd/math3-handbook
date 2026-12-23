---
title: "Giá trị trung bình"
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/02-php-averages.md
source_hash: "f3871cc5"
translator: agent
reviewed_by: ""
---

Nguyên lý chuồng bồ câu có một dạng không có hộp: trong các số thực, có một số ít nhất bằng trung bình, và có một số nhiều nhất bằng trung bình (@prop:pig-average). D1 đã dùng nó cho các số 1 tới 10 quanh một đường tròn, nơi có ba số cạnh nhau có tổng ít nhất 17 (@ex:pig-circle). Phương pháp có hai bước. Trước hết viết đại lượng mà bạn muốn lớn thành một trong nhiều số. Sau đó tính tổng của các số đó, thường bằng cách đếm nó theo hai cách.

## Một đường đi trên bàn cờ

::: example ex:php-board (Các ô kề nhau trên bàn cờ)
Các số $1, 2, \dots, 64$ được viết trên các ô của một bàn cờ, mỗi ô một số. Khi đó có hai ô có chung một cạnh chứa hai số chênh lệch nhau ít nhất 5.
:::

Các số mà ta lấy trung bình là các hiệu dọc theo một đường đi. Cho ô của số 1 ở hàng $r$ và cột $c$, và ô của số 64 ở hàng $r'$ và cột $c'$. Đi từ ô của số 1 dọc theo hàng $r$ tới cột $c'$, rồi dọc theo cột $c'$ tới ô của số 64. Mỗi bước đi tới một ô kề, và có nhiều nhất $7 + 7 = 14$ bước. Cho các số trên đường đi là $x_0 = 1, x_1, \dots, x_k = 64$, với $k \le 14$. Các hiệu có tổng
$$ (x_1 - x_0) + (x_2 - x_1) + \dots + (x_k - x_{k-1}) = x_k - x_0 = 63 . $$
Vậy có một hiệu ít nhất bằng trung bình $63/k \ge 63/14 = 4.5$. Một hiệu của các số nguyên ít nhất bằng 4.5 thì ít nhất bằng 5, và hai ô của nó kề nhau. @fig:php-board vẽ một bàn cờ.

::: figure fig:php-board {fig=d11-php-board}
Các số 1 tới 64 theo một thứ tự ngẫu nhiên trên một bàn cờ. Đường đi tô bóng đi từ 1 dọc theo hàng của nó rồi xuống theo cột của 64, trong 6 bước. Các hiệu của nó có tổng 63, nên một trong số chúng ít nhất bằng $63/6$. Mũi tên đánh dấu hiệu lớn nhất, từ 12 tới 57.
:::

Đường đi ngắn vì nó dùng hàng và cột của hai ô. Một đường đi dài hơn sẽ cho một cận yếu hơn. Trên một bàn cờ $n \times n$, cùng lập luận cho một hiệu ít nhất bằng $(n^2 - 1)/(2n - 2) = (n + 1)/2$. Viết các số theo từng hàng cho hiệu lớn nhất đúng bằng $n$, giữa một số và số bên dưới nó. Vậy với $n = 8$ giá trị thật nằm giữa 5 và 8. @exr:php-board-n chứng minh rằng nó là 8, với một lựa chọn khéo hơn về thời điểm để quan sát.

## Các tổng quanh một đường tròn

Giá trị trung bình cho một vị trí tốt. Đôi khi ta cần một vị trí tốt theo nhiều cách cùng lúc. Bổ đề tiếp theo tìm một điểm xuất phát trên một đường tròn mà từ đó mọi tổng riêng đều dương.

::: lemma lem:php-cycle (Bổ đề vòng)
Cho $a_0, a_1, \dots, a_{n-1}$ là các số nguyên quanh một đường tròn, có tổng bằng 1. Khi đó có đúng một điểm xuất phát $s$ sao cho $n$ tổng riêng
$$ a_s, \quad a_s + a_{s+1}, \quad \dots, \quad a_s + a_{s+1} + \dots + a_{s+n-1} $$
đều dương. Ở đây các chỉ số được lấy theo môđun $n$.
:::

::: proof
Cho $P_0 = 0$ và $P_k = a_0 + \dots + a_{k-1}$ với $k \ge 1$, trong đó $a_{k+n} = a_k$. Khi đó $P_{k+n} = P_k + 1$ với mọi $k$. Các tổng riêng từ điểm xuất phát $s$ là $P_{s+m} - P_s$ với $m = 1, \dots, n$. Vậy $s$ là một điểm xuất phát tốt khi $P_{s+m} > P_s$ với $m = 1, \dots, n$.

Gọi $L$ là giá trị nhỏ nhất trong $P_0, \dots, P_{n-1}$, và gọi $s$ là chỉ số cuối cùng trong $0, \dots, n-1$ với $P_s = L$. Với $s + m \le n - 1$ ta có $P_{s+m} \ge L$, và $P_{s+m} \ne L$ vì $s$ là chỉ số cuối cùng có giá trị $L$. Với $s + m \ge n$ ta có $P_{s+m} = P_{s+m-n} + 1 \ge L + 1$. Vậy $P_{s+m} > P_s$ trong cả hai trường hợp, và $s$ là một điểm xuất phát tốt.

Cho $t$ trong $0, \dots, n-1$ là một điểm xuất phát tốt bất kỳ. Với $t < j \le n - 1$ ta có $P_j > P_t$. Với $0 \le j < t$ ta có $P_j + 1 = P_{j+n} > P_t$, và vì đây là các số nguyên, $P_j \ge P_t$. Vậy $P_t$ là giá trị nhỏ nhất $L$, và không chỉ số nào sau nó có giá trị $L$. Tức là, $t = s$.
:::

::: lean lem:php-cycle
:::

@fig:php-circle minh họa chứng minh. Đường đi của các tổng riêng đạt giá trị thấp nhất của nó hai lần. Từ lần thứ hai, mọi điểm về sau của đường đi nằm trên đường thấp, và sau một vòng đầy đủ đường đi kết thúc cao hơn lúc bắt đầu một bước.

::: figure fig:php-circle {fig=d11-php-circle}
Trái: các số nguyên $2, -3, 1, 3, -4, 2, -1, 1$ quanh một đường tròn, đọc theo chiều kim đồng hồ từ đỉnh, có tổng bằng 1. Phải: các tổng riêng $P_0, \dots, P_8$ của chúng. Giá trị nhỏ nhất $-1$ đạt tại các vị trí 2 và 5. Điểm xuất phát sau tổng riêng nhỏ nhất cuối cùng, vị trí 5, là điểm xuất phát duy nhất mà từ đó cả tám tổng riêng đều dương.
:::

Bổ đề là một lựa chọn cực hạn, như trong Chương 4, và nguyên lý chuồng bồ câu ẩn trong phép đếm của nó. $n$ điểm xuất phát cho $n$ đường đi, và chỉ một trong số chúng luôn dương. Bổ đề đếm các đường đi và các cây, và @exr:php-cycle-count dùng nó để đếm các dãy gồm $+1$ và $-1$ có các tổng riêng luôn dương. Cùng chứng minh đó, với tổng các số thực, giải câu đố tiếp theo.

::: example ex:php-gas (Các trạm xăng)
Các trạm xăng đứng quanh một con đường vòng. Tổng cộng chúng chứa vừa đủ xăng cho một chiếc xe đi trọn một vòng. Khi đó một chiếc xe với bình xăng rỗng có thể bắt đầu tại một trong các trạm, đổ đầy xăng ở mỗi trạm nó đi qua, và chạy trọn một vòng. Cho $a_i$ là lượng xăng ở trạm $i$ trừ đi lượng xăng cần để tới trạm $i + 1$. Các $a_i$ có tổng bằng 0, và chiếc xe bắt đầu tại $s$ không bao giờ hết xăng khi mọi tổng riêng từ $s$ đều ít nhất bằng 0. Điểm xuất phát sau tổng riêng nhỏ nhất cuối cùng dùng được, theo chứng minh của @lem:php-cycle với $\ge$ thay cho $>$.
:::

## Một bảng các bạn nữ và bạn nam

Bài toán tiếp theo là bài toán thứ ba của kỳ thi Olympic năm 2001. Chứng minh của nó lấy trung bình hai lần, trên các hàng và trên các cột của một bảng.

::: proposition prop:php-common-problem (IMO 2001, Bài 3)
Hai mươi mốt bạn nữ và hai mươi mốt bạn nam tham gia một cuộc thi. Mỗi thí sinh giải được nhiều nhất sáu bài. Với mỗi bạn nữ và mỗi bạn nam, có ít nhất một bài được cả hai giải. Khi đó có một bài được ít nhất ba bạn nữ và ít nhất ba bạn nam giải [@imo2001].
:::

Lập một bảng với một hàng cho mỗi bạn nữ và một cột cho mỗi bạn nam, như trong @fig:php-grid. Trong ô của bạn nữ $g$ và bạn nam $b$, viết một bài mà cả hai đều giải được. Gọi một bài là nhiều-nam nếu ít nhất ba bạn nam giải được nó, và ít-nam nếu nhiều nhất hai bạn nam giải được nó. Mỗi bài thuộc loại này hoặc loại kia.

::: proof
Giả sử không bài nào được ba bạn nữ và ba bạn nam giải. Khi đó mỗi bài nhiều-nam được nhiều nhất hai bạn nữ giải.

Xét hàng của một bạn nữ $g$. Bạn ấy giải được nhiều nhất sáu bài. Một bài ít-nam xuất hiện trong nhiều nhất hai ô của hàng của bạn ấy, vì mỗi ô của hàng có bài này thuộc về một bạn nam đã giải nó. Nếu mọi bài của bạn ấy đều là ít-nam, chúng sẽ lấp nhiều nhất $6 \cdot 2 = 12$ ô của hàng, nhưng hàng có 21 ô. Vậy bạn ấy giải được ít nhất một bài nhiều-nam, nhiều nhất năm bài ít-nam, và các bài ít-nam lấp nhiều nhất 10 ô của hàng. Ít nhất 11 ô còn lại chứa các bài nhiều-nam. Trên 21 hàng, ít nhất $21 \cdot 11 = 231$ ô chứa các bài nhiều-nam.

Bây giờ làm tương tự cho cột của một bạn nam $b$. Gọi một bài là nhiều-nữ nếu ít nhất ba bạn nữ giải được nó. Theo cùng phép đếm, ít nhất 11 ô của cột chứa các bài nhiều-nữ. Một bài nhiều-nữ được nhiều nhất hai bạn nam giải, nên nó là ít-nam. Trên 21 cột, ít nhất 231 ô chứa các bài ít-nam.

Một ô chứa một bài, không thể vừa nhiều-nam vừa ít-nam. Vậy bảng có ít nhất $231 + 231 = 462$ ô. Nhưng nó có $21 \cdot 21 = 441$ ô. Mâu thuẫn này chứng minh khẳng định.
:::

::: figure fig:php-grid {fig=d11-php-grid}
Bảng gồm 21 bạn nữ và 21 bạn nam trong chứng minh của @prop:php-common-problem. Một ô tô bóng chứa một bài được ít nhất ba bạn nam giải. Mỗi hàng cần ít nhất 11 ô tô bóng, và khi đó trung bình một cột chỉ có 10 ô trắng. Mỗi cột cần ít nhất 11 ô chứa các bài được ba bạn nữ giải, và các ô này phải trắng.
:::

Hình vẽ cho thấy phép đếm. Phép đếm theo hàng cho thấy hơn một nửa bảng được tô bóng, và phép đếm theo cột cho thấy hơn một nửa bảng là trắng. Số 21 vừa đủ lớn, không dư chút nào: với nhiều nhất $5 \cdot 2 = 10$ ô cho các bài ít-nam của một hàng, ít nhất $21 - 10 = 11$ ô còn lại, và $11 > 21/2$.

Chứng minh không lấy trung bình trực tiếp. Nó tìm, trong mỗi hàng, một cận dưới bằng một bước chuồng bồ câu nhỏ: sáu bài mà mỗi bài phủ hai bạn nam thì chỉ phủ mười hai bạn nam. Sau đó nó cộng các cận trên các hàng. Hình dạng này, một phép đếm cục bộ được cộng lại, sẽ quay lại trong phép đếm bằng hai cách của Chương 6.

::: check chk:php-averages
1. Đặt các số $1, \dots, 9$ lên một bàn cờ $3 \times 3$ sao cho hiệu lớn nhất giữa hai ô kề nhau nhỏ nhất có thể. Lập luận đường đi cho gì với bàn cờ này?
2. Với các số nguyên $1, -2, 1, 1$ quanh một đường tròn, tìm các tổng riêng và điểm xuất phát tốt của @lem:php-cycle.
3. Trong chứng minh của @prop:php-common-problem, ở đâu ta dùng việc mỗi thí sinh giải được nhiều nhất sáu bài, và ở đâu ta dùng việc có 21 bạn nam?
:::
