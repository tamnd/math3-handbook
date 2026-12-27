---
title: "Tính toán"
source: content/C7-combinatorial-optimization/07-total-unimodularity/09-tuni-computing.md
source_hash: "9bda48a1"
translator: agent
reviewed_by: ""
---

Hãy giải bài toán cái túi @eq:tuni-knapsack bằng tay, với bất đẳng thức $x_1 + x_2 + x_5 \le 2$ của Mục 7.7. Bài toán nới lỏng mới có giá trị $78.5$, nhưng nghiệm của nó vẫn chưa nguyên. Ta thêm hai phủ nữa, $\{2, 3, 5\}$ và $\{1, 2, 3\}$. Bây giờ giá trị là $\frac{235}{3} = 78.33$ tại $(\frac12, 1, \frac12, \frac16, \frac12)$, và không còn bất đẳng thức phủ nào bị vi phạm. Giờ phải làm gì? Ta *phân nhánh*: hoặc $x_1 = 1$, hoặc $x_1 = 0$. Hai bài toán mới không chứa điểm này, và mỗi nghiệm nguyên thuộc một trong hai bài toán.

## Nhánh và cắt

C4 giải các bài toán quy hoạch nguyên bằng nhánh và cận (@alg:ncvx-branch-bound). Nếu ta còn thêm các bất đẳng thức hợp lệ tại các nút của cây, thì phương pháp được gọi là **nhánh và cắt** (branch and cut). Ta mô tả nó cho bài toán $\max cx$ với $Ax \le b$, $x \in \{0, 1\}^n$, trong đó $c$ là một hàng nguyên. Các nhát cắt lấy từ một họ hữu hạn $\mathcal{A}$ các bất đẳng thức đúng với *mọi* nghiệm, cùng với một thủ tục tìm một bất đẳng thức của họ này mà một điểm cho trước vi phạm.

::: algorithm alg:tuni-branch-and-cut (Nhánh và cắt) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: bài toán và thủ tục cho $\mathcal{A}$. Lúc đầu, *nghiệm tốt nhất* là rỗng, với giá trị $-\infty$. Danh sách chứa một nút: bài toán nới lỏng với $0 \le x \le 1$.

1. Nếu danh sách rỗng, trả về nghiệm tốt nhất. Nếu không, lấy một nút ra khỏi danh sách.
2. Giải bài toán quy hoạch tuyến tính của nút. Nếu nó không có nghiệm, về bước 1. Nếu có, gọi $x$ là một nghiệm tối ưu và $v$ là giá trị của nó.
3. Yêu cầu thủ tục tìm một bất đẳng thức trong $\mathcal{A}$ mà $x$ vi phạm. Nếu thủ tục tìm được, thêm bất đẳng thức đó vào nút, và về bước 2.
4. Nếu $\lfloor v \rfloor$ nhiều nhất bằng giá trị tốt nhất, về bước 1.
5. Nếu $x$ nguyên, nó là nghiệm tốt nhất mới. Về bước 1.
6. Chọn $j$ sao cho $x_j$ không nguyên. Đưa hai bản sao của nút vào danh sách, một bản với $x_j = 0$ và một bản với $x_j = 1$. Về bước 1.
:::

::: proposition prop:tuni-branch-correct (Tính đúng đắn của nhánh và cắt) {lean="none: được các phép thử Go kiểm tra"}
Thuật toán dừng sau nhiều nhất $2^{n+1} - 1$ nút, với nhiều nhất $\lvert \mathcal{A} \rvert$ nhát cắt trên đường từ nút đầu tiên đến một nút khác bất kỳ. Nó trả về một nghiệm tối ưu, hoặc không trả về nghiệm nào nếu bài toán không có nghiệm.
:::

::: proof
Nghiệm tại một nút thỏa mọi bất đẳng thức đã được thêm vào nút đó và vào các nút phía trên nó. Vậy trên một đường như thế, không bất đẳng thức nào xuất hiện hai lần. Một ẩn đã cố định thì nguyên, nên nó không được chọn lại ở phía dưới. Vậy cây có độ sâu nhiều nhất $n$ và có nhiều nhất $2^{n+1} - 1$ nút.

Nếu thuật toán trả về một nghiệm, thì nghiệm này nguyên và thỏa $Ax \le b$. Gọi $x^*$ là một nghiệm tối ưu. Nút đầu tiên chứa nó. Một nhát cắt không loại nó, và nếu một nút chứa $x^*$ phân nhánh, thì một trong hai nút mới chứa $x^*$. Vậy có một nút chứa $x^*$ mà không phân nhánh. Tại đó, bài toán quy hoạch tuyến tính có một nghiệm với $v \ge cx^*$, và lúc kết thúc, giá trị tốt nhất ít nhất là $\lfloor v \rfloor \ge cx^*$, theo bước 4 hoặc bước 5.
:::

Nếu $Ax \le b$ có quá nhiều hàng, ta có thể bắt đầu với một số hàng và đặt các hàng khác vào $\mathcal{A}$. Chứng minh vẫn đúng nếu thủ tục tìm được một hàng bị vi phạm cho mỗi $x$ nguyên không phải là nghiệm. Chương 12 làm như vậy với các lộ trình.

