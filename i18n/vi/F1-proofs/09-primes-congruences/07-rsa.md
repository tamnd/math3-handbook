---
title: RSA với các số nhỏ
source: content/F1-proofs/09-primes-congruences/07-rsa.md
source_hash: "c61f7ef9"
translator: agent
reviewed_by: ""
---

Alice muốn gửi cho Bob một số bí mật qua internet, nơi ai cũng đọc được các tin nhắn. Alice và Bob chưa bao giờ gặp nhau, nên họ không có chung mật mã nào. Bob có thể công bố cho cả thế giới cách mã hóa một tin nhắn gửi cho anh, mà vẫn là người duy nhất đọc được nó không? Năm 1977, Ron Rivest, Adi Shamir và Leonard Adleman đã tìm ra một cách. Cách này chỉ dùng các định lý của chương này, và ngày nay nó bảo vệ phần lớn lưu lượng trên internet.

## Lược đồ

Bob làm ổ khóa và bí mật của mình qua ba bước.

1. Anh chọn hai số nguyên tố khác nhau $p$ và $q$, và tính $n = pq$ và $\varphi(n) = (p - 1)(q - 1)$.
2. Anh chọn một số mũ $e$ với $\gcd(e, \varphi(n)) = 1$.
3. Anh tính nghịch đảo $d$ của $e$ theo môđun $\varphi(n)$ (@prop:inverse-mod-n), với $1 \leq d < \varphi(n)$.

Cặp $(n, e)$ là **khóa công khai** của Bob. Anh công bố nó. Các số $p$, $q$ và $d$ là bí mật của anh. Để gửi một tin nhắn $m$ với $0 \leq m < n$, Alice tính
$$ c = m^e \bmod n $$
và gửi $c$. Bob tính $c^d \bmod n$, và mệnh đề sau cho thấy kết quả là $m$. Lược đồ này là **RSA**, theo chữ cái đầu của tên ba người tìm ra nó.

::: example ex:pc-rsa-small (Một khóa RSA nhỏ)
Bob chọn $p = 61$ và $q = 53$. Khi đó $n = 3233$ và $\varphi(n) = 60 \cdot 52 = 3120$. Anh chọn $e = 17$, là số nguyên tố và không chia hết 3120. Để tìm $d$, anh chạy thuật toán Euclid: $3120 = 183 \cdot 17 + 9$, $17 = 1 \cdot 9 + 8$ và $9 = 1 \cdot 8 + 1$. Đi ngược lại, $1 = 2 \cdot 3120 - 367 \cdot 17$, nên $d \equiv -367 \equiv 2753 \pmod{3120}$. Kiểm tra: $17 \cdot 2753 = 46801 = 15 \cdot 3120 + 1$.

Alice muốn gửi $m = 65$. Cô tính $65^{17} \bmod 3233 = 2790$ bằng phép bình phương và nhân (@alg:modpow), và gửi 2790. Bob tính $2790^{2753} \bmod 3233 = 65$. @fig:rsa-flow cho thấy ai biết điều gì.
:::

::: figure fig:rsa-flow {fig=f1-rsa-flow width=0.95}
Ví dụ RSA. Bob công bố $(3233, 17)$. Alice mã hóa $m = 65$ thành $c = 65^{17} \bmod 3233 = 2790$, và gửi nó qua kênh mở, trong khung nét đứt, nơi ai cũng đọc được. Bob giải mã nó bằng $d = 2753$. Chỉ Bob biết bí mật nằm dưới khung của anh: $p = 61$, $q = 53$ và $d$.
:::

## Vì sao lược đồ hoạt động

::: proposition prop:pc-rsa-correct (RSA giải mã đúng)
Cho $p \neq q$ là các số nguyên tố, $n = pq$, và $ed \equiv 1 \pmod{(p - 1)(q - 1)}$ với $e, d \geq 1$. Khi đó $m^{ed} \equiv m \pmod{n}$ với mỗi số nguyên $m$.
:::

::: proof
Viết $ed = 1 + k(p - 1)(q - 1)$ với $k \geq 0$. Trước hết ta chỉ ra $m^{ed} \equiv m \pmod{p}$, trong hai trường hợp.

Nếu $p \mid m$ thì cả hai vế đều $\equiv 0 \pmod{p}$.

