---
title: "Lời giải"
source: content/C9-cryptography/08-digital-signatures/solutions.md
source_hash: "32453b6f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsig-opening
1. Trong dạng thường, kẻ tấn công không thắng, vì $m$ đã là một truy vấn. Trong dạng mạnh, kẻ tấn công thắng, vì cặp $(m, \sigma')$ không phải là một trong các câu trả lời.
2. Thông điệp $2^3 = 8$. Một giá trị $\sigma$ là chữ ký trên $m$ khi và chỉ khi $\sigma^3 \equiv m \pmod N$.
3. Thẻ của một mã xác thực được kiểm tra bằng khóa bí mật, nên kẻ tấn công không thể thử các phỏng đoán của mình, và một mã xác thực cho một thông điệp có thể làm cho mọi phỏng đoán có cùng khả năng đúng. Một chữ ký được kiểm tra bằng khóa công khai. Một kẻ tấn công không bị giới hạn về thời gian thử mọi xâu $\sigma$ cho đến khi phép kiểm tra thành công.
:::

::: answer chk:dsig-one-time
1. Đó là các giá trị $(x_{1,0}, x_{2,1}, x_{3,0}) = (233, 385, 130)$.
2. Tổng kiểm tra lớn nhất là $64 \cdot 15 = 960$. Một giá trị băm có mọi chữ số bằng $15$ có tổng kiểm tra $0$, với các chữ số $(0, 0, 0)$. Vậy chữ ký trên giá trị băm này mở $f^{15}(x_i) = y_i$ với $i \le 64$, tức là các đầu công khai, và mở các điểm đầu $x_{65}, x_{66}, x_{67}$.
3. Lược đồ ký $2^{10} = 1024$ thông điệp, và một bằng chứng chứa $10$ giá trị băm.
:::

::: answer chk:dsig-fdh
1. Để $m^*$ là một trong các truy vấn $m_1, m_2, \ldots$. Phép quy dẫn chỉ đặt $y$ vào một truy vấn băm. Nếu $H(m^*)$ được chọn sau chữ ký giả mạo, thì không phỏng đoán $j$ nào trúng được thông điệp $m^*$.
2. Ở đây $Q = 2^{40} + 2^{20} + 1$, nên $\mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) \ge \frac{1}{2Q}$, khoảng $2^{-41}$.
3. Các giá trị nhỏ hơn $2^{256}$ chiếm một phần không vượt quá $2^{256}/2^{2047} = 2^{-1791}$ của $\mathbb{Z}/N$. Phép quy dẫn phải trả lời một truy vấn bằng $y$, một phần tử khả nghịch phân phối đều, và trả lời các truy vấn khác bằng các phần tử khả nghịch phân phối đều $r_i^e$. Các giá trị này hầu như không bao giờ nhỏ hơn $2^{256}$, nên các câu trả lời không có phân phối của hàm băm thật, và kẻ tấn công không nhất thiết hành xử như trong trò chơi thật.
:::

::: answer chk:dsig-schnorr
1. Câu trả lời là $s = 77 + 123 = 200$. Phép kiểm tra: $360 \cdot 572 = 205920 = 100 \cdot 2039 + 2020$, và $4^{200} \bmod 2039 = 2020$.
2. Ta có $x = (s_3 - s_2)/(3 - 2) = s_3 - s_2 \bmod q$. Với $k = 77$, các câu trả lời là $323$ và $446$, và $446 - 323 = 123$.
3. Bên kiểm tra thật chọn $e$ sau khi nhận $R$. Một kẻ gian lận dùng @eq:dsig-simulate phải cố định $e$ trước $R$, và chỉ vượt qua phép kiểm tra nếu bên kiểm tra chọn đúng $e$ đó, với xác suất $1/h$.
:::

::: answer chk:dsig-forking
1. Gọi $(R, s)$ là chữ ký trên $m$. Phép kiểm tra $g^s = R \, y^{H(R)}$ không chứa thông điệp, nên $(R, s)$ hợp lệ trên mọi thông điệp $m'$.
2. Cận là $0.5\,(0.5/10 - 1/1019) = 0.5\,(0.05 - 0.00098) \approx 0.0245$.
3. Theo @eq:dsig-simulate, khi không có $x$, người ký chỉ tạo được một cặp hợp lệ $(R, s)$ cho một câu thách đấu $e$ mà người ký đã chọn trước $R$. Một máy tiên tri thật sẽ cho một giá trị khác tại $(R, m)$. Vậy người ký mô phỏng phải tự đặt $H(R, m) = e$.
:::

::: answer chk:dsig-dsa
1. Chữ ký thứ hai là $(r, -s \bmod N)$. Đây là chữ ký với số dùng một lần $-k$: điểm $-kG$ có cùng tọa độ thứ nhất với $kG$, và $(-k)^{-1}(h + r d) = -s$.
2. Ta có $678 \cdot 32 = 21696 = 21 \cdot 1021 + 255$ và $100 + 252 \cdot 345 = 87040 = 85 \cdot 1021 + 255$.
3. Hai chữ ký bằng nhau. Người quan sát biết được rằng thông điệp đã được ký hai lần, và không biết gì thêm: hai phương trình tuyến tính theo $k$ và khóa là cùng một phương trình.
:::

