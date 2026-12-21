---
title: "Hàm L của một đường cong eliptic"
source: content/T4-elliptic-curves/12-bsd-modularity/02-bsdm-l-function.md
source_hash: "2ab2dca9"
translator: agent
reviewed_by: ""
---

Các nhân tử của @eq:bsdm-np-over-p dùng các số nguyên tố tốt. Một hàm L cũng cần một nhân tử tại các số nguyên tố xấu, và một thước đo cho biết mỗi số nguyên tố xấu đến mức nào, đó là độ dẫn.

## Rút gọn tại các số nguyên tố xấu

Cho $E$ được cho bởi một phương trình Weierstrass tối tiểu (@sec:tors-reduction), và cho $p$ là một số nguyên tố với $p \mid \Delta$. Đường bậc ba rút gọn $\tilde{E}$ có một điểm kỳ dị, là một điểm nút với hai tiếp tuyến hoặc một điểm lùi với một tiếp tuyến, như trong Chương 1. Có ba trường hợp.

- *Rút gọn nhân tách*: một điểm nút mà hai tiếp tuyến của nó được định nghĩa trên $\mathbb{F}_p$.
- *Rút gọn nhân không tách*: một điểm nút mà các tiếp tuyến của nó được định nghĩa trên $\mathbb{F}_{p^2}$ nhưng không trên $\mathbb{F}_p$.
- *Rút gọn cộng*: một điểm lùi.

