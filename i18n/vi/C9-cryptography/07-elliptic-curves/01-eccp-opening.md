---
title: "Các đường cong đang được dùng"
source: content/C9-cryptography/07-elliptic-curves/01-eccp-opening.md
source_hash: "b006403a"
translator: agent
reviewed_by: ""
---

T4 đã chỉ ra cách cộng các điểm trên mọi đường cong eliptic trên một trường hữu hạn, và cách xây dựng trao đổi khóa Diffie-Hellman trên nhóm các điểm (@def:eccr-ecdh). Miller và Koblitz đã độc lập đề xuất dùng các nhóm này cho mật mã [@miller1986; @koblitz1987]. Nhưng các công thức đúng trên mọi đường cong, và không phải đường cong nào cũng an toàn. Ta dùng những đường cong nào, và vì sao lại dùng chúng? Chương này trả lời câu hỏi đó theo hai hướng. Một số đường cong có một cấu trúc ẩn làm cho bài toán lôgarit rời rạc trở nên dễ, và một đường cong tốt phải tránh cấu trúc này. Một đường cong tốt cũng cần các chương trình tốt: một công thức có ngoại lệ làm lộ thông tin qua thời gian chạy, và một bên nhận không kiểm tra dữ liệu vào sẽ làm lộ khóa của mình. Mục này kể tên các đường cong đang được dùng, giải thích kích thước của chúng, và chỉ ra nguy cơ thứ hai trên một đường cong nhỏ.

## Ba đường cong đang được dùng

Ba đường cong của các tiêu chuẩn là ví dụ trong chương này. Các tham số của chúng dưới đây được chép từ các tiêu chuẩn.

| đường cong | trường | phương trình | đối thừa số | nguồn |
| --- | --- | --- | --- | --- |
| P-256 | $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ | $y^2 = x^3 - 3x + b$ | 1 | [@sp800186, Mục 3.2.1.3] |
| Curve25519 | $p = 2^{255} - 19$ | $v^2 = u^3 + 486662u^2 + u$ | 8 | [@sp800186, Mục 3.2.2.1] |
| secp256k1 | $p = 2^{256} - 2^{32} - 977$ | $y^2 = x^3 + 7$ | 1 | [@secg2010, Mục 2.4.1] |

Với P-256, hệ số $b$ là `0x5ac635d8 aa3a93e7 b3ebbd55 769886bc 651d06b0 cc53b0f6 3bce3c3e 27d2604b`, và nhóm các điểm có cấp nguyên tố $n$ = `0xffffffff 00000000 ffffffff ffffffff bce6faad a7179e84 f3b9cac2 fc632551`. Nhóm của Curve25519 có cấp $8n$ với số nguyên tố $n = 2^{252} + 27742317777372353535851937790883648493$. Nhóm của secp256k1 có cấp nguyên tố `0xffffffff ffffffff ffffffff fffffffe baaedce6 af48a03b bfd25e8c d0364141`. Trong cả ba trường hợp, cấp của điểm cơ sở là một số nguyên tố khoảng 256 bit, và một chương trình đã xác nhận rằng ba giá trị của $n$ là số nguyên tố. P-256 là một đường cong của tiêu chuẩn NIST. Curve25519 là đường cong của Bernstein ở dạng Montgomery [@bernstein2006], với thang Montgomery của @alg:eccr-ladder, và @sec:eccp-edwards gặp lại đường cong này ở dạng Edwards. Đường cong secp256k1 có một tự đồng cấu làm cho việc tính các bội nhanh hơn, và đây là chủ đề của @sec:eccp-endomorphisms.

## Vì sao là 256 bit

Các thuật toán tốt nhất đã biết cho bài toán lôgarit rời rạc trên các đường cong này là các thuật toán tổng quát của Chương 6. Phương pháp rho cần khoảng $\sqrt{\pi n/2}$ bước (@thm:eccr-rho-bound), và cận của Shoup nói rằng một thuật toán tổng quát cần khoảng $\sqrt{n}$ phép toán để thành công với xác suất $\frac12$ (@thm:dlgc-generic-bound). Với $n \approx 2^{256}$, số này là khoảng $2^{128}$ phép toán. SP 800-186 phát biểu quy tắc như sau: “nếu một đường cong eliptic có một điểm cơ sở cấp n, thì mức an toàn sẽ xấp xỉ một nửa độ dài bit của n” [@sp800186, Mục 3.1.2]. Việc không có thuật toán nào nhanh hơn cho các đường cong này không phải là một định lý. Đó là một giả thiết, và tính đến năm 2026 chưa biết thuật toán hiệu quả nào.

