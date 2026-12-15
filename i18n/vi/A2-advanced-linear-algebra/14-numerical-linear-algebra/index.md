---
title: Đại số tuyến tính số và con đường phía trước
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/index.md
source_hash: "00252c0e"
translator: agent
reviewed_by: ""
---

Không chương trình nào tìm các trị riêng của một ma trận $1000 \times 1000$ từ đa thức đặc trưng của nó. Các nghiệm của một đa thức bậc cao di chuyển rất xa khi các hệ số của nó thay đổi ở chữ số cuối cùng, và theo định lý Abel, không công thức nào cho ra chúng sau một số hữu hạn bước. Các phương pháp chạy trên máy tính là những phép lặp chỉ dùng phép nhân, phép quay và phép phản xạ, và chúng làm việc với số dấu phẩy động. @fig:nla-opening cho thấy phương pháp được dùng nhiều nhất trong số đó, thuật toán QR, khi đang chạy.

::: figure fig:nla-opening {fig=a2-nla-opening width=0.95}
Các phần tử của một ma trận Hessenberg trên $H_k$ cỡ $6 \times 6$ sau $k$ bước QR, với các trị riêng $32, 16, 8, 4, 2, 1$. Ô càng đậm thì phần tử càng lớn, và các ô có viền là đường chéo phụ dưới. Mỗi bước chia phần tử $(i + 1, i)$ của đường chéo phụ dưới cho khoảng $\lambda_i / \lambda_{i + 1} = 2$, nên $H_k$ tiến tới một ma trận tam giác có các trị riêng nằm trên đường chéo.
:::

Chương này là một chuyến tham quan ngắn qua lĩnh vực đó, và nó khép lại cuốn sách. Trước hết ta cố định một mô hình của số học dấu phẩy động và hỏi một thuật toán tốt có thể hứa hẹn điều gì: một đáp số tính được là đáp số chính xác của một bộ dữ liệu bị thay đổi chút ít. Sau đó ta nghiên cứu ba họ phương pháp. Thuật toán QR tìm mọi trị riêng của một ma trận đặc. Các phương pháp Krylov chỉ dùng các tích $Av$, nên chúng dùng được cho các ma trận thưa cỡ lớn của khoa học và kỹ thuật. Các phương pháp ngẫu nhiên tìm phần chính của một ma trận lớn từ một vài mẫu ngẫu nhiên. Mục cuối cùng giới thiệu các tập sách tiếp nối A2.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu mô hình của số học dấu phẩy động, và chặn sai số làm tròn của một tích vô hướng;
- phân biệt sai số tiến với sai số ngược, và đánh giá một thuật toán qua sai số ngược của nó và số điều kiện;
- đưa một ma trận về dạng Hessenberg và chạy thuật toán QR có dịch;
- dựng một không gian con Krylov bằng phương pháp Arnoldi và phương pháp Lanczos, và giải một hệ xác định dương bằng phương pháp gradient liên hợp với một chặn cho sai số;
- tìm một phân tích giá trị kỳ dị xấp xỉ của một ma trận lớn bằng cách lấy mẫu ngẫu nhiên;
- chọn tập sách tiếp theo để đọc sau A2.

## Kiến thức cần có

Từ N1 bạn cần số dấu phẩy động và chặn làm tròn $\operatorname{fl}(x) = x(1 + \delta)$, $\lvert \delta \rvert \le u$ (@def:num-float, @prop:num-rounding, @rem:num-ieee). Từ A1 bạn cần [[round-off-error|sai số làm tròn]] và [[partial-pivoting|chọn trụ một phần]], phân tích LU và phân tích QR (@alg:lu, @thm:qr), phép phản xạ Householder (@def:householder-reflection, @alg:householder-qr), và phương pháp lũy thừa (@alg:power-method, @prop:power-method). Bạn cũng cần các ma trận [[positive-definite|xác định dương]] (@def:positive-definite) và phân tích giá trị kỳ dị cùng định lý Eckart và Young (@thm:svd, @thm:eckart-young).

Từ Chương 13 bạn cần các chuẩn toán tử, số điều kiện của một hệ tuyến tính và sai số ngược của một nghiệm (@thm:man-perturbation, @prop:man-backward-error), và tính xen kẽ của các trị riêng (@cor:man-interlacing).
