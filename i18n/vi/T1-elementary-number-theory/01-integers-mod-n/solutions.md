---
title: Lời giải
source: content/T1-elementary-number-theory/01-integers-mod-n/solutions.md
source_hash: "0d16fe61"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:zn-residues
1. Có. Các số dư modulo 7 là $1, 3, 5, 0, 2, 4, 6$, mỗi lớp xuất hiện đúng một lần.
2. Các ước của không là 3, 5, 6, 9, 10 và 12, tức là các lớp có chung một thừa số với 15. Từ $6b \equiv 0$ ta được $5 \mid 2b$, nên $5 \mid b$, và $b = 5$ hoặc $b = 10$.
3. Có đối với $5r + 2$, theo @prop:zn-shift-scale, vì $\gcd(5, 12) = 1$. Không đối với $4r + 2$: các giá trị của nó modulo 12 chỉ là 2, 6 và 10.
:::

::: answer chk:zn-units
1. Các phần tử khả nghịch modulo 18 là 1, 5, 7, 11, 13 và 17. Các cặp là $5 \cdot 11 = 55 \equiv 1$ và $7 \cdot 13 = 91 \equiv 1$. Các phần tử khả nghịch 1 và 17 là nghịch đảo của chính chúng.
2. Dây cung xuất phát từ 13 kết thúc tại 17, và $13 \cdot 17 = 221 = 11 \cdot 20 + 1$.
3. Mỗi phần tử khả nghịch modulo 24 đều có $a^2 \equiv 1$; với 11, $121 = 5 \cdot 24 + 1$. Vậy $11^{1001} = (11^2)^{500} \cdot 11 \equiv 11 \pmod{24}$.
:::

::: answer chk:zn-linear
1. $d = \gcd(15, 35) = 5$ chia hết 25, nên có năm nghiệm. Chia cho 5: $3x \equiv 5 \pmod 7$, và $3^{-1} \equiv 5$, nên $x \equiv 25 \equiv 4 \pmod 7$. Các nghiệm là 4, 11, 18, 25 và 32.
2. Khi và chỉ khi $\gcd(8, 12) = 4$ chia hết $b$, tức là với $b \equiv 0$, 4 hoặc 8 modulo 12.
3. Cộng lại ta được $2x \equiv 4$, nên $x \equiv 2$, và khi đó $y \equiv 1$.
:::

::: answer chk:zn-crt
1. $\rho(7) = (1, 2)$. Với $(2, 3)$ ta cần $x \equiv 2 \pmod 3$ và $x \equiv 3 \pmod 5$, nên $x = 8$, như ở hàng 2 và cột 3 của @fig:zn-crt-units.
2. Vì $105 = 3 \cdot 5 \cdot 7$ và có hai nghiệm modulo mỗi số nguyên tố, nên có $2^3 = 8$ nghiệm.
3. $g = \gcd(9, 12) = 3$ chia hết $5 - 2$. Đặt $x = 2 + 9t$; khi đó $9t \equiv 3 \pmod{12}$, nên $3t \equiv 1 \pmod 4$ và $t \equiv 3$. Vậy $x \equiv 29 \pmod{36}$.
:::

::: answer chk:zn-lagrange
1. Modulo 7, $x(x + 1) \equiv 0$ có hai nghiệm 0 và 6. Modulo 6, $x(x + 1)$ luôn chẵn, và nó là bội của 3 khi $x \equiv 0$ hoặc $2 \pmod 3$. Vậy có bốn nghiệm: 0, 2, 3 và 5.
2. $16! \equiv -1 \equiv 16 \pmod{17}$ theo định lý Wilson. Vì $16 \equiv -1$, nên $15! \equiv (-1)/(-1) = 1$.
3. $x^3 - x = (x - 1) x (x + 1)$ là tích của ba số nguyên liên tiếp, nên là bội của 2 và của 3. Định lý Lagrange về phương trình đồng dư đa thức cần môđun là số nguyên tố, mà 6 không phải số nguyên tố.
:::

::: answer chk:zn-hensel
1. $f(2) = 5$, nên $c = 1$, và $f'(2) = 4 \equiv -1$. Vậy $t \equiv 1$, và nghiệm là 7: $7^2 + 1 = 50$.
2. Modulo 4 các nghiệm là $\pm 1$, và modulo 9 cũng là $\pm 1$. Bốn cặp cho 1, 17, 19 và 35 modulo 36.
3. Đạo hàm $2x$ bằng 0 tại $x = 0$, nên nghiệm này không đơn. Thật ra $x^2 \equiv 0 \pmod{p^2}$ có $p$ nghiệm $0, p, \dots, (p - 1)p$.
:::