RSA thì khác. Sàng trường số phân tích một môđun $N$ trong thời gian dưới mũ (@eq:rsac-nfs-cost), nên môđun phải tăng nhanh hơn nhiều so với mức an toàn. NIST SP 800-57 đặt tương ứng cỡ khóa của hai hệ: với mức an toàn 128 bit, tài liệu này liệt kê môđun RSA 3072 bit và nhóm đường cong từ 256 đến 383 bit [@barker2020, Bảng 2]. @fig:eccp-sizes cho thấy bảng của tài liệu này. SEC 2 cũng đặt tương ứng như vậy cho secp256k1 [@secg2010, Bảng 1]. Một khóa công khai của Curve25519 dài 32 byte [@bernstein2006], so với 384 byte cho một môđun 3072 bit.

::: figure fig:eccp-sizes {fig=c9-eccp-sizes width=0.75}
Cỡ khóa cho cùng một mức an toàn, theo Bảng 2 của NIST SP 800-57 Phần 1, Bản sửa đổi 5 (2020). Đường màu đen là cỡ của môđun RSA. Đường có màu là cỡ nhỏ nhất của cấp của một nhóm đường cong, bằng hai lần mức an toàn, và thanh phía trên đường này là khoảng mà bảng đưa ra. Thang đo là thang lôgarit. Cỡ của RSA tăng nhanh hơn, vì sàng trường số chạy trong thời gian dưới mũ, còn các phương pháp tổng quát trên đường cong cần khoảng $\sqrt{n}$ bước.
:::

## Các đường cong mẫu

Ba đường cong trên $\mathbb{F}_{1019}$ xuất hiện suốt chương. Mỗi đường cong đại diện cho một loại đường cong, và một chương trình đã đếm số điểm của chúng.

| đường cong | phương trình | số điểm | vai trò |
| --- | --- | --- | --- |
| đường cong nguyên tố | $y^2 = x^3 - 3x + 41$ | 1021, một số nguyên tố | một đường cong giống P-256 |
| đường cong siêu kỳ dị | $y^2 = x^3 + x$ | $1020 = 2^2 \cdot 3 \cdot 5 \cdot 17$ | một đường cong có cặp ghép |
| đường cong dị thường | $y^2 = x^3 + 5x + 33$ | $1019 = p$ | một đường cong có lôgarit dễ tính |

Đường cong nguyên tố có $a = -3$, như P-256, và có số điểm là một số nguyên tố, nên mỗi điểm $G \ne O$ sinh ra cả nhóm. Ta dùng $G = (2, 166)$, với $2G = (974, 532)$. @fig:eccp-running cho thấy các điểm của đường cong này. Đường cong siêu kỳ dị trở lại trong @sec:eccp-mov và @sec:eccp-pairings, còn đường cong dị thường trở lại trong @sec:eccp-anomalous.

## Một điểm không nằm trên đường cong

Các công thức của luật nhóm không chứa hệ số $b$. Nếu một bên nhận tính $kQ$ cho một điểm $Q$ nhận được mà không kiểm tra điểm đó, thì bên nhận tính trên đường cong chứa $Q$, dù đó là đường cong nào.

::: proposition prop:eccp-invalid-curve (Một điểm nằm ngoài đường cong)
Cho $p > 3$ là một số nguyên tố, $E : y^2 = x^3 + ax + b$ là một đường cong trên $\mathbb{F}_p$, và $k$ là một số nguyên.

