---
title: "Lý thuyết Littlewood-Paley"
source: content/N13-harmonic-analysis/05-littlewood-paley/index.md
source_hash: "beb95986"
translator: agent
reviewed_by: ""
---

Định lý Plancherel đọc chuẩn $\lVert f \rVert_2$ từ độ lớn của các tần số của $f$. Với $p \ne 2$ độ lớn đó không cho $\lVert f \rVert_p$: nếu ta nhân các hệ số Fourier với những số có môđun $1$, chuẩn trong $L^p$ có thể thay đổi theo một thừa số bất kỳ. @fig:hlp-opening cho thấy hai tổng của $16$ hàm mũ với các hệ số $1$. Cả hai có chuẩn $4$ trong $L^2$. Tổng ở bên phải chỉ lớn ở gần một điểm của đường tròn, còn tổng ở bên trái có độ lớn gần như nhau trên mỗi phần của nó.

::: figure fig:hlp-opening {fig=n13-hlp-opening width=0.95}
Các giá trị tuyệt đối của hai tổng có $16$ số hạng trên $[0, 1]$. Trái: các tần số $2, 4, 8, \dots, 2^{16}$. Trên mỗi khoảng trong $128$ khoảng ngắn, dải màu đi từ giá trị nhỏ nhất đến giá trị lớn nhất, và đường cong là căn của trung bình của bình phương. Phải: các tần số $1, 2, \dots, 16$. Đường nét đứt là chuẩn $4$ trong $L^2$. Các lũy thừa bậc bốn của các chuẩn trong $L^4$ và $L^2$ có tỉ số $1.9375$ ở bên trái và $10.6875$ ở bên phải.
:::

Ở bên trái mỗi quãng tám $2^j \le |\xi| < 2^{j+1}$ chỉ có một tần số. Ở bên phải quãng tám từ $8$ đến $16$ có tám tần số. Littlewood và Paley đã tìm ra phần nào của định lý Plancherel còn lại. Ta gộp mọi tần số có $2^{j-1} < |\xi| < 2^{j+1}$ vào một mảnh $\Delta_j f$. Khi đó hàm $\big( \sum_j |\Delta_j f|^2 \big)^{1/2}$ có cùng chuẩn trong $L^p$ như $f$, sai khác các hằng số, với $1 < p < \infty$.

Ở tỉ lệ $2^{-j}$ một đạo hàm tác động như thừa số $2^j$. Vậy độ lớn của các mảnh cho thấy $f$ trơn đến mức nào.

## Mục tiêu

Sau chương này bạn có thể:

- tính lũy thừa bậc bốn của một tổng các hàm mũ bằng cách đếm, và giải thích vì sao tần số ở các quãng tám khác nhau gần giống dấu ngẫu nhiên độc lập;
- chứng minh bất đẳng thức Khinchin cho mọi số mũ $0 < p < \infty$, và dùng nó để đi từ một hàm sang các dãy hàm;
- chứng minh định lý của Littlewood và Paley cho các mảnh trơn và cho các phép cắt sắc;
- chặn nhiều hàm cực đại cùng một lúc, và thay các mảnh bởi đạo hàm của mở rộng Poisson;
- đọc các chuẩn của $H^s$ và $C^{0,\gamma}$ từ các mảnh, và từ đó chứng minh các phép nhúng;
- chứng minh rằng các tổng riêng bậc $2^j$ của một chuỗi Fourier hội tụ hầu khắp nơi;
- tính các mảnh của một hàm được lấy mẫu, và đo số mũ Hölder của nó.

## Kiến thức cần có

Bạn cần các tích phân kỳ dị nhận giá trị trong một không gian Hilbert (@thm:hcz-vector) và biến đổi Hilbert trên $L^p$ (@thm:hht-riesz). Một cận cực đại cho sự hội tụ theo @prop:hht-maximal-principle. Từ Chương 2 bạn cần định lý Marcinkiewicz (@thm:hip-marcinkiewicz) và mệnh đề đảo của bất đẳng thức Hölder (@lem:hip-converse). Từ Chương 1 bạn cần hàm cực đại với một hàm trọng (@thm:hmx-weighted), @thm:hmx-majorant và nhân Poisson (@def:hmx-poisson). Từ N8 bạn cần các hàm Schwartz (@thm:ftr-inversion) và các không gian $H^s$ (@def:tdis-sobolev), và từ N6 tính độc lập của các chữ số nhị phân (@thm:fub-binary-digits).

Các hàm nhận giá trị phức trừ khi có nói rõ là thực. Ta viết $g_t(x) = t^{-n} g(x/t)$ với $t > 0$ và một hàm $g$ trên $\mathbb{R}^n$, và $e_k(x) = e^{2 \pi i k x}$ trên $\mathbb{T} = \mathbb{R} / \mathbb{Z}$. Ký hiệu của một toán tử là hàm mà toán tử đó nhân vào biến đổi Fourier.
