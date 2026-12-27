---
title: "Ước lượng Krichevsky-Trofimov"
source: content/P5-information-theory/06-universal-coding/03-lziv-kt.md
source_hash: "5569371a"
translator: agent
reviewed_by: ""
---

Phương pháp thứ hai của @sec:lziv-opening cộng một nửa vào mỗi số đếm. Vì sao lại là một nửa, và phương pháp này tốn nhiều nhất bao nhiêu? Trước hết ta tính tích của mọi xác suất của một văn bản. Sau đó ta tìm một cận trên của độ hối tiếc cho từng văn bản riêng lẻ.

::: definition def:lziv-kt (Ước lượng Krichevsky-Trofimov) {lean="none: chưa có trong Mathlib"}
Giả sử một từ gồm các bit có $a$ số 0 và $b$ số 1. **Ước lượng Krichevsky-Trofimov** cho bit tiếp theo các xác suất
$$ \text{cho số 0: } \frac{a + \frac12}{a + b + 1} , \qquad \text{cho số 1: } \frac{b + \frac12}{a + b + 1} . $$ {#eq:lziv-kt}
:::

::: proposition prop:lziv-kt-product (Tích của các xác suất) {lean="none: chưa có trong Mathlib"}
Giả sử một văn bản có $a$ số 0 và $b$ số 1, theo thứ tự tùy ý. Tích của các xác suất của các bit trong văn bản là
$$ \kappa(a, b) = \frac{\frac12 \cdot \frac32 \cdots (a - \frac12) \cdot \frac12 \cdot \frac32 \cdots (b - \frac12)}{(a + b)!} , $$ {#eq:lziv-kt-product}
trong đó một tích rỗng bằng 1. Tích này cũng là một trung bình trên tất cả các đồng xu:
$$ \kappa(a, b) = \int_0^1 \theta^b (1 - \theta)^a \, \frac{d\theta}{\pi \sqrt{\theta (1 - \theta)}} . $$ {#eq:lziv-kt-mixture}
:::

::: proof
Các mẫu số của các xác suất là $1, 2, \ldots, a + b$, và tích của chúng là $(a + b)!$. Các tử số của các số 0 là $\frac12, \frac32, \ldots, a - \frac12$ theo thứ tự này, dù các số 0 đứng ở đâu. Với các số 1 cũng vậy. Điều này chứng minh công thức thứ nhất.

Gọi $I(a, b)$ là tích phân. Với hàm beta, ta có $I(a, b) = \frac1\pi \mathrm{B}(b + \frac12, a + \frac12)$. Theo phần 2 của @prop:cl-beta-function,
$$ I(a, b + 1) = \frac{b + \frac12}{a + b + 1} \, I(a, b) , $$
và theo tính đối xứng ở phần 1, điều tương tự đúng với $a$. Đây là các thừa số của @eq:lziv-kt. Còn phải kiểm tra rằng $I(0, 0) = 1$. Đổi biến $\theta = \sin^2 u$ với $0 < u < \frac\pi2$. Khi đó $d\theta = 2 \sin u \cos u \, du$ và $\sqrt{\theta (1 - \theta)} = \sin u \cos u$, nên $I(0, 0) = \frac1\pi \int_0^{\pi/2} 2 \, du = 1$.
:::

Vậy mã biết học là một phân phối trên các văn bản, và phân phối này có hai giai đoạn: rút một đồng xu $\theta$ với mật độ $\frac1{\pi \sqrt{\theta(1 - \theta)}}$, rồi tung đồng xu đó $n$ lần. Mật độ này có nhiều trọng số hơn ở gần 0 và gần 1, như @fig:lziv-beta cho thấy. Một trung bình như vậy của các phân phối được gọi là một hỗn hợp.

::: figure fig:lziv-beta {fig=p5-lziv-beta panels=2 width=1.0}
Bên trái: mật độ $\frac{1}{\pi \sqrt{\theta (1 - \theta)}}$ của các đồng xu trong hỗn hợp. Đường nét đứt là mật độ đều. Bên phải: niềm tin của mỗi hỗn hợp về đồng xu sau từ 00000001 có bảy số 0 và một số 1. Cả hai mật độ đã dịch sang trái, và đỉnh của đường cong nét liền gần 0 hơn.
:::

Nếu ta dùng mật độ đều thì sao? Khi đó cùng các bước trên cho tích phân $\mathrm{B}(b + 1, a + 1)$, và bit tiếp theo là 1 với xác suất $\frac{b + 1}{a + b + 2}$. Theo phần 3 của @prop:cl-beta-function, tích là
$$ \int_0^1 \theta^b (1 - \theta)^a \, d\theta = \frac{a! \, b!}{(a + b + 1)!} = \frac1{(n + 1) \binom nb} \qquad (n = a + b) . $$ {#eq:lziv-uniform-mixture}
Đây là phân phối $q^*$ của @prop:lziv-two-part. Vậy đếm trước và cộng 1 vào mỗi số đếm là cùng một mã, không kể việc làm tròn. Dạng thứ nhất cần cả văn bản ngay từ đầu, còn dạng thứ hai thì không.

## Độ hối tiếc

Định lý tiếp theo là lời hứa của ước lượng này. Định lý đúng với mỗi văn bản, và hoàn toàn không cần xác suất.

::: theorem thm:lziv-kt (Độ hối tiếc của ước lượng) {lean="none: chưa có trong Mathlib"}
Giả sử một văn bản gồm $n \ge 1$ bit có $b$ số 1. Khi đó
$$ \log \frac1{\kappa(n - b, b)} \le n \, h\Big( \frac bn \Big) + \frac12 \log n + 1 . $$ {#eq:lziv-kt-regret}
Đẳng thức xảy ra khi và chỉ khi $n = 1$.
:::

::: proof
Đặt $a = n - b$. Theo @eq:lziv-best-coin, khẳng định nói rằng
$$ \Delta(a, b) = \sqrt n \, \kappa(a, b) \, \frac{n^n}{a^a b^b} $$
ít nhất bằng $\frac12$. Với $n = 1$, ta có $\kappa = \frac12$ và $\Delta = \frac12$. Ta chỉ ra rằng thêm một chữ cái luôn làm $\Delta$ lớn hơn. Giả sử chữ cái mới là số 0; với số 1, hãy đổi vai trò của $a$ và $b$. Theo @eq:lziv-kt,
$$ \frac{\Delta(a + 1, b)}{\Delta(a, b)} = \underbrace{\Big( 1 + \frac1n \Big)^{n + \frac12}}_{g(n)} \cdot \underbrace{\frac{(a + \frac12) \, a^a}{(a + 1)^{a + 1}}}_{f(a)} . $$
Ta khẳng định rằng $\ln g(n) > 1$ và $\ln f(a) > -1$. Khi đó tỉ số này lớn hơn 1.

Ta dùng chuỗi $\frac12 \ln \frac{1 + s}{1 - s} = s + \frac{s^3}3 + \frac{s^5}5 + \cdots$ với $0 < s < 1$. Với $s = \frac1{2n + 1}$, thương $\frac{1 + s}{1 - s}$ bằng $1 + \frac1n$, và $n + \frac12 = \frac1{2s}$. Vậy
$$ \ln g(n) = \frac1{2s} \cdot 2 \Big( s + \frac{s^3}3 + \cdots \Big) = 1 + \frac{s^2}3 + \frac{s^4}5 + \cdots > 1 . $$

Với $a = 0$, ta có $f(0) = \frac12 > \frac1e$. Với $a \ge 1$, đặt $s = \frac1{2a + 1}$. Khi đó
$$ \ln f(a) = \Big( a + \frac12 \Big) \ln \frac a{a + 1} + \ln \frac{a + \frac12}{\sqrt{a (a + 1)}} . $$
Số hạng thứ nhất bằng $-1 - \frac{s^2}3 - \frac{s^4}5 - \cdots$ theo phép tính đầu tiên. Trong số hạng thứ hai, $\frac{a (a + 1)}{(a + \frac12)^2} = 1 - s^2$, nên số hạng này bằng $-\frac12 \ln(1 - s^2) = \frac{s^2}2 + \frac{s^4}4 + \cdots$. Vì $\frac12 > \frac13$, $\frac14 > \frac15$ và cứ như thế, tổng lớn hơn $-1$.
:::

Theo @eq:lziv-red-reg, độ dư thừa của ước lượng này không vượt quá $\frac12 \log n + 1$ với mỗi đồng xu. Với $n = 1000$, số này là 5.98 bit.

::: example ex:lziv-kt (Mười bit)
Một văn bản có tám số 0 và hai số 1. Đồng xu tốt nhất có xác suất $\frac15$ cho số 1, và đồng xu này cần $10 \, h(0.2) = 7.22$ bit. Ước lượng Krichevsky-Trofimov cho
$$ \kappa(8, 2) = \frac{\frac12 \cdot \frac32 \cdots \frac{15}2 \cdot \frac12 \cdot \frac32}{10!} = \frac{429}{262144} , $$
nên chi phí của nó là 9.26 bit. Độ hối tiếc là 2.04 bit, và cận là $\frac12 \log 10 + 1 = 2.66$. Mọi thứ tự của mười bit đều có cùng chi phí.
:::

Chương trình tính $\kappa$ bằng phân số chính xác. Chương trình đi qua văn bản một lần và giữ hai số đếm.

```go file=examples/P5/universal/universal.go region=estimator
// Estimate returns the product of the chances that the estimator gives to the
// bits of the word x, as an exact fraction.
func Estimate(x []int) *big.Rat {
    p := big.NewRat(1, 1)
    var seen [2]int64 // the numbers of zeros and ones so far
    for _, bit := range x {
        n := seen[0] + seen[1]
        p.Mul(p, big.NewRat(2*seen[bit]+1, 2*(n+1)))
        seen[bit]++
    }
    return p
}
```

Một bộ mã hóa cho các văn bản dài không nhân các phân số. Bộ mã hóa này đưa các số đếm cho bộ mã hóa số học của @sec:srcd-arithmetic, từng chữ cái một, và bảng số đếm của nó thay đổi sau mỗi chữ cái.

Cận này tốt đến mức nào? @fig:lziv-regret cho thấy độ hối tiếc của cả hai quy tắc với $n = 50$. Ước lượng Krichevsky-Trofimov có độ hối tiếc lớn nhất ở hai đầu. Với một văn bản gồm $n$ số 0,
$$ \kappa(n, 0) = \frac{1 \cdot 3 \cdots (2n - 1)}{2 \cdot 4 \cdots (2n)} = \binom{2n}n 4^{-n} , $$ {#eq:lziv-kt-zeros}
và theo @thm:stirling, số này gần với $\frac1{\sqrt{\pi n}}$. Vậy độ hối tiếc gần với $\frac12 \log (\pi n) = \frac12 \log n + 0.83$. Cùng định lý này cho khoảng $\frac12 \log \frac{\pi n}2 = \frac12 \log n + 0.33$ ở giữa.

::: figure fig:lziv-regret {fig=p5-lziv-regret width=1.0}
Độ hối tiếc cho các văn bản gồm 50 bit có $k$ số 1. Các điểm: ước lượng với giá trị ban đầu $\frac12$. Độ hối tiếc của ước lượng này nằm giữa 3.16 và 3.65, dưới cận 3.82 (đường nét đứt). Các vòng tròn: quy tắc cộng 1. Quy tắc này tốt hơn một chút ở giữa, 2.52, và kém hơn ở hai đầu, 5.67.
:::

Quy tắc cộng 1 trả ít hơn cho các đồng xu có xác suất gần $\frac12$, và trả tới $\log(n + 1)$ cho các văn bản gần như không đổi. Một nửa là một sự dung hòa tốt cho mọi văn bản cùng một lúc. @exr:lziv-rule-one so sánh hai quy tắc.

## Ngữ cảnh

Một văn bản có nhớ cần nhiều hơn một cặp số đếm. Cố định một bậc $k$. Ngữ cảnh của một chữ cái là khối gồm $k$ chữ cái đứng trước nó. Ta giữ một cặp số đếm cho mỗi ngữ cảnh, và mỗi cặp có ước lượng Krichevsky-Trofimov của riêng mình. Trong $k$ chữ cái đầu tiên, không chữ cái nào có ngữ cảnh đầy đủ, nên ta cho mỗi chữ cái này xác suất $\frac12$.

::: proposition prop:lziv-contexts (Ước lượng có ngữ cảnh) {lean="none: chưa có trong Mathlib"}
Cho $x^n$ là một văn bản gồm $n > k$ bit, và với mỗi khối $s$ gồm $k$ bit, cho $Q(\cdot \mid s)$ là một phân phối tùy ý trên $\{0, 1\}$. Chi phí của $x^n$ đối với ước lượng bậc $k$ không vượt quá
$$ \sum_{i = k + 1}^n \log \frac1{Q(x_i \mid x_{i-k} \ldots x_{i-1})} + k + 2^k \Big( \frac12 \log n + 1 \Big) . $$ {#eq:lziv-contexts}
:::

::: proof
Lấy các chữ cái đứng ngay sau ngữ cảnh $s$, và gọi $n_s$ là số các chữ cái này. Các chữ cái này lập thành một văn bản riêng, và ước lượng của $s$ mã hóa văn bản đó. Nếu $n_s \ge 1$, thì theo @thm:lziv-kt, chi phí của văn bản này vượt chi phí của đồng xu tốt nhất không quá $\frac12 \log n_s + 1$, nên cũng vượt chi phí của đồng xu $Q(\cdot \mid s)$ không quá số đó. Ở đây $n_s \le n$, và có $2^k$ ngữ cảnh. Phần gồm $k$ chữ cái đầu tiên tốn $k$ bit.
:::

Giả sử nguồn là một xích dừng trong đó phân phối của mỗi chữ cái phụ thuộc vào $k$ chữ cái gần nhất. Khi đặt các xác suất chuyển đúng của xích vào vị trí của $Q$, trung bình của tổng là $(n - k) \overline H$. Phần còn lại không vượt quá $k + 2^k (\frac12 \log n + 1)$. Sau khi chia cho $n$, phần này dần tới 0. Vậy với mỗi $k$, mã số học cho ước lượng này phổ dụng cho mọi xích bậc $k$ gồm các bit.

Thừa số $2^k$ là cái giá của việc nhớ xa. Với $k = 10$ và $n = 1000$, có nhiều ngữ cảnh hơn chữ cái, và cận không nói lên điều gì. @exr:lziv-orders trộn các ước lượng thuộc nhiều bậc thành một.

::: check chk:lziv-kt
1. Cho tới lúc này một văn bản có năm số 0. Ước lượng Krichevsky-Trofimov cho số 1 xác suất nào, và quy tắc cộng 1 cho xác suất nào?
2. Tính $\kappa(2, 2)$. Có bao nhiêu văn bản có hai số 0 và hai số 1, và chúng nhận phần nào của toàn bộ xác suất?
3. Một văn bản gồm 500 khối 01. Với sai khác không quá khoảng 20 bit, chi phí của ước lượng không có ngữ cảnh là bao nhiêu, và với $k = 1$ thì là bao nhiêu?
:::
