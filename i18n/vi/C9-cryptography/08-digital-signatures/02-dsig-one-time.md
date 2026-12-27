---
title: "Chữ ký từ hàm một chiều"
source: content/C9-cryptography/08-digital-signatures/02-dsig-one-time.md
source_hash: "d1d9b671"
translator: agent
reviewed_by: ""
---

Phần lớn các lược đồ chữ ký đang được dùng dựa trên một bài toán khó của đại số hoặc lý thuyết số: phân tích ra thừa số, lôgarit rời rạc, hoặc một bài toán về dàn. Năm 1979, Lamport chỉ ra rằng một chữ ký cần ít hơn nhiều [@lamport1979]. Một hàm một chiều là đủ, và người ta tin rằng một hàm băm như SHA-256 là một hàm một chiều. Cái giá phải trả là kích thước, và lúc đầu là một khóa chỉ ký được một thông điệp.

## Lược đồ của Lamport

Một lược đồ ký một thông điệp phải chống lại được trò chơi của @def:dsig-unforgeable với nhiều nhất là một truy vấn. Ta nói một lược đồ như vậy là không thể giả mạo khi dùng một lần.

::: definition def:dsig-lamport (Chữ ký Lamport)
Cho $f$ là một hàm trên $\{0,1\}^n$, trong đó $n = n(\lambda)$, và cho $\ell$ là độ dài của các thông điệp. Lược đồ **chữ ký Lamport** như sau.

1. Thuật toán $\mathrm{Gen}(1^\lambda)$ lấy $2\ell$ xâu độc lập phân phối đều $x_{i,b} \in \{0,1\}^n$ với $1 \le i \le \ell$ và $b \in \{0,1\}$. Thuật toán tính $y_{i,b} = f(x_{i,b})$ và trả về $pk = (y_{i,b})_{i,b}$ và $sk = (x_{i,b})_{i,b}$.
2. Thuật toán $\mathrm{Sign}_{sk}(m)$ với $m = m_1 \cdots m_\ell \in \{0,1\}^\ell$ trả về $\sigma = (x_{1, m_1}, \dots, x_{\ell, m_\ell})$.
3. Thuật toán $\mathrm{Vrfy}_{pk}(m, \sigma)$ trả về 1 nếu $f(\sigma_i) = y_{i, m_i}$ với mọi $i$.
:::

Các khóa tạo thành một lưới với hai hàng và $\ell$ cột. Chữ ký mở một giá trị trong mỗi cột, là giá trị nằm ở hàng của bit thông điệp. @fig:dsig-lamport minh họa điều này với ba bit.

::: figure fig:dsig-lamport {fig=c9-dsig-lamport width=0.86}
Các khóa của lược đồ Lamport với $\ell = 3$ và $f(x) = 4^x \bmod 2039$. Mỗi ô chứa một giá trị bí mật $x_{i,b}$ và, bên dưới giá trị này, giá trị công khai $y_{i,b}$. Thông điệp $101$ mở các ô được tô. Một thông điệp thứ hai khác thông điệp này ở bit $i$ sẽ cần ô còn lại của cột $i$.
:::

::: example ex:dsig-lamport-three (Một chữ ký Lamport cho ba bit)
Lấy $f(x) = 4^x \bmod 2039$ trên các số mũ $0, \dots, 1018$. Với một nhóm 1019 phần tử, hàm này dễ nghịch đảo, nhưng các con số có thể được kiểm tra bằng tay. Khóa bí mật là
$$ (x_{1,0}, x_{1,1}) = (233, 380), \quad (x_{2,0}, x_{2,1}) = (986, 385), \quad (x_{3,0}, x_{3,1}) = (130, 198), $$
và khóa công khai là
$$ (y_{1,0}, y_{1,1}) = (1788, 858), \quad (y_{2,0}, y_{2,1}) = (1771, 1822), \quad (y_{3,0}, y_{3,1}) = (404, 636). $$
Chữ ký trên $m = 101$ là $\sigma = (x_{1,1}, x_{2,0}, x_{3,1}) = (380, 986, 198)$. Phép kiểm tra tính $4^{380} \bmod 2039 = 858 = y_{1,1}$, $4^{986} \bmod 2039 = 1771 = y_{2,0}$ và $4^{198} \bmod 2039 = 636 = y_{3,1}$.
:::

