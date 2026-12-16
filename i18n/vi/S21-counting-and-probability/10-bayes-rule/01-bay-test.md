---
title: "Một bảng 10 000 người"
source: content/S21-counting-and-probability/10-bayes-rule/01-bay-test.md
source_hash: "720b8e5a"
translator: agent
reviewed_by: ""
---

Trước khi viết bất kỳ công thức nào, ta đếm người. Mục này mô tả một xét nghiệm y khoa bằng ba con số và tìm xem một kết quả dương tính có nghĩa là gì.

## Ba con số

Mọi xét nghiệm y khoa đều mắc hai loại sai lầm. Nó có thể bỏ sót bệnh ở một người có bệnh, và nó có thể báo động ở một người không có bệnh.

::: definition def:bay-test-words (Các từ cho một xét nghiệm) {lean="none: school names for P(T | I), P(T^c | I^c) and P(I) in a finite probability space"}
Cho $I$ là biến cố “người đó có bệnh” và $T$ là biến cố “xét nghiệm dương tính”.

1. **Tỉ lệ nền** của bệnh là $P(I)$, tỉ lệ người trong nhóm có bệnh.
2. **Độ nhạy** của xét nghiệm là $P(T \mid I)$, xác suất có kết quả dương tính ở một người có bệnh.
3. **Độ đặc hiệu** của xét nghiệm là $P(T^{c} \mid I^{c})$, xác suất có kết quả âm tính ở một người không có bệnh.
4. Một kết quả **dương tính giả** là một kết quả dương tính ở một người không có bệnh. Một kết quả âm tính giả là một kết quả âm tính ở một người có bệnh.
:::

Một xét nghiệm tốt có độ nhạy và độ đặc hiệu gần bằng 1. Tỉ lệ dương tính giả $P(T \mid I^{c})$ bằng 1 trừ độ đặc hiệu. Tỉ lệ nền không phải là một tính chất của xét nghiệm. Nó là một tính chất của nhóm người mà ta xét nghiệm.

## Bảng

Lấy xét nghiệm của phần mở đầu: tỉ lệ nền 1%, độ nhạy 90%, độ đặc hiệu 95%. Hãy tưởng tượng 10 000 người làm xét nghiệm, và điền một bảng theo bốn bước.

1. Trong 10 000 người, 1% có bệnh: 100 người. 9900 người còn lại khỏe mạnh.
2. Xét nghiệm phát hiện 90% trong 100 người có bệnh: 90 kết quả dương tính và 10 kết quả âm tính.
3. Xét nghiệm âm tính ở 95% trong 9900 người khỏe mạnh: 9405 kết quả âm tính. 495 kết quả còn lại là dương tính giả.
4. Cộng các cột: $90 + 495 = 585$ kết quả dương tính và $10 + 9405 = 9415$ kết quả âm tính.

::: example ex:bay-table (Bảng 10 000 người)
Bốn bước cho bảng này.

| | Dương tính | Âm tính | Tổng |
|---|---|---|---|
| Có bệnh | 90 | 10 | 100 |
| Khỏe mạnh | 495 | 9405 | 9900 |
| Tổng | 585 | 9415 | 10 000 |

Một người có kết quả dương tính là một trong 585 người ở cột thứ nhất. Trong số này, 90 người có bệnh. Vì vậy
$$ P(I \mid T) = \frac{90}{585} \approx 0.154. $$
Một kết quả dương tính làm tăng xác suất có bệnh từ 1% lên khoảng 15%, nhưng một người có kết quả dương tính vẫn có khả năng khỏe mạnh cao hơn.
:::

Bảng là cây tần số của @fig:bay-tree dưới một dạng khác. Mỗi ô là một đường đi của cây.

::: figure fig:bay-tree {fig=s21-bay-tree width=0.85}
Một cây tần số cho 10 000 người. Lần chia thứ nhất theo bệnh, với tỉ lệ nền 1%. Lần chia thứ hai theo kết quả xét nghiệm, với độ nhạy 90% cho những người có bệnh và độ đặc hiệu 95% cho những người khỏe mạnh. Hai lá có kết quả dương tính chứa 90 và 495 người.
:::

## Một kết quả âm tính

Cùng bảng đó trả lời câu hỏi cho một kết quả âm tính. Một người có kết quả âm tính là một trong 9415 người ở cột thứ hai, và 10 người trong số đó có bệnh:
$$ P(I \mid T^{c}) = \frac{10}{9415} \approx 0.0011. $$
Với một bệnh hiếm, một kết quả âm tính là bằng chứng mạnh. Một kết quả dương tính là bằng chứng yếu hơn so với điều hầu hết mọi người nghĩ, vì nhóm khỏe mạnh quá lớn. Một tỉ lệ nhỏ của một nhóm lớn có thể lớn hơn một tỉ lệ lớn của một nhóm nhỏ.

::: pitfall pit:bay-base-rate (Quên tỉ lệ nền)
Độ nhạy 90% là $P(T \mid I)$. Câu hỏi là về $P(I \mid T)$. Nhầm lẫn hai số này là lỗi của @pit:cnd-prosecutor, và nó bỏ qua tỉ lệ nền. Mỗi khi bạn đọc “xét nghiệm chính xác 90%”, hãy hỏi: bao nhiêu người trong nhóm có bệnh, và bao nhiêu kết quả dương tính giả đến từ những người khỏe mạnh?
:::

::: check chk:bay-test
1. Một xét nghiệm có độ nhạy 80% và độ đặc hiệu 90%. Xác suất có kết quả dương tính giả ở một người khỏe mạnh là bao nhiêu?
2. Lập bảng 10 000 người cho tỉ lệ nền 5%, độ nhạy 80% và độ đặc hiệu 90%.
3. Từ bảng của bạn, tìm $P(I \mid T)$ và $P(I \mid T^{c})$.
:::
