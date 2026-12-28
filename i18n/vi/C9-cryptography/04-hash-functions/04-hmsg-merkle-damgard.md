---
title: "Cấu trúc Merkle-Damgård"
source: content/C9-cryptography/04-hash-functions/04-hmsg-merkle-damgard.md
source_hash: "6dc1af6a"
translator: agent
reviewed_by: ""
---

Một hàm nén băm các đầu vào có một độ dài cố định thành những đầu ra ngắn hơn. Năm 1989, Merkle và Damgård, mỗi người một cách độc lập, đã chỉ ra cách băm các văn bản có độ dài bất kỳ bằng một hàm như vậy mà vẫn giữ được tính kháng va chạm [@merkle1989; @damgard1989]. MD5, SHA-1 và SHA-256 đều được xây dựng theo cách này. Cấu trúc này dễ phát biểu và có chứng minh ngắn. Cấu trúc cũng có một điểm yếu mà mọi người dùng đều phải biết, đó là sự mở rộng độ dài.

Cho $(\mathrm{Gen}, h)$ là một hàm nén: với một khóa $s$, hàm $h^s$ ánh xạ $n + b$ bit thành $n$ bit. Ta đọc đầu vào của hàm như một giá trị chuỗi $n$ bit theo sau là một khối $b$ bit. Tính kháng va chạm của $h$ có nghĩa là @def:hmsg-collision-resistant với các đầu vào giới hạn ở $n + b$ bit.

::: definition def:hmsg-merkle-damgard (Cấu trúc Merkle-Damgård)
Cho $h^s : \{0,1\}^{n+b} \to \{0,1\}^n$ là một hàm nén với khóa $s$, và cho $\mathrm{IV}$ là một xâu cố định gồm $n$ bit. Với một đầu vào $x$ gồm $L < 2^b$ bit, hãy thêm vào sau $x$ số bit 0 ít nhất làm cho độ dài là một bội của $b$, và chia kết quả thành các khối $x_1, \ldots, x_B$ gồm $b$ bit. Gọi $x_{B+1}$ là số $L$ viết bằng $b$ bit. Đặt $z_0 = \mathrm{IV}$ và
$$ z_i = h^s(z_{i-1} \,\|\, x_i) \qquad \text{for } i = 1, \ldots, B+1 . $$ {#eq:hmsg-chain}
Đầu ra là $H^s(x) = z_{B+1}$. Hàm $H$ là **cấu trúc Merkle-Damgård** từ $h$, các giá trị $z_0, \ldots, z_{B+1}$ là các giá trị chuỗi của cấu trúc, và $x_{B+1}$ là khối độ dài.
:::

Khối độ dài đóng cùng vai trò như khối chứa độ dài trong các mã xác thực đa thức của Mục 4.2: khối này làm cho các đầu vào có độ dài khác nhau khác nhau tại một vị trí đã biết.

::: theorem thm:hmsg-merkle-damgard (Merkle và Damgård)
Nếu hàm nén $(\mathrm{Gen}, h)$ kháng va chạm thì cấu trúc Merkle-Damgård $(\mathrm{Gen}, H)$ kháng va chạm trên các đầu vào có ít hơn $2^b$ bit. Chính xác hơn, một va chạm của $H^s$ với $B + 1$ và $B' + 1$ bước chuỗi cho một va chạm của $h^s$ với không quá $B + B' + 2$ lần tính $h^s$.
:::

::: proof
Cho $\mathcal{A}$ là một kẻ tấn công hiệu quả đối với $H$. Kẻ tấn công $\mathcal{B}$ đối với $h$ nhận $s$, chạy $\mathcal{A}$ trên $s$, và nhận hai xâu $x$ và $x'$. Giả sử hai xâu này là một va chạm của $H^s$. Khi đó $\mathcal{B}$ tính hai chuỗi của @eq:hmsg-chain, với $L$, $B$, $x_i$ và $z_i$ cho $x$, và $L'$, $B'$, $x'_i$ và $z'_i$ cho $x'$. Ký hiệu $I_i = z_{i-1} \| x_i$ và $I'_i = z'_{i-1} \| x'_i$ là các đầu vào của các bước. Ta chỉ ra rằng có hai đầu vào trong số này là một va chạm của $h^s$.

Nếu $L \ne L'$ thì các khối độ dài $x_{B+1}$ và $x'_{B'+1}$ khác nhau, nên $I_{B+1} \ne I'_{B'+1}$. Nhưng $h^s(I_{B+1}) = H^s(x) = H^s(x') = h^s(I'_{B'+1})$, nên đây là một va chạm của $h^s$.

Nếu $L = L'$ thì $B = B'$ và các đầu vào sau khi thêm phần đệm có cùng độ dài. Vì $x \ne x'$, hai đầu vào này khác nhau ở một bit nào đó, nên $x_i \ne x'_i$ với một $i \le B$ nào đó, và khi đó $I_i \ne I'_i$. Gọi $j$ là chỉ số lớn nhất trong $1, \ldots, B + 1$ có $I_j \ne I'_j$. Nếu $j = B + 1$ thì $h^s(I_j) = H^s(x) = H^s(x') = h^s(I'_j)$. Nếu $j \le B$ thì $I_{j+1} = I'_{j+1}$. Khi đó $n$ bit đầu tiên của hai đầu vào này là $z_j$ và $z'_j$, nên $h^s(I_j) = z_j = z'_j = h^s(I'_j)$. Trong cả hai trường hợp, $I_j$ và $I'_j$ là một va chạm của $h^s$.

