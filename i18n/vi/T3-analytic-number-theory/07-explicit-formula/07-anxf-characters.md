---
title: "Công thức cho một đặc trưng"
source: content/T3-analytic-number-theory/07-explicit-formula/07-anxf-characters.md
source_hash: "fb359706"
translator: agent
reviewed_by: ""
---

Với các số nguyên tố trong một cấp số cộng, ta cần các tổng $\psi(x, \chi) = \sum_{n \le x} \chi(n) \Lambda(n)$. Cách làm giống như với $\psi(x)$, chỉ thay $-\frac{\zeta'}{\zeta}(s)$ bằng $-\frac{L'}{L}(s, \chi)$. Với $\chi \neq \chi_0$, không có cực điểm tại $1$, nên không có số hạng chính $x$. Nhưng ta cần cẩn thận ở ba chi tiết, vì các hằng số không được phụ thuộc vào $q$.

- *Đặc trưng không nguyên thủy.* Khi đó nó được cảm sinh từ một đặc trưng nguyên thủy $\chi^*$, và $\psi(x, \chi)$ và $\psi(x, \chi^*)$ chỉ khác nhau ở các lũy thừa của những số nguyên tố $p$ là ước của $q$. Một số nguyên tố $p$ có nhiều nhất $\frac{\log x}{\log p}$ lũy thừa không vượt quá $x$, mỗi lũy thừa có trọng số $\log p$. Có $O(\log q)$ số nguyên tố như vậy, nên
$$ |\psi(x, \chi) - \psi(x, \chi^*)| \le \sum_{p \mid q} \log x = O(\log q \log x) . $$ {#eq:anxf-imprimitive}
- *Điểm $0$.* Một đặc trưng nguyên thủy chẵn có $L(0, \chi) = 0$. Vì thế hàm $\frac{L'}{L}(s, \chi) \frac{x^s}{s}$ có một cực điểm kép tại $0$.
- *Một không điểm gần $0$.* Nếu $\beta_1$ là một không điểm ngoại lệ (@def:anzr-exceptional), thì $1 - \beta_1$ cũng là một không điểm, và nó gần $0$. Khi đó số hạng $\frac{x^\rho}{\rho}$ lớn, và phải có một số hạng khác khử nó.

Trong mục này, các không điểm không tầm thường của $L(s, \chi)$ là các không điểm không tầm thường của $L(s, \chi^*)$, trong đó $\chi^*$ là đặc trưng nguyên thủy. Các không điểm này thỏa mãn $0 < \beta_\rho < 1$ theo @thm:anzr-characters, @thm:anpr-nonvanishing và tính đối xứng.

::: theorem thm:anxf-explicit-l (Công thức tường minh cho một đặc trưng)
Cho $q \ge 1$, cho $\chi$ là một đặc trưng modulo $q$, và cho $2 \le T \le x$. Các tổng chạy trên các không điểm không tầm thường của $L(s, \chi)$, kể cả cấp. Mọi hằng số đều là hằng số tuyệt đối.

1. Với $\chi \neq \chi_0$,
$$ \psi(x, \chi) = - \sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho} + \sum_{|\gamma_\rho| \le 1} \frac1\rho + O\Big( \frac{x \log^2(qx)}{T} \Big) . $$ {#eq:anxf-explicit-l}
2. Với $\chi \neq \chi_0$, gọi $\sum'$ là tổng theo $|\gamma_\rho| \le T$ sau khi bỏ các không điểm có đồng thời $|\gamma_\rho| \le 1$ và $\beta_\rho < \frac12$. Khi đó
$$ \psi(x, \chi) = - {\sum_{|\gamma_\rho| \le T}}' \frac{x^\rho}{\rho} + O\Big( \frac{x \log^2(qx)}{T} + \sqrt x \log q \Big) . $$ {#eq:anxf-explicit-l-short}
3. Với đặc trưng chính, $\psi(x, \chi_0) = \psi(x) + O(\log q \log x)$.
:::

::: proof
Phần 3 suy ra từ @eq:anxf-imprimitive, với hàm hằng $1$ đóng vai trò của $\chi^*$. Với phần 1, ta làm theo chứng minh của @thm:anxf-explicit, nhưng đặt cạnh trái tại $\sigma = -\frac12$. Với $T \le x$, sai số trong @eq:anxf-imprimitive là $O\big( \frac{x \log^2(qx)}{T} \big)$. Vậy ta có thể giả sử $\chi$ là đặc trưng nguyên thủy modulo $q > 1$.

*Công thức Perron.* Vì $|\chi(n) \Lambda(n)| \le \Lambda(n)$, sai số trong công thức Perron với $b = 1 + \frac{1}{\log x}$ không lớn hơn sai số trong @ex:anxf-psi-perron. Với $T \le x$, sai số này là $O\big( \frac{x \log^2 x}{T} \big)$. Bước chuyển từ $\psi_0(x, \chi)$ sang $\psi(x, \chi)$ chỉ thêm một sai số $O(\log x)$, và sai số này nhỏ hơn.

*Độ cao.* Theo @eq:anxf-unit-interval-l, có $O(\log qT)$ không điểm với $T - 1 \le |\gamma_\rho| \le T + 2$. Như trong @lem:anxf-good-heights, ta tìm được một số $T_1 \in [T, T + 1]$ cách mọi số $|\gamma_\rho|$ ít nhất là $\frac{c}{\log qT}$. Khi đó theo @eq:anxf-local-sum-l, $\frac{L'}{L}(s, \chi) = O(\log^2 qT)$ với $t = \pm T_1$ và $\sigma \ge -\frac12$ (với $\sigma \ge 2$, hàm này bị chặn). Hai cạnh ngang cho $O\big( \frac{x \log^2(qT)}{T \log x} \big)$.

*Cạnh trái.* Mọi không điểm đều cách đường thẳng $\sigma = -\frac12$ ít nhất là $\frac12$. Vậy ở đó $\frac{L'}{L} = O(\log(q(|t| + 2)))$, và tích phân là $O\big( x^{-1/2} \log(qT) \log T \big)$.

*Các thặng dư.* Một không điểm $\rho$ cho $-\frac{x^\rho}{\rho}$. Ở bước từ $T_1$ về $T$, ta bỏ $O(\log qT)$ số hạng có độ lớn không vượt quá $\frac xT$. Bây giờ ta cho $s \to 0$ trong @eq:anxf-local-sum-l:
$$ \frac{L'}{L}(s, \chi) = \frac{1 - a}{s} + b_0 + O_\chi(|s|) , \qquad b_0 = - \sum_{|\gamma_\rho| \le 1} \frac1\rho + O(\log q) . $$ {#eq:anxf-b-zero}
Vì $\frac{x^s}{s} = \frac1s + \log x + \dots$, thặng dư của $-\frac{L'}{L}(s, \chi) \frac{x^s}{s}$ tại $0$ là $-b_0 - (1 - a) \log x$. Thặng dư này cho tổng thứ hai trong phần 1. Phần còn lại là $O(\log qx)$, và do đó là $O\big( \frac{x \log^2(qx)}{T} \big)$.

*Phần 2.* Trước hết, ta lấy một không điểm với $|\gamma_\rho| \le 1$ và $\beta_\rho < \frac12$. Ta gộp hai số hạng của nó lại:
$$ \Big| \frac{x^\rho - 1}{\rho} \Big| = \Big| \int_1^x u^{\rho - 1} \, du \Big| \le \int_1^x \frac{du}{\sqrt u} \le 2 \sqrt x . $$
Có $O(\log q)$ không điểm như vậy. Với các không điểm khác có $|\gamma_\rho| \le 1$, ta có $\frac{1}{|\rho|} \le 2$, nên tổng của các số $\frac1\rho$ này cũng là $O(\log q)$.
:::

Vậy với không điểm $\rho = 1 - \beta_1$ gần $0$, hai số hạng lớn $-\frac{x^\rho}{\rho}$ và $\frac1\rho$ khử nhau, chỉ còn lại một lượng không vượt quá $2 \sqrt x$. Nhưng chính không điểm ngoại lệ $\beta_1$ vẫn còn trong tổng. Số hạng $-\frac{x^{\beta_1}}{\beta_1}$ của nó có độ lớn gần bằng $x$. Chương 8 phải chấp nhận số hạng này.

Với một đặc trưng nguyên thủy, ta cũng có một công thức chính xác. Với $\chi_{-4}$, một đặc trưng lẻ, các không điểm tầm thường là $-1, -3, -5, \dots$, và
$$ \psi_0(x, \chi_{-4}) = - \sum_\rho \frac{x^\rho}{\rho} - \frac{L'}{L}(0, \chi_{-4}) + \tfrac12 \log \frac{x + 1}{x - 1} , \qquad \frac{L'}{L}(0, \chi_{-4}) = 0.7832\ldots $$ {#eq:anxf-minus-four}

| $x$ | $\psi(x, \chi_{-4})$ | $0$ cặp | $10$ cặp | $50$ cặp |
| --- | --- | --- | --- | --- |
| $20.5$ | $-0.2806$ | $-0.7344$ | $-0.4165$ | $-0.2640$ |
| $50.5$ | $-1.3130$ | $-0.7634$ | $-1.1205$ | $-0.9282$ |
| $1000.5$ | $-8.7134$ | $-0.7822$ | $-5.4711$ | $-7.3523$ |

::: check chk:anxf-characters
1. Giá trị $\psi(x, \chi_0) - \psi(x)$ bằng bao nhiêu khi $q = 6$ và $x = 10$?
2. Số hạng nào của @eq:anxf-explicit-l xuất phát từ điểm $0$ với một đặc trưng lẻ?
3. Vì sao ta không viết $O(\sqrt x \log q)$ cho cả tổng theo các không điểm với $|\gamma_\rho| \le 1$?
:::
