---
title: "Dấu vân tay"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/03-fing-fingerprints.md
source_hash: "fcfd75b4"
translator: agent
reviewed_by: ""
---

D12, Chương 10 định nghĩa dấu vân tay của một từ cho phép tìm kiếm của Rabin và Karp (@def:str-fingerprint). Cho $q$ là một số nguyên tố lớn hơn mọi chữ cái, và cho $b \in \{0, \dots, q - 1\}$. Dấu vân tay của $x = x_0 \cdots x_{m-1}$ là $h_b(x) = \bigl(\sum_j x_j b^{m-1-j}\bigr) \bmod q$. Theo @thm:str-rabin-karp, hai từ khác nhau có độ dài $m$ có cùng dấu vân tay với xác suất nhiều nhất $(m - 1)/q$ khi $b$ phân phối đều. Ở đây ta dùng cùng dấu vân tay đó cho các từ trên hai chữ cái $0$ và $1$, và đếm số bit mà nó tiết kiệm.

## Đa thức trên một trường nguyên tố

Với một xâu $a = a_1 a_2 \cdots a_n$ gồm $n$ bit, đặt
$$ A(z) = \sum_{i=1}^{n} a_i z^{n-i} . $$ {#eq:fing-string-polynomial}
Với một số nguyên tố $p$ và một điểm $r \in \{0, \dots, p - 1\}$, số $A(r) \bmod p$ là dấu vân tay $h_r(a)$ của D12, với $q = p$. Ta tính nó bằng quy tắc Horner, với một phép nhân và một phép cộng theo môđun $p$ cho mỗi bit.

```go file=examples/D15/fingerprint/fingerprint.go region=fingerprint
// Fingerprint returns (b_1 x^(n-1) + b_2 x^(n-2) + ... + b_n) mod p for the bit string b_1 ... b_n, computed
// by Horner's rule. This is the order of the letters of the fingerprint of D12 Chapter 10.
func Fingerprint(bits string, x, p int64) int64 {
    v := int64(0)
    for _, ch := range bits {
        v = (v*x + int64(ch-'0')) % p
    }
    return v
}
```

::: proposition prop:fing-poly-fingerprint (Dấu vân tay của các xâu) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Cho $n \ge 1$, cho $p$ là một số nguyên tố, và cho $a$ và $b$ là các xâu gồm $n$ bit với các đa thức $A$ và $B$ của @eq:fing-string-polynomial. Cho $r$ phân phối đều trong $\{0, 1, \dots, p - 1\}$. Nếu $a = b$ thì $A(r) \equiv B(r) \pmod p$ với mọi $r$. Nếu $a \ne b$ thì
$$ \mathbb{P}\bigl(A(r) \equiv B(r) \pmod p\bigr) \le \frac{n - 1}{p} . $$
:::

::: proof
Nếu $a = b$ thì $A = B$. Cho $a \ne b$, và đọc $A - B$ như một đa thức trên trường $\mathbb{F}_p$. Các hệ số $a_i - b_i$ của nó nằm trong $\{-1, 0, 1\}$, và có ít nhất một hệ số là $\pm 1$. Vì $p \ge 2$, hệ số này khác $0$ trong $\mathbb{F}_p$. Vậy $A - B$ là một đa thức khác không có bậc nhiều nhất $n - 1$ trên $\mathbb{F}_p$. Bổ đề Schwartz-Zippel (@thm:gmx-schwartz-zippel), với một biến và $S = \mathbb{F}_p$, chặn xác suất để $A(r) - B(r) = 0$ bởi $(n - 1)/p$. Đây cũng là phần 1 của @thm:str-rabin-karp.
:::

::: example ex:fing-eleven (Hai xâu theo môđun 11)
Cho $a = 10110010$ và $b = 10100011$, và cho $p = 11$. Hai xâu khác nhau ở các bit $4$ và $8$, nên $A(z) - B(z) = z^4 - 1$. Bảng sau cho các dấu vân tay theo môđun $11$ tại cả mười một điểm.

| $r$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $A(r)$ | $0$ | $4$ | $2$ | $6$ | $2$ | $7$ | $0$ | $4$ | $2$ | $8$ | $9$ |
| $B(r)$ | $1$ | $4$ | $9$ | $3$ | $0$ | $10$ | $3$ | $2$ | $10$ | $4$ | $9$ |

Chúng chỉ khớp nhau tại $r = 1$ và $r = 10$, hai nghiệm của $z^4 - 1$ theo môđun $11$. Vậy phép kiểm tra sai với xác suất $\frac{2}{11}$, trong khi @prop:fing-poly-fingerprint cho cận $\frac{7}{11}$. @fig:fing-poly vẽ hai đa thức. Ở đây số nguyên tố $11$ nhỏ để bảng vừa trang. Cận chỉ cần $p$ là số nguyên tố.
:::

::: figure fig:fing-poly {fig=d15-fing-poly width=0.85}
Các giá trị của $A(r) \bmod 11$ (chấm đặc) và $B(r) \bmod 11$ (chấm rỗng) với $r = 0, \dots, 10$, cho các xâu $a = 10110010$ và $b = 10100011$. Hai đa thức bậc $7$ chỉ khớp nhau tại $r = 1$ và $r = 10$, được khoanh tròn.
:::

## Giao thức

Bây giờ ta trở lại với Alice và Bob. Ta cố định mô hình trước khi đếm. Alice giữ $x \in \{0, 1\}^n$ và Bob giữ $y \in \{0, 1\}^n$. Họ muốn có giá trị của hàm $\mathrm{EQ}(x, y)$, bằng $1$ nếu $x = y$ và bằng $0$ nếu không. Cả hai biết $n$ và giao thức. Họ lần lượt gửi các bit, và cuối cùng cả hai phải biết câu trả lời.

**Dấu vân tay kiểm tra tính bằng nhau** hoạt động như sau. Cả hai dùng số nguyên tố nhỏ nhất $p > n^2$, chỉ phụ thuộc vào $n$. Theo định đề Bertrand, mà ta dùng không chứng minh (nó được chứng minh trong T1, Chương 10), có một số nguyên tố trong mỗi khoảng $(k, 2k]$, nên $p \le 2n^2$. Alice chọn $r$ đều từ $\{0, \dots, p - 1\}$ bằng các bit ngẫu nhiên của riêng cô. Cô gửi $r$ và $A(r) \bmod p$, mỗi số viết bằng $\lceil \log_2 p \rceil$ bit. Bob gửi $1$ nếu $B(r) \bmod p$ là cùng một số, và gửi $0$ nếu không.

Giao thức gửi $2\lceil \log_2 p \rceil + 1 \le 2\lceil \log_2(2n^2) \rceil + 1$ bit. Sai số là một phía: nếu $x = y$, Bob luôn gửi $1$. Nếu $x \ne y$, theo @prop:fing-poly-fingerprint, Bob gửi $1$ với xác suất nhiều nhất $(n - 1)/p < (n - 1)/n^2 < \frac{1}{n}$. Với $n = 10^6$, $\lceil \log_2(2 \cdot 10^{12}) \rceil = 41$, nên giao thức gửi nhiều nhất $83$ bit ($81$ với $p = 10^{12} + 39$), và nó sai với xác suất nhỏ hơn $10^{-6}$. Một số nguyên tố lớn hơn $2n^2$ cũng dùng được, với thêm vài bit.

::: example ex:fing-protocol-small (Một lần chạy với bốn bit)
Cho $n = 4$, nên $p = 17$, số nguyên tố nhỏ nhất lớn hơn $16$. Alice giữ $x = 1100$ và Bob giữ $y = 0011$. Khi đó $A(z) = z^3 + z^2$ và $B(z) = z + 1$, và
$$ A(z) - B(z) = z^3 + z^2 - z - 1 = (z - 1)(z + 1)^2 . $$
Theo môđun $17$, đa thức này bằng $0$ chỉ tại $r = 1$ và $r = 16$, vì $-1 \equiv 16$. Vậy Bob gửi câu trả lời sai $1$ với xác suất $\frac{2}{17}$, dưới cận $\frac{3}{17}$ của @prop:fing-poly-fingerprint. Giả sử Alice rút được $r = 2$. Cô gửi $2$ và $A(2) = 12$, còn Bob tính được $B(2) = 3$, nên anh gửi $0$.

Ở đây giao thức gửi $2 \cdot 5 + 1 = 11$ bit. Alice có thể gửi cả $x$ với $4$ bit, và Bob gửi câu trả lời với $1$ bit. Vậy với $n = 4$, dấu vân tay tốn hơn giao thức đơn giản. Phần lợi đến với $n$ lớn hơn. Với $n = 64$ ta có $4096 < p \le 8192$, nên $\lceil \log_2 p \rceil = 13$, và giao thức gửi $27$ bit, so với $65$ bit.
:::

## Không giao thức tất định nào ngắn

Một giao thức tất định không có bit ngẫu nhiên. Ta mô tả nó bằng một cây.

::: definition def:fing-protocol (Giao thức tất định) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Một giao thức tất định cho các đầu vào $x \in \{0, 1\}^n$ của Alice và $y \in \{0, 1\}^n$ của Bob là một cây nhị phân hữu hạn có gốc với các nhãn sau. Mỗi nút trong thuộc về Alice hoặc Bob. Một nút $v$ của Alice mang một hàm $f_v : \{0, 1\}^n \to \{0, 1\}$, và một nút của Bob mang một hàm $g_v : \{0, 1\}^n \to \{0, 1\}$. Mỗi lá mang một câu trả lời $0$ hoặc $1$. Lần chạy trên $(x, y)$ bắt đầu ở gốc. Tại một nút của Alice, nó đi tới con trái nếu $f_v(x) = 0$ và tới con phải nếu $f_v(x) = 1$, và tại một nút của Bob, nó dùng $g_v(y)$ theo cùng cách đó. Đầu ra là câu trả lời của lá nơi lần chạy kết thúc. Chi phí là độ sâu của cây, tức số bit lớn nhất được gửi trong một lần chạy. Giao thức tính $\mathrm{EQ}$ nếu đầu ra của nó là $\mathrm{EQ}(x, y)$ với mọi $x$ và $y$.
:::

Mỗi bước của một lần chạy là một bit, do người chủ của nút gửi. Cả hai người chơi thấy mọi bit, nên cả hai biết lá và câu trả lời. Câu trả lời là một phần của chi phí: trong giao thức đơn giản, Alice gửi $n$ bit của cô, và Bob gửi câu trả lời bằng thêm một bit. Vậy giao thức này tốn $n + 1$.

::: proposition prop:fing-equality-lower (Tính bằng nhau cần n + 1 bit) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Cho $n \ge 1$. Mọi giao thức tất định tính $\mathrm{EQ}$ trên các xâu gồm $n$ bit có chi phí ít nhất $n + 1$.
:::

::: proof
Bước 1: các đầu vào tới được một nút tạo thành một hình chữ nhật. Với một nút $v$, gọi $S_v$ là tập các cặp $(x, y)$ mà lần chạy của chúng đi qua $v$. Ta chứng minh bằng quy nạp theo độ sâu của $v$ rằng $S_v = X_v \times Y_v$ với các tập $X_v$ và $Y_v$ nào đó. Với gốc, $S_v = \{0, 1\}^n \times \{0, 1\}^n$. Cho $v$ là một nút của Alice với $S_v = X_v \times Y_v$. Một lần chạy trong $S_v$ đi tới con trái khi và chỉ khi $f_v(x) = 0$. Vậy con trái có tập $\{x \in X_v : f_v(x) = 0\} \times Y_v$, và con phải có tập $\{x \in X_v : f_v(x) = 1\} \times Y_v$. Với một nút của Bob, điều tương tự đúng với $g_v(y)$ và thừa số thứ hai.

Bước 2: $2^n$ cặp $(x, x)$ kết thúc ở $2^n$ lá khác nhau. Mỗi lần chạy trên một cặp $(x, x)$ kết thúc ở một lá với câu trả lời $1$. Giả sử các lần chạy trên $(x, x)$ và $(x', x')$ kết thúc ở cùng một lá $\ell$, với $x \ne x'$. Theo bước 1, $S_\ell = X_\ell \times Y_\ell$ với $x, x' \in X_\ell$ và $x, x' \in Y_\ell$. Vậy $(x, x') \in S_\ell$, và lần chạy trên $(x, x')$ cũng kết thúc ở $\ell$ và cho đầu ra $1$. Nhưng $\mathrm{EQ}(x, x') = 0$, nên giao thức sai. Đây là một mâu thuẫn.

