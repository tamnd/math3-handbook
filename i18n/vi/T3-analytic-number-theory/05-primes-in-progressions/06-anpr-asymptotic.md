---
title: "Định lý số nguyên tố cho cấp số cộng"
source: content/T3-analytic-number-theory/05-primes-in-progressions/06-anpr-asymptotic.md
source_hash: "ed341aa3"
translator: agent
reviewed_by: ""
---

Tới $10^6$, bốn lớp lẻ modulo 8 có 19 552, 19 653, 19 623 và 19 669 số nguyên tố. Một phần tư của $\operatorname{li}(10^6)$ là $19\,656.6$. Vậy các tỉ lệ gần bằng nhau, và @fig:anpr-counts cho thấy những hiệu nhỏ.

::: figure fig:anpr-counts {fig=t3-anpr-counts width=0.95}
Hiệu $\pi(x; 8, a) - \frac14 \pi(x)$ với $x \le 10^5$ và $a = 1$ (nét liền), $3$ (nét đứt), $5$ (chấm chấm) và $7$ (gạch chấm). Ở đầu bên phải, mỗi lớp có khoảng 2 400 số nguyên tố, và các hiệu luôn nhỏ hơn 40.
:::

Trong Chương 3, định lý số nguyên tố được suy ra từ một điều: $\zeta(s)$ không có không điểm nào trên đường $\sigma = 1$. Với một lớp, ta cần điều đó cho mọi $L(s, \chi)$ modulo $q$.

::: theorem thm:anpr-line (Không có không điểm trên đường thẳng)
Cho $\chi$ là một đặc trưng modulo $q$.

1. Nếu $\chi \ne \chi_0$, thì $L(1 + it, \chi) \ne 0$ với mọi $t$ thực.
2. Nếu $\chi = \chi_0$, thì $L(1 + it, \chi_0) \ne 0$ với mọi $t \ne 0$ thực, và $L(s, \chi_0)$ có một cực điểm đơn tại $s = 1$.
:::

::: proof
*Đặc trưng chính.* Ở đây $L(s, \chi_0) = \zeta(s) \prod_{p \mid q} (1 - p^{-s})$. Với $\sigma = 1$ ta có $|p^{-s}| = \frac1p < 1$, nên không thừa số nào của tích hữu hạn bằng 0. Theo @thm:gz-no-zeros-line, $\zeta(1 + it) \ne 0$ với $t \ne 0$. Phần về cực điểm nằm trong @prop:anch-continuation.

*Trường hợp $\chi \ne \chi_0$ và $t = 0$.* Đây là @thm:anpr-nonvanishing.

