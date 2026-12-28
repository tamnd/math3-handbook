---
title: "Bài tập"
source: content/C9-cryptography/05-rsa-encryption/exercises.md
source_hash: "6f456edc"
translator: agent
reviewed_by: ""
---

::: exercise exr:rsac-running-key {level=1}
Dùng khóa mẫu @eq:rsac-running-key.

1. Mã hóa $m = 123456$.
2. Giải mã bản mã của bạn bằng dạng phần dư Trung Hoa của @ex:rsac-crt-form: tính $c \bmod p$, $c \bmod q$, $m_1$, $m_2$ và $h$.
3. Vì sao bên nhận cũng có thể dùng $d = 686811$? Số mũ nào trong hai số mũ này tốn ít phép nhân hơn?
:::

::: exercise exr:rsac-broadcast-numbers {level=1}
Một bên gửi mã hóa một thông điệp với $e = 3$ cho ba người dùng có các môđun
$$ N_1 = 1050589 = 1019 \cdot 1031, \qquad N_2 = 1112989 = 1049 \cdot 1061, \qquad N_3 = 1203373 = 1091 \cdot 1103 . $$
Các bản mã là $c_1 = 221436$, $c_2 = 814763$ và $c_3 = 229854$. Tìm thông điệp bằng @alg:zn-crt và một phép lấy căn bậc ba nguyên, không dùng các nhân tử của các môđun. Những bản mã nào trong ba bản mã là cần thiết?
:::

::: exercise exr:rsac-roots-of-one {level=1}
Tìm bốn căn bậc hai của 1 theo môđun $N = 1032247 = 1019 \cdot 1013$ bằng định lý phần dư Trung Hoa, ở dạng $x = b + 1013 h$ của @ex:rsac-crt-form. Với mỗi căn $x$, tính $\gcd(x - 1, N)$, và so sánh với @fig:rsac-square-roots.
:::

::: exercise exr:rsac-oaep-invert {level=1}
Cho $G : \{0,1\}^{k_0} \to \{0,1\}^{k - k_0}$ và $H : \{0,1\}^{k - k_0} \to \{0,1\}^{k_0}$ là hai hàm bất kỳ. Với $M \in \{0,1\}^{k - k_0}$ và $r \in \{0,1\}^{k_0}$, đặt $s = M \oplus G(r)$ và $t = r \oplus H(s)$, như trong @eq:rsac-oaep với $M$ thay cho $m \,\|\, 0^{k_1}$.

1. Chứng minh rằng $(M, r) \mapsto (s, t)$ là một song ánh, và viết ra ánh xạ ngược của ánh xạ này.
2. Lấy các kích thước mẫu $k = 10$, $k_0 = 4$ và $k_1 = 2$. Có bao nhiêu thông điệp? Có bao nhiêu xâu $s \,\|\, t$ gồm 10 bit qua được phép kiểm tra các số 0 khi giải mã, và số xâu này là bao nhiêu phần của tất cả các xâu?
:::

::: exercise exr:rsac-one-message {level=2}
Chứng minh @prop:rsac-one-message. Chú ý ba điểm. Kẻ tấn công $\mathcal{A}$ chọn mỗi cặp sau khi đã thấy các câu trả lời cho các cặp trước đó. Kẻ tấn công có thể gửi ít hơn $t$ cặp. Trong trò chơi chọn bản mã, mỗi truy vấn của $\mathcal{A}$ phải là một truy vấn được phép của $\mathcal{B}$.
:::

::: exercise exr:rsac-broadcast-general {level=2}
1. Cho $e \ge 2$, cho $N_1, \ldots, N_e$ nguyên tố cùng nhau từng đôi một, cho $0 \le m < \min_i N_i$, và đặt $c_i = m^e \bmod N_i$. Chứng minh rằng có thể tính $m$ từ các cặp $(N_i, c_i)$ trong thời gian đa thức theo $\log M$ và $e$, trong đó $M = N_1 \cdots N_e$.
2. Chỉ ra bằng một ví dụ rằng $e - 1$ môđun không phải lúc nào cũng đủ cho phương pháp của phần 1.
3. Với $e = 65537$, phương pháp này cần bao nhiêu người dùng, và điều này nói gì về việc chọn $e$ trong @pit:rsac-small-e?
:::