1. Cho $b' \in \mathbb{F}_p$ với $4a^3 + 27b'^2 \ne 0$, và $E' : y^2 = x^3 + ax + b'$. Khi chạy phương pháp nhân đôi và cộng (@alg:eccr-double-add) với các công thức của $E$ trên một điểm $Q \in E'(\mathbb{F}_p)$, thuật toán trả về bội $kQ$ trong nhóm $E'(\mathbb{F}_p)$.
2. Mỗi cặp $(x_0, y_0) \in \mathbb{F}_p^2$ nằm trên đường cong $y^2 = x^3 + ax + b'$ với $b' = y_0^2 - x_0^3 - ax_0$.
3. Giả sử $0 \le k < n$. Cho $Q_1, \dots, Q_r$ là các điểm có cấp $\ell_1, \dots, \ell_r$ trên các đường cong như vậy, trong đó các số $\ell_i$ đôi một nguyên tố cùng nhau và $\ell_1 \cdots \ell_r \ge n$. Khi đó các điểm $kQ_1, \dots, kQ_r$ xác định $k$, và ta có thể tìm $k$ từ các điểm này với nhiều nhất là $\ell_1 + \dots + \ell_r$ phép cộng điểm.
4. Giả sử $\#E(\mathbb{F}_p) = n$ là số nguyên tố. Nếu bên nhận từ chối $O$ và mọi cặp không thỏa mãn phương trình của $E$, thì mọi điểm mà bên nhận chấp nhận đều có cấp $n$.
:::

::: proof
1. Các công thức là @eq:glaw-short-add với hệ số góc $(y_2 - y_1)/(x_2 - x_1)$ hoặc $(3x_1^2 + a)/(2y_1)$, cùng với các quy tắc cho $O$ và cho $P_2 = -P_1$. Không công thức nào trong số đó chứa $b$. Phép suy ra của @prop:glaw-formulas, khi làm cho $E'$, cho đúng các công thức này, và theo @thm:glaw-group-law chúng là luật nhóm của $E'(\mathbb{F}_p)$. Vậy mỗi phép nhân đôi và mỗi phép cộng của thuật toán là một phép nhân đôi hay một phép cộng trong $E'(\mathbb{F}_p)$, và kết quả là $kQ$ trong nhóm đó.
2. Giải phương trình $y_0^2 = x_0^3 + ax_0 + b'$ theo $b'$.
3. Đặt $r_i = k \bmod \ell_i$. Vì $Q_i$ có cấp $\ell_i$, ta có $kQ_i = r_iQ_i$, và các bội $O, Q_i, 2Q_i, \dots, (\ell_i - 1)Q_i$ đôi một khác nhau. Vậy $r_i$ là số $j < \ell_i$ duy nhất với $jQ_i = kQ_i$, và danh sách $Q_i, 2Q_i, \dots$ tìm ra số này sau ít hơn $\ell_i$ phép cộng. Theo định lý phần dư Trung Hoa, các số dư $r_i$ xác định $k$ modulo $\ell_1 \cdots \ell_r$, và vì $0 \le k < n \le \ell_1 \cdots \ell_r$ nên chúng xác định $k$.
4. Một điểm được chấp nhận $Q \ne O$ nằm trong $E(\mathbb{F}_p)$. Theo định lý Lagrange, cấp của điểm này chia hết số nguyên tố $n$, và cấp này khác 1, nên cấp bằng $n$.
:::

Một tấn công dùng các phần 1 đến 3 là một **tấn công đường cong không hợp lệ**. Biehl, Meyer và Müller đã chỉ ra các tấn công như vậy trên đường cong [@biehl2000], sau khi Lim và Lee đã mô tả cùng ý tưởng cho các nhóm số modulo $p$ [@limlee1997]; lịch sử có trong [@bernstein2006, Mục 3]. Ta cho kẻ tấn công cách truy cập đơn giản nhất, chính điểm $kQ$. Một bên nhận chỉ dùng $kQ$ làm khóa thì cho ít thông tin hơn, nhưng nếu kẻ tấn công có thể thử lần lượt từng giá trị đoán cho $kQ$, thì $\ell$ lần thử vẫn cho $k \bmod \ell$.

::: algorithm alg:eccp-invalid-curve (Khóa từ các nhóm nhỏ)
Đầu vào: một đường cong $E : y^2 = x^3 + ax + b$ trên $\mathbb{F}_p$ với một điểm $G$ có cấp nguyên tố $n$, và một khóa công khai $K = kG$. Thêm vào đó là các số nguyên tố phân biệt $\ell_1, \dots, \ell_r$ có tích ít nhất là $n$, và một bên nhận trả về $kQ$ cho mỗi điểm $Q$ mà bên nhận nhận được.

