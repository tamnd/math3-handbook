---
title: "Dãy đệm từ một khóa ngắn"
source: content/C9-cryptography/03-symmetric-encryption/01-symc-opening.md
source_hash: "e30301d5"
translator: agent
reviewed_by: ""
---

Alice và Bob đã gặp nhau một lần và thỏa thuận một khóa 256 bit. Bây giờ Alice muốn gửi một bức ảnh bốn triệu byte. [[one-time-pad|Đệm dùng một lần]] cần một khóa 32 triệu bit, và theo @thm:secd-shannon, mọi hệ mã có độ mật hoàn hảo đều cần một khóa dài như vậy. Nhưng Alice chỉ sợ những kẻ tấn công có thời gian giới hạn. Trước những kẻ tấn công này, một dãy đệm không cần phải ngẫu nhiên. Dãy đệm chỉ cần trông như ngẫu nhiên.

::: definition def:symc-stream-cipher (Mã dòng)
Cho $G$ là một thuật toán tất định, chạy trong thời gian đa thức, biến một xâu $\lambda$ bit thành một xâu $\ell(\lambda) > \lambda$ bit. **Mã dòng** của $G$ có các thông điệp $\{0, 1\}^{\ell(\lambda)}$. Thuật toán $\mathrm{Gen}(1^\lambda)$ chọn $k \leftarrow \{0, 1\}^\lambda$, và
$$ \mathrm{Enc}(k, m) = G(k) \oplus m, \qquad \mathrm{Dec}(k, c) = G(k) \oplus c . $$ {#eq:symc-stream}
Xâu $G(k)$ là dãy đệm.
:::

Một thông điệp ngắn hơn dùng phần đầu của dãy đệm. Hệ mã chỉ tốt bằng $G$. Hàm $G$ là một bộ sinh giả ngẫu nhiên an toàn nếu mọi bộ phân biệt hiệu quả chỉ có lợi thế không đáng kể khi phân biệt $G(k)$, trong đó $k$ phân phối đều, với một xâu phân phối đều có cùng độ dài.

::: proposition prop:symc-stream-secure (Một thông điệp dưới một dãy đệm được sinh ra)
Nếu $G$ là một bộ sinh giả ngẫu nhiên an toàn thì mã dòng của $G$ an toàn cho một thông điệp.

Ở dạng chính xác: với mỗi kẻ tấn công $\mathcal{A}$ trong trò chơi một thông điệp, có một bộ phân biệt $\mathcal{B}$ đối với $G$ thỏa mãn $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{A})$. Bộ phân biệt này chạy $\mathcal{A}$ một lần, cộng hai xâu và tung một đồng xu.
:::

::: proof
Bộ phân biệt $\mathcal{B}$ nhận một xâu $w$ gồm $\ell(\lambda)$ bit. Bộ phân biệt này đóng vai người thách đấu với $\mathcal{A}$. Khi $\mathcal{A}$ gửi $m_0$ và $m_1$, bộ phân biệt chọn $b \leftarrow \{0, 1\}$ và gửi $c = w \oplus m_b$. Khi $\mathcal{A}$ trả lời $b'$, bộ phân biệt trả về 1 nếu $b' = b$, và 0 nếu không.

Nếu $w = G(k)$ thì $\mathcal{A}$ chơi trò chơi một thông điệp với mã dòng. Vậy $\mathcal{B}$ trả về 1 với đúng xác suất thắng của $\mathcal{A}$, và xác suất này lệch khỏi $\frac12$ một lượng $\mathrm{Adv}(\mathcal{A})$. Nếu $w$ phân phối đều thì $c$ là một bản mã của đệm dùng một lần. Theo @thm:secd-one-time-pad, bản mã này độc lập với $b$, nên $\mathcal{B}$ trả về 1 với xác suất đúng bằng $\frac12$. Hiệu của hai xác suất có giá trị tuyệt đối bằng $\mathrm{Adv}(\mathcal{A})$. Nếu $\mathcal{A}$ hiệu quả thì $\mathcal{B}$ cũng hiệu quả, và lợi thế của $\mathcal{B}$ không đáng kể.
:::

## Cùng một dãy đệm hai lần