::: exercise exr:rsac-common-modulus {level=2}
Hai người dùng có cùng môđun $N$ và các số mũ nguyên tố cùng nhau $e_1$ và $e_2$. Một thông điệp $m$, là một phần tử khả nghịch, được gửi cho cả hai người, dưới dạng $c_1 = m^{e_1} \bmod N$ và $c_2 = m^{e_2} \bmod N$.

1. Chỉ ra rằng bất kỳ ai cũng có thể tính $m$ từ $N$, $e_1$, $e_2$, $c_1$ và $c_2$, mà không cần khóa bí mật.
2. Lấy $N = 1032247$, $e_1 = 3$, $e_2 = 5$, $c_1 = 461920$ và $c_2 = 991695$. Tìm $m$.
3. Cuộc tấn công có cần $m$ là phần tử khả nghịch không?
:::

::: exercise exr:rsac-multiplicative {level=2}
Kẻ tấn công trong phần 3 của @prop:rsac-textbook-fails có thể nhân bản mã thách đấu với một số $r^e$ bất kỳ.

1. Với khóa mẫu, bản mã thách đấu là $c^* = 777777$. Kẻ tấn công truy vấn $c' = c^* \cdot 3^3 \bmod N$ và nhận câu trả lời $819837$. Tìm $c'$ và thông điệp $m_b$.
2. Cho $r$ là một phần tử khả nghịch phân phối đều. Chỉ ra rằng $c^* r^e \bmod N$ là một phần tử khả nghịch phân phối đều, độc lập với $c^*$. Vì sao bên nhận không thể phân biệt một truy vấn như vậy với một bản mã trung thực?
3. Một bên nhận chỉ trả lời các truy vấn $c$ với $c < N/2$, khi xem $c$ là số nguyên trong $\{0, \ldots, N - 1\}$. Điều này có chặn được cuộc tấn công không?
:::

::: exercise exr:rsac-gm-xor {level=2}
Cho $(N, z)$ là một khóa công khai của hệ mật Goldwasser-Micali trong @def:rsac-goldwasser-micali.

1. Cho $c_1$ và $c_2$ là các bản mã của các bit $b_1$ và $b_2$, với các lựa chọn độc lập. Chỉ ra rằng $c_1 c_2 \bmod N$ là một bản mã của $b_1 \oplus b_2$, có cùng phân phối với một lần mã hóa mới.
2. Chỉ ra rằng bất kỳ ai cũng có thể biến một bản mã $c$ thành một bản mã mới của cùng bit đó, mà không cần khóa bí mật.
3. Dùng phần 2 để đưa ra một kẻ tấn công có một truy vấn giải mã và lợi thế $\frac12$ trong trò chơi chọn bản mã.
4. Với $N = 1032247$ và $z = 2$, bit $0$ và bit $1$ đã được mã hóa thành $1000000$ và $967753$ trong @ex:rsac-gm. Số $1000000 \cdot 967753 \bmod N$ mã hóa bit nào? Kiểm tra câu trả lời của bạn bằng tiêu chuẩn Euler theo môđun $1019$.
:::

::: exercise exr:rsac-wiener-hand {level=2}
Chủ của khóa công khai $(N, e) = (1300547, 826163)$ đã chọn một số mũ bí mật nhỏ $d$, là một nghịch đảo của $e$ theo môđun $\varphi(N)$ như trong @thm:rsac-wiener. Hai số nguyên tố thỏa mãn $q < p < 2q$. Bạn không biết hai số này.

1. Tính các thương riêng $a_0, \ldots, a_5$ của $e/N$ bằng thuật toán Euclid, và các phân số hội tụ $k_i/d_i$ với $i \le 5$ bằng @thm:cfr-recurrence.
2. Chạy @alg:rsac-wiener trên các phân số hội tụ này và tìm $d$, $p$ và $q$. Bạn có thể dùng máy tính bỏ túi cho các phép nhân và các phép lấy căn bậc hai nguyên.
3. Kiểm tra rằng $d < N^{1/4}/3$. Tính $kN - ed$ và $|e/N - k/d|$, và so sánh số thứ hai với cận $1/(2d^2)$ của @lem:rsac-legendre-rational.
:::

