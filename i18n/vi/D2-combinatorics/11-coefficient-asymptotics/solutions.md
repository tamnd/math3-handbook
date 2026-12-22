---
title: Lời giải
source: content/D2-combinatorics/11-coefficient-asymptotics/solutions.md
source_hash: "7858bd57"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:acf-exponential-growth
1. Các tốc độ tăng là 3, $27/4$ và 5. Với $\binom{3n}{n}$, các tỉ số là $\frac{(3n + 3)(3n + 2)(3n + 1)}{(n + 1)(2n + 2)(2n + 1)} \to 27/4$. Với dãy thứ ba, điều kiện 2 của @def:acf-growth-rate chỉ cần vô hạn giá trị $n$.
2. $3 - 15/(2n) = 3\bigl(1 - \frac{5}{2n}\bigr)$, nên $K = 3$ và $\beta = -5/2$.
3. $1 - x - 2x^2 = (1 - 2x)(1 + x)$ có các nghiệm $1/2$ và $-1$, nên tốc độ tăng là 2. Các nghiệm của $4 + x^2$ là $\pm 2i$, nên tốc độ tăng là $1/2$.
:::

::: answer chk:acf-radius-link
1. Các tốc độ tăng là 4 và 0, nên các bán kính là $1/4$ và $\infty$.
2. Tại các nghiệm $(-1 \pm \sqrt5)/2$ của $1 - z - z^2$. Nghiệm gần hơn là $1/\varphi \approx 0.618$, nên $R = 1/\varphi$ và tốc độ tăng là $\varphi$.
3. Các hệ số không âm, hàm hữu hạn với $0 \le r < 1$ và dần tới $\infty$ khi $r \to 1$. Vậy $R = 1$.
:::

::: answer chk:acf-poles
1. Với hàm thứ nhất, $\rho = 1/2$ là nghiệm đơn, với $Q_1(1/2) = (1 - 1/2)^2 = 1/4$, nên $a_n \sim 4 \cdot 2^n$. Giá trị chính xác là $2^{n+2} - n - 3$. Với hàm thứ hai, $m = 2$ và $Q_1 = 1$, nên $a_n \sim n 2^n$; giá trị chính xác là $(n + 1) 2^n$.
2. Chuỗi là $1/(1 - 2x) - 2/(1 - x)$. Nghiệm đơn $1/2$ cho $2^n$, và nghiệm 1 có giá trị tuyệt đối lớn hơn cho số hạng $-2$.
3. Với $1/(1 - x^3)$, ba căn bậc ba của 1 đều là trội. Với hàm thứ hai, chỉ $1/2$ là trội.
:::

::: answer chk:acf-saddle-bound
1. $a(r) = 2nr/(1 + r) = n$ cho $r = 1$, và chặn là $4^n$. Khi $n = 5$ chặn bằng 1024, so với $\binom{10}{5} = 252$.
2. $a(r) = r/(1 - r)$, và điểm yên ngựa là $r = n/(n + 1)$. Chặn là $(n + 1)(1 + 1/n)^n < e(n + 1)$, cho giá trị thật 1.
3. $r_3 \approx 1.05$, và chặn là $6 \, e^{3/r_3 - 1}/r_3^3 \approx 33.2$, so với $B_3 = 5$.
:::

::: answer chk:acf-saddle-point-link
1. $a(r) = b(r) = 2r$, nên $r_n = n/2$ và $b(r_n) = n$. Ước lượng là $e^n/\bigl((n/2)^n \sqrt{2\pi n}\bigr) = 2^n \big/ \bigl(\sqrt{2\pi n}(n/e)^n\bigr)$, bằng $2^n/n!$ theo công thức Stirling.
2. $b(r_5) = 5(1 + r_5) \approx 11.63$, và ước lượng là $120 \, e^{e^{r_5} - 1}/\bigl(r_5^5 \sqrt{2\pi \cdot 11.63}\bigr) \approx 54.4$, so với 52.
3. Ở đây $r_n = n/(n + 1)$ và $b(r_n) = n(n + 1)$, và ước lượng khoảng $e/\sqrt{2\pi} \approx 1.08$, so với $a_n = 1$. Điều kiện 2 không thỏa mãn: các trọng số $r^k(1 - r)$ tạo thành một phân phối hình học, không gần với một phân phối chuẩn.
:::

