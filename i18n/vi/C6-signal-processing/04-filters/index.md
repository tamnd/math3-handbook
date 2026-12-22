---
title: "Bộ lọc"
source: content/C6-signal-processing/04-filters/index.md
source_hash: "ff21d76d"
translator: agent
reviewed_by: ""
---

Một cuộc điện thoại được ghi bên cạnh một dây điện. Giọng nói nằm giữa 300 và 3400 Hz. Dây điện thêm vào một tiếng ù 50 Hz và họa âm thứ hai của nó, 100 Hz. Bạn muốn giữ nguyên giọng nói và bỏ tiếng ù. Hiệu của hai mẫu kề nhau, $y[n] = x[n] - x[n-1]$, làm âm 50 Hz yếu đi 25 lần. Nhưng nó cũng làm các âm ở 3400 Hz mạnh gấp hơn 8 lần các âm ở 300 Hz.

Một bộ lọc tốt hơn giữ nguyên độ mạnh của mọi âm từ 300 Hz trở lên và làm mọi âm từ 100 Hz trở xuống yếu đi 100 lần. Nó cần bao nhiêu hệ số? Một bộ lọc có thể bỏ hẳn các âm thấp không?

Câu trả lời cho câu hỏi thứ hai là không, nếu bộ lọc chỉ dùng hiện tại và quá khứ. Vậy ta phải nói rõ ta chấp nhận những sai số nào (@fig:fltr-specification). Chương này có ba cách tìm một bộ lọc ngắn trong phạm vi các sai số đó: một cửa sổ, bình phương tối thiểu, và sai số lớn nhất nhỏ nhất có thể.

::: figure fig:fltr-specification {fig=c6-fltr-specification width=1}
(a) Độ lợi của một bộ lọc thông thấp với 11 hệ số. Nó nằm trong hai miền tô màu: cách $1$ không quá $\delta_p$ trên dải thông, và không quá $\delta_s$ trên dải chắn. (b) Độ lợi của một bộ lọc khác với 11 hệ số. Trong @exr:fltr-read, bạn đọc các dải và các sai số của nó.
:::

Trong hai mục cuối, tín hiệu và nhiễu đều ngẫu nhiên. Ta tính bộ lọc đưa bản ghi đến gần tín hiệu nhất có thể. Sau đó một bộ lọc tự tìm ra các hệ số này, mỗi lần một mẫu.

## Mục tiêu

Sau chương này, bạn có thể:

- viết yêu cầu cho một bộ lọc, và nói vì sao một bộ lọc nhân quả ổn định không thể bằng $0$ trên một dải;
- nhận ra bốn loại bộ lọc pha tuyến tính và các không điểm mà mỗi loại buộc phải có;
- thiết kế một bộ lọc thông thấp theo ba cách và so sánh các độ dài;
- chứng minh rằng một bộ lọc là tốt nhất từ các dấu luân phiên của sai số;
- tính bộ lọc tốt nhất chống nhiễu từ các hiệp phương sai hoặc từ các phổ;
- chạy một bộ lọc biết học, và chọn bước của nó.

## Kiến thức cần có

Từ Chương 1 bạn cần đáp ứng tần số, trễ nhóm, tính ổn định và nhiễu trắng (@def:ltis-frequency-response, @def:ltis-group-delay, @thm:ltis-stability, @def:ltis-white-noise). Từ Chương 3 bạn cần các cửa sổ và các ma trận Toeplitz (@def:fftp-window, @def:fftp-toeplitz). Mục 4.2 dùng định lý đồng nhất cho hàm chỉnh hình (@thm:cif-identity) và hiện tượng Gibbs (@thm:fejr-gibbs). Mục 4.6 mở rộng định lý dao động đều của C1 (@thm:bap-equioscillation). Mục 4.7 dùng hiệp phương sai (@def:covariance) và bổ đề Wiener (@thm:gelf-wiener), và Mục 4.8 dùng hạ gradient ngẫu nhiên (@def:sgd-method).
