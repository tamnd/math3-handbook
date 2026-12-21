---
title: "Liên hệ: tối ưu hóa trong các tập sau"
source: content/C4-optimization/12-nonconvex/07-ncvx-link-c5.md
source_hash: "1b147622"
translator: agent
reviewed_by: ""
---

Mục cuối cùng này của tập sách nhìn về phía trước. Không phần nào của C4 phụ thuộc vào nó.

## Các phương pháp của tập này đi về đâu {#sec:ncvx-link-forward link=C5}

### Phân tích dữ liệu

Tập C5 Phân tích dữ liệu dùng các phương pháp của tập này làm công cụ. Phân tích thành phần chính ở đó là bài toán của @sec:ncvx-benign. Các [[principal-direction|hướng chính]] đầu tiên cực đại hóa phương sai của dữ liệu đã chiếu, và [[eckart-young-mirsky-theorem|định lý Eckart-Young-Mirsky]] (@thm:eym-mirsky-approximation) cho xấp xỉ hạng thấp tốt nhất, tức cực tiểu của @eq:ncvx-factorization. C5 khớp các mô hình tuyến tính bằng bình phương tối thiểu, bài toán của @prop:ncvx-least-squares-pl, và thêm các hàm phạt của Chương 10 cho hồi quy ridge và lasso. Hồi quy logistic cực tiểu hóa một hàm tổn thất lồi trơn bằng các phương pháp của các Chương 6 và 8, và máy vectơ hỗ trợ giải một bài toán quy hoạch toàn phương lồi qua đối ngẫu của Chương 4.

### Tối ưu tổ hợp

Tập C7 Tối ưu tổ hợp, chưa được viết, sẽ xét quy hoạch nguyên, nơi các biến phải là số nguyên, như trong @eq:ncvx-integer-program. Công cụ chính của nó sẽ là công cụ của @sec:ncvx-hard: giải bài toán nới lỏng, một bài toán quy hoạch tuyến tính, bằng các phương pháp của các Chương 5 và 9, và dùng giá trị của nó làm cận. Các mặt phẳng cắt thêm vào những bất đẳng thức tuyến tính mà mọi điểm nguyên đều thỏa nhưng nghiệm tối ưu phân số vi phạm. Với các ma trận liên thuộc của đồ thị hai phía, mọi đỉnh của bài toán nới lỏng đều là điểm nguyên, và đối ngẫu của Chương 5 cho các định lý của Kőnig và Menger cùng định lý luồng cực đại lát cắt cực tiểu.

### Giải tích lồi, học máy và điều khiển

Ba tập sau nữa cũng chưa được viết, và ta chỉ nêu chúng bằng lời. C17 Giải tích lồi tiếp tục liên hợp, dưới vi phân và đối ngẫu của các Chương 2 và 4 trong không gian vô hạn chiều, cùng lý thuyết toán tử đơn điệu đứng sau các phương pháp gần kề của Chương 10. C12 Toán học của học máy bắt đầu từ các bài toán không lồi của chương này: việc huấn luyện mạng nơ-ron, vai trò của các điểm yên ngựa và của các bài toán lành tính, và tốc độ của các phương pháp gradient ngẫu nhiên. C24 Lý thuyết điều khiển giải các bài toán tối ưu trên các quỹ đạo, nơi ẩn số là một hàm của thời gian.

### Những gì tập này không bàn tới

Bốn chủ đề của tối ưu hóa nằm ngoài C4. Quy hoạch nguyên được để lại cho C7 trong tương lai. Phép tính biến phân cực tiểu hóa một phiếm hàm trên một không gian hàm, với phương trình Euler-Lagrange làm điều kiện bậc nhất. Điều khiển tối ưu thêm vào một hệ động lực, với nguyên lý cực đại Pontryagin và phương trình Bellman, chủ đề của C24 trong tương lai. Các phương pháp không dùng đạo hàm, như phương pháp của Nelder và Mead, chỉ dùng các giá trị của $f$, giống như thuật toán Piyavskii.
