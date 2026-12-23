---
title: "Lời giải"
source: content/T3-analytic-number-theory/09-exponential-sums/solutions.md
source_hash: "3beede97"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anex-opening
1. Các số hạng $i, -1, -i, 1$ lặp lại, và một khối gồm bốn số hạng có tổng bằng 0. Với $N = 100$, tổng bằng 0. Với $N = 102$, tổng là $i - 1$, có độ lớn $\sqrt2$.
2. Không. Trung bình của $|S(\alpha)|^2$ là $N \ge 2$, nên $|S(\alpha)|^2 \ge 2$ với một $\alpha$ nào đó.
:::

::: answer chk:anex-slow
1. Cận là $\min(1000, \frac{1}{0.02}) = 50$.
2. Định lý cho $\cot \frac{\pi\lambda}{2}$, tức là khoảng $\frac{2}{\pi\lambda} = \frac{0.64}{\lambda}$ với $\lambda$ nhỏ. Tổng của cấp số nhân cho $\frac{0.5}{\lambda}$, tốt hơn theo thừa số $\frac4\pi$.
:::

::: answer chk:anex-weyl
1. Biểu thức trong ngoặc vào khoảng $\frac{3}{985}$, nên cận là $985 \cdot \sqrt{\frac{3}{985}} = \sqrt{3 \cdot 985} = 54.4$.
2. Với $q$ nhỏ, tới một lũy thừa nhỏ của $N$, và với $q$ gần $N^k$ hoặc lớn hơn.
:::

::: answer chk:anex-van-der-corput
1. Ở đây $f'' = \lambda = 0.01$ và $R = 1$. Cận là $3 \cdot 1000 \cdot 0.1 + \frac{6}{0.1} = 360$.
2. Các hiệu có đạo hàm với độ lớn $h\lambda$, trong đó $h$ chạy tới $H$. Ta dùng cận cho mọi $h$ này, và $h\lambda$ không nhất thiết nhỏ.
:::

::: answer chk:anex-uses
1. Với $N$ có độ lớn $t^{2/3}$. Ở đó $t^{1/2} N^{-1/2} = t^{1/6}$, và cả $N^{1/2} t^{-1/6} = t^{1/6}$.
2. Ở đây $u = 5.5$, nên $k = 7$. Bổ đề bớt được thừa số $N^{2^{-7.5}} = N^{0.0055}$.
:::

::: answer chk:anex-vaughan
1. Số hạng thứ nhất bằng 0. Số hạng thứ hai là $\log 6 - \log 3 = \log 2$, từ $d = 1$ và $d = 2$. Số hạng thứ ba là $-\Lambda(2) \mu(1) = -\log 2$. Số hạng thứ tư bằng 0, vì không có $mk = 6$ nào với $m > 2$ và $k > 2$. Tổng là $0 = \Lambda(6)$.
2. Số $M + \frac NM$ nhỏ nhất khi $M = \sqrt N$.
:::

::: answer chk:anex-primes
1. Không có gì mới: cận là $O(N \log^4 N)$, kém hơn cận tầm thường.
2. Bước 3, vì @lem:anex-small-q dùng @thm:ansg-siegel-walfisz.
:::

::: answer chk:anex-complete
1. Các nghịch đảo của 1, 2, 3, 4 là 1, 3, 2, 4. Vậy tổng là $e(\frac25) + 1 + 1 + e(\frac85) = 2 + 2 \cos \frac{4\pi}{5} = 0.382$.
2. Đó là tổng của $e(\frac{n^2 + hn}{q})$. Việc bổ sung thành bình phương biến nó thành một tổng Gauss bậc hai nhân với một thừa số có giá trị tuyệt đối 1. Vậy độ lớn của nó là $\sqrt q$.
:::