::: answer chk:zn-computing
1. $1000 = (1111101000)_2$ có 10 chữ số, trong đó có 6 chữ số 1, nên cần 9 phép bình phương và 5 phép nhân.
2. Các số dư là $26, 11, 4, 3, 1, 0$ và các hệ số là $0, 1, -2, 5, -7, 26$. Vậy $11^{-1} \equiv -7 \equiv 19 \pmod{26}$; kiểm tra: $11 \cdot 19 = 209 = 8 \cdot 26 + 1$.
3. Bắt đầu với $x = 1$, $M = 4$. Khi đó $v \equiv (2 - 1) \cdot 4^{-1} \equiv 4 \pmod 5$, nên $x = 17$, $M = 20$. Tiếp theo $v \equiv (3 - 17) \cdot 20^{-1} \equiv 4 \cdot 5 \equiv 2 \pmod 9$, nên $x = 17 + 40 = 57$, modulo 180.
:::

## Bài tập

::: solution exr:zn-inverses
$7^{-1} \equiv 9 \pmod{31}$, vì $63 = 2 \cdot 31 + 1$. $11^{-1} \equiv 19 \pmod{26}$, như trong @chk:zn-computing. $9^{-1} \equiv 9 \pmod{40}$, vì $81 = 2 \cdot 40 + 1$. Còn 12 không có nghịch đảo modulo 30, vì $\gcd(12, 30) = 6$.
:::

::: solution exr:zn-solve-linear
1. $5^{-1} \equiv 7 \pmod{17}$, nên $x \equiv 21 \equiv 4$. Với $12x \equiv 18 \pmod{30}$, $d = 6$ và $2x \equiv 3 \pmod 5$, nên $x \equiv 4 \pmod 5$: các nghiệm là 4, 9, 14, 19, 24 và 29 (@pit:zn-divide-modulus). Với $14x \equiv 9 \pmod{21}$, $d = 7$ không chia hết 9, nên phương trình vô nghiệm.
2. Đặt $d = \gcd(a, n)$. Khi đó $n \mid a(b - c)$ khi và chỉ khi $\frac{n}{d} \mid \frac{a}{d}(b - c)$. Vì $\gcd(a/d, n/d) = 1$, điều này xảy ra khi và chỉ khi $\frac{n}{d} \mid b - c$ (@lem:div-coprime-divides).
:::

::: solution exr:zn-small-tables
Bỏ qua hàng và cột của 0, vốn chỉ chứa 0. Modulo 5, các hàng của 1, 2, 3, 4 là $1, 2, 3, 4$; $2, 4, 1, 3$; $3, 1, 4, 2$; $4, 3, 2, 1$. Cả bốn lớp đều khả nghịch, với $2 \cdot 3 = 1$, còn $1$ và $4$ là nghịch đảo của chính chúng. Modulo 6, các hàng của 1 đến 5 là $1, 2, 3, 4, 5$; $2, 4, 0, 2, 4$; $3, 0, 3, 0, 3$; $4, 2, 0, 4, 2$; $5, 4, 3, 2, 1$. Các phần tử khả nghịch là 1 và 5, mỗi phần tử là nghịch đảo của chính nó, còn 2, 3 và 4 là các ước của không.
:::

::: solution exr:zn-residue-systems
1. Có: $8k \equiv k \pmod 7$, nên các số dư là $0, 1, \dots, 6$.
2. Không: các số dư là $1, 4, 2, 2, 4, 1, 0$, và thiếu 3, 5 và 6.
3. Có: đây là bảy số mà hiệu của hai số bất kỳ có giá trị tuyệt đối không quá 6, nên không có hai số nào đồng dư.
:::

::: solution exr:zn-crt-noncoprime
1. $\gcd(12, 18) = 6$ chia hết $11 - 5$. Đặt $x = 5 + 12t$; khi đó $12t \equiv 6 \pmod{18}$, nên $2t \equiv 1 \pmod 3$ và $t \equiv 2$. Vậy $x \equiv 29 \pmod{36}$.
2. $\gcd(10, 15) = 5$ chia hết $8 - 3$. Đặt $x = 3 + 10t$; khi đó $10t \equiv 5 \pmod{15}$, nên $t \equiv 2 \pmod 3$. Vậy $x \equiv 23 \pmod{30}$.
3. $\gcd(6, 4) = 2$ không chia hết $2 - 1$: $x$ sẽ vừa lẻ vừa chẵn. Hệ vô nghiệm.
:::