::: answer chk:acf-singularity-link
1. $\binom{2n}{n} = 4^n [z^n](1 - z)^{-1/2} \sim 4^n/\sqrt{\pi n}$, và $[z^n](1 - z)^{-3/2} \sim n^{1/2}/\Gamma(\tfrac32) = 2\sqrt{n/\pi}$.
2. Các điểm kỳ dị là $1/2$ và $1$, và $1/2$ là trội. Gần $1/2$ thừa số $1/(1 - z)$ dần tới 2, nên các hệ số tương đương tiệm cận với $2 \cdot 2^n \cdot \bigl(-1/(2\sqrt\pi n^{3/2})\bigr) = -2^n/(\sqrt\pi \, n^{3/2})$.
3. $\Gamma(\tfrac12) = -\tfrac12 \Gamma(-\tfrac12)$ cho $\Gamma(-\tfrac12) = -2\sqrt\pi$. Khi đó $\Gamma(-\tfrac32) = \Gamma(-\tfrac12)/(-\tfrac32) = \tfrac43\sqrt\pi$, và $[z^n](1 - z)^{3/2} \sim \frac{3}{4\sqrt\pi} n^{-5/2}$.
:::

::: answer chk:acf-partitions
1. Chặn trên là $e^{\pi\sqrt{20/3}} \approx 3333$, và chặn dưới $e^{2\sqrt{10} - 2\log 10 - 6} \approx 0.014$ là tầm thường. Cả hai đều đúng với $p(10) = 42$.
2. Công thức cho $e^{\pi\sqrt{10/3}}/(20\sqrt3) \approx 8.94$, nên tỉ số khoảng $1.28$.
3. Công thức cho khoảng $2.44 \cdot 10^{31}$, nên $p(1000)$ có 32 chữ số.
:::

## Bài tập

::: solution exr:acf-growth-small
1. 3, vì $3^n/n$ là số hạng lớn hơn và $n^5 2^n = O(2.5^n)$.
2. Các tỉ số dần tới $\frac{4^4}{3^3} = \frac{256}{27}$.
3. 2: $\lvert a_n \rvert \le 2^n$, và $\lvert a_n \rvert = 2^n$ khi $n$ chia hết cho 3.
4. $n!/(2n)! \le 1/n!$ có tốc độ tăng 0. $(n!)^2/(2n)! = 1/\binom{2n}{n}$ nằm giữa $4^{-n}$ và $(2n + 1)4^{-n}$, nên tốc độ tăng của nó là $1/4$.
:::

::: solution exr:acf-dominant-pole
1. $1 - 3x + 2x^2 = (1 - x)(1 - 2x)$, nghiệm trội là $1/2$ với $Q_1(1/2) = 1/2$, nên $a_n \sim 2^{n+1}$. Thật vậy, $a_n = 2^{n+1} - 1$.
2. Các nghiệm là $1/2$ với bội 3 và $-1/3$, và $-1/3$ gần 0 hơn. Nó là nghiệm đơn, với $P(-1/3) = 2/3$ và $Q_1(-1/3) = (5/3)^3$, nên $a_n \sim \frac{18}{125} (-3)^n$. Nghiệm bội ba thua nghiệm đơn gần hơn.
3. Nghiệm 1 có bội 2 và $-1$ có bội 1, nên $a_n \sim n/Q_1(1) = n/2$, với $Q_1(x) = 1 + x$. Số đếm chính xác $\lfloor n/2 \rfloor + 1$ phù hợp.
:::

