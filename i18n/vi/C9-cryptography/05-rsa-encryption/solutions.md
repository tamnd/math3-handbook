---
title: "Lời giải"
source: content/C9-cryptography/05-rsa-encryption/solutions.md
source_hash: "25ce6fed"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rsac-opening
1. Vì $10^3 = 1000 < N$, bản mã là $c = 1000$, và $1000^{171703} \bmod N = 10$. Ở đây căn bậc ba nguyên của $c$ cũng cho thông điệp.
2. Mệnh đề không áp dụng được như đã phát biểu, vì $\mathrm{Enc}$ chọn ngẫu nhiên $r$. Nhưng $r$ không tác động lên thông điệp. Kẻ tấn công so sánh phần thứ hai của $c^*$ với $m_0^e \bmod N$, và có lợi thế $\frac12$. Vậy hệ mã này không có độ an toàn CPA.
3. Cận cho $0.2/4 = 0.05$.
:::

::: answer chk:rsac-hybrid
1. Cả hai phần. $\mathrm{Encaps}$ thực hiện các lựa chọn ngẫu nhiên mới, nên $c_1$ và khóa $k$ thay đổi, và $c_2$ là một bản mã dưới khóa mới.
2. Nếu truy vấn đến sau bản mã thách đấu, thì $c_2 \ne c_2^*$, vì $(c_1^*, c_2) \ne (c_1^*, c_2^*)$, nên truy vấn được phép trong @def:symc-cca. Nếu truy vấn đến trước bản mã thách đấu, thì truy vấn cũng được phép, vì định nghĩa đó cho phép các truy vấn giải mã vào bất kỳ lúc nào.
3. Cận cho $2 \cdot 2^{-60} + 2^{-60} = 3 \cdot 2^{-60}$.
:::

::: answer chk:rsac-assumption
1. Ta có $\lambda_C(253) = \operatorname{lcm}(10, 22) = 110$, và $3 \cdot 37 = 111$, nên nghịch đảo là $37$. Theo môđun $\varphi(N) = 220$, nghịch đảo là $147$, vì $3 \cdot 147 = 441 = 2 \cdot 220 + 1$. Hai số này khác nhau, nhưng $147 \equiv 37 \pmod{110}$.
2. Số mũ $t$ là số lẻ, nên $a^t = (-1)^t = N - 1$, và bình phương của số này là 1. Số hạng trước số 1 đầu tiên là $N - 1$, và bước 9 loại trường hợp này. Trong chứng minh, $u_p = u_q = 1$.
3. Có tám căn, theo @prop:qres-mod-n-count với ba số nguyên tố: $x \equiv \pm 1$ theo riêng từng môđun 3, 5 và 7. Ví dụ, $71 \equiv (-1, 1, 1)$ và $76 \equiv (1, 1, -1)$, với $71^2 = 5041 = 48 \cdot 105 + 1$ và $76^2 = 5776 = 55 \cdot 105 + 1$.
:::

::: answer chk:rsac-textbook
1. Vì $343000 = 70^3 < N$, thông điệp là căn bậc ba nguyên, $70$.
2. Kẻ tấn công nhận được $5 m_b \bmod N$, và nhân với $5^{-1} \bmod N = 412899$.
3. Chứng minh cần $m^3 < M$. Với $m$ lớn hơn, phần dư $X$ chỉ là $m^3 \bmod M$, và căn bậc ba của $X$ không phải là $m$. Ngoài ra, không gian thông điệp của người dùng thứ nhất là $\mathbb{Z}/N_1\mathbb{Z}$, nên người dùng này hoàn toàn không thể nhận một thông điệp $m \ge N_1$.
:::

::: answer chk:rsac-small-exponents
1. Ta có $N^{1/4}/3 \approx 10.62$, nên $d = 9$ và $d = 10$ thỏa mãn điều kiện, còn $d = 11$ thì không.
2. Ta có $\varphi(N) = N - (p + q - 1) < N$, và $1177389 > N$.
3. Khoảng một phần ba số bit, $2048/3 \approx 682$, ít hơn một chút khi $\epsilon > 0$.
:::

::: answer chk:rsac-padding
1. Điểm $4048$ không phải là $2024$, nên trong mô hình, $H(4048)$ là một xâu phân phối đều, độc lập với $H(2024)$. Để dùng hệ thức $4048 = 2 \cdot 2024$, kẻ tấn công phải biết căn $2024$ của $c^*$, và truy vấn $H(2024)$ của kẻ tấn công là biến cố $Q$ của chứng minh.
2. Thuật toán trả lời $T[c]$, và chọn ô này nếu ô này mới. Một truy vấn $u$ về sau với $u \equiv c^d$ nhận $T[u^e \bmod N] = T[c]$, cùng một ô.
3. $n = 2048 - 256 - 256 = 1536$ bit. Số hạng bằng $2^{40}/2^{256} = 2^{-216}$.
:::

::: answer chk:rsac-rabin
1. Các phần tử khả nghịch $2$, $5$, $16$ và $19$. Cặp $2, 5$ không có dạng $x, -x$, và $\gcd(5 - 2, 21) = 3$.
2. Số $1048565 = N - 2024 \equiv -2024$, và $(-x)^2 = x^2$.
3. Theo @exr:rsac-gm-xor, tích $792560$ mã hóa $0 \oplus 1 = 1$. Thật vậy, $792560^{509} \bmod 1019 = 1018 = -1$.
:::

::: answer chk:rsac-factoring
1. Ta có $N \equiv 2 \pmod{13}$, và 2 không phải là một bình phương theo môđun 13, vì $13 \equiv 5 \pmod 8$. Vậy $(N/13) = -1$, và 13 không chia hết giá trị $Q(x)$ nào.
2. Hệ thức tại $1006$: $6237 = 3^4 \cdot 7 \cdot 11$, và số mũ 4 của 3 là số chẵn.
3. Có. Số mũ của 2 trong các cấp là 1 với $1018 = 2 \cdot 509$ và 0 với $253$, và hai số mũ này khác nhau.
:::

## Bài tập

::: solution exr:rsac-running-key
1. Bản mã là $c = 123456^3 \bmod 1032247 = 767038$.
2. Ta có $c \bmod 1019 = 750$ và $c \bmod 1013 = 197$. Khi đó $m_1 = 750^{679} \bmod 1019 = 157$ và $m_2 = 197^{675} \bmod 1013 = 883$. Tiếp theo, $h = 849 \cdot (157 - 883) \bmod 1019 = 121$, và $m = 883 + 121 \cdot 1013 = 123456$.
3. Số $686811$ là nghịch đảo của 3 theo môđun $\varphi(N)$, một bội của $\lambda_C(N)$, nên $3 \cdot 686811 \equiv 1 \pmod{\lambda_C(N)}$ và @lem:rsac-carmichael áp dụng được. Với phương pháp bình phương và nhân, số $171703$ (18 bit, 12 chữ số 1) tốn $17 + 11 = 28$ phép nhân, và số $686811$ (20 bit, 13 chữ số 1) tốn $19 + 12 = 31$ phép nhân.
:::

