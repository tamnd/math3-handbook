---
title: "Trung bình bình phương"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/06-anbv-mean-square.md
source_hash: "e02d6edc"
translator: agent
reviewed_by: ""
---

Giá trị lớn nhất trên các lớp chỉ nhìn vào lớp xấu nhất. Trung bình của các bình phương trên mọi lớp là bao nhiêu?

## Trước hết là một bảng

Với $x = 10^6$, ta bình phương các sai số $\pi(x; q, a) - \frac{\operatorname{li}(x)}{\varphi(q)}$ rồi cộng trên mọi lớp nguyên tố cùng nhau với $q$ và mọi $q \le Q$. Giả sử một lớp nhận các số nguyên tố của nó như nhận những quả bóng rơi ngẫu nhiên. Khi đó trung bình của bình phương vào khoảng số kỳ vọng $\frac{\pi(x)}{\varphi(q)}$. Các lớp modulo $q$ khi đó cho tổng cộng $\pi(x)$, và mọi môđun cho $Q \pi(x)$.

| $Q$ | Tổng các bình phương chia cho $Q \pi(x)$ | Tương tự cho $\psi$, chia cho $Q x \log x$ |
| --- | --- | --- |
| 10 | 0.135 | 0.020 |
| 32 | 0.099 | 0.036 |
| 100 | 0.106 | 0.074 |
| 316 | 0.155 | 0.136 |
| 1000 | 0.224 | 0.208 |

Các số nguyên tố được phân bố đều đặn hơn những quả bóng ngẫu nhiên. Trong bảng, cả hai thương đều tăng kể từ $Q = 32$, và chúng vẫn nhỏ hơn 1. Định lý tiếp theo cho một cận có độ lớn $Q x \log x$ khi $Q$ không nhỏ hơn $x$ quá nhiều.

