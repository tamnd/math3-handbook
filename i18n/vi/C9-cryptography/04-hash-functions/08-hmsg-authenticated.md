---
title: "Mã hóa có xác thực"
source: content/C9-cryptography/04-hash-functions/08-hmsg-authenticated.md
source_hash: "246fb78d"
translator: agent
reviewed_by: ""
---

Mục 3.5 đã chỉ ra một bên nhận làm lộ một bit cho mỗi bản mã bị sửa, và tấn công dùng máy kiểm tra phần đệm đọc toàn bộ thông điệp từ các bit này (@alg:symc-padding-oracle). Cách chữa là từ chối mỗi bản mã bị sửa trước khi xem xét nội dung của bản mã đó. Một mã xác thực cho phép kiểm tra này. Mục này ghép một hệ mã với một mã xác thực, chứng minh rằng kết quả có độ an toàn trước tấn công chọn bản mã (@def:symc-cca), và mô tả hai lược đồ mà phần lớn các giao thức ngày nay dùng (@fig:hmsg-aead).

::: definition def:hmsg-authenticated (Mã hóa có xác thực)
Cho $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ là một hệ mã mà thuật toán $\mathrm{Dec}$ có thể trả về ký hiệu $\bot$. Trò chơi bản mã giả mạo diễn ra như sau.

1. Người thách đấu $\mathcal{C}$ lấy $k \leftarrow \mathrm{Gen}(1^\lambda)$.
2. Kẻ tấn công $\mathcal{A}$ nhận $1^\lambda$. Kẻ tấn công gửi các thông điệp $m$, lần lượt từng thông điệp một, và nhận $\mathrm{Enc}(k, m)$ cho mỗi thông điệp. Gọi $Q$ là tập các bản mã mà kẻ tấn công đã nhận.
3. Kẻ tấn công $\mathcal{A}$ trả về một xâu $c^*$. Kẻ tấn công thắng nếu $c^* \notin Q$ và $\mathrm{Dec}(k, c^*) \ne \bot$.

Hệ mã có bản mã không thể giả mạo nếu mọi $\mathcal{A}$ hiệu quả đều thắng với xác suất không đáng kể. Một hệ mã có độ an toàn trước tấn công chọn bản rõ (@def:symc-cpa) và có bản mã không thể giả mạo cho **mã hóa có xác thực**.
:::

Tính chất thứ hai nói rằng bên nhận nhận được $\bot$ cho mỗi bản mã mà bên gửi đã không tạo ra. Tính chất thứ nhất nói rằng các bản mã của bên gửi che giấu các thông điệp.

## Mã hóa trước, xác thực sau

