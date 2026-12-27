---
title: "Các chữ ký của web"
source: content/C9-cryptography/08-digital-signatures/06-dsig-dsa.md
source_hash: "4e928abb"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn của Hoa Kỳ cho chữ ký số, FIPS 186-5 năm 2023, chấp thuận ba họ: RSA, ECDSA và EdDSA. Lược đồ DSA cũ hơn giờ chỉ còn được dùng để kiểm tra các chữ ký đã được tạo ra trong quá khứ [@fips1865]. Mục này xem xét hai họ trên nhóm. Cả hai đều là họ hàng của chữ ký Schnorr, và cả hai đều có chung điểm yếu của chữ ký Schnorr, là số dùng một lần.

## DSA và ECDSA

Năm 1991, lược đồ của Schnorr đang được bảo hộ bằng sáng chế, và tiêu chuẩn của Hoa Kỳ lấy một lược đồ riêng, là DSA [@bonehshoup2023, Mục 19.3]. Lược đồ này làm việc trong một nhóm con cấp nguyên tố $q$ của nhóm các phần tử khả nghịch theo môđun một số nguyên tố $p$, sinh bởi $g$, với khóa $y = g^x$. Để ký một thông điệp có giá trị băm $h$, lấy một số dùng một lần $k$ và đặt
$$ r = (g^k \bmod p) \bmod q , \qquad s = k^{-1} (h + x r) \bmod q . $$
Lược đồ ECDSA là cùng lược đồ đó trên một đường cong eliptic, với $r$ là tọa độ thứ nhất của $kG$ theo môđun cấp $N$ (@def:eccr-ecdsa). Phép kiểm tra dựng lại $g^k$ dưới dạng $g^{h/s} y^{r/s}$ và so sánh phần rút gọn của giá trị này với $r$.

Hãy so sánh với chữ ký Schnorr. Ở chữ ký Schnorr, $s = k + e x$ với $e = H(R, m)$. Ở đây, $s k = h + r x$. Trong cả hai trường hợp, câu trả lời là một phương trình tuyến tính theo số dùng một lần và khóa. Nhưng trong DSA, giá trị $r$ đến từ $g^k$ mà không qua hàm băm, và thông điệp chỉ đi vào qua $h$. Lập luận rẽ nhánh của Mục 8.5 không áp dụng được. Các chứng minh độ an toàn cho ECDSA chỉ được biết trong mô hình nhóm tổng quát, trong đó bản thân nhóm là lý tưởng [@bonehshoup2023, Mục 19.3]. Lược đồ ECDSA cũng không có tính không thể giả mạo theo nghĩa mạnh của @def:dsig-unforgeable: nếu $(r, s)$ là một chữ ký trên $m$ thì $(r, -s)$ cũng vậy, vì hai điểm $kG$ và $-kG$ có cùng tọa độ thứ nhất.

Phương trình $s k = h + r x$ cho thấy ngay điều gì xảy ra khi một số dùng một lần được dùng hai lần: ta có hai phương trình với hai ẩn $k$ và $x$ (@prop:eccr-nonce-reuse).

::: example ex:dsig-ecdsa-nonce (Khóa của một người ký lặp lại số dùng một lần)
Lấy đường cong $y^2 = x^3 - 3x + 41$ trên $\mathbb{F}_{1019}$. Đường cong này có $N = 1021$ điểm, là một số nguyên tố, và $G = (2, 166)$ sinh ra nhóm các điểm. Với các ký hiệu của @def:eccr-ecdsa, người ký có khóa $d = 345$, nên $Q = 345\, G = (302, 962)$. Người ký ký các giá trị băm $h_1 = 100$ và $h_2 = 200$, cả hai với số dùng một lần $k = 678$. Khi đó $kG = (252, 873)$, nên $r = 252$ trong cả hai chữ ký, và
$$ s_1 = 678^{-1} (100 + 252 \cdot 345) \bmod 1021 = 32 , \qquad s_2 = 678^{-1} (200 + 252 \cdot 345) \bmod 1021 = 505 . $$
Cả hai chữ ký đều vượt qua phép kiểm tra. Bất kỳ ai thấy hai chữ ký này đều nhận ra hai giá trị $r$ bằng nhau. Ta có $h_1 - h_2 \equiv 921$ và $s_1 - s_2 \equiv 548$ theo môđun 1021, và $548^{-1} \equiv 177$, nên theo @eq:eccr-nonce
$$ k \equiv 921 \cdot 177 \equiv 678 , \qquad d \equiv (32 \cdot 678 - 100) \cdot 252^{-1} \equiv 345 \pmod{1021} . $$
:::