::: answer chk:anex-computing
1. Sai số không vượt quá $10^{16} \cdot 2^{-64} = 5.4 \cdot 10^{-4}$. Như vậy là đủ cho ba chữ số của pha. Để có nhiều chữ số hơn, ta cần một tích 128 bit.
2. Bốn phần cộng lại phải bằng tổng tính trực tiếp, với mọi cách chọn $U$ và $V$. Hơn nữa, các phần tại từng $n$ riêng lẻ cộng lại phải bằng $\Lambda(n)$.
:::

## Bài tập

::: solution exr:anex-root-of-unity
Công thức trong chứng minh của @lem:anex-geometric cho $|\frac{e(N/q) - 1}{e(1/q) - 1}| = \frac{|\sin(\pi N/q)|}{\sin(\pi/q)}$. Số này bằng 0 khi và chỉ khi $q \mid N$. Với $q$ chẵn, giá trị lớn nhất là $\frac{1}{\sin(\pi/q)}$, đạt tại $N = \frac q2$. Vậy với $q = 2$, cận của bổ đề đạt được.
:::

::: solution exr:anex-distance-period
Các số $an$ chạy qua mọi lớp modulo $q$, nên tổng là $\sum_{r \bmod q} \lVert \frac rq \rVert$. Với $q$ lẻ, đặt $m = \frac{q - 1}{2}$. Tổng là $2 \sum_{r \le m} \frac rq = \frac{m(m + 1)}{q} = \frac{q^2 - 1}{4q}$. Với $q$ chẵn, lớp $\frac q2$ cho $\frac12$, và các lớp khác cho $\frac{1}{q} (\frac q2 - 1) \frac q2 = \frac q4 - \frac12$.
:::

::: solution exr:anex-real
Phép thế $x \to -x$ đưa $\bar x$ tới $-\bar x$. Nó hoán vị các số hạng và biến tổng thành liên hợp phức của chính nó. Phép thế $x \to \bar x$ đổi chỗ $a$ và $b$.
:::

::: solution exr:anex-near-half
Ở đây $\lVert f'(x) \rVert \ge \frac14$. Theo @thm:anex-kusmin-landau, cận là $\cot \frac\pi8 = 1 + \sqrt2$. Với $f' = \frac12$, các số hạng đổi dấu ở mỗi bước, và tổng có độ lớn 0 hoặc 1.
:::

::: solution exr:anex-weyl-two
Như trong chứng minh của @lem:anex-differencing, $|S|^2 = \sum_{|h| < N} S_h$, và $S_h$ là một tổng của $e(2hn\alpha)$, sai khác một thừa số hằng. Vậy $|S|^2 \le N + 2 \sum_{h < N} \min(N, \frac{1}{2 \lVert 2h\alpha \rVert})$. Các số $m = 2h$ khác nhau và không vượt quá $2N$. Theo @lem:anex-sum-minima (a) với $M = 2N$
$$ |S|^2 \le N + 2 \Big( \frac{2N}{q} + 1 \Big) (3N + q \log 8q) = \frac{12 N^2}{q} + 7N + (4N + 2q) \log 8q . $$
Vì $\log 8q > 2$, ta có $7N \le 4N \log 8q$, và khẳng định được suy ra.
:::

::: solution exr:anex-squares-rate
1. Như trong lời giải trước, $|S_k|^2 \le N + 2 \sum_{h < N} \min(N, \frac{1}{2 \lVert 2hk\alpha \rVert})$. Cộng theo $k \le H$ và đặt $m = 2hk \le 2HN$. Mỗi $m$ đến từ nhiều nhất $\tau(m) = O_\varepsilon((HN)^\varepsilon)$ cặp $(h, k)$. Theo @lem:anex-sum-minima (a), tổng theo $m$ không vượt quá $(\frac{2HN}{q} + 1)(3N + q \log 8q)$. Số này là $O_\varepsilon(q^\varepsilon (\frac{HN^2}{q} + HN + q))$.
2. Các phân số hội tụ của $\sqrt2$ có các mẫu số $1, 2, 5, 12, \dots$, và mỗi mẫu số nhỏ hơn ba lần mẫu số đứng ngay trước nó. Vậy có một mẫu số thỏa mãn $N \le q \le 3N$. Theo phần 1 và bất đẳng thức Cauchy-Schwarz, $\sum_{k \le H} |S_k| = O_\varepsilon((HN)^\varepsilon H \sqrt N)$ với mọi $H \ge 1$.

