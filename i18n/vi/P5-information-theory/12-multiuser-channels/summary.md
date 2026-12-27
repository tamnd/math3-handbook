---
title: "Tóm tắt"
source: content/P5-information-theory/12-multiuser-channels/summary.md
source_hash: "d22f0164"
translator: agent
reviewed_by: ""
---

- Với hai bên gửi hoặc hai bên nhận, câu trả lời là một miền các cặp tốc độ, không phải một con số. Sai số là trung bình trên mọi cặp thông điệp.
- *Hai bên gửi.* Mỗi cặp phân phối đầu vào độc lập cho một ngũ giác với các cận $I(X_1; Y \mid X_2)$, $I(X_2; Y \mid X_1)$ và $I(X_1, X_2; Y)$. Miền dung lượng là bao lồi của tất cả các ngũ giác (@thm:mbch-mac-coding, @thm:mbch-mac-converse).
- Một cặp thông điệp sai có $m_1$ sai, có $m_2$ sai, hoặc cả hai đều sai. Mỗi loại cho một cạnh của một ngũ giác.
- *Hai bên gửi với nhiễu chuẩn.* Một ngũ giác là toàn bộ miền, với $C(\frac{P_1}N)$, $C(\frac{P_2}N)$ và $C(\frac{P_1 + P_2}N)$ (@thm:mbch-gaussian-mac). Bên nhận đạt tới một đỉnh bằng cách giải mã lần lượt.
- *Hai bên nhận.* Miền chỉ phụ thuộc vào hai kênh biên của kênh (@prop:mbch-marginals).
- *Kênh suy giảm.* Miền là bao đóng của tập các cặp với $r_1 \le I(X; Y \mid U)$ và $r_2 \le I(U; Z)$ (@thm:mbch-degraded-coding, @thm:mbch-degraded-converse). Các mã chồng chất đạt tới miền này: một đám mây cho $m_2$, một từ trong đám mây cho $m_1$.
- *Bổ đề bà Gerber.* Entropy của một bit sau khi có nhiễu là một hàm lồi của entropy trước khi có nhiễu (@lem:mbch-gerber). Bổ đề này cho miền chính xác đối với hai kênh nhị phân đối xứng (@thm:mbch-bsc-broadcast).
- Với hai bên nhận có nhiễu chuẩn, khi chia công suất, ta được các cặp của @prop:mbch-gaussian-broadcast. Phần đảo chỉ được phát biểu.
- Phản hồi có thể mở rộng miền của hai bên gửi (@ex:mbch-feedback).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W(y \mid x_1, x_2)$ | một kênh có hai bên gửi | @sec:mbch-mac |
| $R_1$, $R_2$ | các tốc độ của hai thông điệp | @sec:mbch-mac |
| $\mathcal{P}(a, b, c)$ | ngũ giác $0 \le r_1 \le a$, $0 \le r_2 \le b$, $r_1 + r_2 \le c$ | @sec:mbch-mac |
| $\mathcal{R}$ | bao lồi của tất cả các ngũ giác của một kênh | @sec:mbch-mac |
| $C(t)$ | $\frac12 \log(1 + t)$ | @sec:mbch-gaussian-mac |
| $W(y, z \mid x)$ | một kênh quảng bá | @sec:mbch-broadcast |
| $V(z \mid y)$ | kênh tạo ra đầu ra yếu từ đầu ra mạnh | @sec:mbch-broadcast |
| $\mathcal{D}$ | các cặp mà các mã chồng chất cho đối với một kênh suy giảm | @sec:mbch-superposition |
| $f_q(v)$ | entropy sau nhiễu $q$ của một bit có entropy $v$ | @sec:mbch-degraded-converse |
