---
title: "Các tích nhanh"
source: content/C9-cryptography/11-post-quantum/03-pqcs-ntt.md
source_hash: "1468542e"
translator: agent
reviewed_by: ""
---

Các lược đồ của FIPS 203 và FIPS 204 tính nhiều tích trong vành $R_q = \mathbb{Z}_q[X]/(X^n + 1)$ của @def:pqcs-ring, với $n = 256$. Quy tắc của @eq:pqcs-negacyclic nhân mỗi hệ số của một thừa số với mỗi hệ số của thừa số kia, nên quy tắc này tốn $n^2 = 65536$ phép nhân trong $\mathbb{Z}_q$. Khi $q$ là một số nguyên tố với $q \equiv 1 \pmod{2n}$, một phép biến đổi biến tích trong $R_q$ thành $n$ tích riêng rẽ trong $\mathbb{Z}_q$, và bản thân phép biến đổi tốn $(n/2) \log_2 n = 1024$ phép nhân.

## Các nghiệm của $X^n + 1$

Cho $n$ là một lũy thừa của 2, và cho $q$ là một số nguyên tố với $q \equiv 1 \pmod{2n}$. Nhóm $\mathbb{Z}_q^\times$ là nhóm cyclic cấp $q - 1$ (@prop:fab-field-cyclic). Nếu $g$ sinh ra nhóm này, thì $\psi = g^{(q-1)/(2n)}$ có cấp $2n$. Khi đó $\psi^n$ có cấp 2, và trong một trường, phần tử duy nhất có cấp 2 là $-1$, vì $x^2 = 1$ có nghĩa là $(x - 1)(x + 1) = 0$. Vậy $\psi^n = -1$, và với mỗi $i$,
$$ (\psi^{2i+1})^n = (\psi^n)^{2i+1} = (-1)^{2i+1} = -1 . $$
Các số $\psi, \psi^3, \dots, \psi^{2n-1}$, gồm $n$ số, là phân biệt, vì $\psi$ có cấp $2n$, và mỗi số là một nghiệm của $X^n + 1$. Một đa thức bậc $n$ có nhiều nhất là $n$ nghiệm, nên
$$ X^n + 1 = \prod_{i=0}^{n-1} (X - \psi^{2i+1}) \quad \text{trong } \mathbb{Z}_q[X] . $$ {#eq:pqcs-linear-split}
Điều này phù hợp với @thm:cycl-mod-q. Đa thức $X^n + 1$ là đa thức chia đường tròn $\Phi_{2n}$, và đa thức này phân tích được thành các nhân tử bậc nhất theo môđun $q$ đúng khi $q \equiv 1 \pmod{2n}$.

::: theorem thm:pqcs-ntt (Biến đổi lý thuyết số)
Cho $n$ là một lũy thừa của 2, cho $q$ là một số nguyên tố với $q \equiv 1 \pmod{2n}$, và cho $\psi \in \mathbb{Z}_q$ có cấp $2n$. Với $a \in R_q$, đặt
$$ \mathrm{NTT}(a) = \big( a(\psi), a(\psi^3), \dots, a(\psi^{2n-1}) \big) \in \mathbb{Z}_q^n . $$
Khi đó $\mathrm{NTT}$ là một đẳng cấu vành từ $R_q$ lên $\mathbb{Z}_q^n$, trong đó $\mathbb{Z}_q^n$ có phép nhân theo tọa độ. Ánh xạ ngược của nó biến $(\hat a_0, \dots, \hat a_{n-1})$ thành đa thức có các hệ số
$$ a_j = n^{-1} \psi^{-j} \sum_{i=0}^{n-1} \hat a_i \, \psi^{-2ij} \qquad (0 \le j < n) . $$ {#eq:pqcs-intt}
Vậy với mọi $a, b \in R_q$, ta có $ab = \mathrm{NTT}^{-1}\big(\mathrm{NTT}(a) \odot \mathrm{NTT}(b)\big)$, trong đó $\odot$ là phép nhân theo tọa độ.
:::

::: proof
Ánh xạ được xác định tốt. Nếu $a' = a + (X^n + 1) h$, thì $a'$ và $a$ nhận cùng giá trị tại mỗi nghiệm của $X^n + 1$. Phép tính giá trị tại một điểm là một đồng cấu vành từ $\mathbb{Z}_q[X]$ vào $\mathbb{Z}_q$, nên $\mathrm{NTT}$ là một đồng cấu vành.

Đặt $\omega = \psi^2$, một phần tử cấp $n$. Với một số nguyên $k$, đặt $S_k = \sum_{i=0}^{n-1} \omega^{ik}$. Khi đó $\omega^k S_k = S_k$, vì phép nhân với $\omega^k$ chỉ hoán vị vòng các số hạng. Vậy $S_k = 0$ khi $\omega^k \ne 1$, và $S_k = n$ khi $n \mid k$. Bây giờ đặt $\hat a = \mathrm{NTT}(a)$, nên $\hat a_i = \sum_{l} a_l \psi^{(2i+1)l}$. Với $0 \le j < n$,
$$ \sum_{i=0}^{n-1} \hat a_i \psi^{-2ij} = \sum_{l=0}^{n-1} a_l \psi^l \sum_{i=0}^{n-1} \omega^{i(l - j)} = \sum_{l=0}^{n-1} a_l \psi^l S_{l-j} = n \, a_j \psi^j , $$
vì $|l - j| < n$, nên $n \mid l - j$ chỉ khi $l = j$. Ở đây $n$ khả nghịch trong $\mathbb{Z}_q$, vì $q > 2n$. Vậy ánh xạ của @eq:pqcs-intt đảo ngược $\mathrm{NTT}$. Do đó $\mathrm{NTT}$ là đơn ánh, và cả hai tập đều có $q^n$ phần tử, nên $\mathrm{NTT}$ là một song ánh với ánh xạ ngược này. Khẳng định cuối cùng đúng vì $\mathrm{NTT}$ bảo toàn tích.
:::

Các tổng $S_k$ là tính trực giao của cơ sở Fourier của @prop:cip-dft-unitary, với một căn của đơn vị trong $\mathbb{Z}_q$ thay cho $e^{2\pi i/n}$. Thừa số thêm $\psi^{(2i+1)l} = \psi^l \omega^{il}$ ở mỗi phần tử tạo ra dấu khi vòng lại của $R_q$. Một chứng minh thứ hai dùng định lý số dư Trung Hoa cho các nhân tử của @eq:pqcs-linear-split, và chứng minh đó là @exr:pqcs-ntt-crt. Ánh xạ $\mathrm{NTT}$ là **biến đổi lý thuyết số**.

::: example ex:pqcs-ntt-small (Phép biến đổi với n = 4 và q = 17)
Ở đây $17 \equiv 1 \pmod 8$. Các lũy thừa của $\psi = 2$ theo môđun 17 là $2, 4, 8, 16, 15, 13, 9, 1$, nên $\psi$ có cấp 8 và $\psi^4 = 16 = -1$. Các nghiệm của $X^4 + 1$ là $\psi = 2$, $\psi^3 = 8$, $\psi^5 = 15$ và $\psi^7 = 9$.

Lấy $a = 1 + 2X$ và $b = 3 + X^3$. Theo quy tắc của @eq:pqcs-negacyclic, ta có $ab = 3 + 6X + X^3 + 2X^4 = 1 + 6X + X^3$, vì $X^4 = -1$. Bây giờ đến phép biến đổi. Các giá trị của $a$ tại $2, 8, 15, 9$ là $5, 0, 14, 2$, và các giá trị của $b$ là $11, 5, 12, 1$. Các tích theo tọa độ là $55, 0, 168, 2$, tức là $4, 0, 15, 2$ theo môđun 17. Các giá trị của $1 + 6X + X^3$ tại bốn nghiệm là $21, 561, 3466, 784$, tức là $4, 0, 15, 2$ theo môđun 17, đúng như định lý nói.

Công thức @eq:pqcs-intt khôi phục các hệ số. Ở đây $n^{-1} = 4^{-1} = 13$, $\psi^{-1} = 9$ và $\psi^{-2} = 13$. Với $j = 0$, tổng là $4 + 0 + 15 + 2 = 21$, và $13 \cdot 21 = 273 \equiv 1$. Với $j = 1$, tổng là $4 \cdot 1 + 0 \cdot 13 + 15 \cdot 16 + 2 \cdot 4 = 252 \equiv 14$, và $13 \cdot 9 \cdot 14 = 1638 \equiv 6$. Đây là hai hệ số đầu tiên của $ab$.
:::

## Phép bướm

Định lý cho một tích nhanh chỉ khi phép biến đổi nhanh. Việc tính giá trị trực tiếp tại $n$ điểm lại tốn $n^2$ phép nhân. Phương pháp nhanh tách $X^n + 1$ thành hai nửa, lặp đi lặp lại. Với mọi $s$ và $m$,
$$ X^{2m} - s^2 = (X^m - s)(X^m + s) . $$ {#eq:pqcs-halves}
Cho $r = r_{\mathrm{lo}} + X^m r_{\mathrm{hi}}$ có bậc nhỏ hơn $2m$, với $r_{\mathrm{lo}}$ và $r_{\mathrm{hi}}$ có bậc nhỏ hơn $m$. Vì $X^m \equiv s$ theo môđun $X^m - s$ và $X^m \equiv -s$ theo môđun $X^m + s$,
$$ r \bmod (X^m - s) = r_{\mathrm{lo}} + s \, r_{\mathrm{hi}}, \qquad r \bmod (X^m + s) = r_{\mathrm{lo}} - s \, r_{\mathrm{hi}} . $$ {#eq:pqcs-butterfly}
Cả hai số dư đều đến từ $m$ tích của $s$ với các hệ số của $r_{\mathrm{hi}}$. Cặp đường nối tạo ra $u + s v$ và $u - s v$ từ $u$ và $v$ là một phép bướm. Đặt $L = \log_2 n$, và gọi $\mathrm{BitRev}_L(k)$ là số có $L$ chữ số nhị phân là các chữ số của $k$ theo thứ tự ngược lại.

::: algorithm alg:pqcs-ntt (Phép biến đổi bằng các phép bướm)
Đầu vào: các hệ số $a_0, \dots, a_{n-1} \in \mathbb{Z}_q$ của $a \in R_q$, và $\psi$ có cấp $2n$. Đầu ra: $\hat a_i = a(\psi^{2 \, \mathrm{BitRev}_L(i) + 1})$ với $0 \le i < n$, ở vị trí của $a_i$.

1. Đặt $k \gets 1$ và $m \gets n/2$.
2. Khi $m \ge 1$:
3. $\quad$ với $\mathit{start} = 0, 2m, 4m, \dots, n - 2m$:
4. $\qquad$ đặt $s \gets \psi^{\mathrm{BitRev}_L(k)}$ và $k \gets k + 1$;
5. $\qquad$ với $j = \mathit{start}, \dots, \mathit{start} + m - 1$: đặt $t \gets s \, a_{j+m}$, rồi $a_{j+m} \gets a_j - t$ và $a_j \gets a_j + t$.
6. $\quad$ Đặt $m \gets m/2$.
7. Trả về $a_0, \dots, a_{n-1}$.
:::

Vì sao thuật toán đúng: hãy hình dung các nhân tử của $X^n + 1$ như một cây nhị phân. Nút ở độ sâu $\ell$ và vị trí $b$, với $0 \le b < 2^\ell$, là
$$ X^{n/2^\ell} - \psi^{e(\ell, b)}, \qquad e(\ell, b) = \frac{n \, (2 \, \mathrm{BitRev}_\ell(b) + 1)}{2^\ell} . $$
Gốc là $X^n - \psi^n = X^n + 1$. Với $\ell < L$, số mũ $e = e(\ell, b)$ là số chẵn. Việc đảo ngược $\ell + 1$ chữ số cho $\mathrm{BitRev}_{\ell+1}(2b) = \mathrm{BitRev}_\ell(b)$ và $\mathrm{BitRev}_{\ell+1}(2b+1) = 2^\ell + \mathrm{BitRev}_\ell(b)$. Vậy hai nút con có các số mũ $e/2$ và $e/2 + n$. Vì $\psi^{e/2 + n} = -\psi^{e/2}$, theo @eq:pqcs-halves với $s = \psi^{e/2}$, nút là tích của hai nút con của nó. Cùng cách đếm chữ số đó cho thấy $e/2 = \mathrm{BitRev}_L(2^\ell + b)$. Bước 4 gặp nút $(\ell, b)$ khi $k = 2^\ell + b$, nên bước này dùng đúng giá trị $s$ đó. Theo quy nạp trên $\ell$ và @eq:pqcs-butterfly, sau lượt có độ dài khối $m = n/2^{\ell+1}$, khối $b$ chứa số dư của $a$ theo môđun nút $(\ell + 1, b)$. Ở độ sâu $L$, nút là $X - \psi^{2 \, \mathrm{BitRev}_L(b) + 1}$, và số dư của $a$ theo môđun $X - x$ là $a(x)$.

Mỗi lượt tốn $n/2$ phép nhân, một phép nhân cho mỗi phép bướm, và có $L$ lượt. Vậy phép biến đổi tốn $(n/2) \log_2 n$ phép nhân trong $\mathbb{Z}_q$. Phép biến đổi ngược chạy các lượt theo thứ tự ngược lại. Từ $u = r_{\mathrm{lo}} + s r_{\mathrm{hi}}$ và $v = r_{\mathrm{lo}} - s r_{\mathrm{hi}}$, phép biến đổi ngược tính $u + v = 2 r_{\mathrm{lo}}$ và $s^{-1}(u - v) = 2 r_{\mathrm{hi}}$, và cuối cùng nhân mỗi hệ số với $2^{-L} = n^{-1}$. Khi đó một tích trong $R_q$ tốn hai phép biến đổi, $n$ phép nhân theo tọa độ và một phép biến đổi ngược, tức là khoảng $3 (n/2) \log_2 n + 2n$ phép nhân: 3584 với $n = 256$, so với 65536. @fig:pqcs-ntt cho thấy ba lượt với $n = 8$.

::: figure fig:pqcs-ntt {fig=c9-pqcs-ntt width=1.0}
@alg:pqcs-ntt với $n = 8$, $q = 17$ và $\psi = 3$, phần tử có cấp 16, trên các hệ số $1, 2, \dots, 8$. Mỗi lượt ghép cặp các hàng cách nhau $m = 4$, 2 và 1. Mỗi đường màu mang tích của giá trị ở hàng dưới với hằng số $s$ của khối, hằng số này được ghi ở giữa. Cột bên phải chứa các giá trị của $a$ tại $\psi^{2\,\mathrm{BitRev}_3(i) + 1}$, theo thứ tự đảo bit. Số phép nhân là 12, bằng $(8/2) \log_2 8$.
:::

## Hai số nguyên tố của các tiêu chuẩn

FIPS 203 dùng $n = 256$ và $q = 3329$ [@fips203]. Ở đây $q - 1 = 3328 = 2^8 \cdot 13$, nên $2n = 512$ không chia hết $q - 1$, và @alg:pqcs-ntt không thể đi tới đáy của cây.

::: proposition prop:pqcs-kyber-split (Sự phân tích theo môđun 3329)
Cho $q = 3329$. Khi đó 17 có cấp 256 trong $\mathbb{Z}_q^\times$, và không phần tử nào của $\mathbb{Z}_q^\times$ có cấp 512. Trong $\mathbb{Z}_q[X]$,
$$ X^{256} + 1 = \prod_{i=0}^{127} \big( X^2 - 17^{2 \, \mathrm{BitRev}_7(i) + 1} \big) , $$ {#eq:pqcs-kyber-split}
và 128 nhân tử này phân biệt và bất khả quy.
:::

Chứng minh là @exr:pqcs-kyber-split. Các nhân tử đến từ các bước chia đôi của @alg:pqcs-ntt, với các hằng số $17^{\mathrm{BitRev}_7(k)}$. Cây dừng ở độ sâu 7, nơi các nhân tử là $X^2 - 17^e$ với $e$ lẻ. Một căn bậc hai của $17^e$ sẽ có cấp 512, và 3329 không có phần tử nào có cấp này. Các bình phương lặp của 17 theo môđun 3329 là
$$ 17, \ 289, \ 296, \ 1062, \ 2642, \ 2580, \ 1729, \ 3328 , $$
nên $17^{128} = 3328 = -1$ và $17^{256} = 1$. Cấp của 17 chia hết 256 và không chia hết 128, nên cấp đó là 256. Theo @thm:cycl-mod-q, ta biết ngay số nhân tử. Đa thức $X^{256} + 1$ là $\Phi_{512}$, ta có $3329 \equiv 257 \pmod{512}$, và $257^2 = 66049 = 129 \cdot 512 + 1$. Vậy 3329 có cấp 2 theo môđun 512, và $\Phi_{512}$ là tích của $256/2 = 128$ nhân tử bất khả quy bậc 2. @fig:pqcs-splitting cho thấy cây này.

::: figure fig:pqcs-splitting {fig=c9-pqcs-splitting width=1.0}
Các nhân tử của $X^{256} + 1$ theo môđun 3329, theo @eq:pqcs-halves. Mỗi nút là tích của hai nút con $X^m - s$ và $X^m + s$ của nó. Cột bên trái cho bậc. 128 lá có bậc 2, và không lá nào phân tích được, vì 3329 không có căn của đơn vị cấp 512.
:::

Vậy FIPS 203 chạy bảy lượt của @alg:pqcs-ntt, với các hằng số $17^{\mathrm{BitRev}_7(k)}$ với $k = 1, \dots, 127$, bốn hằng số đầu tiên là $1729, 2580, 3289, 2642$. Kết quả chứa 128 số dư có bậc không vượt quá 1 [@fips203]. Hai số dư như vậy được nhân theo môđun $X^2 - \gamma$ bằng năm phép nhân trong $\mathbb{Z}_q$, vì $(a_0 + a_1 X)(b_0 + b_1 X) \equiv (a_0 b_0 + \gamma a_1 b_1) + (a_0 b_1 + a_1 b_0) X$. Phép biến đổi ngược nhân với $3303 = 128^{-1}$ theo môđun 3329.

FIPS 204 dùng $n = 256$ và $q = 8380417$ [@fips204]. Ở đây $q - 1 = 2^{13} \cdot 1023$, nên 512 chia hết $q - 1$. Tiêu chuẩn lấy $\zeta = 1753$, và $1753^{256} \equiv -1$ theo môđun $q$, nên 1753 có cấp 512. Mọi nhân tử của $X^{256} + 1$ đều bậc nhất, và @alg:pqcs-ntt chạy cả tám lượt.

::: check chk:pqcs-ntt
1. Với số nguyên tố nào trong các số 17, 97, 193 và 257 thì $X^{64} + 1$ phân tích được thành các nhân tử bậc nhất?
2. @alg:pqcs-ntt tốn bao nhiêu phép nhân trong $\mathbb{Z}_q$ với $n = 1024$?
3. Trong @ex:pqcs-ntt-small, tính hệ số $a_3$ của $ab$ từ @eq:pqcs-intt.
:::
