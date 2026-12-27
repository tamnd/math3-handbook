---
title: "Chứng minh không cần cuộc trao đổi"
source: content/C9-cryptography/09-zero-knowledge/06-zkpf-fiat-shamir.md
source_hash: "1f85ad1a"
translator: agent
reviewed_by: ""
---

Một chứng minh của các mục trước là một cuộc trao đổi, và nó chỉ thuyết phục bên kiểm chứng đã tham gia. Một người nghe không phân biệt được các câu thách đấu là ngẫu nhiên hay đã được thỏa thuận từ trước. Ta thường muốn một chứng minh mà bất kỳ ai cũng kiểm tra được về sau, chẳng hạn một chứng minh đi kèm một lá phiếu. Fiat và Shamir [@fiatshamir1987] thay bên kiểm chứng bằng một hàm băm. Mục này chứng minh rằng ý tưởng đó đúng trong mô hình tiên tri ngẫu nhiên, và cho thấy những gì phải đưa vào hàm băm.

## Phép biến đổi

Cho $(\mathcal{P}, \mathcal{V})$ là một giao thức Sigma cho một quan hệ $R$, và cho $H$ là một hàm băm có các giá trị là các câu thách đấu. **Phép biến đổi Fiat-Shamir** làm ra một chứng minh $\pi = (a, z)$ trong một lượt. Bên chứng minh tính thông điệp đầu $a$ của nó, đặt
$$ e = H(x, a) , $$ {#eq:zkpf-fiat-shamir}
và tính câu trả lời $z$ cho $e$. Bên kiểm chứng tính $e$ theo @eq:zkpf-fiat-shamir và kiểm tra bản ghi $(a, e, z)$. Hàm băm đóng vai bên kiểm chứng trung thực: giá trị của nó trông ngẫu nhiên, và bên chứng minh chỉ hỏi được giá trị này sau khi $a$ đã cố định. Chữ ký Schnorr (@def:dsig-schnorr) là phép biến đổi này với thông điệp $m$ trong hàm băm, $e = H(R, m)$. Chữ ký bỏ mệnh đề $y$ ra ngoài, vì mệnh đề này được cố định cùng với khóa.

Để chứng minh được điều gì, ta dùng mô hình tiên tri ngẫu nhiên của Chương 4 (@def:hmsg-random-oracle). Mọi bên đều có thể truy vấn cùng một máy tiên tri ngẫu nhiên $H$, và một phép quy dẫn có thể quan sát các truy vấn và đặt trước câu trả lời của máy tiên tri. Gọi $L$ là tập các mệnh đề $x$ có một nhân chứng.

::: definition def:zkpf-nizk (Chứng minh không tiết lộ tri thức không tương tác)
Một chứng minh không tiết lộ tri thức không tương tác cho $R$ trong mô hình tiên tri ngẫu nhiên là một cặp thuật toán hiệu quả có quyền truy cập tới $H$. Thuật toán $\mathrm{Prove}^H(x, w)$ xuất ra một xâu $\pi$, và $\mathrm{Verify}^H(x, \pi)$ xuất ra chấp nhận hoặc bác bỏ. Cặp này có ba tính chất.

1. Tính đầy đủ: với $(x, w) \in R$, $\mathrm{Verify}^H(x, \mathrm{Prove}^H(x, w))$ chấp nhận.
2. Tính đúng đắn với sai số $\varepsilon(Q)$: mọi thuật toán có nhiều nhất là $Q$ truy vấn tới $H$, không có giới hạn nào cho thời gian của nó, xuất ra một cặp $(x, \pi)$ với $x \notin L$ và $\mathrm{Verify}^H(x, \pi) = \text{chấp nhận}$ với xác suất không vượt quá $\varepsilon(Q)$.
3. Tính không tiết lộ tri thức: có một thuật toán hiệu quả $\mathcal{S}$, gọi là bộ mô phỏng, trả lời các truy vấn tới $H$ và các yêu cầu chứng minh, và giữ một trạng thái. Cho $\mathcal{D}$ là một thuật toán hiệu quả. Trong thế giới thật, $\mathcal{D}$ truy vấn hàm $H$ thật, và mỗi yêu cầu $(x, w) \in R$ nhận $\mathrm{Prove}^H(x, w)$. Trong thế giới mô phỏng, $\mathcal{S}$ trả lời cả hai loại truy vấn, và nó chỉ nhận $x$ của mỗi yêu cầu. Hai xác suất để $\mathcal{D}$ xuất ra 1 khác nhau một lượng không đáng kể.
:::

Bộ mô phỏng trả lời các truy vấn băm, nên nó có thể đặt trước câu trả lời của máy tiên tri $H$. Đây là sức mạnh thay cho việc tua lại. Sức mạnh này không phá tính đúng đắn, vì tính đúng đắn nói về máy tiên tri thật, và một bên chứng minh không thể đặt trước câu trả lời của máy tiên tri đó.

## Tính đúng đắn và phép mô phỏng

::: theorem thm:zkpf-fiat-shamir (Phép biến đổi Fiat-Shamir)
Cho $(\mathcal{P}, \mathcal{V})$ là một giao thức Sigma cho $R$ với tập thách đấu $\mathcal{C} = \{0, 1\}^\ell$. Giả sử mỗi thông điệp đầu của bên chứng minh trung thực nhận mỗi giá trị với xác suất không vượt quá $2^{-\beta}$. Cho $H$ là một máy tiên tri ngẫu nhiên có đầu ra $\ell$ bit. Khi đó phép biến đổi Fiat-Shamir của giao thức có ba tính chất.

1. Phép biến đổi có tính đầy đủ.
2. Phép biến đổi có tính đúng đắn với sai số $\varepsilon(Q) = (Q + 1)/2^\ell$.
3. Có một bộ mô phỏng sao cho một bộ phân biệt có $Q$ truy vấn tới $H$ và $Q_P$ yêu cầu có lợi thế không vượt quá $Q_P (Q + Q_P)/2^\beta$.
:::

Khi $\ell$ và $\beta$ tăng tuyến tính theo $\lambda$ và $\mathcal{D}$ hiệu quả, cả hai cận đều không đáng kể. Vậy phép biến đổi cho một chứng minh không tiết lộ tri thức không tương tác. Với giao thức của Schnorr, $a = g^k$ có phân phối đều trong nhóm, nên $2^\beta = q$, và các câu thách đấu $\ell$ bit cần $2^\ell \le q$.

::: proof
Tính đầy đủ đúng vì một bản ghi trung thực được chấp nhận với mọi câu thách đấu.

Về tính đúng đắn, cố định $x \notin L$ và một thông điệp đầu $a$. Nhiều nhất là một $e \in \mathcal{C}$ có câu trả lời $z$ làm cho $(a, e, z)$ được chấp nhận. Theo tính đúng đắn đặc biệt, hai câu thách đấu như vậy sẽ cho ta một nhân chứng của $x$, nhưng $x$ không có nhân chứng nào. Giả sử $\mathcal{A}$ làm nhiều nhất là $Q$ truy vấn và xuất ra $(x, (a, z))$. Ta sửa thuật toán này để nó truy vấn $H(x, a)$ trước khi xuất ra, nếu nó chưa làm vậy. Việc này thêm nhiều nhất là một truy vấn. Bây giờ $\mathcal{A}$ chỉ thắng nếu một truy vấn $(x, a)$ nào đó với $x \notin L$ nhận đúng câu thách đấu tốt duy nhất của $(x, a)$, nếu có câu thách đấu đó. Câu trả lời cho một truy vấn mới có phân phối đều trong $\mathcal{C}$ và độc lập với truy vấn, nên với mỗi truy vấn, biến cố này có xác suất không vượt quá $2^{-\ell}$. Cận hợp (@thm:union-bound) trên $Q + 1$ truy vấn cho khẳng định.

Về tính không tiết lộ tri thức, $\mathcal{S}$ giữ một bảng các giá trị của $H$ mà nó đã đưa ra. Một truy vấn $H$ nhận giá trị trong bảng, hoặc một giá trị mới có phân phối đều, và giá trị này sau đó được ghi vào bảng. Một yêu cầu $x$ được trả lời như sau: rút một $e \in \mathcal{C}$ có phân phối đều, và chạy bộ mô phỏng của giao thức Sigma trên $(x, e)$ để có $(a, z)$. Nếu $(x, a)$ đã có trong bảng, dừng và xuất ra “thất bại”. Trái lại, ghi $H(x, a) := e$ vào bảng và trả lời $(a, z)$.

So sánh với một thế giới trung gian. Thế giới này là thế giới thật, trừ một điều: một yêu cầu $(x, w)$ được bên chứng minh trung thực trả lời như sau. Bên chứng minh tính $a$ và rút một $e$ có phân phối đều. Nó dừng với “thất bại” nếu $(x, a)$ đã có trong bảng, và trái lại nó đặt $H(x, a) := e$ và trả lời $(a, z)$ cho $e$ này. Cho đến khi có một thất bại, thế giới trung gian có phân phối của thế giới thật. Trong thế giới thật, $e = H(x, a)$ là một giá trị mới có phân phối đều mỗi khi $(x, a)$ chưa có giá trị. Vậy hai thế giới chỉ khác nhau trên biến cố “thất bại”. Mỗi yêu cầu gặp nhiều nhất là $Q + Q_P$ mục trong bảng, và $a$ nhận mỗi giá trị với xác suất không vượt quá $2^{-\beta}$. Vậy mỗi yêu cầu thất bại với xác suất không vượt quá $(Q + Q_P) 2^{-\beta}$, và xác suất để có một yêu cầu nào đó thất bại không vượt quá $Q_P (Q + Q_P) 2^{-\beta}$.

Thế giới trung gian và thế giới mô phỏng có cùng phân phối. Trong cả hai, $e$ có phân phối đều, và với $e$ cho trước, cặp $(a, z)$ có phân phối của một lần chạy trung thực với câu thách đấu $e$, theo tính chất thứ ba của @def:zkpf-sigma. Biến cố “thất bại” chỉ phụ thuộc vào $(x, a)$ và bảng, nên nó cũng có cùng phân phối. Vậy lợi thế của $\mathcal{D}$ không vượt quá $Q_P (Q + Q_P)/2^\beta$.
:::

## Những gì đưa vào hàm băm

Mệnh đề $x$ là một phần đầu vào của $H$ trong @eq:zkpf-fiat-shamir. Một dạng yếu chỉ băm thông điệp đầu, $e = H(a)$. Khi đó chứng minh tính đúng đắn không còn đúng: một kẻ gian lận có thể chọn $x$ sau khi biết $e$. Bernhard, Pereira và Warinschi [@bernhard2012] chỉ ra rằng dạng yếu này đã xuất hiện trong thực tế, và nó phá lập luận an toàn của các lược đồ bỏ phiếu. Ví dụ sau cho thấy phép tấn công nhằm vào chứng minh các lôgarit bằng nhau @eq:zkpf-dleq.

::: example ex:zkpf-weak-fs (Một mệnh đề sai với hàm băm yếu)
Lấy nhóm mẫu và $h = 4^{700} \bmod 2039 = 854$. Một kẻ gian lận chọn $k_1 = 10$, $k_2 = 20$ và $z = 30$, và gửi $a_1 = 4^{10} \bmod 2039 = 530$ và $a_2 = 854^{20} \bmod 2039 = 1049$. Hàm băm yếu của chương trình cho $e = H(530, 1049) = 393$. Chỉ đến lúc này kẻ gian lận mới chọn mệnh đề:
$$ A = (g^z a_1^{-1})^{e^{-1}} = 949 , \qquad B = (h^z a_2^{-1})^{e^{-1}} = 1171 , $$
với $e^{-1}$ lấy modulo 1019. Cả hai phép kiểm tra của @eq:zkpf-dleq đều đúng: $4^{30} = 1454 = 530 \cdot 949^{393}$ và $854^{30} = 819 = 1049 \cdot 1171^{393}$, tất cả modulo 2039. Nhưng $\log_4 A = 892$ và $\log_h B = 446$, nên mệnh đề là sai. Khi có mệnh đề trong hàm băm, $e = H(g, h, A, B, a_1, a_2) = 851$, và phép kiểm tra thất bại.
:::

Quy tắc là băm toàn bộ mệnh đề, gồm nhóm, các phần tử sinh và mọi giá trị công khai, cùng với thông điệp đầu. Các cách dùng khác nhau của cùng một hàm băm cần các tiền tố khác nhau, như trong @pit:hmsg-domains.

## Một lá phiếu tự chứng minh

Bây giờ các thành phần của chương này cho một cách bỏ phiếu đơn giản. Một cơ quan kiểm phiếu công bố một khóa ElGamal $h = g^x$ (@def:dlgc-elgamal). Một người bỏ phiếu có lá phiếu $v \in \{0, 1\}$ rút một $r$ có phân phối đều và công bố chiếc hộp
$$ (C_1, C_2) = (g^r, g^v h^r) , $$ {#eq:zkpf-vote}
một bản mã ElGamal của $g^v$. Mọi cặp trong $\mathbb{G}^2$ đều có dạng này, với đúng một $r$ và đúng một số mũ $v$ modulo $q$. Một người bỏ phiếu có thể công bố $v = 5$, và không có gì trong chiếc hộp cho thấy điều đó. Vì vậy người bỏ phiếu thêm một chứng minh rằng $v = 0$ hoặc $v = 1$. Phía $s$ là mệnh đề $(h, C_1, C_2 g^{-s})$ về các lôgarit bằng nhau, với nhân chứng $r$ khi $v = s$. Chứng minh ghép hai phía bằng @alg:zkpf-or, và phép biến đổi biến nó thành một thông điệp, với $e = H(h, C_1, C_2, a_0, a_1)$.

```go file=examples/C9/zkproofs/sigma.go region=or
// CastVote encrypts v with the key h and proves that v is 0 or 1. The true
// side v runs the proof of equal logarithms with a fresh k. The other side
// is simulated: its challenge and answer are drawn first, and its first
// message is computed from them. The challenge of the true side is what
// is left of the hashed challenge e, so that E0 + E1 = e modulo Q.
func CastVote(h, v, r int64, rnd *rand.Rand) Vote {
    t := Vote{C1: Exp(G, r), C2: Mul(Exp(G, v), Exp(h, r))}
    o := 1 - int(v)
    k := rnd.Int64N(Q)
    eo, zo := rnd.Int64N(Q), rnd.Int64N(Q)
    bo := side(t.C2, o)
    fake1 := Mul(Exp(G, zo), Inv(Exp(t.C1, eo), P))
    fake2 := Mul(Exp(h, zo), Inv(Exp(bo, eo), P))
    if v == 0 {
        t.A1, t.A2, t.B1, t.B2 = Exp(G, k), Exp(h, k), fake1, fake2
    } else {
        t.A1, t.A2, t.B1, t.B2 = fake1, fake2, Exp(G, k), Exp(h, k)
    }
    e := Hash(h, t.C1, t.C2, t.A1, t.A2, t.B1, t.B2)
    ev := Mod(e-eo, Q)
    zv := Mod(k+ev*r, Q)
    if v == 0 {
        t.E0, t.Z0, t.E1, t.Z1 = ev, zv, eo, zo
    } else {
        t.E0, t.Z0, t.E1, t.Z1 = eo, zo, ev, zv
    }
    return t
}

// CheckVote checks that the two challenges add up to the hashed challenge
// and that both sides are accepted conversations.
func CheckVote(h int64, t Vote) bool {
    e := Hash(h, t.C1, t.C2, t.A1, t.A2, t.B1, t.B2)
    return Mod(t.E0+t.E1, Q) == e &&
        EqCheck(G, h, t.C1, side(t.C2, 0), t.A1, t.A2, t.E0, t.Z0) &&
        EqCheck(G, h, t.C1, side(t.C2, 1), t.B1, t.B2, t.E1, t.Z1)
}
```

::: proposition prop:zkpf-vote (Chứng minh cho một lá phiếu)
Mô hình hóa $H$ như một máy tiên tri ngẫu nhiên có các giá trị phân phối đều trong $\mathbb{Z}/q\mathbb{Z}$. Khi đó một lá phiếu trung thực qua được `CheckVote`. Một chiếc hộp với $v \notin \{0, 1\}$ qua được với xác suất không vượt quá $(Q + 1)/q$ đối với một kẻ gian lận có $Q$ truy vấn. Các chứng minh có thể được mô phỏng từ các chiếc hộp, với lợi thế không vượt quá $Q_P (Q + Q_P)/q$.
:::

::: proof
Theo @exr:zkpf-dleq và @prop:zkpf-or, giao thức của hai phía là một giao thức Sigma với tập thách đấu $\mathbb{Z}/q\mathbb{Z}$. Thông điệp đầu trung thực của giao thức này chứa $(g^k, h^k)$ với $k$ có phân phối đều, nên nó nhận mỗi giá trị với xác suất không vượt quá $1/q$. Chứng minh của @thm:zkpf-fiat-shamir chỉ dùng tính chất rằng các giá trị của $H$ có phân phối đều trong tập thách đấu. Vậy chứng minh đó áp dụng được, với $2^\ell$ và $2^\beta$ được thay bằng $q$. Một chiếc hộp với $v \notin \{0, 1\}$ là một mệnh đề sai cho cả hai phía, và do đó cho cả giao thức ghép.
:::

Vậy chiếc hộp chỉ cho thấy rằng $v$ là 0 hoặc 1. Chiếc hộp che giấu $v$ khi bài toán Diffie-Hellman quyết định là khó (@thm:dlgc-elgamal), và chứng minh có thể được làm ra từ chiếc hộp. Tích của mọi chiếc hộp là một chiếc hộp của tổng các lá phiếu, và cơ quan kiểm phiếu chỉ mở tích này. @exr:zkpf-vote hoàn tất việc đếm phiếu.

::: example ex:zkpf-vote (Một lá phiếu trong nhóm mẫu)
Cơ quan kiểm phiếu có khóa $h = 4^{456} \bmod 2039 = 1777$. Một người bỏ phiếu với $v = 1$ và $r = 300$ công bố $(C_1, C_2) = (4^{300}, 4 \cdot 1777^{300}) = (522, 701)$. Phía 0 là sai, và người bỏ phiếu mô phỏng phía này với $e_0 = 128$ và $z_0 = 344$. Việc này cho $a_0 = (1913, 1054)$, và thật vậy $4^{344} = 740 = 1913 \cdot 522^{128}$ và $1777^{344} = 1281 = 1054 \cdot 701^{128}$. Ở phía 1, trong đó $C_2 / 4 = 685$, người bỏ phiếu rút $k = 441$ và gửi $a_1 = (4^{441}, 1777^{441}) = (1225, 178)$. Hàm băm cho $e = 840$. Vậy $e_1 = 840 - 128 = 712$ và $z_1 = 441 + 712 \cdot 300 \bmod 1019 = 51$. Các phép kiểm tra của phía 1 là $4^{51} = 313 = 1225 \cdot 522^{712}$ và $1777^{51} = 60 = 178 \cdot 685^{712}$. Mọi số đều lấy modulo 2039. @fig:zkpf-or cho thấy phép tách.
:::

::: check chk:zkpf-fiat-shamir
1. Một chứng minh Fiat-Shamir dùng các câu thách đấu 128 bit. Một kẻ gian lận làm $2^{60}$ truy vấn. Hãy tìm một cận trên cho xác suất để kẻ gian lận này chứng minh được một mệnh đề sai.
2. Trong @ex:zkpf-weak-fs, vì sao kẻ gian lận không thể chọn $A$ và $B$ trước, rồi mới chọn $a_1$ và $a_2$?
3. Một người bỏ phiếu thứ hai chép lại chiếc hộp và chứng minh của một người bỏ phiếu thứ nhất. Bản chép có qua được `CheckVote` không? Có thể thêm gì vào đầu vào của hàm băm để ngăn điều này?
:::