::: solution exr:rsac-broadcast-numbers
Bắt đầu với $x = 221436$. Bước ứng với $N_2$ cho $v = (814763 - 221436) \cdot N_1^{-1} \bmod N_2 = 7892$ và $x = 221436 + 7892 \cdot 1050589 = 8291469824$. Bước ứng với $N_3$ cho $v = 0$, nên $X = 8291469824$, với $M = 1407096829288957333$. Căn bậc ba nguyên của $X$ là $2024$, và $2024^3 = X$ một cách chính xác. Vậy thông điệp là $2024$. Chỉ cần $c_1$ và $c_2$, vì $2024^3 < N_1 N_2 = 1169294000521$, và bước ứng với $N_3$ không thay đổi gì.
:::

::: solution exr:rsac-roots-of-one
Một căn có dạng $x = b + 1013 h$ với $b = x \bmod 1013$ và $h = 849 (a - b) \bmod 1019$, trong đó $a = x \bmod 1019$. Bốn cặp $(a, b) = (\pm 1, \pm 1)$ cho:

- Cặp $(1, 1)$: $x = 1$, và $\gcd(0, N) = N$.
- Cặp $(1, -1)$: $b = 1012$, $h = 678$, $x = 687826$, và $\gcd(687825, N) = 1019$.
- Cặp $(-1, 1)$: $b = 1$, $h = 340$, $x = 344421$, và $\gcd(344420, N) = 1013$.
- Cặp $(-1, -1)$: $x = 1032246$, và $\gcd(1032245, N) = 1$.

Đây là bốn góc của @fig:rsac-square-roots. Các căn $\pm 1$ chỉ cho các ước tầm thường.
:::

::: solution exr:rsac-oaep-invert
1. Định nghĩa $\Psi(s, t) = (s \oplus G(t \oplus H(s)),\ t \oplus H(s))$. Bắt đầu từ $(M, r)$, nên $s = M \oplus G(r)$ và $t = r \oplus H(s)$. Khi đó $t \oplus H(s) = r$, và $s \oplus G(r) = M$, nên $\Psi(s, t) = (M, r)$. Bắt đầu từ $(s, t)$ và đặt $(M, r) = \Psi(s, t)$, nên $r = t \oplus H(s)$ và $M = s \oplus G(r)$. Khi đó $M \oplus G(r) = s$, và $r \oplus H(s) = t$, nên ánh xạ biến $(M, r)$ thành $(s, t)$. Hai ánh xạ là ngược của nhau, nên cả hai đều là song ánh. Ta không dùng tính chất nào của $G$ và $H$, như trong @prop:owfn-feistel: mỗi bước cộng thêm một hàm của phần kia, và chính hàm đó xóa phần đã cộng.

2. Một thông điệp có $n = 10 - 4 - 2 = 4$ bit, nên có $16$ thông điệp. Một xâu $s \,\|\, t$ qua được phép kiểm tra khi và chỉ khi $\Psi(s, t) = (M, r)$ có một khối $M$ tận cùng bằng hai số 0. Có $2^4$ khối $M$ như vậy và $2^4$ giá trị của $r$, và song ánh của phần 1 cho $2^8 = 256$ xâu qua được phép kiểm tra. Số xâu này là $256/1024 = 1/4 = 2^{-k_1}$ của tất cả các xâu. Chương trình vẽ @fig:rsac-oaep kiểm tra số đếm này với 20 cặp $G$, $H$ ngẫu nhiên.
:::

::: solution exr:rsac-one-message
Với $0 \le i \le t$, gọi $H_i$ là trò chơi sau. Kẻ tấn công $\mathcal{A}$ nhận $pk$. Kẻ tấn công gửi các cặp lần lượt từng cặp một, và cặp thứ $j$ nhận câu trả lời $\mathrm{Enc}(pk, m_1^j)$ nếu $j \le i$ và $\mathrm{Enc}(pk, m_0^j)$ nếu $j > i$, với các lựa chọn ngẫu nhiên mới cho mỗi câu trả lời. Trong dạng chọn bản mã, các truy vấn nhận $\mathrm{Dec}(sk, c)$. Gọi $\pi_i$ là xác suất để $\mathcal{A}$ trả về 1 trong $H_i$. Trò chơi với $t$ cặp là $H_t$ khi $b = 1$ và là $H_0$ khi $b = 0$, nên theo @prop:secd-two-forms, $\mathrm{Adv}(\mathcal{A}) = \frac12 |\pi_t - \pi_0|$.

Thuật toán $\mathcal{B}$ nhận $pk$, chọn $I$ phân phối đều trong $\{1, \ldots, t\}$, và chạy $\mathcal{A}$ với $pk$. Thuật toán $\mathcal{B}$ trả lời cặp thứ $j$ khi $\mathcal{A}$ gửi cặp đó: với $j < I$ bằng $\mathrm{Enc}(pk, m_1^j)$, với $j > I$ bằng $\mathrm{Enc}(pk, m_0^j)$, cả hai đều được tính bằng $pk$, và với $j = I$, thuật toán gửi $(m_0^I, m_1^I)$ cho người thách đấu của mình và chuyển tiếp $c^*$. Nếu $\mathcal{A}$ dừng trước khi gửi cặp thứ $I$, thì $\mathcal{B}$ gửi cho người thách đấu của mình một cặp $(m, m)$ gồm một thông điệp và bỏ qua câu trả lời. Cuối cùng, $\mathcal{B}$ trả về bit của $\mathcal{A}$. Thuật toán $\mathcal{B}$ chạy $\mathcal{A}$ một lần và tính nhiều nhất là $t - 1$ bản mã.

Mỗi câu trả lời được tạo ra vào lúc $\mathcal{A}$ hỏi, với các lựa chọn ngẫu nhiên mới, và phân phối của câu trả lời chỉ phụ thuộc vào $j$ và vào các thông điệp của cặp. Vậy nếu bit của người thách đấu của $\mathcal{B}$ là 1, thì góc nhìn của $\mathcal{A}$ có phân phối của $H_I$, và nếu bit là 0, thì có phân phối của $H_{I-1}$. Nếu $\mathcal{A}$ dừng sớm, thì $H_I$ và $H_{I-1}$ đưa ra cùng các câu trả lời cho mọi cặp mà $\mathcal{A}$ đã gửi, nên điều này vẫn đúng. Theo phần 2 của @thm:secd-hybrid,
$$ \Pr[\mathcal{B} \text{ trả về } 1 \mid \text{bit } 1] - \Pr[\mathcal{B} \text{ trả về } 1 \mid \text{bit } 0] = \frac1t \sum_{i=1}^t (\pi_i - \pi_{i-1}) = \frac{\pi_t - \pi_0}{t} , $$
và @prop:secd-two-forms cho $\mathrm{Adv}(\mathcal{B}) = \frac12 |\pi_t - \pi_0|/t = \mathrm{Adv}(\mathcal{A})/t$.

