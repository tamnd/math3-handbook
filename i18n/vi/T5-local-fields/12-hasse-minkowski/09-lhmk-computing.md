---
title: "Tính toán"
source: content/T5-local-fields/12-hasse-minkowski/09-lhmk-computing.md
source_hash: "be36574c"
translator: agent
reviewed_by: ""
---

Định lý nói rằng hữu hạn dấu quyết định câu trả lời. Trong mục này, ta biến điều đó thành hai chương trình. Chương trình thứ nhất quyết định xem một dạng có nghiệm hữu tỉ hay không. Chương trình thứ hai tìm một nghiệm của một đường cônic.

## Quyết định

::: algorithm alg:lhmk-decide (Có nghiệm hữu tỉ hay không?)
Đầu vào: các số nguyên $a_1, \dots, a_n$, đều khác $0$. Đầu ra: “có” nếu $Q = \langle a_1, \dots, a_n \rangle$ có nghiệm trên $\mathbb{Q}$. Nếu không, một chỗ $v$ mà tại đó $Q$ không có nghiệm.

1. Nếu $n = 1$, trả lời “không” với một chỗ bất kỳ.
2. Nếu mọi $a_i$ cùng dấu, trả lời “không” với chỗ $\infty$.
3. Nếu $n \geq 5$, trả lời “có”.
4. Với $p = 2$ và với mỗi số nguyên tố lẻ $p$ là ước của một $a_i$ nào đó: tính $d(Q)$ và $\varepsilon_p(Q)$ trên $\mathbb{Q}_p$, và dùng @thm:lqfm-isotropy. Nếu $Q$ không có nghiệm trong $\mathbb{Q}_p$, trả lời “không” với chỗ $p$.
5. Trả lời “có”.
:::

Với một dạng không phải là dạng chéo, trước hết ta đưa nó về dạng chéo bằng @thm:form-orthogonal-basis. Sau đó ta nhân với các bình phương để được các số nguyên.

Vì sao câu trả lời đúng? Câu trả lời “không” luôn đúng, vì một nghiệm hữu tỉ là một nghiệm tại mỗi chỗ. Giả sử câu trả lời là “có”. Với $n \geq 5$, đây là @cor:lhmk-meyer. Với $n = 3$ và $n = 4$, dạng này là một dạng khả nghịch tại mỗi số nguyên tố mà bước 4 không xét, nên theo @prop:lqfm-unimodular, nó có nghiệm tại đó. Khi đó ta áp dụng @thm:lhmk-hasse-minkowski. Với $n = 2$, các số nguyên tố nằm ngoài bước 4 không tự động tốt. Nhưng $-a_1a_2$ dương theo bước 2, và theo bước 4, định giá của nó tại mỗi số nguyên tố $p$ là số chẵn. Vậy nó là bình phương.

@fig:lhmk-decision cho thấy công việc với mỗi hạng.

::: figure fig:lhmk-decision {fig=t5-lhmk-decision width=0.95}
Quyết định theo hạng $n$. Số điều kiện giảm khi hạng tăng. Từ hạng $5$ trở đi, chỉ còn chỗ thực.
:::

Với $n = 3$, ta có thể bỏ qua một chỗ, theo @cor:lhmk-one-place. Một lựa chọn tốt là số nguyên tố lớn nhất. Với $n \geq 5$, ta không phải phân tích số nào ra thừa số nguyên tố.

Chương trình dùng hàm `Isotropic` từ gói `hilbert` của Chương 11.

```go file=examples/T5/hasse/hasse.go region=decide
// Decide says if the form with the entries a has a zero over Q. If not, then
// it also returns a place where the form has no zero.
func Decide(a []int64) (ok bool, place int64) {
    n, positive := len(a), 0
    for _, c := range a {
        if c > 0 {
            positive++
        }
    }
    if positive == 0 || positive == n {
        return false, hilbert.Inf
    }
    if n >= 5 {
        return true, 0
    }
    for _, p := range badPrimes(a) {
        if !hilbert.Isotropic(a, p) {
            return false, p
        }
    }
    return true, 0
}
```

## Nghiệm của một đường cônic