::: theorem thm:dsig-lamport (Lược đồ của Lamport không thể giả mạo khi dùng một lần)
Cho $\mathcal{A}$ là một kẻ tấn công chống lại lược đồ của Lamport và hỏi nhiều nhất là một truy vấn. Có một thuật toán $\mathcal{B}$ chạy trong thời gian xấp xỉ thời gian của $\mathcal{A}$, nhận $y = f(x)$ với $x \in \{0,1\}^n$ phân phối đều, và trả về một $x'$ nào đó với $f(x') = y$ với xác suất ít nhất là $\mathrm{Adv}(\mathcal{A})/(2\ell)$. Vậy nếu $f$ là hàm một chiều thì lược đồ là không thể giả mạo khi dùng một lần.
:::

::: proof
Thuật toán $\mathcal{B}$ nhận $y$. Thuật toán này lấy một vị trí $(i^*, b^*)$ theo phân phối đều trong $2\ell$ vị trí của lưới. Với mỗi vị trí khác, $\mathcal{B}$ lấy $x_{i,b}$ và tính $y_{i,b} = f(x_{i,b})$ như $\mathrm{Gen}$ làm, và $\mathcal{B}$ đặt $y_{i^*, b^*} = y$. Thuật toán $\mathcal{B}$ đưa khóa công khai này cho $\mathcal{A}$. Giá trị $y$ là ảnh qua $f$ của một xâu phân phối đều, giống như mọi $y_{i,b}$ khác, nên khóa công khai có đúng phân phối của trò chơi thật, và khóa này không cho biết gì về $(i^*, b^*)$.

Nếu $\mathcal{A}$ hỏi một chữ ký trên $m$, thì $\mathcal{B}$ biết mọi giá trị cần thiết, trừ khi $m_{i^*} = b^*$. Trong trường hợp đó $\mathcal{B}$ dừng lại và thất bại. Trong trường hợp ngược lại, $\mathcal{B}$ trả lời như người ký sẽ trả lời. Khi $\mathcal{A}$ trả về $(m^*, \sigma^*)$, thuật toán $\mathcal{B}$ trả về $\sigma^*_{i^*}$.

Để đánh giá xác suất thành công, ta so sánh với trò chơi thật, được chơi với cùng các lựa chọn ngẫu nhiên. Gọi $W$ là biến cố $\mathcal{A}$ thắng. Trên biến cố $W$ ta có $m^* \ne m$, nên có một vị trí đầu tiên $j$ với $m^*_j \ne m_j$; nếu không có truy vấn nào, ta đặt $j = 1$. Cặp $(j, m^*_j)$ là một hàm của những gì $\mathcal{A}$ thấy trong trò chơi thật, và những gì $\mathcal{A}$ thấy độc lập với $(i^*, b^*)$. Giả sử $W$ xảy ra, $i^* = j$ và $b^* = m^*_j$. Khi đó $m_{i^*} \ne b^*$, nên $\mathcal{B}$ không dừng lại, và $\mathcal{A}$ thấy đúng trò chơi thật. Kết quả của $\mathcal{A}$ là hợp lệ, nên $f(\sigma^*_{j}) = y_{j, m^*_j} = y$, và $\mathcal{B}$ thành công. Do đó
$$ \Pr[\mathcal{B} \text{ thành công}] \ge \Pr[W \wedge i^* = j \wedge b^* = m^*_j] = \Pr[W] \cdot \frac{1}{2\ell} . $$
Kết quả $\sigma^*_{j}$ không nhất thiết là xâu $x$ đã tạo ra giá trị thách đấu $y$; mọi nghịch ảnh đều được tính.
:::

Với một hàm băm 256 bit, một thông điệp trước hết được băm thành $\ell = 256$ bit, như trong @thm:dsig-hash-and-sign, và $f$ biến 32 byte thành 32 byte. Khi đó một khóa công khai có $2 \cdot 256 \cdot 32 = 16384$ byte, và một chữ ký có $256 \cdot 32 = 8192$ byte. Khóa bí mật có thể ngắn: các $x_{i,b}$ có thể đến từ một hàm giả ngẫu nhiên (@def:owfn-prf) có khóa là một hạt giống ngắn.

Một khóa chỉ được dùng để ký một thông điệp. Một chữ ký thứ hai mở một ô thứ hai trong mỗi cột mà ở đó hai thông điệp khác nhau, và khi đó kẻ tấn công có thể trộn hai chữ ký (@exr:dsig-lamport-two).

## Các dây Winternitz