::: exercise exr:rsac-kem-plain-hash {level=2}
Trong cơ chế RSA của @sec:rsac-padding, thay tiên tri ngẫu nhiên bằng hàm cố định $H(x) = x \bmod 2^\ell$, với $2 \le \ell$ và $2^\ell < N$. Gọi $x^*$ là điểm của thách đấu.

1. Chỉ ra rằng truy vấn $c' = 2^e c^* \bmod N$ được phép, và câu trả lời của truy vấn này là $k' = (2x^* \bmod N) \bmod 2^\ell$. Với khóa mẫu, $x^* = 2024$ và $\ell = 8$, tính $c'$ và $k'$.
2. Chỉ ra cách $k'$ cho $x^* \bmod 2^{\ell - 1}$. Gợi ý: $2x^* \bmod N$ là $2x^*$ hoặc $2x^* - N$, và $N$ là số lẻ.
3. Dựng một kẻ tấn công có một truy vấn và lợi thế $\frac12 - 2^{-\ell}$.
4. Bước nào của chứng minh @thm:rsac-rsa-kem không đúng với hàm $H$ này, và bước đó cần sự kiện nào về máy tiên tri của @sec:hmsg-random-oracle?
:::

::: exercise exr:rsac-rabin-redundancy {level=2}
Một bên nhận dùng hệ mật Rabin của @sec:rsac-rabin với $N = 1203373 = 1091 \cdot 1103$. Cả hai số nguyên tố đều $\equiv 3 \pmod 4$. Một thông điệp là một khối $m_0$ gồm 10 bit được viết hai lần, $m = 2^{10} m_0 + m_0 = 1025 m_0$ với $0 \le m_0 < 1024$. Vậy 20 bit của $m$ có hai nửa bằng nhau. Bên nhận nhận được bản mã $c = 873854$.

1. Tính $c \bmod 1091$ và $c \bmod 1103$, và một căn bậc hai của mỗi số bằng @prop:qres-root-3-mod-4.
2. Ghép các căn thành bốn căn bậc hai của $c$ theo môđun $N$ bằng @alg:zn-crt, ở dạng $x = b + 1103 h$ với $b = x \bmod 1103$.
3. Căn nào có dạng của một thông điệp, và $m_0$ bằng bao nhiêu? Với mỗi căn $z$ khác, tính $\gcd(z - x, N)$, trong đó $x$ là căn vừa tìm. Những căn nào cho một nhân tử?
4. Có bao nhiêu số trong $\{0, \ldots, N - 1\}$ có dạng của một thông điệp? Nếu một căn sai là một số phân phối đều theo môđun $N$, thì khả năng căn đó có dạng này là bao nhiêu? Vì sao đây là một lập luận kinh nghiệm chứ không phải một chứng minh?
:::

::: exercise exr:rsac-phi-factoring {level=3}
Cho $N = pq$ với các số nguyên tố phân biệt.

1. Chỉ ra rằng có thể tính $p$ và $q$ từ $N$ và $\varphi(N)$ bằng một vài phép nhân và một phép lấy căn bậc hai nguyên. Thực hiện việc này với $N = 1032247$ và $\varphi(N) = 1030216$.
2. Suy ra rằng một thuật toán tính được $\varphi(N)$ với xác suất $\varepsilon$, khi môđun lấy từ $\mathrm{GenRSA}$, dẫn đến một thuật toán phân tích các môđun đó với xác suất $\varepsilon$, và ngược lại.
3. Chỉ ra rằng $\lambda_C(N)$ cũng cho các nhân tử trong thời gian kỳ vọng đa thức. Vì sao phương pháp của phần 1 không áp dụng trực tiếp được cho $\lambda_C(N)$?
:::

::: exercise exr:rsac-order-bound {level=3}
Cho $N$ là số lẻ có đúng $k \ge 2$ ước nguyên tố phân biệt.

