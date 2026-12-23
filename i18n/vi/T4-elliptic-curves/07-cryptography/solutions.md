---
title: Lời giải
source: content/T4-elliptic-curves/07-cryptography/solutions.md
source_hash: "9a64ec0c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eccr-dlp
1. Hệ số góc là $(3 \cdot 0 + 1)/(2 \cdot 1) = 1/2 \equiv 51$, vì $2 \cdot 51 = 102 \equiv 1$. Khi đó $x = 51^2 = 2601 \equiv 76$ và $y = 51(0 - 76) - 1 = -3877 \equiv 62$. Vậy $2(0, 1) = (76, 62)$, tức là $5G = 2 \cdot 55G$.
2. Eve thấy $E$, $G$, $A$ và $B$. Cô ấy không thấy $a$, $b$ hay $K$.
3. Cô ấy sẽ tính $K = bA = 11(11, 38)$, cũng là điểm $66G = (32, 28)$ mà Alice nhận được dưới dạng $6B$.
:::

::: answer chk:eccr-scalar
1. $13 = 1101_2$, nên các bội là 1, 2, 3, 6, 12, 13. Đó là 3 phép nhân đôi và 2 phép cộng, như @prop:eccr-double-add-cost cho với $L = 4$ và $s = 3$.
2. Điểm afin là $(53/2^2, 62/2^3)$. Ở đây $4^{-1} = 76$ và $8^{-1} = 38$ modulo 101, vì $304 = 3 \cdot 101 + 1$. Vậy $x = 53 \cdot 76 = 4028 \equiv 89$ và $y = 62 \cdot 38 = 2356 \equiv 33$.
3. $6 = 110_2$. Các cặp là $(0, 1)$, rồi $(1, 2)$ cho chữ số 1, $(3, 4)$ cho chữ số 1 và $(6, 7)$ cho chữ số 0.
:::

::: answer chk:eccr-attacks
1. Với $m = 2^{80}$, nó lưu khoảng $2^{80}$ điểm và thực hiện đến khoảng $2^{81}$ phép toán nhóm.
2. Nó giải 10 lôgarit trong một nhóm cấp 2, mỗi lôgarit cho một chữ số của $k$ modulo $2^{10}$, và một lôgarit trong một nhóm cấp $q$.
3. Đồng dư thức $6k \equiv 72 \pmod{105}$ chỉ xác định $k$ modulo 35, vì $\gcd(6, 105) = 3$. Kiểm tra ba ứng viên sẽ chọn ra giá trị đúng.
:::

::: answer chk:eccr-ecm
1. Modulo 599, cấp của $P$ là $640 = 2^7 \cdot 5$. Nhưng $7! = 2^4 \cdot 3^2 \cdot 5 \cdot 7$ chỉ chứa $2^4$, nên $640 \nmid 7!$, và $7!P$ không phải là $O$ modulo 599.
2. Khi đó mẫu số sẽ chia hết cho cả hai số nguyên tố, nên gcd của nó với $n$ sẽ là $n$. Phương pháp không thu được gì và chuyển sang đường cong tiếp theo.
3. $L_x[1, c] = \exp((c + o(1)) \ln x) = x^{c + o(1)}$, vì $(\ln \ln x)^0 = 1$. Và $L_x[0, c] = \exp((c + o(1)) \ln \ln x) = (\ln x)^{c + o(1)}$.
:::