::: solution exr:acf-factorial-bound
1. Khi $n = 10$, ba chặn là $e^5/5^{10} \approx 1.5 \cdot 10^{-5}$, $e^{10}/10^{10} \approx 2.2 \cdot 10^{-6}$ và $e^{20}/20^{10} \approx 4.7 \cdot 10^{-5}$, so với $1/10! \approx 2.8 \cdot 10^{-7}$. Điểm yên ngựa $r = n$ là tốt nhất.
2. $2^n/n! \le e^{2r}/r^n$, và $a(r) = 2r = n$ cho $r = n/2$ và chặn $(2e/n)^n$.
3. $\binom{m}{n} \le (1 + r)^m / r^n \le e^{mr}/r^n$, và $r = n/m$ cho $e^n (m/n)^n$.
:::

::: solution exr:acf-fibonacci-error
1. $\frac{1}{1 - x - x^2} = \frac{1}{\sqrt5}\Bigl(\frac{\varphi}{1 - \varphi x} - \frac{\psi}{1 - \psi x}\Bigr)$ với $\psi = -1/\varphi$, nên $F_{n+1} = (\varphi^{n+1} - \psi^{n+1})/\sqrt5$, và sai số là $-\psi^{n+1}/\sqrt5 = \pm\varphi^{-n-1}/\sqrt5$.
2. Phương pháp Newton xuất phát từ $x = 0.5$ cho $\rho \approx 0.543689$, nên tốc độ tăng là $1/\rho \approx 1.839287$. Hằng số là $-\rho/\bigl(\rho Q'(\rho)\bigr) = 1/(1 + 2\rho + 3\rho^2) \approx 0.336228$.
3. Số nguyên gần $0.336228 \cdot 1.839287^n$ nhất là số tribonacci với mọi $n \le 30$. Hai nghiệm còn lại của $1 - x - x^2 - x^3$ là liên hợp phức, và tích của ba nghiệm bằng 1, nên giá trị tuyệt đối của chúng là $1/\sqrt\rho \approx 1.3562$. Các số hạng của chúng giảm như $0.7374^n$ và luôn nhỏ hơn $\tfrac12$.
:::

::: solution exr:acf-surjections
1. $k! \, S(n, k) = \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n$, và số hạng $j = 0$ là $k^n$. Các số hạng khác là $O\bigl((k - 1)^n\bigr)$.
2. Hàm $2 + z - e^z$ bằng 0 tại $\rho$, và đạo hàm của nó tại đó là $1 - e^\rho = -(1 + \rho)$, khác 0. Các không điểm khác là một không điểm thực gần $-1.84$ và các không điểm phức có giá trị tuyệt đối ít nhất $7.64$, mà phương pháp Newton tìm được. Vậy cực điểm tại $\rho$ là đơn và trội, với $(1 - z/\rho)A(z) \to 1/\bigl(\rho(1 + \rho)\bigr)$, và @thm:acf-meromorphic cho $a_n/n! \sim 1/\bigl((1 + \rho)\rho^{n+1}\bigr)$.
3. Tỉ số của công thức với số đếm bằng $1.174$ khi $n = 5$, $0.986$ khi $n = 10$ và $0.99988$ khi $n = 20$.
:::

::: solution exr:acf-no-short-cycles
1. Theo công thức mũ của Chương 8, một hoán vị là một tập các chu trình, và các chu trình độ dài $k \ge 3$ có chuỗi $\sum_{k \ge 3} z^k/k = -\log(1 - z) - z - z^2/2$. Hàm mũ của chuỗi này là $e^{-z - z^2/2}/(1 - z)$.
2. Hàm giải tích trừ tại $z = 1$, nơi $(1 - z)A(z) \to e^{-3/2}$. Vậy @thm:acf-meromorphic cho $a_n/n! = e^{-3/2} + O(r^{-n})$ với mọi $r > 1$, và $a_n \sim n! \, e^{-3/2}$. Câu trả lời cho câu hỏi là không. Sai số của $a_n$ chỉ là $O(n!/r^n)$, và cận này không tiến đến $0$, vì $n!$ tăng nhanh hơn $r^n$. Các số đếm là $1, 0, 0, 2, 6, 24, 160, 1140, \dots$. Với $n = 5$ ta có $a_5 = 24$, nhưng $5! \, e^{-3/2} \approx 26.8$. Với $n = 10$ ta có $a_{10} = 809856$, nhưng $10! \, e^{-3/2} \approx 809694.7$. Chỉ có tỉ số là gần: $a_{10}/10! \approx 0.223175$, so với $e^{-3/2} \approx 0.223130$. Với các hoán vị không có điểm bất động, các hệ số của $e^{-z}$ là $\pm 1/k!$, và điều này làm cho sai số nhỏ. Các hệ số của $e^{-z - z^2/2}$ không giảm nhanh như vậy.
3. Chuỗi là $e^{-H_m(z)}/(1 - z)$ với $H_m(z) = \sum_{k \le m} z^k/k$, và $a_n/n! \to e^{-H_m}$ với $H_m = 1 + \frac12 + \dots + \frac1m$.
:::

::: solution exr:acf-bell-bound
1. Với $r = \log n$, $e^{e^r - 1} = e^{n - 1}$, và $r^n = (\log n)^n$.
2. $n! \le e \, n^{n+1} e^{-n}$, nên $B_n \le e \, n^{n+1} e^{-n} e^{n - 1}/(\log n)^n = n(n/\log n)^n$.
3. Khi $n = 10$ chặn khoảng $2.4 \cdot 10^7$, so với $115975$, và chặn tại điểm yên ngựa khoảng $1.6 \cdot 10^6$.
:::

::: solution exr:acf-motzkin-growth
1. Số các từ độ dài $n$ trên $U$, $F$ và $D$ là $3^n$.
2. Theo @ex:acf-catalan-growth, $C_k \ge 4^k/\bigl((k + 1)(2k + 1)\bigr) \ge 4^k/(n + 1)^2$ với $2k \le n$. Vậy $M_n \ge \sum_k \binom{n}{2k} 4^k/(n + 1)^2 = \bigl(3^n + (-1)^n\bigr)/\bigl(2(n + 1)^2\bigr)$. Đồng nhất thức là $\bigl((1 + 2)^n + (1 - 2)^n\bigr)/2$.
3. Căn bậc $n$ của cả hai chặn đều dần tới 3. @ex:acf-motzkin tìm ra thừa số $n^{-3/2}$ mà các chặn để ngỏ.
:::

::: hint exr:acf-saddle-variance
1. Lấy đạo hàm $a(r) = \sum k a_k r^k / A(r)$ và nhân với $r$.
2. Nếu $a_m > 0$ với một $m > N$ nào đó, thì $a(r) \ge m \, a_m r^m / A(r)$ và các trọng số dịch về phía $k$ lớn. Chứng minh rằng trọng số của $\{k \le N\}$ dần tới 0.
3. Chặn hàm dưới dấu tích phân của @eq:acf-cauchy bằng giá trị lớn nhất của nó.
:::

::: hint exr:acf-central-binomial
1. $a(r) = 2nr/(1 + r)$ và $b(r) = 2nr/(1 + r)^2$.
2. $\cos^{2n}(\theta/2) = e^{2n \log\cos(\theta/2)}$, và $\log\cos(\theta/2) = -\theta^2/8 + O(\theta^4)$. Tách tại $\lvert\theta\rvert = n^{-2/5}$. Phần lẻ của hàm dưới dấu tích phân có tích phân bằng 0.
3. Điểm yên ngựa là $r = 1/2$, với $b = 2n/3$, và ước lượng là $\frac{27^n}{4^n}\sqrt{\frac{3}{4\pi n}}$.
:::

::: hint exr:acf-involutions
1. $r = \bigl(\sqrt{1 + 4n} - 1\bigr)/2$.
2. Viết $r = \sqrt n - \tfrac12 + \varepsilon$ và khai triển $r + r^2/2 - n \log r$ tới các số hạng dần tới 0. Các số hạng bậc $\sqrt n$ cho $e^{\sqrt n}$, và các hằng số cho $e^{-1/4}$.
3. Dạng đóng cho $0.923$, $0.973$ và $0.991$; ước lượng @eq:acf-saddle-estimate cho $1.014$, $1.0016$ và $1.00017$.
:::

::: hint exr:acf-schroeder
1. Tích là $1 - x(\rho + 1/\rho) + x^2$, và $\rho + 1/\rho = 6$.
2. Gần $\rho$, $R(x) = c_0 - \frac{\sqrt{1 - \rho^2}}{2\rho}\sqrt{1 - x/\rho} + O(1 - x/\rho)$.
3. $\frac{c}{2}(3 + 2\sqrt2)^n n^{-3/2}$.
:::

::: hint exr:acf-fubini-poles
1. Đạo hàm của $2 - e^z$ tại $z_k$ là $-2$.
2. Các số hạng $1/(2 z_k^{n+1})$ với $k = \pm 1$ là liên hợp. Khi $n = 5$ đóng góp là $-1.239 \cdot 10^{-5}$, so với sai số $-1.265 \cdot 10^{-5}$.
3. $z_1^{-n-1}$ quay một góc $-1.461$ sau mỗi bước, ít hơn một phần tư vòng một chút.
:::

::: hint exr:acf-distinct-parts
1. $\log Q(e^{-t}) = \sum_{m \ge 1} \log(1 + e^{-mt})$, và mỗi số hạng nhiều nhất bằng tích phân trên $[m - 1, m]$. Đổi biến $u = xt$ và khai triển $\log(1 + e^{-u})$ theo các lũy thừa của $e^{-u}$.
2. Cực tiểu hóa $\pi^2/(12t) + nt$.
3. Dạng tiệm cận cho khoảng $4.53 \cdot 10^5$, nên tỉ số khoảng $1.018$.
:::

::: hint exr:acf-flajolet-odlyzko
1. Tích phân Cauchy trên một đường tròn bán kính $1 + 1/n$ chạm vào điểm kỳ dị. Chu tuyến của họ rời đường tròn gần 1 và đi theo hình nêm.
2. Các hệ số là $\frac{1}{\sqrt{\pi n}}\bigl(\log n + \gamma + 2\log 2 + o(1)\bigr)$, trong đó $\gamma$ là hằng số Euler.
3. Các định lý của họ bao gồm các tích của lũy thừa của $(1 - z)$ và của $\log\frac{1}{1 - z}$.
:::

::: hint exr:acf-hayman
1. $a(r) = r + r^2$ và $b(r) = r + 2r^2$. Số hạng bậc ba của khai triển có cỡ $r^2 \delta^3$, dần tới 0, trong khi $b(r)\delta^2 \to \infty$ làm điều kiện 3 thỏa mãn.
2. Điều kiện 2 không thỏa mãn: $\log\bigl(1/(1 - re^{i\theta})\bigr)$ không gần với một đa thức bậc hai theo $\theta$ ở thang $1/\sqrt{b(r)}$.
3. Định lý của Hayman nói rằng $a_k r^k/A(r) = \frac{1}{\sqrt{2\pi b(r)}}\Bigl(e^{-(k - a(r))^2/(2b(r))} + o(1)\Bigr)$ đều theo $k$.
:::

::: hint exr:acf-erdos
1. $x P'(x)/P(x) = \sum_m m x^m/(1 - x^m) = \sum_k \sigma(k) x^k$.
2. Erdős giả sử $p(m) \le e^{c\sqrt m}$ (hoặc $\ge$) với $m < n$ và thay vào đồng nhất thức; tổng theo $k$ được so sánh với một tích phân.
3. $a = 1/(4\sqrt3)$.
:::

::: hint exr:acf-hardy-ramanujan
1. Số hạng đầu tiên là $\frac{1}{2\pi\sqrt2}\frac{d}{dn}\frac{e^{C\lambda_n}}{\lambda_n}$ với $C = \pi\sqrt{2/3}$. Lấy đạo hàm và giữ số hạng lớn nhất.
2. Số hạng đầu tiên đã sai khác với $p(100)$ chưa tới một phần trăm.
3. Tám số hạng, với sai số khoảng $0.004$.
:::
