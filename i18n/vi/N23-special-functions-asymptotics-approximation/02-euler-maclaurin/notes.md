---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/notes.md
source_hash: "94569244"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1730, James Stirling tính lôgarit của các giai thừa bằng một chuỗi, và ông tìm ra hằng số $\frac12 \ln 2\pi$ [@stirling1730]. Chuỗi của ông không phải là chuỗi của chương này. Chuỗi theo các lũy thừa của $\frac1z$ là của Abraham de Moivre. Lúc đầu ông chỉ biết hằng số ấy dưới dạng một giá trị bằng số. Cả hai chuỗi thường được gọi chung bằng tên Stirling.

Leonhard Euler phát biểu công thức tổng trong một bài báo viết năm 1732 [@euler1738b], và chẳng bao lâu sau ông dùng công thức đó cho tổng của tất cả các số $1/k^2$ và cho hằng số $\gamma$ [@euler1741b]. Colin Maclaurin tìm ra công thức một cách độc lập và công bố nó trong cuốn *Treatise of Fluxions* năm 1742. Cả hai ông đều làm việc mà không có số hạng dư, bằng một phép tính giống như phép tính với các ký hiệu trong @sec:eums-opening. Siméon Denis Poisson bổ sung cho công thức một số hạng dư trong thập niên 1820. Ông dùng chuỗi lượng giác, như trong @prop:eums-fourier.

Jacques Binet tìm ra hai tích phân của ông cho $\mu(z)$ trong một công trình dài năm 1839. Hai tích phân này cần $\operatorname{Re} z > 0$. Thomas Stieltjes muốn có công thức Stirling cả với $\operatorname{Re} z < 0$. Năm 1889 ông suy ra công thức trong mặt phẳng bỏ đi trục âm, với một cận sai số từ bất đẳng thức $|x + z| \ge (x + |z|) \cos \frac\theta2$ [@stieltjes1889]. Đây là bước 3 trong chứng minh của @thm:eums-stirling.

Giovanni Plana công bố công thức của @sec:eums-abel-plana năm 1820, và Niels Henrik Abel chứng minh công thức ấy năm 1823. Gradimir Milovanović kể lại lịch sử của cả hai công thức tổng [@milovanovic2017]. Poisson dùng quy tắc hình thang cho hàm tuần hoàn năm 1827, và ông thấy quy tắc này hội tụ nhanh đến mức nào. Bài tổng quan của Trefethen và Weideman theo dõi ý tưởng này từ đó đến các chương trình ngày nay [@trefethenweideman2014].

## Đi tiếp từ đây

Chương 5 của tập này làm cho khái niệm chuỗi tiệm cận trở nên chính xác. Quy tắc của @sec:eums-divergence, dừng trước số hạng nhỏ nhất, là điểm khởi đầu của lý thuyết về các sai số nhỏ cỡ hàm mũ ở chương đó. Chương 7 và Chương 11 lấy tích phân dọc theo các đường thẳng đứng, và cần @cor:eums-vertical để có sự hội tụ. Trong Chương 10, quy tắc hình thang trên một chu tuyến cho cách tính bằng số các biến đổi Laplace ngược.

Trong lý thuyết số, độ lớn của $\Gamma$ trên các đường thẳng đứng có mặt trong mọi chứng minh dùng phương trình hàm của $\zeta$. Ở đó, @thm:eums-zeta là cách thông thường để tính $\zeta$ và các không điểm ở độ cao nhỏ.

## Sách khác

Cuốn [@olver1974, Chương 8] có công thức, tích phân trên chu tuyến cho số hạng dư, và chuỗi Stirling với các cận chặt hơn cho đối số phức. Tài liệu [@andrewsaskeyroy1999, Phụ lục D] là một phần trình bày ngắn, và Chương 1 của cuốn đó suy ra công thức Stirling. Tài liệu [@olver2026, Chương 2, 5 và 24] là nguồn tra cứu các công thức và các bảng số Bernoulli. Cuốn [@edwards1974, Chương 6] giải thích cách tính $\zeta$ bằng tay với công thức của chương này. Về các tổng giống như tổng trong @exr:eums-exponential-sum, xem [@berndt1989, Chương 14].

Trong Mathlib [@mathlib2026], các đa thức Bernoulli là `Polynomial.bernoulli`, cùng với đạo hàm `Polynomial.derivative_bernoulli`, các tổng lũy thừa `Polynomial.sum_range_pow_eq_bernoulli_sub` và hàm sinh `Polynomial.bernoulli_generating_function`. Mathlib có chuỗi Fourier với $n \ge 2$, dưới tên `hasSum_one_div_nat_pow_mul_fourier`. Mathlib có công thức Stirling cho các giai thừa, dưới tên `Stirling.factorial_isEquivalent_stirling`. Quy tắc hình thang có cận với đạo hàm cấp hai, `trapezoidal_error_le_of_c2`. Mathlib không có công thức Euler-Maclaurin với số hạng dư cấp $m$, không có công thức Stirling cho đối số phức và không có công thức Abel-Plana.
