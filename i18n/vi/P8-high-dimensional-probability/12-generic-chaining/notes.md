---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/12-generic-chaining/notes.md
source_hash: "1d51e4b1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1975, Xavier Fernique chứng tỏ rằng tích phân entropy cho đúng cỡ với các quá trình Gauss dừng [@fernique1975]. Trong cùng công trình, ông chặn các quá trình tổng quát bằng một tích phân có một độ đo, tức là vế phải của @prop:gnc-measure. Ông hỏi có phải mỗi quá trình Gauss bị chặn đều có một độ đo như vậy không. Michel Talagrand đưa ra chứng minh năm 1987 [@talagrand1987]. Năm 1996, ông dùng tên gọi phương pháp xâu chuỗi tổng quát trong tiêu đề của một bài báo [@talagrand1996b]. Năm 2001, ông thay độ đo bằng các dãy phân hoạch [@talagrand2001].

Câu hỏi về các dấu ngẫu nhiên bỏ ngỏ trong khoảng 25 năm. Witold Bednorz và Rafał Latała trả lời câu hỏi này năm 2014 [@bednorzlatala2014]. Jinyoung Park và Huy Tuan Pham chứng minh @thm:gnc-selector trong một bài báo năm 2024 [@parkpham2024b], và định lý này cũng từng là một giả thuyết của Talagrand.

Bất đẳng thức độ lệch của ma trận lấy từ một bài báo của Christopher Liaw, Abbas Mehrabian, Yaniv Plan và Roman Vershynin [@liaw2017]. Một ứng dụng nằm ngoài cuốn sách này là thời gian phủ của một đồ thị: thời gian trung bình để một bước đi ngẫu nhiên đi qua mọi đỉnh. Jian Ding, James Lee và Yuval Peres chứng tỏ rằng một quá trình Gauss trên các đỉnh xác định thời gian này sai khác một nhân tử hằng số, và chứng minh của họ dùng $\gamma_2$ [@dingleeperes2012].

## Đi tiếp từ đây

Hai cuốn N46 và G42 nghiên cứu các vật thể lồi có số chiều cao, và các thiết diện và hình chiếu ngẫu nhiên của các vật thể này là các ma trận ngẫu nhiên trên một tập. Cuốn P15 dùng bất đẳng thức độ lệch của ma trận cho các ma trận thiết kế không phải là Gauss.

## Sách khác

Cuốn sách của Talagrand là tài liệu tham khảo chuẩn của chủ đề này, và các Chương 2 và 3 của cuốn sách đó chứa các Mục từ 12.2 đến 12.5 và phần lớn Mục 12.6 [@talagrand2021]. Cuốn sách của Vershynin phát biểu định lý độ đo trội và cho thấy nhiều ứng dụng của định lý [@vershynin2018, Mục 8.5 đến 9.2].

## Lean

Mathlib có các độ đo Gauss và các số phủ, nhưng không có $\gamma_2$, không có bất đẳng thức Slepian và không có định lý độ đo trội [@mathlib2026]. @def:gnc-gamma chỉ cần một khoảng cách, nên được dự định là một liên kết mới cùng với các kết quả đếm của @exr:gnc-lean-sums.
