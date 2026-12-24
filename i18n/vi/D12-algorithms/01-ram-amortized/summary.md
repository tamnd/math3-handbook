---
title: "Tóm tắt"
source: content/D12-algorithms/01-ram-amortized/summary.md
source_hash: "1cd30470"
translator: agent
reviewed_by: ""
---

- Máy RAM theo từ có một bộ nhớ gồm các từ $w \geq \log_2 n$ bit, và các phép đọc, ghi, số học, so sánh và nhảy mỗi phép tốn một bước (@def:amz-word-ram). Các số lớn được đếm trong mô hình bit. Các hằng số nhân phụ thuộc vào chi tiết của mô hình, nên chi phí được phát biểu bằng $O$, $\Omega$ và $\Theta$.
- Một vòng lặp đúng khi một bất biến đúng lúc bắt đầu, vẫn đúng sau mỗi lượt và cho kết quả lúc kết thúc. Nó dừng khi một biến thiên vòng lặp, là một số tự nhiên, giảm ở mỗi lượt (@def:amz-variant). Thuật toán Euclid thực hiện nhiều nhất $2 \lfloor \log_2 b \rfloor + 2$ lượt (@prop:amz-euclid-variant), và thuật toán lá cờ sắp xếp ba màu trong $n$ lượt (@alg:amz-dutch-flag). Các thuật toán đệ quy được chứng minh bằng quy nạp mạnh.
- Chi phí trong trường hợp xấu nhất là chi phí lớn nhất trên các đầu vào có một kích thước cho trước (@def:amz-worst-case), và chi phí trung bình là giá trị trung bình theo một luật trên các đầu vào đó (@def:amz-average-case).
- Tích phân chặn các tổng của hàm đơn điệu từ cả hai phía (@prop:amz-sum-integral). Chúng cho $\ln(n+1) \le H_n \le 1 + \ln n$ và $\log_2 n! = n \log_2 n - n \log_2 e + O(\log n)$ (@prop:amz-log-factorial). Các hệ thức truy hồi được giải bằng một phỏng đoán và một phép quy nạp với một hằng số cố định.
- Chi phí khấu hao chặn tổng chi phí của mọi dãy thao tác (@def:amz-amortized-cost). Phân tích gộp chặn trực tiếp tổng: $n$ phép tăng của một bộ đếm nhị phân lật $2n - s(n)$ bit (@thm:amz-counter), và $n$ phép thêm vào một mảng gấp đôi tốn ít hơn $3n$ bước (@thm:amz-dynamic-array).
- Phương pháp kế toán lưu tín dụng trên dữ liệu và giữ chúng không âm. Ba tín dụng cho mỗi phép thêm trả cho mảng gấp đôi, và một hàng đợi làm từ hai ngăn xếp tốn nhiều nhất $3e + d$ cho $e$ phép Enqueue và $d$ phép Dequeue (@prop:amz-two-stack-queue).
- Phương pháp thế năng dùng một hàm $\Phi \geq 0$ với $\Phi(D_0) = 0$ và chi phí khấu hao $c_i + \Phi(D_i) - \Phi(D_{i-1})$ (@def:amz-potential, @thm:amz-potential-method). Với $\Phi = \max(2n - c, c/2 - n)$, một mảng gấp đôi khi đầy và giảm một nửa khi hệ số tải dưới một phần tư tốn nhiều nhất 3 bước cho mỗi thao tác (@prop:amz-shrinking-array).
- Chi phí kỳ vọng đến từ một đầu vào ngẫu nhiên hoặc từ các lựa chọn ngẫu nhiên của thuật toán. Một hoán vị ngẫu nhiên có trung bình $H_n$ kỷ lục (@thm:amz-records), và do đó bài toán tuyển dụng với một thứ tự ngẫu nhiên tuyển trung bình $H_n$ lần, trên mọi đầu vào.
- Trong Lean, một chi phí là một hàm viết cạnh thuật toán. Tính dừng của thuật toán Euclid là biến thiên của nó, số lần lật của bộ đếm được kiểm tra bằng `decide`, và `Nat.log` và `Nat.clog` là phần nguyên dưới và phần nguyên trên của $\log_2$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi(D)$ | thế năng của một cấu trúc dữ liệu $D$, một số không âm và bằng 0 ở trạng thái ban đầu | @sec:amz-potential |
