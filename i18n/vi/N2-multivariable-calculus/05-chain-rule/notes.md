---
title: Ghi chú
source: content/N2-multivariable-calculus/05-chain-rule/notes.md
source_hash: "473287a2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Giáo trình phép tính vi phân năm 1755 của Euler xét các hàm hai biến hoặc nhiều biến và các vi phân của chúng [@euler1755]. Nó chứa định lý về hàm thuần nhất mà ta gọi là đồng nhất thức Euler (@prop:euler-homogeneous). Euler và những người kế tục ông dùng quy tắc dây chuyền cho đạo hàm riêng ở dạng cổ điển của @eq:chain-classical, với các vi phân và không có khái niệm ánh xạ tuyến tính.

Carl Jacobi nghiên cứu định thức của các đạo hàm riêng của $n$ hàm theo $n$ biến vào năm 1841 [@jacobi1841]. Ông gọi nó là định thức hàm, và ngày nay nó là định thức Jacobi. Quy tắc @eq:chain-det cho hàm hợp thuộc về lý thuyết của nó.

Đạo hàm như một ánh xạ tuyến tính xuất hiện muộn hơn, với công trình của Fréchet và những người khác vào đầu thế kỷ hai mươi, và nó cho quy tắc dây chuyền dạng ngắn gọn của @thm:chain-rule-rn. Jean Dieudonné xây dựng giáo trình giải tích của ông dựa trên bất đẳng thức giá trị trung bình (@thm:mean-value-inequality) chứ không dựa trên định lý giá trị trung bình. Chỉ có bất đẳng thức là đúng cho các ánh xạ nhận giá trị trong $\mathbb{R}^m$ hoặc trong một không gian vô hạn chiều [@dieudonne1960]. Năm 1906 Jacques Hadamard đặt câu hỏi khi nào một ánh xạ có ma trận Jacobi khả nghịch tại mọi điểm là một song ánh [@hadamard1906]; @exr:chain-hadamard cho câu trả lời của ông.

## Đi tiếp từ đây

Chương 6 áp dụng quy tắc dây chuyền hai lần để có các đạo hàm cấp hai dọc theo một đoạn thẳng, và cùng với chúng là công thức Taylor nhiều biến. Chương 8 dùng bất đẳng thức giá trị trung bình trong chứng minh định lý hàm ngược, và quy tắc cho ma trận Jacobi của ánh xạ ngược từ @sec:chain-matrices. Các định thức của ánh xạ tọa độ cực và tọa độ cầu, $r$ và $\rho^2 \sin\varphi$, trở lại trong Chương 11 như các thừa số trong phép đổi biến của tích phân bội. Tọa độ cực, tọa độ trụ và tọa độ cầu cũng là bối cảnh của phương trình truyền nhiệt và phương trình truyền sóng trên hình tròn và hình cầu trong các tập về phương trình vi phân.

## Sách khác

[@spivak1965, Chapter 2] chứng minh quy tắc dây chuyền với cùng ước lượng phần dư trong vài dòng. [@rudin1976, Chapter 9] trình bày quy tắc dây chuyền và bất đẳng thức giá trị trung bình cho các ánh xạ giữa các không gian $\mathbb{R}^n$, với chuẩn toán tử như ở đây. [@munkres1991, Chapter 2] và [@hubbard2015, Chapter 1] cho nhiều ví dụ giải sẵn về quy tắc dây chuyền dưới dạng ma trận.