::: answer chk:eccr-ecpp
1. $10631^{1/4} \approx 10.15$, nên $(10631^{1/4} + 1)^2 \approx 124.4$. Số nguyên tố 197 lớn hơn, đúng như định lý cần.
2. Chứng minh dùng việc $P' \bmod p$ có cấp đúng bằng $q$, suy từ $P' \bmod p \neq O$ và $q(P' \bmod p) = O$. Với $q$ là hợp số, cấp đó có thể là một ước thực sự nhỏ của $q$.
3. Định lý kiểm tra các giả thiết của nó bằng các phép tính modulo $N$ mà ai cũng có thể lặp lại. Việc $m$ được tìm ra bằng cách nào không đóng vai trò gì trong chứng minh.
:::

::: answer chk:eccr-ecdsa
1. $h + rd = 50 + 793 = 843 \equiv 42 \pmod{89}$. Khi đó $49 \cdot 42 = 2058 = 23 \cdot 89 + 11$, nên $s = 11$.
2. $w = s^{-1}$ sẽ không tồn tại. Hơn nữa $s = 0$ nghĩa là $h + rd \equiv 0$, điều này làm lộ $d = -h/r$, nên người ký không bao giờ gửi nó.
3. Cùng một $r$ nghĩa là $kG$ có cùng tọa độ $x$, nên số dùng một lần $k$ đã được dùng hai lần, sai khác dấu. Khi đó @prop:eccr-nonce-reuse cho khóa bí mật, với $-s_2$ thay cho $s_2$ nếu số dùng một lần thứ hai là $-k$.
:::

::: answer chk:eccr-link-d12
1. Đặt $u = \ln x$. Khi đó $\ln L_x[1/2, c] = c\sqrt{u \ln u}$. Với $k$ cố định và $\epsilon > 0$, $c\sqrt{u \ln u}/(k \ln u) \to \infty$ và $c\sqrt{u \ln u}/(\epsilon u) \to 0$ khi $u \to \infty$.
2. $n^{1/4} = 2^{\ell/4}$ với $\ell = \log_2 n$, nên nó là hàm mũ theo kích thước.
:::

## Bài tập

::: solution exr:eccr-f5-five
Với $2P$, hệ số góc là $(3 \cdot 0 + 1)/2 = 3$, vì $2 \cdot 3 = 6 \equiv 1$. Khi đó $x = 9 \equiv 4$ và $y = 3(0 - 4) - 1 = -13 \equiv 2$, nên $2P = (4, 2)$. Với $4P$, hệ số góc là $(3 \cdot 16 + 1)/4 = 49/4 \equiv 4/4 = 1$. Khi đó $x = 1 - 8 \equiv 3$ và $y = 1 \cdot (4 - 3) - 2 \equiv 4$, nên $4P = (3, 4)$. Với $5P = 4P + P$, hệ số góc là $(1 - 4)/(0 - 3) = 1$. Khi đó $x = 1 - 3 - 0 \equiv 3$ và $y = 1 \cdot (3 - 3) - 4 \equiv 1$, nên $5P = (3, 1)$. Kiểm tra: $27 + 3 + 1 = 31 \equiv 1 = 1^2$.
:::

::: solution exr:eccr-binary-100
$100 = 1100100_2$. Sau chữ số đầu, $R = P$. Các chữ số $1, 0, 0, 1, 0, 0$ cho $2P, 3P$, rồi $6P$, rồi $12P$, rồi $24P, 25P$, rồi $50P$, rồi $100P$. Đó là 6 phép nhân đôi và 2 phép cộng. Ở đây $L = 7$ và $s = 3$, nên @prop:eccr-double-add-cost cho $L - 1 = 6$ và $s - 1 = 2$.
:::

::: solution exr:eccr-toy-exchange
Theo @exr:eccr-f5-five, $A = 2G = (4, 2)$ và $B = 4G = (3, 4)$. Alice tính $2B$: hệ số góc là $(3 \cdot 9 + 1)/8 = 28/8 \equiv 3/3 = 1$, nên $x = 1 - 6 \equiv 0$ và $y = 1 \cdot (3 - 0) - 4 \equiv 4$. Điểm chung là $(0, 4)$. Bob nhận được $4A = 8G$, và $8G = -G = (0, 4)$ vì $G$ có cấp 9.
:::

::: solution exr:eccr-jacobian
Với $X = 91$, $Y = 1$, $Z = 1$: $S = 4 \cdot 91 = 364 \equiv 61$ và $M = 3 \cdot 91^2 + 1 = 24844 \equiv 99$. Khi đó $X' = 99^2 - 122 = 9679 \equiv 84$, $Y' = 99(61 - 84) - 8 = -2285 \equiv 38$ và $Z' = 2$. Bây giờ $2^{-1} = 51$, $51^2 \equiv 76$ và $51^3 \equiv 38$. Vậy $x = 84 \cdot 76 = 6384 \equiv 21$ và $y = 38 \cdot 38 = 1444 \equiv 30$. Đây là $4G = (21, 30)$.
:::

::: solution exr:eccr-lean-gcd
Tactic `norm_num` có một phần mở rộng tính `Nat.gcd` trên các số cụ thể.

```lean
import Mathlib.Tactic.NormNum.GCD

/-- The factor 599 of 455839 = 599 * 761, as a gcd. -/
example : Nat.gcd 455839 1198 = 599 := by norm_num
```

Ở đây $1198 = 2 \cdot 599$ và $455839 = 599 \cdot 761$, nên gcd là 599, một ước thực sự. Trong @fig:eccr-ecm, mẫu số 315074 đóng vai trò của 1198: nó bằng $2 \cdot 263 \cdot 599$, và gcd của nó với $n$ là 599.
:::

::: solution exr:eccr-bsgs-101
$Q = (55, 65)$ không nằm trong các bước nhỏ. Bước lớn là $-11G = (93, 17)$. Khi đó $Q - 11G = (50, 35)$, không được lưu, và $Q - 22G = (89, 33) = 3G$. Vậy $k = 2 \cdot 11 + 3 = 25$.
:::

::: solution exr:eccr-ecm-1715
Với $2P$: hệ số góc là $4/2$, và $2^{-1} \equiv 858$, nên $\lambda = 2$ và $2P = (4, 1706)$. Với $3(2P)$, nhân đôi $2P$: tử số là $3 \cdot 16 + 4 = 52$ và mẫu số là $2 \cdot 1706 \equiv 1697$, với nghịch đảo 1048. Vậy $\lambda \equiv 1331$ và $4P = (1673, 1210)$. Cộng $2P$: hệ số góc là $(1706 - 1210)/(4 - 1673) \equiv 496/46$, với $46^{-1} \equiv 261$, nên $\lambda \equiv 831$ và $6P = (1169, 869)$.

Với $4(6P)$, nhân đôi hai lần. Lần nhân đôi thứ nhất có tử số 837 và mẫu số $1738 \equiv 23$, với nghịch đảo 522. Vậy $\lambda \equiv 1304$ và $12P = (228, 1685)$. Lần nhân đôi thứ hai có mẫu số $2 \cdot 1685 \equiv 1655$, và $\gcd(1655, 1715) = 5$. Vậy $1715 = 5 \cdot 343$.

Modulo 5, đường cong có 8 điểm và $P$ có cấp 8, chia hết $4! = 24$. Modulo 7, $P$ có cấp 5, không chia hết 24. Vậy $24P$ là $O$ modulo 5 nhưng không phải modulo 7. Quả thật $1685 \equiv 0 \pmod 5$: modulo 5, $12P$ là một điểm cấp 2.
:::

::: solution exr:eccr-ladder-cost
Thang thực hiện một phép cộng và một phép nhân đôi cho mỗi chữ số trong 256 chữ số, nên là 512 phép toán, bất kể $n$ là gì. Ở lượt đầu $R_0 = O$ và chữ số là chữ số 1 đứng đầu, nên phép cộng $R_0 + R_1 = P$ là tầm thường, nhưng phép nhân đôi $2R_1 = 2P$ thì không. Vậy thang thực hiện 511 phép toán thật sự. Phương pháp nhân đôi và cộng thực hiện 255 phép nhân đôi và $s - 1$ phép cộng. Tốt nhất là $s = 1$ và nó thực hiện 255 phép toán. Trung bình $s - 1 \approx 127.5$, nên khoảng 383. Tệ nhất là $s = 256$ và nó thực hiện 510. Phương pháp nhân đôi và cộng chỉ cộng tại các chữ số 1, nên thời gian của nó làm lộ số các chữ số 1, và thời gian của mỗi bước làm lộ các chữ số. Thang làm cùng một khối lượng công việc tại mọi chữ số.
:::

::: solution exr:eccr-nonce-numbers
$h_2 + rd = 31 + 793 = 824 \equiv 23$, và $49 \cdot 23 = 1127 \equiv 59$. Vậy chữ ký là $(61, 59)$. Theo @eq:eccr-nonce, $k \equiv (50 - 31)/(11 - 59) = 19/(-48) \equiv 19/41$. Ở đây $41^{-1} \equiv 76$, vì $41 \cdot 76 = 3116 = 35 \cdot 89 + 1$, nên $k \equiv 19 \cdot 76 = 1444 \equiv 20$. Khi đó $d \equiv (11 \cdot 20 - 50)/61 = 170/61 \equiv 81/61$. Ở đây $61^{-1} \equiv 54$, nên $d \equiv 81 \cdot 54 = 4374 \equiv 13$.
:::

::: solution exr:eccr-pohlig-numbers
$n = 105 = 3 \cdot 5 \cdot 7$. Với $q = 3$: $35G = (28, 93)$ và $35Q = (28, 8) = -35G = 2 \cdot 35G$, nên $k \equiv 2 \pmod 3$. Với $q = 5$: $21G = (46, 76)$, $2 \cdot 21G = (86, 34) = 21Q$, nên $k \equiv 2 \pmod 5$. Với $q = 7$: $15G = (57, 44)$, và các bội của nó là $(3, 43)$, $(72, 96)$, $(72, 5)$, $(3, 58)$. Điểm cuối là $5 \cdot 15G = 15Q$, nên $k \equiv 5 \pmod 7$. Bây giờ $k \equiv 2 \pmod{15}$ cho 2, 17, 32, 47, và $47 \equiv 5 \pmod 7$. Vậy $k = 47$.
:::

::: solution exr:eccr-running-times
Với $u = \ln n$, $\log_2 L_n[1/3, c] = c\, u^{1/3} (\ln u)^{2/3} / \ln 2$ với $c \approx 1.923$. Điều này cho khoảng 86.8, 116.9, 138.7, 203.0 và 269.4 cho năm modulus. Các đường cong cho 80, 112, 128, 192 và 256. Hai cột tăng cùng tốc độ và chênh nhau từ 5 đến 13 bit. Phần $o(1)$ bị bỏ đi và các hằng số nhân của phép sàng giải thích khoảng chênh này, và bảng của NIST làm tròn theo kích thước đường cong.
:::

::: solution exr:eccr-ecm-compute
`TestECMTwelveDigits` trong `examples/T4/ecc` chạy phép tính này. Các đường cong $a = 1, \dots, 16$ thất bại: với mỗi đường cong, cấp của $P$ modulo $p$ và modulo $q$ có một ước nguyên tố lớn hơn $10^4$. Đường cong $a = 17$ tách $n$ tại $k = 6329$, sau 17 đường cong, và cho $p$. Modulo $p$, cấp của $P$ là
$$ 100000136674 = 2 \cdot 1399 \cdot 5647 \cdot 6329 , $$
số này nằm trong khoảng của @thm:ecff-hasse nên bằng $\#E(\mathbb{F}_p)$. Ước nguyên tố lớn nhất của nó là 6329, nên $6329!P = O$ modulo $p$ nhưng $6328!P$ thì không. Modulo $q$, cấp của $P$ là $2 \cdot 3 \cdot 13 \cdot 241 \cdot 26598541$, có một ước nguyên tố lớn hơn $10^4$. Vậy chỉ $p$ chia hết mẫu số.
:::

::: solution exr:eccr-ladder-proof
Trước lượt đầu, $(R_0, R_1) = (O, P) = (m_LP, (m_L + 1)P)$. Giả sử $R_0 = m_{i+1}P$ và $R_1 = (m_{i+1} + 1)P$ trước lượt cho $d_i$, và nhớ rằng $m_i = 2m_{i+1} + d_i$. Nếu $d_i = 0$, lượt này cho $2R_0 = 2m_{i+1}P = m_iP$ và $R_0 + R_1 = (2m_{i+1} + 1)P = (m_i + 1)P$. Nếu $d_i = 1$, nó cho $R_0 + R_1 = (2m_{i+1} + 1)P = m_iP$ và $2R_1 = (2m_{i+1} + 2)P = (m_i + 1)P$. Theo quy nạp, khẳng định đúng sau mọi lượt. Sau lượt cuối, $R_0 = m_0P = nP$. Mỗi lượt trong $L$ lượt thực hiện một phép cộng và một phép nhân đôi.
:::

::: solution exr:eccr-pohlig-proof
$G$ có cấp $n$, nên $H = (n/q)G$ có cấp $q$. Đặt $K_j = k_0 + k_1q + \dots + k_{j-1}q^{j-1}$. Vì $k \equiv K_e \pmod{q^e}$ và $j + 1 \leq e$, ta có $k - K_j = k_jq^j + uq^{j+1}$ với một số nguyên $u$. Khi đó
$$ \frac{n}{q^{j+1}}(Q - K_jG) = \frac{n}{q^{j+1}}(k - K_j)G = k_j \frac{n}{q}G + u\,nG = k_jH . $$
Vì $0 \leq k_j < q$ và $H$ có cấp $q$, điểm $k_jH$ xác định $k_j$. Vậy lần lượt có $k_0, k_1, \dots, k_{e-1}$, mỗi số từ một lôgarit trong $\langle H \rangle$, và chúng cho $k \bmod q^e$. Các modulus $q^e$ ứng với các số nguyên tố $q \mid n$ nguyên tố cùng nhau và có tích bằng $n$. Vậy định lý phần dư Trung Hoa cho $k \bmod n$.
:::

::: solution exr:eccr-ecm-proof
Nếu một phép nghịch đảo thất bại, mẫu số $d$ có $\gcd(d, n) > 1$, và trường hợp thứ nhất xảy ra. Giả sử mọi nghịch đảo đều tồn tại đến $k = B$, và $Q$ chưa bao giờ trở thành $O$ modulo $n$ trước đó. Đường cong modulo $p$ là một đường cong eliptic, vì $p \nmid 4a^3 + 27b^2$. Theo lập luận rút gọn của @sec:eccr-ecm, mỗi bước rút gọn modulo $p$ thành luật nhóm của $E(\mathbb{F}_p)$. Vậy sau bước ứng với $k$, $Q$ rút gọn thành $k!(P \bmod p)$. Tại $k = B$ điểm này là $O$, vì cấp của $P \bmod p$ chia hết $B!$. Một điểm afin modulo $n$ rút gọn thành một điểm afin modulo $p$. Vậy $Q = O$ modulo $n$, và trường hợp thứ hai xảy ra.
:::

::: solution exr:eccr-ecdsa-proof
Vì $N$ nguyên tố và $1 \leq s < N$, $s$ khả nghịch modulo $N$. Từ $s \equiv k^{-1}(h + rd)$, ta được $k \equiv s^{-1}(h + rd) = wh + wrd \equiv u_1 + u_2d \pmod N$. Vì $G$ có cấp $N$,
$$ X = u_1G + u_2Q = u_1G + u_2dG = (u_1 + u_2d)G = kG . $$
Vì $1 \leq k < N$ và $N$ là cấp của $G$, $X = kG \neq O$, và $x(X) \bmod N = x(kG) \bmod N = r$. Ngoài ra $1 \leq r, s < N$ theo bước ký. Vậy chữ ký vượt qua phép xác minh.
:::

::: solution exr:eccr-supersingular
(a) $\mathbb{F}_q^\times$ là nhóm cyclic cấp $q - 1 = 2^m - 1$. Với $m$ lẻ, $2^m \equiv 2 \pmod 3$, nên $3 \nmid q - 1$. Vậy phép lập phương là một song ánh của $\mathbb{F}_q^\times$, và nó giữ cố định 0.

(b) Ánh xạ $y \mapsto y^2 + y$ cộng tính trên $\mathbb{F}_2$, với hạt nhân $\{0, 1\}$. Vậy ảnh của nó có $q/2$ phần tử, và mỗi giá trị trong ảnh có hai nghịch ảnh. Vết thỏa mãn $\operatorname{Tr}(y^2) = \operatorname{Tr}(y)$, nên $\operatorname{Tr}(y^2 + y) = 0$ và ảnh nằm trong hạt nhân của $\operatorname{Tr}$. Vết là một đa thức khác không bậc $2^{m-1} < q$, nên nó không đồng nhất bằng 0, và hạt nhân của nó có $q/2$ phần tử. Vậy ảnh đúng bằng hạt nhân.

(c) Theo (b), $x$ cho hai điểm khi $\operatorname{Tr}(x^3) = 0$ và không cho điểm nào trong trường hợp còn lại. Theo (a), $x^3$ chạy khắp $\mathbb{F}_q$ khi $x$ chạy khắp trường này. Vậy có $2 \cdot q/2 = q$ điểm afin, và $\#E(\mathbb{F}_q) = q + 1$. Đường cong không kỳ dị, vì đạo hàm riêng theo $y$ là $2y + 1 = 1 \neq 0$. Vết Frobenius của nó là $q + 1 - \#E(\mathbb{F}_q) = 0$, và $2 \mid 0$, nên $E$ siêu kỳ dị.

(d) Cấp $N$ của một điểm cơ sở chia hết $q + 1$, số này chia hết $q^2 - 1$. Vậy cặp ghép Weil chuyển bài toán lôgarit trong $E(\mathbb{F}_q)$ vào $\mathbb{F}_{q^2}^\times$ [@washington2008, Chapter 5]. Ở đó phương pháp tính chỉ số (index calculus) chạy trong thời gian dưới mũ, nên đường cong này cho độ an toàn kém xa so với kích thước của nó gợi ý.
:::

::: solution exr:eccr-ecm-fixed-order
(a) Theo @prop:ecff-x3-minus-x, $\#E(\mathbb{F}_p) = p + 1$. Cấp của $P$ modulo $p$ chia hết cấp của nhóm, nên nó chia hết $p + 1$ và do đó chia hết $B!$. Ở đây $4a^3 + 27b^2 = -4$, nguyên tố cùng nhau với $p$. Vậy @thm:eccr-ecm-works áp dụng được: bước 4 gặp một mẫu số $d$ với $\gcd(d, n) > 1$, hoặc nó đi tới $Q = O$ modulo $n$.

(b) Trên đường cong này, cấp của $P$ chia hết $p + 1$, nên phương pháp chỉ tìm ra $p$ khi $p + 1$ đủ trơn. Đó là một điều kiện cố định đối với $p$, giống như điều kiện đối với $p - 1$ trong phương pháp của Pollard, và nó không thỏa mãn với hầu hết các $p$. Các đường cong ngẫu nhiên cho các cấp phân bố trên khoảng của @thm:ecff-hasse, nên mỗi đường cong mới là một cơ hội mới để có một cấp trơn.
:::