Winternitz đề xuất ký nhiều bit bằng một giá trị bí mật, trong lược đồ ngày nay được gọi là **chữ ký Winternitz**. Cố định một cơ số $w$, thường là $w = 16$. Một giá trị bí mật $x$ là điểm đầu của một dây $x, f(x), f^2(x), \dots, f^{w-1}(x)$, và điểm cuối của dây là công khai. Một chữ số $a \in \{0, \dots, w - 1\}$ được ký bằng điểm $f^{a}(x)$, và bên kiểm tra áp dụng $f$ thêm $w - 1 - a$ lần và so sánh với điểm cuối. Bất kỳ ai cũng đi tiếp được về phía trước trên một dây, nên một chữ số $a$ được ký theo cách này cũng cho một chữ ký trên mọi chữ số lớn hơn. Một tổng kiểm tra ngăn điều này.

::: algorithm alg:dsig-winternitz (Chữ ký Winternitz)
1. tham số: một cơ số $w$, một độ dài băm $n$ byte, $L_1 = \lceil 8n / \log_2 w \rceil$ và $L_2 = \lfloor \log_2 (L_1 (w - 1)) / \log_2 w \rfloor + 1$, $L = L_1 + L_2$
2. khóa: lấy $L$ xâu phân phối đều $x_1, \dots, x_L$; khóa công khai là $y_i = f^{w-1}(x_i)$ với $1 \le i \le L$
3. các chữ số của $m$: viết giá trị băm của $m$ thành $L_1$ chữ số $a_1, \dots, a_{L_1}$ trong cơ số $w$
4. $\quad$ tính tổng kiểm tra $C = \sum_{i=1}^{L_1} (w - 1 - a_i)$ và viết tổng này thành $L_2$ chữ số $a_{L_1 + 1}, \dots, a_L$ trong cơ số $w$
5. ký: trả về $\sigma_i = f^{a_i}(x_i)$ với $1 \le i \le L$
6. kiểm tra: trả về 1 nếu $f^{w - 1 - a_i}(\sigma_i) = y_i$ với $1 \le i \le L$
:::

Tổng kiểm tra không vượt quá $L_1 (w - 1)$, nên $L_2$ chữ số đủ để chứa tổng này. Với $n = 32$ và $w = 16$, giá trị băm cho $L_1 = 64$ chữ số, tổng kiểm tra không vượt quá $960$ và cần $L_2 = 3$ chữ số, và có $67$ dây. Một chữ ký có $67 \cdot 32 = 2144$ byte, khoảng một phần tư kích thước của lược đồ Lamport. Khóa công khai có thể được thay bằng giá trị băm của nó. Cái giá phải trả là thời gian. Việc sinh khóa tốn $67 \cdot 15 = 1005$ lần tính $f$, và việc ký cộng với việc kiểm tra cũng tốn đúng chừng đó, vì ký một chữ số $a$ tốn $a$ bước và kiểm tra chữ số đó tốn $w - 1 - a$ bước.

Gói `signatures` thực hiện thuật toán với $w = 16$, $n = 32$ và SHA-256 làm bước $f$. @fig:dsig-winternitz cho thấy các dây với một cơ số nhỏ. Các phép thử của gói kiểm tra 67 dây và kích thước 2144 byte. Các phép thử này cũng kiểm tra @prop:dsig-winternitz trên hơn 9800 cặp giá trị băm khác nhau, trong đó giá trị thứ hai không có chữ số nào nhỏ hơn chữ số tương ứng của giá trị thứ nhất.