## Số dùng một lần từ thông điệp và khóa

Một người ký không có nguồn bit ngẫu nhiên tốt gặp nguy hiểm ở mỗi chữ ký. Cách sửa là tính số dùng một lần từ thông điệp và một khóa bí mật thứ hai. Để làm điều này ta cần một hàm giả ngẫu nhiên (@def:owfn-prf). Một hàm có khóa $F$ biến một khóa $k'$ và một đầu vào $m$ thành một giá trị $F_{k'}(m)$, và hàm này được tính bởi một thuật toán hiệu quả. Một bộ phân biệt $\mathcal{D}$ hỏi các truy vấn $m$ tới một máy tiên tri. Trong một thế giới, máy tiên tri trả lời bằng $F_{k'}(m)$ với một khóa phân phối đều $k'$ được lấy từ đầu. Trong thế giới kia, máy tiên tri trả lời bằng $f(m)$ với một hàm $f$ được lấy theo phân phối đều trong mọi hàm trên cùng các tập đó. Đặt
$$ \mathrm{Adv}_F(\mathcal{D}) = \big| \Pr[\mathcal{D} \text{ trả về } 1 \text{ với } F_{k'}] - \Pr[\mathcal{D} \text{ trả về } 1 \text{ với } f] \big| . $$
Hàm $F$ là giả ngẫu nhiên nếu lợi thế này không đáng kể với mọi $\mathcal{D}$ hiệu quả.

::: proposition prop:dsig-deterministic (Số dùng một lần tất định)
Cho $\Pi$ là một lược đồ chữ ký có thuật toán ký chỉ dùng một lựa chọn ngẫu nhiên là một số dùng một lần $k$, phân phối đều trong một tập $\mathcal{K}$; chữ ký Schnorr, DSA và ECDSA thuộc loại này. Cho $F$ là một hàm có khóa với các giá trị trong $\mathcal{K}$. Gọi $\Pi_{\mathrm{det}}$ là lược đồ có khóa bí mật là $(sk, k')$ với $k'$ là một khóa phân phối đều của $F$, và ký $m$ với số dùng một lần $k = F_{k'}(m)$. Với mọi kẻ tấn công $\mathcal{A}$ chống lại $\Pi_{\mathrm{det}}$, có một kẻ tấn công $\mathcal{B}$ chống lại $\Pi$ và một bộ phân biệt $\mathcal{D}$ chống lại $F$, mỗi thuật toán chạy trong thời gian xấp xỉ thời gian của $\mathcal{A}$, với
$$ \mathrm{Adv}_{\Pi_{\mathrm{det}}}(\mathcal{A}) \le \mathrm{Adv}_{\Pi}(\mathcal{B}) + \mathrm{Adv}_F(\mathcal{D}) . $$
:::

::: proof
Gọi $W_0$ là biến cố $\mathcal{A}$ thắng trò chơi của $\Pi_{\mathrm{det}}$. Gọi $W_1$ là biến cố $\mathcal{A}$ thắng cùng trò chơi đó, được chơi với một hàm phân phối đều $f$ thay cho $F_{k'}$.

Bộ phân biệt $\mathcal{D}$ tự tạo cặp khóa $(pk, sk)$ của $\Pi$ và chạy $\mathcal{A}$ trên $pk$. Với một truy vấn ký $m$, bộ phân biệt hỏi máy tiên tri của mình số dùng một lần $k$ và ký $m$ bằng $sk$ và $k$. Cuối cùng $\mathcal{D}$ trả về 1 nếu $\mathcal{A}$ đã thắng, điều mà $\mathcal{D}$ kiểm tra được bằng $pk$. Với máy tiên tri $F_{k'}$, đây là trò chơi của $W_0$, và với $f$ thì đây là trò chơi của $W_1$. Vậy $|\Pr[W_0] - \Pr[W_1]| \le \mathrm{Adv}_F(\mathcal{D})$.

Kẻ tấn công $\mathcal{B}$ nhận $pk$ và một máy tiên tri ký của $\Pi$, và chạy $\mathcal{A}$ trên $pk$. Với một thông điệp mới $m$, kẻ tấn công $\mathcal{B}$ hỏi máy tiên tri của mình, lưu câu trả lời và chuyển câu trả lời cho $\mathcal{A}$. Với một thông điệp đã gặp, $\mathcal{B}$ chuyển câu trả lời đã lưu. Cuối cùng $\mathcal{B}$ trả về chữ ký giả mạo của $\mathcal{A}$. Với $f$, các số dùng một lần của những thông điệp khác nhau là độc lập và phân phối đều trong $\mathcal{K}$, và một thông điệp lặp lại nhận cùng số dùng một lần, do đó nhận cùng chữ ký. Máy tiên tri của $\Pi$ lấy một số dùng một lần mới phân phối đều cho mỗi truy vấn. Vậy $\mathcal{A}$ thấy đúng trò chơi của $W_1$. Chữ ký giả mạo của $\mathcal{A}$ nằm trên một thông điệp mà $\mathcal{A}$ chưa hỏi, và $\mathcal{B}$ đã hỏi máy tiên tri của mình đúng các thông điệp mà $\mathcal{A}$ đã hỏi. Do đó $\mathcal{B}$ thắng khi $\mathcal{A}$ thắng, $\Pr[W_1] \le \mathrm{Adv}_{\Pi}(\mathcal{B})$, và cộng hai cận lại ta được kết quả.
:::

Với DSA và ECDSA, tập $\mathcal{K}$ là $\{1, \ldots, q - 1\}$. RFC 6979 tính một số dùng một lần như vậy bằng HMAC: tiêu chuẩn này dùng khóa và giá trị băm để tạo các ứng viên có cùng độ dài với $q$, và lấy ứng viên đầu tiên nằm trong $\mathcal{K}$ [@rfc6979, Mục 3.2]. Nếu các ứng viên hoạt động như các xâu phân phối đều, thì số dùng một lần phân phối đều trong $\mathcal{K}$. FIPS 186-5 chấp thuận ECDSA với các số dùng một lần này [@fips1865]. Cùng ý tưởng này được đưa sẵn vào EdDSA.

## EdDSA

Lược đồ **chữ ký EdDSA** là một chữ ký Schnorr trên một đường cong Edwards. Đường cong Ed25519 của lược đồ này là $-x^2 + y^2 = 1 + d x^2 y^2$ trên $\mathbb{F}_p$ với $p = 2^{255} - 19$ và $d = -121665/121666$ [@rfc8032, Mục 5.1]. Đây không hoàn toàn là dạng của @def:eccp-edwards, nhưng $p \equiv 1 \pmod 4$, nên $-1 = i^2$ với một $i \in \mathbb{F}_p$ nào đó. Ánh xạ $(x, y) \mapsto (i x, y)$ biến đường cong thành $X^2 + y^2 = 1 - d X^2 y^2$. Một chương trình kiểm tra rằng $d$, do đó cả $-d$, không phải là một số chính phương theo môđun $p$. Do đó @thm:eccp-edwards-complete áp dụng được với $-d$ thay cho $d$. Chuyển ngược lại qua ánh xạ, @eq:eccp-edwards-add trở thành
$$ (x_1, y_1) + (x_2, y_2) = \left( \frac{x_1 y_2 + y_1 x_2}{1 + t}, \; \frac{y_1 y_2 + x_1 x_2}{1 - t} \right) , \qquad t = d x_1 x_2 y_1 y_2 , $$
với một dấu cộng ở tử số thứ hai, vì $(i x_1)(i x_2) = -x_1 x_2$. Một công thức cộng được mọi cặp điểm, nên mã không có trường hợp nào phụ thuộc vào khóa. Điểm cơ sở $B$ có cấp nguyên tố $L = 2^{252} + 27742317777372353535851937790883648493$, và nhóm các điểm có $8L$ phần tử.

::: algorithm alg:dsig-eddsa (Ed25519)
1. khóa: một xâu phân phối đều $k$ dài 32 byte; $a$ và $\mathit{prefix}$ là hai nửa của $\mathrm{SHA512}(k)$
2. $\quad$ trong $a$, xóa ba bit thấp nhất và bit cao nhất, và bật bit cao thứ hai; đọc $a$ thành một số nguyên $s$ theo thứ tự little-endian
3. $\quad$ khóa công khai là mã hóa 32 byte của $A = [s] B$: tọa độ $y$ và bit thấp nhất của $x$
4. ký $M$: đặt $r := \mathrm{SHA512}(\mathit{prefix} \,\|\, M) \bmod L$ và $R := [r] B$
5. $\quad$ đặt $e := \mathrm{SHA512}(R \,\|\, A \,\|\, M) \bmod L$ và $S := (r + e s) \bmod L$; trả về $(R, S)$ trong 64 byte
6. kiểm tra $(R, S)$ trên $M$: từ chối nếu $R$ hoặc $A$ không giải mã được thành một điểm hoặc nếu $S \ge L$
7. $\quad$ đặt $e := \mathrm{SHA512}(R \,\|\, A \,\|\, M) \bmod L$; chấp nhận nếu $[8][S] B = [8] R + [8][e] A$
:::

Dòng 4 là số dùng một lần tất định của @prop:dsig-deterministic, với hàm $F$ là SHA-512 có khóa là tiền tố bí mật. Một giá trị 512 bit được rút gọn theo môđun $L$ có khoảng cách thống kê đến phân phối đều nhỏ hơn $L/2^{512} < 2^{-259}$. Dòng 5 là một câu trả lời Schnorr, với khóa công khai $A$ nằm trong hàm băm. Nhóm có $8L$ điểm, nên $R$ và $A$ có thể có một phần có cấp là một ước của 8, và hệ số 8 ở dòng 7 loại bỏ phần này. Thuật toán theo RFC 8032 [@rfc8032, Mục 5.1.5 đến 5.1.7]. Gói `signatures` thực hiện thuật toán với các số nguyên lớn và các điểm afin. Các phép thử của gói kiểm tra vectơ thử đầu tiên của RFC, và so sánh các khóa và các chữ ký với thư viện Go `crypto/ed25519` trên 100 khóa và thông điệp ngẫu nhiên.

Mã ký và mã kiểm tra như sau; các phép tính trên trường, phép mã hóa và phép giải mã các điểm nằm trong cùng tệp.

```go file=examples/C9/signatures/eddsa.go region=eddsa
// edExpand hashes the 32-byte private key: the pruned first half is the
// secret scalar s, and the second half is the prefix for the nonces.
func edExpand(priv []byte) (s *big.Int, prefix []byte) {
    h := sha512.Sum512(priv)
    a := h[:32]
    a[0] &= 248
    a[31] &= 127
    a[31] |= 64
    return leInt(a), h[32:]
}

// EdPublic returns the encoding of A = [s]B.
func EdPublic(priv []byte) []byte {
    s, _ := edExpand(priv)
    return EdEncode(EdMul(s, edB))
}

// edHash returns SHA-512 of the parts, read little-endian, modulo L.
func edHash(parts ...[]byte) *big.Int {
    h := sha512.New()
    for _, b := range parts {
        h.Write(b)
    }
    return new(big.Int).Mod(leInt(h.Sum(nil)), edL)
}

// EdSign returns the 64-byte signature R || S on msg. The nonce
// r = H(prefix || M) depends on the message and a secret, not on a
// random source.
func EdSign(priv, msg []byte) []byte {
    s, prefix := edExpand(priv)
    A := EdEncode(EdMul(s, edB))
    r := edHash(prefix, msg)
    R := EdEncode(EdMul(r, edB))
    k := edHash(R, A, msg)
    S := new(big.Int).Mul(k, s)
    S.Add(S, r).Mod(S, edL)
    return append(R, leBytes(S)...)
}

// EdVerify checks [8][S]B = [8]R + [8][k]A with k = H(R || A || M).
func EdVerify(pub, msg, sig []byte) bool {
    if len(sig) != 64 {
        return false
    }
    A, ok1 := EdDecode(pub)
    R, ok2 := EdDecode(sig[:32])
    S := leInt(sig[32:])
    if !ok1 || !ok2 || S.Cmp(edL) >= 0 {
        return false
    }
    k := edHash(sig[:32], pub, msg)
    eight := big.NewInt(8)
    left := EdMul(eight, EdMul(S, edB))
    right := EdMul(eight, EdAdd(R, EdMul(k, A)))
    return left.equal(right)
}
```

::: check chk:dsig-dsa
1. Giả sử bạn có một chữ ký ECDSA $(r, s)$ trên $m$. Hãy đưa ra một chữ ký thứ hai trên $m$ mà không cần khóa.
2. Trong @ex:dsig-ecdsa-nonce, hãy kiểm tra rằng $678 \cdot 32 \equiv 100 + 252 \cdot 345 \pmod{1021}$.
3. Một người ký dùng các số dùng một lần tất định và ký cùng một thông điệp hai lần. Một người quan sát biết được điều gì?
:::
