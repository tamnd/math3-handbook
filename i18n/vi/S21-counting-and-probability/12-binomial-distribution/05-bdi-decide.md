---
title: "Đồng xu có cân đối không?"
source: content/S21-counting-and-probability/12-binomial-distribution/05-bdi-decide.md
source_hash: "b00240d3"
translator: agent
reviewed_by: ""
---

Một người bạn cho bạn xem một đồng xu và tung nó 20 lần. Nó ra mặt ngửa 16 lần. Đồng xu có cân đối không? Một đồng xu cân đối có thể ra 16 mặt ngửa trong 20 lần tung, và một đồng xu không cân đối có thể ra 10. Vậy không kết quả nào chứng minh chắc chắn được điều gì. Nhưng phân phối nhị thức cho ta biết một kết quả đáng ngạc nhiên đến mức nào, nếu đồng xu cân đối. Trong mục này, ta có cái nhìn đầu tiên về kiểu lập luận này. S22 làm cho nó chính xác.

## Một kết quả đáng ngạc nhiên đến mức nào

Giả sử đồng xu cân đối. Khi đó số mặt ngửa $X$ trong 20 lần tung có phân phối $\operatorname{Bin}(20, \frac{1}{2})$, với trung bình 10 và độ lệch chuẩn $\sqrt{5} \approx 2.24$. Kết quả 16 cao hơn trung bình 6 đơn vị. Ta không hỏi xác suất ra đúng 16 mặt ngửa, vì mỗi giá trị riêng lẻ đều ít có khả năng. Ta hỏi xác suất của một kết quả cách trung bình ít nhất xa bằng 16:
$$ \begin{aligned} P(X \ge 16) &= \frac{\binom{20}{16} + \binom{20}{17} + \binom{20}{18} + \binom{20}{19} + \binom{20}{20}}{2^{20}} \\ &= \frac{4845 + 1140 + 190 + 20 + 1}{1\,048\,576} = \frac{6196}{1\,048\,576} \approx 0.0059. \end{aligned} $$
Một đồng xu thiên về mặt sấp cũng đáng ngờ như một đồng xu thiên về mặt ngửa. Theo tính đối xứng của @sec:bdi-shape, $P(X \le 4)$ cũng khoảng 0.0059. Vậy một đồng xu cân đối cho một kết quả cách 10 ít nhất xa bằng 16 với xác suất khoảng 0.012, khoảng một lần trong 85 loạt 20 lần tung. @fig:bdi-tail cho thấy các kết quả này.

::: figure fig:bdi-tail {fig=s21-bdi-tail width=0.85}
Phân phối $\operatorname{Bin}(20, \frac{1}{2})$ của số mặt ngửa trong 20 lần tung một đồng xu cân đối. Các cột đậm là các kết quả cách trung bình 10 ít nhất 6: từ 0 đến 4 mặt ngửa và từ 16 đến 20 mặt ngửa. Gộp lại, chúng có xác suất khoảng 0.012.
:::

Bây giờ có hai cách giải thích 16 mặt ngửa. Hoặc đồng xu cân đối và một điều hiếm đã xảy ra, hoặc đồng xu không cân đối. Xác suất 0.012 là nhỏ, nên phần lớn mọi người nghi ngờ rằng đồng xu cân đối. So sánh với một kết quả 13 mặt ngửa. Khi đó $P(X \ge 13) \approx 0.13$, và tính cả phía bên kia là khoảng 0.26. Một kết quả như vậy xuất hiện khoảng một lần trong bốn loạt tung với một đồng xu cân đối, nên nó không cho lý do tốt để nghi ngờ.

