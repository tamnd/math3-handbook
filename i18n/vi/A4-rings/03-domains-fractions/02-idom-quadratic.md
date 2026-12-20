---
title: Vành số nguyên bậc hai
source: content/A4-rings/03-domains-fractions/02-idom-quadratic.md
source_hash: "7354d028"
translator: agent
reviewed_by: ""
---

Các số nguyên Gauss $\mathbb{Z}[i]$ của Chương 1 thêm một căn bậc hai của $-1$ vào các số nguyên. Theo cùng cách đó ta có thể thêm một căn bậc hai của bất kỳ số nguyên nào không phải là số chính phương. Các vành này là những trường hợp thử đầu tiên cho phân tích thành nhân tử, và Chương 4 dùng chúng thường xuyên.

## Các vành Z[√d]

::: definition def:idom-quadratic-ring (Vành số nguyên bậc hai)
Cho $d$ là một số nguyên không phải là số chính phương, nên $d \neq 0, 1$. Đặt $\sqrt d = i\sqrt{\lvert d \rvert}$ khi $d < 0$. **Vành số nguyên bậc hai** $\mathbb{Z}[\sqrt d]$ là tập các số phức $a + b\sqrt d$ với $a$ và $b$ nguyên.
:::

::: lean def:idom-quadratic-ring
:::

