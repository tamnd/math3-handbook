---
title: "An toàn trước tấn công chọn bản mã mà không cần tiên tri ngẫu nhiên"
source: content/C9-cryptography/06-discrete-logarithms/05-dlgc-cramer-shoup.md
source_hash: "3176861b"
translator: agent
reviewed_by: ""
---

Mã hóa ElGamal dễ uốn, nên không an toàn trước tấn công chọn bản mã, như @sec:dlgc-elgamal chỉ ra. ElGamal có băm với một tiên tri ngẫu nhiên là một bước tới cách sửa, nhưng một chứng minh có tiên tri ngẫu nhiên không nói gì về một hàm băm thật. Năm 1998, Cramer và Shoup đưa ra hệ mã hóa thực tế đầu tiên an toàn trước tấn công chọn bản mã chỉ với giả thiết quyết định và một hàm băm kháng va chạm [@cramershoup1998]. Hệ này được gọi là **hệ mật Cramer-Shoup**. Mục này chứng minh độ an toàn của một dạng rút gọn của hệ của hai ông trước các truy vấn giải mã trước bản mã thách đấu, và phát biểu kết quả cho hệ đầy đủ.

## Một bằng chứng mà chỉ người giữ khóa kiểm tra được

Vấn đề của ElGamal là bất kỳ ai cũng tạo được một bản mã hợp lệ từ một bản mã cũ mà không cần biết nội dung bên trong. Ý tưởng của Cramer và Shoup là gắn vào mỗi bản mã một bằng chứng rằng bên gửi đã tạo bản mã theo cách trung thực. Bên gửi trung thực dùng hai phần tử sinh $g_1, g_2$ và gửi $u_1 = g_1^r$ và $u_2 = g_2^r$ với cùng một số mũ $r$. Bên nhận kiểm tra được điều này bằng một bí mật mà bên gửi không biết. Bên nhận giữ các số mũ $x_1, x_2$ và công bố $c = g_1^{x_1} g_2^{x_2}$. Bên gửi gắn thêm $v = c^r$, và bên nhận kiểm tra xem $v = u_1^{x_1} u_2^{x_2}$ hay không. Với một cặp trung thực, phép kiểm tra thành công, vì $u_1^{x_1} u_2^{x_2} = (g_1^{x_1} g_2^{x_2})^r = c^r$.

Chỉ người giữ khóa chạy được phép kiểm tra này, và chứng minh dưới đây chỉ ra rằng một cặp không trung thực, với hai số mũ khác nhau, chỉ qua được phép kiểm tra với xác suất $1/q$. Vậy một kẻ tấn công hỏi các phép giải mã không học được từ các câu trả lời điều gì mà kẻ tấn công không tự tính được. Cùng mẹo hai phần tử sinh đó che giấu thông điệp: mặt nạ $u_1^{z_1} u_2^{z_2}$ là một hàm đã biết của $r$ với một cặp trung thực, nhưng phân phối đều với một cặp không trung thực.

## Hệ rút gọn

::: definition def:dlgc-cramer-shoup (Hệ rút gọn của Cramer và Shoup)
Cho $\mathrm{Gen}_{\mathbb{G}}$ là một thuật toán sinh nhóm. Hệ rút gọn của Cramer và Shoup là hệ mã hóa sau.

- Thuật toán $\mathrm{Gen}(1^\lambda)$ chạy $\mathrm{Gen}_{\mathbb{G}}(1^\lambda)$ để lấy $(\mathbb{G}, q, g)$, đặt $g_1 = g$, rút $g_2 \leftarrow \mathbb{G}$ và $x_1, x_2, z_1, z_2 \leftarrow \mathbb{Z}/q\mathbb{Z}$, và tính $c = g_1^{x_1} g_2^{x_2}$ và $h = g_1^{z_1} g_2^{z_2}$. Khóa công khai là $pk = (\mathbb{G}, q, g_1, g_2, c, h)$, và $sk = (x_1, x_2, z_1, z_2)$. Các thông điệp là các phần tử của $\mathbb{G}$.
- Thuật toán $\mathrm{Enc}(pk, m)$ rút $r \leftarrow \mathbb{Z}/q\mathbb{Z}$ và trả về $(u_1, u_2, e, v) = (g_1^r, g_2^r, h^r m, c^r)$.
- Thuật toán $\mathrm{Dec}(sk, (u_1, u_2, e, v))$ trả về $\bot$ nếu một trong bốn phần không thuộc $\mathbb{G}$, hoặc nếu $v \ne u_1^{x_1} u_2^{x_2}$. Trong trường hợp còn lại, thuật toán trả về $e (u_1^{z_1} u_2^{z_2})^{-1}$.
:::