::: answer chk:dsig-bls
1. Ta có $\sigma_1 = 4P_0$, nên $\hat e(\sigma_1, P_0) = z^4$. Ngoài ra $H(\texttt{buy}) = 7P_0$ và $pk_1 = 3P_0$, nên $\hat e(H(\texttt{buy}), pk_1) = z^{21} = z^4$, vì $21 \equiv 4 \pmod{17}$.
2. Mỗi thông điệp chỉ có một chữ ký, vì $u \mapsto \hat e(u, g)$ là một đơn ánh. Vậy không tồn tại chữ ký hợp lệ mới nào trên một thông điệp cũ, và mọi chữ ký giả mạo theo dạng mạnh đều là một chữ ký giả mạo theo dạng thường.
3. Lấy $\sigma = h(m) \, pk_1$. Giá trị này bằng $h(m)\,x_1 P_0 = x_1 H(m)$, tức là chữ ký.
:::

::: answer chk:dsig-certificates
1. Ba chữ ký. Bên kiểm tra phải biết khóa gốc, là khóa đã ký $\mathit{cert}_1$.
2. Kẻ tấn công $E$ không thay đổi $g^a$ và $g^b$, nên $E$ chỉ thấy hai giá trị này, giống như một người quan sát thụ động. Để biết $K = H(g^{ab})$, $E$ phải tính $g^{ab}$, và đây là bài toán tính toán của @def:dlgc-cdh.
3. Câu trả lời là “không”. Các khóa phiên được mã hóa dưới khóa dài hạn. Ai lấy được khóa RSA bí mật về sau thì giải mã được các khóa phiên đã được ghi lại.
:::

## Bài tập

::: solution exr:dsig-rsa-running
1. Vì $6 = 2 \cdot 3$, $12 = 2^2 \cdot 3$ và $18 = 2 \cdot 3^2$, phần 2 của @prop:dsig-textbook-rsa cho
$$ \sigma_6 = \sigma_2 \sigma_3 \bmod N = 653618, \quad \sigma_{12} = \sigma_2^2 \sigma_3 \bmod N = 188708, \quad \sigma_{18} = \sigma_2 \sigma_3^2 \bmod N = 126129 . $$
Chẳng hạn, $147521 \cdot 377886 = 55746120606 = 54004 \cdot 1032247 + 653618$. Một chương trình xác nhận rằng $653618^3 \equiv 6$, $188708^3 \equiv 12$ và $126129^3 \equiv 18 \pmod N$, và rằng các số này là $6^d$, $12^d$ và $18^d$ theo môđun $N$.

2. Ta có $2^3 = 8$ và $10^3 = 1000$, nên $2$ hợp lệ trên $8$ và $10$ hợp lệ trên $1000$. Mỗi thông điệp chỉ có một chữ ký, vì $\sigma \mapsto \sigma^3$ là một hoán vị của $\mathbb{Z}/N$, nên đây là các chữ ký $8^d$ và $1000^d$. Tổng quát, $c$ là chữ ký trên $c^3$ khi $c^3 < N$. Vì $101^3 = 1030301 < N < 102^3$, các lập phương $c^3$ với $0 \le c \le 101$ có chữ ký $c$.
:::

::: solution exr:dsig-lamport-three
1. Các bit $1, 1, 0$ mở $x_{1,1}, x_{2,1}, x_{3,0}$, nên $\sigma = (380, 385, 130)$.

2. Ta có $130 = 2^7 + 2^1$. Các bình phương theo môđun 2039 là $4^{1} = 4$, $4^2 = 16$, $4^4 = 256$, $4^8 = 288$, $4^{16} = 1384$, $4^{32} = 835$, $4^{64} = 1926$, $4^{128} = 535$. Chẳng hạn, $256^2 = 65536 = 32 \cdot 2039 + 288$. Khi đó $4^{130} = 4^{128} \cdot 4^2 = 535 \cdot 16 = 8560 = 4 \cdot 2039 + 404$. Đây là $y_{3,0} = 404$.
:::

::: solution exr:dsig-check-692
Ta có $692 = 2^9 + 2^7 + 2^5 + 2^4 + 2^2$, trong cơ số 2 là $1010110100$. Các bình phương $4^{2^i} \bmod 2039$ với $i = 0, \ldots, 9$ là
$$ 4, \ 16, \ 256, \ 288, \ 1384, \ 835, \ 1926, \ 535, \ 765, \ 32 . $$
Các tích của các bình phương được chọn là $256$, rồi $256 \cdot 1384 \equiv 1557$, $1557 \cdot 835 \equiv 1252$, $1252 \cdot 535 \equiv 1028$ và $1028 \cdot 32 = 32896 = 16 \cdot 2039 + 272$. Vậy $4^{692} \equiv 272$.

Ở vế phải, $572^2 = 327184 \equiv 944$, $944^2 = 891136 \equiv 93$, và $572^5 = 93 \cdot 572 = 53196 \equiv 182$. Khi đó $360 \cdot 182 = 65520 = 32 \cdot 2039 + 272$. Cả hai vế đều bằng $272$.
:::