Tập $\mathbb{Z}[\sqrt d]$ chứa $1$ và đóng với phép trừ. Nó đóng với phép nhân, vì $(\sqrt d)^2 = d$ cho
$$ (a + b\sqrt d)(c + e\sqrt d) = (ac + dbe) + (ae + bc)\sqrt d . $$ {#eq:idom-product}
Vậy nó là một vành con của $\mathbb{C}$ theo @prop:rng-subring-test, và nó là một miền nguyên, vì là vành con của một trường. Với $d = -1$ nó là $\mathbb{Z}[i]$. Với $d > 0$ nó nằm trong $\mathbb{R}$.

Mỗi phần tử chỉ có một dạng $a + b\sqrt d$. Thật vậy, cho $a + b\sqrt d = a' + b'\sqrt d$ với $b \neq b'$. Khi đó $\sqrt d = (a - a')/(b' - b)$ là một số hữu tỉ. Điều này sai: với $d < 0$, $\sqrt d$ không phải là số thực, và với $d > 0$, $\sqrt d$ vô tỉ theo @exr:pc-sqrt-irrational. Vậy $b = b'$, và khi đó $a = a'$.

::: definition def:idom-norm (Chuẩn)
Liên hợp của $x = a + b\sqrt d$ trong $\mathbb{Z}[\sqrt d]$ là $\bar x = a - b\sqrt d$. **Chuẩn** của $x$ là số nguyên
$$ N(x) = x \bar x = a^2 - db^2 . $$
:::

::: lean def:idom-norm
:::

Với $d < 0$ liên hợp là liên hợp phức, và $N(x) = \lvert x \rvert^2 = a^2 + \lvert d \rvert b^2$ là bình phương khoảng cách từ $x$ tới $0$. Đây là bình phương bán kính trong @fig:idom-opening. Với $d > 0$ liên hợp không phải là liên hợp phức, và chuẩn có thể âm: $N(1 + \sqrt 2) = 1 - 2 = -1$. Trong cả hai trường hợp $N(x) = 0$ chỉ khi $x = 0$, vì $a^2 = db^2$ với $b \neq 0$ sẽ làm $d = (a/b)^2$ thành một số chính phương.

::: proposition prop:idom-norm-multiplicative (Chuẩn có tính nhân)
Với mọi $x$ và $y$ trong $\mathbb{Z}[\sqrt d]$, $\overline{xy} = \bar x \bar y$ và $N(xy) = N(x)N(y)$.
:::

::: proof
Cho $x = a + b\sqrt d$ và $y = c + e\sqrt d$. Theo @eq:idom-product với $-b$ và $-e$ thay cho $b$ và $e$, $\bar x \bar y = (ac + dbe) - (ae + bc)\sqrt d$, và đây là $\overline{xy}$. Vậy $N(xy) = xy \, \overline{xy} = x \bar x \, y \bar y = N(x)N(y)$, vì vành giao hoán.
:::

::: lean prop:idom-norm-multiplicative
:::

Viết ra cụ thể, mệnh đề này là đẳng thức
$$ (a^2 - db^2)(c^2 - de^2) = (ac + dbe)^2 - d(ae + bc)^2 , $$
mà Brahmagupta đã biết vào thế kỷ thứ bảy. @exr:idom-norm-mult dùng nó để viết các số thành tổng của hai bình phương.

## Phần tử khả nghịch

Chuẩn biến các câu hỏi về $\mathbb{Z}[\sqrt d]$ thành các câu hỏi về số nguyên. Câu hỏi đầu tiên là những phần tử nào khả nghịch.

::: proposition prop:idom-units-norm (Phần tử khả nghịch có chuẩn ±1)
Một phần tử $x$ của $\mathbb{Z}[\sqrt d]$ là khả nghịch khi và chỉ khi $N(x) = \pm 1$. Khi đó $x^{-1} = N(x)\bar x$.
:::

::: proof
Cho $xy = 1$. Khi đó $N(x)N(y) = N(1) = 1$ theo @prop:idom-norm-multiplicative. Cả hai nhân tử là số nguyên, nên $N(x) = \pm 1$. Ngược lại, cho $N(x) = \pm 1$. Khi đó $x \cdot N(x)\bar x = N(x)^2 = 1$, và $N(x)\bar x$ nằm trong $\mathbb{Z}[\sqrt d]$.
:::

::: lean prop:idom-units-norm
:::

::: example ex:idom-units-imaginary (Phần tử khả nghịch với d < 0)
Cho $d < 0$. Một phần tử khả nghịch $a + b\sqrt d$ có $a^2 + \lvert d \rvert b^2 = 1$. Với $d = -1$ điều này cho bốn phần tử khả nghịch $\pm 1$ và $\pm i$, như trong @exr:rng-gaussian-units. Với $d \leq -2$ nó buộc $b = 0$ và $a = \pm 1$. Vậy $\mathbb{Z}[\sqrt{-5}]^{\times} = \{1, -1\}$.
:::

Với $d < 0$ các phần tử có một chuẩn cho trước nằm trên một đường tròn, nên chỉ có hữu hạn phần tử như vậy. @fig:idom-norms cho thấy chuẩn của các số nguyên Gauss trong một hình vuông. Chuẩn $2$ của $1 + i$ nhân với chuẩn $5$ của $2 + i$ là chuẩn $10$ của tích $(1 + i)(2 + i) = 1 + 3i$. Các số $3$, $7$, $11$ và $12$ không bao giờ xuất hiện như chuẩn. Chúng không phải là tổng của hai bình phương.

::: figure fig:idom-norms {fig=a4-idom-norms width=0.6}
Chuẩn $a^2 + b^2$ của mỗi số nguyên Gauss $a + bi$ với $\lvert a \rvert, \lvert b \rvert \leq 4$, chuẩn càng lớn thì màu càng đậm. Các ô được khoanh là $1 + i$, $2 + i$ và tích của chúng $1 + 3i$, với các chuẩn $2$, $5$ và $10 = 2 \cdot 5$.
:::

Với $d > 0$ bức tranh thay đổi. Các phần tử có chuẩn $\pm 1$ nằm trên hai hyperbol $a^2 - db^2 = \pm 1$, và có thể có vô hạn phần tử khả nghịch.

::: example ex:idom-sqrt2-powers (Các lũy thừa của 1 + √2)
Cho $\varepsilon = 1 + \sqrt 2$ trong $\mathbb{Z}[\sqrt 2]$. Khi đó $N(\varepsilon) = -1$, nên $\varepsilon$ khả nghịch với $\varepsilon^{-1} = -\bar\varepsilon = -1 + \sqrt 2$. Các lũy thừa của nó là
$$ \varepsilon^2 = 3 + 2\sqrt 2, \qquad \varepsilon^3 = 7 + 5\sqrt 2, \qquad \varepsilon^4 = 17 + 12\sqrt 2 , $$
với các chuẩn $1, -1, 1$. Vì $\varepsilon > 1$, các lũy thừa $\varepsilon^n$ đôi một khác nhau, nên $\mathbb{Z}[\sqrt 2]$ có vô hạn phần tử khả nghịch.
:::

Phép nhân với $\varepsilon$ gửi $a + b\sqrt 2$ tới $(a + 2b) + (a + b)\sqrt 2$. Vậy nó di chuyển các phần tử khả nghịch dọc theo hai hyperbol của @fig:idom-units-sqrt2, mỗi bước chuyển từ hyperbol này sang hyperbol kia.

::: figure fig:idom-units-sqrt2 {fig=a4-idom-units-sqrt2 width=0.85}
Các phần tử khả nghịch $a + b\sqrt 2$ của $\mathbb{Z}[\sqrt 2]$ dưới dạng các điểm $(a, b)$. Hyperbol nét liền là $a^2 - 2b^2 = 1$ và hyperbol nét đứt là $a^2 - 2b^2 = -1$. Các mũi tên đi theo $1$, $\varepsilon$, $\varepsilon^2$ và $\varepsilon^3$ với $\varepsilon = 1 + \sqrt 2$. Mỗi bước chúng đổi hyperbol và đi ra xa dọc theo các tiệm cận $b = \pm a/\sqrt 2$.
:::

::: proposition prop:idom-sqrt2-units (Các phần tử khả nghịch của Z[√2])
Các phần tử khả nghịch của $\mathbb{Z}[\sqrt 2]$ là các số $\pm(1 + \sqrt 2)^n$ với $n \in \mathbb{Z}$.
:::

::: proof
Đặt $\varepsilon = 1 + \sqrt 2$. Trước hết cho $v = a + b\sqrt 2$ là một phần tử khả nghịch với $v > 1$. Ta chứng minh rằng $v \geq \varepsilon$. Ta có $v\bar v = \pm 1$, nên $\lvert \bar v \rvert = 1/v < 1$. Khi đó $2a = v + \bar v > 1 - 1 = 0$ và $2b\sqrt 2 = v - \bar v > 1 - 1 = 0$. Vậy $a$ và $b$ là các số nguyên dương, và $v = a + b\sqrt 2 \geq 1 + \sqrt 2 = \varepsilon$.

Bây giờ cho $u$ là một phần tử khả nghịch bất kỳ. Thay $u$ bằng $-u$ nếu cần, để $u > 0$. Vì $\varepsilon > 1$, có một số nguyên $n$ với $\varepsilon^n \leq u < \varepsilon^{n+1}$. Phần tử khả nghịch $v = u\varepsilon^{-n}$ thỏa mãn $1 \leq v < \varepsilon$. Theo phần đầu, $v$ không lớn hơn $1$, nên $v = 1$ và $u = \varepsilon^n$.
:::

::: lean prop:idom-sqrt2-units
:::

Cùng lập luận này đúng với mọi $d > 1$, một khi đã biết một phần tử khả nghịch khác $\pm 1$. Khi đó nó cho một phần tử khả nghịch nhỏ nhất $\varepsilon > 1$, và mọi phần tử khả nghịch đều là $\pm \varepsilon^n$. @exr:idom-sqrt3-units làm điều này với $d = 3$, và @exr:idom-pell với mọi $d$.

## Phân tích bằng chuẩn

Một phần tử của một miền nguyên, khác $0$ và không khả nghịch, đôi khi có thể viết thành tích của hai phần tử không khả nghịch. Trong $\mathbb{Z}[\sqrt d]$ với $d < 0$, chuẩn tìm ra mọi tích như vậy. Nếu $x = yz$ với $y$ và $z$ không khả nghịch thì $N(y)N(z) = N(x)$ với $N(y) > 1$ và $N(z) > 1$. Vậy $N(y)$ là một ước $m$ của $N(x)$ với $1 < m < N(x)$. Có hữu hạn phần tử có chuẩn $m$, và ta thử từng phần tử.

Để kiểm tra $y$ có chia hết $x$ không, tính trong $\mathbb{C}$: $x/y = x\bar y/N(y)$. Vậy $y$ chia hết $x$ trong $\mathbb{Z}[\sqrt d]$ khi và chỉ khi số nguyên $N(y)$ chia hết cả hai hệ số của $x\bar y$. Mỗi phân tích xuất hiện hai lần, dưới dạng $yz$ và dưới dạng $zy$, và thêm một lần nữa với mỗi phần tử khả nghịch $u$, dưới dạng $(uy)(u^{-1}z)$. Ta liệt kê mỗi phân tích một lần.

::: algorithm alg:idom-factor-norm (Các phân tích của x bằng chuẩn, với d < 0)
1. $n \gets N(x)$
2. với mỗi $m = 2, 3, \dots$ với $m^2 \leq n$ và $m \mid n$
3. | với mỗi $y = a + b\sqrt d$ với $a^2 + \lvert d \rvert b^2 = m$
4. | | nếu $m$ chia hết cả hai hệ số của $x\bar y$
5. | | | $z \gets x\bar y/m$
6. | | | ghi lại cặp $\{y, z\}$, trừ khi nó đã được ghi, không kể thứ tự và phần tử khả nghịch
7. trả về các cặp đã ghi
:::

Cận $m^2 \leq n$ ở bước 2 là đủ, vì một trong hai nhân tử có chuẩn nhỏ hơn. Chuẩn $m$ ít nhất là $2$ và $n/m \geq m \geq 2$, nên cả hai nhân tử đều không khả nghịch. Ở bước 3, $\lvert b \rvert \leq \sqrt{m/\lvert d \rvert}$ và $a = \pm\sqrt{m - \lvert d \rvert b^2}$, nên vòng lặp ngắn.

Gói `quadint` viết một phần tử $a + b\sqrt d$ thành một cặp giá trị `int64`. Chuẩn và phép thử khả nghịch mỗi cái chỉ một dòng:

```go file=examples/A4/quadint/quadint.go region=norm
// Conj returns the conjugate a - b√d of x = a + b√d.
func (r Ring) Conj(x Elem) Elem { return Elem{x.A, -x.B} }

// Norm returns N(x) = x * Conj(x) = a² - db².
func (r Ring) Norm(x Elem) int64 { return x.A*x.A - r.D*x.B*x.B }

// IsUnit reports whether x is a unit: N(x) = ±1, with inverse ±Conj(x).
func (r Ring) IsUnit(x Elem) bool {
    n := r.Norm(x)
    return n == 1 || n == -1
}
```

Vòng lặp đi theo các bước của thuật toán. Phương thức `OfNorm` liệt kê các phần tử có chuẩn $m$, `Div` thực hiện phép thử ở bước 4, và `Canon` chọn một phần tử từ mỗi tập $\{uy : u \text{ là một phần tử khả nghịch}\}$:

```go file=examples/A4/quadint/quadint.go region=factor
for m := int64(2); m*m <= n; m++ { // N(y) <= N(z), so N(y)^2 <= N(x)
    if n%m != 0 {
        continue
    }
    for _, y := range r.OfNorm(m) {
        z, ok := r.Div(x, y)
        if !ok {
            continue // N(y) | N(x), but y does not divide x
        }
        cy, cz := r.Canon(y), r.Canon(z)
        key := [2]Elem{cy, cz}
        if less(cz, cy) {
            key = [2]Elem{cz, cy}
        }
        if seen[key] {
            continue
        }
        seen[key] = true
        q, _ := r.Div(x, cy)
        out = append(out, [2]Elem{cy, q})
    }
}
```

::: example ex:idom-six (Hai phân tích của 6)
Cho $d = -5$ và $x = 6$, nên $n = 36$. Các ước $m$ với $m^2 \leq 36$ là $2, 3, 4, 6$. Không có phần tử nào có chuẩn $2$ hoặc $3$, vì $a^2 + 5b^2$ không nhận giá trị nào trong hai giá trị đó. Các phần tử có chuẩn $4$ là $\pm 2$, và $6 = 2 \cdot 3$. Các phần tử có chuẩn $6$ là $\pm 1 \pm \sqrt{-5}$. Với $y = 1 + \sqrt{-5}$, $x\bar y = 6 - 6\sqrt{-5}$, và $6$ chia hết cả hai hệ số, nên $z = 1 - \sqrt{-5}$. Ba phần tử còn lại cho cùng cặp đó, không kể thứ tự và dấu. Vậy thuật toán trả về hai cặp:
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) . $$
Chương trình tìm ra đúng hai cặp đó. Với $x = 9$ nó tìm ra $9 = 3 \cdot 3 = (2 + \sqrt{-5})(2 - \sqrt{-5})$. Với $x = 2$, $3$ và $1 \pm \sqrt{-5}$ nó không tìm ra cặp nào, vì các chuẩn $4$, $9$ và $6$ của chúng sẽ cần một nhân tử có chuẩn $2$ hoặc $3$.
:::