Hệ mã hóa này đúng. Với một bản mã trung thực, phép kiểm tra thành công, như đã chỉ ra ở trên, và $u_1^{z_1} u_2^{z_2} = (g_1^{z_1} g_2^{z_2})^r = h^r$, nên kết quả là $m$. Nếu $z_2 = 0$, các phần $(u_1, e)$ tạo thành một bản mã ElGamal với khóa $h = g_1^{z_1}$. Một bản mã có bốn phần tử, và phép mã hóa tốn bốn phép lũy thừa.

::: algorithm alg:dlgc-cramer-shoup (Hệ rút gọn của Cramer và Shoup)
1. sinh khóa: $(\mathbb{G}, q, g) \leftarrow \mathrm{Gen}_{\mathbb{G}}(1^\lambda)$; $g_1 := g$; $g_2 \leftarrow \mathbb{G}$; $x_1, x_2, z_1, z_2 \leftarrow \mathbb{Z}/q\mathbb{Z}$
2. $\quad$ công bố $c := g_1^{x_1} g_2^{x_2}$ và $h := g_1^{z_1} g_2^{z_2}$; giữ $(x_1, x_2, z_1, z_2)$
3. mã hóa $m \in \mathbb{G}$: $r \leftarrow \mathbb{Z}/q\mathbb{Z}$; trả về $(g_1^r, g_2^r, h^r m, c^r)$
4. giải mã $(u_1, u_2, e, v)$: nếu một phần không thuộc $\mathbb{G}$, trả về $\bot$
5. $\quad$ nếu $v \ne u_1^{x_1} u_2^{x_2}$, trả về $\bot$
6. $\quad$ trả về $e \, (u_1^{z_1} u_2^{z_2})^{-1}$
:::

Chương trình có hệ rút gọn và hệ đầy đủ của @prop:dlgc-cramer-shoup-full ở dưới. Cờ `full` chọn giữa hai hệ.

```go file=examples/C9/dlog/dlog.go region=cramer-shoup
// CSPublic is a public key of Cramer and Shoup. D and S are used only by the
// full scheme: S is the public key of the hash.
type CSPublic struct {
    G1, G2, C, D, H *big.Int
    S               []byte
}

// CSSecret is the matching secret key.
type CSSecret struct {
    X1, X2, Y1, Y2, Z1, Z2 *big.Int
}

// CSCiphertext is (u1, u2, e, v).
type CSCiphertext struct {
    U1, U2, E, V *big.Int
}

// CSKey makes the public key from the secret exponents: c = g1^x1 g2^x2,
// d = g1^y1 g2^y2 and h = g1^z1 g2^z2.
func CSKey(gr Group, g2 *big.Int, sk CSSecret, s []byte) CSPublic {
    two := func(a, b *big.Int) *big.Int { return gr.Mul(gr.Exp(gr.G, a), gr.Exp(g2, b)) }
    return CSPublic{gr.G, g2, two(sk.X1, sk.X2), two(sk.Y1, sk.Y2), two(sk.Z1, sk.Z2), s}
}

// csHash is H^s(u1, u2, e) as a number modulo Q: SHA-256 of the key s and the
// three elements in decimal, reduced modulo Q.
func csHash(gr Group, s []byte, u1, u2, e *big.Int) *big.Int {
    h := sha256.New()
    h.Write(s)
    for _, x := range []*big.Int{u1, u2, e} {
        h.Write([]byte(x.String()))
        h.Write([]byte{0})
    }
    a := new(big.Int).SetBytes(h.Sum(nil))
    return a.Mod(a, gr.Q)
}

// CSEncrypt encrypts the group element m with the exponent r. With full false
// it is the light scheme, with v = c^r; with full true, v = c^r d^(r alpha).
func CSEncrypt(gr Group, pk CSPublic, m, r *big.Int, full bool) CSCiphertext {
    u1, u2 := gr.Exp(pk.G1, r), gr.Exp(pk.G2, r)
    e := gr.Mul(gr.Exp(pk.H, r), m)
    v := gr.Exp(pk.C, r)
    if full {
        ra := new(big.Int).Mul(r, csHash(gr, pk.S, u1, u2, e))
        v = gr.Mul(v, gr.Exp(pk.D, ra))
    }
    return CSCiphertext{u1, u2, e, v}
}

// CSDecrypt checks that the four parts are in the group and that v is right,
// and returns m and true, or nil and false (the symbol bot) when a check fails.
func CSDecrypt(gr Group, pk CSPublic, sk CSSecret, ct CSCiphertext, full bool) (*big.Int, bool) {
    for _, x := range []*big.Int{ct.U1, ct.U2, ct.E, ct.V} {
        if !gr.In(x) {
            return nil, false
        }
    }
    a1, a2 := new(big.Int).Set(sk.X1), new(big.Int).Set(sk.X2)
    if full {
        alpha := csHash(gr, pk.S, ct.U1, ct.U2, ct.E)
        a1.Add(a1, new(big.Int).Mul(sk.Y1, alpha))
        a2.Add(a2, new(big.Int).Mul(sk.Y2, alpha))
    }
    if gr.Mul(gr.Exp(ct.U1, a1), gr.Exp(ct.U2, a2)).Cmp(ct.V) != 0 {
        return nil, false
    }
    mask := gr.Mul(gr.Exp(ct.U1, sk.Z1), gr.Exp(ct.U2, sk.Z2))
    return gr.Mul(ct.E, gr.Inv(mask)), true
}
```

