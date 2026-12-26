---
title: "Các chế độ hoạt động"
source: content/C9-cryptography/03-symmetric-encryption/04-symc-modes.md
source_hash: "96f50549"
translator: agent
reviewed_by: ""
---

AES mã hóa 16 byte. Một bức ảnh có hàng triệu byte. Ý tưởng đầu tiên là cắt thông điệp thành các khối $m_1, \ldots, m_\ell$ gồm $n$ bit và gửi $E_k(m_1), \ldots, E_k(m_\ell)$. Cách này có tên là electronic codebook, hay ECB. Cách này không thực hiện lựa chọn ngẫu nhiên nào, nên theo @prop:symc-deterministic, ECB không có độ an toàn CPA. Thiệt hại rất dễ thấy.

::: example ex:symc-ecb (Một bức vẽ, từng khối một)
Bức vẽ trong @fig:symc-modes có 72 nhân 48 điểm ảnh, và mỗi điểm ảnh có 2 byte. Một khối 16 byte phủ 4 nhân 2 điểm ảnh, nên có 432 khối. Chỉ 26 khối trong số đó khác nhau, vì phần lớn các khối toàn màu trắng hoặc toàn màu tối. AES biến các khối bằng nhau thành các khối bằng nhau. Vậy bản mã cũng có 26 khối khác nhau, và ngôi nhà và cái cây vẫn còn đó. Trong chế độ bộ đếm, mà ta định nghĩa ở dưới, cả 432 khối của bản mã đều khác nhau.
:::

::: figure fig:symc-modes {fig=c9-symc-modes width=1.0}
Một bức vẽ và hai bản mã dưới cùng một khóa của AES-128. Một điểm ảnh của bản mã có màu tối nếu bit đầu tiên trong 16 bit của nó bằng 1.
:::

Khiếm khuyết không nằm ở AES. Một hoán vị ngẫu nhiên hoàn hảo cũng sẽ làm như vậy. Ta cần một quy tắc biến một mã khối thành một hệ mã cho các thông điệp dài, gọi là một chế độ hoạt động. Quy tắc này phải đưa vào các lựa chọn ngẫu nhiên, và phải bảo đảm rằng $E_k$ gặp một đầu vào mới ở mỗi khối.

