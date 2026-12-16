---
title: Ghi chú
source: content/N3-real-analysis/10-arzela-ascoli/notes.md
source_hash: "599ade95"
translator: agent
reviewed_by: ""
---

## Lịch sử

Giulio Ascoli nghiên cứu giới hạn của các họ đường cong trong một hồi ký của Viện Hàn lâm Lincei đề năm 1883-84. Ông định nghĩa tính liên tục ngang nhau của một họ, tức là tính đồng liên tục đều của chúng ta, và chứng minh rằng một họ bị chặn có tính chất này chứa một dãy hội tụ đều [@ascoli1884]. Đây là bước từ (2) sang (1) trong @thm:asc-arzela-ascoli. Cesare Arzelà đọc một bài báo tại Viện Hàn lâm Bologna ngày 16 tháng 12 năm 1894, in năm 1895. Ông chứng minh rằng điều kiện đó cũng là cần, và như vậy tìm ra định lý ở dạng đầy đủ cho các hàm trên một khoảng [@arzela1895]. Cả hai tác giả đều làm việc trước khi ngôn ngữ không gian mêtric ra đời. Họ nói về các đường cong và về các hàm của đường, một tên gọi của Volterra cho các hàm của hàm.

Định lý tồn tại cho $y' = f(t, y)$ với $f$ liên tục là của Giuseppe Peano. Năm 1890 ông chứng minh nó cho các hệ phương trình, và ông lưu ý rằng nghiệm không nhất thiết duy nhất [@peano1890]. Arzelà đọc một bài báo thứ hai tại Bologna ngày 24 tháng 3 năm 1895, trong đó đưa ra chứng minh của @thm:asc-peano: các nghiệm xấp xỉ tạo thành một họ đồng liên tục, và một dãy con hội tụ đều cho một nghiệm [@arzela1895b]. @exr:asc-tonelli đi theo một biến thể muộn hơn thường được ghi công cho Leonida Tonelli, trong đó các xấp xỉ nhìn lùi lại một bước.

Maurice Fréchet đặt các kết quả này vào luận án năm 1906 của ông, nơi định nghĩa các không gian mêtric và các tập compact một cách tổng quát. Ở đó, theo sau Ascoli và Arzelà, ông mô tả các tập compact của các hàm liên tục với khoảng cách của sự hội tụ đều [@frechet1906]. Ivar Fredholm giải các phương trình tích phân loại hai với nhân liên tục vào năm 1903 [@fredholm1903]. Sau đó Frigyes Riesz tách ra tính chất của toán tử tích phân mà các chứng minh của ông cần đến. Trong một bài báo năm 1918, ông nghiên cứu các phương trình $x - Kx = y$ với $K$ là một ánh xạ tuyến tính compact trên các hàm liên tục với chuẩn max. Ông cũng chứng minh rằng hình cầu đơn vị đóng của một không gian vô hạn chiều không compact [@riesz1918]. Jean Dieudonné chỉ ra năm 1950 rằng định lý Peano không đúng trong $c_0$, với một phương trình thuộc loại trong cái bẫy của @sec:asc-peano [@dieudonne1950].

## Đi tiếp từ đây

Chương 14 chứng minh định lý Stone-Weierstrass. Cùng với định lý Arzelà-Ascoli, nó mô tả các tập trù mật và các tập compact của $C(K)$. N4 chứng minh sự tồn tại và tính duy nhất nghiệm của các phương trình vi phân, với định lý Picard-Lindelöf của Chương 8 và định lý Peano của chương này. N5 chứng minh định lý Montel về các họ chuẩn tắc bằng định lý Arzelà-Ascoli, và dùng nó cho định lý ánh xạ Riemann. N6 mô tả các tập compact của các không gian $L^p$ bằng một điều kiện cùng loại, với sự kiểm soát đều các phép tịnh tiến thay cho tính đồng liên tục. N7 phát triển các toán tử compact trên các không gian Banach và Hilbert, định lý thay phiên Fredholm và định lý phổ cho các toán tử compact tự liên hợp. Phép tính biến phân, N17, bắt đầu từ phương pháp trực tiếp của @sec:asc-uses.

## Sách khác

[@rudin1976, Chapter 7] định nghĩa các họ đồng liên tục, và chứng minh rằng một dãy đồng liên tục bị chặn từng điểm trên một không gian mêtric compact có một dãy con hội tụ đều. [@pugh2015, Chapter 4] chứng minh định lý trong một chương về các không gian hàm, bên cạnh các định lý của Weierstrass và của Picard. [@teschl2012, Chapter 2] chứng minh định lý Peano trong $\mathbb{R}^n$ bằng các đa giác Euler và định lý Arzelà-Ascoli. [@dieudonne1960] chứng minh định lý cho các ánh xạ từ một không gian mêtric compact vào một không gian Banach, và @exr:asc-compact-range xử lý các ánh xạ vào một không gian compact theo cùng cách. Trong Mathlib, tính đồng liên tục tại một điểm, tính đồng liên tục và tính đồng liên tục đều là `EquicontinuousAt`, `Equicontinuous` và `UniformEquicontinuous`, còn `Metric.equicontinuousAt_iff` và `Metric.uniformEquicontinuous_iff` cho các dạng của chúng với $\varepsilon$ và $\delta$. @thm:asc-uniform-equicontinuity là `CompactSpace.uniformEquicontinuous_of_equicontinuous`, và @prop:asc-lipschitz-family là `LipschitzWith.uniformEquicontinuous`. Định lý Arzelà-Ascoli là `ArzelaAscoli.isCompact_of_equicontinuous` và `BoundedContinuousFunction.arzela_ascoli`, với các biến thể `arzela_ascoli₁` và `arzela_ascoli₂`. Các toán tử compact là `IsCompactOperator`. Mathlib không có dạng nào của định lý Peano [@mathlib2026].
