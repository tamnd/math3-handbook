---
title: Số hữu tỉ là tập thương của các cặp
source: content/F1-proofs/11-n-to-q/04-rationals.md
source_hash: "c6885e95"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}$, phương trình $2x = 1$ không có nghiệm. Cách sửa đi theo kế hoạch của @sec:integer-pairs. Một cặp $(a, b)$ các số nguyên với $b \neq 0$ đại diện cho phân số $a/b$. Nhiều cặp đại diện cho cùng một phân số: $(1, 2)$, $(2, 4)$ và $(-3, -6)$ đều đại diện cho $\frac12$. Điều kiện $a/b = c/d$ dùng phép chia, mà ta chưa có, nên ta viết nó dưới dạng $ad = bc$.

## Tập thương

::: definition def:rat-pair (Số hữu tỉ là lớp các cặp)
Gọi $\mathbb{Z}^{*}$ là tập các số nguyên khác 0. Trên $\mathbb{Z} \times \mathbb{Z}^{*}$, cho $(a, b) \sim (c, d)$ nghĩa là $ad = bc$. Các số hữu tỉ là các phần tử của tập thương $\mathbb{Q} = (\mathbb{Z} \times \mathbb{Z}^{*})/{\sim}$. Ta viết $\frac{a}{b}$, hoặc $a/b$, cho lớp của $(a, b)$.
:::

::: lean def:rat-pair
:::

Quan hệ này có tính phản xạ, vì $ab = ba$, và tính đối xứng, vì $ad = bc$ cho $cb = da$. Về tính bắc cầu, cho $ad = bc$ và $cf = de$. Nhân phương trình thứ nhất với $f$ và dùng phương trình thứ hai:
$$ adf = bcf = bde . $$
Vậy $d(af - be) = 0$. Vì $d \neq 0$ nên phần 3 của @prop:nq-int-rules cho $af - be = 0$, tức là $(a, b) \sim (e, f)$.

Chứng minh này cần $d \neq 0$, và đó là lý do của quy tắc “không chia cho 0”. Nếu ta cho phép cặp $(0, 0)$ thì nó có quan hệ với mọi cặp, vì $0 \cdot d = 0 \cdot c$. Khi đó tính bắc cầu sẽ đưa mọi cặp vào một lớp, và mọi phân số sẽ bằng nhau.

@fig:rational-lines cho một hình ảnh của các lớp. Vẽ cặp $(a, b)$ thành điểm có tọa độ $(b, a)$. Hai cặp tương đương khi các điểm của chúng nằm trên cùng một đường thẳng qua gốc tọa độ, vì $ad = bc$ nói rằng hai hệ số góc $a/b$ và $c/d$ bằng nhau. Vậy một số hữu tỉ là một đường thẳng qua gốc tọa độ, khác đường thẳng đứng, đi qua một điểm nguyên. Lớp là tập các điểm nguyên trên đường thẳng đó, không kể gốc tọa độ.

::: figure fig:rational-lines {fig=f1-rational-lines width=0.55}
Các cặp $(a, b)$ với $b \neq 0$, được vẽ thành các điểm $(b, a)$. Mỗi lớp là tập các điểm nguyên trên một đường thẳng qua gốc tọa độ. Các điểm có màu $(2, 1)$, $(4, 2)$, $(-2, -1)$ và $(-4, -2)$ là lớp $\frac12$. Các đường nét đứt là các lớp $1$ và $-\frac23$.
:::

## Các phép toán trường