Với $0 \le c < d \le 1$, hàm chỉ thị của điều kiện $c \le \{x\} < d$ là $d - c + b(x - d) - b(x - c)$. Bạn hãy kiểm tra ba phần của $[0, 1)$. Áp dụng @eq:anex-sawtooth-sum với $K = N$ cho các số $n^2 \sqrt2 - d$ và $n^2 \sqrt2 - c$. Phép tịnh tiến không làm thay đổi $|S_k|$. Vậy sai số không vượt quá $2 + 2 \sum_k \min(\frac1k, \frac{N}{k^2}) |S_k|$. Khối $H < k \le 2H$ cho $O_\varepsilon((HN)^\varepsilon \sqrt N \min(1, \frac NH))$. Cộng theo $H = 1, 2, 4, \dots$ Ta được $O_\varepsilon(N^{1/2 + 3\varepsilon})$.
:::

::: solution exr:anex-heilbronn
Cận sẽ không phụ thuộc vào $\alpha$, và một số hữu tỉ $\alpha$ là giới hạn của các số vô tỉ. Vậy cho $\alpha$ là số vô tỉ. Cho $\varepsilon < \frac12$, cho $N$ lớn, $K = \lfloor N^{1/2 - \varepsilon} \rfloor$ và $Q = \lfloor N^{3/2} \rfloor$. Theo @prop:cfr-dirichlet, có một phân số tối giản $\frac aq$ với $q \le Q$ và $|\alpha - \frac aq| < \frac{1}{qQ}$.

*Trường hợp $q \le N$.* Lấy $n = q$. Khi đó $\lVert q^2\alpha \rVert \le q^2 |\alpha - \frac aq| < \frac qQ \le 2 N^{-1/2}$.

*Trường hợp $q > N$.* Giả sử $\lVert n^2\alpha \rVert \ge \frac1K$ với mọi $n \le N$. Hàm $\max(0, 1 - K \lVert x \rVert)$ có trung bình $\frac1K$, và với $k \neq 0$, các hệ số Fourier của nó nằm giữa 0 và $\min(\frac1K, \frac{K}{k^2})$. Hàm này bằng 0 tại mọi $n^2\alpha$. Cộng theo $n$:
$$ \frac NK \le 2 \sum_{k \ge 1} \min\Big( \frac1K, \frac{K}{k^2} \Big) |S_k| . $$
Theo @exr:anex-squares-rate với $N < q \le N^{3/2}$, ta có $\sum_{k \le H} |S_k| = O_\eta((HN)^\eta (H \sqrt N + \sqrt H \, N^{3/4}))$ với mỗi $\eta > 0$. Cắt tổng theo $k$ thành các khối. Vế phải là $O_\eta(N^{3\eta} (\sqrt N + K^{-1/2} N^{3/4})) = O_\eta(N^{1/2 + \varepsilon/2 + 3\eta})$. Nhưng $\frac NK \ge N^{1/2 + \varepsilon}$. Với $\eta = \frac{\varepsilon}{12}$ và $N$ lớn, điều này không thể xảy ra.
:::

::: solution exr:anex-difference-theorem
Cho $k \neq 0$ là một số nguyên và $z_n = e(k x_n)$ với $n \le N$. Theo @lem:anex-van-der-corput, sau khi chia cho $N^2$,
$$ \Big|\frac1N \sum_{n \le N} e(k x_n) \Big|^2 \le \frac{N + H - 1}{HN} \Big( 1 + 2 \sum_{h = 1}^{H - 1} \Big|\frac1N \sum_{n \le N - h} e(k(x_{n + h} - x_n)) \Big| \Big) . $$
Với $H$ cố định và $N \to \infty$, các trung bình bên trong dần tới 0 theo @lem:anex-weyl-criterion. Vậy giới hạn trên của vế trái không vượt quá $\frac1H$, với mọi $H$. Do đó nó bằng 0, và cũng bổ đề ấy cho khẳng định.
:::