Có ba cách ghép một hệ mã với một mã xác thực. Gọi $k_E$ là một khóa của hệ mã và $k_M$ là một khóa của mã xác thực, hai khóa được lấy độc lập với nhau. Trong encrypt-then-MAC, bên gửi tính
$$ c \leftarrow \mathrm{Enc}(k_E, m), \qquad t = \mathrm{Mac}_{k_M}(c) , $$ {#eq:hmsg-etm-scheme}
và gửi $(c, t)$. Bên nhận trả về $\bot$ nếu $\mathrm{Vrfy}_{k_M}(c, t) = 0$, và trả về $\mathrm{Dec}(k_E, c)$ trong trường hợp ngược lại. Vậy thẻ bảo vệ bản mã, và bên nhận chỉ giải mã sau khi kiểm tra. Trong encrypt-and-MAC, bên gửi gửi $\mathrm{Enc}(k_E, m)$ và $\mathrm{Mac}_{k_M}(m)$. Trong MAC-then-encrypt, bên gửi gửi $\mathrm{Enc}(k_E, m \,\|\, \mathrm{Mac}_{k_M}(m))$. Chỉ thứ tự đầu tiên là an toàn với mọi hệ mã có độ an toàn trước tấn công chọn bản rõ và mọi mã xác thực không thể giả mạo theo nghĩa mạnh.

::: theorem thm:hmsg-encrypt-then-mac (Encrypt-then-MAC)
Cho một hệ mã có độ an toàn trước tấn công chọn bản rõ, với $\mathrm{Dec}(k_E, \mathrm{Enc}(k_E, m)) = m$ cho mọi khóa và mọi thông điệp. Cho một mã xác thực không thể giả mạo theo nghĩa mạnh, có các thông điệp là các bản mã. Khi đó encrypt-then-MAC với các khóa độc lập cho mã hóa có xác thực và có độ an toàn trước tấn công chọn bản mã.

Chi tiết hơn, cho $\mathcal{A}$ là một kẻ tấn công trong trò chơi với bản mã được chọn, hỏi $q_d$ truy vấn giải mã. Khi đó có một kẻ tấn công $\mathcal{B}$ chống lại hệ mã trong trò chơi với bản rõ được chọn và một kẻ giả mạo $\mathcal{F}$ trong trò chơi mạnh của @def:hmsg-unforgeable, mỗi kẻ chạy trong thời gian xấp xỉ thời gian của $\mathcal{A}$, sao cho
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{B}) + q_d \Pr[\mathcal{F} \text{ wins}] . $$ {#eq:hmsg-etm-bound}
Với mỗi kẻ tấn công $\mathcal{A}'$ trong trò chơi bản mã giả mạo, có một kẻ giả mạo $\mathcal{F}'$ trong trò chơi mạnh với $\Pr[\mathcal{A}' \text{ thắng}] \le \Pr[\mathcal{F}' \text{ thắng}]$.
:::

::: proof
Trước hết là các bản mã giả mạo. Kẻ giả mạo $\mathcal{F}'$ tự lấy $k_E$ và chạy $\mathcal{A}'$. Với một truy vấn $m$, kẻ giả mạo tính $c \leftarrow \mathrm{Enc}(k_E, m)$, hỏi máy tiên tri của chính mình để nhận $t = \mathrm{Mac}_{k_M}(c)$, và trả lời $(c, t)$. Vậy các cặp mà $\mathcal{F}'$ đã hỏi và đã nhận đúng là các bản mã mà $\mathcal{A}'$ đã nhận. Khi $\mathcal{A}'$ trả về $(c^*, t^*)$, thì $\mathcal{F}'$ trả về chính cặp đó. Nếu $\mathcal{A}'$ thắng, thì $(c^*, t^*)$ không phải là một trong các cặp này và $\mathrm{Vrfy}_{k_M}(c^*, t^*) = 1$, nên $\mathcal{F}'$ thắng trò chơi mạnh.

Bây giờ đến trò chơi với bản mã được chọn. Gọi trò chơi 0 là trò chơi này cho encrypt-then-MAC. Một truy vấn giải mã $(c, t)$ được gọi là mới nếu $\mathcal{A}$ chưa nhận $(c, t)$ làm câu trả lời cho một truy vấn mã hóa trước đó. Trò chơi 1 chỉ khác ở một quy tắc. Một truy vấn không mới được trả lời bằng thông điệp của truy vấn mã hóa trước đó, và mỗi truy vấn mới được trả lời bằng $\bot$. Gọi $F$ là biến cố $\mathcal{A}$ gửi một truy vấn mới $(c, t)$ với $\mathrm{Vrfy}_{k_M}(c, t) = 1$.

Hai trò chơi cho cùng các câu trả lời chừng nào $F$ chưa xảy ra. Một truy vấn không mới được giải mã đúng trong trò chơi 0, nhờ điều kiện đối với $\mathrm{Dec}$. Một truy vấn mới với thẻ không hợp lệ nhận $\bot$ trong cả hai trò chơi. Vậy hai trò chơi chạy như nhau cho đến khi $F$ xảy ra, và $F$ có cùng xác suất trong cả hai trò chơi. Theo @lem:secd-difference,
$$ \bigl\lvert \Pr\nolimits_0[b' = b] - \Pr\nolimits_1[b' = b] \bigr\rvert \le \Pr\nolimits_1[F] . $$

Để tìm một cận trên cho $\Pr_1[F]$, kẻ giả mạo $\mathcal{F}$ tự lấy $k_E$ và $b$, lấy $i$ theo phân phối đều từ $\{1, \ldots, q_d\}$, và chạy $\mathcal{A}$. Kẻ giả mạo trả lời các truy vấn mã hóa và tạo bản mã thách đấu như $\mathcal{F}'$ làm, và trả lời các truy vấn giải mã theo các quy tắc của trò chơi 1, là những quy tắc không cần khóa nào của mã xác thực. Tại truy vấn giải mã thứ $i$, gọi là $(c, t)$, kẻ giả mạo dừng lại và trả về cặp này. Những gì $\mathcal{A}$ thấy đúng là trò chơi 1. Nếu $F$ xảy ra, gọi $j$ là truy vấn giải mã đầu tiên vừa mới vừa hợp lệ. Với xác suất $1/q_d$ ta có $i = j$. Khi đó $(c, t)$ không nằm trong các cặp mà $\mathcal{F}$ đã hỏi và đã nhận, và $\mathcal{F}$ thắng trò chơi mạnh. Vậy $\Pr_1[F] \le q_d \Pr[\mathcal{F} \text{ thắng}]$.

Trong trò chơi 1, các câu trả lời cho truy vấn giải mã hoàn toàn không cần khóa. Vậy kẻ tấn công $\mathcal{B}$ tự lấy $k_M$ và chạy $\mathcal{A}$. Với một truy vấn mã hóa $m$, kẻ tấn công $\mathcal{B}$ hỏi máy tiên tri của chính mình để nhận $c = \mathrm{Enc}(k_E, m)$ và trả lời $(c, \mathrm{Mac}_{k_M}(c))$. Kẻ tấn công $\mathcal{B}$ gửi cặp thông điệp thách đấu cho người thách đấu của chính mình, và thêm một thẻ vào câu trả lời theo cùng cách đó. Kẻ tấn công $\mathcal{B}$ trả lời các truy vấn giải mã theo các quy tắc của trò chơi 1, và cuối cùng trả về bit $b'$ của $\mathcal{A}$. Đây đúng là trò chơi 1, nên $\Pr_1[b' = b] = \Pr[\mathcal{B} \text{ thắng}]$. Gộp lại,
$$ \Bigl\lvert \Pr\nolimits_0[b' = b] - \tfrac12 \Bigr\rvert \le \Bigl\lvert \Pr\nolimits_1[b' = b] - \tfrac12 \Bigr\rvert + \Pr\nolimits_1[F] \le \mathrm{Adv}(\mathcal{B}) + q_d \Pr[\mathcal{F} \text{ wins}] . $$
Độ an toàn trước tấn công chọn bản mã bao hàm độ an toàn trước tấn công chọn bản rõ, vì kẻ tấn công có thể không gửi truy vấn giải mã nào. Vậy lược đồ này cho mã hóa có xác thực.
:::