Vậy $2$, $3$ và $1 \pm \sqrt{-5}$ không thể tách thêm, và $6$ là tích của các phần tử như vậy theo hai cách. Hai phân tích này không chỉ sai khác nhau bởi các phần tử khả nghịch, vì các chuẩn $4$ và $9$ của $2$ và $3$ khác chuẩn $6$ của $1 \pm \sqrt{-5}$. Chương 4 làm rõ điều này: $\mathbb{Z}[\sqrt{-5}]$ là một miền nguyên không có phân tích duy nhất.

::: remark rem:idom-other-rings (Các vành bậc hai khác)
Vành $\mathbb{Z}[\sqrt d]$ không phải lúc nào cũng là vành tốt nhất thuộc loại của nó. Với $d = -3$, số $\omega = (-1 + \sqrt{-3})/2$ là một nghiệm của $x^2 + x + 1$, cũng như $i$ là một nghiệm của $x^2 + 1$, nhưng $\omega$ không nằm trong $\mathbb{Z}[\sqrt{-3}]$. Vành các số $a + b\omega$ lớn hơn, và nó có tính chất tốt hơn. Điều tương tự xảy ra với mọi $d$ có $d \equiv 1 \pmod 4$.
:::

::: check chk:idom-quadratic
1. Tính $(2 + \sqrt 3)(5 - 2\sqrt 3)$ và chuẩn của hai nhân tử và của tích.
2. Tìm mọi phần tử có chuẩn $9$ trong $\mathbb{Z}[\sqrt{-5}]$.
3. Tìm nghịch đảo của $3 + 2\sqrt 2$ trong $\mathbb{Z}[\sqrt 2]$, và viết nó thành một lũy thừa của $1 + \sqrt 2$.
4. $1 + \sqrt{-5}$ có chia hết $3$ trong $\mathbb{Z}[\sqrt{-5}]$ không? Dùng chuẩn.
:::

## Phương trình Pell {#sec:idom-pell-link link=T1}

Tập sách về lý thuyết số nghiên cứu các phần tử khả nghịch của $\mathbb{Z}[\sqrt d]$ với $d > 1$ dưới một tên gọi khác. [[pell-equation|Phương trình Pell]] $x^2 - dy^2 = 1$ (@def:pell-equation) tìm các phần tử $x + y\sqrt d$ có chuẩn $1$, là các phần tử khả nghịch theo @prop:idom-units-norm. Tập sách đó tìm một nghiệm nhỏ nhất lớn hơn $1$ bằng liên phân số, và chứng minh rằng mọi nghiệm đều là $\pm \varepsilon^n$ (@thm:pell-all-solutions), bằng lập luận của @prop:idom-sqrt2-units. Nghiệm cơ bản của nó (@def:pell-fundamental) có chuẩn $1$. Vậy với $d = 2$ nó là $\varepsilon^2 = 3 + 2\sqrt 2$, bình phương của phần tử khả nghịch nhỏ nhất $1 + \sqrt 2$ có chuẩn $-1$.