*Trường hợp $\chi \ne \chi_0$ và $t \ne 0$.* Lấy $\sigma > 1$. Nếu $p \nmid q$, viết $\chi(p)^k p^{-ikt} = e^{i\alpha}$ với một số thực $\alpha$ phụ thuộc vào $p$ và $k$. Ta lấy phần thực của @eq:anpr-log-l với $\chi_0$ tại $\sigma$, với $\chi$ tại $\sigma + it$ và với $\chi^2$ tại $\sigma + 2it$, với các trọng số 3, 4 và 1:
$$ \log \big| L(\sigma, \chi_0)^3 \, L(\sigma + it, \chi)^4 \, L(\sigma + 2it, \chi^2) \big| = \sum_{p \nmid q} \sum_{k \ge 1} \frac{3 + 4 \cos \alpha + \cos 2\alpha}{k \, p^{k\sigma}} \ge 0 , $$ {#eq:anpr-three-four-one}
vì $3 + 4 \cos \alpha + \cos 2\alpha = 2 (1 + \cos \alpha)^2$. Vậy tích này có giá trị tuyệt đối ít nhất là 1.

Tạm giả sử $L(1 + it, \chi) = 0$. Khi đó $|L(\sigma + it, \chi)| \le C (\sigma - 1)$ với $1 < \sigma \le 2$. Ngoài ra $L(\sigma, \chi_0) \le \zeta(\sigma) \le \frac{2}{\sigma - 1}$. Thừa số thứ ba bị chặn khi $\sigma \to 1$: nếu $\chi^2 \ne \chi_0$, thì $L(s, \chi^2)$ chỉnh hình với $\sigma > 0$. Nếu $\chi^2 = \chi_0$, thì cực điểm duy nhất nằm tại $s = 1$, còn $1 + 2it$ là một điểm khác vì $t \ne 0$. Vậy tích này là $O\big( (\sigma - 1)^{4 - 3} \big)$ và tiến tới 0. Điều này mâu thuẫn với @eq:anpr-three-four-one.
:::

Với $t = 0$ và $\chi$ thực, lập luận này thất bại, vì $\chi^2 = \chi_0$ có cực điểm tại điểm $1 + 2it = 1$. Vậy Mục 5.4 là cần thiết, và ngoài mục đó, kết quả về đường này không cần gì thêm.

::: theorem thm:anpr-prime-number (Định lý số nguyên tố cho một lớp)
Cho $q \ge 1$ và $\gcd(a, q) = 1$. Khi $x \to \infty$
$$ \psi(x; q, a) \sim \frac{x}{\varphi(q)} , \qquad \theta(x; q, a) \sim \frac{x}{\varphi(q)} , \qquad \pi(x; q, a) \sim \frac{\operatorname{li}(x)}{\varphi(q)} . $$ {#eq:anpr-prime-number}
Vậy $\frac{\pi(x; q, a)}{\pi(x)} \to \frac{1}{\varphi(q)}$.
:::

Đây là [[prime-number-theorem-progressions|**định lý số nguyên tố cho cấp số cộng**]].

::: proof
*Bước 1: chuỗi.* Đặt $a_n = \Lambda(n)$ nếu $n \equiv a \pmod q$, và $a_n = 0$ nếu không. Khi đó $a_n \ge 0$, và $A(x) = \psi(x; q, a) \le \psi(x) \le 4x$ theo @eq:anpt-psi-bound. Với $\sigma > 1$, lấy đạo hàm của @eq:anpr-log-l ta được $\frac{L'(s, \chi)}{L(s, \chi)} = -\sum \chi(n) \Lambda(n) n^{-s}$. Theo @eq:anch-class-sum
$$ F(s) = \sum_{n = 1}^\infty \frac{a_n}{n^s} = -\frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \, \frac{L'(s, \chi)}{L(s, \chi)} . $$ {#eq:anpr-class-series}

*Bước 2: đường $\sigma = 1$.* Xét $\chi \ne \chi_0$. Tập các $s$ với $\sigma > 0$ và $L(s, \chi) \ne 0$ là tập mở, và theo @thm:anpr-line nó chứa mọi $s$ với $\sigma \ge 1$. Trên tập này, thương chỉnh hình. Với $\chi_0$, hàm $g(s) = (s - 1) L(s, \chi_0)$ chỉnh hình với $\sigma > 0$ và không có không điểm nào với $\sigma \ge 1$. Vậy $-\frac{L'(s, \chi_0)}{L(s, \chi_0)} = \frac{1}{s - 1} - \frac{g'(s)}{g(s)}$, với một cực điểm đơn tại 1 và thặng dư 1. Từ đó ta được hàm $F(s) - \frac{1}{\varphi(q)} \cdot \frac{1}{s - 1}$ chỉnh hình trên một tập mở chứa mọi $s$ với $\sigma \ge 1$.

*Bước 3: định lý Tauber.* Theo @thm:anpt-tauberian (b) với $c = \frac{1}{\varphi(q)}$, ta được $\psi(x; q, a) \sim \frac{x}{\varphi(q)}$.

*Bước 4: từ $\psi$ sang $\pi$.* Các lũy thừa nguyên tố $p^k$ với $k \ge 2$ đóng góp không quá $\psi(x) - \theta(x) \le 8 \sqrt x$ (@eq:anpt-psi-theta). Vậy $\theta(x; q, a) \sim \frac{x}{\varphi(q)}$. Phép lấy tổng từng phần cho $\pi(x; q, a) = \frac{\theta(x; q, a)}{\log x} + \int_2^x \frac{\theta(t; q, a)}{t \log^2 t} \, dt$. Vì $\theta(t; q, a) \le 4t$, tích phân không vượt quá $4 \int_2^x \frac{dt}{\log^2 t} = O\big( \frac{x}{\log^2 x} \big)$. Vậy $\pi(x; q, a) \sim \frac{1}{\varphi(q)} \cdot \frac{x}{\log x} \sim \frac{\operatorname{li}(x)}{\varphi(q)}$.
:::

Định lý này là một phát biểu với một $q$ cố định và $x \to \infty$. Với $q = 10^6$ và $x = 10^6$, mỗi lớp chỉ có một số không vượt quá $x$, và phần lớn các lớp không có số nguyên tố nào. Sự phụ thuộc vào $q$ là chủ đề của Chương 8, và ở đó cận dưới của Mục 5.4 lại xuất hiện.

::: check chk:anpr-asymptotic
1. Bất đẳng thức @eq:anpr-three-four-one nói gì với $\chi = \chi_0$ và $t \ne 0$?
2. Tìm giới hạn của $\frac{\psi(x; q, a)}{x}$ nếu $\gcd(a, q) > 1$.
3. Tỉ lệ các số nguyên tố có chữ số tận cùng là 1 hoặc 9 bằng bao nhiêu?
:::