Với một phương trình tối tiểu và $p \mid \Delta$, rút gọn là rút gọn nhân đúng khi $p \nmid c_4$ [@silverman2009, Chapter VII]. Tại một số nguyên tố xấu ta vẫn viết $a_p = p + 1 - \#\tilde{E}(\mathbb{F}_p)$, trong đó số đếm bao gồm cả điểm kỳ dị và điểm vô cực. Các điểm không kỳ dị tạo thành một nhóm [@silverman2009, Chapter III]. Nhóm này đẳng cấu với $\mathbb{F}_p^\times$ trong trường hợp tách, với nhóm các phần tử có chuẩn 1 trong $\mathbb{F}_{p^2}^\times$ trong trường hợp không tách, và với $\mathbb{F}_p$ trong trường hợp cộng. Các nhóm này có $p - 1$, $p + 1$ và $p$ phần tử. Thêm điểm kỳ dị vào ta được
$$ a_p = 1 , \qquad a_p = -1 , \qquad a_p = 0 $$ {#eq:bsdm-bad-ap}
trong ba trường hợp.

Với 37a và $p = 37$, ta bổ sung thành bình phương với $v = 2y + 1$. Phương trình trở thành $v^2 = 4x^3 - 4x + 1$, và theo môđun 37
$$ 4x^3 - 4x + 1 \equiv 4(x - 5)^2(x + 10) , $$
như khai triển vế phải cho thấy, vì $-300 \equiv -4$ và $1000 \equiv 1$. Vậy điểm kỳ dị là $(x, v) = (5, 0)$. Với $u = x - 5$, phương trình trở thành $v^2 = 4u^2(u + 15)$. Gần điểm nút $v^2 \approx 60u^2$, nên các tiếp tuyến là $v = \pm\sqrt{60}\,u$. Ta có $60 \equiv 23$, và $(23/37) = (37/23) = (14/23) = (2/23)(7/23) = 1 \cdot (-1) = -1$. Các tiếp tuyến không được định nghĩa trên $\mathbb{F}_{37}$, rút gọn là không tách, và $a_{37} = -1$.

Với 11a3 và $p = 11$, các bước tương tự cho $v^2 = 4x^3 - 4x^2 + 1 \equiv 4(x - 8)^2(x - 7)$, và $v^2 = 4u^2(u + 1)$ với $u = x - 8$. Các tiếp tuyến $v = \pm 2u$ được định nghĩa trên $\mathbb{F}_{11}$, nên rút gọn là tách và $a_{11} = 1$.

Với $y^2 = x^3 - x$ ta có $\Delta = 64 = 2^6$. Vì $v_2(\Delta) < 12$, phương trình là tối tiểu tại 2. Theo môđun 2, điểm kỳ dị là $(1, 0)$, và với $x = X + 1$ phương trình trở thành $y^2 = X^3 + 3X^2 + 2X \equiv X^3 + X^2$. Trong đặc số 2, đây là $(y + X)^2 = X^3$, có một điểm lùi. Vậy rút gọn tại 2 là rút gọn cộng. Các điểm của nó trên $\mathbb{F}_2$ là $(0, 0)$, $(1, 0)$ và $O$, và $a_2 = 2 + 1 - 3 = 0$.

## Độ dẫn

::: definition def:bsdm-conductor (Độ dẫn)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ với một phương trình Weierstrass tối tiểu. Với mỗi số nguyên tố $p$, đặt $f_p = 0$ nếu $E$ có rút gọn tốt tại $p$, $f_p = 1$ nếu nó có rút gọn nhân, và $f_p = 2$ nếu nó có rút gọn cộng và $p \ge 5$. Với rút gọn cộng tại $p = 2$ hoặc $p = 3$, $f_p \ge 2$ là số mũ do thuật toán Tate cho [@cremona1997, Chapter 3]. Khi đó **độ dẫn** của $E$ là
$$ N = \prod_p p^{f_p} . $$
:::

Các số nguyên tố chia hết $N$ là các số nguyên tố xấu. Đường cong là *nửa ổn định* nếu nó không có rút gọn cộng, tức là nếu $N$ không có ước chính phương. Ta dùng trường hợp $p \in \{2, 3\}$ trong đúng một ví dụ.

Với 37a, $c_4 = 48$ và $37 \nmid 48$, nên rút gọn tại 37 là rút gọn nhân và $N = 37$. Tương tự, 11a3 có $c_4 = 16$ và $N = 11$, 389a có $c_4 = 112$ và $N = 389$, và 5077a có $c_4 = 336$ và $N = 5077$. Bốn đường cong này là nửa ổn định. Đường cong $y^2 = x^3 - x$ chỉ có rút gọn cộng tại 2, và thuật toán Tate cho $f_2 = 5$, nên độ dẫn của nó là $N = 32$ [@cremona1997]. Phương trình hàm dưới đây kiểm tra từng độ dẫn bằng số.

## Các nhân tử địa phương

::: proposition prop:bsdm-local-factor (Các nhân tử địa phương)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ và $p$ là một số nguyên tố. Đặt $a_1 = 1$. Nếu $E$ có rút gọn tốt tại $p$, định nghĩa $a_{p^{k + 1}} = a_p a_{p^k} - p\,a_{p^{k - 1}}$ với $k \ge 1$, và nếu nó có rút gọn xấu, định nghĩa $a_{p^k} = a_p^k$. Khi đó, như các chuỗi lũy thừa theo $T$,
$$ \sum_{k \ge 0} a_{p^k} T^k = \frac{1}{1 - a_p T + pT^2} \quad (p \nmid N) , \qquad \sum_{k \ge 0} a_{p^k} T^k = \frac{1}{1 - a_p T} \quad (p \mid N) . $$ {#eq:bsdm-local-factor}
Hơn nữa $|a_{p^k}| \le (k + 1)p^{k/2}$ tại một số nguyên tố tốt, và $|a_{p^k}| \le 1$ tại một số nguyên tố xấu.
:::

::: proof
Tại một số nguyên tố tốt, nhân chuỗi với $1 - a_pT + pT^2$. Số hạng tự do bằng 1, hệ số của $T$ là $a_p - a_p = 0$, và hệ số của $T^{k + 1}$ với $k \ge 1$ là $a_{p^{k + 1}} - a_p a_{p^k} + p\,a_{p^{k - 1}} = 0$. Tại một số nguyên tố xấu, chuỗi là chuỗi hình học, và $|a_p| \le 1$ theo @eq:bsdm-bad-ap.

Để chứng minh chặn tại một số nguyên tố tốt, đặt $u_k = a_{p^k}/p^{k/2}$ và $c = a_p/(2\sqrt{p})$. Khi đó $u_0 = 1$, $u_1 = 2c$ và $u_{k + 1} = 2c\,u_k - u_{k - 1}$. Theo chặn Hasse $|c| \le 1$, và $|c| = 1$ sẽ có nghĩa là $a_p^2 = 4p$, điều không thể vì $4p$ không là số chính phương. Vậy $c = \cos\theta$ với $0 < \theta < \pi$. Các số $\sin((k + 1)\theta)/\sin\theta$ thỏa mãn cùng hệ thức truy hồi, vì $\sin((k + 2)\theta) + \sin(k\theta) = 2\sin((k + 1)\theta)\cos\theta$, và chúng trùng với $u_0$ và $u_1$. Do đó $u_k = \sin((k + 1)\theta)/\sin\theta$. Từ $\sin((m + 1)\theta) = \sin(m\theta)\cos\theta + \cos(m\theta)\sin\theta$ ta được $|\sin((m + 1)\theta)| \le |\sin(m\theta)| + |\sin\theta|$, và bằng quy nạp $|\sin((k + 1)\theta)| \le (k + 1)|\sin\theta|$. Vậy $|u_k| \le k + 1$.
:::

@exr:bsdm-local-factor-roots cho một chứng minh thứ hai của chặn này, qua các nghiệm của $1 - a_pT + pT^2$.

## Hàm L

::: definition def:bsdm-l-function (Hàm L của một đường cong eliptic)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ có độ dẫn $N$. Với $n = \prod p^{k_p}$, đặt $a_n = \prod a_{p^{k_p}}$, với $a_{p^k}$ như trong @prop:bsdm-local-factor. Khi đó **hàm L** của $E$ là
$$ L(E, s) = \sum_{n \ge 1} \frac{a_n}{n^s} = \prod_{p \nmid N} \frac{1}{1 - a_p p^{-s} + p^{1 - 2s}} \prod_{p \mid N} \frac{1}{1 - a_p p^{-s}} . $$ {#eq:bsdm-l-function}
:::

Trong chương này, $a_n$ luôn chỉ một hệ số của $L(E, s)$, không phải của một phương trình Weierstrass. Các hệ số có tính nhân: $a_{mn} = a_m a_n$ khi $\gcd(m, n) = 1$. Với 37a, mười hệ số đầu tiên là $1, -2, -3, 2, -2, 6, -1, 0, 6, 4$, vì $a_4 = a_2^2 - 2 = 2$, $a_8 = a_2a_4 - 2a_2 = 0$ và $a_9 = a_3^2 - 3 = 6$. Với $T = p^{-s}$, @eq:bsdm-local-factor cho thấy nhân tử của tích tại $p$ là tổng của các $a_{p^k}p^{-ks}$. Tại $s = 1$, nhân tử tại một số nguyên tố tốt là $p/N_p$, theo @eq:bsdm-np-over-p.

::: proposition prop:bsdm-convergence (Sự hội tụ của hàm L)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$. Chuỗi trong @eq:bsdm-l-function hội tụ tuyệt đối với $\operatorname{Re} s > 3/2$, và hội tụ đều trên mỗi nửa mặt phẳng $\operatorname{Re} s \ge \sigma_0 > 3/2$. Tổng $L(E, s)$ của nó chỉnh hình trên $\operatorname{Re} s > 3/2$, và ở đó nó là giới hạn của các tích riêng trên các số nguyên tố $p \le X$ khi $X \to \infty$.
:::

::: proof
Cho $d(n)$ là số ước của $n$, nên $d(p^k) = k + 1$ và $d$ có tính nhân. @prop:bsdm-local-factor cho $|a_{p^k}| \le d(p^k)p^{k/2}$ tại mọi số nguyên tố, nên $|a_n| \le d(n)\sqrt{n}$ theo tính nhân. Với số thực $t > 1$ ta có $\zeta(t)^2 = \sum_{m, k} (mk)^{-t} = \sum_n d(n)n^{-t}$, vì mỗi $n$ xuất hiện một lần cho mỗi ước $m$. Cho $\operatorname{Re} s = \sigma \ge \sigma_0 > 3/2$. Khi đó $|a_n n^{-s}| \le d(n) n^{1/2 - \sigma_0}$, và tổng của các chặn này là $\zeta(\sigma_0 - 1/2)^2 < \infty$. Theo tiêu chuẩn M, chuỗi hội tụ tuyệt đối và đều trên nửa mặt phẳng. Mỗi số hạng là hàm nguyên, nên tổng là chỉnh hình, theo định lý Weierstrass về giới hạn đều như trong N5.

Đối với tích, cố định một số nguyên tố $p$. Với $|T| < p^{-1/2}$, chuỗi $\sum_k a_{p^k}T^k$ hội tụ tuyệt đối, nhờ chặn $(k + 1)p^{k/2}|T|^k$. Tích của nó với $1 - a_pT + pT^2$, hoặc với $1 - a_pT$, bằng 1, như trong chứng minh của @prop:bsdm-local-factor. Vậy mỗi nhân tử của @eq:bsdm-l-function là tổng hội tụ tuyệt đối $\sum_k a_{p^k}p^{-ks}$, vì $|p^{-s}| = p^{-\sigma} < p^{-1/2}$. Nhân các tổng này với các số nguyên tố $p \le X$ rồi khai triển, như trong chứng minh của @thm:gz-euler-product. Mỗi $n$ có mọi ước nguyên tố không vượt quá $X$ xuất hiện đúng một lần, với hệ số $a_n$ theo tính nhân. Vậy tích riêng là $\sum_{n \in S_X} a_n n^{-s}$, trong đó $S_X$ là tập các $n$ như vậy. Nó sai khác $L(E, s)$ không quá $\sum_{n > X} |a_n| n^{-\sigma}$, đại lượng này dần tới 0.
:::

@exr:bsdm-convergence-product cho một chứng minh thứ hai rằng tích hội tụ.

Trong @fig:bsdm-euler-product, các tích ổn định nhanh tại $s = 2$. Tại $s = 1.5$ chúng dường như vẫn hội tụ, vượt ra ngoài những gì @prop:bsdm-convergence bao quát. Tại $s = 1$ chúng là $1/P_E(X)$ của Mục 12.1, trừ nhân tử xấu, và trôi dần về 0.

::: figure fig:bsdm-euler-product {fig=t4-bsdm-euler-product width=0.85}
Các tích Euler riêng của $L(E, s)$ với 37a trên các số nguyên tố $p \le X$, tại $s = 2$, $s = 1.5$ và $s = 1$, theo $\log_{10} X$ với 17 cận $X = 10^{k/4}$ từ $10$ đến $10^5$. Các đường nét đứt đánh dấu $L(E, 2) = 0.3816$ và $L(E, 1.5) = 0.1840$, tìm được từ phương trình hàm. Tại $s = 1$ các tích giảm về $L(E, 1) = 0$, đạt $0.0106$ tại $X = 10^5$.
:::

## Phương trình hàm

Để đi tới $s = 1$, một nhân tử gamma làm đầy đủ $L(E, s)$, như với $\zeta$ trong N5.

::: theorem thm:bsdm-continuation (Thác triển giải tích và phương trình hàm)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ có độ dẫn $N$. Hàm
$$ \Lambda(E, s) = \Bigl(\frac{\sqrt{N}}{2\pi}\Bigr)^s \Gamma(s) L(E, s) , \qquad \operatorname{Re} s > 3/2 , $$
thác triển thành một hàm nguyên theo $s$. Có một dấu $w(E) \in \{1, -1\}$ với
$$ \Lambda(E, s) = w(E)\,\Lambda(E, 2 - s) \quad \text{for all } s \in \mathbb{C} . $$ {#eq:bsdm-functional-equation}
:::

Ta không chứng minh định lý này. Nó suy ra từ định lý modula của Mục 12.5, như Mục 12.4 cho thấy. Dấu $w(E)$ được gọi là **số gốc** của $E$. Vì $\Gamma(s)$ không có không điểm, $L(E, s)$ cũng là hàm nguyên.

Định lý có một dạng tương đương theo chuỗi theta
$$ g(t) = \sum_{n \ge 1} a_n e^{-2\pi nt/\sqrt{N}} , \qquad t > 0 . $$
Vì $|a_n| \le d(n)\sqrt{n} \le n^2$, chuỗi hội tụ, và $g(t) = e^{-2\pi t/\sqrt{N}} + O(e^{-4\pi t/\sqrt{N}})$ khi $t \to \infty$. Với $\operatorname{Re} s > 3/2$, tích phân gamma cho $\int_0^\infty e^{-ct}t^{s - 1}\,dt = \Gamma(s)c^{-s}$ với $c > 0$. Với $c = 2\pi n/\sqrt{N}$ và lấy tổng theo $n$,
$$ \Lambda(E, s) = \int_0^\infty g(t)\,t^{s - 1}\,dt , $$ {#eq:bsdm-mellin}
trong đó tổng và tích phân đổi chỗ được vì $\sum_n |a_n|\Gamma(\sigma)(2\pi n/\sqrt{N})^{-\sigma}$ hữu hạn. Bây giờ giả sử rằng
$$ g(1/t) = w\,t^2 g(t) \quad \text{for all } t > 0 , $$ {#eq:bsdm-theta-identity}
với $w = \pm 1$. Đặt $t = 1/u$ trong phần của @eq:bsdm-mellin trên $(0, 1)$. Khi đó $\int_0^1 g(t)t^{s - 1}\,dt = \int_1^\infty g(1/u)u^{-s - 1}\,du = w\int_1^\infty g(u)u^{1 - s}\,du$, và
$$ \Lambda(E, s) = \int_1^\infty g(t)\bigl(t^{s - 1} + w\,t^{1 - s}\bigr)\,dt . $$ {#eq:bsdm-lambda-integral}
Vì $g$ giảm theo hàm mũ, tích phân này hội tụ với mọi $s$ và là hàm nguyên. Thay $s$ bởi $2 - s$ thì nó được nhân với $w$, đó chính là @eq:bsdm-functional-equation. Vậy @eq:bsdm-theta-identity kéo theo định lý, với $w(E) = w$. Ngược lại, định lý, cùng với tính bị chặn của $\Lambda(E, s)$ trên các dải thẳng đứng, kéo theo @eq:bsdm-theta-identity, nhờ phép biến đổi Mellin ngược [@diamond2005, Chapter 5].

Hàm `Residual` của `examples/T4/lseries` kiểm tra @eq:bsdm-theta-identity tại $t = 1.2$. Với độ dẫn và dấu đúng, $|g(1/t) - w\,t^2 g(t)|/|g(1/t)|$ nhỏ hơn $10^{-10}$. Với $N/2$ hoặc $2N$, nó lớn hơn $10^{-3}$ với cả hai dấu. Điều này phù hợp với các độ dẫn (nó loại trừ $N/2$ và $2N$) và cho các số gốc dưới đây.

| Đường cong | $N$ | $w(E)$ |
|---|---|---|
| 11a3, $y^2 + y = x^3 - x^2$ | 11 | $+1$ |
| $y^2 = x^3 - x$ | 32 | $+1$ |
| 37a, $y^2 + y = x^3 - x$ | 37 | $-1$ |
| 389a, $y^2 + y = x^3 + x^2 - 2x$ | 389 | $+1$ |
| 5077a, $y^2 + y = x^3 - 7x + 6$ | 5077 | $-1$ |

::: check chk:bsdm-l-function
1. Hãy tìm $a_{25}$ và $a_{27}$ cho 37a.
2. $y^2 + y = x^3 - x^2$ có nửa ổn định không? $y^2 = x^3 - x$ thì sao?
3. Vì sao $g(t)$ hành xử như $e^{-2\pi t/\sqrt{N}}$ khi $t \to \infty$, với mọi đường cong?
:::
