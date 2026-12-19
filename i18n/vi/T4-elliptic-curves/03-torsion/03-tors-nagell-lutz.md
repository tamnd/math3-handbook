---
title: "Định lý Nagell-Lutz"
source: content/T4-elliptic-curves/03-torsion/03-tors-nagell-lutz.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Các đa thức chia tìm ra các điểm xoắn có một cấp cho trước. Chúng không cho biết nên thử những cấp nào. Trên $\mathbb{Q}$, định lý của Nagell và Lutz giải quyết điều này: nó để lại một danh sách hữu hạn các điểm ứng viên, tất cả đều có tọa độ nguyên.

## Phát biểu

::: theorem thm:tors-nagell-lutz (Định lý Nagell-Lutz)
Cho $E : y^2 = x^3 + ax + b$ với $a, b \in \mathbb{Z}$ và $D = 4a^3 + 27b^2 \neq 0$. Cho $P = (x, y) \in E(\mathbb{Q})$ là một điểm có cấp hữu hạn. Khi đó $x$ và $y$ là các số nguyên, và hoặc $y = 0$ hoặc $y^2$ chia hết $D$.
:::

Đây là **định lý Nagell-Lutz**. Biệt thức của $E$ là $\Delta = -16D$, nên $D \neq 0$ nói rằng $E$ là một đường cong eliptic. Chứng minh nằm trong @sec:tors-proof. Sau đây là bốn bước của nó.

1. Một điểm hữu tỉ có $x = m/e^2$ và $y = n/e^3$ ở dạng tối giản, với cùng một $e$.
2. Với mỗi số nguyên tố $p$, các điểm có $p \mid e$, cùng với $O$, tạo thành một nhóm con $E(p)$ không có điểm xoắn nào ngoài $O$.
3. Vậy một điểm xoắn có $e = 1$: tọa độ của nó là các số nguyên.
4. Nếu $P$ là điểm xoắn và $y \neq 0$, thì $2P$ là điểm xoắn và $2P \neq O$. Vậy $x(2P)$ cũng là một số nguyên, và khi đó một đồng nhất thức giữa các đa thức buộc $y^2 \mid D$.

