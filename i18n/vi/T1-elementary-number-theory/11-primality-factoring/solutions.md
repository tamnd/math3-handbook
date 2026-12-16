---
title: Lời giải
source: content/T1-elementary-number-theory/11-primality-factoring/solutions.md
source_hash: "f1acc99f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prt-cost
1. $560 = (1000110000)_2$ có 10 chữ số nhị phân, trong đó ba chữ số là 1. Vậy cần 9 phép bình phương và 2 phép nhân.
2. Các số lẻ đến $\sqrt{10^{20}} = 10^{10}$, khoảng $5 \cdot 10^9$ phép chia.
3. Khoảng 8 mili giây, vì chi phí tăng theo lập phương của số chữ số.
:::

::: answer chk:prt-fermat
1. $4^{14} = 16^7 \equiv 1 \pmod{15}$, nên 15 là số giả nguyên tố theo cơ sở 4. Nhưng $2^{14} \equiv 4 \pmod{15}$, nên không phải theo cơ sở 2.
2. $2821$ không có ước chính phương, và $6$, $12$ và $30$ chia hết $2820$. Vậy nó là một số Carmichael.
3. $\lambda_C(561) = \operatorname{lcm}(2, 10, 16) = 80$, và $560 = 7 \cdot 80$.
:::

::: answer chk:prt-solovay
1. Vì $5 \equiv 1 \pmod 4$, luật thuận nghịch cho $\left(\frac{5}{561}\right) = \left(\frac{561}{5}\right) = \left(\frac{1}{5}\right) = 1$, nhưng $5^{280} \equiv 67 \not\equiv 1$.
2. $1^{(n-1)/2} = 1 = \left(\frac{1}{n}\right)$. Với $n \equiv 1 \pmod 4$, $(n - 1)/2$ chẵn, nên $(-1)^{(n-1)/2} = 1 = \left(\frac{-1}{n}\right)$.
3. Một cơ sở với $\left(\frac{a}{n}\right) = 0$ có $\gcd(a, n) > 1$, nên $n$ là hợp số, và cơ sở đó phải cho câu trả lời ấy. Riêng đồng dư thức thì có thể để nó lọt qua: với $n = 9$ và $a = 3$, $3^4 = 81 \equiv 0 = \left(\frac{3}{9}\right)$.
:::

::: answer chk:prt-miller-rabin
1. $1104 = 2^4 \cdot 69$, và dãy là $967, 259, 781, 1, 1$. Vì $781^2 \equiv 1$ và $781 \not\equiv \pm 1$, nên $\gcd(780, 1105) = 65$ và $\gcd(782, 1105) = 17$ là các ước thực sự.
2. $8 = 2^3 \cdot 1$. Một cơ sở nói dối thỏa $a \equiv 1$, hoặc $a \equiv -1$, hoặc $a^2 \equiv -1$, hoặc $a^4 \equiv -1 \pmod 9$. Bình phương của các phần tử khả nghịch modulo 9 là 1, 4 và 7, và lũy thừa bậc bốn là 1, 4 và 7, nên không số nào bằng $8$. Các cơ sở nói dối là 1 và 8.
3. $4^{-t} \leq 2^{-128}$ với $t \geq 64$.
:::

::: answer chk:prt-proofs
1. $96 = 2^5 \cdot 3$. Khi đó $5^{96} = (5^{48})^2 \equiv 1$, trong khi $5^{48} \not\equiv 1$ và $5^{32} \not\equiv 1$, nên 97 là số nguyên tố. Với $a = 3$ điều kiện cho $q = 2$ không thỏa, nên phép thử không chứng minh được gì; 3 không phải là căn nguyên thủy modulo 97.
2. $4, 14, 194 \equiv 8, 62 \equiv 0$. Vậy $s_3 \equiv 0$, và 31 là số nguyên tố.
3. $2^{20} - 1 = 1048575$ phép bình phương.
:::

