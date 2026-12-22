---
title: Chữ ký
source: content/T4-elliptic-curves/07-cryptography/06-eccr-ecdsa.md
source_hash: "34df0e36"
translator: agent
reviewed_by: ""
---

Một chữ ký cho phép bất kỳ ai kiểm tra rằng một thông điệp đến từ người nắm giữ một bí mật, mà không biết bí mật đó. Lược đồ được dùng rộng rãi trên các đường cong là một biến thể của chữ ký ElGamal, được NIST chuẩn hóa [@fips1864].

## Thuật toán

Cố định một đường cong $E$ trên $\mathbb{F}_p$ và một điểm $G$ có cấp nguyên tố $N$. Trước hết, một thông điệp được băm thành một số nguyên $h$ modulo $N$; với các nhóm đồ chơi trong Go, $h$ là SHA-256 của thông điệp rút gọn modulo $N$. Với một điểm $R$, ta đọc $x(R)$ như một số nguyên trong $[0, p - 1]$.

::: definition def:eccr-ecdsa (ECDSA)
Trong **thuật toán chữ ký số trên đường cong eliptic**, khóa bí mật là một số nguyên $d$ với $1 \leq d < N$ và khóa công khai là $Q = dG$.

1. Để ký $h$, chọn ngẫu nhiên một số dùng một lần (nonce) $k$ với $1 \leq k < N$. Đặt $r = x(kG) \bmod N$ và $s = k^{-1}(h + rd) \bmod N$. Nếu $r = 0$ hoặc $s = 0$, chọn một $k$ mới. Chữ ký là $(r, s)$.
2. Để xác minh $(r, s)$ trên $h$, kiểm tra rằng $1 \leq r, s < N$. Đặt $w = s^{-1} \bmod N$, $u_1 = hw \bmod N$ và $u_2 = rw \bmod N$. Chấp nhận khi $X = u_1 G + u_2 Q$ là afin và $x(X) \bmod N = r$.
:::

::: proposition prop:eccr-ecdsa-correct (Các chữ ký vượt qua phép xác minh)
Một chữ ký $(r, s)$ tạo bởi @def:eccr-ecdsa với bí mật $d$ vượt qua phép xác minh với khóa công khai $Q = dG$.
:::

Chứng minh là @exr:eccr-ecdsa-proof. Theo hiểu biết hiện nay, chỉ người nắm giữ $d$ mới tạo ra được $s$: chưa có cách giả mạo nào được biết là nhanh hơn việc giải lôgarit rời rạc.

::: example ex:eccr-ecdsa-small (Một chữ ký trên $\mathbb{F}_{97}$)
Xét $y^2 = x^3 + x + 4$ trên $\mathbb{F}_{97}$. Nó có 89 điểm, và 89 là số nguyên tố, nên $G = (0, 2)$ có cấp $N = 89$. Cho $d = 13$, nên $Q = 13G = (41, 75)$.

Để ký $h = 50$ với $k = 20$: $kG = (61, 58)$, nên $r = 61$. Khi đó $k^{-1} = 49$, vì $20 \cdot 49 = 980 = 11 \cdot 89 + 1$. Vậy $s = 49(50 + 61 \cdot 13) = 49 \cdot 843 \equiv 49 \cdot 42 = 2058 \equiv 11 \pmod{89}$. Chữ ký là $(61, 11)$.

Để xác minh: $w = 11^{-1} = 81$, vì $11 \cdot 81 = 891 = 10 \cdot 89 + 1$. Khi đó $u_1 = 50 \cdot 81 \bmod 89 = 45$ và $u_2 = 61 \cdot 81 \bmod 89 = 46$. Bây giờ $45G = (4, 13)$ và $46Q = (38, 20)$, và tổng của chúng là $(61, 58)$. Tọa độ $x$ của nó là $61 = r$, nên chữ ký vượt qua phép xác minh.
:::

## Số dùng một lần

Số dùng một lần $k$ phải bí mật, ngẫu nhiên và mới cho mỗi chữ ký. Nếu nó bị lộ thì $d = (sk - h)/r$ modulo $N$. Nếu nó lặp lại, nó bị lộ.

