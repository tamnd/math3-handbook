---
title: "Phương trình Markov"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/04-dcfr-markov.md
source_hash: "a1f2a5f7"
translator: agent
reviewed_by: ""
---

Ba giá trị đầu tiên của phổ có cùng một dạng:
$$ \sqrt5 = \sqrt{9 - \tfrac{4}{1^2}}, \qquad \sqrt8 = \sqrt{9 - \tfrac{4}{2^2}}, \qquad \frac{\sqrt{221}}{5} = \sqrt{9 - \tfrac{4}{5^2}} . $$
Những số nào tiếp theo $1, 2, 5$? Markov tìm ra câu trả lời trong phương trình
$$ x^2 + y^2 + z^2 = 3xyz . $$ {#eq:dcfr-markov}

::: definition def:dcfr-markov-number (Số Markov)
Một **số Markov** là một phần tử của một nghiệm của @eq:dcfr-markov trong các số nguyên dương.
:::

Một nghiệm nguyên dương là một [[markov-triple|bộ ba Markov]]. Ta viết các phần tử của nó theo thứ tự $x \leq y \leq z$. Phương trình đối xứng, nên việc này không làm mất tính tổng quát.

## Cây các nghiệm

Cố định hai phần tử, chẳng hạn $x$ và $y$. Khi đó $z$ là một nghiệm của $X^2 - 3xyX + x^2 + y^2$, và nghiệm kia là $3xy - z$. Vậy mỗi bộ ba $(x, y, z)$ có ba bộ ba kề: thay một phần tử bằng nghiệm kia của phương trình bậc hai của nó. T1 đã dùng bộ ba kề nhỏ hơn. Ta cần cả ba.

::: theorem thm:dcfr-markov-tree (Cây các bộ ba Markov) {lean="none: Mathlib has no Markov equation; an exercise proves the descent step"}
Cho $x \leq y \leq z$ là một bộ ba Markov khác $(1, 1, 1)$ và khác $(1, 1, 2)$.

1. Ta có $x < y < z$. Bộ ba kề có $3xy - z$ thay cho $z$ có phần tử lớn nhất là $y$. Các bộ ba kề có $3xz - y$ thay cho $y$ và có $3yz - x$ thay cho $x$ nhận các số này làm phần tử lớn nhất, và $z < 3xz - y < 3yz - x$.
2. Vẽ một cạnh giữa hai bộ ba kề nhau. Khi đó mọi bộ ba Markov tạo thành một cây có gốc $(1, 1, 1)$. Các bộ ba đầu tiên của cây là $(1,1,1)$, $(1,1,2)$, $(1,2,5)$, và từ $(1, 2, 5)$ trở đi, mỗi bộ ba có đúng hai bộ ba kề với phần tử lớn nhất lớn hơn.
:::

Kế hoạch của chứng minh là một phép xuống thang. Đúng một bộ ba kề có phần tử lớn nhất nhỏ hơn, nên từ mỗi bộ ba có một đường đi xuống, và đường này phải kết thúc ở gốc.

::: proof
Theo @thm:oly-markov-tree, ta có $x < y < z$, và $(x, y, 3xy - z)$ là một bộ ba có phần tử lớn nhất là $y$. Với hai bộ ba kề còn lại, $3xz - y \geq 3z - y > 2z$ và $(3yz - x) - (3xz - y) = (y - x)(3z + 1) > 0$. Điều này chứng minh phần thứ nhất.

Với phần thứ hai, gọi phần tử lớn nhất của một bộ ba là chiều cao của nó. Bộ ba $(1, 1, 1)$ có ba bộ ba kề $(1, 1, 2)$, và chúng là cùng một bộ ba. Bộ ba $(1, 1, 2)$ có các bộ ba kề là $(1, 1, 1)$, và $(1, 2, 5)$ hai lần, vì $3\cdot1\cdot2 - 1 = 5$. Theo phần thứ nhất, mọi bộ ba khác có đúng một bộ ba kề có chiều cao nhỏ hơn và hai bộ ba kề có chiều cao lớn hơn.

Bắt đầu từ một bộ ba bất kỳ và đi đến bộ ba kề thấp hơn, hết lần này đến lần khác. Chiều cao là một số nguyên dương và giảm dần, nên đường đi kết thúc, và nó chỉ có thể kết thúc ở $(1, 1, 1)$. Vậy đồ thị liên thông. Giả sử đồ thị có một chu trình. Lấy một bộ ba có chiều cao lớn nhất trên chu trình. Hai bộ ba kề nhau và khác nhau không bao giờ có cùng chiều cao, nên cả hai bộ ba kề với nó trên chu trình đều thấp hơn, và chúng khác nhau. Nhưng không bộ ba nào có hai bộ ba kề thấp hơn. Vậy không có chu trình nào, và đồ thị là một cây.
:::

@fig:dcfr-markov-tree cho thấy năm tầng của cây.

::: figure fig:dcfr-markov-tree {fig=t8-dcfr-markov-tree width=1.0}
Cây các bộ ba Markov từ $(1, 2, 5)$ trở đi. Một con thay phần tử nhỏ nhất, còn con kia thay phần tử ở giữa. Phần tử lớn nhất mới được in đậm. Hai đường đi đậm hơn mang các bộ ba có phần tử $1$ (phía trên) và có phần tử $2$ (phía dưới).
:::

Đường đi đậm phía trên mang các bộ ba có phần tử $1$: các số Markov $1, 2, 5, 13, 34, 89, \dots$ là các số Fibonacci, cứ cách một số lại lấy một số. Đường đi đậm phía dưới mang các bộ ba có phần tử $2$, và $1, 5, 29, 169, 985, \dots$ là các số Pell, cứ cách một số lại lấy một số (@exr:dcfr-edges).

Vì mỗi bộ ba xuất hiện một lần, chương trình không cần danh sách các bộ ba đã gặp. Phần tử lớn nhất tăng ở mỗi bước, nên ta có thể dừng một nhánh khi nó vượt qua một cận.

```go file=examples/T8/spectrum/spectrum.go region=tree
// Triple is a solution x <= y <= z of x^2 + y^2 + z^2 = 3xyz.
type Triple struct{ X, Y, Z int64 }

// Children returns the two neighbors of t with a larger largest entry. The
// triple t must be (1, 2, 5) or a triple above it in the tree.
func (t Triple) Children() [2]Triple {
    return [2]Triple{
        {t.X, t.Z, 3*t.X*t.Z - t.Y},
        {t.Y, t.Z, 3*t.Y*t.Z - t.X},
    }
}

// Triples returns the triples with largest entry at most bound, each once.
func Triples(bound int64) []Triple {
    var out []Triple
    for _, t := range []Triple{{1, 1, 1}, {1, 1, 2}} {
        if t.Z <= bound {
            out = append(out, t)
        }
    }
    stack := []Triple{{1, 2, 5}}
    for len(stack) > 0 {
        t := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if t.Z > bound {
            continue
        }
        c := t.Children()
        out, stack = append(out, t), append(stack, c[0], c[1])
    }
    return out
}
```

::: example ex:dcfr-markov-numbers (Các số Markov đến 1000)
Chương trình tìm được $13$ bộ ba có phần tử lớn nhất không quá $1000$. Các số Markov là
$$ 1, 2, 5, 13, 29, 34, 89, 169, 194, 233, 433, 610, 985 . $$
Các số $\sqrt{9 - 4/m^2}$ với $m = 1, 2, 5, 13, 29$ là $2.2361$, $2.8284$, $2.9732$, $2.9961$, $2.9992$. Số tiếp theo, với $m = 34$, là $2.9994$.
:::

## Định lý Markov

::: theorem thm:dcfr-markov (Markov, phát biểu mà không chứng minh) {lean="none: Mathlib has no Lagrange spectrum"}
Các số nhỏ hơn $3$ trong phổ Lagrange đúng là các số $\sqrt{9 - 4/m^2}$, trong đó $m$ là một số Markov. Phổ Markov có cùng các phần tử nhỏ hơn $3$. Mọi $\xi$ có $1/k(\xi) < 3$ là một số vô tỉ bậc hai.
:::

Đây là **định lý Markov về phổ**. Ông chứng minh nó trong hai bài báo về các dạng toàn phương không xác định [@markov1879; @markov1880]. Có một chứng minh đầy đủ trong [@aigner2013, Chapter 9]. Theo @prop:dcfr-period, chu kỳ $2, 2, 1, 1, 1, 1$ cho giá trị ứng với $m = 13$, và $2, 2, 2, 2, 1, 1$ cho giá trị ứng với $m = 29$. Ta chỉ dùng định lý này để mô tả hình.

Có vô hạn số Markov, nên có vô hạn giá trị nằm dưới $3$ và tiến đến số này. Tại chính $3$, có một điều mới xảy ra: có một tập không đếm được các số có $1/k(\xi) = 3$ (@exr:dcfr-uncountable).

## Một câu hỏi mở

Mỗi số Markov $m > 2$ là phần tử lớn nhất của một bộ ba nào đó. Nếu $m$ xuất hiện trong một bộ ba có một phần tử lớn hơn, hãy đi xuống cho đến khi nó là phần tử lớn nhất. Số này có xác định bộ ba đó không? Với $m \leq 1000$, danh sách cho thấy $13$ số và $13$ bộ ba, nên câu trả lời là có. Giả thuyết rằng điều này đúng với mọi $m$ được gọi là giả thuyết duy nhất. Theo Aigner, giả thuyết này có từ một bài báo của Frobenius năm 1913 [@aigner2013]. Tính đến ngày 2026-12-24, câu hỏi này còn mở. Giả thuyết đã được chứng minh cho lũy thừa của một số nguyên tố [@langtan2007], và @exr:dcfr-prime-power đưa ra một chứng minh.

::: check chk:dcfr-markov
1. Tìm ba bộ ba kề của $(2, 5, 29)$.
2. Đi xuống từ $(5, 29, 433)$ đến $(1, 1, 1)$.
3. Tính $\sqrt{9 - 4/m^2}$ với $m = 5$ dưới dạng một phân số có căn bậc hai, và so sánh với @ex:dcfr-constants.
4. Vì sao chứng minh rằng không có chu trình cần việc không có hai bộ ba kề nhau nào cùng chiều cao?
:::