::: solution exr:anex-zeta-block
Dùng @thm:anex-second-derivative với $f(u) = \frac{t}{2\pi} \log u$, $R = 4$ và $\lambda = \frac{t}{8\pi N^2}$. Hai số hạng là $12 N \sqrt\lambda = \frac{12}{\sqrt{8\pi}} \sqrt t \le 2.4 \sqrt t$ và $\frac{6}{\sqrt\lambda} = 6 \sqrt{8\pi} \, \frac{N}{\sqrt t} \le 30.1 \frac{N}{\sqrt t}$. Cận này tốt hơn $N$ nếu $N$ lớn hơn một hằng số nhân với $\sqrt t$ và $t$ lớn. Với $N \ge \frac t\pi$, @ex:anex-log-phase cho $\frac{8N}{t}$, nhỏ hơn nhiều.
:::

::: solution exr:anex-mobius-sum
Cho $q \le N$, vì cận này là tầm thường với $q > N$. Đặt $\ell = \log 8N$. Trong @eq:anex-vaughan-mobius, hai số hạng đầu cho $O(N^{1/3})$.

Tổng thứ ba có các hệ số $a_r = \sum_{md = r} \mu(m) \mu(d)$ với $m \le U$ và $d \le V$. Vậy $|a_r| \le \tau(r)$ và $r \le N^{2/3}$. Với $r \le D = N^{1/3}$, dùng @lem:anex-geometric và bất đẳng thức Cauchy-Schwarz:
$$ \sum_{r \le D} \tau(r) \min\Big( \frac Nr, \frac{1}{2 \lVert r\alpha \rVert} \Big) \le \Big( N \sum_{r \le D} \frac{\tau(r)^2}{r} \Big)^{1/2} \Big( \sum_{r \le D} \min\Big( \frac Nr, \frac{1}{2 \lVert r\alpha \rVert} \Big) \Big)^{1/2} . $$
Vì $\tau(r)^2 \le \tau_4(r)$, tổng thứ nhất không vượt quá $(1 + \log D)^4$. Theo @lem:anex-sum-minima (b), tích này là $O((\frac{N}{\sqrt q} + N^{2/3} + \sqrt{Nq}) \ell^{5/2})$.

Các số hạng với $N^{1/3} < r \le N^{2/3}$ tạo thành một tổng loại II có các hệ số $a_r$ và 1. Tổng thứ tư thuộc loại II với $N^{1/3} \le M \le 2N^{2/3}$, và các hệ số của nó không vượt quá 1 và $\tau(k)$. Trong cả hai trường hợp, tích của các tổng bình phương là $O(N \ell^3)$ đối với một khối. Theo @lem:anex-type-two, một khối là $O((\frac{N}{\sqrt q} + N^{5/6} + \sqrt{Nq}) \ell^2)$. Có $O(\ell)$ khối.
:::

::: solution exr:anex-last-digit
Số $\frac{1}{10} \sum_{j = 0}^9 e(\frac{j(p - 3)}{10})$ bằng 1 nếu $p$ có chữ số cuối là 3, và bằng 0 nếu không. Vậy với $h \neq 0$
$$ \sum_{\substack{p \le N \\ p \equiv 3 \bmod 10}} e(hp\alpha) = \frac{1}{10} \sum_{j = 0}^9 e(-\tfrac{3j}{10}) \sum_{p \le N} e\Big( p \Big( h\alpha + \frac{j}{10} \Big) \Big) . $$
Mỗi số $h\alpha + \frac{j}{10}$ là vô tỉ. Theo chứng minh của @thm:anex-alpha-p, mỗi tổng bên trong là $o(\frac{N}{\log N})$. Theo @thm:ansg-siegel-walfisz với $q = 10$, có khoảng $\frac{N}{4 \log N}$ số nguyên tố như vậy không vượt quá $N$. Vậy các trung bình dần tới 0, và @lem:anex-weyl-criterion cho khẳng định.
:::