Ta chép lại các quy tắc về phân số ở trường phổ thông:
$$ \frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}, \qquad \frac{a}{b} \cdot \frac{c}{d} = \frac{ac}{bd} . $$ {#eq:nq-rat-ops}
Mẫu số mới $bd$ khác 0, theo phần 3 của @prop:nq-int-rules, nên các vế phải là các lớp của các cặp trong $\mathbb{Z} \times \mathbb{Z}^{*}$.

::: proposition prop:rat-pair-field-ops (Các phép toán trường trên ℚ)
1. Phép cộng và phép nhân của @eq:nq-rat-ops xác định tốt.
2. Với $0 = \frac01$ và $1 = \frac11$, các quy tắc 1, 2 và 3 của @prop:nq-int-rules đúng trong $\mathbb{Q}$.
3. Mỗi $x \in \mathbb{Q}$ với $x \neq 0$ có một nghịch đảo $x^{-1}$, với $x \cdot x^{-1} = 1$: nếu $x = \frac{a}{b}$ thì $a \neq 0$ và $x^{-1} = \frac{b}{a}$.
4. Ánh xạ $\mathbb{Z} \to \mathbb{Q}$, $a \mapsto \frac{a}{1}$, là đơn ánh và giữ nguyên tổng và tích.
:::

::: proof
1. Ta thay cặp thứ nhất, và cặp thứ hai làm theo cùng cách. Cho $(a, b) \sim (a', b')$, tức là $ab' = a'b$. Với tổng, ta phải chứng minh $(ad + bc, bd) \sim (a'd + b'c, b'd)$:
$$ (ad + bc) \, b'd = (ab') \, d^2 + bb'cd = (a'b) \, d^2 + bb'cd = (a'd + b'c) \, bd . $$
Với tích, ta phải chứng minh $(ac, bd) \sim (a'c, b'd)$: $ac \cdot b'd = (ab') cd = (a'b) cd = a'c \cdot bd$.

2. Mỗi quy tắc trở thành một quy tắc của $\mathbb{Z}$ trên các đại diện. Chẳng hạn, $\frac{a}{b} + \frac{0}{1} = \frac{a \cdot 1 + b \cdot 0}{b \cdot 1} = \frac{a}{b}$, và $\frac{a}{b} + \frac{-a}{b} = \frac{ab - ba}{b^2} = \frac{0}{b^2} = \frac01$, vì $0 \cdot 1 = b^2 \cdot 0$. Và $0 \neq 1$, vì $(0, 1) \sim (1, 1)$ sẽ đòi hỏi $0 \cdot 1 = 1 \cdot 1$.

3. Nếu $a = 0$ thì $(a, b) \sim (0, 1)$, vì $0 \cdot 1 = b \cdot 0$. Vậy $x \neq 0$ cho $a \neq 0$, và $(b, a)$ là một cặp trong $\mathbb{Z} \times \mathbb{Z}^{*}$. Khi đó $\frac{a}{b} \cdot \frac{b}{a} = \frac{ab}{ba} = \frac11$, vì $ab \cdot 1 = ba \cdot 1$.

4. Nếu $\frac{a}{1} = \frac{a'}{1}$ thì $a \cdot 1 = 1 \cdot a'$. Và $\frac{a}{1} + \frac{a'}{1} = \frac{a + a'}{1}$ và $\frac{a}{1} \cdot \frac{a'}{1} = \frac{aa'}{1}$.
:::

::: lean prop:rat-pair-field-ops
:::

Một tập có một phép cộng và một phép nhân tuân theo các quy tắc của phần 2 và phần 3 là một trường. Các số hữu tỉ là trường đầu tiên của cuốn sách này. Như trước, ta đồng nhất số nguyên $a$ với $\frac{a}{1}$. Khi đó $\frac{a}{b} = a \cdot b^{-1}$, nên phân số $\frac{a}{b}$ là thương $a \div b$, và cách viết khớp với trường phổ thông. Giờ đây mỗi phương trình $bx = a$ với $b \neq 0$ có nghiệm $x = \frac{a}{b}$.

## Thứ tự và dạng tối giản

Mỗi số hữu tỉ có một cặp với thành phần thứ hai dương, vì $(a, b) \sim (-a, -b)$. Với các cặp có $b > 0$ và $d > 0$, cho
$$ \frac{a}{b} \leq \frac{c}{d} \quad \text{nghĩa là} \quad ad \leq bc . $$
Việc kiểm tra rằng quan hệ này xác định tốt giống như với $\mathbb{Z}$, và nó dùng sự kiện một thừa số dương giữ nguyên một bất đẳng thức. Với thứ tự này, $\mathbb{Q}$ là một trường sắp thứ tự: các quy tắc của phần 4 của @prop:nq-int-rules đúng. Giữa hai số hữu tỉ $x < y$ có một số hữu tỉ thứ ba, là trung bình cộng $\frac{x + y}{2}$ của chúng. Vậy không có số hữu tỉ dương nhỏ nhất và không có số hữu tỉ liền sau $x$. Ở điểm này, thứ tự của $\mathbb{Q}$ khác thứ tự của $\mathbb{N}$ (phần 1 của @prop:nq-nat-order).

::: proposition prop:nq-lowest-terms (Dạng tối giản)
Mỗi số hữu tỉ có đúng một cặp $(a, b)$ với $b > 0$ và $\gcd(a, b) = 1$.
:::

::: proof
Cho $x = \frac{a}{b}$ với $b > 0$, và đặt $g = \gcd(a, b)$. Khi đó $a = ga'$ và $b = gb'$ với $b' > 0$ và $\gcd(a', b') = 1$, và $(a, b) \sim (a', b')$, vì $ab' = ga'b' = a'b$. Về tính duy nhất, cho $\frac{a}{b} = \frac{c}{d}$, cả hai đều có thành phần thứ hai dương và ước chung lớn nhất bằng 1. Khi đó $ad = bc$. Vì $\gcd(a, b) = 1$ nên đẳng thức Bézout của Chương 8 cho các số nguyên $u, v$ với $ua + vb = 1$. Khi đó $d = uad + vbd = ubc + vbd = b(uc + vd)$, nên $b$ chia hết $d$. Tương tự, $d$ chia hết $b$. Cả hai đều dương, nên $b = d$, và khi đó $a = c$.
:::

::: lean prop:nq-lowest-terms
:::

## Khai triển thập phân

Phép chia dài viết một phân số dưới dạng số thập phân. Với $\frac17$, chia 10 cho 7: chữ số là 1 và số dư là 3. Chia 30 cho 7: chữ số là 4 và số dư là 2. Cứ tiếp tục, các số dư là $1, 3, 2, 6, 4, 5$, rồi lại là 1. Từ đó phép chia lặp lại chính nó, nên
$$ \frac17 = 0.142857142857\ldots = 0.\overline{142857} , $$
trong đó dấu gạch trên đánh dấu khối chữ số lặp lại. @fig:decimal-expansion vẽ các số dư thành một chu trình.

::: figure fig:decimal-expansion {fig=f1-decimal-expansion width=0.42}
Phép chia dài 1 cho 7. Mỗi vòng tròn là một số dư $r$. Mũi tên đi ra từ $r$ mang chữ số $10r \operatorname{div} 7$ và dẫn tới số dư tiếp theo $10r \bmod 7$. Sau sáu bước, số dư 1 quay lại, nên các chữ số 142857 lặp lại mãi mãi.
:::

Ở mỗi bước, số dư $r$ cho chữ số $10r \operatorname{div} q$ và số dư tiếp theo $10r \bmod q$. Vậy số dư xác định mọi chữ số sau nó. Hàm Go trong phần ví dụ thực hiện phép chia dài và dừng lại khi một số dư quay lại:

```go file=examples/F1/decimals/decimals.go region=expand
// Expand gives the digits of p/q after the point, for 0 <= p < q, split into
// the part before the repeating block and the repeating block itself. A
// terminating decimal has the repeating block "0".
func Expand(p, q int) (head, block string) {
    digits := []byte{}
    seen := map[int]int{} // the remainder -> the place where it first came
    r := p
    for {
        if at, ok := seen[r]; ok { // r came before, at place at
            return string(digits[:at]), string(digits[at:])
        }
        seen[r] = len(digits)
        digits = append(digits, byte('0'+10*r/q)) // the next digit
        r = 10 * r % q                            // the next remainder
    }
}
```

Phép kiểm thử của nó kiểm tra, chẳng hạn, rằng $\frac{1}{12} = 0.08\overline{3}$, $\frac{5}{22} = 0.2\overline{27}$ và $\frac{1}{17}$ có một khối 16 chữ số.

::: proposition prop:nq-decimal-repeats (Khai triển thập phân của phân số lặp lại)
Cho $p, q$ là các số nguyên với $0 \leq p < q$. Khai triển thập phân của $\frac{p}{q}$ bằng phép chia dài là tuần hoàn: sau nhiều nhất $q$ chữ số, một khối gồm nhiều nhất $q - 1$ chữ số lặp lại mãi mãi. Khối đó là $0$ nếu khai triển dừng lại.
:::

::: proof
Các số dư $r_0 = p, r_1, r_2, \dots$ của phép chia nằm trong $\{0, 1, \dots, q - 1\}$, một tập có $q$ phần tử. Theo nguyên lý chuồng bồ câu (@cor:card-pigeonhole), hai trong $q + 1$ số dư $r_0, \dots, r_q$ bằng nhau, chẳng hạn $r_i = r_j$ với $i < j \leq q$. Mỗi số dư xác định mọi chữ số và số dư về sau, nên từ vị trí $i$ trở đi, các chữ số lặp lại với khối gồm các vị trí $i$ đến $j - 1$. Nếu có một số dư bằng 0 thì mọi chữ số về sau đều bằng 0, và khai triển dừng lại. Nếu không có số dư nào bằng 0 thì các số dư nằm trong $\{1, \dots, q - 1\}$, và cùng lập luận với $q - 1$ chuồng cho một khối gồm nhiều nhất $q - 1$ chữ số.
:::

::: lean prop:nq-decimal-repeats
:::

Điều ngược lại cũng đúng: một số thập phân lặp lại là khai triển của một phân số. Chẳng hạn, nếu $x = 0.\overline{27}$ thì $100x - x = 27$, nên $x = \frac{27}{99} = \frac{3}{11}$. @exr:nq-decimals-rational yêu cầu chứng minh trong trường hợp tổng quát. Một số thập phân vô hạn có nghĩa là số nào là một câu hỏi về giới hạn, và N1 trả lời câu hỏi đó. Ở đây ta xem khai triển là danh sách các chữ số mà phép chia dài viết ra.

::: check chk:nq-rat
1. Chứng minh rằng $(2, -4) \sim (-1, 2)$, và cho dạng tối giản của số hữu tỉ này.
2. Tính $\frac12 + \frac13$ và $\frac23 \cdot \frac94$ bằng @eq:nq-rat-ops, và đưa các kết quả về dạng tối giản.
3. Dùng @fig:decimal-expansion để viết khai triển thập phân của $\frac27$ mà không cần chia lại.
:::