::: answer chk:prt-factoring
1. $x = 78, 79, 80$ cho $125$, $282$ và $441 = 21^2$. Vậy $5959 = 59 \cdot 101$, sau ba giá trị.
2. $L = \operatorname{lcm}(1, \dots, 10) = 2520$, và $60 = 2^2 \cdot 3 \cdot 5$ chia hết nó, nên $61 \mid 3^{2520} - 1$. Cấp của 3 modulo 67 là 22, không chia hết 2520, nên $67 \nmid 3^{2520} - 1$.
3. Modulo 83 các số hạng là $2, 5, 26, 13, 4, 17, 41, 22, 70, 4, 17, \dots$, với $t = 4$ và $c = 5$. Chỉ số $i$ nhỏ nhất là 5, với $x_5 \equiv x_{10} \equiv 17$.
:::

::: answer chk:prt-rsa
1. $2753 = 45 \cdot 60 + 53 = 52 \cdot 52 + 49$, và $53 \cdot 38 = 2014 = 33 \cdot 61 + 1$.
2. $\gcd(3233, 4087) = 61$, nên $3233 = 61 \cdot 53$ và $4087 = 61 \cdot 67$.
3. Nó cần $p$ và $q$. Tìm chúng từ $n$ công khai nghĩa là phân tích $n$ ra thừa số.
:::

## Bài tập

::: solution exr:prt-fermat-91
Modulo 7, $2^{90} = (2^3)^{30} \equiv 1$; modulo 13, $2^{90} = 2^{84} \cdot 2^6 \equiv 64 \equiv -1$. Vậy $2^{90} \not\equiv 1 \pmod{91}$, và cơ sở 2 chứng minh được 91 là hợp số. Với cơ sở 3, $3^6 \equiv 1$ modulo 7 và $3^3 \equiv 1$ modulo 13, nên $3^{90} \equiv 1 \pmod{91}$, và 91 là số giả nguyên tố theo cơ sở 3.
:::

::: solution exr:prt-fermat-6077
$\lceil \sqrt{6077} \rceil = 78$. Các giá trị $x = 78, 79, 80, 81$ cho $7$, $164$, $323$ và $484 = 22^2$. Vậy $6077 = (81 - 22)(81 + 22) = 59 \cdot 103$.
:::

::: solution exr:prt-561-direct
Cho $\gcd(a, 561) = 1$. Theo định lý Fermat, $a^2 \equiv 1 \pmod 3$, $a^{10} \equiv 1 \pmod{11}$ và $a^{16} \equiv 1 \pmod{17}$. Vì 2, 10 và 16 chia hết 560, nên $a^{560} \equiv 1$ modulo 3, 11 và 17, do đó modulo 561 theo @thm:chinese-remainder.
:::

::: solution exr:prt-carmichael-small
$1105 = 5 \cdot 13 \cdot 17$, và 4, 12 và 16 chia hết $1104$. $1729 = 7 \cdot 13 \cdot 19$, và 6, 12 và 18 chia hết $1728$. Với 1729, $1728 = 2^6 \cdot 27$, và cơ sở 2 cho dãy $645, 1065, 1, \dots$. Vì $1065 \not\equiv \pm 1$, cơ sở 2 vạch trần nó, với $\gcd(1064, 1729) = 133$.
:::

::: solution exr:prt-carmichael-shape
Theo chứng minh của @thm:prt-korselt, một hợp số chẵn $n$ không phải là số Carmichael. Một số Carmichael không có ước chính phương và không phải là số nguyên tố, nên nó có ít nhất hai thừa số nguyên tố. Nếu $n = pq$ với $p < q$, thì $n - 1 = p(q - 1) + (p - 1) \equiv p - 1 \pmod{q - 1}$, và $0 < p - 1 < q - 1$. Vậy $q - 1 \nmid n - 1$, trái với tiêu chuẩn Korselt.
:::

::: solution exr:prt-chain-2047
$2046 = 2 \cdot 1023$, và $3^{1023} \equiv 1565$, $3^{2046} \equiv 1013 \pmod{2047}$. Vậy 2047 thậm chí không phải là số giả nguyên tố theo cơ sở 3, và cũng không phải là số giả nguyên tố mạnh.
:::