Với các bản mã được chọn, $\mathcal{B}$ gửi mỗi truy vấn của $\mathcal{A}$ cho máy tiên tri của chính mình, và máy tiên tri trả lời bằng $\mathrm{Dec}(sk, \cdot)$, như trong $H_i$. Một truy vấn của $\mathcal{A}$ không bao giờ là một bản mã mà $\mathcal{A}$ đã nhận làm câu trả lời cho một cặp. Sau bản mã thách đấu, $c^*$ là một bản mã như vậy, nên $\mathcal{B}$ không bao giờ hỏi $c^*$, và mọi truy vấn của $\mathcal{B}$ đều được phép. Với $t$ đa thức, một $\mathrm{Adv}(\mathcal{B})$ không đáng kể cho một $\mathrm{Adv}(\mathcal{A}) = t \, \mathrm{Adv}(\mathcal{B})$ không đáng kể.
:::

::: solution exr:rsac-broadcast-general
1. Theo @thm:zn-crt-map, áp dụng $e - 1$ lần, có đúng một số $X$ với $0 \le X < M$ và $X \equiv c_i \pmod{N_i}$ với mọi $i$, và $e - 1$ bước của @alg:zn-crt tính được số đó. Số nguyên $m^e$ thỏa mãn cùng các đồng dư thức, và $0 \le m^e < N_1 \cdots N_e = M$ vì $m < N_i$ với mọi $i$. Vậy $X = m^e$ trong các số nguyên. Phép chia đôi trên $[0, N_1)$ tìm được căn bậc $e$ nguyên với khoảng $\log_2 N_1$ phép thử $y^e \le X$. Mỗi phép thử tốn nhiều nhất là $2 \log_2 e$ phép nhân các số nhỏ hơn $M$, nếu phép thử dừng ngay khi một lũy thừa vượt quá $X$. Mọi bước đều có thời gian đa thức theo $\log M$ và $e$.
2. Lấy $e = 3$, $N_1 = 1032247$, $N_2 = 1081519$ và $m = 10^6$. Khi đó $m < N_1, N_2$, nhưng $m^3 = 10^{18} > N_1 N_2 = 1116394743193$. Phần dư $X < N_1 N_2$ không phải là $m^3$, và căn bậc ba của phần dư này nhỏ hơn $10^{4.1}$, rất xa $m$.
3. Phương pháp cần 65537 người dùng nhận cùng một thông điệp. Đây là lý do @pit:rsac-small-e nói rằng lỗi không nằm ở số mũ: với đủ người dùng, cuộc tấn công thành công với mọi $e$, và chỉ một lựa chọn ngẫu nhiên trong mỗi lần mã hóa mới chặn được cuộc tấn công.
:::

::: solution exr:rsac-common-modulus
1. Vì $\gcd(e_1, e_2) = 1$, thuật toán Euclid mở rộng cho các số nguyên $a$ và $b$ với $a e_1 + b e_2 = 1$, và một trong hai số là số âm, chẳng hạn $b < 0$. Bản mã $c_2$ là một phần tử khả nghịch, vì $m$ là phần tử khả nghịch. Khi đó $c_1^a (c_2^{-1})^{-b} \equiv m^{a e_1 + b e_2} = m \pmod N$. Toàn bộ quá trình tốn một số phép nhân đa thức theo $\log N$.
2. Ở đây $2 \cdot 3 - 1 \cdot 5 = 1$, nên $m = c_1^2 c_2^{-1} \bmod N$. Với $c_2^{-1} = 65750$, ta được $m = 461920^2 \cdot 65750 \bmod N = 2024$.
3. Không. Nếu $m \ne 0$ không khả nghịch, thì nghịch đảo của $c_2$ không tồn tại, nhưng $\gcd(c_2, N) = \gcd(m, N)$ là $p$ hoặc $q$. Khi đó kẻ tấn công có các nhân tử và giải mã trực tiếp.
:::

::: solution exr:rsac-multiplicative
1. Ta có $c' = 777777 \cdot 27 \bmod N = 355039$. Câu trả lời là $c'^d = (c^*)^d \cdot 3^{ed} \equiv 3 m_b \pmod N$. Vậy $m_b = 819837 \cdot 3^{-1} \bmod N = 819837 \cdot 688165 \bmod N = 273279$, và thật vậy, $273279^3 \bmod N = 777777$.
2. Theo @lem:rsac-carmichael, $r \mapsto r^e$ là một hoán vị của các phần tử khả nghịch, nên $r^e$ là một phần tử khả nghịch phân phối đều. Với mỗi phần tử khả nghịch $c^*$, ánh xạ $u \mapsto c^* u$ cũng là một hoán vị của các phần tử khả nghịch. Vậy $c^* r^e$ phân phối đều với mỗi giá trị của $c^*$, và độc lập với $c^*$. Bản mã của một phần tử khả nghịch phân phối đều cũng là một phần tử khả nghịch phân phối đều, nên truy vấn trông giống như một bản mã trung thực của một thông điệp chưa biết.
3. Không. Ánh xạ $x \mapsto N - x$ biến các phần tử khả nghịch nhỏ hơn $N/2$ thành các phần tử khả nghịch lớn hơn $N/2$, nên đúng một nửa số phần tử khả nghịch nhỏ hơn $N/2$. Kẻ tấn công chọn $r$ cho đến khi $c^* r^e \bmod N < N/2$, và theo phần 2, việc này cần trung bình 2 lần thử.
:::

