---
title: "Chữ ký ngắn từ cặp ghép"
source: content/C9-cryptography/08-digital-signatures/07-dsig-bls.md
source_hash: "78f3ae34"
translator: agent
reviewed_by: ""
---

Một chữ ký Schnorr là một cặp $(R, s)$, và một chữ ký RSA là một số dài bằng $N$. Boneh, Lynn và Shacham đã tìm ra một chữ ký chỉ là một phần tử của một nhóm [@bls2004]. Phép kiểm tra của chữ ký này cần một cặp ghép, là công cụ của Mục 7.6. Phép kiểm tra này còn kiểm tra được nhiều chữ ký cùng một lúc, sau khi các chữ ký được cộng lại thành một.

## Cặp ghép và lược đồ

Ta viết các nhóm theo lối nhân, như trong Chương 6. Cho $\mathbb{G}$ là một nhóm có cấp nguyên tố $q$ với một phần tử sinh $g$. Một cặp ghép đối xứng trên $\mathbb{G}$ là một ánh xạ hiệu quả $\hat e \colon \mathbb{G} \times \mathbb{G} \to \mathbb{G}_T$ vào một nhóm $\mathbb{G}_T$ cấp $q$ với hai tính chất sau.

1. Ánh xạ là song tuyến tính: $\hat e(u^a, v^b) = \hat e(u, v)^{ab}$ với mọi $u, v \in \mathbb{G}$ và mọi số nguyên $a, b$.
2. Ánh xạ là không suy biến: $\hat e(g, g) \ne 1$.

Mục 7.6 dựng một cặp ghép như vậy từ cặp ghép Weil và một ánh xạ biến dạng trên một đường cong siêu kỳ dị (@prop:eccp-modified-pairing). Hai kết quả sau suy ra từ các tính chất trên. Thứ nhất, phần tử $\hat e(g, g)$ có cấp $q$, vì $q$ là số nguyên tố. Vậy với $v = g^b \ne 1$, ánh xạ $u \mapsto \hat e(u, v)$ là đơn ánh: nếu $u = g^a$ và $\hat e(u, v) = \hat e(g, g)^{ab} = 1$, thì $q$ chia hết $ab$, do đó chia hết $a$, và $u = 1$. Thứ hai, bài toán quyết định của @def:dlgc-ddh là dễ trong $\mathbb{G}$: bộ ba $(g^a, g^b, g^c)$ có $c \equiv ab$ khi và chỉ khi $\hat e(g^a, g^b) = \hat e(g^c, g)$. Bài toán tính toán của @def:dlgc-cdh vẫn có thể khó, và lược đồ dựa trên bài toán này.

::: definition def:dsig-bls (Chữ ký BLS)
Cho $\mathrm{Gen}_{\hat e}$ trả về $(\mathbb{G}, q, g, \hat e)$ với một cặp ghép đối xứng, và cho $H$ là một hàm từ $\{0,1\}^*$ vào $\mathbb{G}$. Lược đồ **chữ ký BLS** có các thuật toán sau.

1. Thuật toán $\mathrm{Gen}$ lấy một $x \in \mathbb{Z}/q\mathbb{Z}$ phân phối đều và trả về $pk = g^x$ và $sk = x$.
2. Thuật toán ký là $\mathrm{Sign}_{sk}(m) = H(m)^x$.
3. Thuật toán kiểm tra cho $\mathrm{Vrfy}_{pk}(m, \sigma) = 1$ khi và chỉ khi $\hat e(\sigma, g) = \hat e(H(m), pk)$.
:::

Theo tính song tuyến tính, lược đồ là đúng: $\hat e(H(m)^x, g) = \hat e(H(m), g)^x = \hat e(H(m), g^x)$. Theo kết quả thứ nhất ở trên, ánh xạ $u \mapsto \hat e(u, g)$ là đơn ánh, nên $H(m)^x$ là chữ ký hợp lệ duy nhất trên $m$. Một lược đồ có chữ ký duy nhất mà không thể giả mạo thì cũng không thể giả mạo theo dạng mạnh của @def:dsig-unforgeable, vì không tồn tại một chữ ký hợp lệ mới trên một thông điệp cũ.