Ngày hôm sau, Alice gửi bức ảnh thứ hai với cùng khóa đó. Thuật toán $G$ tất định, nên dãy đệm vẫn như cũ, và kẻ tấn công cộng hai bản mã:
$$ (G(k) \oplus m) \oplus (G(k) \oplus m') = m \oplus m' . $$ {#eq:symc-two-time}
Dãy đệm đã biến mất. @fig:symc-two-time cho thấy những gì còn lại với hai bức ảnh. Với văn bản, phương pháp này cũng tốt như vậy. Kẻ tấn công đoán rằng một từ như *the* xuất hiện ở đâu đó trong $m$, và cộng từ đó vào $m \oplus m'$ ở mỗi vị trí. Ở chỗ đoán đúng, ba chữ cái của $m'$ hiện ra, và chúng trông giống ngôn ngữ. @exr:symc-two-texts làm việc này bằng tay.

Vậy một dãy đệm chỉ dùng được một lần, nhưng khóa thì vẫn giữ nguyên. Lối thoát là một đầu vào thứ hai thay đổi theo mỗi thông điệp. Một **số dùng một lần** đối với một khóa là một giá trị được dùng với khóa này nhiều nhất là một lần. Tên tiếng Anh của nó, nonce, bắt nguồn từ “number used once”. Thuật toán tính một dãy đệm $G(k, r)$ từ khóa $k$ và số dùng một lần $r$, và Alice gửi $r$ cùng với $G(k, r) \oplus m$. Số dùng một lần không bí mật. Số này có thể là một bộ đếm các thông điệp, hoặc một xâu ngẫu nhiên đủ dài.

Cần dài bao nhiêu? Giả sử số dùng một lần có 96 bit ngẫu nhiên. Theo @eq:secd-repeats, xác suất để một số dùng một lần nào đó lặp lại trong $q = 2^{32}$ thông điệp không vượt quá $q(q - 1)/2^{97}$, tức là khoảng $2^{-33}$. Với 32 bit ngẫu nhiên, chỉ $q = 2^{16}$ thông điệp đã cho một lần lặp lại với xác suất khoảng $0.39$, theo @prop:birthday.

## ChaCha20

ChaCha20 là một mã dòng có số dùng một lần. Bernstein thiết kế ChaCha năm 2008, và phiên bản ở đây là phiên bản của RFC 8439 [@rfc8439]. Khóa của ChaCha20 có 256 bit và số dùng một lần có 96 bit. ChaCha20 cắt dãy đệm thành các khối 64 byte và tính mỗi khối từ khóa, số dùng một lần và số thứ tự của khối. Vì vậy Bob có thể bắt đầu giải mã từ giữa một văn bản dài.

Trạng thái gồm 16 xâu 32 bit, viết thành một hình vuông bốn hàng (@fig:symc-chacha). Một xâu 32 bit cũng là một số modulo $2^{32}$. Ba phép toán trộn các xâu. Đó là tổng $x + y$ modulo $2^{32}$, phép xor $x \oplus y$ và phép quay $x \lll s$. Phép quay đẩy mỗi bit lên $s$ vị trí, và các bit rơi ra ngoài quay lại ở đầu thấp. Một phần tư vòng nhận bốn xâu $a, b, c, d$ và tính, theo thứ tự này,
$$ \begin{aligned} a &\leftarrow a + b, & d &\leftarrow (d \oplus a) \lll 16, & c &\leftarrow c + d, & b &\leftarrow (b \oplus c) \lll 12, \\ a &\leftarrow a + b, & d &\leftarrow (d \oplus a) \lll 8, & c &\leftarrow c + d, & b &\leftarrow (b \oplus c) \lll 7 . \end{aligned} $$ {#eq:symc-quarter}

::: example ex:symc-quarter (Một phần tư vòng tính bằng tay)
Ta viết các xâu bằng chữ số thập lục phân. Lấy $a = \texttt{00000001}$ và $b = c = d = 0$. Nửa đầu cho $a = \texttt{00000001}$, rồi $d = a \lll 16 = \texttt{00010000}$, rồi $c = \texttt{00010000}$, và $b = c \lll 12 = \texttt{10000000}$. Nửa sau bắt đầu với $a = \texttt{10000001}$. Tiếp theo, $d \oplus a = \texttt{10010001}$, và khi đẩy lên hai chữ số, xâu này thành $d = \texttt{01000110}$. Sau đó $c = \texttt{00010000} + \texttt{01000110} = \texttt{01010110}$. Cuối cùng, $b \oplus c = \texttt{11010110}$, và phép quay 7 vị trí cho $b = \texttt{80808808}$.

Phần tư vòng biến bốn xâu bằng 0 thành bốn xâu bằng 0. Vậy một bit thay đổi ở đầu vào đã làm thay đổi 14 bit của đầu ra, và các bit này nằm ở cả bốn xâu. Trong một phép thử với 20000 trạng thái ngẫu nhiên, một bit thay đổi của số dùng một lần làm thay đổi trung bình 21 bit của trạng thái sau một vòng, 161 bit sau hai vòng, và một nửa trong 512 bit sau bốn vòng.
:::

::: figure fig:symc-chacha {fig=c9-symc-chacha width=1.0}
Trạng thái của ChaCha20. (a) Lúc bắt đầu: bốn xâu hằng, tám xâu của khóa, số thứ tự của khối và ba xâu của số dùng một lần. (b) Một vòng cột áp dụng phần tư vòng cho mỗi cột. (c) Một vòng chéo áp dụng phần tư vòng cho mỗi đường chéo gãy. Các xâu cùng một màu đi qua cùng một phần tư vòng.
:::

::: algorithm alg:symc-chacha20 (ChaCha20)
1. đầu vào: một khóa $k$ gồm 32 byte, một số dùng một lần $r$ gồm 12 byte, một thông điệp $m$ có nhiều nhất là $2^{38}$ byte
2. với mỗi số thứ tự khối $j = 0, 1, 2, \ldots$ cho đến khi dãy đệm dài bằng $m$:
3. $\quad$ đặt $S \leftarrow$ 16 xâu của @fig:symc-chacha (a): các hằng $\texttt{61707865}$, $\texttt{3320646e}$, $\texttt{79622d32}$, $\texttt{6b206574}$, rồi $k$, $j$ và $r$
4. $\quad$ đặt $T \leftarrow S$
5. $\quad$ lặp 10 lần:
6. $\quad\quad$ áp dụng @eq:symc-quarter cho các xâu $(0, 4, 8, 12)$, $(1, 5, 9, 13)$, $(2, 6, 10, 14)$, $(3, 7, 11, 15)$ của $T$
7. $\quad\quad$ áp dụng @eq:symc-quarter cho các xâu $(0, 5, 10, 15)$, $(1, 6, 11, 12)$, $(2, 7, 8, 13)$, $(3, 4, 9, 14)$ của $T$
8. $\quad$ 64 byte tiếp theo của dãy đệm là các xâu của $S + T$, cộng từng xâu một modulo $2^{32}$
9. trả về phép xor của $m$ với phần đầu của dãy đệm
:::

Các byte được ghép thành xâu với byte thấp nhất đứng trước. Mười vòng kép chính là 20 vòng trong tên gọi.

```go file=examples/C9/symmetric/chacha.go region=quarter
// Quarter mixes the four words a, b, c and d.
func Quarter(a, b, c, d uint32) (uint32, uint32, uint32, uint32) {
    a += b
    d = bits.RotateLeft32(d^a, 16)
    c += d
    b = bits.RotateLeft32(b^c, 12)
    a += b
    d = bits.RotateLeft32(d^a, 8)
    c += d
    b = bits.RotateLeft32(b^c, 7)
    return a, b, c, d
}
```

Vì sao lại là các bước này? Phép xor và phép quay tuyến tính trên $\mathbb{F}_2$, và một dãy đệm chỉ làm từ các bước tuyến tính sẽ bị đại số tuyến tính phá. Tổng modulo $2^{32}$ có các số nhớ, và các số nhớ này không tuyến tính. Mỗi bước đều đảo ngược được, nên các vòng hoán vị các trạng thái. Đó là lý do dòng 8 cộng thêm $S$. Kẻ tấn công thường biết một phần của thông điệp, và do đó biết cả một khối của dãy đệm. Nếu không có phép cộng cuối, kẻ tấn công sẽ chạy ngược các vòng từ khối này và đọc được khóa trong trạng thái ban đầu.

::: pitfall pit:symc-assumption (Không có chứng minh rằng ChaCha20 là một bộ sinh)
Chưa ai chứng minh được rằng ChaCha20 cho một dãy đệm giả ngẫu nhiên. Đây là một giả thiết, và là giả thiết thông dụng trong thực tế. Các chứng minh của chương này bắt đầu từ những giả thiết như vậy. Các chứng minh đó chỉ ra rằng cách ta dùng thành phần cơ sở không thêm điểm yếu mới nào.
:::

::: check chk:symc-opening
1. Kẻ tấn công biết $c = G(k) \oplus m$ và cũng biết toàn bộ thông điệp $m$. Kẻ tấn công biết được gì về dãy đệm, và vì sao điều này không mâu thuẫn với @prop:symc-stream-secure?
2. Công thức @eq:symc-quarter biến bốn xâu bằng 0 thành gì, và dòng nào của @alg:symc-chacha20 giữ cho trạng thái tránh xa đầu vào này?
3. Alice dùng thời điểm trong ngày, tính bằng giây, làm số dùng một lần. Điều gì có thể sai?
:::
