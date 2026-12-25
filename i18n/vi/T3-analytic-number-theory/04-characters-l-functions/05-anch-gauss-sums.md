---
title: "Tổng Gauss và tổng đặc trưng"
source: content/T3-analytic-number-theory/04-characters-l-functions/05-anch-gauss-sums.md
source_hash: "a3442453"
translator: agent
reviewed_by: ""
---

Nhân $\chi(n)$ với $e(\frac nq)$ rồi lấy tổng theo $n$ modulo $q$. Với đặc trưng modulo $5$ có $\chi(2) = i$, tổng là $-1.1756 + 1.9021 i$, với giá trị tuyệt đối $2.2361 = \sqrt5$. Với đặc trưng modulo $4$, tổng là $i - (-i) = 2i$. Độ lớn $\sqrt q$ không phải là ngẫu nhiên.

## Độ lớn của một tổng Gauss

**Tổng Gauss của đặc trưng** $\chi$ modulo $q$ là
$$ g(\chi) = \sum_{n \bmod q} \chi(n) \, e\Big( \frac nq \Big) . $$ {#eq:anch-gauss-sum-definition}
Với ký hiệu Legendre, đây là [[gauss-sum|tổng Gauss]] của T1.

::: theorem thm:anch-gauss-sum (Tổng Gauss của một đặc trưng nguyên thủy)
Cho $\chi$ là một đặc trưng nguyên thủy modulo $q \ge 1$. Khi đó với mọi số nguyên $a$
$$ \sum_{n \bmod q} \chi(n) \, e\Big( \frac{an}{q} \Big) = \overline{\chi(a)} \, g(\chi) , $$ {#eq:anch-gauss-shift}
và
$$ |g(\chi)| = \sqrt q , \qquad g(\bar\chi) = \chi(-1) \, \overline{g(\chi)} , \qquad g(\chi) \, g(\bar\chi) = \chi(-1) \, q . $$ {#eq:anch-gauss-size}
:::

::: proof
Gọi $S(a)$ là vế trái của @eq:anch-gauss-shift. Nếu $\gcd(a, q) = 1$, đặt $n' = an$. Khi đó $\chi(n) = \overline{\chi(a)} \chi(n')$, và $n'$ chạy modulo $q$ khi $n$ chạy modulo $q$. Vậy $S(a) = \overline{\chi(a)} \, g(\chi)$, và điều này đúng với mọi đặc trưng.

Giả sử $\gcd(a, q) = d > 1$. Vế phải bằng $0$. Đặt $r = \frac qd$. Số $e(\frac{an}{q})$ chỉ phụ thuộc vào $n$ modulo $r$. Vì $\chi$ nguyên thủy, nó không được cảm sinh từ $r$. Theo @lem:anch-induced, có một số $m$ với $\gcd(m, q) = 1$, $m \equiv 1 \pmod r$ và $\chi(m) \neq 1$. Thay $n$ bằng $mn$. Số $e(\frac{an}{q})$ không đổi, nên $S(a) = \chi(m) S(a)$, và $S(a) = 0$.

Để tìm độ lớn, ta tính tổng của $|S(a)|^2$ theo mọi $a$ modulo $q$ bằng hai cách. Theo @eq:anch-gauss-shift, tổng này là $\varphi(q) |g(\chi)|^2$. Mặt khác, nó bằng
$$ \sum_{m, n \bmod q} \chi(m) \overline{\chi(n)} \sum_{a \bmod q} e\Big( \frac{a(m - n)}{q} \Big) = q \sum_{n \bmod q} |\chi(n)|^2 = q \, \varphi(q) , $$
vì tổng theo $a$ bằng $q$ khi $m = n$ và bằng $0$ khi $m \neq n$. Vậy $|g(\chi)|^2 = q$. Cuối cùng, liên hợp của $g(\chi)$ là $\sum_n \bar\chi(n) e(\frac{-n}{q}) = \chi(-1) g(\bar\chi)$. Nhân với $g(\chi)$, ta được công thức cuối.
:::

Với $q = 13$, định lý cho biết một đường đi gồm mười hai bước kết thúc ở đâu (@fig:anch-gauss-sum).

::: figure fig:anch-gauss-sum {fig=t3-anch-gauss-sum width=0.6}
Tổng Gauss của đặc trưng modulo $13$ với $\chi(2) = i$. Mười hai số hạng $\chi(n) e(\frac{n}{13})$ có độ dài $1$ được đặt nối tiếp nhau, với $n = 1, \dots, 12$. Đường đi kết thúc trên đường tròn tâm $0$, bán kính $\sqrt{13}$ (nét đứt).
:::

Với một đặc trưng không nguyên thủy, định lý có thể sai. Đặc trưng modulo $8$ được cảm sinh từ $\chi_{-4}$ có tổng Gauss bằng $0$ (xem @exr:anch-gauss-induced).

Dùng @eq:anch-gauss-shift cho $\bar\chi$ và chia cho $g(\bar\chi) \neq 0$:
$$ \chi(n) = \frac{1}{g(\bar\chi)} \sum_{a \bmod q} \bar\chi(a) \, e\Big( \frac{an}{q} \Big) \qquad (n \in \mathbb{Z}) . $$ {#eq:anch-chi-expansion}

::: lemma lem:anch-gauss-product (Tổng Gauss của một tích)
Giả sử $\gcd(q_1, q_2) = 1$, và $\chi_1$, $\chi_2$ là các đặc trưng modulo $q_1$ và $q_2$. Khi đó $g(\chi_1 \chi_2) = \chi_1(q_2) \, \chi_2(q_1) \, g(\chi_1) \, g(\chi_2)$.
:::

::: proof
Mỗi lớp $n$ modulo $q_1 q_2$ có dạng $q_2 n_1 + q_1 n_2$ với đúng một cặp gồm một lớp $n_1$ modulo $q_1$ và một lớp $n_2$ modulo $q_2$. Khi đó $\chi_1(n) = \chi_1(q_2 n_1)$, $\chi_2(n) = \chi_2(q_1 n_2)$ và $e(\frac{n}{q_1 q_2}) = e(\frac{n_1}{q_1}) e(\frac{n_2}{q_2})$. Nhân lại rồi lấy tổng.
:::

## Dấu của một tổng Gauss thực

Với một đặc trưng thực nguyên thủy, @eq:anch-gauss-size cho $g(\chi)^2 = \chi(-1) q$. Đẳng thức này xác định $g(\chi)$ sai khác một dấu, và với ký hiệu Legendre T1 không chứng minh gì hơn. Để tìm dấu, ta làm theo Dirichlet và tính một tổng không chứa đặc trưng.

::: theorem thm:anch-quadratic-gauss (Tổng Gauss bậc hai)
Với mỗi số nguyên $N \ge 1$
$$ \sum_{n = 0}^{N - 1} e\Big( \frac{n^2}{N} \Big) = \frac{1 + i^{-N}}{1 - i} \sqrt N . $$ {#eq:anch-quadratic-gauss}
Giá trị này là $(1 + i) \sqrt N$, $\sqrt N$, $0$ hoặc $i \sqrt N$ tùy theo $N \equiv 0$, $1$, $2$ hoặc $3 \pmod 4$.
:::

::: proof
*Bước 1: một hàm tuần hoàn.* Với $0 \le x \le 1$, đặt $f(x) = \sum_{n = 0}^{N - 1} e\big( \frac{(n + x)^2}{N} \big)$. Tổng trong định lý là $f(0)$. Ta có $f(1) - f(0) = e(N) - e(0) = 0$. Vậy $f$ thác triển thành một hàm liên tục trên $\mathbb{R}$ có chu kỳ $1$. Đặt $c_k = \int_0^1 f(x) e(-kx) \, dx$. Với $k \neq 0$, lấy tích phân từng phần hai lần. Số hạng biên thứ nhất bằng $0$ vì $f(0) = f(1)$, và do đó $|c_k| \le \frac{C_N}{k^2}$. Theo @lem:anzf-fourier-sum, $f(0) = \sum_{k \in \mathbb{Z}} c_k$.

*Bước 2: các hệ số.* Vì $e(-kx) = e(-k(n + x))$, $N$ tích phân trên $[0, 1]$ ghép lại thành một tích phân trên $[0, N]$. Đặt $u = y + \frac{kN}{2}$:
$$ c_k = \int_0^N e\Big( \frac{u^2}{N} - ku \Big) du = e\Big( - \frac{k^2 N}{4} \Big) \int_{-kN/2}^{N - kN/2} e\Big( \frac{y^2}{N} \Big) dy . $$ {#eq:anch-gauss-coefficient}
Với $k$ chẵn, thừa số đứng trước tích phân bằng $1$. Với $k$ lẻ, nó bằng $i^{-N}$, vì $k^2 \equiv 1 \pmod 4$.

*Bước 3: tổng.* Khi $k$ chạy qua các số nguyên chẵn, các khoảng trong @eq:anch-gauss-coefficient phủ đường thẳng đúng một lần, và với các số nguyên lẻ cũng vậy. Tích phân $J = \int_{-\infty}^\infty e(u^2) \, du$ hội tụ, vì với $0 < A < B$, phép lấy tích phân từng phần cho $\int_A^B e(u^2) \, du = O(\frac1A)$ với một hằng số tuyệt đối. Với $y = \sqrt N \, u$, ta được $f(0) = (1 + i^{-N}) \sqrt N \, J$. Khi $N = 1$, vế trái là $e(0) = 1$. Vậy $J = \frac{1}{1 - i}$.
:::

::: corollary cor:anch-real-gauss (Tổng Gauss của một đặc trưng thực)
Với mỗi biệt thức cơ bản $D$, ta có $g(\chi_D) = \sqrt D$ nếu $D > 0$, và $g(\chi_D) = i \sqrt{|D|}$ nếu $D < 0$.
:::

::: proof
Trước hết giả sử $D$ là một biệt thức nguyên tố. Với một số nguyên tố lẻ $p$, đồng dư thức $n^2 \equiv r \pmod p$ có $1 + \big( \frac rp \big)$ nghiệm. Vậy
$$ \sum_{n = 0}^{p - 1} e\Big( \frac{n^2}{p} \Big) = \sum_{r = 0}^{p - 1} \Big( 1 + \Big( \frac rp \Big) \Big) e\Big( \frac rp \Big) = g(\chi_{p^*}) , $$
và @thm:anch-quadratic-gauss cho $\sqrt p$ khi $p^* > 0$ và $i \sqrt p$ khi $p^* < 0$. Với $-4$, $8$ và $-8$, các tổng là $2i$, $4 \cos \frac\pi4 = 2 \sqrt2$ và $4i \sin \frac\pi4 = 2 \sqrt2 \, i$. Bây giờ giả sử công thức đúng với $D_1$, và $D = D_1 p^*$ với $p \nmid D_1$. Theo @lem:anch-gauss-product và @thm:anch-real-characters, $g(\chi_D)$ bằng $g(\chi_{D_1}) g(\chi_{p^*})$ nhân với $\big( \frac{D_1}{p} \big) \big( \frac{|D_1|}{p} \big)$. Thừa số này bằng $1$ nếu $D_1 > 0$. Nếu $D_1 < 0$, nó là $\big( \frac{-1}{p} \big)$, tức là dấu của $p^*$. Vậy nó bằng $-1$ khi và chỉ khi $D_1$ và $p^*$ đều âm, và khi đó nó bù cho thừa số $i^2 = -1$. Bằng những bước như vậy, ta đi được từ một biệt thức nguyên tố tới mỗi $D$, miễn là ta bắt đầu với biệt thức nguyên tố chẵn khi $D$ có một thừa số như thế.
:::

## Tổng trên một khoảng

Tổng $\sum \chi(n)$ trên một khoảng lớn cỡ nào? Cận trong @eq:anch-trivial-sum là $q$. Bảng cho giá trị lớn nhất của $\big| \sum_{n \le x} \big( \frac np \big) \big|$ với một vài số nguyên tố $p$.

| $p$ | $101$ | $1009$ | $10007$ | $100003$ | $1000003$ |
|---|---|---|---|---|---|
| tổng lớn nhất | $7$ | $18$ | $130$ | $263$ | $756$ |
| $\sqrt p$ | $10.0$ | $31.8$ | $100.0$ | $316.2$ | $1000.0$ |

Các tổng có độ lớn cỡ $\sqrt p$ (@fig:anch-polya-vinogradov). **Bất đẳng thức Pólya-Vinogradov** cho một cận gần như vậy.

::: theorem thm:anch-polya-vinogradov (Bất đẳng thức Pólya-Vinogradov)
Cho $\chi$ là một đặc trưng modulo $q$ với $\chi \neq \chi_0$. Khi đó với mọi số nguyên $M$ và $N \ge 0$
$$ \Big| \sum_{M < n \le M + N} \chi(n) \Big| < 2 \sqrt q \, \log q . $$ {#eq:anch-polya-vinogradov}
Nếu $\chi$ nguyên thủy, có thể bỏ thừa số $2$.
:::

::: proof
*Bước 1: cấp số nhân.* Giả sử $\chi$ nguyên thủy, và gọi $S$ là tổng. Theo @eq:anch-chi-expansion và $|g(\bar\chi)| = \sqrt q$,
$$ |S| \le \frac{1}{\sqrt q} \sum_{a = 1}^{q - 1} \Big| \sum_{M < n \le M + N} e\Big( \frac{an}{q} \Big) \Big| \le \frac{1}{\sqrt q} \sum_{a = 1}^{q - 1} \frac{1}{\sin(\pi a/q)} , $$ {#eq:anch-pv-first}
vì tổng theo $n$ có giá trị tuyệt đối không vượt quá $\frac{2}{|1 - e(a/q)|} = \frac{1}{\sin(\pi a/q)}$.

*Bước 2: một tích phân.* Hàm $\frac{1}{\sin \pi x}$ lồi trên $(0, 1)$. Vậy giá trị của nó tại $\frac aq$ không vượt quá giá trị trung bình của nó trên khoảng có độ dài $\frac1q$ và nhận điểm này làm trung điểm. Nguyên hàm của hàm này là $\frac1\pi \log \tan \frac{\pi x}{2}$, nên
$$ \sum_{a = 1}^{q - 1} \frac{1}{\sin(\pi a/q)} \le q \int_{1/2q}^{1 - 1/2q} \frac{dx}{\sin \pi x} = \frac{2q}{\pi} \log \cot \frac{\pi}{4q} < \frac{2q}{\pi} \log \frac{4q}{\pi} , $$
vì $\cot y < \frac1y$ với $0 < y < \frac\pi2$. Vậy
$$ |S| < \frac{2}{\pi} \sqrt q \, \log \frac{4q}{\pi} . $$ {#eq:anch-pv-sharp}
Cận này nhỏ hơn $\sqrt q \, \log q$, vì $\frac2\pi \log \frac4\pi < 0.154$ và $(1 - \frac2\pi) \log q > 0.25$ với $q \ge 2$.

*Bước 3: các đặc trưng khác.* Giả sử đặc trưng nguyên thủy $\chi^*$ modulo $f$ cảm sinh $\chi$. Vì $\chi \neq \chi_0$, ta có $f > 1$. Gọi $r$ là tích của các số nguyên tố là ước của $q$ nhưng không là ước của $f$. Khi đó $\chi(n) = \chi^*(n)$ nếu $\gcd(n, r) = 1$, và $\chi(n) = 0$ trong các trường hợp khác. Theo @prop:arf-mobius-sum,
$$ \sum_{M < n \le M + N} \chi(n) = \sum_{e \mid r} \mu(e) \chi^*(e) \sum_{M/e < m \le (M + N)/e} \chi^*(m) . $$
Có $2^{\omega(r)}$ ước $e$, trong đó $\omega(r)$ là số các ước nguyên tố của $r$, và Bước 2 cho một cận của mỗi tổng bên trong. Hơn nữa $\frac{2^{\omega(r)}}{\sqrt r} = \prod_{p \mid r} \frac{2}{\sqrt p} \le \frac{2}{\sqrt2} \cdot \frac{2}{\sqrt3} < 2$, vì các thừa số với $p \ge 5$ nhỏ hơn $1$. Vậy tổng nhỏ hơn $2 \sqrt r \sqrt f \log f \le 2 \sqrt q \log q$, vì $rf$ là ước của $q$.
:::

::: figure fig:anch-polya-vinogradov {fig=t3-anch-polya-vinogradov width=0.95}
Các tổng $\sum_{n \le x} \big( \frac{n}{1009} \big)$ với $0 \le x \le 1009$, với hai thang đo khác nhau. Bên trái: các đường nét đứt nằm tại $\pm\sqrt{1009} = \pm 31.8$, và giá trị tuyệt đối lớn nhất là $18$. Bên phải: các đường chấm chấm nằm tại $\pm\sqrt q \log q = \pm 219.7$.
:::

Cận này chỉ cho thông tin về một khoảng có độ dài $N$ khi $N > \sqrt q \log q$. Với $q = 100003$, cận là $3640.8$, còn giá trị đúng là $263$. Thừa số $\log q$ có lẽ quá lớn, nhưng với $\chi$ nguyên thủy, có một tổng riêng đạt tới $\frac{\sqrt q}{2\pi}$ (@exr:anch-lower-sum).

::: check chk:anch-gauss-sums
1. Gọi $\chi$ là đặc trưng nguyên thủy modulo $12$. Tìm $g(\chi)$ mà không cộng bốn số phức.
2. Giả sử $\chi$ nguyên thủy modulo $q$ với $\chi(-1) = -1$. Chứng tỏ rằng $\sum_a \chi(a) \cos \frac{2\pi a}{q} = 0$.
:::
