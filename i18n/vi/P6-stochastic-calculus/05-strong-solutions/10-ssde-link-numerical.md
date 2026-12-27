---
title: "Liên hệ: các phương pháp số cho phương trình"
source: content/P6-stochastic-calculus/05-strong-solutions/10-ssde-link-numerical.md
source_hash: "1c9e3501"
translator: agent
reviewed_by: ""
---

Mục này so sánh Mục 5.9 với phương pháp Euler trong C1. Các phần sau không phụ thuộc vào mục này.

## Vì sao nhiễu làm mất nửa bậc {#sec:ssde-euler-link link=C1}

C1 Chương 10 nghiên cứu các phương pháp một bước cho $y' = f(t, y)$. Phương pháp Euler $y_{n + 1} = y_n + h f(t_n, y_n)$ gây ra sai số địa phương $\frac12 h^2 y''(\xi)$ ở mỗi bước. Khoảng $T/h$ sai số như vậy, mỗi sai số được luồng ổn định của phương trình mang đi tiếp, cộng lại thành một sai số toàn cục có cỡ $(T/h) \cdot h^2 = T h$. Phương pháp Euler có bậc $1$, và nói chung một sai số địa phương cỡ $h^{p + 1}$ cho bậc $p$.

Lược đồ Euler-Maruyama gây ra một loại sai số địa phương mới. Trên một bước, nghiệm tăng thêm $\int_{t_k}^{t_{k + 1}} (\sigma(X_s) - \sigma(X_{t_k})) \, dB_s$ so với lược đồ. Trong trường hợp một chiều, lượng này xấp xỉ $\frac12 \sigma \sigma'(X_{t_k}) ((\Delta B)^2 - h)$, và căn trung bình bình phương của nó là $\lvert \sigma \sigma' \rvert h/\sqrt 2$. Lượng này có cỡ $h$, chứ không phải $h^2$, và theo quy tắc cho phương trình vi phân thường thì nó sẽ cho bậc $0$. Điều đó không xảy ra, vì các sai số này có trung bình $0$ khi biết quá khứ và không tương quan giữa các bước. Chúng cộng lại như các bước của một bước ngẫu nhiên: $T/h$ sai số như vậy có căn trung bình bình phương $\sqrt{T/h} \cdot h = \sqrt{T h}$. Vậy bậc mạnh là $\frac12$, một nửa bậc của phương pháp Euler.

Với chuyển động Brown hình học, $\sigma \sigma'(x) = \sigma^2 x$, và tổng đó cho số hạng dẫn đầu $S_0 \sigma^2 e^{(\mu + \sigma^2/2) T} \sqrt{T h/2}$ của @ex:ssde-em-gbm. Lược đồ Milstein thêm $\frac12 \sigma \sigma'(X_{t_k}) ((\Delta B)^2 - h)$ vào mỗi bước, và điều này khử số hạng đó của sai số. Các sai số địa phương còn lại của nó có cỡ $h^{3/2}$ với trung bình $0$, và chúng cộng lại thành bậc $1$. Khi lấy trung bình, ta chỉ thấy các trung bình của những sai số địa phương. Số hạng cỡ $h$ có trung bình $0$, các trung bình còn lại có cỡ $h^2$, và bậc yếu của Euler-Maruyama là $1$, như với phương pháp Euler.

Các phương pháp Runge-Kutta và các phương trình cứng trong C1 có các dạng tương tự ngẫu nhiên [@kloedenplaten1992]. Một lược đồ có bậc mạnh cao hơn phải mô phỏng nhiều hơn các số gia $\Delta B$: từ bậc $\frac32$ trở đi, nó cần các tích phân $\int (B_s - B_{t_k}) \, ds$ trên các bước. Với nhiều chuyển động Brown, nói chung bậc $1$ cần các tích phân lặp $\int (B^i_s - B^i_{t_k}) \, dB^j_s$.