::: example ex:bdi-die (Một con xúc xắc thích mặt 6)
Một người chơi gieo một con xúc xắc 30 lần và được 10 mặt 6. Nếu con xúc xắc cân đối, số mặt 6 có phân phối $\operatorname{Bin}(30, \frac{1}{6})$, với trung bình 5 và độ lệch chuẩn $\sqrt{30 \cdot \frac{1}{6} \cdot \frac{5}{6}} \approx 2.04$. Một tổng của công thức cho $P(X \ge 10) \approx 0.020$. Vậy một con xúc xắc cân đối cho 10 mặt 6 trở lên khoảng một lần trong 50 loạt gieo. Điều này cho một lý do để nghi ngờ con xúc xắc. Ở đây ta chỉ hỏi về việc có quá nhiều mặt 6, vì người chơi nói rằng con xúc xắc thích mặt 6.
:::

::: example ex:bdi-arbuthnot (Bé trai và bé gái ở London)
Năm 1710, John Arbuthnot xem xét các sổ ghi chép khai sinh ở London trong 82 năm từ 1629 đến 1710. Năm nào cũng có nhiều bé trai được sinh ra hơn bé gái [@arbuthnot1710]. Giả sử mỗi năm có nhiều bé trai hơn với xác suất $\frac{1}{2}$, một cách độc lập. Khi đó số năm có nhiều bé trai hơn có phân phối $\operatorname{Bin}(82, \frac{1}{2})$, và 82 năm như vậy có xác suất
$$ \left(\frac{1}{2}\right)^{82} \approx 2 \cdot 10^{-25}. $$
Arbuthnot kết luận rằng sự ngẫu nhiên không thể giải thích các ghi chép đó. Lập luận này có lẽ là phép kiểm định ý nghĩa đầu tiên [@oconnor2005ar].
:::

## Xác suất cho biết điều gì

Số 0.012 của đồng xu là một [[conditional-probability-school|xác suất có điều kiện]], theo ngôn ngữ của Chương 8. Nó là xác suất của một kết quả xa trung bình đến mức này, khi biết đồng xu cân đối. Nó không phải là xác suất đồng xu cân đối khi biết kết quả. Để tìm xác suất thứ hai đó, bạn cần công thức Bayes của Chương 10 và một xác suất để đồng xu cân đối trước các lần tung.

S22 biến lập luận này thành một phép kiểm định với một quy tắc được cố định trước. Một quy tắc phổ biến nghi ngờ khẳng định khi xác suất nhỏ hơn 0.05. S22 cũng đo rủi ro của một quyết định sai, theo cả hai chiều.

::: pitfall pit:bdi-proof (Một xác suất lớn không phải là một chứng minh)
Nếu 20 lần tung cho 11 mặt ngửa, kết quả gần trung bình, và nó không cho lý do để nghi ngờ đồng xu. Nhưng nó không chứng minh rằng đồng xu cân đối. Một đồng xu với $p = 0.55$ cho 10, 11 hoặc 12 mặt ngửa thường xuyên gần như một đồng xu cân đối. Ít lần tung không thể phân biệt các đồng xu như vậy. Để thấy một khác biệt nhỏ so với $\frac{1}{2}$, bạn cần nhiều lần tung, như độ lệch chuẩn $\sqrt{\frac{p(1 - p)}{n}}$ của @sec:bdi-mean cho thấy.
:::

::: check chk:bdi-decide
1. Một đồng xu cho 15 mặt ngửa trong 20 lần tung. Dùng $P(X \ge 15) \approx 0.021$ để tìm xác suất của một kết quả cách 10 ít nhất xa bằng vậy theo một trong hai chiều, với một đồng xu cân đối. Bạn có nghi ngờ đồng xu không?
2. Một đồng xu cho 7 mặt ngửa trong 10 lần tung. Tìm $P(X \ge 7)$ với một đồng xu cân đối. Bạn có nghi ngờ đồng xu không?
3. Giải thích bằng lời của bạn tại sao ta tính $P(X \ge 16)$ mà không tính $P(X = 16)$.
4. Một máy làm ra bu lông, và 5% số bu lông bị hỏng. Trong một mẫu 20 bu lông, có 4 chiếc bị hỏng. Tìm xác suất có ít nhất 4 bu lông hỏng, nếu máy hoạt động như được khẳng định.
:::