::: example ex:dlgc-cramer-shoup (Hệ rút gọn trong nhóm mẫu)
Trong nhóm mẫu, lấy $g_1 = 4$ và $g_2 = 4^5 \bmod 2039 = 1024$, và khóa bí mật $x_1 = 11$, $x_2 = 22$, $z_1 = 33$, $z_2 = 44$. Khi đó $c = 4^{11} \cdot 1024^{22} \bmod 2039 = 1565$ và $h = 4^{33} \cdot 1024^{44} \bmod 2039 = 681$. Với $m = 530$ và $r = 456$, bên gửi tính
$$ u_1 = 4^{456} \bmod 2039 = 1777, \quad u_2 = 1024^{456} \bmod 2039 = 386, $$
$$ e = 681^{456} \cdot 530 \bmod 2039 = 1969 \cdot 530 \bmod 2039 = 1641, \quad v = 1565^{456} \bmod 2039 = 1016 . $$
Bên nhận tìm được $1777^{11} \cdot 386^{22} \bmod 2039 = 1016 = v$, nên phép kiểm tra thành công. Mặt nạ là $1777^{33} \cdot 386^{44} \bmod 2039 = 1969$, và $1641 \cdot 1969^{-1} \bmod 2039 = 530$. Nếu một kẻ tấn công nhân $u_2$ với $4$, phép kiểm tra đòi $v = 485$ và từ chối bản mã. Nếu kẻ tấn công nhân $e$ với $4$, bản mã $(1777, 386, 447, 1016)$ qua được phép kiểm tra và được giải mã thành $81 = 4 \cdot 530$. Phép thử của chương trình kiểm tra các con số này.
:::

Dòng cuối của ví dụ cho thấy hệ rút gọn vẫn dễ uốn: phép kiểm tra nhìn vào $u_1$, $u_2$ và $v$, và không nhìn vào $e$. Vậy hệ rút gọn không an toàn trước tấn công chọn bản mã theo nghĩa của @def:rsac-pke-security, trong đó các truy vấn sau bản mã thách đấu được phép (@exr:dlgc-light-fails). Hệ rút gọn an toàn theo một nghĩa yếu hơn, khi các truy vấn chỉ được hỏi trước bản mã thách đấu.

::: definition def:dlgc-cca1 (Độ an toàn trước các truy vấn trước bản mã thách đấu)
Một hệ mã hóa khóa công khai an toàn trước các truy vấn trước bản mã thách đấu nếu mỗi kẻ tấn công hiệu quả có lợi thế không đáng kể trong trò chơi sau. Đó là trò chơi chọn bản mã của @def:rsac-pke-security, trừ một điểm: kẻ tấn công $\mathcal{A}$ chỉ được hỏi các phép giải mã trước khi gửi $m_0, m_1$.
:::