::: solution exr:rsac-gm-xor
1. Viết $c_i = z^{b_i} x_i^2$. Khi đó $c_1 c_2 = z^{b_1 + b_2} (x_1 x_2)^2$. Nếu $b_1 + b_2 \le 1$, tích này là $z^{b_1 \oplus b_2} w^2$ với $w = x_1 x_2$. Nếu $b_1 = b_2 = 1$, tích này là $z^0 w^2$ với $w = z x_1 x_2$. Trong cả hai trường hợp, $w$ là tích của một phần tử khả nghịch cố định với $x_1$, và $x_1$ phân phối đều và độc lập với phần còn lại. Vậy $w$ là một phần tử khả nghịch phân phối đều, và $c_1 c_2$ có cùng phân phối với một lần mã hóa mới của $b_1 \oplus b_2$.
2. Nhân $c$ với $x^2$, trong đó $x$ là một phần tử khả nghịch phân phối đều mới. Đây là tích với một bản mã của 0, nên theo phần 1, kết quả là một bản mã mới của cùng bit đó. Việc này chỉ cần $N$.
3. Kẻ tấn công gửi $m_0 = 0$ và $m_1 = 1$ và nhận $c^*$. Kẻ tấn công yêu cầu giải mã $c' = 4 c^* \bmod N$, tích với $2^2$. Vì $c^*$ là phần tử khả nghịch và $4 \not\equiv 1 \pmod N$, truy vấn không phải là $c^*$, nên truy vấn được phép. Nếu $c^* = z^b x^2$, thì $c' = z^b (2x)^2$, và $2x$ là phần tử khả nghịch vì $N$ lẻ. Vậy câu trả lời là bit $b$, và kẻ tấn công luôn đúng.
4. Số $1000000 \cdot 967753 \bmod N = 792560$ mã hóa $0 \oplus 1 = 1$. Tiêu chuẩn Euler cho cùng kết quả: $792560^{509} \bmod 1019 = 1018 = -1$, nên số này không phải là một bình phương theo môđun 1019.
:::

::: solution exr:rsac-wiener-hand
1. Thuật toán Euclid trên $e/N = 826163/1300547$ cho
$$ \begin{aligned} 826163 &= 0 \cdot 1300547 + 826163, & 1300547 &= 1 \cdot 826163 + 474384, \\ 826163 &= 1 \cdot 474384 + 351779, & 474384 &= 1 \cdot 351779 + 122605, \\ 351779 &= 2 \cdot 122605 + 106569, & 122605 &= 1 \cdot 106569 + 16036 . \end{aligned} $$
Vậy $a_0, \ldots, a_5 = 0, 1, 1, 1, 2, 1$. Hệ thức truy hồi $k_i = a_i k_{i-1} + k_{i-2}$ và $d_i = a_i d_{i-1} + d_{i-2}$, với $k_{-1} = 1$, $d_{-1} = 0$, $k_{-2} = 0$ và $d_{-2} = 1$, cho các phân số hội tụ $0/1$, $1/1$, $1/2$, $2/3$, $5/8$ và $7/11$.

2. Các phép thử của @alg:rsac-wiener:

- Phân số $0/1$ bị bỏ qua, vì $k_0 = 0$.
- Phân số $1/1$: $\varphi' = 826162$, $s = 474386$ và $D = 225036874808$. Vì $474380^2 = 225036384400$ và $474381^2 = 225037333161$, số $D$ nằm hẳn giữa hai số chính phương liên tiếp, nên $D$ không phải là số chính phương.
- Phân số $1/2$: $\varphi' = 2e - 1 = 1652325$, lớn hơn $N$, nên không phải là $\varphi(N)$. Phép thử xác nhận điều này: $s = -351777$, và $D = 123741855541$ không phải là số chính phương.
- Phân số $2/3$: $\varphi' = (3e - 1)/2 = 1239244$, $s = 61304$ và $D = 3752978228$. Số $D$ nằm giữa $61261^2 = 3752910121$ và $61262^2 = 3753032644$, nên không phải là số chính phương.
- Phân số $5/8$: $8e - 1 = 6609303 \equiv 3 \pmod 5$, nên $k_4 = 5$ không chia hết $e d_4 - 1$.
- Phân số $7/11$: $\varphi' = (11e - 1)/7 = 9087792/7 = 1298256$, $s = 1300547 - 1298256 + 1 = 2292$ và $D = 2292^2 - 4N = 5253264 - 5202188 = 51076 = 226^2$. Vậy $r = 226$, $P = (2292 + 226)/2 = 1259$ và $Q = (2292 - 226)/2 = 1033$.

Vì $1259 \cdot 1033 = 1300547$, cuộc tấn công trả về $d = 11$, $p = 1259$ và $q = 1033$, với $\varphi(N) = 1258 \cdot 1032 = 1298256$ và $k = 7$.

3. Ta có $N^{1/4} \approx 33.77$, nên $N^{1/4}/3 \approx 11.26 > 11$. Không dùng số thập phân: $d < N^{1/4}/3$ có nghĩa là $81 d^4 < N$, và $81 \cdot 11^4 = 1185921 < 1300547$. Khóa nằm trong cận của @thm:rsac-wiener, gần biên của cận. Khi đó $kN - ed = 9103829 - 9087793 = 16036$, và
$$ \left| \frac{e}{N} - \frac{k}{d} \right| = \frac{kN - ed}{dN} = \frac{16036}{14306017} \approx 0.00112 , $$
nhỏ hơn $1/(2 \cdot 11^2) = 1/242 \approx 0.00413$, đúng như chứng minh của @thm:rsac-wiener dự đoán.
:::

