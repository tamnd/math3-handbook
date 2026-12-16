---
title: "95% nghĩa là gì"
source: content/S22-statistics/09-confidence-intervals/03-cfi-meaning.md
source_hash: "a80ccb98"
translator: agent
reviewed_by: ""
---

Từ “tin cậy” nghe như một cảm giác. Trong thống kê, nó là một phát biểu về một phương pháp: về tất cả các mẫu mà ta có thể đã rút. Một mô phỏng cho thấy nó nói gì.

## Năm mươi khoảng

Ta mô phỏng 50 mẫu cỡ 100 từ một tổng thể với $p = 0.4$, và tính khoảng 95% của mỗi mẫu. @fig:cfi-fifty cho thấy kết quả. Trong mô phỏng này, 48 khoảng chứa $p = 0.4$, và 2 khoảng trượt khỏi nó. Hai mẫu trượt cho $\hat{p} = 0.25$ và $\hat{p} = 0.51$.

::: figure fig:cfi-fifty {fig=s22-cfi-fifty width=1}
Năm mươi khoảng tin cậy 95%, mỗi khoảng từ một mẫu mô phỏng cỡ 100 từ một tổng thể với $p = 0.4$. Đường nét đứt là $p$. Bốn mươi tám khoảng cắt nó. Hai khoảng màu đen trượt khỏi nó.
:::

Số khoảng trượt trong 50 khoảng bản thân nó là ngẫu nhiên. Mỗi khoảng trượt với xác suất khoảng 0.05, nên tính trung bình có 2.5 trong 50 khoảng trượt. Một lần chạy mô phỏng khác có thể cho 0, 2, 4 hoặc 6 khoảng trượt. Qua nhiều nghìn khoảng, tỉ lệ các khoảng chứa $p$ tiến gần đến 0.948, giá trị chính xác ở Mục 2.

Bạn có thể chạy mô phỏng này bằng một bảng tính, như ở Chương 8.

1. Trong các ô A1 đến CV1, viết `=IF(RAND()<0.4,1,0)`. Đó là 100 lần rút.
2. Trong ô CW1, viết `=AVERAGE(A1:CV1)` cho $\hat{p}$. Trong ô CX1, viết `=1.96*SQRT(CW1*(1-CW1)/100)` cho biên.
3. Trong ô CY1, viết `=IF(ABS(CW1-0.4)<=CX1,1,0)`. Ô này bằng 1 khi khoảng chứa 0.4.
4. Sao chép hàng xuống đến hàng 1000, và tính trung bình của cột CY.

Trung bình của cột CY là tỉ lệ các khoảng đúng. Nó thường nằm giữa khoảng 0.93 và 0.96.

## Cách hiểu đúng

Vậy “độ tin cậy 95%” có nghĩa là: phương pháp cho một khoảng chứa tham số đối với 95% tất cả các mẫu. Sau khi ta tính một khoảng, chẳng hạn từ 0.489 đến 0.551, không còn sự ngẫu nhiên nào nữa. Tham số $p$ là một số cố định, và khoảng cũng cố định. Hoặc khoảng chứa $p$, hoặc không, và ta không biết là trường hợp nào. Ta tin vào khoảng vì nó đến từ một phương pháp đúng 95% số lần.

::: pitfall
Đừng nói “có 95% khả năng $p$ nằm giữa 0.489 và 0.551”. Hãy nói “ta tin cậy 95% rằng $p$ nằm giữa 0.489 và 0.551”, và hiểu rằng điều này có nghĩa là: phương pháp cho một khoảng đúng đối với 95% tất cả các mẫu.
:::

::: pitfall
Một khoảng tin cậy 95% không phải là một phát biểu về mẫu tiếp theo. Nếu một cuộc thăm dò 1000 người khác hỏi cùng câu hỏi, $\hat{p}$ của nó không nhất thiết rơi vào khoảng từ 0.489 đến 0.551 với xác suất 0.95. Cả hai cuộc thăm dò đều dao động quanh $p$, và khoảng thứ nhất không nhất thiết có tâm tại $p$. Với $p = 0.5$, một phép tính chính xác bằng phân phối nhị thức cho thấy $\hat{p}$ thứ hai trượt khỏi khoảng thứ nhất ở xấp xỉ 17% tất cả các cặp cuộc thăm dò.
:::

