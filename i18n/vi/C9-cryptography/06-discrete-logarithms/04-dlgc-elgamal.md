---
title: "Mã hóa ElGamal"
source: content/C9-cryptography/06-discrete-logarithms/04-dlgc-elgamal.md
source_hash: "1214a19e"
translator: agent
reviewed_by: ""
---

Cuộc trao đổi của @sec:dlgc-opening cho hai bên một phần tử chung. Năm 1985, ElGamal biến cuộc trao đổi thành một hệ mã hóa khóa công khai [@elgamal1985]. Bên nhận công bố một lần và dùng mãi phần $h = g^x$ của mình trong một cuộc trao đổi. Bên gửi tạo một phần mới $g^r$ cho mỗi thông điệp, tính phần tử chung $h^r$, và dùng phần tử này như một đệm dùng một lần trong nhóm. Mục này chỉ ra rằng hệ mã hóa an toàn trước tấn công chọn bản rõ khi và chỉ khi giả thiết quyết định đúng, và hệ mã hóa không an toàn trước tấn công chọn bản mã. Một biến thể có hàm băm chỉ cần giả thiết tính toán, trong mô hình tiên tri ngẫu nhiên.

## Hệ mã hóa

Ta dùng các từ của @def:rsac-public-key-encryption và @def:rsac-pke-security cho mã hóa khóa công khai và hai trò chơi an toàn của khái niệm này.

::: definition def:dlgc-elgamal (Mã hóa ElGamal)
Cho $\mathrm{Gen}_{\mathbb{G}}$ là một thuật toán sinh nhóm. **Mã hóa ElGamal** là hệ mã hóa sau.

- Thuật toán $\mathrm{Gen}(1^\lambda)$ chạy $\mathrm{Gen}_{\mathbb{G}}(1^\lambda)$ để lấy $(\mathbb{G}, q, g)$, rút $x \leftarrow \mathbb{Z}/q\mathbb{Z}$, và trả về $pk = (\mathbb{G}, q, g, h)$ với $h = g^x$ và $sk = x$. Các thông điệp là các phần tử của $\mathbb{G}$.
- Thuật toán $\mathrm{Enc}(pk, m)$ rút $r \leftarrow \mathbb{Z}/q\mathbb{Z}$ và trả về $(c_1, c_2) = (g^r, m h^r)$.
- Thuật toán $\mathrm{Dec}(sk, (c_1, c_2))$ trả về $\bot$ nếu $c_1$ hoặc $c_2$ không thuộc $\mathbb{G}$, và trả về $c_2 c_1^{-x}$ trong trường hợp còn lại.
:::

Hệ mã hóa này đúng: $c_2 c_1^{-x} = m h^r g^{-rx} = m g^{xr} g^{-rx} = m$. Phép mã hóa có một lựa chọn ngẫu nhiên, như @prop:rsac-deterministic đòi hỏi, và một bản mã dài gấp đôi một thông điệp. Phép kiểm tra tính thuộc nhóm tốn một phép lũy thừa, và chứng minh của @sec:dlgc-cramer-shoup cần phép kiểm tra này, vì ở đó mọi phần của một bản mã phải thuộc $\mathbb{G}$. Với các bình phương modulo một số nguyên tố an toàn $p = 2q + 1$, phép kiểm tra là $1 \le c < p$ và $c^q \equiv 1$, theo tiêu chuẩn Euler (@thm:qres-euler-criterion).

::: algorithm alg:dlgc-elgamal (Mã hóa ElGamal)
1. sinh khóa: $(\mathbb{G}, q, g) \leftarrow \mathrm{Gen}_{\mathbb{G}}(1^\lambda)$; $x \leftarrow \mathbb{Z}/q\mathbb{Z}$; công bố $h := g^x$ và giữ $x$
2. mã hóa $m \in \mathbb{G}$: $r \leftarrow \mathbb{Z}/q\mathbb{Z}$; trả về $(g^r, m h^r)$
3. giải mã $(c_1, c_2)$: nếu $c_1 \notin \mathbb{G}$ hoặc $c_2 \notin \mathbb{G}$, trả về $\bot$
4. $\quad$ đặt $s := c_1^x$; trả về $c_2 s^{-1}$
:::