::: theorem thm:dsig-bls (Chữ ký BLS là không thể giả mạo)
Cho $H$ là một tiên tri ngẫu nhiên với các giá trị phân phối đều trong $\mathbb{G}$. Cho $\mathcal{A}$ là một kẻ tấn công chống lại lược đồ của @def:dsig-bls, hỏi nhiều nhất là $q_H$ truy vấn băm và $q_S$ truy vấn ký, và đặt $Q = q_H + q_S + 1$. Khi đó có một thuật toán $\mathcal{B}$ cho bài toán Diffie-Hellman tính toán trong $\mathbb{G}$, chạy $\mathcal{A}$ một lần và tính nhiều nhất là $2Q$ lũy thừa trong $\mathbb{G}$, với
$$ \mathrm{Adv}_{\mathrm{BLS}}(\mathcal{A}) \le Q \cdot \mathrm{Adv}_{\mathrm{CDH}}(\mathcal{B}) . $$ {#eq:dsig-bls}
:::

::: proof
Chứng minh theo kế hoạch của @thm:dsig-fdh. Đưa $\mathcal{A}$ về dạng chuẩn $\mathcal{A}'$ của chứng minh đó: thuật toán $\mathcal{A}'$ hỏi nhiều nhất là $Q$ truy vấn băm khác nhau $m_1, m_2, \ldots$, và hỏi $H(m)$ trước một truy vấn ký trên $m$ và trước khi trả về kết quả. Thuật toán $\mathcal{B}$ nhận $(g, g^a, g^b)$. Thuật toán này lấy $j$ theo phân phối đều từ $\{1, \ldots, Q\}$ và chạy $\mathcal{A}'$ trên $pk = g^a$.

1. Với truy vấn băm $m_i$ với $i \ne j$, thuật toán $\mathcal{B}$ lấy một $r_i \in \mathbb{Z}/q\mathbb{Z}$ phân phối đều và trả lời $g^{r_i}$. Với $m_j$, thuật toán $\mathcal{B}$ trả lời $g^b$.
2. Với một truy vấn ký trên $m_i$ với $i \ne j$, thuật toán $\mathcal{B}$ trả lời $(g^a)^{r_i}$. Với một truy vấn ký trên $m_j$, thuật toán $\mathcal{B}$ dừng lại và thất bại.
3. Nếu $\mathcal{A}'$ trả về $(m_j, \sigma^*)$, thì $\mathcal{B}$ trả về $\sigma^*$.

Khóa $g^a$ có phân phối của một khóa thật. Các giá trị băm $g^{r_i}$ và $g^b$ độc lập và phân phối đều trong $\mathbb{G}$, vì $g$ sinh ra $\mathbb{G}$. Các câu trả lời ký đều đúng: $(g^a)^{r_i} = (g^{r_i})^a = H(m_i)^a$. Vậy cho đến khi $\mathcal{B}$ dừng lại, $\mathcal{A}'$ thấy trò chơi thật, và không điều gì mà $\mathcal{A}'$ thấy phụ thuộc vào $j$. Như trong chứng minh của @thm:dsig-fdh, xác suất để $\mathcal{A}'$ thắng với $m^* = m_j$ là $\mathrm{Adv}_{\mathrm{BLS}}(\mathcal{A})/Q$, và khi đó $\mathcal{B}$ đã không dừng lại. Trong trường hợp này $\hat e(\sigma^*, g) = \hat e(g^b, g^a) = \hat e(g^{ab}, g)$, và vì $u \mapsto \hat e(u, g)$ là đơn ánh, ta có $\sigma^* = g^{ab}$. Mỗi truy vấn băm và mỗi truy vấn ký tốn của $\mathcal{B}$ nhiều nhất là một lũy thừa.
:::

Ở đây không có số hạng sai số, khác với @eq:dsig-fdh, vì mọi phần tử của $\mathbb{G}$ đều là một lũy thừa của $g$. Phần mất mát $Q$ có thể được giảm xuống khoảng $q_S$ bằng phương pháp của Coron, như với băm toàn miền [@bonehshoup2023, Mục 15.5.1].

Định lý cần một hàm băm vào $\mathbb{G}$ mà không ai biết lôgarit của các giá trị băm. Nếu $H(m) = g^{h(m)}$ với một hàm $h$ mà ai cũng tính được, thì ai cũng tính được $pk^{h(m)} = (g^{h(m)})^x = H(m)^x$, là chữ ký trên $m$. Các lược đồ thực tế biến một giá trị băm thành một điểm của đường cong bằng một phương pháp không cho ra lôgarit nào. Ví dụ đồ chơi dưới đây dùng $H(m) = h(m) P_0$ chỉ để giữ cho các con số nhỏ, và các chữ ký của ví dụ này có thể bị giả mạo theo cách đó.

## Nhiều chữ ký, một phép kiểm tra

Giả sử $n$ người ký có các khóa $pk_i = g^{x_i}$, và gọi $\sigma_i$ là một chữ ký của người ký $i$ trên thông điệp $m_i$. Bất kỳ ai cũng có thể nhân các chữ ký thành một phần tử $\sigma = \sigma_1 \cdots \sigma_n$, không cần khóa bí mật và rất lâu sau khi ký. Tích này là một **chữ ký gộp**. Điều này có ích cho một chuỗi chứng chỉ, khi các chữ ký của chuỗi trở thành một chữ ký [@bonehshoup2023, Mục 15.5.2].

::: proposition prop:dsig-aggregate (Chữ ký gộp)
Cho $\sigma_1, \ldots, \sigma_n$ là các chữ ký BLS hợp lệ trên $m_1, \ldots, m_n$ dưới $pk_1, \ldots, pk_n$, và đặt $\sigma = \sigma_1 \cdots \sigma_n$. Khi đó
$$ \hat e(\sigma, g) = \prod_{i=1}^n \hat e(H(m_i), pk_i) , $$ {#eq:dsig-aggregate}
và $\sigma$ là phần tử duy nhất của $\mathbb{G}$ thỏa mãn @eq:dsig-aggregate.
:::

Chứng minh là @exr:dsig-aggregate. Phép kiểm tra @eq:dsig-aggregate tốn $n + 1$ cặp ghép thay vì $2n$, và chữ ký gộp $\sigma$ ngắn bằng một chữ ký. @alg:dsig-bls tập hợp các thuật toán.

::: algorithm alg:dsig-bls (Chữ ký BLS và chữ ký gộp của chúng)
Đầu vào: $(\mathbb{G}, q, g, \hat e)$ và một hàm băm $H$ vào $\mathbb{G}$.

1. $\mathrm{Gen}$: lấy $x \leftarrow \mathbb{Z}/q\mathbb{Z}$; trả về $pk = g^x$, $sk = x$
2. $\mathrm{Sign}(x, m)$: trả về $\sigma = H(m)^x$
3. $\mathrm{Vrfy}(pk, m, \sigma)$: trả về 1 nếu $\hat e(\sigma, g) = \hat e(H(m), pk)$, ngược lại trả về 0
4. $\mathrm{Agg}(\sigma_1, \ldots, \sigma_n)$: trả về $\sigma = \sigma_1 \cdots \sigma_n$
5. $\mathrm{AggVrfy}((pk_i, m_i)_{i \le n}, \sigma)$:
6. $\quad$ trả về 1 nếu $\hat e(\sigma, g) = \prod_{i} \hat e(H(m_i), pk_i)$, ngược lại trả về 0
:::

::: example ex:dsig-bls-toy (Hai chữ ký trên nhóm cấp 17)
Trên một đường cong, ta viết luật nhóm theo lối cộng, nên $g^x$ trở thành $x P_0$ và tích của các chữ ký trở thành một tổng. Lấy đường cong $y^2 = x^3 + x$ trên $\mathbb{F}_{1019}$, có 1020 điểm, và điểm $P_0 = (568, 136)$ cấp $17$. Cặp ghép là $\hat e(P, Q) = e_{17}(P, \phi(Q))$, trong đó $e_{17}$ là cặp ghép Weil (@def:isog-weil-pairing) và $\phi(x, y) = (-x, iy)$, với các giá trị trong $\mathbb{F}_{1019^2} = \mathbb{F}_{1019}(i)$ và $i^2 = -1$. Theo một lần chạy chương trình, $z = \hat e(P_0, P_0) = 498 + 885i$, và $z^{17} = 1$.

Người ký 1 có $x_1 = 3$ và $pk_1 = 3P_0 = (672, 683)$. Người ký 2 có $x_2 = 10$ và $pk_2 = 10P_0 = (115, 547)$. Hàm băm đồ chơi là $H(m) = h(m) P_0$ với $h(m) = \mathrm{SHA256}(m) \bmod 17$. Khi đó $h(\texttt{buy}) = 7$ và $h(\texttt{sell}) = 11$, nên
$$ \sigma_1 = 3 \cdot 7 P_0 = 4P_0 = (493, 621), \qquad \sigma_2 = 10 \cdot 11 P_0 = 8P_0 = (406, 115) . $$
Chữ ký gộp là $\sigma = \sigma_1 + \sigma_2 = 12P_0 = (969, 464)$. Phép kiểm tra của @eq:dsig-aggregate là
$$ \hat e(\sigma, P_0) = 130 + 960i = (789 + 947i)(842 + 512i) = \hat e(H(\texttt{buy}), pk_1) \, \hat e(H(\texttt{sell}), pk_2) . $$
Viết theo $z$, cả hai vế đều bằng $z^{12}$, vì $21 + 110 = 131 \equiv 12 \pmod{17}$. @fig:dsig-aggregate cho thấy hai chữ ký và phép kiểm tra duy nhất.
:::

::: figure fig:dsig-aggregate {fig=c9-dsig-aggregate width=0.86}
Hai chữ ký BLS trên nhóm cấp 17 trở thành một điểm, và một phép kiểm tra với ba cặp ghép kiểm tra cả hai chữ ký. Các con số là các con số của @ex:dsig-bls-toy.
:::

## Một khóa gian lận

Giả sử cả $n$ người ký đều ký cùng một thông điệp $m$. Khi đó @eq:dsig-aggregate trở thành $\hat e(\sigma, g) = \hat e(H(m), pk_1 \cdots pk_n)$, với hai cặp ghép cho mọi $n$. Ở đây, nếu một kẻ tấn công $E$ chọn khóa của mình sau khi thấy khóa $pk_A$ của người ký $A$, thì $E$ có thể gian lận. Kẻ tấn công $E$ lấy $t$ và công bố khóa gian lận $pk_E = g^t \, pk_A^{-1}$. Kẻ tấn công $E$ không biết khóa bí mật của $pk_E$. Nhưng với mọi thông điệp $m$, phần tử $\sigma = H(m)^t$ thỏa mãn
$$ \hat e(H(m)^t, g) = \hat e(H(m), g^t) = \hat e(H(m), pk_A \, pk_E) . $$
Vậy $\sigma$ được chấp nhận như một chữ ký gộp của các chữ ký của $A$ và $E$ trên $m$, trong khi $A$ không ký gì cả [@bonehshoup2023, Mục 15.5.2.1].

Có hai cách sửa thông dụng [@bonehshoup2023, Mục 15.5.3]. Trong cách thứ nhất, mỗi người ký ký cặp $(pk, m)$ thay vì $m$. Khi đó những người ký băm các đầu vào khác nhau, và tích của các khóa không còn xuất hiện trong phép kiểm tra. Trong cách thứ hai, mỗi khóa công khai đi kèm một bằng chứng sở hữu khóa: chữ ký $H'(pk)^x$ trên chính khóa đó, với một hàm băm thứ hai $H'$ được tách khỏi $H$ như trong @pit:hmsg-domains. Kẻ tấn công không thể tạo bằng chứng này cho $pk_E$, vì kẻ tấn công không biết khóa bí mật. @exr:dsig-rogue-key yêu cầu các chi tiết. Mã Go dưới đây làm việc trên nhóm đồ chơi, và các phép thử của mã kiểm tra ví dụ, tổng của tám chữ ký, và khóa gian lận.

Cặp ghép và lược đồ như sau; các phép tính trong $\mathbb{F}_{1019^2}$, các điểm và các hàm Miller nằm trong cùng tệp.

```go file=examples/C9/signatures/bls.go region=bls
// Pair returns e(P, Q) = e_17(P, distort(Q)) = -f_{17,P}(Q')/f_{17,Q'}(P),
// with Q' = distort(Q), for P and Q in the group generated by P0.
func Pair(P, Q BPoint) Fp2 {
    if P.Inf || Q.Inf {
        return Fp2{1, 0}
    }
    Qd := distort(Q)
    e := millerF(blsN, P, Qd).mul(millerF(blsN, Qd, P).inv())
    return f2(0, 0).sub(e) // the sign (-1)^n with n = 17
}

// BlsHash is a toy hash to the group: (SHA-256(m) mod 17) P0. Its values
// have known logarithms, so it is not a random oracle into the group.
func BlsHash(m []byte) BPoint {
    h := sha256.Sum256(m)
    r := 0
    for _, b := range h {
        r = (r*256 + int(b)) % blsN
    }
    return BMul(r, P0)
}

// BlsPublic returns the public key x P0 of the secret key x.
func BlsPublic(x int) BPoint { return BMul(x, P0) }

// BlsSign returns the signature x H(m).
func BlsSign(x int, m []byte) BPoint { return BMul(x, BlsHash(m)) }

// BlsVerify checks e(sigma, P0) = e(H(m), pk).
func BlsVerify(pk BPoint, m []byte, sigma BPoint) bool {
    return Pair(sigma, P0).equal(Pair(BlsHash(m), pk))
}

// BlsAggregate adds the signatures.
func BlsAggregate(sigs []BPoint) BPoint {
    s := BPoint{Inf: true}
    for _, x := range sigs {
        s = BAdd(s, x)
    }
    return s
}

// BlsAggregateVerify checks e(sigma, P0) = prod_i e(H(m_i), pk_i).
func BlsAggregateVerify(pks []BPoint, msgs [][]byte, sigma BPoint) bool {
    rhs := Fp2{1, 0}
    for i := range pks {
        rhs = rhs.mul(Pair(BlsHash(msgs[i]), pks[i]))
    }
    return Pair(sigma, P0).equal(rhs)
}
```

::: check chk:dsig-bls
1. Trong @ex:dsig-bls-toy, hãy viết $\hat e(\sigma_1, P_0)$ và $\hat e(H(\texttt{buy}), pk_1)$ dưới dạng các lũy thừa của $z$ và kiểm tra rằng hai giá trị này bằng nhau.
2. Vì sao tính không thể giả mạo của chữ ký BLS cho ngay dạng mạnh của tính không thể giả mạo mà không tốn thêm gì?
3. Với hàm băm đồ chơi của @ex:dsig-bls-toy, làm thế nào để bất kỳ ai cũng tính được chữ ký của người ký 1 trên một thông điệp mới $m$?
:::