::: solution exr:dsig-lamport-two
1. Với $i \notin D$, cả hai chữ ký đều chứa $x_{i, m_i}$. Với $i \in D$, chữ ký thứ nhất chứa $x_{i, m_i}$ và chữ ký thứ hai chứa $x_{i, m'_i}$, tức là hai giá trị của cột $i$. Vậy với mọi $m''$ trùng với $m$ ở ngoài $D$, giá trị $x_{i, m''_i}$ đã biết với mọi $i$, và $(x_{1, m''_1}, \ldots, x_{\ell, m''_\ell})$ là một chữ ký hợp lệ trên $m''$. Có $2^{|D|}$ thông điệp như vậy, và $2^{|D|} - 2$ thông điệp trong số đó khác $m$ và $m'$.

2. Nếu $|D| \ge 2$ thì $2^{|D|} - 2 \ge 2$, và mỗi thông điệp này cùng với chữ ký của nó là một giả mạo, vì thông điệp đó không phải là một truy vấn. Nếu $|D| = 1$, thì các thông điệp có dạng này chỉ là $m$ và $m'$. Khi đó các cặp giá trị không mở được thông điệp thứ ba nào.

3. Hỏi các chữ ký trên $0^\ell$ và $1^\ell$. Hai thông điệp này khác nhau ở cả $\ell$ vị trí, nên kẻ tấn công biết toàn bộ khóa bí mật. Kẻ tấn công trả về chữ ký trên $1 0^{\ell - 1}$, và thông điệp này không phải là truy vấn nào trong hai truy vấn khi $\ell \ge 2$.

4. Hai thông điệp khác nhau ở cả ba vị trí. Chữ ký trên $111$ là $(x_{1,1}, x_{2,1}, x_{3,1}) = (380, 385, 198)$: giá trị thứ nhất và thứ ba lấy từ chữ ký trên $101$, giá trị thứ hai lấy từ chữ ký trên $010$.
:::

::: solution exr:dsig-winternitz
1. Mỗi số hạng $w - 1 - a_i$ nằm giữa $0$ và $w - 1$, nên $0 \le C \le L_1 (w - 1)$. Đặt $u = \log_2 (L_1 (w-1)) / \log_2 w$, sao cho $w^u = L_1 (w - 1)$. Khi đó $L_2 = \lfloor u \rfloor + 1 > u$, nên $w^{L_2} > L_1 (w - 1) \ge C$, và $C$ có nhiều nhất là $L_2$ chữ số trong cơ số $w$.

2. Cho $a \ne a'$, và giả sử $v(a')_i \ge v(a)_i$ với mọi $i \le L$. Khi đó $a'_i \ge a_i$ với $i \le L_1$, và $a'_i > a_i$ với ít nhất một $i$, vì $a' \ne a$. Vậy
$$ C(a') = \sum_{i=1}^{L_1} (w - 1 - a'_i) < \sum_{i=1}^{L_1} (w - 1 - a_i) = C(a) . $$
Mặt khác, các chữ số của tổng kiểm tra thỏa mãn $c'_j \ge c_j$ với $j = 1, \ldots, L_2$, nên $C(a') = \sum_j c'_j w^{L_2 - j} \ge \sum_j c_j w^{L_2 - j} = C(a)$. Đây là một mâu thuẫn. Vậy $v(a')_i < v(a)_i$ với một $i$ nào đó.