::: example ex:dlgc-elgamal (ElGamal trong nhóm mẫu)
Trong nhóm mẫu, lấy $x = 123$, vậy $h = 4^{123} \bmod 2039 = 572$. Thông điệp $m = 530$ là một bình phương modulo 2039, vì $530^{1019} \equiv 1$, nên thông điệp này thuộc nhóm. Với $r = 456$, bên gửi tính $c_1 = 4^{456} \bmod 2039 = 1777$ và $h^r = 572^{456} \bmod 2039 = 348$, rồi $c_2 = 530 \cdot 348 \bmod 2039 = 930$. Bản mã là $(1777, 930)$. Bên nhận tính $1777^{123} \bmod 2039 = 348$, nghịch đảo $1623$ của số này, và $930 \cdot 1623 \bmod 2039 = 530$. Các con số này là các con số của cuộc trao đổi trong @sec:dlgc-opening: phần tử $c_1$ là giá trị công khai của bên thứ hai, và $h^r$ là giá trị chung.
:::

Chương trình có hai nửa của hệ mã hóa. Phép giải mã trả về `false` ở chỗ của $\bot$. Phép thử giải mã $(1777, 930)$ thành 530, từ chối $(1777, 7)$ vì 7 không phải là một bình phương modulo 2039, và chạy một lượt mã hóa rồi giải mã trong nhóm 256 bit.

```go file=examples/C9/dlog/dlog.go region=elgamal
// ElGamalEncrypt returns the ciphertext (g^r, m h^r) of the group element m
// under the public key h, with the exponent r.
func ElGamalEncrypt(gr Group, h, m, r *big.Int) (c1, c2 *big.Int) {
    return gr.Exp(gr.G, r), gr.Mul(m, gr.Exp(h, r))
}

// ElGamalDecrypt returns c2 / c1^x and true, or nil and false (the symbol
// bot) when c1 or c2 is not in the group.
func ElGamalDecrypt(gr Group, x, c1, c2 *big.Int) (*big.Int, bool) {
    if !gr.In(c1) || !gr.In(c2) {
        return nil, false
    }
    return gr.Mul(c2, gr.Inv(gr.Exp(c1, x))), true
}
```

## Độ an toàn trước tấn công chọn bản rõ

::: theorem thm:dlgc-elgamal (ElGamal và bài toán quyết định)
Cho $\mathrm{Gen}_{\mathbb{G}}$ là một thuật toán sinh nhóm, và xét mã hóa ElGamal trên thuật toán này.

1. Với mỗi kẻ tấn công $\mathcal{A}$ trong trò chơi chọn bản rõ, có một bộ phân biệt $\mathcal{D}$ cho bài toán quyết định, với thời gian bằng thời gian của $\mathcal{A}$ cộng một phép nhân và một bit ngẫu nhiên, sao cho $\mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D}) = \mathrm{Adv}(\mathcal{A})$.
2. Với mỗi bộ phân biệt $\mathcal{D}$, có một kẻ tấn công $\mathcal{A}$, với thời gian bằng thời gian của $\mathcal{D}$ cộng việc chọn một phần tử phân phối đều, sao cho $\mathrm{Adv}(\mathcal{A}) = \frac12 \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D})$.

Vậy mã hóa ElGamal trên $\mathrm{Gen}_{\mathbb{G}}$ an toàn trước tấn công chọn bản rõ khi và chỉ khi giả thiết Diffie-Hellman quyết định đúng với $\mathrm{Gen}_{\mathbb{G}}$.
:::

Kế hoạch của chứng minh có hai bước.

