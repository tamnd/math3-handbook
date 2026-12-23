---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/06-zero-free-regions/summary.md
source_hash: "5082fe6b"
translator: agent
reviewed_by: ""
---

- Một không điểm $\beta + i\gamma$ tạo ra một sóng có độ lớn tương đối $\frac{x^{\beta - 1}}{|\rho|}$. Một miền $\sigma \ge 1 - \frac{c}{\log|t|}$ không chứa không điểm dẫn tới các sai số có dạng $e^{-\sqrt{c \log x}}$.
- Một cận trên của $\operatorname{Re} f$ trên một đường tròn chặn $f$ và $f'$ ở bên trong (@lem:anzr-borel-caratheodory). Vì thế một cận của $f$ cho $\frac{f'}{f}$ dưới dạng một tổng theo các không điểm gần với một sai số nhỏ (@lem:anzr-local).
- Hàm $\zeta(s)$ không có không điểm với $\sigma \ge 1 - \frac{c}{\log(|t| + 2)}$ (@thm:anzr-zeta). Trong nửa của miền này ở gần đường thẳng $\sigma = 1$, $\frac{\zeta'}{\zeta}$ và $\frac1\zeta$ là $O(\log|t|)$ với $|t| \ge 2$ (@prop:anzr-bounds).
- Các hàm L modulo $q$ gộp lại có nhiều nhất một không điểm với $\sigma \ge 1 - \frac{c}{\mathcal{L}}$. Không điểm đó là thực và đơn, và đặc trưng của nó là thực (@thm:anzr-characters). Nó được gọi là một [[exceptional-zero|không điểm ngoại lệ]].
- Trong hai không điểm thực của hai đặc trưng thực nguyên thủy khác nhau, nhiều nhất một không điểm ở gần $1$ (@thm:anzr-landau). Vì thế, khi xét mọi môđun không vượt quá $Q$, có nhiều nhất một đặc trưng nguyên thủy xấu (@thm:anzr-page).
- Một không điểm ngoại lệ có $\beta_1 \le 1 - \frac{c_1}{\sqrt q \log^3 q}$ với một hằng số hữu hiệu (@prop:anzr-effective).
- Một cận $|\zeta| \le e^\varphi$ với $\sigma \ge 1 - \theta$ cho một miền có độ rộng $\frac{c \theta}{\varphi}$ (@thm:anzr-general-region).
- Với một cận của $\zeta'$, hữu hạn giá trị của $\zeta$ đủ để đếm các không điểm trong một hình chữ nhật (@alg:anzr-certificate). Bằng cách tương tự, ta chứng minh được $L(\sigma, \chi_D) > 0$ trên $[\frac12, 1]$ (@alg:anzr-real-zeros).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\rho = \beta + i\gamma$ | một không điểm của $\zeta(s)$ hoặc của $L(s, \chi)$ | 6.1 |
| $s_0$ | tâm của đĩa trong công thức địa phương | 6.2 |
| $R$ | bán kính của đĩa này | 6.2 |
| $M$ | cận của $\log\lvert f(s)/f(s_0) \rvert$ trong công thức địa phương | 6.2 |
| $\delta$ | $\sigma - 1$, khoảng cách tới đường thẳng $\sigma = 1$ | 6.3 |
| $\mathcal{L}$ | $\log(q (\lvert t \rvert + 2))$ | 6.5 |
| $C_1$ | hằng số của công thức địa phương cho các hàm L | 6.5 |
| $c$ | hằng số của miền không chứa không điểm | 6.5 |
| $\beta_1$ | không điểm ngoại lệ | 6.5 |
| $\theta(t)$ | độ rộng của dải mà trên đó ta có một cận của $\zeta$ | 6.8 |
| $\varphi(t)$ | lôgarit của cận này | 6.8 |
| $S(x)$ | tổng của $\chi(n)$ theo $n \le x$ | 6.9 |
