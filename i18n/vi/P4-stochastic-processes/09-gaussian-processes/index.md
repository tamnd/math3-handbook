---
title: Quá trình Gauss
source: content/P4-stochastic-processes/09-gaussian-processes/index.md
source_hash: "dbb1759f"
translator: agent
reviewed_by: ""
---

Lượng khí carbon dioxide trong không khí được đo ở Mauna Loa, Hawaii, từ năm 1958 (@fig:gpr-opening). Đường cong đi lên, càng lúc càng dốc hơn, và có một chu kỳ mùa. Giả sử bạn biết nó đến hết năm 2015. Giá trị của tháng sau sẽ là bao nhiêu, của mười năm sau là bao nhiêu, và giá trị thật có thể cách câu trả lời của bạn bao xa?

::: figure fig:gpr-opening {fig=p4-gpr-opening width=1.0}
Các trung bình tháng ở Mauna Loa, tính bằng phần triệu (ppm), từ tháng 3 năm 1958 đến tháng 12 năm 2025, lấy từ tệp của NOAA. Đường nét đứt đánh dấu cuối năm 2015. Mục 9.7 để riêng các tháng sau mốc đó ra để kiểm tra.
:::

Một quá trình Gauss trả lời bằng một phân phối trên các đường cong. Kỳ vọng và hiệp phương sai của nó xác định nó, và phân phối khi biết một số giá trị được suy ra bằng đại số tuyến tính.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Chuỗi số liệu ở Mauna Loa là dữ liệu đo thật. Mọi quỹ đạo trong các hình khác đều là mô phỏng.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định xem một hàm có phải là một hiệp phương sai hay không, và dựng các hiệp phương sai mới từ các hiệp phương sai cũ;
- nói khi nào một quá trình là dừng, và tìm độ đo phổ của nó;
- nhận ra một quá trình Gauss dừng có tính chất Markov qua hiệp phương sai của nó;
- lấy điều kiện chuyển động Brown theo điểm cuối của nó, và khai triển một quá trình theo các biến chuẩn độc lập;
- dự đoán một đường cong từ các giá trị có nhiễu, kèm theo một dải, và kiểm tra dự đoán trên các giá trị mà phép khớp chưa thấy.

## Kiến thức cần có

Từ Chương 1, bạn cần sự tồn tại của một quá trình có các phân phối hữu hạn chiều cho trước. Từ P3, bạn cần [[gaussian-random-vector|vectơ Gauss]] (Chương 7), các phân phối có điều kiện của chúng (Chương 9), [[bochner-theorem|định lý Bochner]] (Chương 6), [[gaussian-process|quá trình Gauss]] và [[brownian-motion|chuyển động Brown]] (Chương 13). Từ A1, bạn cần phân tích Cholesky (Chương 12).