1. Bộ phân biệt của phần 1 dùng bộ ba $(X, Y, Z)$ của mình làm một khóa công khai và một bản mã. Trong thế giới thật, bộ phân biệt chơi đúng trò chơi với $\mathcal{A}$, và trong thế giới ngẫu nhiên, bản mã thách đấu che giấu hoàn toàn $b$ (@fig:dlgc-elgamal).
2. Kẻ tấn công của phần 2 gửi các thông điệp $1$ và một phần tử phân phối đều. Thông điệp thứ nhất cho một bộ ba Diffie-Hellman và thông điệp thứ hai cho một bộ ba phân phối đều, nên một bộ phân biệt phân biệt được hai thông điệp.

::: proof
Bước 1. Bộ phân biệt $\mathcal{D}$ nhận $(\mathbb{G}, q, g)$ và một bộ ba $(X, Y, Z)$. Bộ phân biệt gửi $pk = (\mathbb{G}, q, g, X)$ cho $\mathcal{A}$ và nhận hai thông điệp $m_0, m_1$. Bộ phân biệt rút $b \leftarrow \{0, 1\}$, gửi $c^* = (Y, m_b Z)$, nhận lời đoán $b'$, và trả về 1 nếu $b' = b$ và 0 trong trường hợp còn lại.

