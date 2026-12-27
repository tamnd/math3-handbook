---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/summary.md
source_hash: "99933029"
translator: agent
reviewed_by: ""
---

- Một chuỗi là chuỗi siêu bội nếu tỉ số của hai số hạng liên tiếp là một hàm hữu tỉ của $n$. Tỉ số $\frac{(n + a)(n + b)}{(n + c)(n + 1)} z$ ứng với $F(a, b; c; z)$ (@def:hygf-gauss). Lôgarit, arcsin, mọi lũy thừa và tích phân eliptic $K$ là các trường hợp riêng.
- Với $\operatorname{Re} c > \operatorname{Re} b > 0$, hàm này là tích phân Euler (@thm:hygf-euler-integral). Với mọi $a$, $b$ và mọi $c \notin \{0, -1, -2, \dots\}$, hàm có một thác triển lên $\mathbb{C} \setminus [1, \infty)$, và thác triển này cũng chỉnh hình theo các tham số (@thm:hygf-continuation). Vậy một đồng nhất thức đúng với một tập mở các tham số thì đúng với mọi tham số.
- Nếu $\operatorname{Re}(c - a - b) > 0$ thì $F(a, b; c; 1) = \frac{\Gamma(c) \Gamma(c - a - b)}{\Gamma(c - a) \Gamma(c - b)}$ (@thm:hygf-gauss). Với $a = -n$, đây là tổng Vandermonde $\frac{(c - b)_n}{(c)_n}$ (@cor:hygf-vandermonde).
- Các phép biến đổi Pfaff và Euler là $F(a, b; c; z) = (1 - z)^{-a} F(a, c - b; c; \frac{z}{z - 1}) = (1 - z)^{c-a-b} F(c - a, c - b; c; z)$ (@thm:hygf-pfaff-euler).
- Hàm $F$ thỏa mãn phương trình $z(1 - z) w'' + (c - (a + b + 1) z) w' - ab w = 0$, và $z^{1-c} F(a - c + 1, b - c + 1; 2 - c; z)$ là một nghiệm thứ hai (@prop:hygf-ode). Hai hàm bất kỳ kề với $F$ có một hệ thức tuyến tính với $F$ (@prop:hygf-contiguous).
- Nếu $c - a - b$ không phải là số nguyên thì $F$ là một tổ hợp tuyến tính của hai nghiệm có dáng điệu đơn giản tại 1 (@thm:hygf-connection-one). Nếu $a - b$ không phải là số nguyên thì có một công thức cùng loại tại $\infty$ (@thm:hygf-connection-infinity). Với $c = a + b$, một lôgarit xuất hiện (@prop:hygf-logarithm), và $K(k) = \ln \frac{4}{k'} + o(1)$ khi $k \to 1^-$.
- Một phép biến đổi bậc hai nối $\frac{4z}{(1 + z)^2}$ và $z^2$ với $c = 2b$ (@thm:hygf-quadratic). Đối với $K$, đây là phép biến đổi Landen, và phép biến đổi này cho $K(k) = \frac{\pi}{2 M(1, k')}$ (@cor:hygf-landen). Với các hàm theta, $K(k) = \frac\pi2 \vartheta_3(q)^2$ khi $k = \vartheta_2(q)^2/\vartheta_3(q)^2$ (@prop:hygf-theta).
- Các hàm hợp lưu $M$ và $U$ (@def:hygf-confluent) thỏa mãn phương trình $z w'' + (c - z) w' - a w = 0$, và $M(a, c, z) = e^z M(c - a, c, -z)$ (@prop:hygf-kummer). Bổ đề Watson cũng đúng với một số mũ phức (@lem:hygf-watson). Bổ đề này cho $U \sim z^{-a} \sum \frac{(a)_n (a - c + 1)_n}{n!} (-z)^{-n}$ với $\operatorname{Re} a > 0$ và $|\arg z| \le \frac{3\pi}2 - \delta$, và cho $M \sim \frac{\Gamma(c)}{\Gamma(a)} e^z z^{a-c}(1 + \cdots)$ trong nửa mặt phẳng phải (@thm:hygf-confluent-asymptotic).
- Hàm $\frac{\Gamma(a) \Gamma(b)}{\Gamma(c)} F(a, b; c; z)$ là tích phân của $\frac{\Gamma(a + s) \Gamma(b + s) \Gamma(-s)}{\Gamma(c + s)} (-z)^s$ trên một đường tách các cực điểm, chia cho $2\pi i$ (@thm:hygf-barnes). Tích phân của một tích bốn hàm gamma có một dạng đóng (@thm:hygf-barnes-lemma).
- Chuỗi ${}_pF_q$ có $p$ tham số ở trên và $q$ tham số ở dưới (@def:hygf-general). Tổng Pfaff-Saalschütz tính một ${}_3F_2$ hữu hạn tại 1 nếu tổng các tham số dưới bằng 1 cộng với tổng các tham số trên (@thm:hygf-saalschutz).
- Để tính toán, hãy lấy đối số có giá trị tuyệt đối nhỏ nhất trong sáu đối số $z$, $1 - z$, $\frac1z$, $\frac{z}{z - 1}$, $\frac{1}{1 - z}$, $1 - \frac1z$ (@alg:hygf-choice). Ở gần $e^{\pm i\pi/3}$, không đối số nào có giá trị tuyệt đối nhỏ. Nếu một hiệu của các tham số gần như là số nguyên thì các chữ số bị mất (@pit:hygf-near-integer).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K(k)$ | tích phân eliptic đầy đủ loại một với môđun $k$ | @sec:hygf-opening |
| $T_0$ | chu kỳ của các dao động nhỏ của một con lắc | @sec:hygf-opening |
| $F(a, b; c; z)$ | hàm siêu bội và thác triển của hàm này lên $\mathbb{C} \setminus [1, \infty)$ | @sec:hygf-series |
| $u_n$ | hệ số của $z^n$ trong một chuỗi siêu bội | @sec:hygf-series |
| $\theta$ | toán tử $z \frac{d}{dz}$ | @sec:hygf-ode |
| $D$ | mặt phẳng bỏ đi $(-\infty, 0]$ và $[1, \infty)$ | @sec:hygf-ode |
| $F(a + 1)$ | hàm $F$ với một tham số thay đổi, ở đây là $a + 1$ thay cho $a$ | @sec:hygf-ode |
| $G_1$, $G_2$ | hai nghiệm có dáng điệu đơn giản tại 1 | @sec:hygf-connection |
| $C_1$, $C_2$ | các hệ số của $G_1$ và $G_2$ trong $F$ | @sec:hygf-connection |
| $k'$ | số $\sqrt{1 - k^2}$ | @sec:hygf-connection |
| $M(\alpha, \beta)$ | trung bình cộng-nhân của hai số dương | @sec:hygf-quadratic |
| $\vartheta_2$, $\vartheta_3$, $\vartheta_4$ | các hàm theta của $q$ | @sec:hygf-quadratic |
| $M(a, c, z)$ | hàm hợp lưu Kummer, với ba đối số | @sec:hygf-confluent |
| $U(a, c, z)$ | hàm hợp lưu Tricomi | @sec:hygf-confluent |
| $\Phi(s)$ | tích các hàm gamma và một lũy thừa dưới dấu tích phân Barnes | @sec:hygf-barnes |
| $L$ | một đường từ $-i\infty$ đến $i\infty$ tách các cực điểm của $\Phi$ | @sec:hygf-barnes |
| ${}_pF_q$ | chuỗi siêu bội tổng quát | @sec:hygf-saalschutz |
