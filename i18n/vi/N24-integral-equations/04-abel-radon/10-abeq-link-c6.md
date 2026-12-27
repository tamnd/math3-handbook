---
title: "Liên kết: chụp cắt lớp"
source: content/N24-integral-equations/04-abel-radon/10-abeq-link-c6.md
source_hash: "b3fb9f19"
translator: agent
reviewed_by: ""
---

Mục này nối chương với các bức ảnh của C6. Các phần sau không dựa vào mục này.

## Chiếu ngược có lọc {#sec:abeq-link-back-projection link=C6}

Trong C6, Mục 8.8, cùng biến đổi này là @def:imgp-radon, với $s$ thay cho $p$ của ta. Góc $\varphi$ và biến đổi Fourier là như nhau. Ở đó @thm:imgp-fourier-slice là @eq:abeq-slice, và công thức @eq:imgp-polar với $|\sigma|$ là bước dẫn đến @eq:abeq-stability.

C6 tính $f$ từ $Rf$ bằng phép [[filtered-back-projection|chiếu ngược có lọc]] (@thm:imgp-filtered-back-projection): nhân $\hat g(\varphi, \sigma)$ với $|\sigma|$, biến đổi ngược lại, rồi lấy tích phân trên mọi đường thẳng đi qua $x$. Công thức Radon @eq:abeq-radon làm hai bước này theo thứ tự ngược lại. Trước hết công thức này lấy trung bình trên các đường thẳng ở mỗi khoảng cách đến $x$, rồi lọc với $-\frac{1}{\pi q} \frac{d}{dq}$. Với một điểm $x$, thứ tự thứ hai cần một tổng theo $q$. Với cả một bức ảnh, thứ tự thứ nhất nhanh hơn, vì bộ lọc chỉ tác động một lần trên mỗi góc.

Thừa số $|\sigma|$ không mâu thuẫn với thừa số $|\sigma|^{1/2}$ của @thm:abeq-stability. Bản thân tích phân trên các đường thẳng đi qua $x$ có tác dụng làm trơn, và tích phân này trả lại nửa kia.

## Cần bao nhiêu đường thẳng? {#sec:abeq-link-sampling link=C6}

Cho $f$ bằng 0 với $|x| > b$, và giả sử $\hat f$ nhỏ với $|\xi| > N$. Trên mỗi góc, một hàm có các tần số đến $N$ cần các mẫu cách nhau một khoảng $d \le \frac{1}{2N}$. Theo @eq:abeq-slice, các góc $\varphi_k = \frac{\pi k}{M}$ cho $\hat f$ trên $M$ đường thẳng đi qua 0. Trên đường tròn $|\xi| = N$, hai điểm kề nhau cách nhau khoảng $\frac{\pi N}{M}$. Vì $f$ bằng 0 ở ngoài một hình tròn có đường kính $2b$, các mẫu của $\hat f$ nên cách nhau không quá $\frac{1}{2b}$. Từ đó có quy tắc
$$ M \ge 2\pi b N . $$ {#eq:abeq-angles}
Bức ảnh của C6 có $b = 1$ và $d = \frac{1}{64}$, nên $N = 32$ và $2\pi b N \approx 201$. C6 lấy 180 góc, ít hơn số này một chút. Quy tắc này chỉ cho biết cỡ của số góc cần lấy, chứ không phải là một định lý.

## Một hình quạt các góc bị thiếu {#sec:abeq-link-missing-sector link=C6}

Giả sử máy quét không thể đạt tới các góc có $|\varphi| < \delta$. Khi đó, theo @eq:abeq-slice, ta không biết $\hat f$ trong một hình quạt kép quanh trục thứ nhất. Nếu $f$ có giá compact, thì $\hat f$ là một hàm nguyên của hai biến phức, và các giá trị của $\hat f$ ở ngoài hình quạt vẫn xác định $\hat f$. Vậy chỉ có một $f$.

Nhưng nghiệm không ổn định. Lấy sóng của @ex:abeq-wave với $N = 16$ và $\delta = 10^\circ$. Theo @eq:abeq-wave, mọi tích phân đã biết trên các đường thẳng có độ lớn không vượt quá $e^{-\pi N^2 \sin^2 \delta} \approx 3 \cdot 10^{-11}$, trong khi sóng có độ cao 1. Không dụng cụ nào nhìn thấy sóng này. Trong một bức ảnh dựng từ dữ kiện như vậy, các cạnh có pháp tuyến nằm trong hình quạt bị thiếu sẽ bị nhòe. Tập dự kiến Bài toán ngược xét những câu hỏi như thế trong trường hợp tổng quát: có thể tìm được những gì một cách ổn định, và một phương pháp thêm vào những gì từ bên ngoài dữ kiện.