::: solution exr:zn-square-roots-of-one
1. Các nghiệm thỏa mãn $p^k \mid (x - 1)(x + 1)$. Hai thừa số hơn kém nhau 2, nên số nguyên tố lẻ $p$ chia hết nhiều nhất một trong hai thừa số, và $p^k$ chia hết thừa số đó. Vậy $x \equiv 1$ hoặc $x \equiv -1$, hai lớp khác nhau.
2. Modulo 2 nghiệm là 1, và modulo 4 các nghiệm là 1 và 3. Cho $k \geq 3$. Một nghiệm $x$ là số lẻ, nên $x - 1$ và $x + 1$ đều chẵn, và một trong hai số bằng $2$ nhân một số lẻ. Vậy $2^k$ chia hết tích khi và chỉ khi $2^{k-1}$ chia hết thừa số còn lại, tức là khi $x \equiv \pm 1 \pmod{2^{k-1}}$. Điều này cho bốn lớp $1$, $-1$, $1 + 2^{k-1}$ và $-1 + 2^{k-1}$ modulo $2^k$.
3. Theo @prop:zn-root-count, $N(n) = 2^r c$, trong đó $r$ là số các số nguyên tố lẻ chia hết $n$. Thừa số $c$ bằng 1, 1, 2 hoặc 4 khi số mũ của 2 trong $n$ là 0, 1, 2 hoặc ít nhất 3. Chẳng hạn $N(60) = 2^2 \cdot 2 = 8$, như trong @fig:zn-root-counts.
:::

::: solution exr:zn-wilson-13
$10! \equiv -1 \equiv 10 \pmod{11}$ theo định lý Wilson. Modulo 13, các cặp trong @fig:zn-wilson-pairs có tích bằng 1, nên $12! \equiv 1 \cdot 12 \equiv 12 \equiv -1$. Khi đó $11! \cdot 12 \equiv -1$, và $12 \equiv -1$, nên $11! \equiv 1 \pmod{13}$.
:::

::: solution exr:zn-half-factorial
Trong $(p - 1)! = \prod_{k=1}^{h} k (p - k)$, mỗi $p - k \equiv -k$. Vậy $-1 \equiv (p - 1)! \equiv (-1)^h (h!)^2$, và $(h!)^2 \equiv (-1)^{h+1} = (-1)^{(p+1)/2}$. Với $p \equiv 1 \pmod 4$, $(p + 1)/2$ là số lẻ, nên $x = h!$ thỏa mãn $x^2 \equiv -1$. Với $p = 13$, $6! = 720 \equiv 5$, và quả thật $25 = 26 - 1$.
:::

::: solution exr:zn-many-roots
1. Các nghiệm là 0, 1, 3 và 4: $3^2 = 9 \equiv 3$ và $4^2 = 16 \equiv 4$. Modulo 6, $x(x - 1) \equiv 0$ có thể xảy ra khi cả hai thừa số đều khác không, vì modulo 6 có các ước của không.
2. $2x^2 + 2x = 2x(x + 1)$ là bội của 4 với mọi $x$, vì $x(x + 1)$ chẵn. Bậc của nó modulo 4 là 2. Định lý Lagrange về phương trình đồng dư đa thức cần môđun là số nguyên tố, mà 4 không phải số nguyên tố.
:::

::: solution exr:zn-idempotents
Modulo 10: 0, 1, 5, 6. Modulo 12: 0, 1, 4, 9. Modulo 30: 0, 1, 6, 10, 15, 16, 21, 25. Modulo một lũy thừa của số nguyên tố $p^k$, ta có $p^k \mid e(e - 1)$ và $p$ chia hết nhiều nhất một trong hai thừa số nguyên tố cùng nhau $e$ và $e - 1$, nên $e \equiv 0$ hoặc $1$. Đó là hai nghiệm của $x^2 - x$ modulo mỗi lũy thừa trong $r$ lũy thừa của số nguyên tố, nên có $2^r$ nghiệm modulo $n$ theo @prop:zn-root-count.
:::

::: solution exr:zn-power-chain
1. $23 = (10111)_2$: 4 phép bình phương và 3 phép nhân, tức là 7 tích. $1000 = (1111101000)_2$: 9 phép bình phương và 5 phép nhân.
2. $x^2$, $x^3 = x^2 x$, $x^5 = x^3 x^2$, $x^{10}$, $x^{20}$ và $x^{23} = x^{20} x^3$.
3. $\varphi(100) = 40$ và $2002 = 40 \cdot 50 + 2$, nên $3^{2002} \equiv 3^2 = 9$. Bình phương liên tiếp với $2002 = (11111010010)_2$ cần 10 phép bình phương và 6 phép nhân, và lại cho 9.
:::

