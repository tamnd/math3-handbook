---
title: "Biểu đồ hộp: so sánh hai nhóm"
source: content/S13-data-and-chance/05-box-plots/index.md
source_hash: "a2e851fd"
translator: agent
reviewed_by: ""
---

Học sinh của hai lớp 7A và 7B bật xa tại chỗ trong giờ thể dục. Mỗi học sinh bật một lần, và thầy giáo ghi lại độ dài theo xăng-ti-mét. Mỗi lớp có 15 học sinh. @fig:box-opening cho thấy 30 lần bật dưới dạng hai biểu đồ chấm trên cùng một thang đo.

::: figure fig:box-opening {fig=s13-box-opening width=1}
Độ dài bật xa tại chỗ của 15 học sinh lớp 7A và 15 học sinh lớp 7B, tính bằng xăng-ti-mét.
:::

Lớp nào bật xa hơn? Các chấm của lớp 7A có vẻ nằm lệch về bên phải hơn một chút, nhưng hai nhóm chồng lên nhau trên phần lớn thang đo. Lần bật tốt nhất của lớp 7B, 160 cm, dài hơn phần lớn các lần bật của lớp 7A. Với 30 chấm thì khó thấy được câu trả lời, và với 300 chấm thì còn khó hơn nữa. Trong chương này, ta vẽ mỗi lớp thành một hình nhỏ, một biểu đồ hộp, dựng từ năm con số. Hai biểu đồ hộp trên cùng một thang đo cho thấy ngay mỗi nhóm nằm ở đâu và phân tán đến đâu.

::: note {for=teachers}
Chương này biến các tứ phân vị của Chương 4 thành một hình vẽ. Mục thứ nhất định nghĩa bộ năm số tóm tắt và chứng minh rằng cộng một số vào mỗi giá trị, hoặc nhân mỗi giá trị với một số dương, thì làm điều tương tự với năm con số đó. Mục thứ hai vẽ biểu đồ hộp và chứng minh bằng một ví dụ rằng những bộ dữ liệu khác nhau có thể có cùng một biểu đồ hộp. Mục thứ ba đưa ra quy tắc 1.5 × IQR cho giá trị ngoại lai, với các ngưỡng của nó, và chứng minh rằng đổi đơn vị không làm thay đổi những giá trị được quy tắc đánh dấu. Mục thứ tư so sánh hai nhóm bằng các biểu đồ hộp song song. Mục này chứng minh rằng khi số trung vị của một nhóm lớn hơn tứ phân vị trên của nhóm kia, thì ít nhất một nửa nhóm thứ nhất lớn hơn tứ phân vị đó. Các lỗi hay gặp là vẽ biểu đồ hộp từ dữ liệu chưa sắp xếp và đọc một phần dài hơn thành nhiều giá trị hơn. Các lỗi khác là xóa một giá trị ngoại lai theo quy tắc như thể nó là một lỗi, và đọc một số trung vị cao hơn thành “mọi học sinh của nhóm này đều giỏi hơn”.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm bộ năm số tóm tắt của dữ liệu;
- vẽ một biểu đồ hộp và đọc lại năm con số từ nó;
- dùng quy tắc 1.5 × IQR để tìm giá trị ngoại lai, và vẽ chúng trong một biểu đồ hộp;
- so sánh hai nhóm bằng các biểu đồ hộp trên cùng một thang đo, bằng những câu đầy đủ về trung tâm, độ phân tán và phần chồng lên nhau.

## Trước khi bắt đầu

Từ Chương 4, bạn cần [[quartile|các tứ phân vị]], [[data-range|khoảng biến thiên]] và [[interquartile-range|khoảng tứ phân vị]], và từ Chương 3, bạn cần [[data-median|số trung vị]] và [[outlier|giá trị ngoại lai]]. Từ Chương 2, bạn cần [[dot-plot|biểu đồ chấm]].
