---
title: "Lời giải"
source: content/C9-cryptography/04-hash-functions/solutions.md
source_hash: "e6c4c35a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hmsg-opening
1. Không. Với phép kiểm tra thông thường, $\mathrm{Vrfy}_k(m, t') = 1$ chỉ khi $t' = \mathrm{Mac}_k(m) = t$, nên mọi $t' \ne t$ đều bị từ chối.
2. Bây giờ $t_1 = E_k(\texttt{42}) = \texttt{b5}$ và $t_2 = E_k(\texttt{41}) = \texttt{aa}$. Kẻ tấn công gửi $(\texttt{42}, \texttt{41} \oplus \texttt{b5}) = (\texttt{42}, \texttt{f4})$ với thẻ $\texttt{aa}$. Bên nhận tính $E_k(\texttt{42}) = \texttt{b5}$, rồi $\texttt{b5} \oplus \texttt{f4} = \texttt{41}$ và $E_k(\texttt{41}) = \texttt{aa}$.
3. Kẻ tấn công có thể đoán. Giá trị của một hàm ngẫu nhiên tại một điểm mới có phân phối đều, nên một thẻ $\ell$ bit được đoán đúng với xác suất $2^{-\ell}$. Không mã xác thực nào với thẻ $\ell$ bit tránh được điều này.
:::

::: answer chk:hmsg-carter-wegman
1. Quy tắc Horner cho $a = 1$, rồi $1 \cdot 345 + 1 = 346$, rồi $346 \cdot 345 + 2 = 119372 \equiv 149$, và cuối cùng $149 \cdot 345 = 51405 \equiv 455$. Thẻ là $455 + 712 = 1167 \equiv 148$.
2. Không có khối độ dài, thông điệp $m$ cho đa thức $m_1 x^s + \cdots + m_s x$. Một khối 0 ở đầu không làm thay đổi đa thức này. Vậy $(3, 141)$ và $(0, 3, 141)$ đều cho $3x^2 + 141x$ và có cùng thẻ dưới mọi khóa.
3. Với khối độ dài, ta có $l = 2^{20} + 1$, nên cận là $(2^{20} + 1)/2^{64}$, khoảng $2^{-44}$.
:::

::: answer chk:hmsg-collisions
1. Giá trị trung bình là khoảng $1.25 \cdot 2^{32}$, tức là $5.4 \cdot 10^9$ lần tính giá trị. Một nghịch ảnh cần khoảng $2^{64}$ lần, tức là $1.8 \cdot 10^{19}$ lần.
2. Khi đó $t = 0$, nên điểm bắt đầu không có phần tử đứng trước nằm trên một đuôi. Bước 2 kết thúc với $y = x_i$ cho một bội $i$ của $c$, nên $y = x_0$. Bước 4 dừng ngay với $x = y = x_0$, và không có va chạm nào để trả về.
3. Ở đây $2^{\ell} \le 2^{2 \log_2 \lambda + 1} = 2\lambda^2$. Băm $2^{\ell} + 1$ xâu khác nhau. Theo nguyên lý chuồng bồ câu, có hai xâu trong số đó có cùng giá trị. Việc này tốn nhiều nhất là $2\lambda^2 + 1$ lần tính giá trị, là một số có dạng đa thức, và thắng với xác suất 1.
:::

::: answer chk:hmsg-merkle-damgard
1. Hai lần. Phần đệm thêm ít nhất là $1 + 8 = 9$ byte, và $100 + 9 = 109 > 64$, nên văn bản sau khi thêm phần đệm có 128 byte.
2. Các $n$ bit đầu tiên của $I_{j+1}$ là $z_j$, và các $n$ bit đầu tiên của $I'_{j+1}$ là $z'_j$. Hai đầu vào bằng nhau thì có các bit đầu bằng nhau.
3. Khóa và thông điệp cho sáu khối. Từ thẻ, ta có $h(459, 500) = 487$, rồi $h(487, 7) = 457$, và khối độ dài 6 cho $h(457, 6) = 666$.
:::

::: answer chk:hmsg-hmac-sponge
1. Kẻ tấn công chỉ thấy hàm băm bên ngoài. Một phép mở rộng của hàm băm bên ngoài cho giá trị của $H$ trên $(k \oplus \mathrm{opad}) \,\|\, v \,\|\, \mathrm{pad} \,\|\, y$. Đầu vào bên ngoài của một thông điệp gồm một khối khóa và 32 byte, nên xâu này không là đầu vào bên ngoài của thông điệp nào.
2. Hai lần. Tốc độ là 136 byte, và $200 + 1 \le 272$, nên thông điệp sau khi thêm phần đệm có hai khối. Đầu ra 256 bit nằm vừa trong phần tốc độ, nên bước vắt không cần thêm lần gọi nào.
3. Một va chạm bên trong trên 128 bit dung lượng tốn khoảng $2^{64}$ lần gọi. Con số này rẻ hơn $2^{128}$ của tấn công ngày sinh trên đầu ra, nên chi phí là khoảng $2^{64}$.
:::

::: answer chk:hmsg-merkle-tree
1. Có 30 giá trị, nên bằng chứng có $30 \cdot 32 = 960$ byte.
2. Lá $\mathtt{c}$ có chỉ số $2 = 010$. Bằng chứng gồm giá trị $\mathtt{d070dc5b}\ldots$ của lá $\mathtt{d}$, giá trị $\mathtt{b137985f}\ldots$ của nút nằm phía trên $\mathtt{a}$ và $\mathtt{b}$, và giá trị $\mathtt{942c3c76}\ldots$ của nút nằm phía trên $\mathtt{e}, \ldots, \mathtt{h}$.
3. Đó là $D + 1$ giá trị trên đường đi: giá trị của lá, các giá trị của các tổ tiên của lá, và gốc.
:::

::: answer chk:hmsg-random-oracle
1. Xác suất không vượt quá $q(q-1)/2^{129} < 2^{80}/2^{129} = 2^{-49}$.
2. Một tiên tri ngẫu nhiên cho cùng một câu trả lời với một truy vấn lặp lại. Kẻ tấn công đã giữ giá trị cũ, và có thể hỏi lại hoặc dùng giá trị cũ về sau. Một câu trả lời bị thay đổi sẽ không có phân phối của một tiên tri ngẫu nhiên, nên chứng minh sẽ không còn nói về đúng trò chơi.
3. Chứng minh dùng việc $H$ không có cấu trúc bên trong. SHA-256 có cấu trúc như vậy: hàm này là một chuỗi của một hàm nén, và phép mở rộng độ dài của @prop:hmsg-length-extension giả mạo được các thẻ của $\mathrm{SHA256}(k \,\|\, m)$.
:::

::: answer chk:hmsg-authenticated
1. Bên nhận trả về $\bot$, trừ một khả năng có xác suất không đáng kể, vì cặp đã bị đổi là mới và một thẻ hợp lệ trên cặp đó sẽ là một lần giả mạo. Mọi bản mã bị đổi đều nhận cùng một $\bot$, nên kẻ tấn công không biết được gì về nội dung.
2. Trong trò chơi 1, mỗi truy vấn giải mã nhận hoặc thông điệp của một truy vấn mã hóa trước đó, là thông điệp mà $\mathcal{B}$ đã lưu lại, hoặc $\bot$. Không câu trả lời nào cần $k_E$.
3. Hai thông điệp dùng cùng các khối bộ đếm, nên $c_1 \oplus c_2 = m_1 \oplus m_2$. Các đầu vào của GHASH là $c_i$ và cùng một khối độ dài, nên $T_1 \oplus T_2 = (c_1 \oplus c_2) H^2$. Điều này cho $H^2$, và $H$ là căn bậc hai duy nhất của $H^2$, vì phép bình phương là một song ánh của một trường đặc số 2. Khi đó $E_K(J_0) = T_1 \oplus S_1$, và kẻ tấn công có thể tạo thẻ cho mọi bản mã dưới số dùng một lần này.
:::

## Bài tập

::: solution exr:hmsg-poly-compute
1. Ta có $a = 1$, rồi $1 \cdot 345 + 2 = 347$, rồi $347 \cdot 345 + 3 = 119718 \equiv 495$, rồi đến khối độ dài: $495 \cdot 345 + 3 = 170778 \equiv 605$, và cuối cùng $605 \cdot 345 = 208725 \equiv 849$. Thẻ là $849 + 712 = 1561 \equiv 542$.
2. Với $(3, 141, 0)$: $3$, rồi $157$, rồi $157 \cdot 345 + 0 = 54165 \equiv 158$, rồi $158 \cdot 345 + 3 = 54513 \equiv 506$, và $506 \cdot 345 = 174570 \equiv 321$. Thẻ là $321 + 712 \equiv 14$. Với $(0, 3, 141)$: $0$, rồi $3$, rồi $3 \cdot 345 + 141 = 1176 \equiv 157$, rồi $157 \cdot 345 + 3 = 54168 \equiv 161$, và $161 \cdot 345 = 55545 \equiv 519$. Thẻ là $519 + 712 \equiv 212$. Ba thẻ $886$, $14$ và $212$ khác nhau.
3. Không có khối độ dài, $(3, 141)$ cho $3x^2 + 141x$, $(0, 3, 141)$ cho cùng đa thức đó, và $(3, 141, 0)$ cho $3x^3 + 141x^2$. Vậy $(3, 141)$ và $(0, 3, 141)$ có cùng thẻ dưới mọi khóa. Một khối 0 ở cuối làm thay đổi đa thức, còn một khối 0 ở đầu thì không.
:::

::: solution exr:hmsg-proof-size
1. Ta có $D = 16$, nên bằng chứng có 16 giá trị và $16 \cdot 32 = 512$ byte.
2. Phép kiểm tra gọi SHA-256 $D + 1 = 17$ lần. Cây có $2n - 1 = 131071$ nút, mỗi nút một lần gọi.
3. Với $D = 17$, bằng chứng có 17 giá trị và 544 byte, phép kiểm tra gọi 18 lần, và cây có $262143$ nút. Khi số bản ghi tăng gấp đôi, mỗi bằng chứng có thêm một giá trị.
:::

::: solution exr:hmsg-birthday-160
1. Với $N = 2^{160}$, giá trị trung bình là khoảng $1.2533 \cdot 2^{80} \approx 1.52 \cdot 10^{24}$, và xác suất $1/2$ đạt được sau khoảng $1.1774 \cdot 2^{80} \approx 1.42 \cdot 10^{24}$ lần tính giá trị.
2. Thời gian là $1.1774 \cdot 2^{80} / 2^{40} = 1.1774 \cdot 2^{40} \approx 1.29 \cdot 10^{12}$ giây, khoảng $41000$ năm. Với giá trị trung bình, thời gian là khoảng $44000$ năm.
3. Tỉ số là $1.2533 \cdot 2^{80} / 2^{63.1} = 1.2533 \cdot 2^{16.9} \approx 1.5 \cdot 10^5$. Điều này khớp với hệ số lớn hơn 100000 trong Mục 4.5.
:::

::: solution exr:hmsg-cbc-fails
1. Hỏi thẻ $t = E_k(m)$ của một khối $m$. Thông điệp $(m, m \oplus t)$ có thẻ $t$: chuỗi là $E_k(m) = t$, rồi $E_k(t \oplus m \oplus t) = E_k(m) = t$. Thông điệp này có hai khối, nên là thông điệp mới.
2. Gửi $(m_1, \ldots, m_s, m'_1 \oplus t, m'_2, \ldots, m'_r)$ với thẻ $t'$. Sau $s$ khối, giá trị chuỗi là $t$. Bước tiếp theo là $E_k(t \oplus m'_1 \oplus t) = E_k(m'_1)$, là bước đầu tiên của chuỗi của $m'$, và từ đó chuỗi đi theo $m'$ đến $t'$. Thông điệp này dài hơn cả hai truy vấn, nên là thông điệp mới.
3. Hỏi $t_1$, là thẻ của $(m_1)$, và $t_2$, là thẻ của $(m_2)$, với $m_1 \ne m_2$. Chuỗi của $(m_1, \langle 1 \rangle)$ là $E_k(m_1)$, rồi $t_1$. Sau đó hỏi $t_3$, là thẻ của $(m_1, \langle 1 \rangle, w)$ với một khối $w$ bất kỳ. Chuỗi của thông điệp này đi qua $t_1$ sau hai bước, rồi đến $z_3 = E_k(t_1 \oplus w)$, và $t_3 = E_k(z_3 \oplus \langle 3 \rangle)$. Bây giờ giả mạo thông điệp $(m_2, \langle 1 \rangle, w \oplus t_1 \oplus t_2)$ với thẻ $t_3$. Chuỗi của thông điệp này đi qua $t_2$ sau hai bước, rồi đến $E_k(t_2 \oplus w \oplus t_1 \oplus t_2) = z_3$, và khối độ dài 3 cho $t_3$. Khối đầu tiên của thông điệp này là $m_2 \ne m_1$, nên thông điệp này chưa được hỏi.
:::

::: solution exr:hmsg-nonce-reuse
Vì $t = P_m(k) + r$ và $t' = P_{m'}(k) + r$, ta có $D(k) = (t - r) - (t' - r) - (t - t') = 0$. Mục 4.2 đã chỉ ra rằng $P_m - P_{m'} - \delta$ là một đa thức khác $0$ với mọi $\delta$, ở đây $\delta = t - t'$. Cả hai thông điệp có nhiều nhất là $l - 1$ khối, nên $D$ có bậc không vượt quá $l$.

Gọi $R$ là tập các nghiệm của $D$. Tập $R$ chứa $k$, và có nhiều nhất là $l$ phần tử theo @prop:idom-roots. Kẻ tấn công tính $R$, chọn $x \in R$ theo phân phối đều, và lấy phần tử đệm $r_x = t - P_m(x)$. Với một thông điệp mới $m^*$, kẻ tấn công đưa ra thẻ $P_{m^*}(x) + r_x$. Nếu $x = k$, thì $r_x = r$, và thẻ là đúng.

Kẻ tấn công lấy $x$ từ $R$ bằng các đồng xu của chính mình, nên $x$ độc lập với $k$ khi $R$ đã cố định. Bất kể phân phối của $k$ trên $R$, xác suất để $x = k$ là $1/\lvert R \rvert \ge 1/l$. Lấy trung bình trên các tập $R$ có thể có thì cận này vẫn giữ nguyên.
:::

::: solution exr:hmsg-length-extension
1. Đọc $t$ thành tám từ 32 bit, byte cao đứng trước; đây là giá trị chuỗi sau văn bản đã thêm phần đệm $x \,\|\, \mathrm{Pad}(n)$. Văn bản đã thêm phần đệm này có $n' = n + \lvert \mathrm{Pad}(n) \rvert$ byte, là một bội của 64. Văn bản mới có $n' + \lvert y \rvert$ byte, nên phần còn lại của văn bản mới là $y \,\|\, \mathrm{Pad}(n' + \lvert y \rvert)$. Gọi `Compress` trên mỗi khối 64 byte của phần còn lại, rồi viết lại tám từ thành xâu byte. Đây là chứng minh của @prop:hmsg-length-extension với phần đệm của SHA-256.
2. Ở đây $x$ có 26 byte, nên $\mathrm{Pad}(26)$ có 38 byte: $\texttt{80}$, rồi 29 byte 0, rồi độ dài 208 tính bằng bit dưới dạng $\texttt{00} \ldots \texttt{00}\,\texttt{d0}$. Giá trị băm của $x$ bắt đầu bằng $\texttt{0879875e}$. Hàm này và `Sum256` của 76 byte $x \,\|\, \mathrm{Pad}(26) \,\|\, y$ đều cho
$$ \mathtt{896638dc\ 2785a006\ a199a441\ 60850282\ 7ca98900\ 9a0877db\ 1879a2fb\ 308ed574} . $$
Phần còn lại là một khối, nên hàm gọi `Compress` một lần.
3. Hàm cần toàn bộ giá trị chuỗi gồm tám từ làm điểm bắt đầu của bước tiếp theo. SHA-512/256 chỉ đưa ra một nửa giá trị chuỗi của mình. Một phép mở rộng phải đoán 256 bit còn lại.
:::

::: solution exr:hmsg-mac-then-encrypt
1. Tấn công dùng máy kiểm tra phần đệm gửi các bản mã $r \,\|\, c$ và chỉ cần biết phần đệm có đúng hay không. Một phần đệm sai cho lỗi thứ nhất, một phần đệm đúng cho lỗi thứ hai, vì khi đó thẻ gần như chắc chắn sai. Vậy bên nhận là một máy kiểm tra phần đệm, và tấn công của Chương 3 giải mã từng khối. Thẻ không ngăn được tấn công này, vì thẻ nằm bên trong văn bản đã mã hóa, và bên nhận xem phần đệm trước khi xem thẻ.
2. Thời gian trả lời. Một phần đệm đúng tốn thêm một lần tính thẻ, nên thời gian để lộ bit mà thông báo lỗi đã che giấu.
3. Ở đó, bên nhận kiểm tra thẻ trên bản mã trước. Một bản mã bị đổi nhận $\bot$ trước mọi phép giải mã, trừ một khả năng có xác suất không đáng kể. Bên nhận không xem phần đệm nào của một bản mã như vậy, nên cả câu trả lời lẫn thời gian trả lời đều không phụ thuộc vào nội dung.
:::

::: solution exr:hmsg-half-input
1. Giả sử $H'^s(x) = H'^s(x')$ với $x \ne x'$. Các $\ell$ bit cuối trùng nhau, nên $H^s(x) = H^s(x')$, là một va chạm của $H^s$. Kẻ tấn công chống lại $H$ chạy một kẻ tấn công chống lại $H'$ trên cùng $s$ và đưa ra cặp mà kẻ tấn công đó đưa ra. Kẻ tấn công thứ nhất thắng mỗi khi kẻ tấn công kia thắng.
2. Theo cùng cách đó, $G^s(x) = G^s(x')$ cho $H^s(x) = H^s(x')$ với $x \ne x'$.
3. Khóa để lộ nửa đầu của $x$, tức là $\ell$ trong số $2\ell$ bit của $x$. Tính kháng va chạm là một tính chất của các cặp đầu vào. Tính chất này không nói gì về việc giá trị băm để lộ những gì của một đầu vào, và một khóa cần một tính chất khác, chẳng hạn tính chất của mô hình tiên tri ngẫu nhiên trong Mục 4.7.
:::

::: solution exr:hmsg-strong
1. Cho $\mathcal{A}'$ là một kẻ giả mạo chống lại mã xác thực mới. Kẻ giả mạo $\mathcal{A}$ chống lại mã xác thực cũ chạy $\mathcal{A}'$. Với mỗi truy vấn $m$, kẻ giả mạo $\mathcal{A}$ hỏi máy tiên tri của chính mình để nhận $t = \mathrm{Mac}_k(m)$, lấy một bit $\beta$ có phân phối đều, và trả lời $t \,\|\, \beta$. Đây đúng là phân phối của trò chơi thật. Khi $\mathcal{A}'$ đưa ra $(m^*, t^* \,\|\, \beta^*)$ với một thông điệp mới $m^*$, thì $\mathcal{A}$ đưa ra $(m^*, t^*)$. Thông điệp này cũng mới đối với $\mathcal{A}$, và $\mathrm{Vrfy}'$ chấp nhận khi và chỉ khi $\mathrm{Vrfy}_k(m^*, t^*) = 1$. Vậy $\mathcal{A}$ thắng mỗi khi $\mathcal{A}'$ thắng.
2. Hỏi thẻ $t \,\|\, \beta$ của một thông điệp $m$, và đưa ra $(m, t \,\|\, (1 - \beta))$. Phép kiểm tra chấp nhận cặp này, và cặp này không nằm trong $Q$. Kẻ giả mạo thắng trò chơi mạnh với xác suất 1.
:::

::: solution exr:hmsg-encrypt-and-mac
1. Hỏi máy tiên tri mã hóa với $m_0$, và nhận kèm theo thẻ $t = \mathrm{Mac}_{k_M}(m_0)$. Gửi cặp $(m_0, m_1)$ với $m_1 \ne m_0$, và nhận một thẻ $t^*$ kèm theo bản mã thách đấu. Trả lời $b' = 0$ nếu $t^* = t$, và $b' = 1$ trong trường hợp ngược lại. Với $b = 0$, mã xác thực là tất định, nên $t^* = t$, và câu trả lời là đúng. Với $b = 1$, câu trả lời là đúng trừ khi $\mathrm{Mac}_{k_M}(m_1) = \mathrm{Mac}_{k_M}(m_0)$. Gọi $\varepsilon$ là xác suất của biến cố này. Một kẻ giả mạo hỏi thẻ của $m_0$ rồi đưa thẻ đó ra làm thẻ của $m_1$ thì thắng với xác suất $\varepsilon$, nên $\varepsilon$ không đáng kể. Khi đó $\Pr[b' = b] = 1 - \varepsilon/2$, và lợi thế là $\frac12 - \varepsilon/2$.
2. Một kẻ giả mạo $\mathcal{A}'$ chống lại $\mathrm{Mac}'$ cho một kẻ giả mạo $\mathcal{A}$ chống lại $\mathrm{Mac}$. Kẻ giả mạo $\mathcal{A}$ trả lời mỗi truy vấn $m$ bằng $b \,\|\, \mathrm{Mac}_k(m)$, trong đó $b$ được lấy từ chính $m$. Khi $\mathcal{A}'$ đưa ra $(m^*, b^* \,\|\, t^*)$, thì $\mathcal{A}$ đưa ra $(m^*, t^*)$. Nếu cặp thứ nhất hợp lệ, thì cặp thứ hai cũng hợp lệ. Với mã xác thực này, encrypt-and-MAC để lộ bit đầu tiên của mỗi thông điệp ở dạng rõ, bất kể hệ mã làm gì.
:::

::: solution exr:hmsg-compute
Hàm `FirstCollision32` trả về các số $69235$ và $95303$ với giá trị chung $\texttt{c11eb5e6}$. SHA-256 của văn bản `69235` bắt đầu bằng `c11eb5e648603242`, và SHA-256 của `95303` bắt đầu bằng `c11eb5e6b0d967bb`. Khi đến $95303$, bảng chứa $95303$ giá trị của $0, \ldots, 95302$, nên cuộc tìm kiếm đã thực hiện $95304$ lần tính giá trị. Giá trị trung bình là khoảng $82138$. Theo @eq:hmsg-birthday, một cuộc tìm kiếm vượt quá $95304$ lần thử với xác suất khoảng $e^{-95304 \cdot 95303 / 2^{33}} \approx e^{-1.06} \approx 0.35$, nên cuộc tìm kiếm này hơi kém may mắn.
:::

::: solution exr:hmsg-lean
```lean
example (f : (Fin 9 → Bool) → (Fin 8 → Bool)) :
    ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```
Bổ đề nói rằng một ánh xạ từ một kiểu hữu hạn có nhiều phần tử hơn vào một kiểu hữu hạn có ít phần tử hơn phải nhận một giá trị nào đó hai lần. Bổ đề cần bất đẳng thức giữa các số phần tử, ở đây là $2^8 < 2^9$. Chiến thuật `simp` tính cả hai số bằng `Fintype.card_fun`, `Fintype.card_bool` và `Fintype.card_fin`, rồi kiểm tra $256 < 512$. Với các kích thước từ khác, chỉ có bất đẳng thức này thay đổi.
:::

::: solution exr:hmsg-suffix-free
1. Cho $x \ne x'$ với $H^s(x) = H^s(x')$. Gọi $x_1, \ldots, x_B$ là các khối của $\mathrm{pad}(x)$ và $x'_1, \ldots, x'_{B'}$ là các khối của $\mathrm{pad}(x')$, với $B \le B'$, và cho các chuỗi cùng các đầu vào $I_i$ và $I'_i$ như trong chứng minh của @thm:hmsg-merkle-damgard. So sánh các đầu vào từ cuối: $I_{B-a}$ với $I'_{B'-a}$ cho $a = 0, \ldots, B - 1$. Vì $\mathrm{pad}(x)$ không phải là phần cuối của $\mathrm{pad}(x')$, các khối $x_{B-a}$ và $x'_{B'-a}$ khác nhau với một $a$ nào đó, nên có một cặp đầu vào khác nhau. Gọi $a$ là chỉ số nhỏ nhất như vậy. Nếu $a = 0$, thì $h^s(I_B) = H^s(x) = H^s(x') = h^s(I'_{B'})$. Nếu $a > 0$, thì $I_{B-a+1} = I'_{B'-a+1}$, và các $n$ bit đầu tiên của hai đầu vào này cho $h^s(I_{B-a}) = h^s(I'_{B'-a})$. Trong cả hai trường hợp, ta có một va chạm của $h^s$, với nhiều nhất là $B + B'$ lần tính giá trị.
2. Cho $x$ và $x'$ có lần lượt $L$ và $L'$ bit. Nếu $L \ne L'$, thì 64 bit cuối của các khối cuối khác nhau, nên các khối cuối khác nhau, và không xâu đã thêm phần đệm nào là phần cuối của xâu kia. Nếu $L = L'$, thì hai xâu đã thêm phần đệm có cùng độ dài, nên một phần cuối sẽ là toàn bộ xâu. Nhưng $x \ne x'$ cho $\mathrm{pad}(x) \ne \mathrm{pad}(x')$.
3. Với mọi đầu vào $x$, xâu đã thêm phần đệm của $u \,\|\, x$ là $u \,\|\, \mathrm{pad}(x)$, nên $\mathrm{pad}(x)$ là một phần cuối. Nếu $h^s(\mathrm{IV} \,\|\, u) = \mathrm{IV}$, thì chuỗi của $u \,\|\, x$ trở lại $\mathrm{IV}$ sau một bước rồi đi theo chuỗi của $x$. Vậy $H^s(u \,\|\, x) = H^s(x)$, và không có va chạm nào của $h^s$ suy ra từ cặp này: $u$ là một điểm bất động, không phải một va chạm.
:::

::: solution exr:hmsg-multicollision
1. Với ba chỉ số cố định $a < b < c$, biến cố $y_a = y_b = y_c$ có xác suất $1/N^2$: khi đã biết $y_a$, mỗi giá trị $y_b$ và $y_c$ trùng với $y_a$ với xác suất $1/N$. Cộng các xác suất này trên $\binom{n}{3}$ bộ ba (cận hợp) ta được khẳng định.
2. Số kỳ vọng các bộ ba bằng nhau là $\binom{n}{3}/N^2$, xấp xỉ $n^3/(6N^2)$. Số này bằng 1 khi $n \approx (6 \cdot 2^{64})^{1/3} \approx 1.82 \cdot 2^{21.33} \approx 4.8 \cdot 10^6$. Tấn công ngày sinh trên 32 bit trung bình cần khoảng $82000$ lần thử, tức là ít hơn khoảng 58 lần.
3. Với $r$ chỉ số cố định, xác suất để các giá trị bằng nhau là $1/N^{r-1}$, và có $\binom{n}{r} \le n^r / r!$ tập chỉ số. Vậy xác suất không vượt quá $n^r / (r!\, N^{r-1})$. Xác suất này nhỏ trừ khi $n$ gần $(r!)^{1/r} N^{(r-1)/r}$. Với $N = 2^{\ell}$, con số này là khoảng $2^{(r-1)\ell/r}$ lần tính giá trị, sai khác một hệ số chỉ phụ thuộc vào $r$.
:::

::: solution exr:hmsg-tree-domains
1. Gọi $u_0 = \mathtt{00} \,\|\, d$ và $u_1, \ldots, u_{D'}$ là các đầu vào của phép kiểm tra, sao cho $H^s(u_{D'}) = r$. Đi xuống cây trung thực từ gốc. Tại bước $a$, lấy nút trung thực $N_a$ ở mức $D - a$, bắt đầu từ gốc. Gọi $N_{a+1}$ là nút con của $N_a$ ở phía cho bởi bit $D' - 1 - a$ của $i$. So sánh $u_{D'-a}$ với đầu vào $U_a$ của $N_a$. Với $a = 0$, cả hai đều có giá trị băm $r$. Nếu $u_{D'-a} = U_a$, thì các giá trị con ở phía đã chọn trùng nhau, nên $H^s(u_{D'-a-1})$ là giá trị của $N_{a+1}$, tức là $H^s(U_{a+1})$. Vậy ở mỗi bước, hai đầu vào có cùng giá trị. Nếu hai đầu vào khác nhau ở một bước nào đó, ta có một va chạm. Nếu không, tiếp tục cho đến khi một đường đi kết thúc. Nếu $D' < D$, thì tại $a = D'$, đầu vào của phép kiểm tra là $u_0 = \mathtt{00} \,\|\, d$, trong khi $N_{D'}$ là một nút bên trong, có đầu vào bắt đầu bằng $\mathtt{01}$. Nếu $D' > D$, thì tại $a = D$, nút $N_D$ là một lá, có đầu vào bắt đầu bằng $\mathtt{00}$, trong khi đầu vào $u_{D'-D}$ của phép kiểm tra bắt đầu bằng $\mathtt{01}$. Trong cả hai trường hợp, hai đầu vào khác nhau và có cùng giá trị.
2. Khi không có các byte này, lấy một nút ở mức 1 với các giá trị con $L$ và $R$, và xâu $d = L \,\|\, R$. Khi đó $H(d)$ là giá trị của nút này. Bằng chứng của nút này đến gốc có $D - 1$ giá trị, và phép kiểm tra với chỉ số của nút chấp nhận $d$. Mọi đầu vào của phép kiểm tra này đều là đầu vào của một nút trung thực, nên không xuất hiện hai đầu vào khác nhau có cùng giá trị, và không suy ra được va chạm nào.
3. Các byte này tách riêng hàm băm của các lá, $x \mapsto H(\mathtt{00} \,\|\, x)$, và hàm băm của các nút bên trong, $x \mapsto H(\mathtt{01} \,\|\, x)$. Như trong @pit:hmsg-domains, các đầu vào của hai hàm này không bao giờ gặp nhau.
:::

::: solution exr:hmsg-hash-then-prf
1. Giả sử $\mathcal{A}$ hỏi các thẻ của $m_1, \ldots, m_q$ và đưa ra $(m^*, t^*)$ với một thông điệp mới $m^*$. Gọi $C$ là biến cố $H^s(m^*) = H^s(m_i)$ với một $i$ nào đó. Bộ tìm va chạm nhận $s$, tự lấy $k$, chạy $\mathcal{A}$ và trả lời mỗi truy vấn bằng $F_k(H^s(m_i))$. Nếu $C$ xảy ra, bộ tìm va chạm đưa ra $m^*$ và $m_i$. Hai thông điệp này khác nhau, vì $m^*$ là mới. Vậy $\Pr[C]$ không vượt quá lợi thế của bộ tìm va chạm này. Kẻ giả mạo $\mathcal{B}$ chống lại mã xác thực $F_k$ trên các đầu vào $\ell$ bit tự lấy $s$ và chạy $\mathcal{A}$. Kẻ giả mạo trả lời truy vấn $m_i$ bằng cách hỏi máy tiên tri của chính mình thẻ của $y_i = H^s(m_i)$. Cuối cùng, kẻ giả mạo đưa ra $(H^s(m^*), t^*)$. Nếu $\mathcal{A}$ thắng và $C$ không xảy ra, thì $H^s(m^*)$ không nằm trong các $y_i$, và $t^* = F_k(H^s(m^*))$, nên $\mathcal{B}$ thắng.
2. Theo @thm:hmsg-prf-mac áp dụng cho $\mathcal{B}$, có một bộ phân biệt $\mathcal{D}$ với nhiều nhất là $q + 1$ truy vấn sao cho
$$ \Pr[\mathcal{A} \text{ wins}] \le \Pr[C] + \mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D}) + 2^{-\ell'} . $$
3. Hỏi thẻ $t$ của $m$, và đưa ra $(m', t)$. Cặp này hợp lệ, vì $H^s(m') = H^s(m)$. Khóa $s$ là công khai, nên kẻ tấn công có thể tìm va chạm trước mọi truy vấn. Trong HMAC, chuỗi bên trong bắt đầu từ giá trị bí mật $\kappa_2$, nên kẻ tấn công không thể tìm kiếm ngoại tuyến: kẻ tấn công chỉ biết về $F_{\kappa_2}$ thông qua các thẻ. Đây là lý do dạng yếu là đủ ở đó.
:::

::: solution exr:hmsg-joux
1. Đặt $z_0 = \mathrm{IV}$. Với $i = 1, \ldots, r$, tấn công ngày sinh trên $u \mapsto h(z_{i-1} \,\|\, u)$ cho hai khối $b_i \ne b'_i$ có cùng giá trị $z_i$. Mỗi cách chọn $b_i$ hoặc $b'_i$ ở mỗi vị trí cho một văn bản gồm $r$ khối có giá trị chuỗi sau $r$ bước là $z_r$. Cả $2^r$ văn bản đều có cùng độ dài, nên có cùng khối độ dài và cùng giá trị của $H$. Nếu $h$ hoạt động như một hàm ngẫu nhiên, việc này cần khoảng $r \cdot 1.25 \cdot 2^{n/2}$ lần tính giá trị.
2. Lấy $r$ lớn hơn $n'/2$ một chút, chẳng hạn $r = n'/2 + 1$, và dựng $2^r$ văn bản có cùng giá trị của $H$, với chi phí của phần 1. Tính $G$ trên tất cả các văn bản đó. Đây là $2 \cdot 2^{n'/2}$ giá trị $n'$ bit, nên theo @eq:hmsg-birthday, có hai giá trị trùng nhau với xác suất khoảng $1 - e^{-2} \approx 0.86$ nếu $G$ hoạt động như một hàm ngẫu nhiên. Một cặp như vậy có cùng giá trị của $H$ và của $G$, nên là một va chạm của $K$. Chi phí là khoảng $(n'/2) \cdot 2^{n/2} + 2^{n'/2}$ lần tính giá trị, sai khác những hệ số nhỏ. Với $n = n' = 256$, con số này là khoảng $2^{135}$, so với $2^{256}$ của tấn công ngày sinh trên 512 bit. Vậy $K$ chỉ mạnh hơn một chút so với hàm mạnh hơn trong hai hàm $H$ và $G$.
:::

::: solution exr:hmsg-cgh
1. Với một chương trình cố định $P$, các giá trị $P(1), \ldots, P(t)$ là các xâu cố định, và một chương trình không dừng kịp thời thì không qua được phép kiểm tra. Các giá trị $H(1), \ldots, H(t)$ độc lập và có phân phối đều trên $\ell$ bit, nên cả $t$ giá trị đều trùng khớp với xác suất $2^{-\ell t}$. Đặt $L = \lvert m \rvert$, khi đó $t = L + \lambda$. Có ít hơn $2^{L+1}$ chương trình có nhiều nhất là $L$ bit. Vậy xác suất để có một chương trình có nhiều nhất là $L$ bit qua được phép kiểm tra không vượt quá $2^{L + 1 - \ell(L + \lambda)} \le 2^{1 - \lambda - (\ell - 1)L}$. Với $\ell \ge 2$, tổng trên mọi $L \ge 0$ không vượt quá $2^{2 - \lambda}$. Biến cố này chỉ phụ thuộc vào $H$. Ngoài biến cố này, người ký mới hoạt động như người ký cũ, nên theo @lem:secd-difference, xác suất thành công của mỗi kẻ tấn công thay đổi nhiều nhất là $2^{2-\lambda}$.
2. Kẻ tấn công viết chương trình của $H^s$, có chứa $s$, và yêu cầu một chữ ký trên văn bản này. Phép kiểm tra thành công, nếu giới hạn số bước đủ cho thời gian chạy của $H^s$ trên $t$ đầu vào ngắn, và người ký đưa ra khóa bí mật của mình. Sau đó kẻ tấn công ký được mọi thông điệp.
3. Lược đồ mới được dựng ra để thất bại: không lược đồ nào đang được dùng lại chạy các thông điệp của mình như chương trình. Ví dụ này chỉ cho thấy rằng một chứng minh trong mô hình tiên tri ngẫu nhiên không phải là một chứng minh cho mọi hàm thay thế máy tiên tri.
:::