## Các mức khác

Khoảng 95% không phải là lựa chọn duy nhất. Một khoảng 99% ít trượt hơn, nhưng nó dài hơn.

::: definition def:cfi-critical (Giá trị tới hạn)
Cho $0 < C < 1$. **Giá trị tới hạn** $z^{*}$ ứng với mức $C$ là số $z^{*} > 0$ sao cho diện tích dưới đường cong chuẩn tắc giữa $-z^{*}$ và $z^{*}$ bằng $C$, tức là $2\Phi(z^{*}) - 1 = C$.
:::

Hàm $\Phi$ đồng biến, nên $2\Phi(z) - 1$ tăng từ 0 tại $z = 0$ dần tới 1, và ta có thể tìm $z^{*}$ bằng phương pháp chia đôi: thử một giá trị, rồi dịch lên hoặc xuống. Bảng sau cho ba mức thường dùng. @fig:cfi-levels cho thấy ba diện tích đó.

| Mức $C$ | 90% | 95% | 99% |
| --- | --- | --- | --- |
| $z^{*}$ | 1.645 | 1.960 | 2.576 |

::: figure fig:cfi-levels {fig=s22-cfi-levels width=1}
Diện tích $C$ ở giữa của đường cong chuẩn tắc với $C = 0.90$, 0.95 và 0.99. Một mức cao hơn cần một giá trị tới hạn lớn hơn.
:::

::: proposition prop:cfi-level (Một khoảng ở mức bất kỳ)
Giả sử một thống kê $T$ có phân phối mẫu chuẩn với tâm $\theta$ và sai số chuẩn $\operatorname{SE}$, và $z^{*}$ là giá trị tới hạn ứng với mức $C$. Khi đó khoảng $T \pm z^{*}\operatorname{SE}$ chứa $\theta$ với xác suất $C$. Một mức cao hơn cho một khoảng dài hơn.
:::

::: proof
Theo @prop:cfi-turn, khoảng chứa $\theta$ khi và chỉ khi $\left|\frac{T - \theta}{\operatorname{SE}}\right| \le z^{*}$. Điểm $z$ của $T$ có phân phối chuẩn tắc, nên xác suất này là $\Phi(z^{*}) - \Phi(-z^{*}) = 2\Phi(z^{*}) - 1 = C$. Nếu $C_1 < C_2$, thì các giá trị tới hạn thỏa mãn $z_1^{*} < z_2^{*}$, vì $2\Phi(z) - 1$ đồng biến. Vậy khoảng ứng với $C_2$ dài hơn.
:::

::: example ex:cfi-levels-park (Công viên ở ba mức)
Với cuộc thăm dò có $\hat{p} = 0.52$ và $n = 1000$, sai số chuẩn ước lượng là 0.0158. Khoảng 90% là $0.52 \pm 0.026$, từ 0.494 đến 0.546. Khoảng 95% là $0.52 \pm 0.031$. Khoảng 99% là $0.52 \pm 0.041$, từ 0.479 đến 0.561.
:::

::: check chk:cfi-meaning
1. Một lớp tính 200 khoảng tin cậy ở mức 90%, mỗi khoảng từ một mẫu ngẫu nhiên riêng. Ước chừng bao nhiêu khoảng trong số đó trượt khỏi tham số?
2. Một học sinh nói: “Khoảng 95% của mình là từ 0.30 đến 0.38, nên $p$ nằm trong đó với xác suất 0.95.” Hãy sửa câu này.
3. Tìm khoảng tin cậy 99% cho $p$ từ một mẫu cỡ 400 với $\hat{p} = 0.5$.
:::