::: solution exr:anex-small-inverses
Với mỗi $n \le N$, có một lớp $\bar n$, và ta đếm các $n$ có $\bar n \in \{1, \dots, M\}$ modulo $p$. Hàm chỉ thị này là $\frac1p \sum_{h \bmod p} c_h \, e(\frac{h \bar n}{p})$ với $c_h = \sum_{m \le M} e(-\frac{hm}{p})$. Vậy $c_0 = M$, và $|c_h| \le \frac{p}{2|h|}$ với $1 \le |h| < \frac p2$. Lớp $h = 0$ cho $\frac{MN}{p}$. Theo @ex:anex-inverses, mỗi lớp khác cho nhiều nhất $\frac{1}{2|h|} \cdot O(p^{3/4} \log p)$. Cộng theo $h$.

Chứng minh này cũng dùng được cho $mn \equiv b \pmod p$ với $p \nmid b$. Vậy nếu $M = N$ lớn hơn một hằng số nhân với $p^{7/8} \log p$, thì mỗi lớp như vậy chứa một tích của hai số không vượt quá $N$.
:::

::: solution exr:anex-zeta-one
Đặt $L = \log t$, $v = \log L$, và cho $t$ lớn. Theo @lem:anzf-approximation với $x = t$, ta có $\zeta(1 + it) = \sum_{n \le t} n^{-1 - it} + O(1)$. Các số hạng với $n \le 2 t^{1/v}$ cho nhiều nhất $\frac Lv + O(1)$. Các $n$ khác nằm trong $O(L)$ khối với $N = t^{1/u}$ và $1 \le u \le v$. Theo phép lấy tổng từng phần và @lem:anex-dyadic-power, một khối như vậy không vượt quá $52 N^{-2^{-u - 2}} = 52 \exp(-\frac Lu 2^{-u - 2})$. Ở đây $2^{-u} \ge e^{-0.7 v} = L^{-0.7}$. Vậy khối này không vượt quá $52 \exp(-\frac{L^{0.3}}{4v})$, và tất cả các khối cộng lại là $O(1)$.
:::

::: solution exr:anex-piltz
Cho $M = \lfloor x^{2/5} \rfloor$ và $y = \frac xM$, nên $y$ có độ lớn $x^{3/5}$. Đặt $T(u) = \sum_{n \le u} \tau(n) = u (\log u + 2\gamma - 1) + O(u^{1/3} \log 2u)$ với $u \ge 1$. Đếm các cặp $(m, k)$ với $mk \le x$, mỗi cặp có trọng số $\tau(k)$. Ta có $m \le M$, hoặc $k \le y$, hoặc cả hai. Vậy
$$ \sum_{n \le x} \tau_3(n) = \sum_{m \le M} T\Big( \frac xm \Big) + \sum_{k \le y} \tau(k) \Big\lfloor \frac xk \Big\rfloor - M \, T(y) . $$
Mọi sai số đều là $O(x^{3/5} \log x)$:

- trong tổng thứ nhất, sai số là $x^{1/3} \log x \sum_{m \le M} m^{-1/3} = O(x^{1/3} M^{2/3} \log x)$;
- trong tổng thứ hai, sai số không vượt quá $T(y)$, nếu ta bỏ dấu phần nguyên;
- trong số hạng thứ ba, sai số là $M y^{1/3} \log x$, có cùng độ lớn như trong tổng thứ nhất.