@fig:tuni-tree cho thấy hai lần chạy. Mỗi bước là một bài toán quy hoạch tuyến tính và một lần tìm nhát cắt, và phương pháp đơn hình đối ngẫu tiếp tục từ bảng đơn hình cuối cùng. Số nút có thể là hàm mũ theo $n$. Nếu P khác NP, thì không có quy tắc đa thức nào cho các nhát cắt và cho việc chọn ẩn giữ được số nút và số nhát cắt ở mức đa thức với mọi bài toán (@prop:tuni-binary-np-complete).

::: figure fig:tuni-tree {fig=c7-tuni-tree width=0.98}
Hai lần chạy cho bài toán cái túi. Trái: không có nhát cắt, có bảy nút. Phải: với ba bất đẳng thức phủ tại nút đầu tiên, có năm nút. Con số trong một nút là giá trị của bài toán quy hoạch tuyến tính cuối cùng của nút đó. Các nút tô đậm có một nghiệm nguyên, còn các nút nét đứt không thể tốt hơn nghiệm tốt nhất tìm được cho đến lúc đó. Các nút có viền dày có giá trị tối ưu 78.
:::

Với các phủ đã nâng, nhát cắt đầu tiên là $x_1 + x_2 + x_3 + x_5 \le 2$. Khi đó bài toán quy hoạch tuyến tính đầu tiên có nghiệm nguyên $\{2, 4, 5\}$, và chỉ có một nút.

## Các nhát cắt tiết kiệm được gì

Chương trình của chúng tôi chọn ẩn gần $\frac12$ nhất, và xét nút có $x_j = 1$ trước. Chúng tôi chạy nó trên các bài toán ngẫu nhiên. Các phần tử của một hàng là số ngẫu nhiên từ 10 đến 50, vế phải là một nửa tổng của chúng, và các giá trị gần với các trọng lượng. Điều này làm cho việc chọn đồ vật trở nên khó. Mỗi con số là tổng trên năm bài toán.

| $n$ | số hàng | số nút: không nhát cắt | phủ | đã nâng | số phép đổi cơ sở: không nhát cắt | phủ | đã nâng |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 1 | 183 | 37 | 17 | 451 | 137 | 88 |
| 8 | 1 | 455 | 109 | 73 | 1456 | 492 | 327 |
| 10 | 1 | 475 | 163 | 61 | 1742 | 741 | 352 |
| 12 | 1 | 1097 | 381 | 185 | 4669 | 2131 | 955 |
| 8 | 3 | 441 | 135 | 83 | 1373 | 761 | 449 |

Một phép đổi cơ sở trong một bài toán có nhiều hàng hơn thì tốn kém hơn, và việc tìm nhát cắt cũng tốn thời gian. Dù vậy, ở đây các phủ đã nâng tiết kiệm được phần lớn công việc. Một phép tìm kiếm vét cạn đã kiểm tra lại các giá trị của tất cả các bài toán này, và của thêm 150 bài toán ngẫu nhiên có các phần tử mang cả hai dấu, trong đó 45 bài toán không có nghiệm.

Một chương trình giải cũng phải quyết định khi nào một số là nguyên. Chương trình của chúng tôi dùng các phân số chính xác, nên câu hỏi này có câu trả lời. Nhưng các phân số trở nên dài. Các chương trình giải lớn tính với các số đã làm tròn và chấp nhận $x_j$ là nguyên nếu nó lệch khỏi một số nguyên không quá một sai số cho phép nhỏ. Khi đó, do sai số, một nhát cắt có thể loại mất một nghiệm, hoặc câu trả lời có thể vi phạm một hàng một chút. Vì vậy, hãy làm tròn câu trả lời và kiểm tra nó trong các hàng ban đầu bằng các số chính xác.

::: pitfall pit:tuni-local-cuts (Những nhát cắt chỉ đúng phía dưới một nút)
Trong @alg:tuni-branch-and-cut, mỗi nhát cắt đúng với mọi nghiệm, nên ta có thể dùng nó ở mọi nơi. Một nhát cắt Gomory từ bảng đơn hình của một nút có thể dùng các hàng $x_j \le 0$ hoặc $x_j \ge 1$ của các nhánh. Khi đó nó chỉ đúng phía dưới nút này, và phải xóa nó khi ta chuyển sang một phần khác của cây.
:::

::: check chk:tuni-computing
1. Vì sao bước 4 so sánh $\lfloor v \rfloor$ chứ không phải $v$ với giá trị tốt nhất?
2. Thuật toán làm gì với $n = 1$ và điều kiện $2x_1 = 1$, viết thành hai hàng?
3. Trong cây bên trái của @fig:tuni-tree, nút có giá trị $75.75$ không có nút nào phía dưới. Vì sao?
4. Bước 3 có thể dừng trước khi tìm hết các bất đẳng thức bị vi phạm không? @prop:tuni-branch-correct có cần một thủ tục tìm được mọi bất đẳng thức bị vi phạm không?
:::
