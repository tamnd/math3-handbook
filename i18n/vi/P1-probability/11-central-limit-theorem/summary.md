---
title: Tóm tắt
source: content/P1-probability/11-central-limit-theorem/summary.md
source_hash: "c1f00cd3"
translator: agent
reviewed_by: ""
---

- Với các biến i.i.d. có kỳ vọng $\mu$ và phương sai $\sigma^2 \in (0, \infty)$, tổng chuẩn hóa $Z_n = \frac{S_n - n\mu}{\sigma\sqrt n}$ có kỳ vọng 0 và phương sai 1 (@def:standardized-sum).
- Định lý giới hạn trung tâm: $Z_n$ hội tụ theo phân phối đến một biến chuẩn tắc, nên $\mathbb{P}(Z_n \le x) \to \Phi(x)$ với mọi $x$, đều theo $x$ (@thm:clt). Chỉ $\mu$ và $\sigma$ của phân phối của một số hạng là có ảnh hưởng.
- Hội tụ theo phân phối chỉ đòi hỏi $F_n(x) \to F(x)$ tại những nơi $F$ liên tục. Với giới hạn liên tục, nó là đều (@prop:clt-polya), và các phép biến đổi affine $a_n Z_n + b_n$ với $a_n \to a > 0$ và $b_n \to b$ giữ nguyên nó (@prop:clt-affine).
- Định lý de Moivre và Laplace: với phân phối nhị thức, $\mathbb{P}(S_n = k) \approx \frac{1}{\sqrt{npq}} \varphi(x_k)$ đều theo $|x_k| \le A$. Chứng minh là công thức Stirling, và các số hạng bậc nhất của khai triển triệt tiêu (@thm:de-moivre-laplace). Một bảng Galton minh họa điều này (@alg:galton-board).
- Nếu $M_{Z_n}(t) \to M_Z(t)$ gần 0, thì $Z_n \xrightarrow{d} Z$ (@thm:mgf-continuity). Với $M_Y(s) = 1 + \frac{s^2}{2} + o(s^2)$ và $(1 + \frac{c_n}{n})^n \to e^c$, điều này chứng minh định lý cho các phân phối có hàm sinh mômen (@thm:clt-mgf, @lem:clt-exp-limit). Chứng minh tổng quát dùng hàm đặc trưng.
- Điều kiện Lindeberg mở rộng định lý cho các số hạng độc lập có phân phối khác nhau, khi không có số hạng nào chiếm một phần lớn của phương sai. Với phương sai vô hạn, như với phân phối Cauchy, định lý không đúng.
- Trong thực hành: $\mathbb{P}(a \le S \le b)$ của một biến nguyên được xấp xỉ tốt nhất với hiệu chỉnh liên tục, tại $a - \frac12$ và $b + \frac12$ (@prop:normal-approximation-binomial). Khoảng $\overline{X}_n \pm 1.96 \frac{s_n}{\sqrt n}$ là một khoảng tin cậy với mức tiệm cận $0.95$ (@def:confidence-interval).
- Cận Berry-Esseen: $\sup_x |\mathbb{P}(Z_n \le x) - \Phi(x)| \le \frac{0.4748 \rho}{\sigma^3\sqrt n}$, với $\rho = \mathbb{E}|X_1 - \mu|^3$ (@prop:berry-esseen). Tốc độ $\frac{1}{\sqrt n}$ là sắc với các phân phối trên một lưới. Các phân phối lệch cần $n$ lớn, nhất là ở các đuôi.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Z_n$ | tổng chuẩn hóa $\frac{S_n - n\mu}{\sigma\sqrt n}$ của $n$ biến đầu tiên | @sec:clt-statement |