::: proposition prop:eccr-nonce-reuse (Một số dùng một lần bị lặp lại cho ra khóa)
Cho $(r, s_1)$ và $(r, s_2)$ là các chữ ký trên $h_1$ và $h_2$ tạo bởi cùng bí mật $d$ và cùng số dùng một lần $k$, trong đó $h_1 \not\equiv h_2 \pmod{N}$. Khi đó $s_1 \not\equiv s_2$, và
$$ k \equiv \frac{h_1 - h_2}{s_1 - s_2}, \qquad d \equiv \frac{s_1 k - h_1}{r} \pmod{N}. $$ {#eq:eccr-nonce}
:::

::: proof
Cùng một $k$ cho cùng một $r$. Theo định nghĩa, $s_1 k \equiv h_1 + rd$ và $s_2 k \equiv h_2 + rd$ modulo $N$. Trừ vế theo vế: $(s_1 - s_2)k \equiv h_1 - h_2 \not\equiv 0$. Vậy $s_1 \not\equiv s_2$, và vì $N$ nguyên tố nên ta được phép chia, điều này cho $k$. Khi đó $rd \equiv s_1 k - h_1$, và $r \not\equiv 0$, điều này cho $d$.
:::

Đây không phải là một mối nguy xa vời: trong thực tế, các khóa ký đã bị khôi phục từ những phần mềm dùng cùng một $k$ cho mọi chữ ký. Nhiều cài đặt hiện nay suy ra $k$ từ $d$ và $h$ bằng một hàm băm, nên nó cố định cho mỗi thông điệp nhưng không đoán trước được.

## Các đường cong đang được dùng

Ngày nay, hai đường cong mang phần lớn lưu lượng dùng đường cong eliptic.

Đường cong P-256 của NIST là $y^2 = x^3 - 3x + b$ trên $\mathbb{F}_p$ với
$$ p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1, $$ {#eq:eccr-p256}
và một $b$ cố định dài 256 bit [@fips1864]. Nhóm $E(\mathbb{F}_p)$ có cấp nguyên tố $N$, nên đối thừa số (cofactor) bằng 1. Lựa chọn $a = -3$ tiết kiệm một phép nhân trong công thức nhân đôi của @eq:eccr-jacobian-double. Dạng đặc biệt của $p$ làm cho phép rút gọn modulo $p$ rẻ.

Curve25519 của Bernstein là $y^2 = x^3 + 486662x^2 + x$ trên $\mathbb{F}_p$ với $p = 2^{255} - 19$ [@bernstein2006]. Nó ở dạng Montgomery, được thiết kế cho thang của @sec:eccr-scalar chỉ với tọa độ $x$. Nhóm của nó có $8\ell$ điểm, trong đó
$$ \ell = 2^{252} + 27742317777372353535851937790883648493 $$ {#eq:eccr-25519}
là số nguyên tố, và điểm cơ sở có $x = 9$ và cấp $\ell$. Các hằng số của nó được chọn theo một quy tắc công khai, là $A$ nhỏ nhất có các tính chất cần thiết. Điều này giải tỏa mối nghi ngờ đè lên các đường cong có hằng số đến từ một hạt giống không được giải thích.

Không cần gửi đầy đủ một điểm. Cho $x$, phương trình xác định $y^2 = c$ với $c = x^3 + ax + b$, nên $y$ là một trong hai căn bậc hai. Hai căn đó là $y$ và $p - y$, một chẵn và một lẻ. Vậy $x$ và tính chẵn lẻ của $y$ xác định điểm, trong 32 byte và một bit thay cho 64 byte. Với P-256, $p \equiv 3 \pmod 4$, và bên nhận tìm một căn bằng
$$ z = c^{(p + 1)/4} \bmod p . $$ {#eq:eccr-sqrt}
Thật vậy, $c$ là một số chính phương, nên theo [[euler-criterion|tiêu chuẩn Euler]] (@thm:qres-euler-criterion), $c^{(p - 1)/2} = 1$, và $z^2 = c \cdot c^{(p - 1)/2} = c$. Bên nhận giữ $z$ hoặc $p - z$, tùy cái nào có tính chẵn lẻ đã được gửi. Với điểm cơ sở của P-256, căn $z$ chính là $y$, và nó lẻ.

Sau đây là phiên bản đồ chơi trong Go. Nhóm của nó là một đường cong trên số nguyên tố 61 bit $2^{61} - 1$, với số điểm là một số nguyên tố.

```go file=examples/T4/ecc/toy.go region=ecdsa
// Sign signs the hash h with the secret d and the nonce k, which must be
// random in [1, N - 1] and never used twice: r = x(kG) mod N and
// s = (h + rd)/k mod N.
func (g Group) Sign(d, h, k *big.Int) (Signature, error) {
    r := new(big.Int).Mod(g.Mul(k, g.G).X, g.N)
    s := new(big.Int).Mul(r, d)
    s.Add(s, h).Mul(s, new(big.Int).ModInverse(k, g.N)).Mod(s, g.N)
    if r.Sign() == 0 || s.Sign() == 0 {
        return Signature{}, ErrBadNonce
    }
    return Signature{r, s}, nil
}

// Verify checks a signature of h for the public key Q: with w = 1/s,
// the point (hw)G + (rw)Q must have x-coordinate r modulo N.
func (g Group) Verify(Q Point, h *big.Int, sig Signature) bool {
    if sig.R.Sign() <= 0 || sig.R.Cmp(g.N) >= 0 || sig.S.Sign() <= 0 || sig.S.Cmp(g.N) >= 0 {
        return false
    }
    w := new(big.Int).ModInverse(sig.S, g.N)
    u1 := new(big.Int).Mul(h, w)
    u2 := new(big.Int).Mul(sig.R, w)
    X, err := g.E.Add(g.Mul(u1, g.G), g.Mul(u2, Q))
    if err != nil || X.Inf {
        return false
    }
    return new(big.Int).Mod(X.X, g.N).Cmp(sig.R) == 0
}
```

::: pitfall pit:eccr-toy-not-secure (Mã đồ chơi không an toàn)
Nhóm đồ chơi trong Go KHÔNG AN TOÀN. Cấp của nó gần $2^{61}$, nên phương pháp rho của @sec:eccr-attacks tìm ra một khóa trong khoảng $2^{31}$ bước, vài phút trên một máy tính xách tay. Mã này cũng làm lộ thông tin thời gian và lấy số dùng một lần từ bên gọi. Hãy dùng nó để kiểm tra các công thức, đừng bao giờ dùng để ký bất cứ thứ gì.
:::

::: check chk:eccr-ecdsa
1. Trong @ex:eccr-ecdsa-small, kiểm tra rằng $s = 11$ từ $k^{-1} = 49$, $h = 50$, $r = 61$ và $d = 13$.
2. Vì sao phép xác minh bác bỏ $s = 0$, và khi đó $w$ sẽ là gì?
3. Hai chữ ký có cùng $r$ xuất hiện dưới một khóa công khai. Ta nên nghi ngờ điều gì?
:::
