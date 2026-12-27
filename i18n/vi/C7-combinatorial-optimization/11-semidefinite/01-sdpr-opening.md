---
title: "Năm người, hai nhóm"
source: content/C7-combinatorial-optimization/11-semidefinite/01-sdpr-opening.md
source_hash: "9b78b36a"
translator: agent
reviewed_by: ""
---

## Dấu và tích

Đánh số năm người của @fig:sdpr-opening từ 1 đến 5 quanh bàn. Đặt $x_i = 1$ nếu người $i$ vào phòng thứ nhất, và $x_i = -1$ nếu vào phòng thứ hai. Khi đó số $\frac12 (1 - x_i x_j)$ bằng 1 nếu $i$ và $j$ ở hai phòng khác nhau, và bằng 0 nếu họ ở cùng một phòng. Với năm cặp ngồi cạnh nhau, ta muốn tìm giá trị lớn nhất của
$$ \tfrac12 (1 - x_1 x_2) + \tfrac12 (1 - x_2 x_3) + \tfrac12 (1 - x_3 x_4) + \tfrac12 (1 - x_4 x_5) + \tfrac12 (1 - x_5 x_1) . $$ {#eq:sdpr-five}
Khi đi một vòng quanh bàn, phòng đổi một số chẵn lần, vì ta kết thúc ở nơi đã bắt đầu. Vậy giá trị này nhiều nhất là 4, và các dấu $1, -1, 1, -1, 1$ đạt được nó.

Trong một đồ thị có tập đỉnh $V$ và các trọng số $w_{ij} \ge 0$ trên các cạnh, một tập $U \subseteq V$ cho *lát cắt* $\delta(U)$, tập các cạnh có đúng một đầu mút trong $U$. Trọng số của lát cắt là tổng các trọng số của những cạnh này. Ta viết $\operatorname{opt}$ cho trọng số lớn nhất của một lát cắt. Tìm một lát cắt lớn nhất là [[np-hard|NP-khó]] [@karp1972], kể cả khi mọi trọng số bằng 1 [@garey1979]. Vậy ta tìm một lát cắt tốt kèm theo một chứng minh rằng nó tốt.

Phương pháp thứ nhất là một đồng xu. Đưa mỗi đỉnh vào một trong hai phía bằng một đồng xu cân đối. Khi đó mỗi cạnh bị tách với xác suất $\frac12$, nên trọng số kỳ vọng của lát cắt là
$$ \frac12 \sum_{ij} w_{ij} \ge \frac12 \operatorname{opt} . $$ {#eq:sdpr-coin}
Đồng xu không xem đồ thị, và nó so sánh lát cắt của nó với tổng trọng số. Muốn có một tỉ số tốt hơn, ta cần một cận trên tốt hơn tổng trọng số.

## Một bài toán quy hoạch tuyến tính không thấy gì

Chương 10 hẳn sẽ bắt đầu với một bài toán quy hoạch tuyến tính. Đặt $p_i$ bằng 1 với phòng thứ nhất và bằng 0 với phòng thứ hai, và đặt $z_{ij}$ bằng 1 với một cặp bị tách. Một cặp chỉ có thể bị tách nếu một trong hai người ở phòng thứ nhất, và một trong hai người ở phòng thứ hai. Điều này cho bài toán quy hoạch
$$ \max \sum_{ij} w_{ij} z_{ij} \quad \text{với điều kiện} \quad z_{ij} \le p_i + p_j , \quad z_{ij} \le 2 - p_i - p_j , \quad 0 \le p_i, z_{ij} \le 1 . $$ {#eq:sdpr-linear}
Đặt $p_i = \frac12$ cho mỗi đỉnh. Khi đó cả hai cận trên bằng 1, và mọi $z_{ij} = 1$ đều được phép. Vậy với *mọi* đồ thị, giá trị là tổng trọng số. Với năm người, nó là 5. Bài toán quy hoạch này không thấy khó khăn nào, và nghiệm của nó không gợi ý gì về cách chia.

Có thể thêm các bất đẳng thức cho các tam giác, và @exr:sdpr-triangles làm điều này. Trong chương này, ta thay đổi chính các con số.

## Vectơ đơn vị thay cho dấu

Một dấu là một vectơ có độ dài 1 trên một đường thẳng. Ta hãy cho phép nhiều chỗ hơn: mỗi người $i$ nhận một vectơ đơn vị $v_i$ trong mặt phẳng, và tích $x_i x_j$ trở thành tích trong $v_i \cdot v_j$. Các dấu là trường hợp riêng trong đó mọi vectơ là $(1, 0)$ hoặc $(-1, 0)$. Vậy giá trị tốt nhất trên các vectơ ít nhất bằng giá trị tốt nhất trên các dấu. Đây là một bài toán nới lỏng (@def:gopt-relaxation).

Số hạng $\frac12 (1 - v_i \cdot v_j)$ lớn nếu hai vectơ chỉ về hai hướng gần như đối nhau. Năm vectơ không thể làm được điều này cho cả năm cặp, nhưng chúng có thể chia nhau phần mất. Quay 144 độ từ mỗi người đến người tiếp theo. Sau năm bước, ta đã quay $720 = 2 \cdot 360$ độ, nên người cuối khớp với người đầu. Mỗi số hạng trong năm số hạng có giá trị $\frac12 (1 - \cos 144^\circ) = 0.9045\ldots$, và tổng là $4.5225\ldots$ Mục 11.4 chứng minh rằng không có các vectơ đơn vị nào cho kết quả tốt hơn, kể cả trong nhiều chiều hơn. Đây là một cận thật sự, nhỏ hơn 5. Vì số cặp bị tách là một số nguyên, cận này chứng minh rằng có thể tách nhiều nhất bốn cặp.

## Trở về hai phòng

Làm sao ta có được các phòng từ các mũi tên? Vẽ một đường thẳng qua tâm theo một hướng ngẫu nhiên, trong đó mọi hướng có khả năng như nhau. Những người có mũi tên ở một phía vào phòng thứ nhất, những người khác vào phòng thứ hai.

Hai mũi tên có góc 144 độ bị đường thẳng tách với xác suất $\frac{144}{180} = \frac45$. Tính trung bình, đường thẳng tách $5 \cdot \frac45 = 4$ cặp. Không cách chia nào tách nhiều hơn bốn cặp, nên mỗi đường thẳng không đi qua mũi tên nào trong năm mũi tên phải tách đúng bốn cặp.

Nói chung, một đường thẳng ngẫu nhiên không hoàn hảo. Thương của trung bình 4 và cận 4.5225 là $0.8844\ldots$ Mục 11.3 và 11.4 chứng minh rằng thương này không bao giờ dưới 0.878, với mọi đồ thị và mọi trọng số $w \ge 0$.

::: check chk:sdpr-opening
1. Ba người đôi một không ưa nhau. Bạn sẽ cho họ các mũi tên nào? Tìm giá trị của bài toán quy hoạch trên các vectơ với các mũi tên của bạn, số cặp kỳ vọng bị một đường thẳng ngẫu nhiên tách, và lát cắt lớn nhất.
2. Sáu người ngồi quanh một cái bàn, và mỗi người không ưa cả hai người ngồi cạnh. Các mũi tên nào là tốt nhất? Một đường thẳng ngẫu nhiên làm gì?
3. Chứng tỏ rằng @eq:sdpr-five không thể có giá trị 4 khi có đúng ba người ở một phòng và ba người này ngồi liền nhau.
:::
