---
title: Bài tập
source: content/T1-elementary-number-theory/11-primality-factoring/exercises.md
source_hash: "6750846b"
translator: agent
reviewed_by: ""
---

::: exercise exr:prt-fermat-91 {level=1}
Chạy phép thử Fermat cho $n = 91$ với các cơ sở 2 và 3, tính toán modulo 7 và 13. Cơ sở nào chứng minh được 91 là hợp số? 91 có phải là số giả nguyên tố theo cơ sở còn lại không?
:::

::: exercise exr:prt-fermat-6077 {level=1}
Phân tích $6077$ ra thừa số bằng phương pháp Fermat. Liệt kê các giá trị của $x$ mà @alg:prt-fermat-factor thử.
:::

::: exercise exr:prt-561-direct {level=1}
Không dùng tiêu chuẩn Korselt, hãy chứng minh rằng $a^{560} \equiv 1 \pmod{561}$ với mọi $a$ nguyên tố cùng nhau với 561, bằng cách làm việc modulo 3, 11 và 17.
:::

::: exercise exr:prt-carmichael-small {level=2}
Chứng minh rằng $1105$ và $1729$ là các số Carmichael. Với 1729, hãy tìm cơ sở nhỏ nhất $a \geq 2$ mà phép thử Miller-Rabin vạch trần được nó.
:::

::: exercise exr:prt-carmichael-shape {level=2}
Dùng @thm:prt-korselt để chứng minh rằng một số Carmichael là số lẻ và có ít nhất ba thừa số nguyên tố. Với phần thứ hai, giả sử $n = pq$ với $p < q$, và xét $n - 1$ modulo $q - 1$.
:::

::: exercise exr:prt-chain-2047 {level=2}
Tính dãy của @alg:prt-miller-rabin cho $n = 2047$ và $a = 3$. 2047 có phải là số giả nguyên tố theo cơ sở 3 không? Có phải là số giả nguyên tố mạnh không?
:::

::: exercise exr:prt-pepin-small {level=2}
Chứng minh bằng tay rằng $F_3 = 257$ là số nguyên tố bằng @prop:prt-pepin, liệt kê $3^{2^k} \bmod 257$ với $k = 0, \dots, 7$. Sau đó làm tương tự cho $F_4 = 65537$ bằng máy tính.
:::

::: exercise exr:prt-chain-prime {level=2}
Cho $n$ là một số nguyên tố lẻ, $n - 1 = 2^s d$ với $d$ lẻ, và $1 \leq a \leq n - 1$. Chứng minh rằng $a^d \equiv 1$, hoặc $a^{2^r d} \equiv -1$ với một $r < s$ nào đó. Suy ra rằng một số nguyên tố không bao giờ là số giả nguyên tố mạnh.
:::

::: exercise exr:prt-chernick {level=3}
Cho $k \geq 1$ sao cho $6k + 1$, $12k + 1$ và $18k + 1$ đều là số nguyên tố. Chứng minh rằng tích của chúng là một số Carmichael. Tìm hai giá trị $k$ như vậy đầu tiên.
:::

::: exercise exr:prt-ll-converse {level=3}
Chứng minh nửa còn lại của @thm:prt-lucas-lehmer: nếu $M = M_p$ là số nguyên tố thì $M \mid s_{p-2}$. Dùng vành $X$ trong chứng minh của định lý đó với $q = M$, và lần lượt chứng minh rằng $\left(\frac{3}{M}\right) = -1$, rằng $(a + b\sqrt 3)^M = a - b\sqrt 3$ trong $X$, rằng $\omega = (1 + \sqrt 3)^2/2$, và rằng $\omega^{(M+1)/2} = -1$.
:::

::: exercise exr:prt-order-factor {level=3}
Cho $n = pq$ với các số nguyên tố lẻ $p \neq q$, và cho $k$ là một bội của $\lambda_C(n)$, chẳng hạn $ed - 1$ với một khóa RSA. Viết $k = 2^s t$ với $t$ lẻ. Chứng minh rằng với một phần tử khả nghịch $a$, dãy $a^t, a^{2t}, \dots, a^{2^s t}$ kết thúc bằng 1. Chứng minh thêm rằng với ít nhất một nửa số phần tử khả nghịch, số hạng đứng trước số 1 đầu tiên là một căn bậc hai của 1 khác $\pm 1$. Kết luận rằng số bí mật $d$ làm lộ các thừa số của $n$, và thử điều đó với khóa của @ex:pc-rsa-small.
:::

::: exercise exr:prt-miller-source {level=4 source=miller1976}
Đọc bài báo của Miller. Bài báo đưa ra phép thử nào, và giả thuyết Riemann tổng quát chặn cơ sở nhỏ nhất vạch trần một hợp số như thế nào?
:::

::: exercise exr:prt-rabin-source {level=4 source=rabin1980}
Đọc bài báo của Rabin. Ông chặn tỉ lệ các cơ sở nói dối như thế nào, và ông nói gì về việc dùng các lựa chọn ngẫu nhiên trong thuật toán?
:::

::: exercise exr:prt-aks-source {level=4 source=agrawal2004}
Đọc bài báo của Agrawal, Kayal và Saxena. Phát biểu đồng nhất thức mà phép thử của họ kiểm tra, và giải thích vì sao nó đúng với $n$ nguyên tố và sai với $n$ là hợp số.
:::

::: exercise exr:prt-carmichael-source {level=4 source=alford1994}
Đọc bài báo của Alford, Granville và Pomerance. Họ xây dựng nhiều số Carmichael từ các số nguyên tố $p$ với $p - 1$ chia hết một số cố định $L$ như thế nào?
:::

::: exercise exr:prt-rsa250-source {level=4 source=boudot2020}
Đọc báo cáo về RSA-240 và RSA-250. Những bước nào của sàng trường số tốn nhiều thời gian nhất, và mỗi lần phân tích ra thừa số cần bao nhiêu thời gian máy tính?
:::

::: exercise exr:prt-compute-test {level=2 compute=true}
Với gói Go `primality`, hãy kiểm tra các số $10^{100} + 1, \dots, 10^{100} + 1000$ bằng `ProbablyPrime` và so sánh kết quả với `big.ProbablyPrime` của thư viện chuẩn. Có bao nhiêu số nguyên tố, và định lý số nguyên tố dự đoán bao nhiêu?
:::

::: exercise exr:prt-compute-rho {level=2 compute=true}
Phân tích $2^{59} - 1$ ra thừa số bằng `Rho` của gói `factor`. Sau đó viết lại `Rho` bằng `math/big` và phân tích $2^{67} - 1$. Mỗi lần phân tích cần bao nhiêu bước, và con số này so với căn bậc hai của thừa số nhỏ hơn thế nào?
:::
