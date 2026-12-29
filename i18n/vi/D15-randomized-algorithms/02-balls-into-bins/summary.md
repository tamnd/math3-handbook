---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/02-balls-into-bins/summary.md
source_hash: "22288d0d"
translator: agent
reviewed_by: ""
---

- Trong mô hình bỏ bi vào hộp, $m$ viên bi đi vào $n$ hộp, mỗi viên vào một hộp được chọn đều và độc lập. Mỗi tải có phân phối $\operatorname{Bin}(m, \frac{1}{n})$, và các tải phụ thuộc nhau (@def:bins-model).
- Với một tổng $X$ của các đồng xu độc lập có trung bình $\mu \le \mu_H$, $\mathbb{P}(X \ge (1 + \delta)\mu_H) \le (e^\delta/(1 + \delta)^{1+\delta})^{\mu_H}$ (@thm:bins-chernoff). Các dạng đơn giản: $e^{-\delta^2\mu/3}$ với $0 < \delta \le 1$, $2^{-R}$ với $R \ge 6\mu$, và $e^{-\delta^2\mu/2}$ cho đuôi dưới (@cor:bins-chernoff-forms).
- Trung vị của $2k + 1$ ước lượng độc lập, mỗi ước lượng tốt với xác suất ít nhất là $\frac{3}{4}$, xấu với xác suất nhiều nhất là $e^{-(2k+1)/8}$ (@prop:bins-median-trick).
- Với $n$ viên bi trong $n \ge 3$ hộp, tải lớn nhất nhỏ hơn $3\ln n/\ln\ln n$ với xác suất ít nhất là $1 - \frac{1}{n}$ (@prop:bins-max-load-upper).
- Mô hình Poisson gồm các tải $\operatorname{Poisson}(m/n)$ độc lập, khi biết tổng $k$ của nó, là mô hình với $k$ viên bi (@prop:bins-poisson-conditional). Một kỳ vọng trong mô hình thật nhiều nhất là $e\sqrt{m}$ lần kỳ vọng tương ứng trong mô hình Poisson, và nhiều nhất là $2$ lần khi kỳ vọng đơn điệu theo số viên bi (@thm:bins-poisson).
- Vậy tải lớn nhất ít nhất là $\ln n/\ln\ln n$ với xác suất ít nhất là $1 - \frac{1}{n}$, với mọi $n \ge 443$ (@cor:bins-max-load-lower).
- Số hộp rỗng có trung bình $n(1 - \frac{1}{n})^m$ và cách trung bình đó không quá $c\sqrt{m}$ với xác suất ít nhất là $1 - 2e^{-2c^2}$ (@prop:bins-empty). Mọi hộp đều có bi sau $n\ln n + cn$ viên bi với xác suất ít nhất là $1 - e^{-c}$ (@prop:bins-coupon-tail).
- Với hai lựa chọn và một quy tắc phá hòa bất kỳ, tải lớn nhất của $n$ viên bi trong $n$ hộp nhiều nhất là $\lceil \log_2\log_2 n \rceil + 7$ với xác suất ít nhất là $1 - 700\ln^4 n/n^2$ (@thm:bins-two-choices). Chứng minh là một phép quy nạp theo tầng, dùng sự trội của @lem:bins-domination ở mỗi tầng.
- Với $d$ lựa chọn đều, tải lớn nhất là $\ln\ln n/\ln d + O(1)$; với Always-Go-Left, nó là $\ln\ln n/(d\ln\varphi_d) + O(1)$; và với một lựa chọn, nó là $(1 + o(1))\ln n/\ln\ln n$, tất cả với xác suất cao (@sec:bins-known).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X_j$ | tải của hộp $j$ | @sec:bins-opening |
| $\varphi(\delta)$ | số mũ $(1 + \delta)\ln(1 + \delta) - \delta$ của cận Chernoff | @sec:bins-chernoff |
| $\mu_H$ | một cận trên của trung bình $\mu$, với $\mu_H > 0$ | @sec:bins-chernoff |
| $X^{(k)}$ | vectơ các tải của $k$ viên bi trong $n$ hộp | @sec:bins-poisson |
| $Y^{(m)}$ | $n$ tải độc lập có phân phối $\operatorname{Poisson}(m/n)$ | @sec:bins-poisson |
| $Z$ | số hộp rỗng | @sec:bins-empty |
| $T$ | số viên bi cho đến khi không còn hộp nào rỗng | @sec:bins-empty |
| $h(t)$ | độ cao của viên bi $t$, tức là tải của hộp chứa nó ngay sau khi nó được đặt | @sec:bins-two-choices |
| $\nu_i(t)$ | số hộp có tải ít nhất là $i$ sau $t$ viên bi | @sec:bins-two-choices |
| $\eta_i(t)$ | số viên bi có độ cao ít nhất là $i$ trong $t$ viên bi đầu tiên | @sec:bins-two-choices |
| $\beta_i$ | cận của tầng $i$ cho $\nu_i$ | @sec:bins-two-choices |
| $p_i$ | cận $(\beta_i/n)^2$ của xác suất để một viên bi vượt lên trên tầng $i$ | @sec:bins-two-choices |
| $\varphi_d$ | nghiệm trong $(1, 2)$ của $x^d = 1 + x + \dots + x^{d-1}$ | @sec:bins-known |
