---
title: "Số nguyên 32 bit"
source: content/P5-information-theory/05-source-coding/08-srcd-precision.md
source_hash: "a73c3123"
translator: agent
reviewed_by: ""
---

Một bộ xử lý làm việc với các số 32 hoặc 64 bit. Ta không thể giữ độ rộng chính xác của khoảng, nhưng ta có thể làm tròn độ rộng này xuống còn $w$ bit sau mỗi chữ cái. Các khoảng đã làm tròn của các chữ cái không được có điểm chung, để văn bản có thể đọc lại được. Đầu mút trái phải chính xác, và ta sẽ thấy rằng việc này hầu như không cần bộ nhớ.

## Hai thanh ghi

Khoảng của văn bản đến lúc này là $[S, S + A \, 2^{-s})$. Thanh ghi độ rộng $A$ là một số nguyên với
$$ 2^{w-1} \le A < 2^w , $$ {#eq:srcd-register}
và $S$ là một bội của $2^{-s}$. Ta bắt đầu với $S = 0$, $s = w - 1$ và $A = 2^{w-1}$. Đây là toàn bộ khoảng đơn vị.

Mô hình cho các số đếm thay cho các xác suất. Trước mỗi chữ cái, mô hình cho mỗi chữ cái $a$ của bảng chữ cái một số nguyên $c_a \ge 1$, với tổng $T \le 2^{w-2}$. Các số đếm có thể phụ thuộc vào các chữ cái đứng trước. Gọi $C_a$ là tổng các số đếm của các chữ cái đứng trước $a$ trong bảng chữ cái. Khi đó chữ cái tiếp theo $a$ nhận một đoạn với
$$ \text{đầu mút trái } \; S + \Big\lfloor \frac{A \, C_a}T \Big\rfloor 2^{-s} , \qquad \text{độ rộng } \; A_a \, 2^{-s} , \qquad A_a = \Big\lfloor \frac{A (C_a + c_a)}T \Big\rfloor - \Big\lfloor \frac{A \, C_a}T \Big\rfloor . $$ {#eq:srcd-integer-piece}
Chỗ kết thúc của mỗi đoạn là chỗ bắt đầu của đoạn tiếp theo. Đoạn đầu tiên bắt đầu tại $S$, và đoạn cuối cùng kết thúc tại $\lfloor AT/T \rfloor = A$. Vậy các đoạn không có khe hở và không có điểm chung.

Sau chữ cái này, $A_a$ là giá trị mới của $A$. Chừng nào $A < 2^{w-1}$, thay $A$ bằng $2A$ và thay $s$ bằng $s + 1$. Lần nhân đôi này chỉ thay đổi cách ta viết khoảng. Ở cuối bước, @eq:srcd-register lại đúng.

::: example ex:srcd-register (Năm bit)
Cho $w = 5$, nên $16 \le A < 32$. Cho các số đếm của $a, b, c$ là 5, 2, 1, với $T = 8 = 2^{w-2}$, và cho $A = 23$. Các độ rộng chính xác sẽ là 14.375, 5.75 và 2.875. Các chỗ kết thúc của các đoạn là $\lfloor \frac{23 \cdot 5}8 \rfloor = 14$, $\lfloor \frac{23 \cdot 7}8 \rfloor = 20$ và 23. Vậy các độ rộng là 14, 6 và 3. Nếu chữ cái là $b$, thì $A$ trở thành 6. Hai lần nhân đôi cho 12 và 24. @fig:srcd-register cho thấy bước này.
:::

::: figure fig:srcd-register {fig=p5-srcd-register width=1.0}
Thanh ghi với $w = 5$. Hàng thứ nhất: $A = 23$ và các đoạn của $a$, $b$ và $c$. Hàng thứ hai: chữ cái $b$ để lại $A = 6$. Hàng thứ ba và thứ tư: hai lần nhân đôi cho 12 và 24, và mỗi lần chuyển một chữ số của đầu mút trái ra ngoài. Các giá trị được phép là từ 16 đến 31, ở bên phải đường nét đứt.
:::

## Việc làm tròn tốn bao nhiêu

::: theorem thm:srcd-finite-precision (Mã số học với số nguyên) {lean="none: chưa có trong Mathlib"}
Cho $w \ge 2$, và giả sử các số đếm thỏa mãn $c_a \ge 1$ và $T \le T_0 \le 2^{w-2}$ trước mỗi chữ cái. Gọi $p(x^n)$ là tích các thương $c_{x_i}/T$ của các chữ cái, tức là phân phối của các số đếm. Với mỗi văn bản $x^n$, các thanh ghi cho một từ gồm
$$ \ell(x^n) \le \log \frac1{p(x^n)} + 2 + n \log \frac1{1 - T_0 \, 2^{1-w}} $$
bit. Với $n$ cố định, các từ này lập thành một mã tiền tố. Số bit bằng số lần nhân đôi cộng 1.
:::

::: proof
*Một chữ cái.* Vì $\lfloor u \rfloor - \lfloor v \rfloor > u - v - 1$, ta có $A_a > \frac{A c_a}T - 1$. Bây giờ $A c_a \ge 2^{w-1}$, nên
$$ A_a > \frac{A c_a}T \Big( 1 - \frac T{A c_a} \Big) \ge \frac{A c_a}T \big( 1 - T \, 2^{1-w} \big) . $$ {#eq:srcd-one-letter}
Ngoài ra $\frac{A c_a}T \ge \frac{2^{w-1}}{2^{w-2}} = 2$, nên $A_a > 1$. Mỗi đoạn có độ rộng dương, và các lần nhân đôi kết thúc.

*Cả văn bản.* Gọi $\delta$ là độ rộng của khoảng của $x^n$. Độ rộng là 1 lúc bắt đầu, và mỗi chữ cái nhân nó với $A_a/A$. Theo @eq:srcd-one-letter,
$$ \delta \ge \prod_{i=1}^{n} \frac{c_{x_i}}T \big( 1 - T \, 2^{1-w} \big) \ge p(x^n) \big( 1 - T_0 \, 2^{1-w} \big)^n , $$
trong đó $T$ là tổng trước chữ cái thứ $i$. Từ mã là từ của @lem:srcd-dyadic cho khoảng này, nên nó có ít hơn $\log \frac1\delta + 2$ bit. Đây là điều phải chứng minh. Các khoảng của các văn bản khác nhau có độ dài $n$ không có điểm chung, nên mã là mã tiền tố, như trong @thm:srcd-arithmetic.

*Các lần nhân đôi.* Sau $d$ lần nhân đôi, $s = w - 1 + d$ và $\delta = A \, 2^{-(w-1)-d}$. Theo @eq:srcd-register, $2^{-d} \le \delta < 2 \cdot 2^{-d}$. Vậy $\lceil \log \frac1\delta \rceil = d$, và từ mã có $d + 1$ bit.
:::

::: example ex:srcd-loss (Hai thanh ghi)
Với $w = 32$ và $T_0 = 2^{16}$, phần mất thêm cho mỗi chữ cái không vượt quá $\log \frac1{1 - 2^{-15}} = 0.0000440$ bit. Với một triệu chữ cái, phần mất thêm không vượt quá 44.03 bit, chưa đến 6 byte. Với $w = 16$ và $T_0 = 2^8$, cận này là $\log \frac1{1 - 2^{-7}} = 0.0113$ bit cho mỗi chữ cái, tức là 11315 bit cho một triệu chữ cái.
:::

Hai chi phí cộng lại với nhau, và chỉ một chi phí nằm trong định lý. Phân phối $p$ là phân phối của các số đếm. Nếu các chữ cái độc lập, cùng có phân phối $q$, và các số đếm là cố định, thì trung bình của $\log(1/p(X^n))$ là $n H(q) + n D(q \,\Vert\, p)$. Vậy các số đếm phù hợp kém với nguồn sẽ làm tốn thêm $D(q \,\Vert\, p)$ bit cho mỗi chữ cái, với mọi kích thước của các thanh ghi.

## Số nhớ

Số $S$ có nhiều chữ số như đầu ra. Nhưng chỉ các chữ số cuối của $S$ có thể thay đổi nhiều. Hãy nhìn $S$ theo đơn vị $2^{-s}$. Một chữ cái cộng thêm số $\lfloor A C_a/T \rfloor < 2^w$. Vậy $w$ chữ số cuối của $S$ được đặt vào một thanh ghi thứ hai, và mọi chữ số đứng trước chúng được viết vào đầu ra. Tổng của hai số nhỏ hơn $2^w$ thì nhỏ hơn $2^{w+1}$. Vậy từ thanh ghi sang các chữ số đứng trước chỉ có thể có một số nhớ không vượt quá 1.

Một số nhớ thay đổi các chữ số đứng trước nó bắt đầu từ cuối: mỗi chữ số 1 trở thành 0, cho đến khi một chữ số 0 trở thành 1. Chẳng hạn, đầu ra 0110111 trở thành 0111000. Vậy một số nhớ có thể đi qua một dãy dài các chữ số 1 liên tiếp. Quá trình này luôn kết thúc: tại mỗi thời điểm $S + A \, 2^{-s} \le 1$, vì mỗi khoảng mới nằm trong khoảng cũ. Sau khi cộng số nhớ, $S$ vẫn nhỏ hơn 1. Vậy chữ số 0 đứng trước dấu chấm không bao giờ thay đổi, và luôn có một chữ số 0 để số nhớ dừng lại.

```go file=examples/P5/coding/arithmetic.go region=encode
// Encoder keeps the interval of the letters so far in registers of w bits.
type Encoder struct {
    w          uint
    low, width uint64 // the last w digits of the left end, and A
    out        []byte // the digits before them; out[0] is the 0 before the point
}

// NewEncoder starts with the whole unit interval, for 2 <= w <= 32.
func NewEncoder(w uint) *Encoder {
    return &Encoder{w: w, width: 1 << (w - 1)}
}

// Add codes a letter with the count c. The counts of the letters before it in
// the alphabet have the sum s, and all counts have the sum t <= 2^(w-2).
func (e *Encoder) Add(s, c, t uint64) {
    from, to := e.width*s/t, e.width*(s+c)/t
    e.raise(from)
    for e.width = to - from; e.width < 1<<(e.w-1); e.width *= 2 {
        e.shift()
    }
}

// raise adds x to the left end and moves the carry through the ones.
func (e *Encoder) raise(x uint64) {
    e.low += x
    if e.low>>e.w == 0 {
        return
    }
    e.low -= 1 << e.w
    i := len(e.out) - 1
    for ; e.out[i] == 1; i-- {
        e.out[i] = 0
    }
    e.out[i] = 1
}

// shift moves the first digit of the register to the output.
func (e *Encoder) shift() {
    e.out = append(e.out, byte(e.low>>(e.w-1)))
    e.low = e.low << 1 & (1<<e.w - 1)
}

// Finish rounds the left end up and returns the digits of the code word.
func (e *Encoder) Finish() []byte {
    e.raise(1<<(e.w-2) - 1)
    e.shift()
    e.shift()
    return e.out[1:]
}
```

Phương thức `raise` cộng và chuyển số nhớ, còn `shift` tạo chỗ khi $s$ tăng. Thanh ghi bắt đầu với chữ số 0 đứng trước dấu chấm. Ở bước cuối cùng, ta cần từ của @lem:srcd-dyadic. Trong bổ đề đó $\ell = d + 1 = s - (w - 2)$, nên ta phải làm tròn $S$ lên thành một bội của $2^{w-2}$ đơn vị. Phương thức `Finish` cộng $2^{w-2} - 1$ và giữ thêm hai chữ số. Số đã làm tròn nhỏ hơn 1 theo bổ đề, nên số nhớ này cũng dừng lại.

Với mỗi chữ cái có hai phép nhân và hai phép chia trên các số nhỏ hơn $2^{2w}$, và một vài phép cộng. Nếu $T$ là một lũy thừa của 2, thì một phép dịch thay cho phép chia. Số lần nhân đôi trong cả văn bản ít hơn số bit một đơn vị. Các số nhớ cũng rẻ. Mỗi bước của một số nhớ đổi một chữ số 1 của đầu ra thành 0, trừ bước cuối cùng. Mỗi chữ số 1 đến từ một lần gọi `shift` hoặc từ chỗ kết thúc của một số nhớ. Vậy số bước của tất cả các số nhớ không vượt quá số chữ số đã viết cộng hai lần số các số nhớ. Do đó số thao tác trên các thanh ghi tăng nhiều nhất như tổng của $n$ và số bit.

Các chữ số đứng trước một số nhớ vẫn có thể thay đổi, nên đầu ra chờ trong bộ nhớ. Một chương trình thực tế chỉ giữ chữ số 0 cuối cùng và số lượng các chữ số 1 sau nó. Số lượng này là tất cả những gì một số nhớ cần.

## Bên đọc

Bên đọc giữ cùng $A$ và $s$. Gọi $t$ là số có các chữ số là từ mã rồi đến các chữ số 0. Thay cho $S$, bên đọc giữ $V = \lfloor (t - S) \, 2^s \rfloor$, tức là khoảng cách từ đầu mút trái theo đơn vị $2^{-s}$. Lúc bắt đầu, $V$ gồm $w - 1$ chữ số đầu tiên.

Theo @lem:srcd-dyadic, $t$ nằm trong khoảng của văn bản, nên cũng nằm trong khoảng của mỗi đoạn đầu của văn bản. Vậy $0 \le V < A$ tại mỗi thời điểm. Các chỗ kết thúc của các đoạn là những số nguyên khi tính theo đơn vị này. Vậy $t$ nằm trong đoạn của chữ cái $a$ khi và chỉ khi
$$ \Big\lfloor \frac{A \, C_a}T \Big\rfloor \le V < \Big\lfloor \frac{A (C_a + c_a)}T \Big\rfloor . $$ {#eq:srcd-find}
Bên đọc tìm chữ cái $a$ này, viết nó ra, và trừ vế trái khỏi $V$. Một lần nhân đôi thay $V$ bằng $2V$ cộng chữ số tiếp theo của $t$: vì $S \, 2^s$ là một số nguyên, $t \, 2^s$ và $(t - S) \, 2^s$ có cùng các chữ số sau dấu chấm. Vậy các thanh ghi của bên đọc đi theo các thanh ghi của bên viết, và văn bản trở lại không có lỗi. Nếu các số đếm phụ thuộc vào các chữ cái đứng trước, thì bên đọc đã biết các chữ cái này và tính ra cùng các số đếm.

```go file=examples/P5/coding/arithmetic.go region=decode
// Decoder reads the digits of a code word.
type Decoder struct {
    w            uint
    value, width uint64 // the distance to the left end, and A
    in           []byte // the digits that are not yet read
}

func NewDecoder(w uint, digits []byte) *Decoder {
    d := &Decoder{w: w, width: 1 << (w - 1), in: digits}
    for range w - 1 {
        d.read()
    }
    return d
}

func (d *Decoder) read() {
    d.value *= 2
    if len(d.in) > 0 { // after the end the digits are 0
        d.value += uint64(d.in[0])
        d.in = d.in[1:]
    }
}

// Next returns the next letter. The number sums[a] is the sum of the counts
// of the letters before a, and the last entry is the sum of all counts.
func (d *Decoder) Next(sums []uint64) int {
    a, t := 0, sums[len(sums)-1]
    for d.width*sums[a+1]/t <= d.value {
        a++
    }
    from, to := d.width*sums[a]/t, d.width*sums[a+1]/t
    d.value -= from
    for d.width = to - from; d.width < 1<<(d.w-1); d.width *= 2 {
        d.read()
    }
    return a
}
```

Trong các phép kiểm thử của gói chương trình, 10000 văn bản ngẫu nhiên được mã hóa với các thanh ghi 8, 16 và 32 bit rồi được đọc lại. Trong một phần năm số trường hợp đó, văn bản bám theo số $0.0111\ldots1$, và dãy dài nhất các chữ số 1 liên tiếp mà một số nhớ gặp có 397 chữ số.

::: check chk:srcd-precision
1. Trong @ex:srcd-register, giả sử chữ cái là $c$. Giá trị mới của $A$ và của số lần nhân đôi là bao nhiêu?
2. Chứng minh hỏng ở đâu nếu một số đếm bằng 0? Điều kiện $T \le 2^{w-2}$ được dùng ở đâu?
3. Đầu ra là 0101111 và thanh ghi gửi đi một số nhớ. Đầu ra mới là gì?
:::
