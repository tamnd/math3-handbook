---
title: "Ghi chú"
source: content/C4-optimization/10-proximal-methods/notes.md
source_hash: "be8a85fb"
translator: agent
reviewed_by: ""
---

## Lịch sử

N. Z. Shor và các đồng nghiệp ở Kiev phát triển phương pháp dưới gradient trong những năm 1960 cho các bài toán lớn về kế hoạch và vận tải [@shor1985]. J.-J. Moreau định nghĩa toán tử gần kề và bao vào năm 1962 và 1965, trong một nghiên cứu về các hàm lồi trên không gian Hilbert nhằm ứng dụng vào cơ học [@moreau1965]. Ông chứng minh phân tích của @prop:prox-moreau-decomposition ở đó. B. Martinet đề xuất phương pháp điểm gần kề năm 1970 để giải các bất đẳng thức biến phân [@martinet1970]. R. T. Rockafellar nghiên cứu nó cho các toán tử đơn điệu năm 1976 và chứng minh sự hội tụ với các bước không chính xác [@rockafellar1976]; áp dụng cho bài toán đối ngẫu, nó cho phương pháp nhân tử.

ADMM ra đời từ giải tích số của phương trình đạo hàm riêng. R. Glowinski và A. Marroco [@glowinski1975] cùng D. Gabay và B. Mercier [@gabay1976] đề xuất nó cho các bài toán biến phân phi tuyến được rời rạc hóa bằng phần tử hữu hạn. P.-L. Lions và B. Mercier [@lions1979] nghiên cứu các phương pháp tách cho tổng của hai toán tử đơn điệu, trong đó có tách tiến-lùi và phương pháp của J. Douglas và H. Rachford.

R. Tibshirani đề xuất lasso năm 1996 như một phương pháp hồi quy vừa co rút các hệ số vừa chọn biến trong một bước [@tibshirani1996]. I. Daubechies, M. Defrise và C. De Mol chứng minh năm 2004 rằng phép lặp ngưỡng mềm hội tụ cho các bài toán ngược với hàm phạt thưa [@daubechies2004]. A. Beck và M. Teboulle gọi phương pháp này là ISTA, thêm động lượng của Nesterov năm 2009, và chứng minh tốc độ $O(1/k^2)$ [@beck2009]. Năm 2011, S. Boyd và các đồng tác giả chỉ ra rằng ADMM phù hợp với thống kê và học máy trên nhiều máy tính [@boyd2011], và phương pháp này được dùng rộng rãi trở lại.

## Đi về đâu

Chương 11 thay gradient của $f$ bằng một ước lượng ngẫu nhiên. Một bước gần kề có thể theo sau một bước như vậy giống như nó theo sau bước gradient chính xác ở đây, và điều này xử lý được một số hạng chính quy hóa như chuẩn 1 trong các bài toán học với nhiều mẫu. Chương 12 xét các bài toán không lồi. Ở đó bất đẳng thức Kurdyka-Łojasiewicz của chương ấy là công cụ thường dùng để chứng minh rằng phương pháp gradient gần kề hội tụ tới một điểm dừng. Toán tử gần kề của chuẩn hạt nhân lấy ngưỡng các giá trị kỳ dị, và ADMM tách biến phân toàn phần khỏi phần khớp dữ liệu trong xử lý ảnh.

## Các sách khác

N. Parikh và S. Boyd [@parikh2014] trình bày một khảo sát ngắn về các toán tử gần kề, kèm một danh mục các toán tử của những hàm thông dụng và các phương pháp xây dựng trên chúng. A. Beck [@beck2017] chứng minh cẩn thận các tốc độ của những phương pháp này: Chương 6 bàn về toán tử gần kề và Chương 10 về phương pháp gradient gần kề. S. Boyd và các đồng tác giả [@boyd2011] trình bày ADMM, sự hội tụ của nó, và cách dùng nó cho lasso, các bài toán đồng thuận và chia sẻ. Y. Nesterov [@nesterov2018, Chapter 3] trình bày phương pháp dưới gradient và các cận dưới cho các bài toán không trơn.
