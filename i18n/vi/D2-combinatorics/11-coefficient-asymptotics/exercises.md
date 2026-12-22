---
title: Bài tập
source: content/D2-combinatorics/11-coefficient-asymptotics/exercises.md
source_hash: "0651c2bc"
translator: agent
reviewed_by: ""
---

::: exercise exr:acf-growth-small {level=1}
Tìm tốc độ tăng mũ của mỗi dãy, bằng @def:acf-growth-rate hoặc bằng @lem:acf-ratio.

1. $a_n = n^5 2^n + 3^n / n$.
2. $a_n = \binom{4n}{n}$.
3. $a_n = 2^n \cos(n\pi/3)$.
4. $a_n = n!/(2n)!$ và $a_n = (n!)^2/(2n)!$.
:::

::: exercise exr:acf-dominant-pole {level=1}
Tìm các điểm kỳ dị trội của mỗi hàm và dạng tiệm cận của các hệ số của nó bằng @thm:acf-rational-asymptotics.

1. $\dfrac{1}{1 - 3x + 2x^2}$.
2. $\dfrac{1 + x}{(1 - 2x)^3 (1 + 3x)}$.
3. $\dfrac{1}{(1 - x)(1 - x^2)}$, các phân hoạch thành các phần 1 và 2. So sánh với số đếm chính xác $\lfloor n/2 \rfloor + 1$.
:::

::: exercise exr:acf-factorial-bound {level=1}
1. Dùng @thm:acf-saddle-bound với $A(r) = e^{r}$ và $r = n/2$, $r = n$ và $r = 2n$ để chặn $1/n!$, và so sánh ba chặn khi $n = 10$.
2. Dùng $A(r) = e^{2r}$ để chặn $2^n/n!$, và tìm $r$ tốt nhất.
3. Chứng minh rằng $\binom{m}{n} \le (em/n)^n$ với $A(r) = (1 + r)^m \le e^{mr}$.
:::

::: exercise exr:acf-fibonacci-error {level=2 compute=true}
1. Tìm dạng chính xác của các hệ số của $1/(1 - x - x^2)$ bằng phân tích thành phân thức đơn giản, và chứng minh rằng $F_{n+1} - \varphi^{n+1}/\sqrt5$ bằng $\pm \varphi^{-n-1}/\sqrt5$.
2. Các số tribonacci có chuỗi $x/(1 - x - x^2 - x^3)$. Tìm nghiệm trội của $1 - x - x^2 - x^3$ tới sáu chữ số bằng phương pháp Newton, và hằng số trong @eq:acf-rational.
3. So sánh công thức của bạn với các số tribonacci chính xác $0, 1, 1, 2, 4, 7, 13, 24, \dots$ với $n \le 30$. Số nguyên gần nhất có luôn đúng không?
:::

::: exercise exr:acf-surjections {level=2 compute=true}
1. Với $k$ cố định, các toàn ánh $[n] \to [k]$ có $k! \, S(n, k)$ cái. Từ nguyên lý bao hàm và loại trừ, chứng minh rằng $k! \, S(n, k) \sim k^n$ khi $n \to \infty$.
2. Các phân hoạch tập hợp có thứ tự của $[n]$ thành các khối có cỡ ít nhất 2 có hàm sinh mũ $1/(2 + z - e^z)$. Chứng minh rằng điểm kỳ dị trội của nó là nghiệm dương $\rho \approx 1.14619$ của $e^\rho = 2 + \rho$, và số đếm tương đương tiệm cận với $n!/\bigl((1 + \rho)\rho^{n+1}\bigr)$.
3. Các số đếm là $1, 0, 1, 1, 7, 21, 141, 743, 5699, \dots$. So sánh chúng với công thức khi $n = 5$, $10$ và $20$.
:::

::: exercise exr:acf-no-short-cycles {level=2}
1. Chứng minh rằng các hoán vị của $[n]$ không có chu trình độ dài 1 hoặc 2 có hàm sinh mũ $e^{-z - z^2/2}/(1 - z)$.
2. Gọi $a_n$ là số các hoán vị này. Chứng minh rằng $a_n / n! = e^{-3/2} + O(r^{-n})$ với mọi $r > 1$, nên $a_n \sim n! \, e^{-3/2}$. Số $a_n$ có phải là số nguyên gần $n! \, e^{-3/2}$ nhất hay không, như với các hoán vị không có điểm bất động của @prop:acf-derangements? Hãy thử $n = 5$ và $n = 10$.
3. Tổng quát hóa cho các hoán vị không có chu trình độ dài nhiều nhất $m$.
:::