Bước 3: phép đếm. Lần chạy trên cặp $(0^n, 1^n)$ kết thúc ở một lá với câu trả lời $0$, và lá này không phải là một trong các lá của bước 2. Vậy cây có ít nhất $2^n + 1$ lá. Một cây nhị phân có độ sâu $h$ có nhiều nhất $2^h$ lá. Do đó $2^h \ge 2^n + 1$, và $h \ge n + 1$.
:::

Tập các cặp $(x, x)$ trong bước 2 là một tập đánh lừa: không có hai cặp nào của nó chung một lá. Vậy chính tính ngẫu nhiên làm cho dấu vân tay có ích. Các bit ngẫu nhiên hạ chi phí từ $n + 1$ bit xuống khoảng $4 \log_2 n$ bit. Một bài tập chỉ ra rằng một giao thức trong đó mỗi người chơi chỉ có các bit ngẫu nhiên riêng vẫn cần khoảng $\frac{1}{2} \log_2 n$ bit.

::: pitfall pit:fing-not-prime (Một môđun không nguyên tố)
Cận của số nghiệm cần một trường. Theo môđun $8$, đa thức $z^2 - 1$ bậc $2$ có bốn nghiệm $1$, $3$, $5$ và $7$. Vậy các dấu vân tay theo môđun một lũy thừa của hai, cỡ tự nhiên của một từ máy, mất cận của @prop:fing-poly-fingerprint.
:::

::: check chk:fing-fingerprints

1. Với $n = 1000$, giao thức có thể dùng số nguyên tố $p = 1000003$. Cho biết số bit được gửi và cận của sai số.
2. Trong bước 2 của chứng minh @prop:fing-equality-lower, cặp đầu vào nào cho mâu thuẫn?
3. Một người bạn muốn tiết kiệm bit bằng cách chỉ gửi $A(r) \bmod p$, với $r = 1$ cố định. Tìm hai xâu gồm $3$ bit mà cách này thất bại với mọi số nguyên tố $p$.
:::