Bây giờ xét $n = 3$. Ta đưa phương trình về dạng
$$ z^2 = ax^2 + by^2 $$ {#eq:lhmk-normal-form}
với các số nguyên $a$ và $b$ không có nhân tử bình phương, như trong @eq:lqfm-ternary. Với $5x^2 + 7y^2 = 13z^2$, ta nhân với $13$ và được $(13z)^2 = 65x^2 + 91y^2$. Ý tưởng của thuật toán sau có từ Legendre. Nếu $b$ không nhỏ, ta thay nó bằng một số $b_1$ nhỏ hơn. Một nghiệm cho $(a, b_1)$ cho một nghiệm cho $(a, b)$.

::: algorithm alg:lhmk-conic (Phép xuống thang trên một đường cônic)
Đầu vào: các số nguyên $a$ và $b$ khác $0$ không có nhân tử bình phương. Đầu ra: một nghiệm $(x, y, z)$ của @eq:lhmk-normal-form, hoặc “không có”.

1. Nếu $\lvert a \rvert > \lvert b \rvert$, hoán đổi $a$ và $b$, và cuối cùng hoán đổi $x$ và $y$.
2. Nếu $a = 1$, trả về $(1, 0, 1)$. Nếu $b = 1$, trả về $(0, 1, 1)$. Nếu $a = b = -1$, trả về “không có”.
3. Tìm một số nguyên $t$ với $t^2 \equiv a \pmod b$ và $\lvert t \rvert \leq \frac{\lvert b \rvert}2$. Nếu không có $t$ như vậy, trả về “không có”.
4. Viết $t^2 - a = b\,b_1m^2$ với $b_1$ là số nguyên không có nhân tử bình phương và $m \geq 1$.
5. Dùng chính thuật toán này để tìm một nghiệm $(x_1, y_1, z_1)$ của $z^2 = ax^2 + b_1y^2$. Nếu không có nghiệm nào, trả về “không có”.
6. Trả về $x = z_1 + tx_1$, $y = b_1my_1$, $z = tz_1 + ax_1$.
:::

::: proposition prop:lhmk-conic (Phép xuống thang là đúng) {lean="none: thư viện này chưa có phép xuống thang trên các đường cônic"}
@alg:lhmk-conic dừng sau hữu hạn bước. Nếu nó trả về một bộ ba thì đó là một nghiệm của $z^2 = ax^2 + by^2$. Nếu nó trả về “không có” thì có một chỗ $v$ với $(a, b)_v = -1$.
:::

::: proof
*Thuật toán dừng.* Sau bước 2, ta có $\lvert a \rvert \leq \lvert b \rvert$ và $\lvert b \rvert \geq 2$. Trong bước 4, số $t^2 - a$ khác $0$, vì $a$ không có nhân tử bình phương và khác $1$. Vậy ta có
$$ 1 \leq \lvert b_1 \rvert \leq \frac{t^2 + \lvert a \rvert}{\lvert b \rvert} \leq \frac{\lvert b \rvert}4 + 1 < \lvert b \rvert . $$
Tổng $\lvert a \rvert + \lvert b \rvert$ nhỏ đi sau mỗi bước.

*Bộ ba là một nghiệm.* Trong bước 2, điều này là hiển nhiên. Trong bước 6, đẳng thức
$$ (tz_1 + ax_1)^2 - a(z_1 + tx_1)^2 = (t^2 - a)(z_1^2 - ax_1^2) $$ {#eq:lhmk-descent}
cho $z^2 - ax^2 = b\,b_1m^2 \cdot b_1y_1^2 = by^2$. Nếu $x = y = z = 0$ thì $y_1 = 0$. Ánh xạ tuyến tính từ $(x_1, z_1)$ đến $(x, z)$ có định thức $\pm(t^2 - a) \neq 0$, nên ta cũng có $x_1 = z_1 = 0$. Ta gặp mâu thuẫn.

*Câu trả lời “không có” là đúng.* Ta dùng quy nạp theo $\lvert a \rvert + \lvert b \rvert$. Với $a = b = -1$, lấy $v = \infty$. Giả sử không có $t$ nào trong bước 3. Theo định lý số dư Trung Hoa, có một số nguyên tố $p \mid b$ sao cho $a$ không là bình phương modulo $p$. Khi đó $p$ lẻ và không là ước của $a$. Vậy $(a, b)_p = \left(\frac ap\right) = -1$, vì $v_p(b) = 1$. Nếu “không có” đến từ bước 5 thì có $v$ với $(a, b_1)_v = -1$. Bây giờ $t^2 = a \cdot 1^2 + (b\,b_1)m^2$ cho thấy $(a, b\,b_1)_v = 1$. Vậy $(a, b)_v = (a, b_1)_v = -1$.
:::

Mệnh đề này là một chứng minh thứ hai của @thm:padl-ternary. Nếu $\langle a, b, -1 \rangle$ có nghiệm tại mỗi chỗ thì mọi dấu $(a, b)_v$ bằng $1$, và thuật toán trả về một nghiệm.

::: example ex:lhmk-descent (Trở lại phương trình đầu tiên)
Cho $a = 65 = 5 \cdot 13$ và $b = 91 = 7 \cdot 13$. Ta cần $t^2 \equiv 65 \pmod{91}$. Modulo $13$, điều này nói rằng $t \equiv 0$, và modulo $7$, nó nói rằng $t^2 \equiv 2$, nên $t \equiv \pm 3$. Ta lấy $t = 39$. Khi đó
$$ 39^2 - 65 = 1456 = 91 \cdot 1 \cdot 4^2 , $$
nên $b_1 = 1$ và $m = 4$. Phương trình $z^2 = 65x^2 + y^2$ có nghiệm $(x_1, y_1, z_1) = (0, 1, 1)$. Bước 6 cho $x = 1$, $y = 4$ và $z = 39$. Quả thật, $65 + 91 \cdot 16 = 1521 = 39^2$. Với $z = 13 \cdot 3$, ta được nghiệm $(1, 4, 3)$ của $5x^2 + 7y^2 = 13z^2$.
:::

Ở đây một bước là đủ. Nói chung, mỗi bước làm độ lớn của $b$ giảm gần $4$ lần, nên số bước không quá khoảng $\log_4 \lvert ab \rvert$. Phần khó là phân tích $b$ ra thừa số nguyên tố. Ta cần phép phân tích này để tìm căn bậc hai trong bước 3. Dưới đây là chương trình. Hàm `sqrtMod` thử mọi $t$, và với các số nhỏ thì như vậy là đủ.

```go file=examples/T5/hasse/hasse.go region=conic
// Conic returns a zero of z^2 = a x^2 + b y^2 for squarefree a and b.
func Conic(a, b int64) (x, y, z int64, ok bool) {
    if abs(a) > abs(b) {
        y, x, z, ok = Conic(b, a)
        return x, y, z, ok
    }
    switch {
    case a == 1:
        return 1, 0, 1, true
    case b == 1:
        return 0, 1, 1, true
    case b == -1: // then a = -1 too
        return 0, 0, 0, false
    }
    t, ok := sqrtMod(a, abs(b))
    if !ok {
        return 0, 0, 0, false
    }
    b1, m := squarefree((t*t - a) / b)
    x1, y1, z1, ok := Conic(a, b1)
    if !ok {
        return 0, 0, 0, false
    }
    return reduce(z1+t*x1, b1*m*y1, t*z1+a*x1)
}
```

::: pitfall pit:lhmk-squarefree (Có nhân tử bình phương hay không)
Thuật toán cần các số không có nhân tử bình phương. Cho $a = 3$ và $b = 9$. Phương trình $z^2 = 3x^2 + 9y^2$ có nghiệm $(0, 1, 3)$. Với $b = 9$ trong bước 3, ta sẽ cần $t^2 \equiv 3 \pmod 9$, và đồng dư thức này không có nghiệm. Vậy trước hết hãy bỏ các nhân tử bình phương: từ $b = 9$ ta chuyển sang $b = 1$, và một nghiệm $(x, y, z)$ cho $b = 1$ trở thành $(3x, y, 3z)$ cho $b = 9$.
:::

## Các trường toàn cục khác

Định lý Hasse-Minkowski đúng với nhiều trường hơn. Một *trường số* là một mở rộng hữu hạn của $\mathbb{Q}$. Các chỗ của nó là các lớp của các giá trị tuyệt đối trên nó, như trong @def:labs-place, và mỗi chỗ có một bổ sung đầy đủ.

::: theorem thm:lhmk-global-fields (Hasse) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Cho $K$ là một trường số, hoặc một mở rộng hữu hạn của $\mathbb{F}_q(t)$ với $q$ lẻ. Một dạng toàn phương trên $K$ có nghiệm trên $K$ khi và chỉ khi nó có nghiệm trên bổ sung đầy đủ $K_v$ với mỗi chỗ $v$ của $K$.
:::

Ta không chứng minh định lý này. Hasse đã chứng minh nó cho các trường số vào năm 1924 [@hasse1924]. Chứng minh có cùng các bước, với một khó khăn mới. Ở hạng $3$, một phép xuống thang theo độ lớn của các số không còn đủ. Ta cần biết rằng một phần tử của $K$ là chuẩn từ một mở rộng bậc hai của $K$ nếu nó là chuẩn tại mỗi chỗ. Công thức tích cũng cần một chứng minh mới, và phải có định lý Dirichlet cho $K$. T6 có tất cả những điều này.

Với trường hàm hữu tỉ $\mathbb{F}_q(t)$ có $q$ lẻ, bạn có thể đi theo chứng minh của chương này. Luật thuận nghịch là @thm:lpos-reciprocity. Bạn cũng cần định lý Dirichlet cho các đa thức trong $\mathbb{F}_q[t]$, mà cuốn sách này không chứng minh. Các dạng hạng $5$ luôn có nghiệm, vì không có chỗ thực nào.

::: check chk:lhmk-computing
1. Dùng thuật toán để quyết định xem $\langle 1, 1, -3, -3 \rangle$ và $\langle 1, 1, 1, -28 \rangle$ có nghiệm hữu tỉ hay không.
2. Dùng phép xuống thang cho $z^2 = 2x^2 + 7y^2$.
3. Vì sao với $n \geq 5$ ta không cần bước 4 của @alg:lhmk-decide?
:::