```go file=examples/C9/signatures/winternitz.go region=winternitz
// The parameters of the text: base w = 16 and hashes of n = 32 bytes, so
// the hash of a message has 64 digits and the checksum, at most 64*15 = 960,
// has 3 digits.
const (
    WotsW    = 16
    WotsN    = 32
    WotsLen1 = 64
    WotsLen2 = 3
    WotsLen  = WotsLen1 + WotsLen2
)

// Chain applies the step f = SHA-256 to x, steps times. Real schemes use a
// different step in each place of each chain; one hash keeps the lesson short.
func Chain(x [WotsN]byte, steps int) [WotsN]byte {
    for i := 0; i < steps; i++ {
        x = sha256.Sum256(x[:])
    }
    return x
}

// WotsDigits returns the digits that the hash h opens: its 64 digits in base
// 16, then the 3 digits of the checksum C = sum of (15 - a_i).
func WotsDigits(h [WotsN]byte) []int {
    d := make([]int, 0, WotsLen)
    for _, b := range h {
        d = append(d, int(b>>4), int(b&15))
    }
    c := 0
    for _, a := range d {
        c += WotsW - 1 - a
    }
    for i := WotsLen2 - 1; i >= 0; i-- {
        d = append(d, (c>>(4*i))&15)
    }
    return d
}

// WotsKey is a key pair: the starts and the ends of the 67 chains.
type WotsKey struct {
    Secret [WotsLen][WotsN]byte
    Public [WotsLen][WotsN]byte
}

// WotsKeyGen reads the starts of the chains from r and walks each chain to
// its end.
func WotsKeyGen(r io.Reader) (*WotsKey, error) {
    k := new(WotsKey)
    for i := range k.Secret {
        if _, err := io.ReadFull(r, k.Secret[i][:]); err != nil {
            return nil, err
        }
        k.Public[i] = Chain(k.Secret[i], WotsW-1)
    }
    return k, nil
}

// Sign opens the point f^a(x_i) in chain i for each digit a. A key may sign
// one message only.
func (k *WotsKey) Sign(msg []byte) [WotsLen][WotsN]byte {
    var sig [WotsLen][WotsN]byte
    for i, a := range WotsDigits(sha256.Sum256(msg)) {
        sig[i] = Chain(k.Secret[i], a)
    }
    return sig
}

// WotsVerify walks each opened point the remaining 15 - a steps and
// compares with the end of the chain.
func WotsVerify(pub *[WotsLen][WotsN]byte, msg []byte, sig *[WotsLen][WotsN]byte) bool {
    for i, a := range WotsDigits(sha256.Sum256(msg)) {
        if Chain(sig[i], WotsW-1-a) != pub[i] {
            return false
        }
    }
    return true
}
```

::: figure fig:dsig-winternitz {fig=c9-dsig-winternitz width=0.86}
Các dây Winternitz với $w = 4$, ba chữ số của thông điệp và hai chữ số của tổng kiểm tra. Mỗi hàng là một dây đi từ giá trị bí mật ở bên trái đến điểm cuối công khai ở bên phải. Các chữ số $(2, 0, 3)$ có tổng kiểm tra $1 + 3 + 0 = 4$, được viết là $(1, 0)$ trong cơ số 4, và chữ ký mở các điểm được đánh dấu. Chương trình kiểm tra cả 64 thông điệp: với hai thông điệp khác nhau, có một hàng nào đó của thông điệp thứ hai có điểm đánh dấu nằm bên trái điểm đánh dấu của thông điệp thứ nhất.
:::

::: proposition prop:dsig-winternitz (Không thông điệp nào trội hơn thông điệp khác)
Với một giá trị băm của thông điệp có các chữ số $a = (a_1, \dots, a_{L_1})$, đặt $v(a) = (a_1, \dots, a_L)$ là các chữ số này cùng với các chữ số của tổng kiểm tra, như trong @alg:dsig-winternitz. Nếu $a \ne a'$ thì $v(a')_i < v(a)_i$ với một $i$ nào đó.
:::