Vậy $\mathcal{B}$ thắng mỗi khi $\mathcal{A}$ thắng. Vì $\mathcal{A}$ hiệu quả, độ dài của $x$ và $x'$ là đa thức theo $\lambda$, nên $\mathcal{B}$ cũng hiệu quả: kẻ tấn công $\mathcal{B}$ thêm $B + B' + 2$ lần tính $h^s$ và một ít việc ghi chép. Nếu $\mathcal{A}$ thắng với một xác suất không phải là không đáng kể thì $\mathcal{B}$ cũng vậy, và $h$ sẽ không kháng va chạm.
:::

@fig:hmsg-merkle-damgard cho thấy trường hợp $j \le B$ của chứng minh với hai đầu vào ba khối. Phép tìm kiếm đi ngược từ cuối về bước cuối cùng có các đầu vào khác nhau, và tìm ra va chạm của $h^s$ ở đó.

::: figure fig:hmsg-merkle-damgard {fig=c9-hmsg-merkle-damgard width=0.95}
Các chuỗi của hai đầu vào $x$ và $x'$, mỗi đầu vào gồm ba khối và có cùng độ dài $L$. Các bước thứ ba nhận các đầu vào khác nhau nhưng cho cùng một giá trị chuỗi $z_3 = z'_3$, nên các bước cuối nhận cùng một đầu vào và $H(x) = H(x')$. Chứng minh của @thm:hmsg-merkle-damgard đi ngược từ cuối về bước cuối cùng có các đầu vào khác nhau, ở đây là bước thứ ba được tô màu, và tìm ra một va chạm của $h$ ở đó.
:::

Trường hợp $L \ne L'$ cần đến khối độ dài. Nếu không có khối này, giả sử có người biết một khối $u$ với $h^s(\mathrm{IV} \| u) = \mathrm{IV}$. Khi đó mọi đầu vào $x$ gồm những khối nguyên có cùng giá trị với $u \| x$, nhưng va chạm này của $H^s$ không nhất thiết đến từ một va chạm của $h^s$. @exr:hmsg-suffix-free chỉ ra rằng chứng minh đúng với mọi phần đệm trong đó không đầu vào nào sau khi thêm phần đệm là phần cuối của một đầu vào khác.

## SHA-256

SHA-256 của FIPS 180-4 là một hàm Merkle-Damgård với $n = 256$ và $b = 512$, và không có khóa [@fips180, Mục 5 và 6.2]. Phần đệm của SHA-256 đặt độ dài vào khối cuối cùng khi còn chỗ. Vào cuối một thông điệp gồm $L < 2^{64}$ bit, phần đệm thêm bit 1, rồi số bit 0 ít nhất $k \ge 0$ với $L + 1 + k \equiv 448 \pmod{512}$, rồi $L$ viết bằng 64 bit. Chứng minh của @thm:hmsg-merkle-damgard cũng đúng với phần đệm này. Nếu $L \ne L'$ thì 64 bit cuối của các khối cuối khác nhau. Nếu $L = L'$ thì hai thông điệp sau khi thêm phần đệm có cùng độ dài và khác nhau ở một khối nào đó.

::: example ex:hmsg-sha256-padding (Phần đệm của một văn bản ngắn)
Văn bản `abc` có các byte `61 62 63` ở hệ thập lục phân, nên $L = 24$. Phần đệm thêm byte `80`, chứa bit 1 và bảy bit 0, rồi 52 byte 0, rồi $24$ dưới dạng tám byte `00 00 00 00 00 00 00 18`. Kết quả là một khối 64 byte, nên SHA-256 gọi hàm nén một lần, từ $\mathrm{IV}$. Giá trị là 256 bit
$$ \mathtt{ba7816bf\ 8f01cfea\ 414140de\ 5dae2223\ b00361a3\ 96177a9c\ b410ff61\ f20015ad} . $$
Một văn bản 55 byte vẫn vừa trong một khối, nhưng một văn bản 56 byte cần hai khối, vì $56 + 1 + 8 > 64$.
:::

Hàm nén làm việc trên tám từ 32 bit. Trong @alg:hmsg-sha256, dấu $+$ là phép cộng modulo $2^{32}$, $\mathrm{ROTR}^r$ quay một từ sang phải $r$ vị trí, và $\mathrm{SHR}^r$ dịch từ sang phải $r$ vị trí, với các bit 0 đi vào. Ở đây chữ cái $h$ là một trong tám từ làm việc, không phải hàm nén.

::: algorithm alg:hmsg-sha256 (SHA-256)
1. đầu vào: một thông điệp gồm $L < 2^{64}$ bit; thêm phần đệm vào thông điệp như trên và chia thành các khối $M^{(1)}, \ldots, M^{(N)}$ gồm 512 bit; đặt giá trị chuỗi $(H_0, \ldots, H_7)$ bằng tám từ của $\mathrm{IV}$
2. với từng khối lần lượt: chia khối thành các từ $W_0, \ldots, W_{15}$, và đặt $W_t = \sigma_1(W_{t-2}) + W_{t-7} + \sigma_0(W_{t-15}) + W_{t-16}$ với $t = 16, \ldots, 63$
3. đặt $(a, b, c, d, e, f, g, h) = (H_0, \ldots, H_7)$
4. với $t = 0, \ldots, 63$: đặt $T_1 = h + \Sigma_1(e) + \mathrm{Ch}(e, f, g) + K_t + W_t$ và $T_2 = \Sigma_0(a) + \mathrm{Maj}(a, b, c)$, và thay $(a, b, c, d, e, f, g, h)$ bằng $(T_1 + T_2, a, b, c, d + T_1, e, f, g)$
5. cộng $a, b, \ldots, h$ vào $H_0, H_1, \ldots, H_7$ theo từng từ, và quay lại bước 2 với khối tiếp theo
6. trả về $H_0 \| H_1 \| \cdots \| H_7$
:::

Các hàm của các vòng tác động lên các từ theo từng bit [@fips180, Mục 4.1.2]:
$$ \begin{aligned} \mathrm{Ch}(e, f, g) &= (e \wedge f) \oplus (\neg e \wedge g), \\ \mathrm{Maj}(a, b, c) &= (a \wedge b) \oplus (a \wedge c) \oplus (b \wedge c), \\ \Sigma_0(a) &= \mathrm{ROTR}^{2}(a) \oplus \mathrm{ROTR}^{13}(a) \oplus \mathrm{ROTR}^{22}(a), \\ \Sigma_1(e) &= \mathrm{ROTR}^{6}(e) \oplus \mathrm{ROTR}^{11}(e) \oplus \mathrm{ROTR}^{25}(e), \\ \sigma_0(x) &= \mathrm{ROTR}^{7}(x) \oplus \mathrm{ROTR}^{18}(x) \oplus \mathrm{SHR}^{3}(x), \\ \sigma_1(x) &= \mathrm{ROTR}^{17}(x) \oplus \mathrm{ROTR}^{19}(x) \oplus \mathrm{SHR}^{10}(x) . \end{aligned} $$
Tại mỗi bit, $\mathrm{Ch}$ lấy bit của $f$ ở chỗ $e$ có bit 1 và bit của $g$ ở chỗ $e$ có bit 0, còn $\mathrm{Maj}$ lấy giá trị chiếm đa số trong ba bit. Các từ của $\mathrm{IV}$ là 32 bit đầu tiên của phần lẻ của căn bậc hai của tám số nguyên tố đầu tiên. Các hằng $K_0, \ldots, K_{63}$ được lấy theo cùng cách từ căn bậc ba của 64 số nguyên tố đầu tiên [@fips180, Mục 4.2.2 và 5.3.3]. Ai cũng có thể kiểm tra những hằng như vậy, nên những người thiết kế có rất ít tự do để chọn chúng.

Các bước 2 đến 5 là hàm nén. Các vòng của hàm nén hoạt động như một hệ mã khối có khóa lấy từ khối thông điệp và có bản rõ là giá trị chuỗi. Bước 5 cộng giá trị chuỗi cũ vào kết quả, để không ai có thể đảo ngược hàm nén bằng cách chạy ngược các vòng. Một hàm nén có dạng này, xây dựng từ một hệ mã khối, là cấu trúc Davies-Meyer [@katzlindell2020, Chương 7]. Hàm `Compress` của gói `examples/C9/hashing` thực hiện các bước 2 đến 5. Gói này cũng có phần đệm và toàn bộ hàm băm, và các phép thử của gói so sánh hàm băm với gói `crypto/sha256` của Go trên 1000 văn bản ngẫu nhiên.

```go file=examples/C9/hashing/sha256.go region=sha256
// Compress is the compression function of SHA-256: it mixes one block of 64
// bytes into the chain value h with 64 rounds, and adds the old value.
func Compress(h *[8]uint32, block []byte) {
    var w [64]uint32
    for t := 0; t < 16; t++ {
        w[t] = binary.BigEndian.Uint32(block[4*t:])
    }
    for t := 16; t < 64; t++ {
        s0 := bits.RotateLeft32(w[t-15], -7) ^ bits.RotateLeft32(w[t-15], -18) ^ w[t-15]>>3
        s1 := bits.RotateLeft32(w[t-2], -17) ^ bits.RotateLeft32(w[t-2], -19) ^ w[t-2]>>10
        w[t] = s1 + w[t-7] + s0 + w[t-16]
    }
    a, b, c, d, e, f, g, hh := h[0], h[1], h[2], h[3], h[4], h[5], h[6], h[7]
    for t := 0; t < 64; t++ {
        S1 := bits.RotateLeft32(e, -6) ^ bits.RotateLeft32(e, -11) ^ bits.RotateLeft32(e, -25)
        ch := e&f ^ ^e&g
        t1 := hh + S1 + ch + k[t] + w[t]
        S0 := bits.RotateLeft32(a, -2) ^ bits.RotateLeft32(a, -13) ^ bits.RotateLeft32(a, -22)
        maj := a&b ^ a&c ^ b&c
        t2 := S0 + maj
        a, b, c, d, e, f, g, hh = t1+t2, a, b, c, d+t1, e, f, g
    }
    h[0] += a
    h[1] += b
    h[2] += c
    h[3] += d
    h[4] += e
    h[5] += f
    h[6] += g
    h[7] += hh
}
```

## Mở rộng độ dài

Đầu ra của một hàm Merkle-Damgård là giá trị chuỗi cuối cùng của hàm, và chuỗi có thể tiếp tục từ đó. Vì vậy bất kỳ ai biết $H^s(x)$ và độ dài của $x$ đều có thể băm những đầu vào dài hơn bắt đầu bằng $x$ mà không cần biết $x$. Với một đầu vào $x$ gồm $L$ bit, ký hiệu $\mathrm{pad}(L)$ là các bit 0 và khối độ dài mà @def:hmsg-merkle-damgard thêm vào sau $x$. Khi đó $x \| \mathrm{pad}(L)$ là xâu gồm các khối $x_1, \ldots, x_{B+1}$.

::: proposition prop:hmsg-length-extension (Mở rộng độ dài)
Cho $H$ là cấu trúc Merkle-Damgård từ $h$. Có một thuật toán hiệu quả nhận $s$, giá trị $H^s(x)$, độ dài $L$ của $x$ và một xâu $y$, và cho ra $H^s(x \,\|\, \mathrm{pad}(L) \,\|\, y)$, miễn là đầu vào này có ít hơn $2^b$ bit. Thuật toán không dùng $x$.
:::

::: proof
Đặt $x' = x \| \mathrm{pad}(L) \| y$. Số khối $B$ của $x$ suy ra được từ $L$, và $x'$ có $L' = (B + 1)b + \lvert y \rvert$ bit. Vì $(B + 1)b$ là một bội của $b$, các $B + 1$ khối đầu tiên của $x'$ là $x_1, \ldots, x_{B+1}$. Các khối còn lại là các khối $y_1, \ldots, y_C$ của $y$ sau khi thêm các bit 0, rồi đến khối độ dài của $L'$. Các $B + 1$ bước đầu tiên của chuỗi của $x'$ là các bước của chuỗi của $x$, nên giá trị chuỗi sau các bước đó là $z_{B+1} = H^s(x)$. Thuật toán bắt đầu từ giá trị này và tính $C + 1$ bước còn lại của @eq:hmsg-chain, là những bước chỉ dùng $s$, $y$ và $L'$.
:::

Việc dùng mệnh đề này để chống lại các mã xác thực là **tấn công mở rộng độ dài**, và lỗi thường gặp sau đây cho thấy tấn công này.

::: pitfall pit:hmsg-secret-prefix (Một tiền tố bí mật không phải là một mã xác thực)
Đặt $\mathrm{Mac}_k(m) = H(k \| m)$ với một khóa $k$ gồm một khối và một hàm Merkle-Damgård $H$. Một kẻ tấn công hỏi thẻ $t$ của một thông điệp $m$ và chọn một xâu $y$ bất kỳ. Kẻ tấn công cho ra thông điệp $m' = m \| \mathrm{pad}(b + \lvert m \rvert) \| y$ cùng với thẻ mà @prop:hmsg-length-extension tính từ $t$. Vì $k \| m' = (k \| m) \| \mathrm{pad}(b + \lvert m \rvert) \| y$, đây là thẻ đúng của $m'$, và $m'$ không phải là $m$. Vậy mã xác thực này không phải là không thể giả mạo theo nghĩa tồn tại (@def:hmsg-unforgeable), dù $h$ mạnh đến đâu: một truy vấn là đủ, và sự giả mạo luôn thành công. SHA-256 và MD5 có điểm yếu này. Một đầu ra bị cắt ngắn, như trong hàm SHA-512/256 của FIPS 180-4, che giấu một phần của giá trị chuỗi cuối cùng, và khi đó một phép mở rộng phải đoán các bit còn thiếu.
:::

Thứ tự $H(m \| k)$ chặn được tấn công này, nhưng có một lỗi khác. Tấn công ngày sinh của Mục 4.3 trên ánh xạ $u \mapsto h(\mathrm{IV} \| u)$ tìm ra hai khối $m \ne m'$ có cùng giá trị chuỗi sau một bước, trong khoảng $2^{n/2}$ lần tính giá trị và không cần khóa. Khi đó phần còn lại của các chuỗi của $m \| k$ và $m' \| k$ là như nhau, nên $H(m \| k) = H(m' \| k)$ với mọi khóa $k$, và thẻ của $m$ cũng là một thẻ của $m'$. Vậy mã xác thực này có nhiều nhất là $n/2$ bit an toàn, và không có bit nào với MD5. HMAC trong Mục 4.5 băm hai lần với hai khóa dẫn xuất và tránh được cả hai lỗi. @exr:hmsg-length-extension thực hiện phép mở rộng cho chính SHA-256.

Tấn công dễ theo dõi trên một hàm băm đồ chơi, nơi mọi con số đều nhỏ.

::: example ex:hmsg-length-extension (Mở rộng độ dài của một hàm băm đồ chơi)
Hàm băm đồ chơi có các khối và giá trị chuỗi trong $\mathbb{Z}_{1019}$, hàm nén $h(z, x) = (z + x)^3 + z \bmod 1019$, giá trị bắt đầu $\mathrm{IV} = 1$, và khối độ dài là số khối. Hàm này được cố ý làm cho yếu. Phép lập phương là một song ánh của $\mathbb{Z}_{1019}$, vì $3$ nguyên tố cùng nhau với $1018$, nên với mọi $z$, $x$ và $z'$, phương trình $(z' + x')^3 = (z + x)^3 + z - z'$ có một nghiệm $x'$, và các va chạm của $h$ rất dễ tìm. Lấy mã xác thực $H(k \| m)$ với khóa $k = 345$ và thông điệp $m = (3, 141)$. Chuỗi của các khối $345, 3, 141$ và khối độ dài $3$ là
$$ z_1 = h(1, 345) = 406, \quad z_2 = h(406, 3) = 637, \quad z_3 = h(637, 141) = 100, \quad z_4 = h(100, 3) = 459 , $$
nên thẻ của $m$ là $459$. Kẻ tấn công thấy $m$ và $459$ nhưng không thấy $k$. Kẻ tấn công thêm khối $500$ vào sau. Thông điệp $m' = (3, 141, 3, 500)$, đặt sau khóa, cho năm khối $345, 3, 141, 3, 500$, nên chuỗi của $k \| m'$ đi qua $459$ sau bốn bước và kết thúc bằng khối độ dài $5$. Thẻ của thông điệp này là
$$ h(h(459, 500), 5) = h(487, 5) = 350 . $$
Một phép tính trực tiếp với khóa cho cùng giá trị $350$. @fig:hmsg-length-extension cho thấy hai chuỗi như một chuỗi.
:::

::: figure fig:hmsg-length-extension {fig=c9-hmsg-length-extension width=0.95}
Chuỗi của hàm băm đồ chơi cho mã xác thực $H(k \| m)$ của @ex:hmsg-length-extension. Người giữ khóa tính bốn bước đầu, từ giá trị bắt đầu 1 đến thẻ 459. Kẻ tấn công không biết $k$. Kẻ tấn công bắt đầu từ 459 và tính hai bước được tô màu, với khối 500 và khối độ dài 5, và được thẻ 350 của thông điệp $(3, 141, 3, 500)$.
:::

Chuỗi còn có những điểm yếu khác. Joux đã chỉ ra rằng $2^r$ đầu vào có chung một giá trị chỉ tốn $r$ tấn công ngày sinh trên $h$, khoảng $r \cdot 2^{n/2}$ lần tính giá trị, ít hơn rất nhiều so với một hàm ngẫu nhiên [@joux2004b]. @exr:hmsg-joux tính chi tiết điều này và rút ra một hệ quả: ghép đầu ra của hai hàm như vậy chỉ cho độ mạnh hơn một chút so với hàm mạnh hơn trong hai hàm.

::: check chk:hmsg-merkle-damgard
1. SHA-256 gọi hàm nén của nó bao nhiêu lần trên một văn bản 100 byte?
2. Trong chứng minh của @thm:hmsg-merkle-damgard, vì sao các giá trị chuỗi $z_j$ và $z'_j$ bằng nhau khi $I_{j+1} = I'_{j+1}$?
3. Trong @ex:hmsg-length-extension, hãy tính thẻ của thông điệp $(3, 141, 3, 500, 7)$ khi dữ liệu duy nhất là thẻ $459$.
:::