::: definition def:symc-cbc (Chế độ xích các khối mã)
Cho $E$ là một mã khối với độ dài khối $n$. Trong **chế độ xích các khối mã**, hay chế độ CBC, một thông điệp gồm $\ell$ khối $m_1, \ldots, m_\ell$ được mã hóa với một khối phân phối đều mới $c_0 \leftarrow \{0, 1\}^n$ và
$$ c_i = E_k(m_i \oplus c_{i-1}) \qquad (i = 1, \ldots, \ell) . $$ {#eq:symc-cbc}
Bản mã là $c_0 \,\|\, c_1 \,\|\, \cdots \,\|\, c_\ell$, và $m_i = E_k^{-1}(c_i) \oplus c_{i-1}$.
:::

Khối $c_0$ được gọi là giá trị khởi đầu. Mỗi khối của bản mã đóng vai mặt nạ ngẫu nhiên cho khối tiếp theo của thông điệp. Chế độ bộ đếm có một ý tưởng khác. Chế độ này hoàn toàn không đưa thông điệp qua $E_k$, mà dùng $E_k$ để tạo một dãy đệm (@fig:symc-cbc-ctr).

::: definition def:symc-ctr (Chế độ bộ đếm)
Cho $E$ là một mã khối với độ dài khối $n$, và cho $n = \nu + t$. Trong **chế độ bộ đếm**, hay chế độ CTR, một thông điệp gồm $\ell \le 2^t$ khối được mã hóa với một số dùng một lần mới $N \leftarrow \{0, 1\}^\nu$ và
$$ c_i = E_k(N \,\|\, \langle i - 1 \rangle) \oplus m_i \qquad (i = 1, \ldots, \ell) , $$ {#eq:symc-ctr}
trong đó $\langle j \rangle$ là số $j$ viết bằng $t$ bit. Bản mã là $N \,\|\, c_1 \,\|\, \cdots \,\|\, c_\ell$. Khối cuối của một thông điệp có thể ngắn hơn $n$ bit. Khi đó chỉ phần đầu của dãy đệm cuối được dùng.
:::

::: figure fig:symc-cbc-ctr {fig=c9-symc-cbc-ctr width=1.0}
Hai chế độ cho một thông điệp gồm ba khối. Trong (a), mỗi khối chờ khối đứng trước nó. Trong (b), các cột không phụ thuộc vào nhau.
:::

Các kích thước thông dụng cho chế độ bộ đếm với AES là $\nu = 96$ và $t = 32$, nên một thông điệp có thể có tối đa $2^{32}$ khối, tức là 64 GiB. Chương trình có cùng các kích thước này. Chương trình cho cùng kết quả với thư viện Go trên các thông điệp ngẫu nhiên từ 0 đến 200 byte. Một khối cuối không đầy đủ không cần thêm dòng lệnh nào, vì hàm `Xor` dừng lại ở cuối xâu ngắn hơn.

```go file=examples/C9/symmetric/modes.go region=modes
// CBC encrypts msg, whose length is a multiple of 16, by cipher block
// chaining. The block c0 must be random.
func CBC(key, c0 [16]byte, msg []byte) []byte {
    out, last := c0[:], c0
    for ; len(msg) > 0; msg = msg[16:] {
        last = Encrypt(key, [16]byte(Xor(last[:], msg[:16])))
        out = append(out, last[:]...)
    }
    return out
}

// CTR encrypts or decrypts msg in counter mode. The nonce must be new.
func CTR(key [16]byte, nonce [12]byte, msg []byte) []byte {
    var out []byte
    for i := 0; i < len(msg); i += 16 {
        x := binary.BigEndian.AppendUint32(nonce[:], uint32(i/16))
        pad := Encrypt(key, [16]byte(x))
        out = append(out, Xor(pad[:], msg[i:])...)
    }
    return out
}
```

## Điều mà các chế độ bảo đảm

Cả hai chế độ đều an toàn nếu mã khối là một hoán vị giả ngẫu nhiên. Cái giá phụ thuộc vào tổng lượng văn bản. Trong hai định lý tiếp theo, kẻ tấn công chơi trò chơi với nhiều nhất là $q$ cặp, và các thông điệp $m_b^1, \ldots, m_b^q$ có tổng cộng nhiều nhất là $\sigma$ khối.

::: theorem thm:symc-ctr (Độ an toàn của chế độ bộ đếm)
Cho $E$ là một hoán vị giả ngẫu nhiên, và cho $\nu(\lambda) \ge \lambda$. Khi đó chế độ bộ đếm với $E$ có độ an toàn CPA.

Ở dạng chính xác: với mỗi kẻ tấn công $\mathcal{A}$, có một bộ phân biệt $\mathcal{D}$ đối với $E$ chạy $\mathcal{A}$ một lần, hỏi nhiều nhất là $\sigma$ truy vấn, và thỏa mãn
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{D}) + \frac{\sigma(\sigma - 1)}{2^{n+1}} + \frac{q(q-1)}{2^{\nu+1}} . $$ {#eq:symc-ctr-bound}
:::

::: proof
Gọi $W$ là biến cố $\mathcal{A}$ thắng. Trò chơi 0 là trò chơi với $q$ cặp. Trong trò chơi 1, một hoán vị phân phối đều $P$ của $\{0, 1\}^n$ thế chỗ của $E_k$. Bộ phân biệt $\mathcal{D}$ đóng vai người thách đấu và hỏi máy tiên tri của chính mình để lấy các dãy đệm, như trong chứng minh của @thm:symc-prf-encryption. Vậy $\lvert \Pr_0[W] - \Pr_1[W] \rvert = \mathrm{Adv}(\mathcal{D})$.

Trong trò chơi 2, một hàm phân phối đều $R$ thế chỗ của $P$. Người thách đấu cần các giá trị tại không quá $\sigma$ đầu vào. Với $R$, người thách đấu có thể chọn một khối phân phối đều độc lập cho mỗi đầu vào mới. Với $P$, người thách đấu làm như vậy, nhưng khi một khối lặp lại một câu trả lời trước đó, người thách đấu chọn lại cho đến khi được một khối mới. Vậy trò chơi 1 và trò chơi 2 trùng nhau, trừ khi một khối lặp lại trong các lần chọn đầu tiên. Đây là tình huống của @ex:secd-repeats với các khối $n$ bit, và @eq:secd-repeats cho số hạng thứ hai.

Trong trò chơi 3, mỗi khối nhận một dãy đệm phân phối đều mới. Trò chơi 2 và trò chơi 3 trùng nhau, trừ khi hai đầu vào của $R$ bằng nhau. Hai đầu vào của cùng một thông điệp có các bộ đếm khác nhau. Hai đầu vào của hai thông điệp khác nhau chỉ có thể bằng nhau nếu các số dùng một lần bằng nhau, và xác suất để điều này xảy ra với một cặp thông điệp nào đó không vượt quá $q(q-1)/2^{\nu+1}$. Bây giờ @lem:secd-difference cho số hạng thứ ba. Trong trò chơi 3, các bản mã độc lập với $b$, nên $\Pr_3[W] = \frac12$.

Nếu $\mathcal{A}$ hiệu quả thì $q$ và $\sigma$ không vượt quá các đa thức theo $\lambda$. Vì $n \ge \nu \ge \lambda$, cả ba số hạng đều không đáng kể.
:::

Một bên gửi dùng các số dùng một lần $0, 1, 2, \ldots$ sẽ không bao giờ lặp lại một số nào, và số hạng thứ ba bằng 0. Khi đó bên gửi phải nhớ số dùng một lần cuối cùng, kể cả sau một lần mất điện.

::: theorem thm:symc-cbc (Độ an toàn của chế độ xích các khối mã)
Cho $E$ là một hoán vị giả ngẫu nhiên với độ dài khối $n(\lambda) \ge \lambda$. Khi đó chế độ CBC với $E$ có độ an toàn CPA.

Ở dạng chính xác: với mỗi kẻ tấn công $\mathcal{A}$, có một bộ phân biệt $\mathcal{D}$ đối với $E$ chạy $\mathcal{A}$ một lần, hỏi nhiều nhất là $\sigma$ truy vấn, và thỏa mãn
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{D}) + \frac{\sigma(\sigma - 1)}{2^{n}} . $$ {#eq:symc-cbc-bound}
:::

::: proof
Trò chơi 0, 1 và 2 như trước, và bước từ trò chơi 0 sang trò chơi 2 tốn $\mathrm{Adv}(\mathcal{D}) + \sigma(\sigma-1)/2^{n+1}$. Trong trò chơi 3, mỗi khối $c_i$ với $i \ge 1$ là một xâu phân phối đều mới, dù đầu vào là gì. Khi đó $\mathcal{A}$ chỉ thấy các khối phân phối đều và độc lập, và $\Pr_3[W] = \frac12$.

Trò chơi 2 và trò chơi 3 trùng nhau cho đến khi hai đầu vào của $R$ bằng nhau. Ta đánh giá cận cho xác suất của biến cố này trong trò chơi 3. Hãy đánh số mọi khối của mọi thông điệp theo thứ tự của trò chơi. Đầu vào số $j$ là $x_j = m \oplus c$, trong đó $m$ là khối của thông điệp và $c$ là khối của bản mã đứng trước nó, hoặc là giá trị khởi đầu. Kẻ tấn công $\mathcal{A}$ đã chọn $m$ trước khi thấy bất kỳ phần nào của bản mã này. Vậy $c$ phân phối đều và độc lập với $m$. Khối $c$ cũng độc lập với $x_i$ với mỗi $i < j$, vì $x_i$ chỉ phụ thuộc vào những xâu được chọn trước $c$. Do đó $\Pr[x_i = x_j] = 2^{-n}$. Có nhiều nhất là $\sigma(\sigma-1)/2$ cặp $i < j$, nên biến cố có xác suất không vượt quá $\sigma(\sigma-1)/2^{n+1}$. Theo @lem:secd-difference, đây là chi phí của bước cuối. Tổng mọi chi phí là @eq:symc-cbc-bound. Khẳng định tiệm cận được suy ra như trước.
:::

Chứng minh cho thấy ở chỗ nào giá trị khởi đầu phải ngẫu nhiên. Nếu $\mathcal{A}$ đoán trước được $c_0$ thì kẻ tấn công có thể chọn $m_1$ sao cho $m_1 \oplus c_0$ là một đầu vào cũ. @exr:symc-cbc-iv biến điều này thành một tấn công. Vậy dùng một bộ đếm làm giá trị khởi đầu là sai với chế độ CBC, dù điều đó đúng với chế độ bộ đếm. Chứng minh đầu tiên thuộc loại này cho các chế độ nằm trong [@bellare1997].

## Kích thước của một khối

Các số hạng cấp $\sigma^2 / 2^n$ là có thật. Khi hai khối $c_i = c_j$ của các bản mã CBC dưới cùng một khóa bằng nhau, các đầu vào của chúng bằng nhau, vì $E_k$ là một hoán vị. Vậy
$$ m_i \oplus m_j = c_{i-1} \oplus c_{j-1} , $$ {#eq:symc-cbc-collision}
và kẻ tấn công đọc được phép xor của hai khối của thông điệp. Theo @prop:birthday, ta phải dự kiến điều này xảy ra sau khoảng $2^{n/2}$ khối.

::: example ex:symc-sizes (Các khối 64 bit và 128 bit)
Các mã khối cũ hơn như DES có $n = 64$. Sau $\sigma = 2^{32}$ khối, xác suất có một lần lặp lại là khoảng $1 - e^{-1/2} \approx 0.39$. Lượng này là $2^{32} \cdot 8$ byte, tức là 32 GiB. Một đường truyền $10^9$ bit mỗi giây mang lượng này trong chưa đầy năm phút.

Với AES có $n = 128$, lấy $\sigma = 2^{48}$ khối, tức là $2^{52}$ byte, hay 4 PiB. Số hạng cuối của @eq:symc-cbc-bound nhỏ hơn $2^{96 - 128} = 2^{-32}$.
:::

Vậy một khóa có một tuổi thọ, và tuổi thọ này được đo bằng khối. Bên gửi phải lấy một khóa mới từ lâu trước khi đạt $2^{n/2}$ khối.

::: remark rem:symc-which-mode (Chế độ nào?)
Chế độ bộ đếm chỉ cần $E_k$ và không bao giờ cần $E_k^{-1}$. Các khối của chế độ này có thể được tính cùng lúc trên nhiều bộ xử lý, và khối số 1000 có thể được đọc mà không cần các khối khác. Chế độ này cũng không cần phần đệm. Phép mã hóa CBC phải đi lần lượt từng khối. Mặt khác, một số dùng một lần bị lặp lại phá chế độ bộ đếm một cách nặng nề, vì khi đó hai thông điệp dùng chung một dãy đệm (@exr:symc-ctr-repeat). Một giá trị khởi đầu bị lặp lại trong chế độ CBC chỉ cho thấy hai thông điệp trùng nhau ở phần đầu dài bao nhiêu. Các hệ thống mới hơn phần lớn dùng chế độ bộ đếm, cùng với phép xác thực của Chương 4.
:::

::: check chk:symc-modes
1. Một bit của khối $c_2$ của một bản mã CBC bị thay đổi trên đường truyền. Bên nhận giải mã sai những khối nào của thông điệp?
2. Vì sao một bản mã CBC có thể được giải mã bởi nhiều bộ xử lý cùng lúc, dù không thể mã hóa theo cách đó?
3. Một khóa được dùng trong chế độ bộ đếm với $\nu = 96$ bit ngẫu nhiên cho $2^{32}$ thông điệp. Hãy chặn số hạng cuối của @eq:symc-ctr-bound bởi một lũy thừa của 2.
:::
