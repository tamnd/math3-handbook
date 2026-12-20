---
title: "Ghi chú"
source: content/C4-optimization/06-gradient-descent/notes.md
source_hash: "1649f6d4"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. Cauchy đề xuất phương pháp đường dốc nhất năm 1847, trong một ghi chú ngắn về cách giải các hệ phương trình từ thiên văn học [@cauchy1847]. Ông viết hệ thành một phương trình $u = 0$ với $u \ge 0$, và đi từ một giá trị đoán theo hướng ngược gradient của $u$ với một bước làm $u$ nhỏ đi. Ông chọn bước bằng cách giải một phương trình một chiều, một dạng sớm của tìm kiếm theo đường chính xác. L. Landweber nghiên cứu cùng phép lặp đó cho các phương trình tích phân tuyến tính loại một năm 1951 [@landweber1951], và chứng minh rằng nó hội tụ tới một nghiệm khi bước đủ nhỏ.

B. Polyak chứng minh năm 1963 rằng phương pháp hạ gradient hội tụ tuyến tính dưới bất đẳng thức nay mang tên ông và tên S. Łojasiewicz [@polyak1963]. A. Goldstein [@goldstein1964], cùng E. Levitin và B. Polyak [@levitin1966], đưa ra phương pháp gradient chiếu cho các ràng buộc. M. Frank và P. Wolfe đưa ra phương pháp của họ năm 1956 cho các bài toán quy hoạch bậc hai với ràng buộc tuyến tính [@frank1956]. L. Armijo đề xuất quy tắc chọn bước của ông năm 1966 [@armijo1966]. Quy tắc này không cần tìm kiếm theo đường chính xác và vẫn giữ được sự hội tụ của phương pháp. J. Barzilai và J. Borwein phát hiện năm 1988 rằng một bước lấy từ hai gradient cuối cùng làm phương pháp hạ gradient nhanh hơn nhiều trong thực hành, mặc dù các giá trị không giảm ở mọi bước [@barzilai1988].

Cuốn sách của B. Polyak [@polyak1987] tập hợp lý thuyết của các phương pháp gradient với các hằng số $L$ và $\mu$, và các bài giảng của Y. Nesterov [@nesterov2018] thêm các cận dưới cho thấy tốc độ nào là tốt nhất. Y. Nesterov chứng minh năm 2012 tốc độ hội tụ của phương pháp hạ theo tọa độ ngẫu nhiên [@nesterov2012], và S. Wright tổng quan các phương pháp theo tọa độ [@wright2015].

## Đi tiếp từ đây

Chương 7 cho thấy không phương pháp bậc nhất nào làm tốt hơn cấp $1/k^2$ trên các hàm lồi $L$-trơn, và đưa ra phương pháp tăng tốc của Nesterov, phương pháp đạt cấp đó. Khi hàm lồi mạnh, nó thay hệ số $1 - 1/\kappa$ bằng khoảng $1 - 1/\sqrt\kappa$, tốc độ của phương pháp gradient liên hợp trên một hàm bậc hai. Chương 8 dùng đạo hàm cấp hai để bỏ sự phụ thuộc vào $\kappa$ gần một điểm cực tiểu. Chương 10 mở rộng phương pháp gradient chiếu thành phương pháp gradient gần kề cho các số hạng không trơn như chuẩn $\lVert x \rVert_1$. Chương 11 thay gradient bằng một ước lượng ngẫu nhiên, như trong học máy, nơi cỡ bước được gọi là tốc độ học. Chương 12 dùng tốc độ hội tụ cho hàm không lồi của @thm:gdes-nonconvex-rate.

## Sách khác

Y. Nesterov [@nesterov2018, Chapters 1 and 2] chứng minh các tốc độ hội tụ của các phương pháp gradient và các cận dưới, và B. Polyak [@polyak1987] là một trình bày kinh điển. A. Beck [@beck2017] trình bày các phương pháp gradient chiếu và gradient gần kề, phương pháp Frank-Wolfe và phương pháp hạ theo tọa độ với chứng minh đầy đủ. S. Boyd và L. Vandenberghe [@boyd2004, Chapter 9] và J. Nocedal và S. Wright [@nocedal2006, Chapter 3] bàn về tìm kiếm theo đường và thực hành của các phương pháp giảm. P. C. Hansen [@hansen2010] giải thích các hệ số lọc của các phương pháp lặp và việc dừng sớm cho các bài toán đặt không chỉnh.