::: exercise exr:acf-bell-bound {level=2}
1. Dùng @prop:acf-bell-bound với $r = \log n$ thay cho điểm yên ngựa để chứng minh $B_n \le n! \, e^{n - 1}/(\log n)^n$ với $n \ge 2$.
2. Với $\log n! \le \log n + n \log n - n + 1$ từ chứng minh của @prop:acf-partition-lower, suy ra $B_n \le n \, (n/\log n)^n$.
3. So sánh chặn này với $B_{10} = 115975$ và với chặn tại điểm yên ngựa.
:::

::: exercise exr:acf-motzkin-growth {level=2}
1. Chứng minh rằng $M_n \le 3^n$, vì một đường Motzkin là một từ trên ba chữ cái.
2. Dùng $M_n = \sum_k \binom{n}{2k} C_k$ của @eq:smb-motzkin, chặn dưới của @ex:acf-catalan-growth và $\sum_k \binom{n}{2k} 4^k = \bigl(3^n + (-1)^n\bigr)/2$ để chứng minh $M_n \ge (3^n - 1)/\bigl(2(n + 1)^2\bigr)$.
3. Kết luận rằng tốc độ tăng là 3, và so sánh với @ex:acf-motzkin.
:::

::: exercise exr:acf-saddle-variance {level=3}
Cho $a_n \ge 0$, với ít nhất hai hệ số khác không, và cho $A(r)$ hội tụ với $0 < r < R$.

1. Chứng minh @eq:acf-saddle-variance, và suy ra rằng $a(r)$ tăng.
2. Cho $R = \infty$ và cho $A$ không phải là một đa thức. Chứng minh rằng $a(r) \to \infty$ khi $r \to \infty$, nên điểm yên ngựa tồn tại với mỗi $n$.
3. Với các hệ số phức, chứng minh $\lvert a_n \rvert \le \max_{\lvert z \rvert = r} \lvert A(z) \rvert / r^n$ từ @eq:acf-cauchy.
:::

::: exercise exr:acf-central-binomial {level=3}
Áp dụng phương pháp điểm yên ngựa cho $\binom{2n}{n} = [z^n] (1 + z)^{2n}$, trong đó hàm phụ thuộc vào $n$.

1. Chứng minh rằng điểm yên ngựa là $r = 1$, với $b(1) = n/2$, và @eq:acf-saddle-estimate cho $4^n/\sqrt{\pi n}$.
2. Viết $\lvert (1 + e^{i\theta})/2 \rvert^{2n} = \cos^{2n}(\theta/2)$, và chứng minh ước lượng như trong chứng minh của @cor:acf-stirling.
3. Làm tương tự cho $\binom{3n}{n} = [z^n](1 + z)^{3n}$.
:::

::: exercise exr:acf-involutions {level=3 compute=true}
Cho $t_n$ là số các phép đối hợp của $[n]$, và $r$ là nghiệm dương của $r + r^2 = n$.

1. Chứng minh $r = \sqrt n - \tfrac12 + \tfrac{1}{8\sqrt n} + O(1/n)$.
2. Thay $r$ này vào @eq:acf-saddle-estimate và dùng công thức Stirling để chứng minh $t_n \sim (n/e)^{n/2} e^{\sqrt n}/(\sqrt2 \, e^{1/4})$.
3. Tính tỉ số của dạng này với $t_n$ khi $n = 10, 100, 1000$, và so sánh với tỉ số cho @eq:acf-saddle-estimate.
:::

::: exercise exr:acf-schroeder {level=3}
1. Viết $1 - 6x + x^2 = (1 - x/\rho)(1 - \rho x)$ với $\rho = 3 - 2\sqrt2$.
2. Dùng @thm:acf-transfer cho @eq:smb-schroeder để chứng minh rằng các số Schröder $1, 2, 6, 22, 90, \dots$ tương đương tiệm cận với $c \, (3 + 2\sqrt2)^n n^{-3/2}$ với $c = \sqrt{1 - \rho^2}/(4\rho\sqrt\pi) \approx 0.8099$.
3. Các số Schröder nhỏ bằng một nửa các số này khi $n \ge 1$. Dạng tiệm cận của chúng là gì?
:::

::: exercise exr:acf-fubini-poles {level=3 compute=true}
Các phân hoạch tập hợp có thứ tự của @prop:acf-surjections có thêm các số hạng.