3. Lấy $a = (0, 0, \ldots, 0)$ và $a' = (1, 0, \ldots, 0)$. Khi đó $C'(a) = 0$ và $C'(a') = 1$. Mỗi chữ số của $v(a')$ không nhỏ hơn chữ số của $v(a)$ ở cùng vị trí, nên một chữ ký trên $a$ cho một chữ ký trên $a'$ bằng các bước tiến về phía trước.
:::

::: solution exr:dsig-textbook-rsa
1. Đặt $m = \sigma^e \bmod N$. Khi đó $\sigma^e \equiv m$, nên $\mathrm{Vrfy}$ chấp nhận $(m, \sigma)$. Kẻ tấn công không hỏi truy vấn nào, nên $m$ là mới, và kẻ tấn công thắng với xác suất 1.

2. Nếu $\sigma_1^e \equiv m_1$ và $\sigma_2^e \equiv m_2$ thì $(\sigma_1 \sigma_2)^e = \sigma_1^e \sigma_2^e \equiv m_1 m_2$, nên $\sigma_1 \sigma_2$ hợp lệ trên $m_1 m_2$. Giả sử thông điệp mục tiêu $m$ là một phần tử khả nghịch. Lấy một phần tử khả nghịch $r \notin \{1, m\}$; phần tử như vậy tồn tại, vì $(\mathbb{Z}/N)^\times$ có $\varphi(N) \ge 3$ phần tử. Đặt $m_1 = r$ và $m_2 = m r^{-1}$. Khi đó $m_1 \ne m$, và $m_2 \ne m$ vì $r \ne 1$. Kẻ tấn công hỏi chữ ký trên cả hai thông điệp, nhân hai chữ ký với nhau, và thắng với xác suất 1.

Nếu $m$ không khả nghịch thì $\gcd(m, N)$ là $p$, $q$ hoặc $N$. Nếu ước chung đó là $N$ thì $m = 0$ và $\sigma = 0$ hợp lệ mà không cần truy vấn. Trong trường hợp còn lại, kẻ tấn công tìm $p$ và $q$ bằng thuật toán Euclid, tính $\lambda_C(N)$ và $d$, rồi tự ký $m$.
:::

::: solution exr:dsig-linear-nonces
1. Các câu trả lời là $s_1 = k_1 + e_1 x$ và $s_2 = a k_1 + b + e_2 x$ trong $\mathbb{Z}/q\mathbb{Z}$. Khi đó $s_2 - a s_1 = b + (e_2 - a e_1) x$, và nếu $e_2 - a e_1 \ne 0$ thì $x = (s_2 - a s_1 - b)(e_2 - a e_1)^{-1}$.

2. Ta có $s_2 - 2 s_1 - 1 = 243 - 1384 - 1 = -1142$ và $e_2 - 2 e_1 = -1$. Vậy $x \equiv 1142 \equiv 123 \pmod{1019}$. Số dùng một lần là $k_2 = 2 \cdot 77 + 1 = 155$, và đúng là $s_2 = 155 + 9 \cdot 123 = 1262 \equiv 243$. Một chương trình cho $4^{155} \bmod 2039 = 494$.

3. Từ $s_i k_i = h_i + r_i d$, ta được $k_i = s_i^{-1}(h_i + r_i d)$ theo môđun cấp $N$. Thay vào $k_2 = a k_1 + b$:
$$ d \left( r_2 s_2^{-1} - a r_1 s_1^{-1} \right) = a h_1 s_1^{-1} + b - h_2 s_2^{-1} . $$
Vậy $d = (a h_1 s_1^{-1} + b - h_2 s_2^{-1})(r_2 s_2^{-1} - a r_1 s_1^{-1})^{-1}$ khi $r_2 s_2^{-1} \ne a r_1 s_1^{-1}$ trong $\mathbb{Z}/N$.
:::

::: solution exr:dsig-aggregate
Trước hết, $\hat e(uv, w) = \hat e(u, w)\,\hat e(v, w)$ với mọi $u, v, w$. Viết $u = g^\alpha$, $v = g^\beta$ và $w = g^\gamma$; điều này làm được vì $g$ sinh ra $\mathbb{G}$. Theo tính song tuyến tính, $\hat e(g^{\alpha + \beta}, g^\gamma) = \hat e(g, g)^{(\alpha + \beta)\gamma} = \hat e(g, g)^{\alpha\gamma}\,\hat e(g, g)^{\beta\gamma} = \hat e(u, w)\,\hat e(v, w)$. Bằng quy nạp theo $n$,
$$ \hat e(\sigma_1 \cdots \sigma_n, g) = \prod_{i=1}^n \hat e(\sigma_i, g) = \prod_{i=1}^n \hat e(H(m_i), pk_i) , $$
trong đó bước cuối là phép kiểm tra của từng chữ ký hợp lệ $\sigma_i$. Đây là @eq:dsig-aggregate. Nếu $\sigma'$ cũng thỏa mãn đẳng thức này thì $\hat e(\sigma' \sigma^{-1}, g) = \hat e(\sigma', g)\,\hat e(\sigma, g)^{-1} = 1$. Ánh xạ $u \mapsto \hat e(u, g)$ là một đơn ánh, nên $\sigma' \sigma^{-1} = 1$ và $\sigma' = \sigma$.

Nhóm là giao hoán, nên $(\sigma_1 u)(\sigma_2 u^{-1}) = \sigma_1 \sigma_2$. Nhưng $\hat e(\sigma_1 u, g) = \hat e(H(m_1), pk_1)\,\hat e(u, g)$, và $\hat e(u, g) \ne 1$ vì $u \ne 1$. Vậy $\sigma_1 u$ không phải là một chữ ký hợp lệ trên $m_1$, và tương tự $\sigma_2 u^{-1}$ không hợp lệ trên $m_2$. Chữ ký gộp cho thấy rằng tích của các phần là đúng. Chữ ký gộp không cho thấy những phần nào đã được đưa vào, và không ai tách được chữ ký gộp trở lại thành các chữ ký riêng lẻ. Điều mà chữ ký gộp chứng minh về những người ký dựa trên tính không thể giả mạo của lược đồ và trên các khóa trung thực, như @exr:dsig-rogue-key cho thấy.
:::

::: solution exr:dsig-hash-collision
1. Kẻ tấn công hỏi $\sigma = \mathrm{Sign}'_{sk'}(m) = \mathrm{Sign}_{sk}(H^s(m))$ và trả về $(m', \sigma)$. Khi đó $\mathrm{Vrfy}'_{pk'}(m', \sigma) = \mathrm{Vrfy}_{pk}(H^s(m'), \sigma) = \mathrm{Vrfy}_{pk}(H^s(m), \sigma) = 1$ theo tính đúng đắn của $\Pi$, và $m'$ không phải là một truy vấn. Vậy với một lược đồ $\Pi$ có thể là không thể giả mạo, lợi thế chống lại $\Pi'$ có thể bằng 1, và chỉ va chạm giải thích được điều này.

2. Có 17 giá trị của $h$, nên theo nguyên lý chuồng bồ câu, trong 18 thông điệp có hai thông điệp $m \ne m'$ với $h(m) = h(m')$. Khi đó $H(m) = H(m')$, và $H(m)^x = H(m')^x$ với mọi khóa $x$. Một chữ ký trên $m$ là một chữ ký trên $m'$. Không có mâu thuẫn: @thm:dsig-bls nói về các nhóm có cấp tăng theo $\lambda$. Trong một nhóm cấp 17, một thuật toán tìm được $g^{ab}$ bằng cách thử cả 17 số mũ, nên $\mathrm{Adv}_{\mathrm{CDH}} = 1$, và cận không cho biết điều gì.
:::

::: solution exr:dsig-message-nonce
1. Thông điệp $m$ và hàm $G$ là công khai, nên ai cũng tính được $k = G(m)$ và sau đó $x = (s - k) e^{-1} \bmod q$.

2. Ta có $x = (692 - 77) \cdot 5^{-1} = 615 \cdot 5^{-1} \equiv 123 \pmod{1019}$, vì $5 \cdot 123 = 615$.

3. Mệnh đề lấy số dùng một lần từ $F_{k'}$ với một khóa bí mật $k'$ phân phối đều. Ở đây không có khóa bí mật, nên kẻ tấn công tự tính được các số dùng một lần, và $G$ không giả ngẫu nhiên: một bộ phân biệt chỉ cần so sánh các câu trả lời của máy tiên tri với giá trị của $G$.
:::

::: solution exr:dsig-stateless
1. Với $i < j$, chữ ký thứ $i$ và chữ ký thứ $j$ dùng cùng một lá với xác suất $1/N$. Có $n(n-1)/2$ cặp, nên cận hợp (@thm:union-bound) cho $p(n) \le n(n-1)/(2N)$.

2. Các lá của $i$ chữ ký đầu tiên đôi một khác nhau với một xác suất nào đó, và với điều kiện đó, lá thứ $i + 1$ là mới với xác suất $1 - i/N$. Vậy
$$ 1 - p(n) = \prod_{i=1}^{n-1} \left( 1 - \frac{i}{N} \right) \le \prod_{i=1}^{n-1} e^{-i/N} = \exp\!\left( -\frac{n(n-1)}{2N} \right) . $$

3. Với $N = 2^{20}$, cận trên cho $p(1024) \le 1024 \cdot 1023 / 2^{21} < 1/2$. Cận dưới cho $p(n) \ge 1/2$ ngay khi $n(n-1) \ge 2 \ln 2 \cdot N \approx 1453635$, và điều này đúng lần đầu tiên với $n = 1207$. Vậy số $n$ nhỏ nhất với $p(n) \ge 1/2$ nằm giữa 1025 và 1207, và chương trình tìm ra 1206. Cả hai cận đều có bậc $\sqrt{N} = 2^{h/2}$: lược đồ không có trạng thái chịu được khoảng $2^{h/2}$ chữ ký, chứ không phải $2^h$.

4. Hai chữ ký dùng một lá là hai thông điệp dưới một khóa dùng một lần. Với các khóa Lamport, @exr:dsig-lamport-two cho một chữ ký giả mạo ngay khi hai giá trị băm khác nhau ở hai vị trí. Cận của phần 1 là $2^{30}(2^{30} - 1)/2^{h+1}$. Với $h = 89$, cận này nhỏ hơn $2^{60}/2^{90} = 2^{-30}$, và với $h = 88$, cận này lớn hơn $2^{-30}$. Vậy $h$ phải ít nhất là 89, và đó là một cây quá lớn để dựng cả cây cùng một lúc. Boneh và Shoup dựng một cây như vậy từng tầng một từ một hàm giả ngẫu nhiên, với các khóa ký được nhiều lần tại các nút trong, và chứng minh một cận có cùng số hạng ngày sinh [@bonehshoup2023, Mục 14.6.3].
:::

::: solution exr:dsig-forking-one
Đặt $X = (\mathit{in}, \rho)$ và $a(X) = \Pr[J = 1 \mid X]$, sao cho $\mathbb{E}[a(X)] = \mathrm{acc}$. Khi đã biết $X$, hai lần chạy dùng hai giá trị độc lập và phân phối đều $h_1$ và $h'_1$, nên $\Pr[J = J' = 1 \mid X] = a(X)^2$. Ngoài ra $h'_1$ phân phối đều và độc lập với lần chạy thứ nhất, nên $\Pr[J = 1, \, h'_1 = h_1 \mid X] = a(X)/h$. Do đó
$$ \mathrm{frk} = \mathbb{E}\left[ a(X)^2 - \frac{a(X)}{h} \right] \ge \mathbb{E}[a(X)]^2 - \frac{\mathrm{acc}}{h} = \mathrm{acc}\left( \mathrm{acc} - \frac{1}{h} \right) , $$
theo bất đẳng thức Jensen (@thm:jensen). Đẳng thức đầu tiên đúng vì, khi đã biết $X$, biến cố $J = J' = 1$ là hợp rời của sự thành công của $F_{\mathcal{A}}$ và biến cố $J = 1, \, h'_1 = h_1$; trong biến cố thứ hai, $J' = 1$ tự động đúng.

Với thuật toán dùng tập $S$, ta có $a(X) = \varepsilon$ với mọi $X$, nên bất đẳng thức Jensen trở thành đẳng thức. Tính trực tiếp: $\mathrm{frk} = \Pr[h_1 \in S, \, h'_1 \in S \setminus \{h_1\}] = \varepsilon \cdot (\varepsilon h - 1)/h = \varepsilon(\varepsilon - 1/h)$.
:::

::: solution exr:dsig-listener
Thuật toán $\mathcal{B}$ nhận $y$. Thuật toán tạo $n$ bản ghi theo @eq:dsig-simulate: thuật toán chọn $e_t \in \mathcal{C}$ và $s_t \in \mathbb{Z}/q\mathbb{Z}$ rồi đặt $R_t = g^{s_t} y^{-e_t}$. Mục 8.4 đã chỉ ra rằng các bản ghi này có đúng phân phối của các bản ghi trung thực. Thuật toán $\mathcal{B}$ đưa các bản ghi này cho $\mathcal{A}$, và sau đó $\mathcal{A}$ gửi một cam kết $R$.

Bây giờ áp dụng @exr:dsig-forking-one, hoặc @lem:dsig-forking với $Q = 1$. Thuật toán $\mathcal{A}^*$ của bổ đề có đầu vào $\mathit{in} = y$. Các lựa chọn ngẫu nhiên $\rho$ của $\mathcal{A}^*$ là các lựa chọn ngẫu nhiên của $\mathcal{A}$ và của phép mô phỏng. Thuật toán $\mathcal{A}^*$ nhận một giá trị $h_1 = e \in \mathcal{C}$ làm câu thách đấu, và đưa ra $J = 1$ và $\mathit{out} = (R, e, s)$ nếu bên kiểm tra chấp nhận, và $J = 0$ trong trường hợp ngược lại. Những gì $\mathcal{A}$ thấy có phân phối của trò chơi thật, nên $\mathrm{acc} = \varepsilon$. Thuật toán rẽ nhánh chạy $\mathcal{A}^*$ hai lần với cùng các lựa chọn ngẫu nhiên. Khi đó cả hai lần chạy gửi cùng một $R$, vì $R$ đến trước câu thách đấu. Với xác suất ít nhất là $\varepsilon(\varepsilon - 1/h)$, cả hai lần chạy đều vượt qua phép kiểm tra với các câu thách đấu $e \ne e'$. Đây là hai số nguyên khác nhau nhỏ hơn $h \le q$, nên $e - e' \not\equiv 0 \pmod q$, và @eq:dsig-extract cho $x$. Thời gian của $\mathcal{B}$ là thời gian của hai lần chạy $\mathcal{A}$, cộng với $2n$ phép lũy thừa cho các bản ghi.

Giả sử $\varepsilon$ không phải là không đáng kể. Khi đó có một $c$ sao cho $\varepsilon(\lambda) \ge \lambda^{-c}$ với vô số $\lambda$. Vì $1/h$ không đáng kể, ta có $1/h \le \lambda^{-c}/2$ với mọi $\lambda$ đủ lớn. Với vô số $\lambda$ đủ lớn mà $\varepsilon \ge \lambda^{-c}$, ta được $\varepsilon(\varepsilon - 1/h) \ge \varepsilon \cdot \varepsilon/2 \ge \lambda^{-2c}/2$. Vậy $\mathcal{B}$ tìm được lôgarit rời rạc với một xác suất không phải là không đáng kể. Nếu lôgarit rời rạc là khó, thì mọi kẻ nghe lén hiệu quả chỉ vượt qua phép kiểm tra với xác suất không đáng kể.
:::

::: solution exr:dsig-rogue-key
1. Ta có $pk_E = 5P_0 - 3P_0 = 2P_0 = (48, 155)$. Chữ ký gộp giả là $\sigma = t \, H(\texttt{buy}) = 35 P_0 = P_0 = (568, 136)$, vì $35 \equiv 1 \pmod{17}$. Phép kiểm tra: $\hat e(\sigma, P_0) = z$, và $\hat e(H(\texttt{buy}), pk_A + pk_E) = \hat e(7P_0, 5P_0) = z^{35} = z$. Các phép thử của gói `signatures` kiểm tra các điểm này và phép kiểm tra chữ ký gộp.

2. Bằng chứng $\pi_E$ hợp lệ, nên
$$ \hat e(\pi_E, g) = \hat e(H'(pk_E), g^t pk_A^{-1}) = \hat e(H'(pk_E)^t, g) \, \hat e(H'(pk_E), pk_A)^{-1} . $$
Đặt $\sigma' = H'(pk_E)^t \, \pi_E^{-1}$. Khi đó $\hat e(\sigma', g) = \hat e(H'(pk_E), pk_A)$, nên $\sigma'$ là chữ ký BLS của $A$, với hàm băm $H'$, trên thông điệp $pk_E$, và $E$ tính được chữ ký này từ $t$ và $\pi_E$. Với hàm băm $H'$, người ký $A$ chỉ ký khóa $pk_A$ của chính mình, trong bằng chứng sở hữu khóa của mình. Vậy nếu $pk_E \ne pk_A$ thì $(pk_E, \sigma')$ là một chữ ký giả mạo chống lại BLS với hàm băm $H'$, và các chữ ký của $A$ dưới $H$ không giúp được gì. Trong chứng minh của @thm:dsig-bls, $\mathcal{B}$ có thể trả lời mọi truy vấn tới $H$ bằng $g^r$ với một $r$ đã biết, và trả lời truy vấn ký trên thông điệp đó bằng $(g^a)^r$. Vậy theo định lý đó, $E$ chỉ thành công với xác suất nhỏ khi bài toán Diffie-Hellman tính toán là khó. Nếu $pk_E = pk_A$ thì $g^t = pk_A^2$, nên $E$ biết khóa bí mật $t/2 \bmod q$ của $A$: $E$ đã tìm được một lôgarit rời rạc.

3. Nếu $H' = H$, thì bằng chứng sở hữu khóa $H(pk)^x$ là chữ ký trên thông điệp $pk$. Giả sử $A$ ký các thông điệp do người khác chọn. Khi đó $E$ nhờ $A$ ký xâu $pk_E$ và nhận được $H(pk_E)^a$. Kẻ tấn công $E$ đặt $\pi_E = H(pk_E)^t \, (H(pk_E)^a)^{-1}$, và phép tính của phần 2 cho thấy $\pi_E$ là một bằng chứng hợp lệ cho $pk_E = g^t pk_A^{-1}$. Khóa gian lận vượt qua phép kiểm tra, và tấn công của Mục 8.7 lại có hiệu lực. Đây là quy tắc của @pit:hmsg-domains: hai cách dùng của khóa cần các hàm băm trên các miền tách rời.
:::

::: solution exr:dsig-fdh-coron
1. Với mỗi truy vấn, $r_i$ là một phần tử khả nghịch phân phối đều, và theo @lem:rsac-carmichael, $x \mapsto x^e$ là một hoán vị của các phần tử khả nghịch, nên $r_i^e$ là một phần tử khả nghịch phân phối đều. Tích của phần tử khả nghịch $y$ với một phần tử khả nghịch phân phối đều cũng là một phần tử khả nghịch phân phối đều. Vậy với giá trị nào của $c_i$ thì giá trị băm cũng là một phần tử khả nghịch phân phối đều, độc lập với $c_i$ và với các giá trị khác. Một câu trả lời ký $r_i$ là căn bậc $e$ duy nhất của giá trị băm, nên nó là một hàm của giá trị băm. Do đó những gì $\mathcal{A}'$ thấy cho đến khi $\mathcal{B}$ dừng có phân phối của trò chơi $G_1$ trong chứng minh của @thm:dsig-fdh, và không phụ thuộc vào các đồng xu.

2. Với một truy vấn ký trên $m_i$, $\mathcal{B}$ trả lời $r_i$ nếu $c_i = 1$, và dừng nếu $c_i = 0$. Nếu $\mathcal{A}'$ trả về một chữ ký giả mạo $(m_I, \sigma^*)$ với $c_I = 0$ thì $(\sigma^*)^e \equiv y \, r_I^e$, nên $(\sigma^* r_I^{-1})^e \equiv y$, và $\mathcal{B}$ trả về $\sigma^* r_I^{-1} \bmod N$. Nếu $c_I = 1$ thì $\mathcal{B}$ thất bại.

3. Chơi $G_1$ với một người ký biết $d$, và chọn các đồng xu $c_i$ ở bên ngoài; theo phần 1, các đồng xu này độc lập với những gì $\mathcal{A}'$ thấy. Gọi $W$ là biến cố $\mathcal{A}'$ thắng, và gọi $E$ là biến cố $c_i = 1$ với mọi thông điệp đã được ký và $c_I = 0$ với thông điệp bị giả mạo. Trên $W \cap E$, thuật toán $\mathcal{B}$ không bao giờ dừng, $\mathcal{A}'$ thấy cùng các giá trị, và $\mathcal{B}$ thành công. Những gì $\mathcal{A}'$ thấy xác định tập các thông điệp đã được ký, có nhiều nhất là $q_S$ phần tử, và trên $W$, tập này không chứa $m_I$. Vậy $\Pr[E \mid \text{những gì } \mathcal{A}' \text{ thấy}] \ge \rho^{q_S}(1 - \rho)$ trên $W$, và $\Pr[\mathcal{B} \text{ thành công}] \ge \Pr[W \cap E] \ge \rho^{q_S}(1 - \rho) \Pr_{G_1}[W]$.

4. Với $\rho = q_S/(q_S + 1)$,
$$ \rho^{q_S}(1 - \rho) = \frac{1}{q_S + 1} \left( 1 + \frac{1}{q_S} \right)^{-q_S} \ge \frac{1}{\mathrm{e}\,(q_S + 1)} , $$
vì $\ln(1 + t) \le t$ cho $(1 + 1/q_S)^{q_S} \le \mathrm{e}$. Với $q_S = 0$, lấy $\rho = 0$, và giá trị bằng $1$. Với cận của $\Pr_{G_1}[W]$ từ chứng minh của @thm:dsig-fdh,
$$ \mathrm{Adv}_{\mathrm{RSA}}(\mathcal{B}) \ge \frac{1}{\mathrm{e}\,(q_S + 1)} \left( \mathrm{Adv}_{\mathrm{FDH}}(\mathcal{A}) - \frac{Q\,(p + q - 1)}{N} \right) , $$
và đây là khẳng định cần chứng minh. Vì $\mathrm{e} < 3$, phần mất mát nhỏ hơn $3(q_S + 1)$. Với $q_S = 2^{30}$, khi kẻ tấn công hỏi $2^{60}$ truy vấn băm, phần mất mát giảm từ hơn $2^{60}$ xuống dưới $2^{32}$.
:::

::: solution exr:dsig-forking-general
1. Cố định $j$, và đặt $X = (\mathit{in}, \rho, h_1, \ldots, h_{j-1})$ và $T = (h_{j+1}, \ldots, h_Q)$. Khi đã biết $(X, T)$, biến cố $J = j$ chỉ phụ thuộc vào $h_j$. Gọi $b(X, T)$ là xác suất của biến cố đó theo $h_j$. Khi đã biết $(X, T)$, hai lần chạy dùng hai giá trị độc lập và phân phối đều $h_j$ và $h'_j$, nên $\Pr[J = J' = j \mid X, T] = b(X, T)^2$. Như trước, biến cố $J = j$ và $h'_j = h_j$ cùng xảy ra có xác suất $b(X, T)/h$. Theo bất đẳng thức Jensen, $\mathbb{E}[b(X, T)^2] \ge \mathbb{E}[b(X, T)]^2 = a_j^2$, trong đó $a_j = \Pr[J = j]$. Phần còn lại của chứng minh của @lem:dsig-forking không thay đổi.

2. Biến cố $J = 0$ xảy ra khi và chỉ khi không có $h_j$ nào nằm trong $S$, và biến cố này có xác suất $(1 - p)^Q$. Giả sử lần chạy thứ nhất có $J = j$: khi đó $h_1, \ldots, h_{j-1} \notin S$ và $h_j \in S$. Lần chạy thứ hai giữ nguyên $h_1, \ldots, h_{j-1}$, nên $J' = j$ khi và chỉ khi $h'_j \in S$. Phép rẽ nhánh thành công khi $h'_j \in S \setminus \{h_j\}$, với xác suất $(p h - 1)/h = p - 1/h$, độc lập với lần chạy thứ nhất. Vậy $\mathrm{frk} = \mathrm{acc}\,(p - 1/h)$.

3. Đặt $f(t) = 1 - Qt + \binom{Q}{2} t^2 - (1 - t)^Q$ trên $[0, 1]$. Khi đó $f(0) = f'(0) = 0$ và $f''(t) = Q(Q-1)\big(1 - (1-t)^{Q-2}\big) \ge 0$, nên $f \ge 0$. Do đó $\mathrm{acc} = 1 - (1-p)^Q \ge Qp - \binom{Q}{2} p^2 = Qp\,(1 - (Q-1)p/2)$. Nếu $Qp \le 1/5$ thì $(Q - 1)p/2 \le 1/10$ và $\mathrm{acc} \ge 0.9\,Qp$, nên $p \le \mathrm{acc}/(0.9\,Q)$. Kết hợp với phần 2,
$$ \mathrm{frk} \le \mathrm{acc} \cdot p \le \frac{\mathrm{acc}^2}{0.9\,Q} . $$
Một bổ đề có dạng $\mathrm{frk} \ge c \cdot \mathrm{acc}^2/Q - \mathrm{acc}/h$ phải đúng cho $\mathcal{A}$ này với mọi $h$, nên $c \le 1/0.9$.
:::

::: solution exr:dsig-compute
Ví dụ dưới đây, lấy từ các phép thử của gói, in ra `x = 123` và `k = 678  d = 345`; `go test` kiểm tra đầu ra này.

```go file=examples/C9/signatures/example_test.go region=compute
// The compute exercise: the key from two runs with one commitment, and the
// nonce and the key of an ECDSA signer who used one nonce two times.
func Example_compute() {
    x := signatures.Running.Extract(big.NewInt(5), big.NewInt(692), big.NewInt(9), big.NewInt(165))
    fmt.Println("x =", x)

    // (h1 - h2)/(s1 - s2) mod 1021 is Extract with the roles of the hashes
    // and the answers exchanged.
    n := big.NewInt(1021)
    mod := signatures.Group{P: n, Q: n, G: big.NewInt(1)}
    k := mod.Extract(big.NewInt(32), big.NewInt(100), big.NewInt(505), big.NewInt(200))
    d := new(big.Int).Mul(big.NewInt(32), k)
    d.Sub(d, big.NewInt(100))
    d.Mul(d, new(big.Int).ModInverse(big.NewInt(252), n))
    d.Mod(d, n)
    fmt.Println("k =", k, " d =", d)
    // Output:
    // x = 123
    // k = 678  d = 345
}
```

`Extract(e1, s1, e2, s2)` trả về $(s_1 - s_2)(e_1 - e_2)^{-1} \bmod Q$. Khi được gọi với các câu trả lời ở vị trí của các câu thách đấu, hàm trả về $(h_1 - h_2)(s_1 - s_2)^{-1} \bmod 1021$. Đây là $k$, vì $s_1 k - s_2 k = h_1 - h_2$ khi cả hai chữ ký dùng $k$ và cùng một $r$. Khi đó $d = (s_1 k - h_1) r^{-1}$.
:::

::: solution exr:dsig-lean
```lean
example (p : ℕ) [Fact p.Prime] (k x e e' s s' : ZMod p)
    (hs : s = k + e * x) (hs' : s' = k + e' * x) (he : e ≠ e') :
    x = (s - s') / (e - e') := by
  have h : e - e' ≠ 0 := sub_ne_zero.mpr he
  rw [hs, hs']
  field_simp
  ring
```
Giả thiết `h` là điều mà `field_simp` cần để khử mẫu số. Sau `rw`, mục tiêu là $x = (k + ex - (k + e'x))/(e - e')$, `field_simp` biến mục tiêu này thành một phương trình không có phép chia, rồi `ring` chứng minh phương trình đó. Nhờ instance `Fact p.Prime`, `ZMod p` là một trường.
:::