::: solution exr:prt-pepin-small
Modulo 257 các lũy thừa $3^{2^k}$ với $k = 0, \dots, 7$ là $3, 9, 81, 136, 249, 64, 241, 256$. Số cuối là $3^{128} \equiv -1$, nên 257 là số nguyên tố. Modulo 65537, $3^{32768} \equiv 65536 = -1$, nên 65537 là số nguyên tố.
:::

::: solution exr:prt-chain-prime
Theo @thm:fermat-little, $a^{2^s d} = a^{n-1} \equiv 1$. Giả sử $a^d \not\equiv 1$, và gọi $r$ là chỉ số nhỏ nhất với $a^{2^{r+1} d} \equiv 1$, nên $r < s$. Khi đó $x = a^{2^r d}$ thỏa $x^2 \equiv 1$ và $x \not\equiv 1$. Modulo một số nguyên tố, điều này buộc $x \equiv -1$. Vậy mọi cơ sở đều thỏa điều kiện của @def:prt-strong-pseudoprime, và một số $n$ không thỏa điều kiện đó với một cơ sở nào đó thì không thể là số nguyên tố.
:::

::: solution exr:prt-chernick
Tích là $n = 1296k^3 + 396k^2 + 36k + 1$, nên $n - 1 = 36k(36k^2 + 11k + 1)$. Đây là một bội của $36k$, do đó là bội của $6k$, $12k$ và $18k$. Các thừa số là những số nguyên tố phân biệt, nên $n$ là một số Carmichael theo @thm:prt-korselt. Các giá trị $k$ đầu tiên là 1, cho $7 \cdot 13 \cdot 19 = 1729$, và 6, cho $37 \cdot 73 \cdot 109 = 294409$.
:::

::: solution exr:prt-ll-converse
Vì $p$ lẻ, $M \equiv 3 \pmod 4$ và $M \equiv 2 - 1 = 1 \pmod 3$. Theo luật thuận nghịch, $\left(\frac{3}{M}\right) = -\left(\frac{M}{3}\right) = -1$. Ngoài ra $M \equiv 7 \pmod 8$, nên $\left(\frac{2}{M}\right) = 1$. Trong $X$, tiêu chuẩn Euler cho $(\sqrt 3)^M = 3^{(M-1)/2} \sqrt 3 = -\sqrt 3$, và $2^{(M-1)/2} = 1$. Vì $M$ chia hết các hệ số nhị thức $\binom{M}{k}$ với $0 < k < M$, nên $(a + b\sqrt 3)^M = a^M + b^M (\sqrt 3)^M = a - b\sqrt 3$. Bây giờ $(1 + \sqrt 3)^2/2 = 2 + \sqrt 3 = \omega$, và
$$
\omega^{(M+1)/2} = \frac{(1 + \sqrt 3)(1 + \sqrt 3)^M}{2 \cdot 2^{(M-1)/2}} = \frac{(1 + \sqrt 3)(1 - \sqrt 3)}{2} = -1 .
$$
Ở đây $(M + 1)/2 = 2^{p-1}$. Vậy $s_{p-2} = \omega^{2^{p-2}} + \bar\omega^{2^{p-2}} = \bar\omega^{2^{p-2}}(\omega^{2^{p-1}} + 1) = 0$ trong $X$, tức là $M \mid s_{p-2}$.
:::

::: solution exr:prt-order-factor
Vì $\lambda_C(n) \mid k$, nên $a^{2^s t} = a^k \equiv 1$. Phần thứ hai của chứng minh @lem:prt-half vẫn dùng được nếu thay $n - 1$ bằng $k$: $\lambda_C(n)$ chẵn, nên $s \geq 1$, và $b = -1$ thỏa $b^t \equiv -1$. Vậy nhiều nhất một nửa số phần tử khả nghịch có $a^t \equiv 1$ hoặc gặp $-1$ trong dãy, và với các phần tử còn lại, số hạng $x$ đứng trước số 1 đầu tiên thỏa $x^2 \equiv 1$, $x \not\equiv \pm 1$, và $\gcd(x - 1, n)$ là một thừa số nguyên tố. Với khóa của @ex:pc-rsa-small, $k = 17 \cdot 2753 - 1 = 46800 = 2^4 \cdot 2925$. Cơ sở 2 cho $1514, 3232, 1$ và thất bại. Cơ sở 3 cho $2256, 794, 1$, và $\gcd(793, 3233) = 61$.
:::