::: solution exr:rsac-kem-plain-hash
1. Cả $c'$ và $c^*$ đều nằm trong $\{0, \ldots, N - 1\}$. Nếu hai số này bằng nhau, thì $(2x^*)^e \equiv x^{*e}$, và vì phép lũy thừa là một hoán vị (@lem:rsac-carmichael), $2x^* \equiv x^*$, nên $x^* \equiv 0$, và số này không phải là phần tử khả nghịch. Vậy $c' \ne c^*$, và truy vấn được phép. Câu trả lời của truy vấn là $H(c'^d \bmod N)$, và $c'^d \equiv (2x^*)^{ed} \equiv 2x^*$, nên $k' = (2x^* \bmod N) \bmod 2^\ell$. Với khóa mẫu, $c' = 8 \cdot 461920 \bmod N = 598619$, như trong @ex:rsac-rsa-kem, và $k' = 4048 \bmod 256 = 208$.

2. Đặt $w = 2x^* \bmod N$. Nếu $2x^* < N$, thì $w = 2x^*$ là số chẵn. Trong trường hợp ngược lại, $w = 2x^* - N$ là số lẻ, vì $N$ lẻ. Vì $\ell \ge 1$, $k' = w \bmod 2^\ell$ có cùng tính chẵn lẻ với $w$, nên tính chẵn lẻ của $k'$ cho biết trường hợp nào xảy ra. Nếu $k'$ chẵn, thì $k' = 2x^* \bmod 2^\ell = 2(x^* \bmod 2^{\ell - 1})$, và $x^* \bmod 2^{\ell - 1} = k'/2$. Nếu $k'$ lẻ, thì $2x^* = w + N \equiv k' + N \pmod{2^\ell}$, số $(k' + N) \bmod 2^\ell$ là số chẵn, và $x^* \bmod 2^{\ell - 1} = ((k' + N) \bmod 2^\ell)/2$. Trong ví dụ, $k' = 208$ là số chẵn, và $x^* \bmod 128 = 104$. Thật vậy, $2024 = 15 \cdot 128 + 104$.

3. Kẻ tấn công nhận $c^*$ và $k_\beta$, gửi $c'$, và tính $v = x^* \bmod 2^{\ell - 1}$ theo phần 2. Kẻ tấn công trả về $\beta' = 0$ nếu $k_\beta \bmod 2^{\ell - 1} = v$, và trả về $\beta' = 1$ trong trường hợp ngược lại. Nếu $\beta = 0$, thì $k_0 = x^* \bmod 2^\ell$, nên phép thử đúng và $\beta' = 0$. Nếu $\beta = 1$, thì $k_1$ phân phối đều, và phép thử đúng với xác suất $2^{1 - \ell}$. Vậy
$$ \Pr[\beta' = \beta] = \tfrac12 \cdot 1 + \tfrac12 (1 - 2^{1 - \ell}) = 1 - 2^{-\ell} , $$
và lợi thế là $\frac12 - 2^{-\ell}$.

4. Bước 1 không đúng. Bước này thay $H(x^*)$ bằng một xâu mới $h^*$ và khẳng định rằng chỉ truy vấn $x^*$ đến $H$ mới có thể cho thấy sự thay đổi. Điều này dùng sự kiện thứ nhất của @sec:hmsg-random-oracle: một giá trị mà không ai hỏi thì phân phối đều và độc lập với mọi thứ khác. Với $x \bmod 2^\ell$, giá trị $H(2x^*)$, mà truy vấn mở gói làm lộ ra, xác định $\ell - 1$ bit của $H(x^*)$. Bước 3 cũng không đúng, vì kẻ tấn công tự tính $H$ và $\mathcal{B}$ không thấy truy vấn nào.
:::

::: solution exr:rsac-rabin-redundancy
1. Ta có $c \bmod 1091 = 1054$ và $c \bmod 1103 = 278$. Với $(1091 + 1)/4 = 273$ và $(1103 + 1)/4 = 276$, các căn là $1054^{273} \bmod 1091 = 713$ và $278^{276} \bmod 1103 = 553$. Kiểm tra: $713^2 \equiv 1054 \pmod{1091}$ và $553^2 \equiv 278 \pmod{1103}$. Các căn còn lại là $1091 - 713 = 378$ và $1103 - 553 = 550$.

2. Vì $1103 \equiv 12 \pmod{1091}$ và $12 \cdot 91 = 1092$, nghịch đảo của $1103$ theo môđun $1091$ là $91$. Với $a = x \bmod 1091$ và $b = x \bmod 1103$, đặt $h = 91(a - b) \bmod 1091$ và $x = b + 1103 h$.

- Với $(a, b) = (713, 553)$: $h = 91 \cdot 160 \bmod 1091 = 377$ và $x = 416384$.
- Với $(a, b) = (378, 553)$: $h = 91 \cdot (-175) \bmod 1091 = 440$ và $x = 485873$.
- Với $(a, b) = (713, 550)$: $h = 91 \cdot 163 \bmod 1091 = 650$ và $x = 717500$.
- Với $(a, b) = (378, 550)$: $h = 91 \cdot (-172) \bmod 1091 = 713$ và $x = 786989$.

Bình phương của mỗi số trong bốn số này đồng dư với $873854$ theo môđun $N$. Các cặp $\pm x$ là $416384 + 786989 = N$ và $485873 + 717500 = N$.

3. Viết một căn dưới dạng $x = 1024 u + v$ với $0 \le v < 1024$. Một thông điệp có $x < 2^{20}$ và $u = v$. Các căn cho
$$ \begin{aligned} 416384 &= 1024 \cdot 406 + 640, & 485873 &= 1024 \cdot 474 + 497, \\ 717500 &= 1024 \cdot 700 + 700, & 786989 &= 1024 \cdot 768 + 557 . \end{aligned} $$
Cả bốn căn đều nhỏ hơn $2^{20} = 1048576$, nhưng chỉ có $717500$ có hai nửa bằng nhau. Vậy $m = 717500$ và $m_0 = 700$. Với $x = 717500$: căn $416384$ có cùng phần dư $713$ theo môđun $1091$, nên $\gcd(717500 - 416384, N) = \gcd(301116, N) = 1091$. Căn $786989$ có cùng phần dư $550$ theo môđun $1103$, nên $\gcd(717500 - 786989, N) = 1103$. Căn $485873 = N - 717500$ cho $\gcd(485873 - 717500, N) = \gcd(231627, N) = 1$, một ước tầm thường. Đây là quy tắc sau @thm:rsac-rabin: hai căn không nằm trong cùng một cặp $\pm x$ cho các nhân tử.

4. Các thông điệp là các số $1025 m_0$ với $0 \le m_0 < 1024$, nên có $1024$ thông điệp, tất cả đều nhỏ hơn $N$. Một số phân phối đều theo môđun $N$ có dạng này với xác suất $1024/N \approx 1/1175$, và theo cận hợp, ít nhất một trong ba số như vậy có dạng này với xác suất không vượt quá $3 \cdot 1024/N \approx 0.0026$. Đây là một lập luận kinh nghiệm, vì ba căn sai không phân phối đều và không độc lập: $m$ và các nhân tử xác định chúng. Với một số $N$, có thể có những thông điệp mà các căn sai của chúng cũng có dạng này, và khi đó bên nhận không thể quyết định. Quy tắc này chỉ làm cho trường hợp đó trở nên hiếm. Với một mẫu gồm $t$ bit thay cho 10 bit, cùng lập luận kinh nghiệm đó cho khoảng $3 \cdot 2^{-t}$.
:::

::: solution exr:rsac-phi-factoring
1. Vì $\varphi(N) = N - p - q + 1$, tổng là $s = p + q = N - \varphi(N) + 1$, và $p$ và $q$ là các nghiệm của $X^2 - sX + N$. Với $D = s^2 - 4N = (p - q)^2$, hai nghiệm là $(s \pm \sqrt D)/2$. Với ví dụ, $s = 1032247 - 1030216 + 1 = 2032$, $D = 4129024 - 4128988 = 36$, và các nghiệm là $(2032 \pm 6)/2 = 1019$ và $1013$.
2. Chạy thuật toán tính $\varphi(N)$, áp dụng phần 1 cho câu trả lời của thuật toán, và kiểm tra rằng tích của hai số nhận được bằng $N$. Cách này phân tích được $N$ mỗi khi câu trả lời đúng, nên với xác suất $\varepsilon$, với chi phí thêm của phần 1. Ngược lại, từ $p$ và $q$ ta có $\varphi(N) = (p - 1)(q - 1)$. Vậy việc tính $\varphi(N)$ và việc phân tích $N$ khó như nhau, một điều chưa biết là đúng với bài toán RSA.
3. Chạy @alg:rsac-factor-from-d với $L = \lambda_C(N)$ thay cho $ed - 1$, viết dưới dạng $2^s t$. Chứng minh của @thm:rsac-factor-from-d chỉ dùng sự kiện $p - 1$ và $q - 1$ chia hết $2^s t$, và sự kiện này đúng với mọi bội của $\lambda_C(N)$. Vậy mỗi vòng lặp thành công với xác suất ít nhất là $\frac12$. Phần 1 không áp dụng trực tiếp được, vì $\lambda_C(N) = \varphi(N)/g$ với $g = \gcd(p - 1, q - 1)$, và số $g$ chưa biết. Với khóa mẫu, $g = 2$, nhưng trong trường hợp tổng quát, $g$ có thể lớn.
:::

::: solution exr:rsac-order-bound
1. Dùng ký hiệu của chứng minh của @prop:rsac-order-factoring. Ở đó, $a$ thất bại khi và chỉ khi $v_1 = \cdots = v_k$, và các $a_i$ là những phần tử khả nghịch độc lập, phân phối đều. Nhóm các phần tử khả nghịch theo môđun $p_i^{e_i}$ là nhóm cyclic có cấp chẵn $2^{s_i} t_i$, và một nửa số phần tử của nhóm có $v_i = s_i$. Vậy mỗi giá trị của $v_i$ có xác suất không vượt quá $\frac12$. Cố định $a_1$, và do đó cố định $v_1 = w$. Khi đó các biến cố $v_i = w$ với $i = 2, \ldots, k$ là độc lập, mỗi biến cố có xác suất không vượt quá $\frac12$. Vậy $\Pr[\text{thất bại} \mid a_1] \le 2^{-(k-1)}$, và lấy trung bình theo $a_1$ ta được $2^{1-k}$.
2. Nếu $p_i \equiv 3 \pmod 4$ và $e_i = 1$, thì $p_i - 1 = 2 t_i$ với $t_i$ lẻ, nên $v_i$ bằng 0 hoặc 1, mỗi giá trị với xác suất đúng bằng $\frac12$. Khi đó $a$ thất bại khi và chỉ khi mọi $v_i$ đều bằng 0 hoặc mọi $v_i$ đều bằng 1, với xác suất $2 \cdot 2^{-k} = 2^{1-k}$.
3. Theo @prop:ord-lift-prime-power, nhóm các phần tử khả nghịch theo môđun $p^2$ là nhóm cyclic, nên $-1$ là phần tử cấp 2 duy nhất của nhóm. Nếu $r$ chẵn, thì $a^{r/2}$ có cấp 2, nên phần tử này là $-1$. Vậy mọi phần tử khả nghịch đều thất bại, và cận $1 - 2^{1-k} = 0$ nói cùng một điều.
:::

::: solution exr:rsac-crt-fault
1. Ta có $h = 849 \cdot (1005 - 1010) \bmod 1019 = 850$, và $m' = 1010 + 850 \cdot 1013 = 862060$.
2. Ta có $m'^3 \bmod N = 286652$, và $\gcd(461920 - 286652, N) = \gcd(175268, N) = 1019$. Trong trường hợp tổng quát, $m'^e \equiv m^e \equiv c \pmod p$. Theo môđun $q$, ánh xạ $x \mapsto x^e$ là một hoán vị, vì $\gcd(e, q - 1) = 1$, nên $m' \not\equiv m$ cho $m'^e \not\equiv c \pmod q$. Vậy $p$ chia hết $m'^e - c$ còn $q$ thì không, và ước chung lớn nhất là $p$. Kẻ tấn công chỉ cần $c$, $m'$ và khóa công khai.
3. Trước khi trả lời, bên nhận kiểm tra rằng $m'^e \equiv c \pmod N$, và không gửi gì nếu phép kiểm tra thất bại. Phép kiểm tra này tốn một phép lũy thừa với số mũ $e$, tức là hai phép nhân với $e = 3$ và 17 phép nhân với $e = 65537$, ít hơn rất nhiều so với hai phép lũy thừa của phép giải mã.
:::

::: solution exr:rsac-self-reduction
1. Lặp lại $t$ lần: chọn một phần tử khả nghịch phân phối đều $r$, đặt $y' = y r^e \bmod N$, và lấy $x' = \mathcal{A}(y')$. Nếu $x'^e \equiv y'$, trả về $x = x' r^{-1} \bmod N$. Khi đó $x^e = x'^e r^{-e} \equiv y' r^{-e} = y$, nên mọi kết quả trả về đều đúng. Theo @exr:rsac-multiplicative, phần 2, mỗi $y'$ là một phần tử khả nghịch phân phối đều, và các vòng lặp là độc lập. Một vòng lặp thành công khi $y' \in G$, với xác suất ít nhất là $\varepsilon$. Vậy cả $t$ vòng lặp đều thất bại với xác suất không vượt quá $(1 - \varepsilon)^t$.
2. Vì $1 - \varepsilon \le e^{-\varepsilon}$, xác suất sai không vượt quá $e^{-\varepsilon t}$, và số này nhỏ hơn $\delta$ khi $t \ge \ln(1/\delta)/\varepsilon$.
3. Nếu một thuật toán hiệu quả $\mathcal{A}$ giải được một tỉ lệ $\varepsilon \ge 1/\mathrm{poly}(\lambda)$ các số $y$ với một khóa, thì $t = \lambda/\varepsilon$ vòng lặp giải được mọi $y$ với khóa này, trừ khi xảy ra một biến cố có xác suất $e^{-\lambda}$, trong thời gian đa thức. Vậy hoặc mọi thuật toán hiệu quả chỉ giải được một tỉ lệ không đáng kể các số $y$, hoặc mọi $y$ đều dễ. Với một khóa cố định, số $y$ phân phối đều của @def:rsac-rsa-problem không mất gì so với số $y$ xấu nhất. Lập luận này không chuyển được từ khóa này sang khóa khác.
:::

::: solution exr:rsac-sieve-step
1. Số nguyên tố 2 luôn nằm trong cơ sở nhân tử. Với một số nguyên tố lẻ $p$, ký hiệu $(N/p)$ bằng 1 khi $N \bmod p$ là một bình phương khác không theo môđun $p$. Ở đây $N \equiv 1 \pmod 3$, $N \equiv 4 = 2^2 \pmod 5$, $N \equiv 9 = 3^2 \pmod{11}$ và $N \equiv 9 = 3^2 \pmod{13}$, nên các ký hiệu này bằng 1. Nhưng $N \equiv 3 \pmod 7$, và các bình phương theo môđun 7 là $1, 2, 4$, nên $(N/7) = -1$. Cơ sở nhân tử là $\{2, 3, 5, 11, 13\}$.

2. Các phân tích và các vectơ trên $(2, 3, 5, 11, 13)$ là
$$ \begin{aligned} Q(1268) &= 495 = 3^2 \cdot 5 \cdot 11, & v_1 &= (0, 0, 1, 1, 0), \\ Q(1273) &= 13200 = 2^4 \cdot 3 \cdot 5^2 \cdot 11, & v_2 &= (0, 1, 0, 1, 0), \\ Q(1279) &= 28512 = 2^5 \cdot 3^4 \cdot 11, & v_3 &= (1, 0, 0, 1, 0), \\ Q(1313) &= 116640 = 2^5 \cdot 3^6 \cdot 5, & v_4 &= (1, 0, 1, 0, 0), \\ Q(1327) &= 153600 = 2^{11} \cdot 3 \cdot 5^2, & v_5 &= (1, 1, 0, 0, 0) . \end{aligned} $$

3. Ta tìm $c_1, \ldots, c_5 \in \mathbb{F}_2$, không đồng thời bằng không, với $\sum c_i v_i = 0$. Mỗi tọa độ cho một phương trình:
$$ c_3 + c_4 + c_5 = 0, \quad c_2 + c_5 = 0, \quad c_1 + c_4 = 0, \quad c_1 + c_2 + c_3 = 0 , $$
và tọa độ của 13 không cho phương trình nào. Phép khử cho $c_4 = c_1$ và $c_5 = c_2$, sau đó $c_3 = c_4 + c_5 = c_1 + c_2$, và phương trình cuối trở thành $c_1 + c_2 + c_1 + c_2 = 0$, luôn đúng. Vậy $c_1$ và $c_2$ là tự do, các nghiệm tạo thành một không gian có chiều 2, và ba nghiệm khác không là
$$ S_1 = \{1268, 1279, 1313\}, \quad S_2 = \{1273, 1279, 1327\}, \quad S_3 = \{1268, 1273, 1313, 1327\} . $$
Ở đây $S_3$ là tổng của hai tập đầu: $1279$ xuất hiện hai lần và bị loại đi.

4. Với $S_1$, tích các giá trị là $2^{10} \cdot 3^{12} \cdot 5^2 \cdot 11^2$, nên $Y = 2^5 \cdot 3^6 \cdot 5 \cdot 11 = 1283040$. Khi đó $1268 \cdot 1279 \equiv 14443$ và $14443 \cdot 1313 \equiv 1283040 \pmod N$, nên $X = Y$ và $\gcd(X - Y, N) = N$. Tập này không cho gì, và bước 9 thử một tập khác.

Với $S_2$, tích là $2^{20} \cdot 3^6 \cdot 5^4 \cdot 11^2$, nên $Y = 2^{10} \cdot 3^3 \cdot 5^2 \cdot 11 = 7603200 \equiv 1173884 \pmod N$. Khi đó $1273 \cdot 1279 \equiv 20838$ và $20838 \cdot 1327 \equiv 327433$, nên $X = 327433$. Bây giờ $X - Y = -846451 = -821 \cdot 1031$, và $\gcd(X - Y, N) = 1031$. Vậy $N = 1031 \cdot 1559$.

Với $S_3$, tích là $2^{20} \cdot 3^{10} \cdot 5^6 \cdot 11^2$, nên $Y = 2^{10} \cdot 3^5 \cdot 5^3 \cdot 11 = 342144000 \equiv 1390252$. Các tích riêng phần là $6835$, $937710$ và $X = 268524$. Khi đó $X - Y = -1121728 = -1088 \cdot 1031$, và ước chung lớn nhất lại là $1031$.

Vậy hai trong ba tập cho nhân tử đó. Điều này phù hợp với nhận xét sau @alg:rsac-quadratic-sieve rằng một tập cho một nhân tử trong khoảng một nửa số trường hợp.

5. Giá trị $Q(1295) = 69696 = 264^2$ tự nó là một bình phương, và vectơ của giá trị này bằng không. Với $S = \{1295\}$, ta có $X = 1295$ và $Y = 264$. Khi đó $N = 1295^2 - 264^2 = (1295 - 264)(1295 + 264) = 1031 \cdot 1559$, và $\gcd(X - Y, N) = 1031$. Đây là phương pháp Fermat: một số $N = pq$ với $p < q$ bằng $x^2 - y^2$ với $x = (p + q)/2$ và $y = (q - p)/2$, và ở đây $x = 1295$ gần $\sqrt N$ vì hai nhân tử gần nhau. Mỗi số $x > \sqrt N$ với $Q(x) = y^2$ cho một phân tích $N = (x - y)(x + y)$, nên với $N = pq$, các số $x$ như vậy chỉ là $(p + q)/2$ và $(N + 1)/2$. Khi hai nhân tử cách xa nhau, cả hai số này đều nằm rất xa phía trên khoảng sàng.
:::

::: solution exr:rsac-partial-message
1. Đặt $f(x) = (m_0 + x)^3 - c$, với các hệ số được rút gọn theo môđun $N$. Đa thức này là đa thức monic bậc 3, và $f(x_0) \equiv m^3 - c \equiv 0 \pmod N$. @prop:rsac-coppersmith với $\delta = 3$ và $X = N^{1/3 - \epsilon}$ tìm được mọi nghiệm nhỏ hơn $X$, trong đó có $x_0$, bằng một lần chạy LLL với số chiều $O(\min(1/\epsilon, \log_2 N))$. Kẻ tấn công thử mỗi nghiệm bằng cách lập phương $m_0 + x$. Thời gian là đa thức theo $\log N$ và $1/\epsilon$.
2. Bây giờ $f(x) = (A + 2^j x)^3 - c$ có hệ số cao nhất $2^{3j}$. Vì $N$ lẻ, số $u = 2^{-3j} \bmod N$ tồn tại, và $g(x) = u f(x)$, rút gọn theo môđun $N$, là đa thức monic có cùng các nghiệm theo môđun $N$. Phần 1 áp dụng được cho $g$.
3. Giả thiết RSA nói về một phần tử khả nghịch phân phối đều. Ở đây $m$ nằm trong một tập đã biết có ít hơn $N^{1/3}$ phần tử, chiếm một tỉ lệ nhỏ hơn $2N^{-2/3}$ của mọi phần tử khả nghịch, vì $\varphi(N) > N/2$, và tỉ lệ này là không đáng kể. Giả thiết không nói gì về một tập như vậy.
4. Cận là $N^{1/65537} < 2^{2048/65537} < 2^{0.04}$, nên chỉ có $|x_0| \le 1$, ít hơn hai bit. Với một số $e$ lớn, phương pháp này không tìm được gì có ích.
:::

::: solution exr:rsac-bleichenbacher
1. Truy vấn chỉ hợp khuôn nếu $ms \bmod N$ nằm trong $\{2B, \ldots, 3B - 1\}$. Vì $s \le N/(3B)$ và $m < 3B$, ta có $ms < N$, nên $ms \bmod N = ms$. Vì $s \ge 2$ và $m \ge 2B$, ta có $ms \ge 4B > 3B - 1$. Vậy truy vấn không hợp khuôn.

2. Quy nạp theo $i$. Số $m$ nằm trong $[2B, 3B - 1]$, là đoạn duy nhất của $M_0$. Giả sử $m$ nằm trong $[a, b]$ thuộc $M_{i-1}$. Thừa số $s_i$ đã được chấp nhận, nên $c\,s_i^e \bmod N$ hợp khuôn, và $(c\,s_i^e)^d \equiv m s_i$ theo @lem:rsac-carmichael. Vậy @eq:rsac-conforming đúng với $s = s_i$. Theo @lem:rsac-bleichenbacher, một $r$ nào đó trong @eq:rsac-bleichenbacher-r cho một đoạn @eq:rsac-bleichenbacher-interval chứa $m$. Đoạn này khác rỗng, nên thuộc $M_i$. Thuật toán chỉ dừng khi $M_i$ là một đoạn $[a, a]$. Đoạn này chứa $m$, nên $a = m$, và $s_0 = 1$.

3. Một đoạn của $M_i$ nằm trong $[(2B + rN)/s_i, (3B - 1 + rN)/s_i]$, có độ dài $(B - 1)/s_i$. Một đoạn số thực có độ dài $L$ chứa nhiều nhất $\lfloor L \rfloor + 1$ số nguyên. Ở bước 2c, $s_i \ge (2B + rN)/b$ và $rN \ge 2(b s_{i-1} - 2B)$. Vậy $s_i \ge (2 b s_{i-1} - 2B)/b = 2 s_{i-1} - 2B/b$, và $2B/b \le 1$. Do đó $s_i - 1 \ge 2(s_{i-1} - 1)$, và sau $j$ bước như vậy $s_{t+j} - 1 \ge 2^j (s_t - 1)$. Một đoạn chứa một số khi $\lfloor (B-1)/s \rfloor = 0$, tức là khi $s \ge B$. Điều này đúng nếu $2^j (s_t - 1) \ge B - 1$. Theo phần 1, $s_t \ge s_1 > N/(3B) > 85$, nên $j = \lceil \log_2 ((B-1)/(s_t - 1)) \rceil$ bước là đủ, ít hơn $\log_2 B = 8(k-2)$. Điều này không nói gì về số đoạn, nhưng mỗi đoạn lúc này là một ứng viên.

4. Theo @eq:rsac-bleichenbacher-r, $r$ nằm trong một đoạn số thực có độ dài
$$ \frac{(b s_i - 2B) - (a s_i - 3B + 1)}{N} = \frac{s_i (b - a) + B - 1}{N} , $$
từ đó suy ra số lượng cần tìm. Với $i = 1$ ta có $b - a = B - 1$, nên có nhiều nhất $\lfloor (s_1 + 1)(B-1)/N \rfloor + 1$ giá trị của $r$, khoảng $s_1 B/N + 1$. Mỗi giá trị cho nhiều nhất một đoạn. Vậy khi $s_1$ lớn, thừa số đầu tiên có thể chia tập thành nhiều mảnh, và khi đó cần bước 2b.

5. Khối đúng khuôn dạng khi 8 byte sau $\texttt{00}\,\texttt{02}$ khác 0, và một trong $k - 10$ byte còn lại bằng 0. Các byte độc lập và phân phối đều, nên xác suất của biến cố thứ nhất là $(255/256)^8$, của biến cố thứ hai là $1 - (255/256)^{k-10}$, và $p$ là tích của chúng. Với $k = 32$, $p \approx 0.969 \cdot 0.0825 \approx 0.080$. Với $k = 128$, $p \approx 0.969 \cdot 0.370 \approx 0.358$. Trong mô hình, mỗi truy vấn của bước 2a hợp khuôn với xác suất $q = pB/N$, nên số truy vấn có phân phối hình học với trung bình $1/q$. Trung bình này khoảng $53164/0.080 \approx 665000$ trong trường hợp đầu và $65536/0.358 \approx 183000$ trong trường hợp sau. Xác suất cần nhiều nhất 61047 truy vấn là $1 - (1 - q)^{61047} \approx 1 - e^{-61047/665000} \approx 0.09$. Vậy lần chạy đó gặp may, nhưng không may đến mức đáng ngạc nhiên.
:::

::: solution exr:rsac-order-compute
Lời gọi `Order(2, N, limit)` trả về $r = 46828$, sau $r - 1$ phép nhân, và `FactorWithOrder(2, N, limit)` trả về $1019$ và $1013$, như trong @ex:rsac-order-factoring. Với $a = 3$, cấp là $515108 = \lambda_C(N)$, sau $515107$ phép nhân, và $y = 3^{257554} \bmod N = 687826$ cho $\gcd(y - 1, N) = 1019$ và $\gcd(y + 1, N) = 1013$. Với $a = 6$, cấp là $257554$, sau $257553$ phép nhân, và $y = 6^{128777} \bmod N = 344421$ cho $\gcd(y - 1, N) = 1013$ và $\gcd(y + 1, N) = 1019$. Các cấp theo môđun $1019$ và $1013$ giải thích điều này. Với $a = 3$, các cấp là $509$ và $1012$, với số mũ của 2 là 0 và 2, nên $y \equiv 1 \pmod{1019}$. Với $a = 6$, các cấp là $1018$ và $253$, với số mũ của 2 là 1 và 0, nên $y \equiv 1 \pmod{1013}$. Trong mỗi trường hợp, $\gcd(y - 1, N)$ là số nguyên tố có số mũ của 2 nhỏ hơn. Phép kiểm tra `TestExerciseNumbers` của gói `rsa` kiểm tra lại các số này.
:::

::: solution exr:rsac-lean
```lean
example (p : ℕ) [Fact p.Prime] (e d k : ℕ) (h : e * d = (p - 1) * k + 1) (x : ZMod p) :
    x ^ (e * d) = x := by
  rw [h]
  by_cases hx : x = 0
  · simp [hx]
  · rw [pow_succ, pow_mul, ZMod.pow_card_sub_one_eq_one hx, one_pow, one_mul]
```
Sau khi viết lại bằng `h`, mục tiêu là $x^{(p-1)k + 1} = x$. Với $x = 0$, cả hai vế đều bằng 0, vì số mũ ít nhất là 1, và `simp` đóng mục tiêu. Trong trường hợp ngược lại, $x^{(p-1)k+1} = (x^{p-1})^k \cdot x = 1^k \cdot x = x$, theo `pow_succ`, `pow_mul` và định lý Fermat nhỏ. Đây là bước theo môđun $p$ trong chứng minh của @lem:rsac-carmichael. Chứng minh đã được kiểm tra bằng Lean 4 và Mathlib.
:::