::: solution exr:zn-hensel-singular
Modulo 3, $x^3 \equiv x$ theo định lý Fermat nhỏ, nên nghiệm duy nhất là 1. Modulo 9, lập phương của 1, 4, 7 là $1, 64, 343$, đều $\equiv 1$, còn các lớp khác không rút gọn về 1 modulo 3. Vậy các nghiệm là 1, 4 và 7. Modulo 27, $f(1) = 0$ là bội của 27, nhưng $f(4) = 63$ và $f(7) = 342$ thì không. Vậy các nghiệm là 1, 10 và 19, tức là các nghiệm nâng từ 1. Đạo hàm $3x^2$ luôn $\equiv 0 \pmod 3$, nên nghiệm 1 không đơn, và các lớp $a + 3^j t$ hoặc đều là nghiệm, hoặc đều không phải nghiệm.
:::

::: hint exr:zn-wolstenholme
Ghép cặp $k$ với $p - k$: $\frac{1}{k} + \frac{1}{p-k} = \frac{p}{k(p - k)}$. Vậy tổng bằng $p$ nhân $S = \sum_{k=1}^{(p-1)/2} \frac{1}{k(p - k)}$, và ta chỉ cần chứng minh rằng $p$ chia hết tử số của $S$. Modulo $p$, $k(p - k) \equiv -k^2$, nên $S \equiv -\frac{1}{2} \sum_{k=1}^{p-1} k^{-2}$. Khi $k$ chạy qua các phần tử khả nghịch thì $k^{-1}$ cũng vậy, và $\sum_{k=1}^{p-1} k^2 = (p - 1)p(2p - 1)/6 \equiv 0$ khi $p \geq 5$.
:::

::: solution exr:zn-product-of-units
Ghép mỗi phần tử khả nghịch với nghịch đảo của nó. Một phần tử khả nghịch không phải là nghịch đảo của chính nó nằm trong một cặp có tích bằng 1. Một phần tử khả nghịch là nghịch đảo của chính nó là một nghiệm của $x^2 \equiv 1$, và mỗi nghiệm đều là phần tử khả nghịch. Vậy tích của tất cả các phần tử khả nghịch bằng tích các nghiệm. Modulo 15 các nghiệm là 1, 4, 11 và 14, với tích $616 \equiv 1$. Modulo 18 các nghiệm là 1 và 17, với tích $17 \equiv -1$.
:::

::: hint exr:zn-gauss-product
Với $n \geq 3$, một nghiệm $x$ của $x^2 \equiv 1$ không bao giờ $\equiv -x$, nên các nghiệm chia thành các cặp $\{x, -x\}$ với $x \cdot (-x) = -x^2 \equiv -1$. Vậy tích bằng $(-1)^{N(n)/2}$. Theo @exr:zn-square-roots-of-one, $N(n) = 2$ khi và chỉ khi $n = 4$, $p^k$ hoặc $2p^k$, và trong các trường hợp còn lại $N(n)$ là bội của 4.
:::

::: hint exr:zn-wilson-history
Thay $x$ bằng $-x$ trong @prop:zn-fermat-factor. Với $p$ lẻ, $p - 1$ chẵn, nên $(x + 1) \cdots (x + p - 1) \equiv x^{p-1} - 1$ theo từng hệ số. Hệ số của $x^{p-1-j}$ ở vế trái là $e_j$, nên $e_j \equiv 0$ với $1 \leq j \leq p - 2$. Lagrange đi đến cùng các đồng dư thức này theo một cách khác, bằng cách so sánh các hệ số của $(x + 1) P(x + 1)$ và $(x + p) P(x)$ với $P(x) = (x + 1) \cdots (x + p - 1)$ [@weil1984]. Sau đó đặt $x = 1$: $P(1) = p!$ là bội của $p$, nên $1 + e_1 + \dots + e_{p-1} \equiv 0$ và $(p - 1)! = e_{p-1} \equiv -1$.
:::

::: solution exr:zn-roots-compute
Với mỗi lũy thừa của số nguyên tố $p^k \leq 200$, đếm các $x$ thỏa mãn $x^2 \equiv a$ với từng $a$ bằng một vòng lặp theo $x$. Với $n = p_1^{k_1} \cdots p_r^{k_r}$, số đếm ứng với $a$ là tích các số đếm ứng với $a \bmod p_i^{k_i}$, và kết quả này khớp với một vòng lặp trực tiếp qua mọi $x$ modulo $n$. Phương trình đồng dư $x^2 \equiv 1$ có nhiều nghiệm nhất, 16 nghiệm, khi $n = 120 = 8 \cdot 3 \cdot 5$ và $n = 168 = 8 \cdot 3 \cdot 7$. Số nghiệm lớn nhất của một phương trình $x^2 \equiv a$ bất kỳ là 20, với $n = 200$ và $a = 25$: bốn nghiệm của $x^2 \equiv 1 \pmod 8$ nhân với năm nghiệm $0, 5, 10, 15, 20$ của $x^2 \equiv 0 \pmod{25}$.
:::