Bước 4 dựa trên đồng nhất thức
$$ (3x^2 + 4a)(x^4 - 2ax^2 - 8bx + a^2) - (3x^3 - 5ax - 27b)(x^3 + ax + b) = 4a^3 + 27b^2 , $$ {#eq:tors-identity}
đồng nhất thức này đúng trong $\mathbb{Z}[a, b, x]$ và có thể kiểm tra bằng cách khai triển. Trong tích thứ nhất, thừa số $x^4 - 2ax^2 - 8bx + a^2$ là $4y^2x(2P)$ theo @eq:tors-double-x. Trong tích thứ hai, thừa số $x^3 + ax + b$ là $y^2$.

Mỗi giả thiết đều quan trọng. Các hệ số phải là số nguyên. Điểm $(2, 3)$ của $y^2 = x^3 + 1$ có cấp 6, và phép thế $x = 4x'$, $y = 8y'$ biến đường cong thành $y'^2 = x'^3 + \tfrac{1}{64}$, trên đó cùng điểm ấy là $(\tfrac12, \tfrac38)$.

Dạng rút gọn cũng quan trọng. Với phương trình Weierstrass tổng quát có hệ số nguyên, một điểm xoắn có thể có thừa số 2 ở mẫu số, và phát biểu cần được sửa lại [@silverman2009, Section VIII.7].

Định lý không có chiều đảo. Một ứng viên vượt qua phép thử không nhất thiết có cấp hữu hạn, như ví dụ tiếp theo chỉ ra.

## Dùng định lý

Định lý cho một danh sách hữu hạn các ứng viên: các số nguyên $y = 0$ và $y > 0$ với $y^2 \mid D$, và với mỗi số như vậy, các nghiệm nguyên $x$ của $x^3 + ax + b - y^2$. Một ứng viên là một điểm xoắn đúng khi các bội của nó vẫn là ứng viên và đạt tới $O$. Nếu một bội $kP \neq O$ không phải là ứng viên, thì $kP$ không phải là điểm xoắn, nên $P$ cũng không phải là điểm xoắn.

::: proposition prop:tors-x3-plus-1 (Nhóm con xoắn của y^2 = x^3 + 1)
Trên $y^2 = x^3 + 1$, nhóm con xoắn của $E(\mathbb{Q})$ là nhóm cyclic cấp 6 của @prop:glaw-e1-z6, sinh bởi $(2, 3)$.
:::

::: proof
Ở đây $a = 0$ và $b = 1$, nên $D = 27$. Các số nguyên $y \geq 0$ với $y = 0$ hoặc $y^2 \mid 27$ là 0, 1 và 3. Phương trình $x^3 = y^2 - 1$ có các nghiệm nguyên $x = -1$, $x = 0$ và $x = 2$ cho ba giá trị này. Vậy các ứng viên là $(-1, 0)$, $(0, \pm 1)$ và $(2, \pm 3)$. Cùng với $O$, chúng là sáu điểm của @prop:glaw-e1-z6, và tất cả đều có cấp hữu hạn.
:::

@fig:tors-nagell-lutz cho thấy năm đường thẳng $y = 0, \pm 1, \pm 3$ của chứng minh này và các điểm nguyên trên chúng.

::: figure fig:tors-nagell-lutz {fig=t4-tors-nagell-lutz width=0.62}
Phép thử Nagell-Lutz trên $y^2 = x^3 + 1$, với $D = 27$. Các độ cao ứng viên là $y = 0$ và $y = \pm 1, \pm 3$, các $y$ có $y^2 \mid 27$. Các điểm nguyên trên các đường thẳng này là năm điểm afin có cấp hữu hạn.
:::

::: example ex:tors-x3-plus-8 (Một ứng viên có cấp vô hạn)
Lấy $y^2 = x^3 + 8$, với $D = 27 \cdot 64 = 1728 = 2^6 \cdot 3^3$. Các $y > 0$ có $y^2 \mid D$ là 1, 2, 3, 4, 6, 8, 12 và 24. Thử từng số, $x^3 + 8 = y^2$ chỉ có nghiệm nguyên khi $y = 3$ và $y = 4$, với $x = 1$ và $x = 2$. Cùng với $y = 0$ và $x = -2$, các ứng viên là $(-2, 0)$, $(1, \pm 3)$ và $(2, \pm 4)$.

Điểm $(-2, 0)$ có cấp 2. Với $(1, 3)$, tiếp tuyến có hệ số góc $3/6 = 1/2$, nên $x(2P) = \tfrac14 - 2 = -\tfrac74$, không phải số nguyên. Với $(2, 4)$, hệ số góc là $12/8 = 3/2$, và một lần nữa $x(2P) = \tfrac94 - 4 = -\tfrac74$. Vậy bốn điểm $(1, \pm 3)$ và $(2, \pm 4)$ có cấp vô hạn, và $E(\mathbb{Q})_{\mathrm{tors}} = \{O, (-2, 0)\}$.
:::

Ở đây $9 \mid 1728$ và $16 \mid 1728$, nhưng $(1, 3)$ và $(2, 4)$ có cấp vô hạn. Điều kiện $y^2 \mid D$ là cần, không phải là đủ.

## Thuật toán

::: algorithm alg:tors-nagell-lutz (Nhóm con xoắn bằng Nagell-Lutz)
Đầu vào: các số nguyên $a$, $b$ với $D = 4a^3 + 27b^2 \neq 0$.
1. $T \gets \{O\}$
2. với mỗi số nguyên $y \geq 0$ có $y = 0$ hoặc $y^2 \mid D$:
3. với mỗi nghiệm nguyên $x$ của $x^3 + ax + b - y^2$, và mỗi $P \in \{(x, y), (x, -y)\}$:
4. $Q \gets P$; $k \gets 1$
5. trong khi $Q \neq O$ và $Q$ có tọa độ nguyên với $y(Q) = 0$ hoặc $y(Q)^2 \mid D$: $Q \gets Q + P$; $k \gets k + 1$
6. nếu $Q = O$ thì thêm $P$ vào $T$, với cấp $k$
7. trả về $T$
:::

Vòng lặp ở bước 5 dừng. Các ứng viên tạo thành một tập hữu hạn, nên nếu mọi bội của $P$ đều là ứng viên thì hai bội trong số đó trùng nhau, và $P$ có cấp hữu hạn. Theo @thm:tors-nagell-lutz, mọi bội của một điểm xoắn đều là ứng viên, nên thuật toán tìm ra mọi điểm xoắn. Các nghiệm nguyên ở bước 3 là các ước của $b - y^2$, hoặc là 0 và các căn bậc hai nguyên của $-a$ khi $b = y^2$.

```go file=examples/T4/torsion/torsion.go region=nagell-lutz
// NagellLutz returns the affine points of finite order of y^2 = x^3 + ax + b,
// ordered by x and then by y, for a curve with 4a^3 + 27b^2 != 0. The
// candidates are the integer points with y = 0 or y^2 | 4a^3 + 27b^2. A
// candidate P has finite order when its multiples reach O while every
// multiple is again a candidate; a multiple that is not a candidate shows
// that P has infinite order.
func NagellLutz(a, b int64) []Point {
    E := ellcurve.NewQ(0, 0, 0, a, b)
    D := Disc(a, b)
    var out []Point
    for _, y := range candidateY(D) {
        for _, x := range intRoots(a, b-y*y) {
            for _, s := range signs(y) {
                P := E.PointInt(x, s)
                if n := order(E, P, D); n > 0 {
                    out = append(out, Point{x, s, n})
                }
            }
        }
    }
    sort.Slice(out, func(i, j int) bool {
        if out[i].X != out[j].X {
            return out[i].X < out[j].X
        }
        return out[i].Y < out[j].Y
    })
    return out
}

// order follows P, 2P, 3P, ... and returns the first k with kP = O, or 0 as
// soon as a multiple breaks the conditions of the Nagell-Lutz theorem.
func order(E *ellcurve.Curve[*big.Rat], P ellcurve.Point[*big.Rat], D *big.Int) int {
    R := P
    for k := 1; ; k++ {
        if R.Inf {
            return k
        }
        if !candidate(R, D) {
            return 0
        }
        var err error
        if R, err = E.Add(R, P); err != nil {
            return 0
        }
    }
}
```

Các phép thử kiểm tra cấp của $E(\mathbb{Q})_{\mathrm{tors}}$ cho mười một đường cong, trong đó có $y^2 = x^3 + 1$, $x^3 + 8$, $x^3 - x$ và $x^3 + 4x$, với cấp 6, 2, 4 và 4. Trên $y^2 = x^3 + 4x$, điểm $(2, 4)$ có cấp 4, vì $2(2, 4) = (0, 0)$.

::: check chk:tors-nagell-lutz
1. Hãy liệt kê các $y$ mà định lý cho phép trên $y^2 = x^3 - 2$.
2. Vì sao định lý phải giả thiết rằng $a$ và $b$ là các số nguyên?
3. Trên $y^2 = x^3 + 8$, điểm $(1, 3)$ vượt qua phép thử $y^2 \mid D$. Nó có cấp hữu hạn không?
:::