Khái niệm yếu hơn này mô tả một bên nhận trả lời các câu hỏi trong một thời gian rồi dừng. Hệ rút gọn đạt được khái niệm này.

::: theorem thm:dlgc-cramer-shoup (Hệ rút gọn an toàn trước các truy vấn trước bản mã thách đấu)
Cho $\mathcal{A}$ là một kẻ tấn công trong trò chơi của @def:dlgc-cca1 đối với hệ rút gọn của Cramer và Shoup, chạy trong thời gian $t$ và hỏi nhiều nhất là $Q$ truy vấn giải mã. Khi đó có một bộ phân biệt $\mathcal{B}$ cho bài toán quyết định của cùng thuật toán sinh nhóm, chạy trong thời gian $t$ cộng $O(Q)$ phép lũy thừa, với
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{B}) + \frac{Q + 1}{q} . $$ {#eq:dlgc-cramer-shoup}
Vậy nếu giả thiết Diffie-Hellman quyết định đúng với $\mathrm{Gen}_{\mathbb{G}}$, thì hệ rút gọn an toàn trước các truy vấn trước bản mã thách đấu.
:::

::: proof
Kế hoạch của chứng minh có ba bước.

1. Bộ phân biệt $\mathcal{B}$ dựng khóa công khai từ bộ ba của mình, giữ toàn bộ khóa bí mật, và đặt bộ ba vào bản mã thách đấu. Khi bộ ba là một bộ ba Diffie-Hellman, kẻ tấn công $\mathcal{A}$ chơi trò chơi thật.
2. Khi bộ ba là ngẫu nhiên, bản mã thách đấu là một bản mã không trung thực. Một truy vấn giải mã với một cặp không trung thực chỉ qua được phép kiểm tra với xác suất $1/q$.
3. Nếu không có truy vấn không trung thực nào qua được phép kiểm tra, bản mã thách đấu che giấu hoàn toàn $b$.

Bước 1. Bộ phân biệt $\mathcal{B}$ nhận $(\mathbb{G}, q, g)$ và một bộ ba $(X, Y, Z) = (g^w, g^r, Z)$, trong đó $Z = g^{wr}$ trong thế giới thứ nhất và $Z = g^{c'}$ với $c'$ phân phối đều trong thế giới thứ hai. Bộ phân biệt đặt $g_1 = g$ và $g_2 = X$, tự rút $x_1, x_2, z_1, z_2 \leftarrow \mathbb{Z}/q\mathbb{Z}$, và gửi cho $\mathcal{A}$ khóa công khai $(\mathbb{G}, q, g_1, g_2, c, h)$ với $c = g_1^{x_1} g_2^{x_2}$ và $h = g_1^{z_1} g_2^{z_2}$. Bộ phân biệt biết toàn bộ khóa bí mật, nên trả lời mỗi truy vấn giải mã theo quy tắc $\mathrm{Dec}$. Khi $\mathcal{A}$ gửi $m_0, m_1$, bộ phân biệt rút $b \leftarrow \{0, 1\}$ và gửi bản mã thách đấu
$$ (u_1, u_2, e, v) = (Y, \; Z, \; Y^{z_1} Z^{z_2} m_b, \; Y^{x_1} Z^{x_2}) . $$
Bộ phân biệt trả về 1 nếu $\mathcal{A}$ trả về $b' = b$, và 0 trong trường hợp còn lại. Phần việc thêm là bốn phép lũy thừa cho khóa, bốn phép lũy thừa cho bản mã thách đấu, và bốn phép lũy thừa cho mỗi truy vấn, tổng cộng là $O(Q)$ phép lũy thừa.

Gọi $P_0$ và $P_1$ là xác suất để $\mathcal{B}$ trả về 1 trong hai thế giới, vậy $\mathrm{Adv}_{\mathrm{DDH}}(\mathcal{B}) = \lvert P_0 - P_1 \rvert$. Trong thế giới thứ nhất, $g_2 = g^w$ phân phối đều trên $\mathbb{G}$, và $Z = g_2^r$, nên bản mã thách đấu là $(g_1^r, g_2^r, h^r m_b, c^r)$ với $r$ phân phối đều, tức là một bản mã trung thực của $m_b$. Khóa và các câu trả lời cũng có phân phối của trò chơi thật. Vậy $P_0$ là xác suất để $b' = b$ trong trò chơi thật, và $\mathrm{Adv}(\mathcal{A}) = \lvert P_0 - \frac12 \rvert$. Vì
$$ \Bigl\lvert P_0 - \tfrac12 \Bigr\rvert \le \lvert P_0 - P_1 \rvert + \Bigl\lvert P_1 - \tfrac12 \Bigr\rvert , $$
ta chỉ còn phải chứng minh $\lvert P_1 - \frac12 \rvert \le (Q + 1)/q$.

Bước 2. Từ đây ta ở trong thế giới thứ hai. Viết mỗi phần tử của $\mathbb{G}$ dưới dạng một lũy thừa của $g_1$. Khi đó $g_2 = g_1^w$, $\log c = x_1 + w x_2$ và $\log h = z_1 + w z_2$, trong đó mọi lôgarit lấy theo cơ số $g_1$ và mọi đẳng thức lấy modulo $q$. Ta gọi một truy vấn $(u_1, u_2, e, v)$ có bốn phần thuộc $\mathbb{G}$ là trung thực nếu $\log u_2 = w \log u_1$, và không trung thực trong trường hợp còn lại. Với một truy vấn trung thực có $\log u_1 = s$,
$$ u_1^{x_1} u_2^{x_2} = g_1^{s(x_1 + w x_2)} = c^s, \qquad u_1^{z_1} u_2^{z_2} = g_1^{s(z_1 + w z_2)} = h^s . $$
Vậy câu trả lời cho một truy vấn trung thực chỉ phụ thuộc vào khóa bí mật qua $c$ và $h$.

Gọi Trò chơi 1 là trò chơi mà $\mathcal{A}$ chơi trong thế giới thứ hai, và gọi Trò chơi 2 là cùng trò chơi đó, trừ một điểm: mỗi truy vấn không trung thực nhận câu trả lời $\bot$. Trò chơi 2 không chạy nhanh được, vì phép kiểm tra cần $w$, nhưng điều đó không quan trọng, vì ta chỉ so sánh các xác suất. Gọi $F$ là biến cố có một truy vấn không trung thực qua được phép kiểm tra $v = u_1^{x_1} u_2^{x_2}$. Hai trò chơi cho cùng các câu trả lời cho đến khi $F$ xảy ra, nên theo @lem:secd-difference, hiệu của các xác suất để $b' = b$ trong hai trò chơi không vượt quá $\Pr[F]$, và $F$ có cùng xác suất trong cả hai trò chơi.

Ta chặn $\Pr[F]$ trong Trò chơi 2. Mọi truy vấn đều đến trước bản mã thách đấu, và $\mathcal{B}$ chỉ dùng $Y$ và $Z$ trong bản mã thách đấu. Trong Trò chơi 2, một truy vấn có một phần ngoài $\mathbb{G}$ và một truy vấn không trung thực nhận $\bot$, và một truy vấn trung thực nhận một câu trả lời chỉ phụ thuộc vào $c$ và $h$. Vậy những gì $\mathcal{A}$ thấy cho tới một truy vấn bất kỳ chỉ phụ thuộc vào $(x_1, x_2)$ qua $\gamma = x_1 + w x_2$. Khi biết những gì $\mathcal{A}$ thấy, cặp $(x_1, x_2)$ phân phối đều trên $q$ nghiệm của $x_1 + w x_2 = \gamma$. Bây giờ lấy một truy vấn không trung thực với $\log u_1 = s$ và $\log u_2 = s_2 \ne w s$. Truy vấn này qua được phép kiểm tra khi và chỉ khi $s x_1 + s_2 x_2 = \log v$. Hệ tuyến tính
$$ x_1 + w x_2 = \gamma, \qquad s x_1 + s_2 x_2 = \log v $$
có định thức $s_2 - w s \ne 0$, nên đúng một trong $q$ nghiệm của phương trình thứ nhất cũng là nghiệm của phương trình thứ hai. Truy vấn qua được với xác suất $1/q$. Có nhiều nhất là $Q$ truy vấn, nên $\Pr[F] \le Q/q$ theo cận hợp.

Bước 3. Bây giờ ta xét bản mã thách đấu trong Trò chơi 2. Trong thế giới thứ hai, $Y = g_1^r$ và $Z = g_1^{c'}$, trong đó $c'$ phân phối đều và độc lập với $w$ và $r$. Gọi $E$ là biến cố $c' = w r$; khi đó $\Pr[E] = 1/q$. Giả sử $E$ không xảy ra. Trước bản mã thách đấu, những gì $\mathcal{A}$ thấy chỉ phụ thuộc vào $(z_1, z_2)$ qua $\eta = z_1 + w z_2$, theo lập luận của Bước 2. Khi biết những gì $\mathcal{A}$ thấy, cặp $(z_1, z_2)$ phân phối đều trên $q$ nghiệm của $z_1 + w z_2 = \eta$, và độc lập với $(x_1, x_2)$. Trong bản mã thách đấu,
$$ e = g_1^{r z_1 + c' z_2} \, m_b, \qquad v = g_1^{r x_1 + c' x_2} . $$
Hệ $z_1 + w z_2 = \eta$, $r z_1 + c' z_2 = k$ có định thức $c' - w r \ne 0$. Vậy khi $(z_1, z_2)$ chạy qua các nghiệm của phương trình thứ nhất, biểu thức $r z_1 + c' z_2$ nhận mỗi giá trị $k$ trong $\mathbb{Z}/q\mathbb{Z}$ đúng một lần. Do đó $g_1^{r z_1 + c' z_2}$ phân phối đều trên $\mathbb{G}$ và độc lập với những gì $\mathcal{A}$ đã thấy, với $v$ và với $b$. Khi đó $e$ phân phối đều với $b = 0$ và với $b = 1$, và không có truy vấn nào sau bản mã thách đấu. Vậy toàn bộ những gì $\mathcal{A}$ thấy độc lập với $b$, và $\Pr[b' = b \mid \text{không có } E] = \frac12$ trong Trò chơi 2.

Bây giờ ta ghép các bước lại. Ký hiệu $p_1$ và $p_2$ là xác suất để $b' = b$ trong Trò chơi 1 và Trò chơi 2. Khi đó $p_1 = P_1$, và
$$ \Bigl\lvert p_2 - \tfrac12 \Bigr\rvert = \Pr[E] \, \Bigl\lvert \Pr[b' = b \mid E] - \tfrac12 \Bigr\rvert \le \frac{1}{2q} . $$
Cùng với Bước 2,
$$ \Bigl\lvert P_1 - \tfrac12 \Bigr\rvert \le \lvert p_1 - p_2 \rvert + \Bigl\lvert p_2 - \tfrac12 \Bigr\rvert \le \frac{Q}{q} + \frac{1}{2q} \le \frac{Q + 1}{q} . $$
Cùng với Bước 1, điều này cho @eq:dlgc-cramer-shoup. Nếu giả thiết đúng, số hạng thứ nhất không đáng kể, và $(Q + 1)/q$ không đáng kể vì $Q$ là đa thức theo $\lambda$ và $q \ge 2^{\lambda - 1}$.
:::

Chứng minh không bao giờ đòi $\mathcal{B}$ trả lời một truy vấn mà bộ phân biệt không trả lời được, vì $\mathcal{B}$ có toàn bộ khóa bí mật. Đây là điểm mới của phương pháp. Trong chứng minh cho ElGamal, phép quy dẫn không biết khóa bí mật nào, nên không giải mã được. Ở đây phép quy dẫn giải mã được, và giả thiết quyết định chỉ được dùng cho bản mã thách đấu. Cái giá phải trả là bản mã thách đấu không phải là một bản mã trung thực trong thế giới thứ hai, và Bước 2 phải chỉ ra rằng bản mã này không giúp gì cho $\mathcal{A}$. Khi có các truy vấn sau bản mã thách đấu, Bước 2 không còn đúng: kẻ tấn công $\mathcal{A}$ có thể gửi bản mã thách đấu đã sửa của @ex:dlgc-cramer-shoup, có cặp không trung thực của bản mã thách đấu và qua được phép kiểm tra.

## Hệ đầy đủ

Hệ đầy đủ lấp khoảng trống này. Hệ đầy đủ thêm vào phép kiểm tra một giá trị phụ thuộc vào cả $u_1$, $u_2$ và $e$, để một bản mã đã sửa cần một giá trị kiểm tra mới. Cho $(\mathrm{Gen}_H, H)$ là một hàm băm có khóa với các giá trị trong $\mathbb{Z}/q\mathbb{Z}$, kháng va chạm theo nghĩa của @def:hmsg-collision-resistant. Phép sinh khóa còn rút $y_1, y_2 \leftarrow \mathbb{Z}/q\mathbb{Z}$ và một khóa băm $s \leftarrow \mathrm{Gen}_H(1^\lambda)$, và công bố $d = g_1^{y_1} g_2^{y_2}$ và $s$. Phép mã hóa tính $u_1, u_2, e$ như trước, rồi $\alpha = H^s(u_1, u_2, e)$ và
$$ v = c^r d^{r \alpha} . $$ {#eq:dlgc-cramer-shoup-full}
Phép giải mã tính $\alpha$ theo cùng cách và kiểm tra xem $v = u_1^{x_1 + y_1 \alpha} u_2^{x_2 + y_2 \alpha}$ hay không, với cùng các phép kiểm tra tính thuộc nhóm. Với một bản mã trung thực, phép kiểm tra thành công, vì $u_1^{x_1 + y_1 \alpha} u_2^{x_2 + y_2 \alpha} = c^r d^{r \alpha}$.

::: proposition prop:dlgc-cramer-shoup-full (Hệ đầy đủ an toàn trước tấn công chọn bản mã)
Nếu giả thiết Diffie-Hellman quyết định đúng với $\mathrm{Gen}_{\mathbb{G}}$ và hàm băm kháng va chạm, thì hệ đầy đủ của Cramer và Shoup an toàn trước tấn công chọn bản mã theo nghĩa của @def:rsac-pke-security.
:::

Ở đây ta không chứng minh mệnh đề này; chứng minh là @exr:dlgc-cramer-shoup-full, và bản gốc là [@cramershoup1998, Định lý 1]. Bài báo đó chỉ cần một tính chất của hàm băm yếu hơn tính kháng va chạm. Chứng minh đi theo ba bước ở trên. Trường hợp mới là một truy vấn sau bản mã thách đấu và khác bản mã thách đấu. Nếu truy vấn có cùng $(u_1, u_2, e)$, thì giá trị $v$ đúng trùng với giá trị trong bản mã thách đấu. Vậy một $v$ khác bị từ chối, còn nếu $v$ cũng trùng thì truy vấn chính là bản mã thách đấu, một truy vấn bị cấm. Nếu truy vấn có $(u_1, u_2, e)$ khác với bản mã thách đấu nhưng có cùng $\alpha$, thì truy vấn cho một va chạm của $H^s$. Trong trường hợp còn lại, phép kiểm tra của một truy vấn không trung thực liên quan đến bốn số mũ $x_1, x_2, y_1, y_2$. Những gì $\mathcal{A}$ thấy, giờ đây gồm cả bản mã thách đấu, chỉ cố định ba dạng tuyến tính của bốn số mũ này, và truy vấn thêm một dạng thứ tư độc lập. Vậy, ngoài các biến cố có xác suất nhỏ, truy vấn lại chỉ qua được với xác suất gần $1/q$. Chương trình kiểm tra trường hợp cuối này trên một ví dụ: bản mã đã sửa với $e g_1$ mà hệ rút gọn chấp nhận thì bị hệ đầy đủ từ chối, vì giá trị $\alpha$ của bản mã đó khác.

Hệ mã hóa có một cái giá: một bản mã có bốn phần tử thay cho hai, và phép giải mã cần bốn phép lũy thừa thay cho một, chưa kể các phép kiểm tra tính thuộc nhóm. Trong thực tế, phép mã hóa bằng khóa công khai chỉ mang một khóa ngắn, nên chi phí này chỉ phải trả một lần cho mỗi thông điệp.

::: check chk:dlgc-cramer-shoup
Trong @ex:dlgc-cramer-shoup, vì sao bên nhận từ chối bản mã có $u_2$ được thay bằng $4 u_2$ nhưng chấp nhận bản mã có $e$ được thay bằng $4 e$? Trong chứng minh của @thm:dlgc-cramer-shoup, bản mã nào trong hai bản mã này là không trung thực?
:::
