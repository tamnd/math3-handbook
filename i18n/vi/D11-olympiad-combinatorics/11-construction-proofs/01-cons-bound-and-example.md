---
title: Một cận và một ví dụ
source: content/D11-olympiad-combinatorics/11-construction-proofs/01-cons-bound-and-example.md
source_hash: "8ce9a866"
translator: agent
reviewed_by: ""
---

Một bài toán hỏi số lớn nhất có một tính chất nào đó gồm hai nửa. Giả sử câu trả lời là $N$. Cận chứng tỏ rằng không đối tượng nào có nhiều hơn $N$. Ví dụ là một đối tượng có đúng $N$. Không nửa nào là đủ nếu thiếu nửa kia. Một cận không có ví dụ có thể quá rộng rãi, và một ví dụ không có cận có thể quá nhỏ. Hai nửa thường dùng các ý tưởng khác nhau, và một lần thử có thể thất bại ở bất kỳ nửa nào.

## Quân vua trên bàn cờ

::: example ex:cons-kings (Các quân vua không tấn công nhau)
Một quân vua tấn công tám ô xung quanh ô của nó. Có thể đặt bao nhiêu quân vua lên một bàn cờ $8 \times 8$ sao cho không quân vua nào tấn công quân khác?

*Cận.* Cắt bàn cờ thành 16 khối $2 \times 2$ ô. Hai ô bất kỳ của một khối chạm nhau, ở một cạnh hoặc một góc, nên mỗi khối chứa nhiều nhất một quân vua. Vậy đặt được nhiều nhất 16 quân vua.

*Ví dụ.* Đặt một quân vua lên mỗi ô có hàng và cột đều lẻ, đếm từ 1. Hai ô như vậy chênh nhau ít nhất 2 theo hàng hoặc theo cột, nên không có hai quân nào trong 16 quân vua này tấn công nhau.

Câu trả lời là 16. Cận và ví dụ khớp nhau, và các khối của cận cho thấy một ví dụ phải trông như thế nào: một quân vua trong mỗi khối.
:::

Ví dụ trên dễ đoán. Phần lớn các ví dụ Olympic thì không. Một phương pháp tốt là nhìn vào cận và hỏi khi nào nó chính xác. Mỗi bước của cận có thể làm mất mát một điều gì đó cho ta biết một ví dụ tốt phải thỏa mãn điều gì. Ở đây không khối nào được phép trống.

## Các quân xe của năm 2014

Một cách đặt $n$ quân xe lên một bàn cờ $n \times n$ là hòa bình khi mỗi hàng và mỗi cột chứa đúng một quân xe. Ta đánh số các hàng từ trên xuống dưới và các cột từ trái sang phải.

::: proposition prop:cons-rooks (IMO 2014, Bài 2)
Cho $n \ge 2$ là một số nguyên. Xét một bàn cờ $n \times n$ gồm $n^2$ ô vuông đơn vị. Một cấu hình gồm $n$ quân xe trên bàn cờ này là hòa bình nếu mỗi hàng và mỗi cột chứa đúng một quân xe. Tìm số nguyên dương $k$ lớn nhất sao cho, với mỗi cấu hình hòa bình gồm $n$ quân xe, có một hình vuông $k \times k$ không chứa quân xe nào trên bất kỳ ô nào trong $k^2$ ô vuông đơn vị của nó.

Đây là Bài 2 của kỳ thi Olympic tổ chức tại Cape Town [@imo2014]. Câu trả lời là $k = \lfloor \sqrt{n - 1} \rfloor$.
:::

Trước khi chứng minh, ta xét các trường hợp nhỏ. Với $n = 2$ và $n = 3$, câu trả lời là 1, và luôn có một ô trống. Với $n = 4$ câu trả lời cũng là 1, nên có một cách đặt 4 quân xe không để lại hình vuông $2 \times 2$ trống nào. Với $n = 5$ câu trả lời thành 2. Các bước nhảy xảy ra tại $n = 2, 5, 10, 17, \dots$, lớn hơn các số chính phương một đơn vị. Vậy câu trả lời là $k$ đúng khi $k^2 + 1 \le n \le (k + 1)^2$.

::: proof
Cho $k = \lfloor \sqrt{n - 1} \rfloor$, nên $k \ge 1$, $k^2 \le n - 1$ và $(k + 1)^2 \ge n$.

*Cận: mọi cách đặt hòa bình đều để lại một hình vuông $k \times k$ trống.* Cho quân xe của cột 1 đứng ở hàng $r$. Chọn $k$ hàng liên tiếp chứa hàng $r$. Điều này làm được, vì $k \le n$. Các hàng này chứa $k$ quân xe. Một trong số đó ở cột 1, và $k - 1$ quân xe còn lại ở các cột khác. Vì $k^2 + 1 \le n$, các cột $2, 3, \dots, k^2 + 1$ tồn tại. Chúng tạo thành $k$ khối, mỗi khối $k$ cột liên tiếp. $k - 1$ quân xe gặp nhiều nhất $k - 1$ khối. Vậy có một khối không chứa quân xe nào trong các hàng đã chọn, và các hàng đã chọn cùng khối này tạo thành một hình vuông $k \times k$ trống. @fig:cons-opening cho thấy điều này ở bên trái.