1. Với mỗi $i$, tìm $b' \ne b$ với $4a^3 + 27b'^2 \ne 0$ sao cho $\ell_i$ chia hết số điểm của $E' : y^2 = x^3 + ax + b'$, và tìm một điểm $Q_i \in E'(\mathbb{F}_p)$ có cấp $\ell_i$.
2. Gửi $Q_i$ và nhận $R_i = kQ_i$.
3. Tìm $r_i < \ell_i$ với $r_iQ_i = R_i$ bằng cách tính $Q_i, 2Q_i, \dots$ trên $E'$.
4. Tìm $k_0$ modulo $\ell_1 \cdots \ell_r$ sao cho $k_0 \equiv r_i \pmod{\ell_i}$ với mọi $i$.
5. Trả về số $k \equiv k_0$ với $0 \le k < n$ và $kG = K$.
:::

Bước 1 thực hiện được vì số điểm của $E'$ thay đổi trong khoảng Hasse khi $b'$ thay đổi. Với đường cong nguyên tố, 917 trong số 1017 giá trị $b'$ với $4a^3 + 27b'^2 \ne 0$ cho một đường cong mà số điểm chia hết cho ít nhất một số nguyên tố không vượt quá 11. Theo @prop:eccp-invalid-curve, kết quả của bước 5 là đúng.

```go file=examples/C9/curves/invalid.go region=invalid
// Receiver holds a secret k and answers each point Q with kQ, computed by
// the formulas of Curve.Add, which use A but not B. With Check set it first
// rejects O and every point that is not on E, as in the partial public key
// validation of SP 800-186, Appendix D.1.1.1.
type Receiver struct {
    E     Curve
    k     int64
    Check bool
}

// Answer returns kQ and true, or O and false when the check rejects Q.
func (r Receiver) Answer(Q Point) (Point, bool) {
    if r.Check && (Q.Inf || !r.E.On(Q)) {
        return O, false
    }
    R, _ := r.E.Mul(r.k, Q)
    return R, true
}

// SmallPoint returns the least b' != E.B with 4A^3 + 27b'^2 != 0 for which
// y^2 = x^3 + Ax + b' has a number of points divisible by the prime l, and
// the point of order l with the least x, and of the two with this x the one
// with the least y.
func (E Curve) SmallPoint(l int64) (int64, Point) {
    p := E.M
    for b := int64(0); b < p; b++ {
        if b == E.B || Mod(4*E.A*E.A%p*E.A+27*b*b, p) == 0 {
            continue
        }
        F := Curve{E.A, b, p}
        if F.Count()%l != 0 {
            continue
        }
        for _, Q := range F.Points() {
            if R, _ := F.Mul(l, Q); R.Inf {
                if 2*Q.Y > p {
                    Q = F.Neg(Q)
                }
                return b, Q
            }
        }
    }
    return 0, O
}

// InvalidCurveAttack finds the secret of r from points of the prime orders
// ls, whose product must be at least the order n of G. For each l it sends
// one point Q of order l and finds k mod l by a search among 0, Q, 2Q, ...
// It joins the residues by the Chinese remainder theorem and checks the
// result against the public key K = kG. It returns the key, the number of
// points sent, and false if the receiver rejected a point.
func InvalidCurveAttack(r Receiver, n int64, G, K Point, ls []int64) (int64, int, bool) {
    F := Curve{r.E.A, 0, r.E.M}
    x, m := int64(0), int64(1) // k = x mod m
    for i, l := range ls {
        b, Q := r.E.SmallPoint(l)
        F.B = b
        R, ok := r.Answer(Q)
        if !ok {
            return 0, i + 1, false
        }
        j, S := int64(0), O
        for S != R {
            S, _ = F.Add(S, Q)
            j++
        }
        // Join x mod m with j mod l.
        for x%l != j%l {
            x += m
        }
        m *= l
    }
    for k := x; k < n; k += m {
        if P, _ := r.E.Mul(k, G); P == K {
            return k, len(ls), true
        }
    }
    return 0, len(ls), false
}
```