Trong thế giới thật, $X = g^u$, $Y = g^v$ và $Z = g^{uv}$ với $u, v$ độc lập và phân phối đều. Khi đó $X$ có phân phối của một khóa công khai của $\mathrm{Gen}$, và $c^* = (g^v, m_b X^v)$ là bản mã của $m_b$ với số mũ phân phối đều $v$. Vậy những gì $\mathcal{A}$ thấy đúng là trò chơi chọn bản rõ, và $\Pr[\mathcal{D} = 1] = \Pr[b' = b]$.

Trong thế giới ngẫu nhiên, $Z$ phân phối đều trên $\mathbb{G}$ và độc lập với $X$, $Y$, $b$ và các lựa chọn ngẫu nhiên của $\mathcal{A}$, nên cũng độc lập với $m_0$ và $m_1$, vì hai thông điệp này chỉ phụ thuộc vào $X$ và các lựa chọn đó. Với một phần tử cố định $m$, ánh xạ $Z \mapsto mZ$ là một song ánh của $\mathbb{G}$, nên $m_b Z$ phân phối đều và độc lập với $b$. Khi đó toàn bộ những gì $\mathcal{A}$ thấy đều độc lập với $b$, và lời đoán $b'$ cũng vậy. Vậy $\Pr[\mathcal{D} = 1] = \Pr[b' = b] = \frac12$. Hiệu của hai xác suất là
$$ \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D}) = \bigl\lvert \Pr[b' = b] - \tfrac12 \bigr\rvert = \mathrm{Adv}(\mathcal{A}) , $$
trong đó $\Pr[b' = b]$ được lấy trong trò chơi chọn bản rõ.

Bước 2. Kẻ tấn công $\mathcal{A}$ nhận $pk = (\mathbb{G}, q, g, X)$ với $X = g^u$. Kẻ tấn công rút $m_1$ phân phối đều trên $\mathbb{G}$, gửi $m_0 = 1$ và $m_1$, và nhận $c^* = (c_1, c_2)$. Kẻ tấn công chạy $\mathcal{D}$ trên $(X, c_1, c_2)$ và trả về $b' = 0$ nếu $\mathcal{D}$ trả về 1, và $b' = 1$ trong trường hợp còn lại.

Nếu $b = 0$, thì $(X, c_1, c_2) = (g^u, g^v, g^{uv})$ với $u, v$ phân phối đều, tức là một bộ ba phân phối đều trong số các bộ ba Diffie-Hellman. Nếu $b = 1$, thì $c_2 = m_1 g^{uv}$, và $m_1$ phân phối đều và độc lập với $u$ và $v$, nên $c_2$ phân phối đều và độc lập với $X$ và $c_1$, tức là ta có một bộ ba phân phối đều. Gọi $p_1$ và $p_0$ là xác suất để $\mathcal{D}$ trả về 1 trong thế giới thật và trong thế giới ngẫu nhiên. Khi đó
$$ \Pr[b' = b] = \tfrac12 p_1 + \tfrac12 (1 - p_0) = \tfrac12 + \tfrac12 (p_1 - p_0) , $$
nên $\mathrm{Adv}(\mathcal{A}) = \frac12 \lvert p_1 - p_0 \rvert = \frac12 \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{D})$.

Hai thông điệp có cùng độ dài, vì mã của mọi phần tử của $\mathbb{G}$ có cùng độ dài. Nếu giả thiết quyết định đúng, phần 1 làm cho lợi thế của mọi $\mathcal{A}$ hiệu quả là không đáng kể. Nếu hệ mã hóa an toàn, phần 2 làm cho lợi thế của mọi $\mathcal{D}$ hiệu quả không vượt quá hai lần một hàm không đáng kể.
:::

::: figure fig:dlgc-elgamal {fig=c9-dlgc-elgamal width=1.0}
Bộ phân biệt của phần 1 của @thm:dlgc-elgamal trong hai thế giới. Trong thế giới thật, bộ ba trở thành một khóa công khai và một bản mã ElGamal, và $\mathcal{D}$ thắng khi và chỉ khi $\mathcal{A}$ thắng. Trong thế giới ngẫu nhiên, phần thứ hai của bản mã thách đấu là một phần tử phân phối đều dù $b$ là gì, và không kẻ tấn công nào đoán được $b$ với xác suất khác $\frac12$.
:::

Định lý cần giả thiết quyết định, và @prop:dlgc-ddh-fails cho thấy vì sao. Trong nhóm đầy đủ $(\mathbb{Z}/p\mathbb{Z})^\times$, ký hiệu Legendre của $m h^r$ là tích của các ký hiệu của $m$ và $h^r$, và các ký hiệu của $h$ và $g^r$ cho biết ký hiệu của $h^r$. Vậy bản mã cho biết ký hiệu của $m$, tức là một bit của thông điệp (@exr:dlgc-elgamal-bit). Trong một nhóm cấp nguyên tố, giả thiết quyết định có thể đúng, và khi đó không bit nào bị lộ.

## Không an toàn trước tấn công chọn bản mã

Một bản mã ElGamal có thể được sửa thành một bản mã của một thông điệp có liên quan. Nếu $(c_1, c_2)$ mã hóa $m$, thì với mỗi $u \in \mathbb{G}$, bản mã
$$ (c_1, u c_2) = (g^r, (um) h^r) $$
mã hóa $um$. Đây là tính chất của @prop:symc-malleable, và tính chất này phá trò chơi chọn bản mã. Kẻ tấn công gửi hai thông điệp khác nhau bất kỳ $m_0, m_1$ và nhận $c^* = (c_1, c_2)$. Kẻ tấn công truy vấn giải mã của $(c_1, g c_2)$, là một bản mã khác bản mã thách đấu và vì vậy là một truy vấn được phép. Câu trả lời là $g m_b$. Kẻ tấn công chia câu trả lời cho $g$, so sánh với $m_0$ và $m_1$, và luôn thắng, với lợi thế $\frac12$. Trong nhóm mẫu, bản mã $(1777, 930 \cdot 4 \bmod 2039) = (1777, 1681)$ được giải mã thành $81 = 4 \cdot 530 \bmod 2039$, và chương trình kiểm tra điều này.

Nhược điểm này không phải là một lỗi của chứng minh. Một hệ mã hóa có các bản mã sửa được một cách có kiểm soát thì không bao giờ an toàn trước tấn công chọn bản mã. @sec:dlgc-cramer-shoup thêm một phép kiểm tra để các bản mã bị sửa không qua được.

## Một biến thể có hàm băm

ElGamal mã hóa các phần tử của nhóm, trong khi các thông điệp là các xâu bit, và ElGamal cần giả thiết quyết định, trong khi một số nhóm hữu ích dường như chỉ thỏa mãn giả thiết tính toán. Một hàm băm giải quyết cả hai vấn đề. Giả sử $H$ ánh xạ các phần tử của nhóm tới các xâu $\ell$ bit. Trong ElGamal có băm, khóa công khai và khóa bí mật như trước, các thông điệp là các xâu $m \in \{0,1\}^\ell$, và
$$ \mathrm{Enc}(pk, m) = \bigl( g^r, H(h^r) \oplus m \bigr), \qquad \mathrm{Dec}(sk, (c_1, c_2)) = H(c_1^x) \oplus c_2 , $$ {#eq:dlgc-hashed-elgamal}
với $\bot$ khi $c_1 \notin \mathbb{G}$. Giờ đây phần tử chung cho một khóa $H(h^r)$ của một đệm dùng một lần.

::: proposition prop:dlgc-hashed-elgamal (ElGamal có băm từ bài toán tính toán)
Cho $H$ là một tiên tri ngẫu nhiên với đầu ra $\ell(\lambda)$ bit (@def:hmsg-random-oracle). Cho $\mathcal{A}$ là một kẻ tấn công trong trò chơi chọn bản rõ đối với @eq:dlgc-hashed-elgamal, hỏi nhiều nhất là $Q$ truy vấn đến $H$. Khi đó có một kẻ tấn công $\mathcal{B}$ cho bài toán tính toán, với thời gian xấp xỉ thời gian của $\mathcal{A}$, sao cho
$$ \mathrm{Adv}(\mathcal{A}) \le Q \cdot \mathrm{Adv}_{\mathrm{CDH}}(\mathcal{B}) . $$
Vậy ElGamal có băm an toàn trước tấn công chọn bản rõ trong mô hình tiên tri ngẫu nhiên nếu giả thiết Diffie-Hellman tính toán đúng.
:::

Ý tưởng của chứng minh dùng hai tính chất của máy tiên tri của @def:hmsg-random-oracle: một giá trị chưa ai hỏi thì không ai biết, và phép quy dẫn thấy các truy vấn. Gọi $Z^* = g^{xr}$ là phần tử chung của bản mã thách đấu, và gọi $E$ là biến cố $\mathcal{A}$ hỏi $H$ tại $Z^*$. Cho đến khi $E$ xảy ra, dãy đệm $H(Z^*)$ là một xâu phân phối đều mà $\mathcal{A}$ chưa từng thấy, nên bản mã thách đấu che giấu hoàn toàn $b$. Trò chơi $G_1$, trong đó bản mã thách đấu dùng một dãy đệm mới phân phối đều, trùng với trò chơi thật $G_0$ cho đến khi $E$ xảy ra. Theo bổ đề về hiệu (@lem:secd-difference), ta có $\lvert \Pr[b' = b \text{ trong } G_0] - \frac12 \rvert \le \Pr[E \text{ trong } G_1]$. Kẻ tấn công $\mathcal{B}$ nhận $(g^x, g^r)$, chạy $G_1$ cho $\mathcal{A}$ với $pk = g^x$ và $c_1 = g^r$, trả lời các truy vấn bằng một bảng, và cuối cùng trả về một truy vấn trong số nhiều nhất là $Q$ truy vấn, chọn theo phân phối đều. Kẻ tấn công $\mathcal{B}$ đúng với xác suất ít nhất là $\Pr[E]/Q$. @exr:dlgc-hashed-elgamal yêu cầu các chi tiết. ElGamal có băm cũng sửa được như ElGamal thuần túy: lật một bit của $c_2$ thì lật cùng bit đó của $m$. Vậy ElGamal có băm cũng không an toàn trước tấn công chọn bản mã.

::: check chk:dlgc-elgamal
Trong nhóm mẫu với $pk = 572$, cặp $(4, 1144)$ là một bản mã ElGamal. Số mũ $r$ nào đã được dùng, và thông điệp là gì? Vì sao bên gửi phải rút một $r$ mới cho mỗi thông điệp?
:::
