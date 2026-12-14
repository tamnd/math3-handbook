---
title: Ghi chú
source: content/A1-linear-algebra/05-dimension/notes.md
source_hash: "f9d0bea5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hermann Grassmann xây dựng lý thuyết đầu tiên về các không gian có số chiều tùy ý trong cuốn sách năm 1844 của ông [@grassmann1844]. Ông lập các đại lượng từ một danh sách đơn vị bằng tổng và bội, đặt câu hỏi khi nào một đại lượng dựng được từ các đại lượng khác, và đếm số đơn vị mà một hệ đại lượng cần. Công thức của @thm:dimension-of-sum thường được gọi theo tên ông. Độc giả thấy cuốn sách khó đọc, và các ý tưởng của nó lan truyền chậm, như phần ghi chú của Chương 4 đã kể.

Bổ đề trao đổi mang tên Ernst Steinitz, người chứng minh nó năm 1913 [@steinitz1913]. Đề tài của ông không phải là đại số tuyến tính. Riemann đã chỉ ra rằng các số hạng của một chuỗi số thực hội tụ có điều kiện có thể được sắp xếp lại để cho một tổng tùy ý. Steinitz đặt cùng câu hỏi đó cho các chuỗi vectơ trong $\mathbb{R}^n$, và ông cần một bổ đề thay lần lượt từng vectơ của một hệ sinh bằng các vectơ của một danh sách độc lập. Chứng minh qua một hệ thuần nhất ở @sec:exchange là chứng minh có trong phần lớn sách hiện đại.

Năm 1942, Paul Halmos viết một cuốn sách về không gian vectơ hữu hạn chiều theo phong cách trừu tượng mà John von Neumann đã dùng cho các không gian của cơ học lượng tử. Lần xuất bản thứ hai năm 1958 của cuốn sách trở thành khuôn mẫu cho các giáo trình của cả một thế hệ [@halmos1958, Sections 5 to 8]. Thứ tự của chương này, gồm độc lập tuyến tính, cơ sở, số chiều và tọa độ, đi theo khuôn mẫu đó. Bốn không gian con ở @sec:four-subspaces đến từ truyền thống kia, truyền thống xuất phát từ ma trận. Gilbert Strang gọi các kết quả về chúng là định lý cơ bản của đại số tuyến tính, và ông vẽ hình của @fig:four-subspaces trong một bài báo năm 1993 [@strang1993].

Định lý Oddtown ở @exr:oddtown là một ví dụ kinh điển của “phương pháp đại số tuyến tính” trong tổ hợp, trong đó một chặn cho một phép đếm đến từ số chiều của một không gian. László Babai và Péter Frankl đã tập hợp nhiều chứng minh như vậy [@babai1992].

## Đi tiếp từ đây

Chương 6 dùng cơ sở để viết mỗi ánh xạ tuyến tính giữa các không gian hữu hạn chiều thành một ma trận. Chương đó biến @eq:dim-column-null thành định lý hạng và số khuyết cho ánh xạ: số chiều của không gian bằng số chiều của hạt nhân cộng số chiều của ảnh. Phép đổi cơ sở ở @sec:coordinate-vectors trở thành ở đó một quan hệ giữa các ma trận của cùng một ánh xạ. Chương 10 chỉ ra rằng không gian hàng và không gian null là phần bù trực giao của nhau, và dựng các cơ sở gồm các vectơ đơn vị đôi một trực giao. Với mỗi ma trận $A$, Chương 13 tìm một cơ sở của không gian hàng và một cơ sở của không gian cột mà $A$ ghép thành cặp. Ma trận đưa mỗi vectơ của cơ sở thứ nhất thành một bội của một vectơ của cơ sở thứ hai. Đó là phân tích giá trị kỳ dị. Tập A2 bàn về các không gian không có cơ sở hữu hạn, nơi sự tồn tại của cơ sở cần đến tiên đề chọn.

## Sách khác

[@axler2024, Chapter 2] chứng minh bổ đề trao đổi theo phương pháp của Steinitz và phát triển khái niệm số chiều mà hoàn toàn không dùng ma trận. [@hefferon2020, Chapter Two] chứng minh cùng các kết quả với nhiều ví dụ giải chi tiết, và có một chủ đề về các hình vuông của @exr:equal-sum-squares. [@strang2023, Chapter 3] đặt bốn không gian con vào trung tâm và tính mọi thứ từ dạng rút gọn. [@halmos1958] vẫn là một trình bày ngắn gọn và sáng sủa cho bạn đọc ưa cách nhìn trừu tượng.