Chứng minh là @exr:dsig-winternitz. Nếu $a'_i \ge a_i$ với mọi $i \le L_1$ và $a' \ne a$, thì tổng kiểm tra của $a'$ nhỏ hơn tổng kiểm tra của $a$, và một số nhỏ hơn có một chữ số nhỏ hơn ở một vị trí nào đó. Vậy một chữ ký trên $a$ không bao giờ cho một chữ ký trên $a'$ chỉ bằng các bước đi về phía trước. Trên một dây $i$ nào đó, kẻ giả mạo cần điểm $f^{a'_i}(x_i)$, là điểm đứng trước điểm $f^{a_i}(x_i)$ mà kẻ giả mạo đã thấy.

Ở đây chứng minh độ an toàn cần nhiều hơn tính một chiều của $f$. Kẻ giả mạo phải đi lùi trên một dây, nhưng kẻ giả mạo không bắt đầu từ $f(x)$ với một $x$ phân phối đều. Kẻ giả mạo bắt đầu từ $f^{a_i}(x_i)$, một điểm sau $a_i$ bước, và phân phối của một điểm như vậy có thể khác xa phân phối đều. Một hàm một chiều có thể dễ nghịch đảo trên các giá trị của phép lặp thứ hai của hàm [@bonehshoup2023, Bài tập 14.16]. Vì vậy chứng minh đòi hỏi $f$ là một chiều trên các phép lặp của nó: với mỗi $j$ thỏa mãn $1 \le j \le w - 1$, việc tìm một nghịch ảnh của $f^j(x)$ với $x$ phân phối đều phải là việc khó. Vấn đề thứ hai là kẻ giả mạo hoàn toàn không cần tìm một điểm trên dây cũ. Kẻ giả mạo có thể đưa ra một $z$ bất kỳ với $f^{w - 1 - a'_i}(z) = y_i$, tức là một dây mới gặp dây cũ ở một chỗ nào đó. Tại chỗ hai dây gặp nhau lần đầu, hai đầu vào của $f$ có cùng một giá trị. Nếu điểm gặp nhau nằm sau điểm mà chữ ký đã cho thấy, thì kẻ giả mạo biết cả hai đầu vào, và kẻ giả mạo đã tìm được một va chạm của $f$. Vậy lập luận của ta cũng dùng giả thiết rằng rất khó tìm được một va chạm của $f$. Boneh và Shoup định nghĩa tính một chiều khi lặp, phát biểu định lý và nêu ý tưởng chứng minh [@bonehshoup2023, Mục 14.3]. Các lược đồ đang được dùng lấy những hàm khác nhau cho các bước của một dây: hàm băm được áp dụng cùng với một giá trị công khai chỉ rõ dây và bước.

## Nhiều thông điệp từ một cây các khóa

Một khóa cho một thông điệp ít có ích. Năm 1989, câu trả lời của Merkle là một cây [@merkle1989b]. Tạo $2^h$ cặp khóa $(pk_1, sk_1), \dots, (pk_{2^h}, sk_{2^h})$ của một lược đồ dùng một lần, và băm các khóa công khai vào một cây Merkle (@def:hmsg-merkle-tree). Gốc là khóa công khai mới, cùng với khóa $s$ của hàm băm. Người ký giữ một bộ đếm $j$ trong khóa bí mật của mình. Thông điệp thứ $j$, là $m$, được ký bằng khóa thứ $j$, và chữ ký là
$$ \sigma = (j, \; pk_j, \; \sigma_j, \; \pi_j) , $$
trong đó $\sigma_j = \mathrm{Sign}_{sk_j}(m)$ và $\pi_j$ là bằng chứng cho thấy $pk_j$ là lá thứ $j$ của cây. Bên kiểm tra xét chữ ký $\sigma_j$ dưới khóa $pk_j$ và đối chiếu bằng chứng $\pi_j$ với gốc. Sau đó người ký tăng $j$ thêm một.

Lược đồ này là lược đồ có trạng thái: người ký phải thay đổi khóa bí mật của mình sau mỗi chữ ký. Các thuật toán của @def:dsig-scheme không làm như vậy. Hãy hiểu trò chơi của @def:dsig-unforgeable với một người ký giữ bộ đếm của mình giữa các truy vấn, và với nhiều nhất là $2^h$ truy vấn.

::: example ex:dsig-merkle-eight (Một cây tám khóa)
Lấy $h = 3$, tức là tám khóa dùng một lần, ở các lá $1, \dots, 8$. Thông điệp thứ sáu được ký bằng $sk_6$. Bằng chứng của thông điệp này chứa ba giá trị băm: lá 5, nút nằm trên các lá 7 và 8, và nút nằm trên các lá 1 đến 4. Với các giá trị này, bên kiểm tra tính nút nằm trên 5 và 6, rồi nút nằm trên 5 đến 8, rồi gốc, như trong @fig:dsig-merkle. Với $h = 20$, cây đủ cho $2^{20} = 1048576$ thông điệp, và bằng chứng có 20 giá trị băm, tức là 640 byte với các giá trị băm 32 byte. Khi đó việc sinh khóa tạo $2^{20}$ khóa dùng một lần, nhưng người ký có thể tính lại các khóa này từ một hạt giống khi cần.
:::

::: figure fig:dsig-merkle {fig=c9-dsig-merkle width=0.86}
Một cây Merkle trên tám khóa công khai dùng một lần. Chữ ký bằng khóa 6 mang $pk_6$, một chữ ký dùng một lần dưới khóa này, và ba giá trị băm được tô. Bên kiểm tra tính các nút trên đường đi được đánh dấu cho đến gốc, là khóa công khai.
:::

::: theorem thm:dsig-merkle-many (Một cây các khóa dùng một lần)
Cho $\Pi_1$ là một lược đồ chữ ký dùng một lần và $(\mathrm{Gen}_H, H)$ là một hàm băm, và cho $\Pi$ là lược đồ cây ở trên với $2^h$ lá. Cho $\mathcal{A}$ là một kẻ tấn công chống lại $\Pi$ với nhiều nhất là $2^h$ truy vấn. Khi đó có một kẻ tấn công $\mathcal{B}_1$ chống lại $\Pi_1$ với nhiều nhất là một truy vấn và một kẻ tấn công $\mathcal{B}_2$ chống lại hàm băm, mỗi kẻ tấn công chạy trong thời gian xấp xỉ thời gian của $\mathcal{A}$ cộng với thời gian sinh cây, với
$$ \mathrm{Adv}_{\Pi}(\mathcal{A}) \le 2^h \, \mathrm{Adv}_{\Pi_1}(\mathcal{B}_1) + \Pr[\mathcal{B}_2 \text{ tìm được một va chạm}] . $$
:::

::: proof
Gọi kết quả của $\mathcal{A}$ là $m^*$ và $\sigma^* = (j^*, pk^*, \sigma_1^*, \pi^*)$, và gọi $W$ là biến cố $\mathcal{A}$ thắng. Ta chia $W$ theo việc $pk^* = pk_{j^*}$ có đúng hay không.

Nếu $pk^* \ne pk_{j^*}$, thì bằng chứng $\pi^*$ cho thấy một giá trị ở lá $j^*$ khác với lá ở vị trí đó, và bên kiểm tra chấp nhận bằng chứng này. Theo @thm:hmsg-merkle-tree, hai đường đi cho một va chạm của $H^s$. Vậy $\mathcal{B}_2$ nhận $s$, tự tạo cả $2^h$ cặp khóa, chạy $\mathcal{A}$ và trả lời các truy vấn như người ký sẽ trả lời, rồi đọc va chạm từ hai đường đi. Điều này chặn trên $\Pr[W \wedge pk^* \ne pk_{j^*}]$ bởi xác suất thành công của $\mathcal{B}_2$.

Nếu $pk^* = pk_{j^*}$, thì $\sigma_1^*$ là một chữ ký hợp lệ trên $m^*$ dưới $pk_{j^*}$. Khóa $j^*$ đã ký nhiều nhất là một thông điệp, và thông điệp đó không phải là $m^*$, vì $\mathcal{A}$ chưa bao giờ hỏi $m^*$. Kẻ tấn công $\mathcal{B}_1$ nhận một khóa công khai $pk$ của $\Pi_1$. Kẻ tấn công này lấy $j_0$ theo phân phối đều trong $1, \dots, 2^h$, đặt $pk$ ở lá $j_0$, tự tạo các cặp khóa khác và $s$, và dựng cây. Kẻ tấn công $\mathcal{B}_1$ trả lời truy vấn thứ $j_0$ bằng truy vấn duy nhất của mình tới máy tiên tri của chính mình, và trả lời các truy vấn khác bằng các khóa của chính mình. Cuối cùng $\mathcal{B}_1$ trả về $(m^*, \sigma_1^*)$. Những gì $\mathcal{A}$ thấy giống như trong trò chơi thật và không phụ thuộc vào $j_0$. Vậy $j^* = j_0$ với xác suất $2^{-h}$, độc lập với biến cố trên, và khi đó $\mathcal{B}_1$ thắng. Do đó $\Pr[W \wedge pk^* = pk_{j^*}] \le 2^h \, \mathrm{Adv}_{\Pi_1}(\mathcal{B}_1)$, và cộng hai trường hợp lại ta được cận cần chứng minh.
:::

Với lược đồ Lamport hoặc các dây Winternitz trên một hàm băm, toàn bộ lược đồ chỉ dựa trên các tính chất của hàm băm. Theo những gì người ta biết, các lược đồ như vậy chống lại được một máy tính lượng tử, và Chương 11 trở lại với các lược đồ này. Bộ đếm là điểm yếu của các lược đồ này: một người ký khôi phục một bản sao cũ của khóa của mình sẽ ký hai thông điệp bằng cùng một khóa. Một cây các khóa dùng một lần với lá được chọn ngẫu nhiên thì không cần bộ đếm, nhưng khi đó theo bài toán ngày sinh, hai thông điệp sẽ rơi vào cùng một lá (@exr:dsig-stateless).

::: check chk:dsig-one-time
1. Trong @ex:dsig-lamport-three, những giá trị nào tạo thành chữ ký trên $010$?
2. Với $w = 16$ và $n = 32$, tổng kiểm tra lớn nhất là bao nhiêu? Một giá trị băm có cả 64 chữ số đều bằng $15$ mở những điểm nào?
3. Một lược đồ cây có $h = 10$. Lược đồ này ký được bao nhiêu thông điệp, và một bằng chứng chứa bao nhiêu giá trị băm?
:::