Chứng minh dùng mỗi giả thiết một lần. Dạng mạnh là cần thiết: nếu $(c, t')$ với $t' \ne t$ là hợp lệ đối với bản mã thách đấu $(c, t)$, thì $\mathcal{A}$ có thể yêu cầu giải mã $(c, t')$ và đọc được $m_b$. Các khóa phải độc lập, vì $\mathcal{B}$ tự lấy $k_M$ và $\mathcal{F}$ tự lấy $k_E$. Boneh và Shoup đưa ra ví dụ về một hệ mã tốt và một mã xác thực tốt mà khi dùng chung một khóa thì ghép lại không an toàn [@bonehshoup2023, Bài tập 9.8]. Hai tác giả chứng minh cùng định lý này theo hai bước, với mã hóa có xác thực ở bước giữa [@bonehshoup2023, Định lý 9.1 và 9.2].

Hai thứ tự còn lại không an toàn trong trường hợp tổng quát. Nếu mã xác thực là tất định, thì thẻ $\mathrm{Mac}_{k_M}(m)$ của encrypt-and-MAC cho biết hai thông điệp có bằng nhau hay không, và hệ mã mất độ an toàn trước tấn công chọn bản rõ (@exr:hmsg-encrypt-and-mac). Trong MAC-then-encrypt, bên nhận phải giải mã trước khi có thể kiểm tra, và với chế độ CBC cùng phần đệm, một máy kiểm tra phần đệm lại đọc được các thông điệp (@exr:hmsg-mac-then-encrypt). Khi hệ mã là chế độ bộ đếm, MAC-then-encrypt là an toàn [@bonehshoup2023, Mục 9.4], nhưng điều này cần một chứng minh riêng cho từng hệ mã.

## Số dùng một lần và phần đầu

Các lược đồ đang được dùng thêm vào hai điều. Thứ nhất, thuật toán $\mathrm{Enc}$ nhận một số dùng một lần $N$ từ bên gửi, là một giá trị không bao giờ được dùng hai lần dưới cùng một khóa, thay cho các lựa chọn ngẫu nhiên của chính thuật toán. Một bộ đếm các bản ghi là một số dùng một lần tốt [@rfc8439, Mục 2.6], và bên nhận biết giá trị tiếp theo. Thứ hai, nhiều giao thức gửi một phần đầu $A$ ở dạng rõ, chẳng hạn một địa chỉ hay một số hiệu bản ghi, và phần đầu này cũng không được phép bị thay đổi. Vậy các thuật toán trở thành $\mathrm{Enc}(k, N, A, m)$ và $\mathrm{Dec}(k, N, A, c)$, và $c$ chứa thẻ. Các trò chơi thay đổi theo cùng cách: kẻ tấn công chọn $N$ và $A$ trong các truy vấn, và không được lặp lại một số dùng một lần trong các truy vấn mã hóa. Một lần giả mạo là một bộ ba hợp lệ $(N, A, c)$ mà kẻ tấn công chưa nhận làm câu trả lời [@bonehshoup2023, Mục 9.5].

Encrypt-then-MAC cho một lược đồ như vậy. Mã hóa $m$ trong chế độ bộ đếm với số dùng một lần $N$, và tính thẻ trên $N$, $A$ và $c$. Đầu vào của mã xác thực phải cho thấy $A$ kết thúc ở đâu và $c$ bắt đầu ở đâu. Nếu không, kẻ tấn công dời ranh giới đi và thẻ vẫn hợp lệ. Cả hai lược đồ dưới đây đặt độ dài của $A$ và của $c$ vào một khối cuối, như khối độ dài của Mục 4.2. Trong TLS 1.3, số dùng một lần của mỗi bản ghi được tạo từ một số thứ tự 64 bit [@bonehshoup2023, Mục 9.8]. Số thứ tự này không được gửi đi, vì bên nhận tự đếm các bản ghi. Một bản ghi đến lần thứ hai được kiểm tra với số dùng một lần tiếp theo, và thẻ của bản ghi đó sai. Đây là cách chữa cho @pit:hmsg-replay.

## GCM

Chế độ bộ đếm Galois của NIST, hay GCM, là encrypt-then-MAC với chế độ bộ đếm làm hệ mã và một mã xác thực đa thức làm mã xác thực [@bonehshoup2023, Mục 9.7]. Cả hai dùng chung một mã khối $E_K$ với các khối 128 bit. Trường của GCM là $\mathbb{F}_{2^{128}}$, với các khối 128 bit là các phần tử và phép xor là phép cộng. Tích của hai khối được định nghĩa bởi đa thức $u^{128} + u^7 + u^2 + u + 1$, và bit $i$ của một khối là hệ số của $u^i$, với bit 0 ở bên trái [@dworkin2007, Mục 6.3].

::: algorithm alg:hmsg-gcm (GCM với số dùng một lần 96 bit)
Đầu vào: một khóa $K$ của mã khối, một số dùng một lần $N$ gồm 96 bit, một phần đầu $A$ và một thông điệp $m$. Đầu ra: bản mã $c$ và thẻ $T$.

1. Tính điểm $H = E_K(0^{128})$.
2. Đặt $J_0 = N \,\|\, 0^{31} \,\|\, 1$.
3. Mã hóa $m$ trong chế độ bộ đếm, với các khối bộ đếm $J_0 + 1, J_0 + 2, \ldots$, trong đó phép $+$ cộng modulo $2^{32}$ vào 32 bit cuối. Khối cuối của dãy đệm được cắt cho bằng độ dài khối cuối của $m$. Gọi kết quả là $c$.
4. Thêm các bit 0 vào $A$ và vào $c$ cho đến khi được các khối đầy đủ. Đặt $X = X_1 \,\|\, \cdots \,\|\, X_r$ gồm $A$ sau khi thêm, rồi $c$ sau khi thêm, rồi một khối chứa độ dài của $A$ và của $c$ tính bằng bit, mỗi độ dài được viết bằng 64 bit.
5. Tính $S = X_1 H^r + X_2 H^{r-1} + \cdots + X_r H$ trong $\mathbb{F}_{2^{128}}$ theo quy tắc Horner: $Y_0 = 0^{128}$ và $Y_i = (Y_{i-1} \oplus X_i) \cdot H$, nên $S = Y_r$.
6. Trả về $c$ và $T = E_K(J_0) \oplus S$.

Thuật toán $\mathrm{Dec}$ tính lại $T$ từ $N$, $A$ và $c$. Thuật toán trả về $\bot$ nếu kết quả khác thẻ đã nhận. Nếu không, thuật toán giải mã $c$ trong chế độ bộ đếm.
:::

Thuật toán này là Thuật toán 4 của tiêu chuẩn, cho số dùng một lần 96 bit [@dworkin2007, Mục 6.4, 6.5 và 7.1]. Tiêu chuẩn cũng cho phép các thẻ được cắt còn 120, 112, 104 hoặc 96 bit, và các thẻ ngắn hơn nữa cho một số ứng dụng [@dworkin2007, Mục 5.2.1.2]. Chương trình dưới đây làm theo thuật toán, và các phép thử của chương trình so sánh chương trình với GCM của thư viện Go trên 1000 đầu vào ngẫu nhiên. Các phép thử cũng kiểm tra rằng khi một bit của phần đầu, của bản mã hoặc của thẻ bị đổi, thì kết quả bị từ chối.

```go file=examples/C9/hashing/gcm.go region=gcm
// ghash evaluates the polynomial code at the point h: with the blocks
// X_1, ..., X_m of the input it returns X_1 h^m + ... + X_m h.
func ghash(h [16]byte, in []byte) [16]byte {
    var y, x [16]byte
    for i := 0; i < len(in); i += 16 {
        copy(x[:], in[i:i+16])
        for j := range y {
            y[j] ^= x[j]
        }
        y = gfMul(y, h)
    }
    return y
}

// GCMSeal encrypts m with AES in counter mode and computes the tag over the
// header and the ciphertext. The nonce has 12 bytes.
func GCMSeal(key, nonce, header, m []byte) (c []byte, tag [16]byte) {
    block, err := aes.NewCipher(key)
    if err != nil {
        panic(err)
    }
    var h, j0, pad [16]byte
    block.Encrypt(h[:], h[:]) // H = E_K(0^128), the point
    copy(j0[:], nonce)
    j0[15] = 1 // J_0 = N || 0^31 || 1
    c = make([]byte, len(m))
    ctr := j0
    for i := 0; i < len(m); i += 16 {
        inc32(&ctr)
        block.Encrypt(pad[:], ctr[:])
        for j := i; j < len(m) && j < i+16; j++ {
            c[j] = m[j] ^ pad[j-i]
        }
    }
    s := ghash(h, gcmInput(header, c))
    block.Encrypt(pad[:], j0[:]) // E_K(J_0), the pad of the tag
    for j := range tag {
        tag[j] = s[j] ^ pad[j]
    }
    return c, tag
}
```

Bước 5 tính giá trị tại điểm $H$ của một đa thức của thông điệp giống như đa thức của Mục 4.2, với khối chứa các độ dài thay cho khối độ dài, và bước 6 cộng thêm phần tử đệm $E_K(J_0)$. Đây là mã xác thực của Wegman và Carter với một số dùng một lần: điểm giữ nguyên cho mọi thông điệp dưới cùng một khóa, và phần tử đệm là mới cho mỗi số dùng một lần. Các khối bộ đếm của bước 3 bắt đầu từ $J_0 + 1$. Vậy với các độ dài thông điệp mà tiêu chuẩn cho phép, các khối dùng để mã hóa thông điệp khác $J_0$ và khác $0^{128}$, là các đầu vào cho ra phần tử đệm và điểm [@bonehshoup2023, Mục 9.7].

::: example ex:hmsg-gcm-zero (GCM với khóa bằng không)
Lấy AES-128 với khóa $K = 0^{128}$, số dùng một lần $N = 0^{96}$ và không có phần đầu. Chương trình cho $H = E_K(0^{128}) = \texttt{66e94bd4ef8a2c3b884cfa59ca342b2e}$ và $E_K(J_0) = \texttt{58e2fccefa7e3061367f1d57a4e7455a}$.

Với thông điệp rỗng, $X$ là một khối gồm toàn số 0, vì cả hai độ dài đều bằng 0. Vậy $S = 0$, và thẻ chính là $E_K(J_0)$: phần tử đệm lộ ra ở dạng rõ. Điều này không gây hại, vì phần tử đệm chỉ phục vụ một số dùng một lần.

Với thông điệp gồm một khối toàn số 0, ta có $c = E_K(J_0 + 1) = \texttt{0388dace60b6a392f328c2b971b2fe78}$. Khi đó $X_1 = c$ và $X_2$ là khối độ dài $0^{64} \,\|\, [128]_{64}$, nên $S = c H^2 + X_2 H = \texttt{f38cbb1ad69223dcc3457ae5b6b0f885}$. Thẻ là $T = E_K(J_0) \oplus S = \texttt{ab6e47d42cec13bdf53a67b21257bddf}$. Nếu đổi một bit của $c$, thì $S$ thay đổi một lượng bằng bit này nhân với $H^2$, và lượng này khác $0$. Bên nhận tính ra một $T$ khác và trả về $\bot$.
:::

Một số dùng một lần không bao giờ được lặp lại. Hai thông điệp có cùng số dùng một lần dùng chung dãy đệm của chế độ bộ đếm, nên xor của hai bản mã là xor của hai thông điệp. Hai thông điệp cũng dùng chung phần tử đệm $E_K(J_0)$ của thẻ. Khi đó tổng của hai thẻ là giá trị tại $H$ của một đa thức đã biết, nên $H$ là một nghiệm của hiệu giữa đa thức đó và tổng của hai thẻ, như trong @prop:hmsg-nonce-reuse. Khi có $H$, kẻ tấn công tìm ra phần tử đệm của mọi số dùng một lần mà kẻ tấn công đã thấy một bản mã hợp lệ đi kèm, và giả mạo thẻ cho các số dùng một lần này [@bonehshoup2023, Mục 9.7]. Vì vậy tiêu chuẩn đòi hỏi rằng xác suất của một số dùng một lần bị lặp lại dưới cùng một khóa không vượt quá $2^{-32}$ [@dworkin2007, Mục 8].

## ChaCha20-Poly1305

Lược đồ thứ hai dùng mã dòng ChaCha20 của @alg:symc-chacha20, với khóa 256 bit và số dùng một lần 96 bit. Mã xác thực Poly1305 của lược đồ là một mã xác thực đa thức modulo số nguyên tố $p = 2^{130} - 5$ [@rfc8439, Mục 2.5]. Với mỗi thông điệp, lược đồ làm ba việc [@rfc8439, Mục 2.6 và 2.8].

- Khối ChaCha20 với bộ đếm 0 cho một khóa 32 byte của mã xác thực. Mười sáu byte đầu tiên của khóa này là điểm $r$, sau khi 22 bit cố định của $r$ được đặt bằng 0. Mười sáu byte còn lại là phần tử đệm $s$.
- Các khối với các bộ đếm $1, 2, \ldots$ mã hóa thông điệp thành $c$.
- Đầu vào của mã xác thực là $A$, được thêm các byte 0 cho đến khi độ dài là một bội của 16 byte, rồi đến $c$, được thêm theo cùng cách. Sau đó là độ dài của $A$ và của $c$ tính bằng byte, mỗi độ dài được viết trong 8 byte.

Poly1305 cắt đầu vào thành các khối 16 byte, khối cuối có thể ngắn hơn. Mã xác thực đọc mỗi khối như một số với byte có nghĩa thấp nhất đứng trước, và thêm một bit ngay phía trên byte cao nhất. Việc này cho các số $n_1, \ldots, n_q$. Thẻ là
$$ T = \Bigl( \bigl( n_1 r^q + n_2 r^{q-1} + \cdots + n_q r \bigr) \bmod p \; + \; s \Bigr) \bmod 2^{128} , $$ {#eq:hmsg-poly1305}
được viết bằng 16 byte. Bit được thêm đóng vai trò của khối độ dài của Mục 4.2: một khối kết thúc bằng các byte 0 và một khối ngắn hơn cho các số khác nhau. Ở đây điểm $r$ và phần tử đệm $s$ đều là mới cho mỗi số dùng một lần. Vậy mỗi khóa của mã xác thực chỉ phục vụ một thông điệp, và chứng minh của @thm:hmsg-carter-wegman áp dụng được với hai thay đổi. Thứ nhất, 22 bit cố định chỉ để lại $2^{106}$ giá trị cho $r$. Thứ hai, tổng cuối cùng được lấy modulo $2^{128}$, nên một hiệu cho trước của hai thẻ đến từ nhiều nhất là 8 hiệu modulo $p$. Với các đầu vào có nhiều nhất là $l$ khối, một lần giả mạo thành công với xác suất không vượt quá $8l / 2^{106}$. GCM giữ nguyên điểm của mình trong suốt thời gian dùng khóa, còn ChaCha20-Poly1305 thì không.

::: check chk:hmsg-authenticated
1. Một kẻ tấn công đổi một bit của số tiền trong một lệnh chuyển tiền gửi đến ngân hàng bằng encrypt-then-MAC. Bên nhận trả về gì, và kẻ tấn công biết được gì từ đó?
2. Trong chứng minh của @thm:hmsg-encrypt-then-mac, vì sao kẻ tấn công $\mathcal{B}$ có thể trả lời các truy vấn giải mã của $\mathcal{A}$ mà không cần khóa $k_E$?
3. Một bên gửi dùng AES-GCM và gửi hai thông điệp, mỗi thông điệp gồm một khối, với cùng một số dùng một lần. Kẻ tấn công biết được hai điều nào từ hai bản mã và hai thẻ?
:::