1. Chứng minh rằng mỗi cực điểm $z_k = \log 2 + 2\pi i k$ của $1/(2 - e^z)$ là cực điểm đơn, với $(1 - z/z_k) A(z) \to 1/(2 z_k)$.
2. Suy ra rằng các cực điểm $z_{\pm 1}$ đóng góp $\mathrm{Re}\bigl(z_1^{-n-1}\bigr)$ vào $a_n/n!$, và so sánh đóng góp này với sai số của @prop:acf-surjections khi $n \le 10$.
3. Giải thích dấu của sai số bằng $\arg z_1 \approx 1.461$.
:::

::: exercise exr:acf-distinct-parts {level=3 compute=true}
Cho $q(n)$ là số các phân hoạch của $n$ thành các phần phân biệt, với chuỗi $Q(r) = \prod_m (1 + r^m)$.

1. Vì $\log(1 + e^{-xt})$ giảm theo $x$, chứng minh $\log Q(e^{-t}) \le \int_0^\infty \log(1 + e^{-xt}) \, dx = \pi^2/(12t)$, dùng $\sum_{k \ge 1} (-1)^{k+1}/k^2 = \pi^2/12$.
2. Suy ra $q(n) \le e^{\pi\sqrt{n/3}}$.
3. Dạng tiệm cận là $q(n) \sim e^{\pi\sqrt{n/3}}/(4 \cdot 3^{1/4} n^{3/4})$. So sánh nó với $q(100) = 444793$.
:::

::: exercise exr:acf-flajolet-odlyzko {level=4 source=flajoletodlyzko1990}
Flajolet và Odlyzko chứng minh định lý chuyển cho mọi lũy thừa $(1 - z)^{-\alpha}$ và cho các thừa số $\log$.

1. Đọc phát biểu của họ cho $A(z) = O\bigl((1 - z)^{-\alpha}\bigr)$ trên một miền Delta, và giải thích vì sao một đĩa không đủ cho kết luận $a_n = O(n^{\alpha - 1})$.
2. Áp dụng định lý cho $-\log(1 - z)/\sqrt{1 - z}$, cùng với khai triển các hệ số của nó.
3. Tìm một ví dụ trong bài báo của họ mà điểm kỳ dị không phải là đại số, và phát biểu kết quả của nó.
:::

::: exercise exr:acf-hayman {level=4 source=hayman1956}
Bài báo của Hayman mở rộng công thức Stirling cho một lớp hàm.

1. Viết ra ba điều kiện của @thm:acf-saddle-point cho $e^{z + z^2/2}$, với $\delta(r) = r^{-4/5}$, và kiểm tra chúng.
2. Chứng minh rằng $1/(1 - z)$ không chấp nhận được, và giải thích sự thất bại này bằng @eq:acf-saddle-variance.
3. Hayman cũng chứng minh rằng các hệ số của một hàm chấp nhận được, khi được chuẩn hóa thích hợp, tuân theo một luật chuẩn. Phát biểu kết quả này và nối nó với định lý giới hạn trung tâm của P1.
:::

::: exercise exr:acf-erdos {level=4 source=erdos1942}
Erdős đưa ra một chứng minh sơ cấp của @thm:acf-partition-log.

1. Chứng minh $n \, p(n) = \sum_{k=1}^n \sigma(k) \, p(n - k)$ bằng cách lấy đạo hàm logarit của tích cho $P(x)$.
2. Theo phép quy nạp của ông để chứng minh $p(n) \ge e^{(c - \varepsilon)\sqrt n}$ với $n$ lớn, với $c = \pi \sqrt{2/3}$.
3. Erdős cũng chứng minh $p(n) \sim a \, e^{c\sqrt n}/n$ với một hằng số $a$ chưa biết. Hardy và Ramanujan đã tìm ra hằng số nào?
:::

::: exercise exr:acf-hardy-ramanujan {level=4 source=hardyramanujan1918}
Hardy và Ramanujan đưa ra một chuỗi tiệm cận cho $p(n)$, và kiểm tra nó với các giá trị của P. A. MacMahon.

1. Viết số hạng đầu tiên của chuỗi của họ, với $\frac{d}{dn} e^{C\lambda_n}/\lambda_n$ trong đó $\lambda_n = \sqrt{n - 1/24}$, và chứng minh rằng nó kéo theo @eq:acf-hardy-ramanujan.
2. Tính số hạng đầu tiên khi $n = 100$ và $n = 200$, và so sánh nó với $p(100)$ và $p(200)$.
3. Theo báo cáo của họ, cần bao nhiêu số hạng của chuỗi để có đúng $p(200)$?
:::
