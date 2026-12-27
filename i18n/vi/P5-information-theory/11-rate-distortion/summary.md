---
title: "Tóm tắt"
source: content/P5-information-theory/11-rate-distortion/summary.md
source_hash: "254de022"
translator: agent
reviewed_by: ""
---

- Hàm độ méo $d$ cho biết một câu trả lời sai gây thiệt hại bao nhiêu. Số $R(D)$ là thông tin $I(p, W)$ nhỏ nhất trên mọi kênh thử có độ méo trung bình không vượt quá $D$. Hàm $R$ là hàm lồi, liên tục và không tăng (@thm:ratd-function).
- *Hai công thức.* Một đồng xu có xác suất $p \le \frac12$ có $R(D) = h(p) - h(D)$ với $D \le p$ (@thm:ratd-binary). Một chữ cái có phân phối đều trên $m \ge 2$ giá trị có $R(D) = \log m - h(D) - D \log (m - 1)$ với $D \le 1 - \frac1m$ (@prop:ratd-uniform).
- *Phần đảo.* Không có mã nào, với bất kỳ độ dài nào, có độ méo trung bình không vượt quá $D$ mà tốc độ lại nhỏ hơn $R(D)$ (@thm:ratd-converse).
- *Định lý tốc độ theo độ méo.* Mỗi tốc độ lớn hơn $R(D)$ đều đủ cho các từ dài (@thm:ratd-coding). Mã là một bảng ngẫu nhiên gồm các câu trả lời, và gần như luôn có một hàng của bảng khớp.
- *Nguồn chuẩn.* Đối với sai số bình phương, $R(D) = \frac12 \log \frac{\sigma^2}D$ với $D \le \sigma^2$. Thêm một bit thì sai số được chia cho 4 (@thm:ratd-gaussian).
- Với mỗi bảng độ méo hữu hạn, một phép lặp tìm được $R(D)$, lần lượt từng độ dốc một, và cho một cận trên và một cận dưới trong mỗi bước (@thm:ratd-blahut, @thm:ratd-kkt).
- Với một nguồn chuẩn, một lưới mịn với một mã lý tưởng hao khoảng 0.2546 bit cho mỗi số so với $R(D)$ (@prop:ratd-quarter-bit). Các bước của Lloyd không bao giờ làm tăng sai số, nhưng có thể dừng quá sớm (@prop:ratd-lloyd).
- *Sự tách rời.* Một nguồn có thể đi qua một kênh với độ méo trung bình gần $D$ nếu $R(D) < C$, và không thể nếu $R(D) > C$ (@thm:ratd-separation).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d(x, \hat x)$ | độ méo của câu trả lời $\hat x$ cho chữ cái $x$ | @sec:ratd-function |
| $R(D)$ | hàm tốc độ theo độ méo | @sec:ratd-function |
| $D_{\min}$, $D_{\max}$ | độ méo nhỏ nhất có thể có, và độ méo của câu trả lời không đổi tốt nhất | @sec:ratd-function |
| $d(p, W)$ | độ méo trung bình của kênh thử $W$ | @sec:ratd-function |
| $T^n$ | tập các cặp từ điển hình theo độ méo | @sec:ratd-coding |
| $A(s)$ | giá trị nhỏ nhất của $I(p, W) + s \, d(p, W)$ | @sec:ratd-computing |
| $Z_r(x)$, $F(r)$ | tổng và hàm ứng với một phân phối $r$ của câu trả lời | @sec:ratd-computing |
| $W^r$ | kênh thử ứng với $r$ | @sec:ratd-computing |
| $c_r(\hat x)$ | thừa số của câu trả lời $\hat x$ trong một bước | @sec:ratd-computing |
| $H_\Delta$, $D_\Delta$ | entropy và sai số bình phương của một lưới có độ rộng $\Delta$ | @sec:ratd-quantizers |
| $D^*$ | độ méo nhỏ nhất mà một kênh cho phép | @sec:ratd-separation |