Các phần chính là những tổng theo $m \le M$ của $\frac1m$ và $\frac{\log m}{m}$. Chúng bằng $\log M + \gamma + O(\frac1M)$ và $\frac12 \log^2 M + c_1 + O(\frac{\log 2M}{M})$ với một hằng số $c_1$. Theo phép lấy tổng từng phần, $\sum_{k \le y} \frac{\tau(k)}{k} = \frac{T(y)}{y} + \int_1^y \frac{T(u)}{u^2} du = \frac12 \log^2 y + 2\gamma \log y + c_2 + O(y^{-2/3} \log 2y)$. Các sai số, sau khi nhân với $x \log x$, $x$ và $x$, lại là $O(x^{3/5} \log x)$.

Đặt $\ell = \log x$ và $\mu = \log M$, nên $\log y = \ell - \mu$. Các phần chính, sau khi chia cho $x$, là $(\ell + 2\gamma - 1)(\mu + \gamma) - \frac12 \mu^2$, $\frac12 (\ell - \mu)^2 + 2\gamma (\ell - \mu)$ và $-(\ell - \mu)$, sai khác các hằng số. Mọi số hạng chứa $\mu$ đều triệt tiêu. Vậy $P(\ell) = \frac12 \ell^2 + (3\gamma - 1) \ell + c$.
:::

::: solution exr:anex-kloosterman-powers
1. Ta có $r \bar r + q \bar q \equiv 1 \pmod{qr}$, vì điều này đúng modulo $q$ và modulo $r$. Vậy $e(\frac{u}{qr}) = e(\frac{\bar r u}{q}) \, e(\frac{\bar q u}{r})$ với mọi số nguyên $u$. Lấy $u = ax + b\bar x$. Theo định lý phần dư Trung Hoa, các lớp $x$ modulo $qr$ có $\gcd(x, qr) = 1$ là các cặp gồm một lớp như vậy modulo $q$ và một lớp như vậy modulo $r$. Vậy tổng bằng tích đó.
2. Viết $x = u + p^m s$. Ở đây $u$ chạy qua các đại diện của các lớp modulo $p^m$ có $p \nmid u$, và $s$ chạy qua các lớp modulo $p^m$. Khi đó $\bar x \equiv \bar u - \bar u^2 p^m s \pmod{p^{2m}}$, và ta thấy điều này khi nhân với $x$. Tổng theo $s$ của $e(\frac{(a - b \bar u^2) s}{p^m})$ bằng $p^m$ nếu $a u^2 \equiv b \pmod{p^m}$, và bằng 0 nếu không. Với $p$ lẻ và $p \nmid ab$, đồng dư thức này có nhiều nhất hai nghiệm $u$. Vậy $|S(a, b; q)| \le 2 p^m$.
:::

::: solution exr:anex-exponent-pairs
1. Số mũ là $\frac{33}{100}$, nhỏ hơn $\frac13$ một chút.
2. Hiệu $f(n + h) - f(n)$ có đạo hàm với độ lớn $\frac{hD}{N}$. Vậy @eq:anex-difference-step chặn $|S|^2$ bởi một hằng số nhân với $\frac{N^2}{H} + N (\frac{HD}{N})^\kappa N^\lambda$. Hai số hạng này bằng nhau khi $H^{\kappa + 1} = N^{1 + \kappa - \lambda} D^{-\kappa}$. Điều này cho $|S| = O(D^{\frac{\kappa}{2\kappa + 2}} N^{\frac{\kappa + \lambda + 1}{2\kappa + 2}})$.
3. Từ $(0, 1)$, quá trình thứ hai cho $(\frac12, \frac12)$. Đây là số hạng thứ nhất trong @thm:anex-second-derivative. Sau đó quá trình thứ nhất cho $(\frac16, \frac23)$, số hạng thứ nhất trong @thm:anex-third-derivative. Với $\zeta(\frac12 + it)$, ta có $D = \frac tN$, và nhờ phương trình hàm ta chỉ cần $N \le \sqrt t$. Số mũ là $\frac{\kappa + \lambda}{2} - \frac14$ nếu $\lambda \ge \kappa + \frac12$. Vậy $(0, 1)$ cho $\frac14$, và $(\frac16, \frac23)$ cho $\frac16$. Nhiều bước hơn cho các số mũ nhỏ hơn, chẳng hạn $\frac{27}{164} = 0.1646$ từ $(\frac{11}{82}, \frac{57}{82})$.
:::

