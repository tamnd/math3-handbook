---
title: Tóm tắt
source: content/S13-data-and-chance/05-box-plots/summary.md
source_hash: "7c7e8a93"
translator: agent
reviewed_by: ""
---

- Ở đầu chương, các biểu đồ chấm về độ dài bật xa của hai lớp chồng lên nhau, và khó nói lớp nào bật xa hơn. Các biểu đồ hộp song song đã trả lời câu hỏi đó.
- Bộ năm số tóm tắt gồm giá trị nhỏ nhất, $Q_1$, số trung vị, $Q_3$ và giá trị lớn nhất. Cộng một số vào mỗi giá trị thì cộng số đó vào năm con số, và nhân mỗi giá trị với một số dương thì nhân năm con số với số đó (@prop:box-scale).
- Biểu đồ hộp vẽ bộ năm số tóm tắt phía trên một thang đo: một hộp từ $Q_1$ đến $Q_3$ với một đoạn thẳng tại số trung vị, và các râu đến giá trị nhỏ nhất và giá trị lớn nhất. Mỗi phần trong bốn phần chứa khoảng một phần tư dữ liệu, dù nó dài bao nhiêu.
- Biểu đồ hộp chỉ giữ lại năm con số, nên những dữ liệu khác nhau có thể có cùng một biểu đồ hộp (@prop:box-same-plot). Nó không thể cho thấy các đống hay mốt.
- Các ngưỡng là $Q_1 - 1.5 \times (Q_3 - Q_1)$ và $Q_3 + 1.5 \times (Q_3 - Q_1)$. Theo quy tắc 1.5 × IQR, các giá trị nằm ngoài các ngưỡng là giá trị ngoại lai. Chúng được vẽ thành những chấm riêng, và các râu dừng ở các giá trị cuối cùng nằm trong các ngưỡng. Đổi đơn vị không làm thay đổi những giá trị nào là giá trị ngoại lai (@prop:box-units).
- Một giá trị ngoại lai theo quy tắc là một giá trị cần xem lại, không phải một lỗi cần xóa.
- Các biểu đồ hộp song song của các nhóm trên cùng một thang đo so sánh trung tâm, độ phân tán, phần chồng lên nhau và các giá trị ngoại lai. Nếu số trung vị của một nhóm lớn hơn $Q_3$ của một nhóm khác, thì ít nhất một nửa nhóm thứ nhất lớn hơn $Q_3$ đó (@prop:box-median-above).

## Ký hiệu

Chương này không giới thiệu ký hiệu mới nào.