::: example ex:eccp-invalid-curve (Tấn công trên đường cong nguyên tố)
Bên nhận giữ $k = 437$ trên đường cong nguyên tố, với khóa công khai $K = 437G = (678, 407)$. Lấy các số nguyên tố $2, 3, 5, 7, 11$, có tích $2310 \ge 1021$. Đường cong $y^2 = x^3 - 3x$ ($b' = 0$) có $1020 = 2^2 \cdot 3 \cdot 5 \cdot 17$ điểm, và đường cong $y^2 = x^3 - 3x + 11$ có $1001 = 7 \cdot 11 \cdot 13$ điểm. Chương trình chọn trên hai đường cong này các điểm dưới đây, gửi chúng đi, và đọc các câu trả lời.

| $\ell$ | $b'$ | $Q$ | câu trả lời $kQ$ | $k \bmod \ell$ |
| --- | --- | --- | --- | --- |
| 2 | 0 | $(0, 0)$ | $(0, 0)$ | 1 |
| 3 | 0 | $(581, 315)$ | $(581, 704)$ | 2 |
| 5 | 0 | $(612, 34)$ | $(869, 846)$ | 2 |
| 7 | 11 | $(78, 268)$ | $(800, 737)$ | 3 |
| 11 | 11 | $(83, 396)$ | $(475, 862)$ | 8 |

Với $\ell = 3$, câu trả lời là $-Q$, nên $k \equiv 2 \pmod 3$. Định lý phần dư Trung Hoa cho $k \equiv 437 \pmod{2310}$, và đẳng thức $437G = K$ xác nhận kết quả này (@fig:eccp-invalid). Năm điểm là đủ, và các lần tìm kiếm cần ít hơn $2 + 3 + 5 + 7 + 11 = 28$ phép cộng. Một điểm cũng đủ: điểm $Q = (0, 101)$ trên $y^2 = x^3 - 3x + 11$ có cấp 1001, bên nhận trả lời $kQ = (61, 893)$, và phép quy về của Pohlig-Hellman (@prop:eccr-pohlig-hellman) cho $k \bmod 1001 = 437$. Chương trình đã chạy tấn công cho mọi khóa từ 1 đến 1020 và đã tìm ra từng khóa.
:::

::: figure fig:eccp-invalid {fig=c9-eccp-invalid width=0.9}
Năm nhóm nhỏ của @ex:eccp-invalid-curve. Mỗi vòng tròn chứa các bội $jQ$ của một điểm $Q$ có cấp nguyên tố $\ell$ trên một đường cong $y^2 = x^3 - 3x + b'$, với $O$ ở đỉnh và $Q$ là điểm tiếp theo theo chiều kim đồng hồ. Điểm tô đặc là câu trả lời $kQ = (k \bmod \ell)Q$ của bên nhận. Năm số dư cho $k = 437$.
:::

Cách phòng thủ là phần 4 của @prop:eccp-invalid-curve. SP 800-186 gọi bước này là kiểm tra một phần tính hợp lệ của khóa công khai: từ chối $O$, từ chối các tọa độ nằm ngoài $[0, p - 1]$, và kiểm tra phương trình $y^2 = x^3 + ax + b$ [@sp800186, Phụ lục D.1.1.1]. Bước kiểm tra đầy đủ còn kiểm tra thêm rằng $nQ = O$ [@sp800186, Phụ lục D.1.1.2]. Với một đường cong có cấp nguyên tố như P-256, hai cách kiểm tra cho cùng kết quả, theo phần 4. Một chương trình có bước kiểm tra này không để lộ điều gì cho tấn công nói trên: bên nhận của gói Go từ chối ngay điểm đầu tiên.

Một thang Montgomery chỉ dùng $x$ cần một lập luận khác. Mỗi $x \in \mathbb{F}_p$ là tọa độ $x$ của một điểm của đường cong hoặc của xoắn bậc hai của đường cong, nên một thang trên $x$ mà không có bước kiểm tra thì tính trên một trong hai nhóm đó. Curve25519 được chọn để việc này vô hại. Nhóm của đường cong có cấp $8n$, và xoắn bậc hai có cấp $4n_1$ với $n_1$ là số nguyên tố [@sp800186, Mục 3.2.2.1]. Theo định nghĩa, các khóa bí mật của Curve25519 là bội của 8, nên các phần nhỏ duy nhất, có cấp 1, 2, 4 hoặc 8, chỉ cho $k \bmod 8 = 0$ [@bernstein2006, Mục 3]. Một đường cong chỉ có thể an toàn cùng với các chương trình dùng đường cong đó.

::: check chk:eccp-opening
1. Kiểm tra rằng $(2, 166)$ nằm trên đường cong nguyên tố trên $\mathbb{F}_{1019}$.
2. Trong @ex:eccp-invalid-curve, câu trả lời cho $\ell = 2$ là chính $Q$. Câu trả lời sẽ là gì với một khóa chẵn?
3. Vì sao việc kiểm tra phương trình không bảo vệ được một đường cong có đối thừa số 4, và bên nhận còn phải kiểm tra điều gì nữa?
:::