::: solution exr:anex-discrepancy
Có 78498 số nguyên tố, và $78498^{-1/2} = 0.0036$. Sắp xếp các số $\{p\alpha\}$ thành $y_1 \le \dots \le y_n$. Hiệu lớn nhất là $\frac1n + \max_i(\frac in - y_i) - \min_i(\frac in - y_i)$. Các hàm `PrimePoints` và `Discrepancy` trong `examples/T3/exponential/sums.go` cho 0.0040, 0.0025 và 0.0030 ứng với ba số này. Vậy các bội của số nguyên tố trải đều gần như các điểm ngẫu nhiên.
:::

::: solution exr:anex-lean
Trong Lean, số `1 / 0` bằng 0. Vì vậy ta phát biểu cận thứ hai dưới dạng một tích, $2 \lVert \alpha \rVert \cdot |S| \le 1$, và nó cũng đúng khi $\alpha$ là số nguyên. Các số hạng $e(n\alpha)$ là các lũy thừa của $z = e(\alpha)$. Các bước `h1`, `h2` và `h3` là công thức cho $|z - 1|$, cận cho hàm sin và cận cho $|z^N - 1|$.

```lean
import Mathlib

open Finset

/-- The geometric sum with the phase `n * α`. The number `|α - round α|` is `‖α‖`. -/
theorem geometric_sum_bound (α : ℝ) (N : ℕ) :
    ‖∑ n ∈ range N, Complex.exp (Complex.I * (2 * Real.pi * α : ℝ)) ^ n‖ ≤ N ∧
    2 * |α - round α| *
      ‖∑ n ∈ range N, Complex.exp (Complex.I * (2 * Real.pi * α : ℝ)) ^ n‖ ≤ 1 := by
  set z := Complex.exp (Complex.I * (2 * Real.pi * α : ℝ)) with hz
  have hz1 : ‖z‖ = 1 := Complex.norm_exp_I_mul_ofReal _
  constructor
  · calc _ ≤ ∑ n ∈ range N, ‖z ^ n‖ := norm_sum_le _ _
      _ = N := by simp [hz1]
  · -- the distance from `z` to 1
    have h1 : ‖z - 1‖ = 2 * |Real.sin (Real.pi * (α - round α))| := by
      rw [hz, Complex.norm_exp_I_mul_ofReal_sub_one, mul_sub, mul_comm Real.pi (round α : ℝ),
        Real.sin_sub_int_mul_pi, abs_mul, abs_neg_one_zpow, one_mul]
      rw [show 2 * Real.pi * α / 2 = Real.pi * α by ring]
      simp
    have h2 : 2 * |α - round α| ≤ |Real.sin (Real.pi * (α - round α))| := by
      have hr : |Real.pi * (α - round α)| ≤ Real.pi / 2 := by
        rw [abs_mul, abs_of_pos Real.pi_pos]
        nlinarith [abs_sub_round α, Real.pi_pos]
      have := Real.mul_abs_le_abs_sin hr
      rwa [abs_mul, abs_of_pos Real.pi_pos, ← mul_assoc,
        div_mul_cancel₀ _ Real.pi_ne_zero] at this
    have h3 : ‖∑ n ∈ range N, z ^ n‖ * ‖z - 1‖ ≤ 2 := by
      rw [← norm_mul, geom_sum_mul]
      calc ‖z ^ N - 1‖ ≤ ‖z ^ N‖ + ‖(1 : ℂ)‖ := norm_sub_le _ _
        _ = 2 := by simp [hz1]; norm_num
    rw [h1] at h3
    nlinarith [norm_nonneg (∑ n ∈ range N, z ^ n)]
```
:::
