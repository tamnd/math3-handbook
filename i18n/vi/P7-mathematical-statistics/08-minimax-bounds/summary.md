---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/08-minimax-bounds/summary.md
source_hash: "06d5b154"
translator: agent
reviewed_by: ""
---

- Một ước lượng hạch với $h = n^{-1/(2\beta + 1)}$ có sai số bình phương không vượt quá cấp $n^{-2\beta/(2\beta + 1)}$ trên một lớp Hölder (@thm:mnlb-kernel-upper). Các đa thức địa phương đạt tốc độ này cho hồi quy, kể cả tại hai đầu mút (@thm:mnlb-local-polynomial).
- Một ước lượng có sai số nhỏ cho một kiểm định (@lem:mnlb-reduction). Hai tham số cách nhau $2s$ cho cận $\frac{s^2}{2} (1 - d_{TV})$ của rủi ro lớn nhất (@thm:mnlb-le-cam). Vậy không thể cải thiện tốc độ tại một điểm (@thm:mnlb-point-lower).
- Với nhiều giả thuyết, ta cần cận Fano (@lem:mnlb-fano) và nhiều từ có khoảng cách lớn (@lem:mnlb-varshamov-gilbert). Từ đó ta được tốc độ cho sai số tích phân (@thm:mnlb-l2-lower).
- Bổ đề Assouad (@thm:mnlb-assouad) biến một hình lập phương gồm $2^m$ phân phối thành $m$ kiểm định.
- Trên một ellipsoid, phép chiếu đạt tốc độ minimax (@thm:mnlb-projection). Quy tắc tuyến tính tốt nhất có các trọng số $(1 - \mu a_j)_+$ (@prop:mnlb-linear-minimax), và trong giới hạn không quy tắc nào khác tốt hơn (@thm:mnlb-pinsker, phát biểu mà không chứng minh).
- Các ngưỡng mềm ở mức $\sqrt{2 \ln d}$ có rủi ro không vượt quá $2 \ln d + 1$ lần rủi ro của một oracle, nếu cộng thêm cho oracle một đơn vị rủi ro (@thm:mnlb-oracle). Vậy một quy tắc duy nhất gần như đạt tốc độ của mọi ellipsoid (@cor:mnlb-adaptive).
- Các câu trả lời riêng tư làm mất thông tin (@lem:mnlb-privacy-contraction). Với một tỉ lệ, sai số lớn nhất có cấp $\frac{1}{n(e^\varepsilon - 1)^2}$ khi $\varepsilon \le 1$ và $n(e^\varepsilon - 1)^2 \ge \frac{16}{9}$ (@prop:mnlb-private-mean).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Sigma(\beta, L)$ | lớp Hölder | @sec:mnlb-kernel |
| $\mathcal{P}(\beta, L)$ | các mật độ trong lớp Hölder | @sec:mnlb-kernel |
| $l$ | số nguyên lớn nhất nhỏ hơn $\beta$ (không bằng $\beta$) | @sec:mnlb-kernel |
| $w_i$ | các trọng số của một đa thức địa phương | @sec:mnlb-regression |
| $d_H(w, w')$ | khoảng cách Hamming của hai từ | @sec:mnlb-fano |
| $\Theta(\beta, Q)$ | ellipsoid Sobolev | @sec:mnlb-series |
| $\varepsilon$ | mức nhiễu | @sec:mnlb-series |
| $P_\beta$ | hằng số Pinsker | @sec:mnlb-series |
| $s_\lambda$ | ngưỡng mềm | @sec:mnlb-adaptation |
| $\varepsilon$ | mức riêng tư | @sec:mnlb-privacy |
| $\mathrm{CV}(h)$ | tiêu chuẩn của kiểm định chéo | @sec:mnlb-computing |