::: theorem thm:anbv-bdh (Barban, Davenport và Halberstam)
Cho $A > 0$. Với mọi $x \ge 3$ và $1 \le Q \le x$
$$ \sum_{q \le Q} \ \sum_{\substack{a \bmod q \\ \gcd(a, q) = 1}} \Big| \psi(x; q, a) - \frac{x}{\varphi(q)} \Big|^2 = O(Q x \log x) + O_A\Big( \frac{x^2}{(\log x)^A} \Big) . $$ {#eq:anbv-bdh}
Hằng số thứ nhất là tuyệt đối. Với hằng số thứ hai, chứng minh này không cho cách nào để tính nó. Vậy tổng là $O_A(Q x \log x)$ với $x (\log x)^{-A} \le Q \le x$.
:::

Đây là [[barban-davenport-halberstam-theorem|**định lý Barban-Davenport-Halberstam**]].

::: proof
Đặt $L = \log x$, và gọi $V$ là vế trái. Ta đặt $\psi'(x, \chi) = \psi(x, \chi)$ với $\chi \ne \chi_0$ và $\psi'(x, \chi_0) = \psi(x, \chi_0) - x$.

*Bước 1: tính trực giao.* Theo @eq:anbv-class-formula, sai số trong lớp $a$ là $\frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \, \psi'(x, \chi)$. Ta nhân bình phương ra và lấy tổng theo $a$. Theo @thm:anch-orthogonality, chỉ còn lại các cặp đặc trưng bằng nhau:
$$ \sum_{\substack{a \bmod q \\ \gcd(a, q) = 1}} |E(x; q, a)|^2 = \frac{1}{\varphi(q)} \sum_{\chi \bmod q} |\psi'(x, \chi)|^2 . $$ {#eq:anbv-parseval}

*Bước 2: đặc trưng nguyên thủy.* Đặt $\psi'(x, 1) = \psi(x) - x$ cho đặc trưng modulo 1. Theo @lem:anbv-reduction và $(u + v)^2 \le 2u^2 + 2v^2$, ta có $|\psi'(x, \chi)|^2 \le 2 |\psi'(x, \chi^*)|^2 + 2 (\omega(q) L)^2$. Các số hạng cuối tốn nhiều nhất $2L^2 \sum_{q \le Q} \omega(q)^2 = O(Q L^4)$ trong $V$, và số này là $O(QxL)$. Các số hạng còn lại thì ta gom theo dẫn tử, như trong @eq:anbv-collected. Với @lem:anbv-phi-sum, ta có
$$ V \le 2C \sum_{r \le Q} \frac{1 + \log(Q/r)}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, |\psi'(x, \chi)|^2 + O(QxL) . $$ {#eq:anbv-square-collected}

*Bước 3: dẫn tử nhỏ.* Đặt $R_1 = L^{A + 2}$. Với mỗi $r \le R_1$ có nhiều nhất $\varphi(r)$ đặc trưng, và @lem:anbv-small-conductors với $D = A + 2$ chặn mỗi $|\psi'(x, \chi)|^2$ bởi $O_A(x^2 e^{-\kappa \sqrt L})$. Các $r$ này tốn $O(R_1 (1 + L)) \cdot O_A(x^2 e^{-\kappa \sqrt L}) = O_A(x^2 L^{-A})$.

*Bước 4: dẫn tử lớn.* Lấy một khối $R < r \le 2R$ với $R = 2^i R_1 < Q$. Ta lại có $\frac{1}{\varphi(r)} \le \frac1R \cdot \frac{r}{\varphi(r)}$. Sàng lớn cho đặc trưng (@thm:anls-multiplicative) với $a_n = \Lambda(n)$ và $\sum_{n \le x} \Lambda(n)^2 \le 4xL$ cho
$$ \sum_{R < r \le 2R} \frac{1}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, |\psi(x, \chi)|^2 \le \frac1R (x + 4R^2) \cdot 4xL = 4xL \Big( \frac xR + 4R \Big) . $$
Trong @eq:anbv-square-collected, khối này có thừa số $1 + \log \frac QR$. Các số hạng chứa $\frac xR$ cộng lại không vượt quá $(1 + L) \cdot 4xL \cdot \frac{2x}{R_1} = O(x^2 L^{-A})$. Với các số hạng chứa $R$, ta đánh số các khối bắt đầu từ khối cuối, nên $R \le 2^{-j} Q$ và $\frac QR \le 2^{j + 1}$ với $j = 0, 1, \dots$ Khi đó tổng của $R \big( 1 + \log \frac QR \big)$ không vượt quá $Q \sum_{j \ge 0} \frac{j + 2}{2^j} = 6Q$. Các số hạng này tốn $O(QxL)$.

*Khẳng định cuối.* Với $Q \ge x L^{-A}$, ta có $QxL \ge x^2 L^{1 - A} \ge x^2 L^{-A}$. Vậy số hạng thứ hai là $O_A(QxL)$.
:::

Theo @fig:anbv-bdh, tổng tiến lại gần đường thẳng $Qx \log x$ từ phía dưới. Với $Q = x$, thương tiến tới 1 (@exr:anbv-bdh-asymptotic).

::: figure fig:anbv-bdh {fig=t3-anbv-bdh width=0.85}
Tổng các bình phương cho $\psi$, với mọi $Q \le 1000$, cả hai trục theo thang lôgarit. Nét liền: $x = 10^6$. Nét đứt: $x = 10^5$. Chấm chấm: $x = 10^4$. Các đường thẳng mảnh là $Q x \log x$ với cùng các $x$ đó.
:::

## Vì sao có thể lấy môđun lớn hơn

Với $Q > \sqrt x$, @thm:anbv-bombieri-vinogradov không nói gì, còn ở đây $Q$ có thể gần lớn bằng $x$. Lý do là số các lớp. Với các môđun tới $Q$, có $\sum_{q \le Q} \varphi(q) \approx 0.304 \, Q^2$ lớp. Với $Q \ge x (\log x)^{-A}$, định lý nói rằng trung bình bình phương cho một lớp không quá một hằng số nhân với $\frac{x \log x}{Q}$. Đó là độ lớn của các sai số ngẫu nhiên. Vậy với hầu hết các cặp $q$ và $a$, sai số là nhỏ.

Ta có thể quay lại lớp xấu nhất không? Bình phương lớn nhất không vượt quá tổng của mọi bình phương. Giả sử tổng trong @eq:anbv-bdh là $O(Qx \log x)$ với mọi $Q$, như bảng gợi ra. Khi đó theo bất đẳng thức Cauchy, các sai số lớn nhất với $q \le Q$ cộng lại là $O(Q \sqrt{x \log x})$, và số này chỉ nhỏ hơn $x$ khi $Q < \sqrt x$. Ta gặp lại đúng rào cản cũ. Còn với một lớp cố định, chẳng hạn $a = 1$, trung bình bình phương không nói gì.

::: check chk:anbv-mean-square
1. Với $q = 5$ và $x = 100$, hãy tính tổng các bình phương của các sai số của $\pi(100; 5, a)$ từ bảng trong @sec:anbv-opening.
2. Đặc trưng $\chi$ nào cho đóng góp chính vào @eq:anbv-parseval nếu $\psi(x; q, a)$ có cùng một giá trị với mọi $a$?
:::
