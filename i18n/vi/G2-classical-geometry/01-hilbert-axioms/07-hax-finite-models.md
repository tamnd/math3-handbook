---
title: Mặt phẳng afin hữu hạn
source: content/G2-classical-geometry/01-hilbert-axioms/07-hax-finite-models.md
source_hash: "c057391d"
translator: agent
reviewed_by: ""
---

Mô hình bốn điểm của @sec:hax-incidence thỏa mãn các tiên đề liên thuộc và tiên đề Playfair với đúng một đường song song. Nó là thành viên nhỏ nhất của một họ các mô hình hữu hạn. Thứ tự và sự bằng nhau không đóng vai trò gì trong mục này.

::: definition def:hax-affine-plane (Mặt phẳng afin hữu hạn)
Một mặt phẳng afin là một hình học liên thuộc trong đó, với mỗi đường thẳng $\ell$ và mỗi điểm $P$ không nằm trên $\ell$, có đúng một đường thẳng đi qua $P$ song song với $\ell$. Một **mặt phẳng afin hữu hạn** là một mặt phẳng afin có hữu hạn điểm.
:::

::: lean def:hax-affine-plane
:::

## Mặt phẳng trên một trường

Cho $K$ là một [[field|trường]] có $q$ phần tử. Mặt phẳng afin trên $K$ có các điểm $(x, y)$ với $x, y \in K$, và hai loại đường thẳng: với mỗi $m, b \in K$, đường thẳng $y = mx + b$, và với mỗi $c \in K$, đường thẳng $x = c$.

::: proposition prop:hax-plane-over-field (Mặt phẳng trên một trường) {lean="none: thư viện này chưa phát biểu kết quả này"}
Với mỗi trường hữu hạn $K$ có $q$ phần tử, mặt phẳng afin trên $K$ là một mặt phẳng afin hữu hạn có $q^2$ điểm và $q^2 + q$ đường thẳng.
:::

::: proof
Cho $(x_1, y_1) \ne (x_2, y_2)$. Nếu $x_1 = x_2$, đường thẳng $x = x_1$ chứa cả hai điểm, và không đường thẳng $y = mx + b$ nào chứa cả hai, vì nó chứa một điểm với mỗi giá trị của $x$. Nếu $x_1 \ne x_2$, đường thẳng $y = mx + b$ chứa cả hai đúng khi $m = (y_2 - y_1)/(x_2 - x_1)$ và $b = y_1 - m x_1$, và không đường thẳng $x = c$ nào chứa cả hai. Vậy I1 đúng. Mỗi đường thẳng có $q \ge 2$ điểm, và $(0, 0)$, $(1, 0)$, $(0, 1)$ không thẳng hàng.

