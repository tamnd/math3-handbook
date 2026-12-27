---
title: "Tóm tắt"
source: content/P5-information-theory/10-gaussian-channel/summary.md
source_hash: "58d54780"
translator: agent
reviewed_by: ""
---

- Entropy vi phân là $h(X) = -\int f \log f$. Entropy vi phân có thể âm, và $h(aX + b) = h(X) + \log |a|$. Một giá trị được làm tròn đến các ô có độ rộng $\Delta$ có entropy $h(X) - \log \Delta$, với một sai số dần tới 0 (@thm:gchn-quantization).
- Trong mọi phân phối có $\mathbb{E} X^2 \le \sigma^2$, phân phối chuẩn $\mathcal{N}(0, \sigma^2)$ có entropy lớn nhất, $\frac12 \log(2 \pi e \sigma^2)$ (@thm:gchn-gaussian-maximum).
- *Công thức dung lượng.* Với công suất nhiễu $N$ và ràng buộc công suất $P$, một lần dùng kênh mang không quá $C = \frac12 \log(1 + \frac PN)$ bit, và chỉ đầu vào chuẩn đạt được số này (@thm:gchn-capacity-formula).
- *Định lý mã hóa.* Mỗi tốc độ nhỏ hơn $C$ đều đạt được (@thm:gchn-coding). Chứng minh dùng hữu hạn mức, lấy từ các tổng của các dấu cân đối, và một mã ngẫu nhiên.
- *Phần đảo mạnh.* Nếu mỗi từ thỏa mãn ràng buộc công suất thì với tốc độ lớn hơn $C$, sai số dần tới 1 (@thm:gchn-strong-converse). Nếu chỉ công suất trung bình trên các thông điệp bị giới hạn thì không có tốc độ nào lớn hơn $C$ đạt được, nhưng sai số trung bình có thể vẫn nhỏ hơn 1.
- @lem:gchn-product-bound chặn kích thước của một mã bằng các độ phân kỳ so với một phân phối tích bất kỳ.
- *Phép rót nước.* Các phần công suất tốt nhất khi chia một công suất cho các kênh độc lập là $\max(\nu - N_j, 0)$, với một mực chung $\nu$ (@thm:gchn-water-filling).
- Một dải tần có độ rộng $W$ cho $2W$ mẫu trong một giây và mang $W \log(1 + \frac P{N_0 W})$ bit. Mỗi bit cần năng lượng lớn hơn $N_0 \ln 2$ (@cor:gchn-band).
- Với các biến độc lập có mật độ thuần, $h(X + Y) \ge \max(h(X), h(Y))$ (@prop:gchn-sum). Bất đẳng thức công suất entropy, chỉ được phát biểu trong chương này, mạnh hơn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h(X)$ | entropy vi phân của $X$, tính bằng bit | @sec:gchn-entropy |
| $X^\Delta$ | ô có độ rộng $\Delta$ chứa $X$ | @sec:gchn-entropy |
| $D(f \,\Vert\, g)$ | độ phân kỳ của hai mật độ | @sec:gchn-maximum |
| $\varphi_N$ | mật độ của $\mathcal{N}(0, N)$ | @sec:gchn-channel |
| $P$, $N$ | công suất của tín hiệu và của nhiễu | @sec:gchn-channel |
| $C$ | dung lượng của kênh Gauss, tính bằng bit cho mỗi lần dùng | @sec:gchn-channel |
| $V$ | số trong phần đảo mạnh; $nV$ chặn phương sai của cả tổng | @sec:gchn-converse |
| $\nu$ | mực nước | @sec:gchn-parallel |
| $W$ | độ rộng của một dải tần, tính bằng Hz | @sec:gchn-parallel |
| $N_0$ | công suất của nhiễu trong một dải tần 1 Hz | @sec:gchn-parallel |
| $C_W$ | số bit lớn nhất trong một giây đối với dải tần $W$ | @sec:gchn-parallel |
| $E_b$ | năng lượng cho một bit | @sec:gchn-parallel |
