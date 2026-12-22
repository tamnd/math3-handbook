---
title: Khí carbon dioxide ở Mauna Loa
source: content/P4-stochastic-processes/09-gaussian-processes/01-gpr-opening.md
source_hash: "8ff5ddfe"
translator: agent
reviewed_by: ""
---

Tệp `co2_mm_mlo.txt` của NOAA chứa một giá trị trung bình cho mỗi tháng, tính bằng ppm [@noaagml2026]. Giá trị đầu tiên trong $814$ giá trị của tệp là $315.71$, cho tháng 3 năm 1958, và giá trị cuối cùng là $427.49$, cho tháng 12 năm 2025. Các tháng bị thiếu được điền bằng nội suy, và các giá trị từ tháng 12 năm 2022 đến ngày 4 tháng 7 năm 2023 được đo ở Maunakea gần đó. Mức nồng độ tăng dần, và bây giờ tăng nhanh hơn năm 1960. Mỗi năm có một chu kỳ mùa: năm 2025, giá trị cao nhất là $430.51$ vào tháng 5 và thấp nhất là $424.37$ vào tháng 9.

Một công thức có thể bắt chước cả hai điều đó. Lấy một parabol theo thời gian cộng một hằng số cho mỗi tháng trong mười hai tháng. Khớp công thức đó bằng phương pháp bình phương tối thiểu với $694$ giá trị đến hết tháng 12 năm 2015. Với $120$ tháng từ 2016 đến 2025, các dự đoán của nó thấp hơn giá trị thật trung bình $2.03$ ppm. Công thức không hề cảnh báo điều này.

Thay vào đó, ta xem các giá trị là một quỹ đạo của một quá trình $(X_t)$ và mô tả hai giá trị bất kỳ liên hệ với nhau thế nào. Các giá trị tại hai thời điểm $s$ và $t$ gần nhau thì gần bằng nhau. Các giá trị cách nhau một số nguyên năm thì ở cùng một điểm của chu kỳ mùa. Cả hai nhận xét đều nói về $\operatorname{Cov}(X_s, X_t) = K(s, t)$, đại lượng phải lớn khi $s - t$ nhỏ, và lớn hơn tại $s - t = 1$ năm so với tại nửa năm.

Nếu quá trình là Gauss thì kỳ vọng của nó và hàm $K$ xác định mọi phân phối hữu hạn chiều của nó. Phân phối của một giá trị tương lai khi biết các giá trị quá khứ lại là phân phối chuẩn. Kỳ vọng và phương sai của nó tìm được bằng cách giải một hệ tuyến tính. Phương sai cho ta dải. Một dải $95$ phần trăm trung thực chứa mỗi giá trị về sau với xác suất $0.95$.

Kế hoạch này cần câu trả lời cho ba câu hỏi (@fig:gpr-map).

- Những hàm $K$ nào được phép? Mục 9.2 nêu điều kiện, và Mục 9.3 mô tả mọi hàm liên tục như vậy chỉ phụ thuộc vào $s - t$.
- Các quỹ đạo trông như thế nào, và những quá trình nào có trí nhớ ngắn? Các Mục 9.4 đến 9.6 nghiên cứu quá trình Ornstein-Uhlenbeck, cầu Brown và chuyển động Brown phân thứ, và khai triển một quỹ đạo thành một chuỗi.
- Ta lấy điều kiện theo dữ liệu và chọn $K$ thế nào? Mục 9.7 làm cả hai việc cho Mauna Loa, và Mục 9.8 nối kết quả với C5.

::: figure fig:gpr-map {fig=p4-gpr-map width=1.0}
Sơ đồ của chương. Một mũi tên đi từ một kết quả đến một kết quả dùng nó.
:::

::: check chk:gpr-opening
1. Có người đề xuất $K(s, t) = 1$ khi $|s - t| \le 1$ và $K(s, t) = 0$ trong các trường hợp còn lại. Hãy lấy các thời điểm $0$, $1$, $2$ và tìm ra một mâu thuẫn.
2. Vì sao việc một mô hình khớp với dữ liệu đến năm 2015 không phải là lý do để tin vào dải của nó cho năm 2025?
:::