Hai đường thẳng $y = mx + b$ và $y = m'x + b'$ với $m \ne m'$ gặp nhau tại $x = (b' - b)/(m - m')$. Với $m = m'$ và $b \ne b'$, chúng song song. Hai đường thẳng $x = c$ và $x = c'$ với $c \ne c'$ song song, và một đường thẳng $x = c$ gặp mỗi đường thẳng $y = mx + b$. Vậy các đường song song với một đường thẳng là các đường thẳng có cùng hệ số góc, hoặc các đường thẳng $x = c'$ khác. Qua một điểm nằm ngoài đường thẳng có đúng một trong số chúng đi qua. Có $q^2$ đường thẳng $y = mx + b$ và $q$ đường thẳng $x = c$.
:::

Với một số nguyên tố $p$, điều này cho mặt phẳng trên $\mathbb{F}_p$ có cấp $p$. Các số nguyên modulo $4$ không tạo thành một trường, và chúng không cho một mặt phẳng: các điểm $(0, 0)$ và $(2, 0)$ nằm trên hai đường thẳng $y = 0$ và $y = 2x$. Dù vậy, vẫn có một trường có bốn phần tử. Các phần tử của nó là $0$, $1$, $a$ và $a + 1$, với $1 + 1 = 0$ và $a^2 = a + 1$. Các bảng suy ra từ các quy tắc này; chẳng hạn $a(a + 1) = a^2 + a = 2a + 1 = 1$.

## Đếm

::: proposition prop:hax-finite-affine-counts (Các số đếm trong một mặt phẳng afin hữu hạn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Trong một mặt phẳng afin hữu hạn, có một số $n \ge 2$, gọi là [cấp]{.idx key="mặt phẳng afin hữu hạn!cấp"} của mặt phẳng, sao cho:

1. mỗi đường thẳng có $n$ điểm;
2. mỗi điểm nằm trên $n + 1$ đường thẳng;
3. có $n^2$ điểm;
4. có $n^2 + n$ đường thẳng.
:::

::: proof
Ta cũng gọi hai đường thẳng là song song khi chúng trùng nhau. Trong một mặt phẳng afin, quan hệ này có tính bắc cầu. Cho $k \parallel m$ và $m \parallel l$, và cho $k$ và $l$ gặp nhau tại một điểm $P$. Nếu $P$ nằm trên $m$, thì $k = m = l$. Nếu không, $k$ và $l$ là các đường song song với $m$ đi qua $P$, nên $k = l$.

(1) Trước hết cho $\ell$ và $m$ gặp nhau tại một điểm $O$. Chọn $A$ trên $\ell$ và $B$ trên $m$, cả hai khác $O$, và cho $k$ là đường thẳng $AB$. Với một điểm $X$ của $\ell$, cho $X'$ là điểm mà đường song song với $k$ đi qua $X$ gặp $m$. Đường song song này thật sự gặp $m$, vì một đường thẳng song song với cả $k$ và $m$ sẽ làm $k \parallel m$ theo tính bắc cầu, nhưng $k$ chỉ gặp $m$ tại $B$. Ánh xạ $X \mapsto X'$ là một song ánh từ $\ell$ đến $m$, vì cùng quy tắc đó từ $m$ đến $\ell$ là ánh xạ ngược của nó. Vậy $\ell$ và $m$ có cùng số điểm. Nếu $\ell \parallel m$, một đường thẳng $t$ đi qua một điểm của $\ell$ và một điểm của $m$ gặp cả hai, và mỗi đường $\ell$ và $m$ có số điểm bằng số điểm của $t$.

(2) Cho $P$ là một điểm, và $\ell$ là một đường thẳng không đi qua $P$, đường này tồn tại theo I3. Mỗi điểm $Q$ trong $n$ điểm của $\ell$ cho đường thẳng $PQ$, và các đường thẳng này phân biệt. Mỗi đường thẳng khác đi qua $P$ không gặp $\ell$, nên nó là đường song song duy nhất. Như vậy có $n + 1$ đường thẳng.

(3) Đây là @exr:hax-n-squared.

(4) Đếm các cặp gồm một điểm và một đường thẳng đi qua nó. Mỗi điểm trong $n^2$ điểm nằm trên $n + 1$ đường thẳng, và mỗi đường thẳng có $n$ điểm, nên số $L$ các đường thẳng thỏa mãn $L n = n^2 (n + 1)$.
:::

Vậy mô hình bốn điểm có cấp $2$, và mặt phẳng trên một trường có $q$ phần tử có cấp $q$. Mỗi trường hữu hạn có số phần tử là một lũy thừa của số nguyên tố, và với mỗi lũy thừa của số nguyên tố có một trường, nên mỗi lũy thừa của số nguyên tố là cấp của một mặt phẳng afin. Không có mặt phẳng afin nào cấp $6$ hay $10$, và chưa ai biết liệu có tồn tại một mặt phẳng có cấp không phải là lũy thừa của số nguyên tố hay không.

## Kiểm tra các tiên đề bằng chương trình

Một cấu trúc liên thuộc hữu hạn là một danh sách các đường thẳng, mỗi đường thẳng là một danh sách các điểm. Chương trình examples/G2/incidence kiểm tra các tiên đề ở dạng này. Nó đánh số các điểm là $0, 1, \dots, N - 1$.

::: algorithm alg:hax-check-axioms (Kiểm tra các tiên đề liên thuộc)
1. với mỗi cặp điểm $p < q$, đếm các đường thẳng chứa cả hai; nếu số đếm khác $1$, báo lỗi I1
2. với mỗi đường thẳng, nếu nó có ít hơn hai điểm, báo lỗi I2; nếu nó chứa mọi điểm, báo lỗi I3
3. nếu không có đường thẳng nào, báo lỗi I3
:::

Bước 2 kiểm tra I3 ở một dạng hợp với một chương trình: có một đường thẳng, và không đường thẳng nào chứa mọi điểm. Cùng với I1 và I2, điều này tương đương với I3.

```go file=examples/G2/incidence/incidence.go region=check-axioms
// CheckAxioms returns nil when the structure satisfies the three incidence
// axioms: two points lie on exactly one line, a line has two points, and
// three points lie on no line. Otherwise it returns the first failure.
func (s Structure) CheckAxioms() error {
    on := s.on()
    for p := 0; p < s.N; p++ {
        for q := p + 1; q < s.N; q++ {
            k := 0
            for i := range s.Lines {
                if on[i][p] && on[i][q] {
                    k++
                }
            }
            if k != 1 {
                return fmt.Errorf("I1: points %d and %d lie on %d lines", p, q, k)
            }
        }
    }
    for i, l := range s.Lines {
        if len(l) < 2 {
            return fmt.Errorf("I2: line %d has %d points", i, len(l))
        }
        if len(l) == s.N {
            return fmt.Errorf("I3: line %d holds every point", i)
        }
    }
    if len(s.Lines) == 0 {
        return fmt.Errorf("I3: there is no line")
    }
    return nil
}
```

Cùng gói đó đếm, với một đường thẳng $\ell$ và một điểm $P$ nằm ngoài nó, các đường thẳng đi qua $P$ không gặp $\ell$. Tệp kiểm thử của nó kiểm tra rằng mô hình ba điểm và mặt phẳng Fano không có đường song song, và rằng mô hình bốn điểm có một đường. Nó cũng kiểm tra rằng các mặt phẳng trên các trường có $2$, $3$, $4$, $5$ và $7$ phần tử là các mặt phẳng afin với các số đếm của @prop:hax-finite-affine-counts.

::: algorithm alg:hax-affine-plane (Dựng mặt phẳng trên một trường)
1. đánh số điểm $(x, y)$ là $xq + y$
2. với mỗi hệ số góc $m$ và mỗi $b$, thêm đường thẳng gồm các điểm $(x, mx + b)$
3. với mỗi $c$, thêm đường thẳng gồm các điểm $(c, y)$
:::

```go file=examples/G2/incidence/incidence.go region=affine-plane
// AffinePlane returns the affine plane over the field f. The point (x, y)
// has the number x*q + y. The lines are y = m x + b for all m and b, and
// x = c for all c, so there are q*q + q of them.
func AffinePlane(f Field) Structure {
    q := f.Q
    s := Structure{N: q * q}
    for m := 0; m < q; m++ {
        for b := 0; b < q; b++ {
            var l []int
            for x := 0; x < q; x++ {
                y := f.Add[f.Mul[m][x]][b]
                l = append(l, x*q+y)
            }
            s.Lines = append(s.Lines, l)
        }
    }
    for c := 0; c < q; c++ {
        var l []int
        for y := 0; y < q; y++ {
            l = append(l, c*q+y)
        }
        s.Lines = append(s.Lines, l)
    }
    return s
}
```

Trường được cho bởi các bảng cộng và nhân của nó. Với trường có bốn phần tử, chương trình viết $a$ là $2$ và $a + 1$ là $3$. Khi đó phép cộng là phép hoặc loại trừ của hai bit, vì $1 + 1 = 0$ và $a + a = 0$.

::: check chk:hax-finite-models
1. Một mặt phẳng afin cấp $5$ có bao nhiêu điểm và bao nhiêu đường thẳng? Có bao nhiêu đường thẳng đi qua mỗi điểm?
2. Trong mặt phẳng trên $\mathbb{F}_5$, hãy tìm đường thẳng đi qua $(1, 2)$ song song với $y = 3x + 1$.
3. Trong trường có bốn phần tử, hãy tính $a \cdot a$, $(a + 1)(a + 1)$ và nghịch đảo của $a$.
:::