*Ví dụ: có một cách đặt hòa bình không để lại hình vuông $(k + 1) \times (k + 1)$ trống nào.* Viết $m = k + 1$, nên $m^2 \ge n$. Trước hết cho $n = m^2$, và trong bước này đánh số các hàng và các cột từ 0 đến $m^2 - 1$. Mỗi hàng có dạng $im + j$ với $0 \le i, j \le m - 1$. Đặt quân xe của hàng $im + j$ vào cột $jm + i$. Ánh xạ từ $(i, j)$ sang $(j, i)$ là một song ánh, nên mỗi cột chứa một quân xe.

Lấy $m$ hàng liên tiếp. Đó là các hàng $im + j$ với $j = j_0, \dots, m - 1$, tiếp theo là các hàng $(i + 1)m + j$ với $j = 0, \dots, j_0 - 1$, với một $i$ và $j_0$ nào đó. Các quân xe của các hàng này đứng ở các cột

$$
i + 1, \ m + i + 1, \ \dots, \ (j_0 - 1)m + i + 1, \quad j_0 m + i, \ \dots, \ (m - 1)m + i.
$$

Hai số kề nhau trong danh sách này chênh nhau $m$ hoặc $m - 1$. Cột đầu tiên nhiều nhất là $m - 1$. Nếu $j_0 = 0$, nó là $i \le m - 1$. Nếu $j_0 \ge 1$, thì hàng $(i + 1)m$ tồn tại, nên $i \le m - 2$ và $i + 1 \le m - 1$. Cột cuối cùng là $(m - 1)m + i \ge m^2 - m$. Bây giờ lấy $m$ cột liên tiếp $c, c + 1, \dots, c + m - 1$ với $0 \le c \le m^2 - m$. Cột quân xe đầu tiên nhiều nhất là $c + m - 1$ và cột cuối cùng ít nhất là $c$. Vậy nếu không có cột quân xe nào nằm trong $m$ cột này, hai số kề nhau trong danh sách sẽ chênh nhau nhiều hơn $m$. Điều này không thể xảy ra. Vậy mọi hình vuông $m \times m$ đều chứa một quân xe.

Bây giờ cho $n < m^2$. Giữ lại góc trên bên trái $n \times n$ của bàn cờ cho $m^2$, cùng các quân xe của nó. Một số hàng của góc này mất quân xe của chúng, và một số cột cũng vậy. Số quân xe của góc này bằng $n$ trừ số hàng trống, và cũng bằng $n$ trừ số cột trống. Vậy góc có số hàng trống bằng số cột trống. Ghép chúng thành từng cặp, và đặt một quân xe mới tại giao điểm của mỗi cặp. Kết quả là một cách đặt hòa bình $n$ quân xe. Mỗi hình vuông $m \times m$ của nó là một hình vuông $m \times m$ của bàn cờ lớn, và nó chứa một quân xe của bàn cờ lớn, mà ta đã giữ lại. Ở đây ta cần $m \le n$, điều này đúng vì $m - 1 = k \ge 1$ và $n > (m - 1)^2 \ge m - 1$.
:::

Phía bên phải của @fig:cons-opening cho thấy ví dụ với $m = 3$. Các quân xe leo lên theo các bước ba cột, và mỗi nhóm ba hàng gặp mỗi khối ba cột. Cận cho ta biết cần nhắm tới điều gì: $k$ khối của cận không bao giờ được phép trống tất cả, nên các quân xe của $m$ hàng liên tiếp bất kỳ phải được rải đều.

Trường hợp $n = m^2$ cũng cho thấy cách tìm một ví dụ. Chứng minh của cận dùng $k$ hàng liên tiếp và các khối $k$ cột. Trong một ví dụ mà cận chính xác, mọi tập $m$ hàng liên tiếp phải gặp mọi khối $m$ cột liên tiếp. Hàng và cột đóng vai trò như nhau, điều này gợi ý việc đổi chỗ $i$ và $j$.

::: check chk:cons-bound-and-example
1. Chứng minh rằng 16 quân vua trên một bàn cờ $8 \times 8$, không có hai quân nào tấn công nhau, phải dùng mỗi khối trong 16 khối của @ex:cons-kings một lần.
2. $\lfloor \sqrt{n - 1} \rfloor$ bằng bao nhiêu với $n = 9$, $10$ và $17$?
3. Với $m = 2$, hãy viết ra quân xe của mỗi hàng $0, 1, 2, 3$ trong ví dụ, và kiểm tra rằng mỗi hình vuông $2 \times 2$ đều chứa một quân xe.
4. Chứng minh của cận dùng $k^2 \le n - 1$ chứ không chỉ $k^2 \le n$ ở đâu?
:::
