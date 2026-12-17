---
title: "Công thức Bayes và xét nghiệm y khoa"
source: content/S21-counting-and-probability/10-bayes-rule/index.md
source_hash: "16ceca97"
translator: agent
reviewed_by: ""
---

Một bệnh xảy ra ở 1 trong 100 người. Một xét nghiệm cho bệnh này phát hiện 90% số người có bệnh, và nó báo động sai ở 5% số người không có bệnh. Xét nghiệm của bạn dương tính. Xác suất để bạn có bệnh là bao nhiêu? Đáp số 90% có vẻ tự nhiên. Đáp số đúng là khoảng 15%.

::: figure fig:bay-opening {fig=s21-bay-opening width=0.9}
585 kết quả dương tính trong 10 000 người được xét nghiệm. Chỉ 90 kết quả trong số đó đến từ những người có bệnh. 495 kết quả còn lại đến từ những người khỏe mạnh.
:::

@fig:bay-opening cho thấy lý do. Trong một nhóm 10 000 người, 100 người có bệnh, và xét nghiệm phát hiện 90 người trong số đó. Nhưng 9900 người khỏe mạnh, và 5% của số đó là 495 người. Vì vậy những người khỏe mạnh cho số kết quả dương tính nhiều hơn năm lần so với những người có bệnh. Chương này làm cho phép đếm trở nên chính xác, biến nó thành một công thức, công thức Bayes, và dùng công thức này để học hỏi từ bằng chứng.

::: note {for=teachers}
@sec:bay-test thực hiện toàn bộ phép tính với một bảng 10 000 người và các số tự nhiên, trước khi có bất kỳ công thức nào. Học sinh theo dõi một phép đếm người dễ hơn một thương của các xác suất có điều kiện, và phép đếm cho thấy vai trò của tỉ lệ nền. @sec:bay-rule viết phép đếm thành công thức Bayes và chỉ ra đáp số phụ thuộc vào tỉ lệ nền như thế nào. @sec:bay-causes xét nhiều nguyên nhân, với bài toán ba cánh cửa. @sec:bay-update lặp lại công thức cho một xét nghiệm thứ hai và giới thiệu tỉ số cược. Lỗi thường gặp là nhầm lẫn $P(\text{dương tính} \mid \text{có bệnh})$ với $P(\text{có bệnh} \mid \text{dương tính})$, như trong @pit:cnd-prosecutor.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. mô tả một xét nghiệm bằng độ nhạy và độ đặc hiệu của nó, và một nhóm người bằng tỉ lệ nền của nhóm;
2. điền một bảng 10 000 người cho một xét nghiệm, và đọc từ bảng xác suất có bệnh khi biết kết quả;
3. phát biểu và chứng minh công thức Bayes, và dùng nó với hai nguyên nhân trở lên;
4. giải thích tại sao một kết quả dương tính với một bệnh hiếm thường là dương tính giả;
5. cập nhật một xác suất sau mỗi kết quả mới, và làm tương tự với tỉ số cược.

## Những gì bạn cần

Từ Chương 8, bạn cần [[conditional-probability-school|xác suất có điều kiện]], [[multiplication-rule-probability|công thức nhân xác suất]], [[total-probability-school|công thức xác suất toàn phần]] (@thm:cnd-total) và phép đảo ngược của @thm:cnd-swap. Từ Chương 9, bạn cần các biến cố [[independent-events-school|độc lập]].
