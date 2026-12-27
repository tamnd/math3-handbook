---
title: "Phương pháp Abel và hàm zeta"
source: content/N23-special-functions-asymptotics-approximation/03-summability/04-smby-abel.md
source_hash: "e0ca9acf"
translator: agent
reviewed_by: ""
---

## Phương pháp

*Phương pháp Abel* gán cho chuỗi $\sum a_n$ tổng $s$ nếu $\sum a_n x^n$ hội tụ với $|x| < 1$ và $\sum a_n x^n \to s$ khi $x \to 1-$. Khi đó $s$ là tổng Abel của chuỗi. Phương pháp này cũng tác động lên các tổng riêng. Tích Cauchy với $\sum x^n = \frac{1}{1 - x}$ cho
$$ \sum_{n=0}^{\infty} a_n x^n = (1 - x) \sum_{n=0}^{\infty} s_n x^n , \qquad |x| < 1 , $$ {#eq:smby-abel-partial}
và các trọng số $(1 - x) x^n$ ở vế phải đều dương và có tổng bằng 1 với $0 < x < 1$.

Phương pháp Abel là chính quy. Đây là định lý Abel (@thm:abel). N1 chứng minh định lý này cho các chuỗi thực, và ta áp dụng nó cho $\sum \operatorname{Re} a_n$ và $\sum \operatorname{Im} a_n$. Tính chính quy cũng suy ra từ @eq:smby-abel-partial cùng với nửa đầu của @thm:smby-silverman-toeplitz.

Có một lý do đơn giản khiến phương pháp Abel thường cho một kết quả tự nhiên. Nếu $f(x) = \sum a_n x^n$ hội tụ với $|x| < 1$ và có một thác triển chỉnh hình lên một lân cận của $x = 1$ thì tổng Abel tồn tại, và đó là giá trị của thác triển tại 1. Đối với $\sum (-1)^n x^n$, thác triển là $\frac{1}{1 + x}$. Hàm này có một cực điểm tại $-1$, nên chuỗi phân kỳ tại $x = 1$. Nhưng bản thân hàm không gặp trở ngại gì tại 1. Định lý tiếp theo dùng ý này cho một họ chuỗi lớn.

## Chuỗi zeta đan dấu

Với $\operatorname{Re} s > 1$, chuỗi $\sum_{n \ge 1} n^{-s}$ là $\zeta(s)$. Ta trừ đi hai lần các số hạng có chỉ số chẵn:
$$ \sum_{n=1}^{\infty} (-1)^{n-1} n^{-s} = \zeta(s) - 2 \sum_{n=1}^{\infty} (2n)^{-s} = (1 - 2^{1-s}) \, \zeta(s) , \qquad \operatorname{Re} s > 1 . $$ {#eq:smby-eta}
Vế phải có nghĩa trên toàn mặt phẳng. Tại $s = 1$, thừa số $1 - 2^{1-s}$ có một không điểm và $\zeta$ có một cực điểm đơn, nên tích có một điểm kỳ dị bỏ được tại đó. Vế trái chỉ hội tụ với $\operatorname{Re} s > 0$. Tổng Abel của nó tồn tại với mọi $s$.

::: theorem thm:smby-abel-eta (Tổng Abel và hàm zeta) {lean="none: Mathlib có định lý giới hạn Abel và hàm zeta, nhưng không có tổng Abel của chuỗi phân kỳ"}
Với mỗi $s \in \mathbb{C}$, chuỗi $\sum_{n \ge 1} (-1)^{n-1} n^{-s}$ có tổng Abel là $(1 - 2^{1-s}) \, \zeta(s)$. Tại $s = 1$, biểu thức này được hiểu là giá trị giới hạn, và giá trị đó là $\ln 2$.
:::

::: proof
*Bước 1: các hàm phụ.* Đặt $h_0(w) = \frac{w}{1 + w}$ và $h_{m+1}(w) = w \, h_m'(w)$. Mỗi $h_m$ là một hàm hữu tỉ với $h_m(0) = 0$ và không có cực điểm nào ngoài $-1$. Với $|w| < 1$,
$$ h_m(w) = \sum_{n=1}^{\infty} (-1)^{n-1} n^m w^n . $$

*Bước 2: một tích phân.* Đặt $U = \{ x \in \mathbb{C} : \operatorname{Re} x > -\frac12 \}$. Với $x \in U$ và $\operatorname{Re} s + m > 1$, đặt
$$ G_m(s, x) = \frac{1}{\Gamma(s + m)} \int_0^\infty t^{s + m - 1} \, h_m(x e^{-t}) \, dt . $$ {#eq:smby-abel-integral}
Ta chỉ ra rằng $G_m$ chỉnh hình theo $x \in U$ với $s$ cố định, và chỉnh hình theo $s$ với $x$ cố định. Cho $|x| \le R$, $x \in U$ và $1 < \operatorname{Re} s + m \le B$. Điểm $w = x e^{-t}$ thuộc tập compact $\{ |w| \le R, \ \operatorname{Re} w \ge -\frac12 \}$. Trên tập này, $h_m(w)/w$ liên tục, vì $h_m(0) = 0$ và cực điểm $-1$ nằm ngoài tập. Vậy $|h_m(w)| \le C |w|$ với một hằng số $C$, và
$$ | t^{s + m - 1} h_m(x e^{-t}) | \le C R \, (1 + t^B) \, e^{-t} . $$
Tích phân trên $[k, k + 1]$ chỉnh hình theo $x$ và theo $s$ theo @prop:cif-integral-holomorphic. Cận trên làm cho tổng theo $k = 0, 1, 2, \dots$ hội tụ đều (@prop:nsp-m-test), nên giới hạn của tổng này chỉnh hình theo @thm:cif-weierstrass. Thừa số $1/\Gamma(s + m)$ cũng chỉnh hình.

*Bước 3: chuỗi lũy thừa.* Cho $0 < x < 1$. Ta đưa chuỗi của $h_m$ vào @eq:smby-abel-integral và dùng $\int_0^\infty t^{z-1} e^{-nt} \, dt = \Gamma(z) \, n^{-z}$ với $\operatorname{Re} z > 0$. Với $\sigma = \operatorname{Re} s$, tổng của các giá trị tuyệt đối là
$$ \sum_{n=1}^{\infty} n^m x^n \int_0^\infty t^{\sigma + m - 1} e^{-nt} \, dt = \Gamma(\sigma + m) \sum_{n=1}^{\infty} n^{-\sigma} x^n < \infty . $$
Vậy ta được phép đổi thứ tự của tổng và tích phân (@thm:fub-tonelli, @thm:fub-fubini), và
$$ G_m(s, x) = \sum_{n=1}^{\infty} (-1)^{n-1} n^m x^n \, n^{-s-m} = \sum_{n=1}^{\infty} (-1)^{n-1} n^{-s} x^n , \qquad 0 < x < 1 . $$

*Bước 4: giới hạn.* Theo bước 2, hàm $x \mapsto G_m(s, x)$ liên tục tại $x = 1$. Vậy tổng Abel tồn tại, và bằng $L(s) = G_m(s, 1)$. Vế trái không phụ thuộc vào $m$, và với mỗi $s$ luôn có ít nhất một $m$ dùng được. Theo bước 2, hàm $L$ là hàm nguyên.

*Bước 5: giá trị.* Với $\operatorname{Re} s > 1$, chuỗi hội tụ, và $L(s) = (1 - 2^{1-s}) \zeta(s)$ theo định lý Abel và @eq:smby-eta. Cả hai vế chỉnh hình trên $\mathbb{C} \setminus \{1\}$ theo @thm:gz-functional-equation. Tập này liên thông, nên hai vế bằng nhau trên tập đó theo định lý đồng nhất (@thm:cif-identity). Tại $s = 1$, chuỗi là $1 - \frac12 + \frac13 - \cdots = \ln 2$, và $L(1) = \ln 2$ theo định lý Abel. Vì $L$ liên tục, đây cũng là giới hạn của $(1 - 2^{1-s}) \zeta(s)$ khi $s \to 1$.
:::

Với $\operatorname{Re} s > 1$, ta có thể lấy $m = 0$ và $x = 1$ trong @eq:smby-abel-integral, và $h_0(e^{-t}) = \frac{1}{e^t + 1}$ cho
$$ (1 - 2^{1-s}) \, \zeta(s) = \frac{1}{\Gamma(s)} \int_0^\infty \frac{t^{s-1}}{e^t + 1} \, dt . $$
Tích phân này hội tụ với $\operatorname{Re} s > 0$, và theo định lý đồng nhất, đẳng thức đúng trên nửa mặt phẳng đó.

::: example ex:smby-abel-values (Lũy thừa của các số nguyên với dấu xen kẽ)
Với số nguyên $n \ge 1$, @thm:smby-abel-eta tại $s = 1 - n$ và @prop:gz-zeta-bernoulli cho tổng Abel
$$ 1^{n-1} - 2^{n-1} + 3^{n-1} - \cdots = (1 - 2^n) \, \zeta(1 - n) = (2^n - 1) \, \frac{B_n}{n} \qquad (n \ge 2) . $$ {#eq:smby-abel-powers}
Với $n = 1$, tổng là $-\zeta(0) = \frac12$. Với $n = 2$ và $n = 4$, tổng lần lượt là $\frac14$ và $-\frac18$, và với $n \ge 3$ lẻ, tổng là 0. Vậy $1 - 8 + 27 - 64 + \cdots$ có tổng Abel là $-\frac18$. Mọi tổng riêng đều là số nguyên, và không tổng riêng nào ở gần số này.
:::

::: example ex:smby-abel-half (Giới hạn qua các con số)
Bảng sau ghi các giá trị của $\sum_{n \ge 1} (-1)^{n-1} n^{-s} x^n$ và các tổng Abel.

| $s$ | $x = 0.9$ | $x = 0.99$ | $x = 0.999$ | Tổng Abel |
| --- | --- | --- | --- | --- |
| $\frac12$ | $0.5655259$ | $0.6010845$ | $0.6045184$ | $0.6048986$ |
| $0$ | $0.4736842$ | $0.4974874$ | $0.4997499$ | $0.5$ |
| $-1$ | $0.2493075$ | $0.2499937$ | $0.2499999$ | $0.25$ |
| $-3$ | $-0.1236178$ | $-0.1249874$ | $-0.1249999$ | $-0.125$ |
| $\frac12 + 2i$ | $0.7061532 + 0.3258998 \, i$ | $0.7543641 + 0.3760207 \, i$ | $0.7589897 + 0.3810964 \, i$ | $0.7595015 + 0.3816610 \, i$ |

Với $s = \frac12$, chuỗi hội tụ và có tổng $(1 - \sqrt2) \, \zeta(\frac12) = 0.6048986434$, nhưng sau $10^6$ số hạng, tổng riêng vẫn còn sai số $5 \cdot 10^{-4}$. @fig:smby-abel cho thấy các hàm này với bốn giá trị thực của $s$.
:::

::: figure fig:smby-abel {fig=n23-smby-abel width=0.85}
Các hàm $\sum_{n \ge 1} (-1)^{n-1} n^{-s} x^n$ trên $[0, 1)$ với $s = \frac12$, $0$, $-1$ và $-3$, theo thứ tự từ trên xuống dưới ở đầu bên phải. Các chấm tại $x = 1$ là các tổng Abel $0.605$, $\frac12$, $\frac14$ và $-\frac18$. Với $s \le 0$, chuỗi phân kỳ tại $x = 1$, nhưng các hàm vẫn tiếp tục trơn qua điểm này.
:::

::: pitfall pit:smby-abel-positive (Không có tổng Abel cho 1 + 2 + 3 + ...)
Định lý nói về các dấu xen kẽ. Nếu bỏ các dấu này, hàm có điểm kỳ dị ngay tại $x = 1$: $\sum_{n \ge 1} n x^n = \frac{x}{(1 - x)^2} \to \infty$. Nếu $a_n \ge 0$ với mọi $n$ và $\sum a_n$ phân kỳ thì $\sum a_n x^n \to \infty$ khi $x \to 1-$. Vậy phương pháp Abel không bao giờ lấy được tổng của một chuỗi phân kỳ có các số hạng $\ge 0$.
:::

::: check chk:smby-abel
1. Tìm tổng Abel của $1 - 4 + 7 - 10 + \cdots$ từ các giá trị ứng với $s = 0$ và $s = -1$.
2. Chuỗi $1 - 4 + 9 - 16 + \cdots$ có tổng Abel bằng bao nhiêu? Kiểm tra bằng $h_2(w) = \frac{w (1 - w)}{(1 + w)^3}$.
3. Vì sao chứng minh dùng $h_m$ với $m$ lớn khi $\operatorname{Re} s \le 1$, chứ không chỉ dùng $h_0$?
:::