Nếu $p \nmid m$ thì $m^{p-1} \equiv 1 \pmod{p}$ theo định lý Fermat nhỏ (@thm:fermat-little). Vậy
$$ m^{ed} = m \cdot \left(m^{p-1}\right)^{k(q-1)} \equiv m \cdot 1 = m \pmod{p} . $$
Tương tự, $m^{ed} \equiv m \pmod{q}$. Vậy $m^{ed}$ và $m$ đều là nghiệm của hệ $x \equiv m \pmod{p}$, $x \equiv m \pmod{q}$. Các số nguyên tố $p$ và $q$ nguyên tố cùng nhau, nên tính duy nhất trong @thm:chinese-remainder cho $m^{ed} \equiv m \pmod{pq}$.
:::

::: lean prop:pc-rsa-correct
:::

Vậy Bob nhận được $c^d = (m^e)^d = m^{ed} \equiv m \pmod{n}$, và vì $0 \leq m < n$, số dư chính là $m$. Ba bước của Bob và các phép tính của Alice và Bob đều là những chương trình ngắn. Phép lũy thừa dùng gói ở @sec:fermat-euler.

```go file=examples/F1/rsa/rsa.go region=keygen
// NewKey makes a key from two different primes p and q and an exponent e. The
// secret exponent d is the inverse of e modulo (p-1)(q-1), so e must be
// coprime to (p-1)(q-1). NewKey does not check that p and q are prime.
func NewKey(p, q, e uint64) (Key, error) {
    phi := (p - 1) * (q - 1)
    d, ok := inverse(e, phi)
    if !ok {
        return Key{}, errors.New("rsa: e has no inverse modulo (p-1)(q-1)")
    }
    return Key{N: p * q, E: e, D: d}, nil
}
```

```go file=examples/F1/rsa/rsa.go region=crypt
// Encrypt turns a message 0 <= m < N into m^E mod N. Anyone can do this.
func (k Key) Encrypt(m uint64) uint64 { return modpow.Pow(m, k.E, k.N) }

// Decrypt turns c back into c^D mod N. Only the owner of D can do this.
func (k Key) Decrypt(c uint64) uint64 { return modpow.Pow(c, k.D, k.N) }
```

## Vì sao người ta tin rằng nó an toàn

Ai cũng biết $n$ và $e$. Để tìm $d$, kẻ tấn công cần $\varphi(n)$. Nếu kẻ tấn công biết $\varphi(n) = n - p - q + 1$, thì người đó biết $p + q$ và $pq$, và $p$ và $q$ là các nghiệm của một phương trình bậc hai. Vậy tìm $\varphi(n)$ khó ngang với phân tích $n$ ra thừa số. Với $n = 3233$, phép chia thử của @prop:pc-trial-division tìm ra $61$ ngay lập tức. Với các số nguyên tố có 300 chữ số mỗi số, $n$ có khoảng 600 chữ số, và không phương pháp nào đã biết có thể phân tích nó trong một đời người. Tuy vậy, chưa ai chứng minh được rằng việc phân tích ra thừa số là khó. Sự an toàn của RSA là một niềm tin, dựa trên việc rất nhiều người đã không tìm được một phương pháp nhanh. Nó không phải là một định lý.

::: pitfall pit:pc-rsa-toy
Đừng dùng lược đồ của mục này, hay gói Go, để bảo vệ dữ liệu thật. Các số nguyên tố nhỏ bị phép chia thử tìm ra trong chốc lát. Số nguyên tố lớn cũng chưa đủ. Nếu Alice gửi cùng một tin nhắn ngắn hai lần, nó cho cùng một $c$. Nếu $m$ nhỏ, thì $m^e$ có thể nhỏ hơn $n$, và một phép khai căn bậc $e$ thông thường sẽ lấy lại được $m$. Các hệ thống thật thêm phần đệm ngẫu nhiên vào mỗi tin nhắn và tuân theo các tiêu chuẩn đã công bố. Lời chú thích ở đầu gói Go cũng nói như vậy.
:::

::: check chk:pc-rsa
1. Bob chọn $p = 5$, $q = 11$ và $e = 3$. Hãy tìm $n$, $\varphi(n)$ và $d$. Hãy mã hóa $m = 2$, rồi giải mã kết quả.
2. Vì sao $e$ phải nguyên tố cùng nhau với $\varphi(n)$?
3. Vì sao chứng minh của @prop:pc-rsa-correct cần xét riêng trường hợp $p \mid m$? Hãy cho một tin nhắn $m$ với $0 < m < 3233$ chia hết cho 61.
:::