1. Chứng minh rằng một phần tử khả nghịch $a$ phân phối đều theo môđun $N$ thất bại trong @prop:rsac-order-factoring với xác suất không vượt quá $2^{1-k}$.
2. Chỉ ra rằng cận này là chính xác khi mọi ước nguyên tố $p_i$ của $N$ đều có $p_i \equiv 3 \pmod 4$ và xuất hiện với số mũ một.
3. Điều gì xảy ra với $N = p^2$, khi $k = 1$?
:::

::: exercise exr:rsac-crt-fault {level=3}
Một bên nhận giải mã bằng dạng phần dư Trung Hoa của @ex:rsac-crt-form. Một lỗi phần cứng làm cho một trong hai nửa bị sai, và bên nhận gửi lại kết quả.

1. Với khóa mẫu, bản mã là $c = 461920$. Nửa theo môđun $p$ là đúng, $m_1 = 1005$, nhưng nửa theo môđun $q$ cho $1010$ thay cho $1011$. Tính kết quả sai $m'$.
2. Chỉ ra rằng $\gcd(m'^3 - c, N) = 1019$. Chứng minh trong trường hợp tổng quát rằng nếu $m' \equiv m \pmod p$ và $m' \not\equiv m \pmod q$, thì $\gcd(m'^e - c \bmod N, N) = p$, nên kẻ tấn công không cần $m$ và cũng không cần $d$.
3. Phép kiểm tra nào trước khi trả lời chặn được cuộc tấn công này, và phép kiểm tra đó tốn bao nhiêu?
:::

::: exercise exr:rsac-self-reduction {level=3}
Cho $(N, e)$ là một khóa RSA, và gọi $G$ là tập các phần tử khả nghịch $y$ mà trên đó một thuật toán $\mathcal{A}$ trả về số $x$ với $x^e = y$. Giả sử $|G| \ge \varepsilon \varphi(N)$ với $\varepsilon > 0$.

1. Đưa ra một thuật toán gọi $t$ lần thuật toán $\mathcal{A}$ và, với mỗi phần tử khả nghịch $y$, tìm được $x$ với $x^e = y$, trừ khi xảy ra một biến cố có xác suất không vượt quá $(1 - \varepsilon)^t$. Gợi ý: nhân $y$ với $r^e$, trong đó $r$ là một phần tử khả nghịch phân phối đều.
2. Số $t$ phải lớn đến mức nào để xác suất sai nhỏ hơn $\delta$?
3. Giải thích vì sao điều này chỉ ra rằng bài toán RSA với một khóa cố định hoặc là khó với gần như mọi $y$, hoặc là dễ với mọi $y$.
:::

::: exercise exr:rsac-sieve-step {level=3}
Chạy các bước cuối của @alg:rsac-quadratic-sieve trên $N = 1607329$ với $B = 13$, nên $s = \lfloor \sqrt N \rfloor = 1267$.

1. Tìm cơ sở nhân tử.
2. Năm trong số các hệ thức với $x = 1268, \ldots, 1327$ là
$$ \begin{aligned} Q(1268) &= 495, & Q(1273) &= 13200, & Q(1279) &= 28512, \\ Q(1313) &= 116640, & Q(1327) &= 153600 . \end{aligned} $$
Phân tích các giá trị này trên cơ sở nhân tử và viết các vectơ theo môđun 2 của chúng.

3. Tìm mọi tập khác rỗng $S$ gồm các hệ thức trong năm hệ thức này có tổng các vectơ bằng không, bằng phép khử Gauss trên $\mathbb{F}_2$.
4. Với mỗi tập, tính $X$ và $Y$ như trong bước 8 và tính $\gcd(X - Y, N)$. Những tập nào cho một nhân tử của $N$?
5. Trong cùng khoảng đó, $Q(1295) = 69696 = 264^2$. Riêng hệ thức này cho gì, và vì sao?
:::

::: exercise exr:rsac-partial-message {level=4 source=coppersmith1997}
Cho $(N, e)$ là một khóa RSA với $e = 3$, và dùng @prop:rsac-coppersmith làm công cụ.