::: solution exr:prt-miller-source
Miller đưa ra phép thử của @sec:prt-miller-rabin với mọi cơ sở đến một cận. Nếu giả thuyết Riemann tổng quát đúng, một hợp số $n$ có một cơ sở vạch trần nó nhỏ hơn một hằng số nhân với $(\log n)^2$, nên phép thử chạy trong thời gian đa thức. Bài báo chứng minh điều này bằng cách chỉ ra rằng các cơ sở nói dối nằm trong một nhóm con thực sự, và giả thuyết đó cho một phần tử nhỏ nằm ngoài nhóm con này [@miller1976].
:::

::: solution exr:prt-rabin-source
Rabin chứng minh rằng nhiều nhất một phần tư số cơ sở là cơ sở nói dối mạnh, nên $t$ cơ sở ngẫu nhiên cho câu trả lời sai với xác suất nhiều nhất $4^{-t}$. Xác suất đến từ việc chọn ngẫu nhiên các cơ sở, chứ không từ dữ liệu đầu vào, nên nó đúng với mọi $n$, và càng nhiều vòng thì xác suất càng nhỏ tùy ý [@rabin1980].
:::

::: solution exr:prt-aks-source
Với $\gcd(a, n) = 1$, $n$ là số nguyên tố khi và chỉ khi $(x + a)^n \equiv x^n + a$ modulo $n$, như các đa thức. Với một số nguyên tố, các hệ số nhị thức ở giữa triệt tiêu. Với một hợp số $n$ có một ước nguyên tố $p$ và $p^k$ là lũy thừa cao nhất của số nguyên tố đó chia hết $n$, ta có $p^k \nmid \binom{n}{p}$, nên hệ số của $x^p$ khác 0. Phép thử kiểm tra đồng nhất thức modulo $x^r - 1$ và $n$ với một $r$ nhỏ và một vài $a$, và chứng minh rằng như vậy vẫn quyết định được tính nguyên tố [@agrawal2004].
:::

::: solution exr:prt-carmichael-source
Họ chọn $L$ có nhiều ước, và tìm nhiều số nguyên tố $p$ với $p - 1 \mid L$. Các số dư của những số nguyên tố này modulo $L$ nằm trong nhóm các phần tử khả nghịch modulo $L$, và một lập luận đếm cho thấy nhiều tích của các số nguyên tố phân biệt như vậy thỏa $\equiv 1 \pmod L$. Mỗi tích $n$ như vậy có $p - 1 \mid L \mid n - 1$ với mỗi thừa số nguyên tố của nó, nên nó là một số Carmichael theo tiêu chuẩn Korselt [@alford1994].
:::

::: solution exr:prt-rsa250-source
Cả hai đều dùng sàng trường số, với chương trình CADO-NFS. Bước sàng, thu thập các quan hệ, chiếm phần lớn thời gian, và đại số tuyến tính chiếm phần còn lại. RSA-240 mất khoảng 900 năm lõi và RSA-250 khoảng 2700 năm lõi, đo trên các bộ xử lý 2.1 GHz [@boudot2020].
:::

::: solution exr:prt-compute-test
Hai phép thử cho kết quả như nhau. Có đúng hai số trong các số đó là số nguyên tố, $10^{100} + 267$ và $10^{100} + 949$. Vì $\log 10^{100} \approx 230$, định lý số nguyên tố dự đoán khoảng $1000/230 \approx 4.3$ số nguyên tố.
:::

::: solution exr:prt-compute-rho
$2^{59} - 1 = 179951 \cdot 3203431780337$, tìm được với $c = 1$ sau 444 bước của phương pháp Floyd, so với $\sqrt{179951} \approx 424$. Với `math/big`, $2^{67} - 1 = 193707721 \cdot 761838257287$, sau 5528 bước, so với $\sqrt{193707721} \approx 13918$.
:::
