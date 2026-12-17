---
title: Mô phỏng
source: content/S13-data-and-chance/08-experiments/04-frq-simulation.md
source_hash: "24a4921c"
translator: agent
reviewed_by: ""
---

Leo sút thành công một quả phạt đền với xác suất 0.7. Bạn ấy sút thành công cả ba quả phạt đền của một trận đấu thường xuyên đến mức nào? Bạn ấy không thể sút hàng nghìn quả phạt đền để tìm câu trả lời. Nhưng một con xúc xắc, một vòng quay hay một danh sách các chữ số ngẫu nhiên có thể thực hiện phép thử thay cho bạn ấy, nhanh hơn nhiều.

## Phép thử với chữ số và con xúc xắc

::: definition def:frq-simulation (Mô phỏng) {lean="none: the school name for a model experiment with dice or random digits that has the same probabilities as the real experiment"}
Một **mô phỏng** của một phép thử là một phép thử thứ hai, với con xúc xắc, đồng xu, vòng quay hoặc các chữ số ngẫu nhiên, có cùng các xác suất như phép thử thứ nhất. Ta thực hiện nhiều lần thử của mô phỏng và dùng các tần số tương đối của chúng làm xác suất thực nghiệm của phép thử thứ nhất.
:::

Các chữ số ngẫu nhiên là các chữ số từ 0 đến 9, mỗi chữ số đồng khả năng, được chọn độc lập với nhau. Một máy tính hay một máy tính cầm tay có thể tạo ra chúng, và một vòng quay có 10 phần bằng nhau cũng vậy.

::: proposition prop:frq-digits (Các chữ số cho một xác suất)
Chọn $k$ trong mười chữ số. Khi đó một chữ số ngẫu nhiên là một trong các chữ số đó với xác suất $\tfrac{k}{10}$. Tương tự, $k$ trong một trăm cặp chữ số từ 00 đến 99 xuất hiện với xác suất $\tfrac{k}{100}$.
:::

::: proof
Một chữ số ngẫu nhiên có mười kết quả đồng khả năng 0, 1, ..., 9. Biến cố “một trong $k$ chữ số đã chọn” chứa $k$ kết quả trong số đó, nên xác suất của nó là $\tfrac{k}{10}$, theo định nghĩa của @sec:prb-ratio. Một cặp chữ số ngẫu nhiên có một trăm kết quả đồng khả năng 00, 01, ..., 99, và lập luận tương tự cho $\tfrac{k}{100}$.
:::

Vậy các chữ số từ 0 đến 6, bảy trong mười chữ số, cho một bàn thắng với xác suất 0.7. @fig:frq-sim cho thấy 20 lần thử của ba quả phạt đền của Leo.

::: figure fig:frq-sim {fig=s13-frq-sim width=0.95}
Hai mươi khối ba chữ số ngẫu nhiên, mỗi khối cho một trận đấu có ba quả phạt đền. Các chữ số từ 0 đến 6 ứng với một bàn thắng, và từ 7 đến 9 ứng với một quả sút trượt. Bảy khối được tô đậm có ba bàn thắng.
:::

::: example ex:frq-penalties (Ba bàn thắng liên tiếp)
Hãy ước lượng xác suất để Leo sút thành công cả ba quả phạt đền.

Bước 1. Chọn một mô hình: một chữ số ngẫu nhiên cho mỗi quả phạt đền, với 0 đến 6 là bàn thắng và 7 đến 9 là sút trượt. Theo @prop:frq-digits, một bàn thắng có xác suất 0.7.

Bước 2. Chọn một lần thử: một khối ba chữ số là một trận đấu.

Bước 3. Thực hiện các lần thử. @fig:frq-sim có 20 khối. Một khối cho ba bàn thắng khi nó không có chữ số 7, 8 hay 9. Đó là 420, 135, 062, 644, 032, 535 và 363: bảy khối.

Bước 4. Xác suất thực nghiệm là $\tfrac{7}{20} = 0.35$. Chương 9 đếm các kết quả và tìm được giá trị chính xác 0.343.
:::

Một con xúc xắc cho sáu kết quả đồng khả năng, nên nó có thể mô phỏng các xác suất tính theo phần sáu. Ví dụ tiếp theo cũng cho thấy rằng một mô phỏng có thể trả lời các câu hỏi về thời gian ta phải chờ.

::: example ex:frq-cards (Sưu tầm ba tấm thẻ)
Mỗi hộp ngũ cốc có một trong ba tấm thẻ A, B và C, mỗi tấm thẻ đồng khả năng. Mai cần mua bao nhiêu hộp để sưu tầm đủ cả ba tấm thẻ?

Bước 1. Mô hình: gieo một con xúc xắc cho mỗi hộp. Các mặt 1 và 2 cho thẻ A, 3 và 4 cho thẻ B, 5 và 6 cho thẻ C.

Bước 2. Lần thử: gieo cho đến khi cả ba tấm thẻ đều xuất hiện, và đếm số lần gieo.

Bước 3. Mai thực hiện năm lần thử. Các lần gieo 1, 4, 2, 6 cần 4 hộp, và các lần gieo 3, 3, 5, 4, 1 cần 5 hộp. Tiếp theo, 6, 2, 3 cần 3 hộp, 2, 1, 2, 5, 6, 4 cần 6 hộp, và 4, 5, 3, 3, 1 cần 5 hộp.

Bước 4. Số trung bình cộng của năm kết quả là $\tfrac{4 + 5 + 3 + 6 + 5}{5} = \tfrac{23}{5} = 4.6$ hộp. Với nhiều lần thử hơn, số trung bình cộng ổn định dần; một cuốn sách sau cho thấy nó ổn định gần 5.5 hộp.
:::

::: example ex:frq-coin-model (Một phản ví dụ: một đồng xu cho các quả phạt đền)
Mai muốn mô phỏng các quả phạt đền của Leo bằng một đồng xu: mặt ngửa là bàn thắng và mặt sấp là sút trượt. Đây không phải là một mô phỏng các quả phạt đền của Leo, vì mặt ngửa có xác suất 0.5 còn bàn thắng có xác suất 0.7. Mô hình phải có cùng các xác suất như phép thử thật.
:::

::: pitfall pit:frq-few-trials (Hai mươi lần thử là một khởi đầu, chưa phải câu trả lời)
Hai mươi khối cho 0.35, gần 0.343. Hai mươi khối khác có thể cho 0.2 hoặc 0.5. Một mô phỏng không tốn kém, nên hãy thực hiện nhiều lần thử, hoặc gộp các lần thử của cả lớp, như ở @sec:frq-estimate.
:::

::: check chk:frq-simulation
1. Những chữ số nào có thể mô phỏng một biến cố có xác suất 0.4?
2. Làm thế nào để một con xúc xắc mô phỏng một vòng quay có xác suất ra màu đỏ là $\tfrac{1}{3}$?
3. Làm thế nào để các cặp chữ số mô phỏng một biến cố có xác suất 0.35?
4. Ở @fig:frq-sim, Leo sút trượt cả ba quả phạt đền trong bao nhiêu khối? Xác suất thực nghiệm của biến cố này là bao nhiêu?
:::
