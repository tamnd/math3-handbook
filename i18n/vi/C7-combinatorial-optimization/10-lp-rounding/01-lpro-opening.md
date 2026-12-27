---
title: "Hai phần ba của một trạm cứu hỏa"
source: content/C7-combinatorial-optimization/10-lp-rounding/01-lpro-opening.md
source_hash: "2473d54e"
translator: agent
reviewed_by: ""
---

Một trạm ở một địa điểm thì gần một số khu phố, và trong @fig:lpro-opening chỉ có bảng này là quan trọng.

| Địa điểm | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Khu phố | a, b, c | a, d | b, d | c, d | e, f | f, g | e, g |

Hãy tìm một phương án có ít trạm trước khi đọc tiếp. Các địa điểm 1, 2, 5 và 6 là một phương án. Ba trạm có thể đủ không?

## Các phần của trạm

Cho mỗi địa điểm $i$ một số $x_i$, với $x_i = 1$ nếu có trạm và $x_i = 0$ nếu không. Khu phố a cần $x_1 + x_2 \ge 1$, khu phố d cần $x_2 + x_3 + x_4 \ge 1$, và cứ như vậy. Ta muốn tổng nhỏ nhất. Bây giờ hãy cho phép mọi số thực $x_i \ge 0$. Đó là bài toán quy hoạch tuyến tính
$$ \min \sum_{i=1}^{7} x_i \quad \text{với điều kiện} \quad \sum_{i \text{ gần } p} x_i \ge 1 \ \text{ với mỗi khu phố } p, \qquad x \ge 0 . $$ {#eq:lpro-stations}
Mỗi phương án thật là một vectơ chấp nhận được, và số trạm của nó là giá trị của vectơ này. Vậy @eq:lpro-stations là một bài toán nới lỏng của bài toán của chúng ta (@def:gopt-relaxation), và giá trị $L$ của nó nhiều nhất bằng số trạm nhỏ nhất. Bài toán quy hoạch cho
$$ x = \bigl( \tfrac23, \tfrac13, \tfrac13, \tfrac13, \tfrac12, \tfrac12, \tfrac12 \bigr), \qquad L = \tfrac53 + \tfrac32 = \tfrac{19}{6} . $$
Hãy kiểm tra hai khu phố. Với a, ta có $\frac23 + \frac13 = 1$, và với d, ta có $\frac13 + \frac13 + \frac13 = 1$. Số trạm trong một phương án thật là một số nguyên, và nó ít nhất là $\frac{19}{6} > 3$. Vậy ba trạm không đủ, và phương án bốn trạm của ta là một phương án tốt nhất.

## Một chứng minh không cần máy tính

Có phải ta buộc phải tin máy tính rằng $\frac{19}{6}$ là giá trị nhỏ nhất không? Không. Hãy để mỗi khu phố đề nghị trả một số tiền cho một trạm ở gần nó. Mỗi khu phố a, b, c đề nghị $\frac13$, khu phố d đề nghị $\frac23$, và mỗi khu phố e, f, g đề nghị $\frac12$. Các khu phố gần địa điểm 1 đề nghị tổng cộng $\frac13 + \frac13 + \frac13 = 1$, và các khu phố gần địa điểm 2 đề nghị $\frac13 + \frac23 = 1$. Tương tự, mỗi địa điểm nhận các đề nghị có tổng đúng bằng 1. Trong một phương án thật, khu phố nào cũng gần một trạm nào đó. Nếu ta cộng các số tiền đề nghị trên mọi trạm, thì mỗi số tiền được tính ít nhất một lần. Vậy
$$ \text{số trạm} \ \ge \ \tfrac13 + \tfrac13 + \tfrac13 + \tfrac23 + \tfrac12 + \tfrac12 + \tfrac12 = \tfrac{19}{6} . $$
Các số tiền đề nghị là một nghiệm chấp nhận được $y$ của bài toán đối ngẫu: làm cho tổng các $y_p$ lớn nhất, sao cho không địa điểm nào nhận hơn 1. Theo @prop:pldy-duality, mỗi $y$ chấp nhận được cho một cận dưới, và $y$ tốt nhất cho giá trị $L$. *Ta không cần nghiệm đối ngẫu tốt nhất.* Nghiệm chấp nhận được nào cũng chứng minh được một điều gì đó.

## Từ các phần đến một phương án

Làm sao có được một phương án thật từ $x$? Ý tưởng đầu tiên là cách làm tròn thông thường: xây một trạm nếu $x_i \ge \frac12$. Cách này cho các địa điểm 1, 5, 6 và 7, và khi đó khu phố d không có trạm nào ở gần. Ba địa điểm của nó mỗi nơi chỉ có $\frac13$.

Số lượng số hạng cho ta biết đặt ngưỡng ở đâu. Mỗi khu phố gần nhiều nhất ba địa điểm. Ba số này có tổng ít nhất là 1, nên một trong ba số ít nhất là $\frac13$. Nếu ta xây ở mọi địa điểm có $x_i \ge \frac13$, thì khu phố nào cũng có trạm. Và phần của mỗi trạm trả đủ cho trạm đó: $1 \le 3 x_i$. Vậy phương án này có nhiều nhất $3L$ trạm. Ở đây nó xây tại cả bảy địa điểm, và $3L = 9.5$.

Bảy trạm là một phương án tồi khi chỉ cần bốn trạm. Nhưng hãy xem ta đã chứng minh được gì. Lập luận không dùng tính chất nào của thị trấn này, ngoài điều là không khu phố nào có hơn ba địa điểm. Với mọi thị trấn như vậy, kể cả khi có hàng nghìn khu phố, số trạm của phương án này nhiều nhất gấp ba lần số trạm của phương án tốt nhất.

## Mẫu chung

Mọi chứng minh của chương này so sánh ba số. Gọi $L$ là giá trị của bài toán quy hoạch, $\operatorname{opt}$ là chi phí của một nghiệm tốt nhất, và $F$ là nghiệm mà thuật toán của ta trả về. Nếu ta chứng minh được $c(F) \le \rho L$, thì
$$ L \le \operatorname{opt} \le c(F) \le \rho L \le \rho \cdot \operatorname{opt} . $$ {#eq:lpro-pattern}
Vậy thuật toán có tỉ số $\rho$ theo nghĩa của @def:gopt-ratio. Bất đẳng thức $c(F) \le \rho L$ nói nhiều hơn tỉ số này. Nó chặn chi phí bằng một số mà ta tính được. Trong một lần chạy, thương $c(F)/L$ thường nhỏ hơn $\rho$ nhiều, và khi đó ta biết rằng lần chạy này tốt. Một nghiệm đối ngẫu có giá trị $D \le L$ cũng làm được việc đó khi đứng ở chỗ của $L$.

Mẫu chung này cũng có giới hạn. Ta có $\operatorname{opt} \le c(F)$, nên thương $\operatorname{opt} / L$ của một thể hiện là một cận dưới cho mọi $\rho$ mà ta có thể chứng minh theo cách này. Với thị trấn của ta, thương đó là $4 : \frac{19}{6} = \frac{24}{19} \approx 1.26$. Nếu một bài toán có những thể hiện với $\operatorname{opt}/L$ gần 2, thì không chứng minh nào so sánh với $L$ cho được một tỉ số dưới 2. Khi đó cần một bài toán quy hoạch khác hoặc một ý tưởng khác.

Với một bài toán tìm giá trị lớn nhất, mọi dấu đều đổi chiều. Ở đó $L$ là một cận trên, và ta muốn $c(F) \ge \rho L$ với một số $\rho \le 1$.

Phần còn lại của chương là một danh sách các cách tìm $F$. Ta làm tròn lên (Mục 10.2), ta chọn tham lam rồi sau đó mới tìm $y$ (Mục 10.3), và ta dùng $x$ làm xác suất (Mục 10.4). Sau đó ta cho $y$ tăng lên và mua những gì đã được trả đủ (các Mục từ 10.5 đến 10.7). Cuối cùng ta dùng hình dạng của một góc của bài toán quy hoạch (Mục 10.8).

::: check chk:lpro-opening
1. Kiểm tra các khu phố b và g với $x$, và các địa điểm 4 và 7 với các số tiền đề nghị.
2. Trong bài toán quy hoạch, bốn khu phố a, b, c, d cần tổng cộng $\frac53$ trạm. Chúng cần bao nhiêu trạm thật? Ba khu phố còn lại cần bao nhiêu trong bài toán quy hoạch và trong thực tế?
3. Địa điểm 1 đóng cửa. Bây giờ các khu phố a, b, c buộc ta làm gì, và giá trị của bài toán quy hoạch mới là bao nhiêu?
4. Một phương án có chi phí 12, và một nghiệm đối ngẫu chấp nhận được có giá trị 10. Bạn biết gì về chi phí của một phương án tốt nhất?
:::
