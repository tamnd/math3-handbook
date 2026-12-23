---
title: "Môđun và phạm vi"
source: content/T3-analytic-number-theory/08-siegel-walfisz/01-ansg-opening.md
source_hash: "8310192e"
translator: agent
reviewed_by: ""
---

## Một môđun với một giá trị L nhỏ

Đặc trưng $\chi_{-163}$ là đặc trưng nguy hiểm trong Chương 6, vì $L(1, \chi_{-163})$ nhỏ. Ta xem cả $162$ lớp modulo $163$. Bảng sau cho giá trị nhỏ nhất và giá trị lớn nhất của $\psi(x; 163, a)$ trên các lớp, và khoảng cách lớn nhất tới phần chia $\frac{x}{162}$.

| $x$ | phần chia | nhỏ nhất | lớn nhất | khoảng cách lớn nhất |
|---|---|---|---|---|
| $10^3$ | $6.17$ | $0$ | $14.30$ | $8.13$ |
| $10^4$ | $61.73$ | $32.43$ | $96.83$ | $35.10$ |
| $10^5$ | $617.28$ | $525.19$ | $739.16$ | $121.87$ |
| $10^6$ | $6172.84$ | $5768.02$ | $6498.82$ | $404.82$ |

Tại $x = 1000$, có $28$ lớp chưa chứa lũy thừa nguyên tố nào. Tại $x = 10^6$, mọi lớp đều lệch không quá $7$ phần trăm so với phần chia. Khoảng cách lớn nhất tăng gần như $\sqrt x$, còn phần chia tăng như $x$.

@thm:anpr-prime-number chứng minh $\psi(x; q, a) \sim \frac{x}{\varphi(q)}$ với mỗi $q$ cố định. Định lý này không cho biết từ $x$ nào trở đi các lớp gần như bằng nhau. Một số $x$ như vậy phụ thuộc vào $q$, và câu hỏi của chương này là nó phụ thuộc như thế nào.

## Bốn phạm vi

Có $\varphi(q)$ lớp. Nếu $\varphi(q) > \pi(x) + 2 \sqrt x$, thì một số lớp không có lũy thừa nguyên tố nào tới $x$. Vậy để các phần bằng nhau, ta cần ít nhất là $q < x$, và các định lý dừng lại sớm hơn nhiều.

@fig:ansg-ranges so sánh bốn giới hạn.

- *Một môđun cố định.* Đây là Chương 5.
- *Một lũy thừa của lôgarit.* Với $q \le (\log x)^A$ và một $A$ cố định, định lý Siegel và Walfisz cho các phần bằng nhau với mọi lớp và mọi môđun.
- *Tới $e^{c \sqrt{\log x}}$.* Ở đây chứng minh dùng được cho mọi môđun, có thể trừ các bội của một số duy nhất.
- *Gần tới $\sqrt x$.* Giả thuyết Riemann tổng quát cho sai số $O(\sqrt x \log^2 x)$ với mọi $q \le x$ (@cor:anxf-grh-progressions). Phần chia $\frac{x}{\varphi(q)}$ lớn hơn sai số này với $q$ tới khoảng $\frac{\sqrt x}{\log^2 x}$.

::: figure fig:ansg-ranges {fig=t3-ansg-ranges width=0.9}
Môđun $q$ có thể lớn đến mức nào, với thang lôgarit cho $\log x$ và $\log q$: đường $q = x$ (nét liền), $q = \sqrt x$ (nét đứt), $q = e^{\sqrt{\log x}}$ (nét gạch chấm) và $q = \log^2 x$ (chấm chấm).
:::

Với $x = 10^{10}$, bốn hàm của @fig:ansg-ranges là $10^{10}$, $10^5$, $121$ và $530$. Vậy ở đây $\log^2 x$ lớn hơn $e^{\sqrt{\log x}}$. Với $x$ lớn thì thứ tự này đảo lại, nhưng phải tới $x \approx 10^{32}$.

## Khó khăn nằm ở đâu

Theo công thức tường minh của Chương 7, mỗi không điểm của một hàm L modulo $q$ thêm một sóng vào $\psi(x; q, a)$. Miền cổ điển không chứa không điểm kiểm soát mọi không điểm trừ một. Một không điểm thực $\beta_1$ của một đặc trưng thực sẽ thêm một số hạng có độ lớn $\frac{x^{\beta_1}}{\varphi(q)}$, gần bằng chính phần chia. Vậy ta cần một cận trên của $\beta_1$.

Mục 5.4 cho $L(1, \chi) \ge \frac{c}{\sqrt q \log q}$, và trong Chương 6 điều này dẫn tới $\beta_1 \le 1 - \frac{c_1}{\sqrt q \log^3 q}$. Số hạng $x^{\beta_1 - 1}$ chỉ nhỏ khi $(1 - \beta_1) \log x$ lớn, và với cận này $\sqrt q \log^3 q$ phải nhỏ hơn $\log x$ rất nhiều. Vậy $q$ có thể đi tới một lũy thừa $(\log x)^A$ với $A < 2$, và không xa hơn. Với $A$ lớn hơn, ta cần một cận của $L(1, \chi)$ tốt hơn mọi lũy thừa $q^{-\varepsilon}$. Đây là định lý Siegel.

::: check chk:ansg-opening
1. Cho $x = 10^{100}$. Tính $\log^2 x$ và $e^{\sqrt{\log x}}$.
2. Vì sao $\psi(x; q, a) \sim \frac{x}{\varphi(q)}$ không thể đúng với $q = x$?
:::