1. Thông điệp là $m = m_0 + x_0$ với $m_0$ đã biết và $0 \le x_0 < N^{1/3 - \epsilon}$. Chỉ ra rằng kẻ tấn công tìm được $x_0$ từ $c = m^3 \bmod N$ trong thời gian đa thức theo $\log N$ và $1/\epsilon$.
2. Bây giờ phần chưa biết nằm ở giữa: $m = A + 2^j x_0$ với $A$ đã biết và $0 \le x_0 < N^{1/3 - \epsilon}$. Biến đa thức thành đa thức monic và hoàn thành cuộc tấn công.
3. Vì sao điều này không mâu thuẫn với giả thiết RSA, theo đó khó tìm $m$ từ $m^3$?
4. Với $e = 65537$, cùng phương pháp đó tìm được bao nhiêu bit chưa biết khi $N$ có 2048 bit?
:::

::: exercise exr:rsac-bleichenbacher {level=4 source=bleichenbacher1998}
Cuộc tấn công của @alg:rsac-bleichenbacher [@bleichenbacher1998], đầy đủ. Cho $N$ có $k \ge 12$ byte và đặt $B = 256^{k-2}$, sao cho $N \ge 256 B$. Bản mã $c = m^e \bmod N$ là trung thực, nên $2B \le m < 3B$ và $s_0 = 1$.

1. Chỉ ra rằng không có $s$ nào với $2 \le s \le N/(3B)$ làm cho $c\,s^e \bmod N$ hợp khuôn.
2. Chứng minh rằng $m$ nằm trong một đoạn của mỗi $M_i$, và thuật toán trả về $m$ nếu thuật toán dừng.
3. Chỉ ra rằng mỗi đoạn của $M_i$ có nhiều nhất $\lfloor (B-1)/s_i \rfloor + 1$ số nguyên, và bước 2c cho $s_i \ge 2s_{i-1} - 1$. Giả sử các bước $t+1, \ldots, t+j$ đều dùng bước 2c. Cần $j$ lớn đến mức nào để mỗi đoạn của $M_{t+j}$ là một số duy nhất?
4. Cho $M_{i-1}$ là một đoạn $[a, b]$. Chỉ ra rằng bước 3 có nhiều nhất $\lfloor (s_i (b - a) + B - 1)/N \rfloor + 1$ giá trị của $r$. Điều này cho gì với $i = 1$?
5. Dùng mô hình kinh nghiệm: $ms \bmod N$ phân phối đều theo môđun $N$, và $k - 2$ byte cuối của một số trong cửa sổ phân phối đều. Chỉ ra rằng một số trong cửa sổ là một khối đúng khuôn dạng với xác suất $p = (255/256)^8 (1 - (255/256)^{k-10})$. Tính $p$ với $k = 32$ và $k = 128$. Bước 2a cần trung bình bao nhiêu truy vấn nếu $N/B = 53164$ và $k = 32$, và nếu $N/B = 2^{16}$ và $k = 128$? Lần chạy của @ex:rsac-bleichenbacher cần 61047 truy vấn cho $s_1$. Điều đó có đáng ngạc nhiên không?
:::

::: exercise exr:rsac-order-compute {level=2 compute=true}
Các hàm `Order` và `FactorWithOrder` của gói `rsa` thuộc về @alg:rsac-order-factoring. Với $N = 1032247$, tìm cấp của 2 và các nhân tử mà cấp đó cho, như trong @ex:rsac-order-factoring. Sau đó làm tương tự với $a = 3$ và $a = 6$. Trong mỗi trường hợp, nhân tử nào đến từ $\gcd(a^{r/2} - 1, N)$, và mỗi lần tìm cấp tốn bao nhiêu phép nhân?
:::

::: exercise exr:rsac-lean {level=2 lean=true}
@lem:rsac-carmichael dựa trên một sự kiện theo môđun một số nguyên tố: nếu $ed = (p - 1)k + 1$, thì $x^{ed} = x$ với mỗi $x$ trong $\mathbb{Z}/p\mathbb{Z}$. Chứng minh sự kiện này trong Lean bằng `ZMod.pow_card_sub_one_eq_one`, là định lý Fermat nhỏ cho một phần tử khả nghịch $a \ne 0$ của `ZMod p`. Xét riêng trường hợp $x = 0$.

```lean
example (p : ℕ) [Fact p.Prime] (e d k : ℕ) (h : e * d = (p - 1) * k + 1) (x : ZMod p) :
    x ^ (e * d) = x := by
  sorry
```
:::
