---
title: Không gian vectơ trên một trường
source: content/A2-advanced-linear-algebra/01-vector-spaces/02-fld-spaces.md
source_hash: "78eddadc"
translator: agent
reviewed_by: ""
---

Một không gian vectơ trên một trường $F$ được định nghĩa bằng tám quy tắc của @def:vector-space, với các vô hướng lấy từ $F$. A1, Mục 4.7 đã làm thay đổi này và nhận xét rằng phép khử vẫn hoạt động mà không cần thay đổi gì khác. Trong tập sách này $F$ luôn là một trường, và “không gian” có nghĩa là một không gian vectơ trên $F$. Khi có hai trường cùng xuất hiện, ta nói “không gian trên $F$” hoặc “$F$-không gian”. Mục này thu thập các ví dụ mà phần còn lại của tập sách dùng đến, và xét các mặt phẳng nhỏ nhất có thể có.

## Các ví dụ chuẩn

Các danh sách $F^n$ gồm $n$ phần tử của $F$, với các phép toán theo từng thành phần, lập thành một không gian. Các ma trận $F^{m \times n}$ cũng vậy. Với một tập $X$ bất kỳ, các hàm từ $X$ vào $F$ lập thành một không gian $F^X$, với $(f + g)(x) = f(x) + g(x)$ và $(cf)(x) = cf(x)$. Hai trường hợp của $F^X$ hay gặp lại: $X = \{1, \dots, n\}$ cho $F^n$, và $X = \mathbb{N} = \{0, 1, 2, \dots\}$ cho các dãy $F^{\mathbb{N}}$.

Các đa thức $F[x]$ lập thành một không gian, với tổng và bội lấy theo từng hệ số. Nó là một không gian con của không gian các dãy, nếu ta xem một đa thức là dãy $(a_0, a_1, a_2, \dots)$ các hệ số của nó, dãy này bằng không kể từ một vị trí nào đó trở đi.

::: pitfall pit:fld-polynomial-function (Một đa thức không phải là hàm của nó)
Trên $\mathbb{R}$, hai đa thức khác nhau có giá trị khác nhau tại một điểm nào đó, nên A1 có thể đồng nhất một đa thức với hàm của nó. Trên một trường hữu hạn, điều này không còn đúng. Trong $\mathbb{F}_2[x]$, đa thức $x^2 + x$ khác không, nhưng giá trị của nó bằng $0$ tại $x = 0$ và bằng $1 + 1 = 0$ tại $x = 1$. Vậy nó cho hàm không trên $\mathbb{F}_2$. Trong tập sách này, một đa thức là danh sách các hệ số của nó, và $x^2 + x \neq 0$ trong $\mathbb{F}_2[x]$.
:::

Một trường là một không gian trên mỗi trường con của nó. Nếu $F$ là một trường con của $K$, các phần tử của $K$ cộng được với nhau, và tích $ca$ với $c$ thuộc $F$ và $a$ thuộc $K$ là một bội. Các quy tắc của không gian là các quy tắc của trường $K$. Vậy $\mathbb{C}$ là một không gian trên $\mathbb{R}$, $\mathbb{R}$ là một không gian trên $\mathbb{Q}$, và $\mathbb{Q}(\sqrt{2})$ là một không gian trên $\mathbb{Q}$ với cơ sở $1$, $\sqrt{2}$. Các không gian này là chủ đề của @sec:fld-change-of-field.

## Phép khử trên một trường bất kỳ

Phép khử Gauss-Jordan (@alg:gauss-jordan) cộng các bội của các hàng và chia cho các phần tử trụ. Nó không dùng thêm tính chất nào khác của các số, nên nó chạy được trên mọi trường với phép tính của trường đó. Phiên bản Go dưới đây nhận trường như một tham số. Một `Field[E]` là bất cứ thứ gì có các phép toán `Zero`, `One`, `Add`, `Neg`, `Mul`, `Inv` và `IsZero` trên các phần tử kiểu `E`. Gói này có hai trường: `Fp`, các số nguyên modulo một số nguyên tố, và `Q`, các số hữu tỉ chính xác của `math/big`.

::: algorithm alg:fld-rref (Dạng bậc thang rút gọn trên một trường)
1. đặt $\mathit{row} = 1$
2. với mỗi cột $\mathit{col}$, từ trái sang phải
3. | tìm một hàng $k \ge \mathit{row}$ có phần tử khác không trong cột $\mathit{col}$; nếu không có, chuyển sang cột tiếp theo
4. | đổi chỗ hàng $k$ và hàng $\mathit{row}$, và chia hàng $\mathit{row}$ cho phần tử trụ của nó
5. | trừ các bội của hàng $\mathit{row}$ khỏi mọi hàng khác, để khử sạch cột
6. | ghi nhận $\mathit{col}$ là một cột trụ, và tăng $\mathit{row}$ thêm 1
7. trả về ma trận và các cột trụ
:::

```go file=examples/A2/field/field.go region=rref
var pivots []int
row := 0
for col := 0; row < len(r) && col < len(r[0]); col++ {
    k := row // find a nonzero entry at or below row in this column
    for k < len(r) && f.IsZero(r[k][col]) {
        k++
    }
    if k == len(r) {
        continue // no pivot in this column
    }
    r[row], r[k] = r[k], r[row]
    inv := f.Inv(r[row][col])
    for j := range r[row] { // make the pivot 1
        r[row][j] = f.Mul(inv, r[row][j])
    }
    for i := range r { // clear the column above and below
        if i != row && !f.IsZero(r[i][col]) {
            c := f.Neg(r[i][col])
            for j := range r[i] {
                r[i][j] = f.Add(r[i][j], f.Mul(c, r[row][j]))
            }
        }
    }
    pivots = append(pivots, col)
    row++
}
```

::: example ex:fld-system-f5 (Một hệ trên trường có năm phần tử)
Giải trên $\mathbb{F}_5$:
$$ x + 2y + 3z = 1 , \qquad 2x + y + z = 0 , \qquad 3x + y = 2 . $$
Trừ 2 lần hàng 1 khỏi hàng 2, và 3 lần hàng 1 khỏi hàng 3. Theo modulo 5, ta được
$$ \left[\begin{array}{ccc|c} 1 & 2 & 3 & 1 \\ 0 & 2 & 0 & 3 \\ 0 & 0 & 1 & 4 \end{array}\right] , $$
vì chẳng hạn phần tử thứ hai của hàng 2 là $1 - 2 \cdot 2 = -3 = 2$ và phần tử thứ ba của hàng 3 là $0 - 3 \cdot 3 = -9 = 1$. Nghịch đảo của 2 là 3, nên nhân hàng 2 với 3 cho $y = 9 = 4$. Hàng 3 nói rằng $z = 4$. Khi đó $x = 1 - 2 \cdot 4 - 3 \cdot 4 = -19 = 1$. Nghiệm duy nhất là $(1, 4, 4)$, và phép thử Go kiểm tra nó trong từng phương trình: với phương trình thứ hai, $2 + 4 + 4 = 10 = 0$.
:::

Hạng của một ma trận phụ thuộc vào trường. Một ma trận các số nguyên là một ma trận trên $\mathbb{Q}$ và, sau khi lấy số dư, trên mỗi $\mathbb{F}_p$. Phép khử trên $\mathbb{F}_p$ là phép khử trên $\mathbb{Q}$ trong đó ta giữ lại các số dư, chừng nào không có phần tử trụ nào là bội của $p$. Khi một phần tử trụ là bội của $p$, hạng modulo $p$ có thể giảm.

::: example ex:fld-rank-depends (Một hạng phụ thuộc vào trường)
Ma trận Vandermonde trên các số 1, 2 và 6 là
$$ A = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 4 \\ 1 & 6 & 36 \end{bmatrix} , \qquad \det A = (2 - 1)(6 - 1)(6 - 2) = 20 . $$
Trên $\mathbb{Q}$, hạng của nó bằng 3. Trên $\mathbb{F}_5$, số 6 trở thành 1 và 36 trở thành 1, nên hàng 1 và hàng 3 bằng nhau, và hạng bằng 2. Trên $\mathbb{F}_2$, các hàng là $(1, 1, 1)$, $(1, 0, 0)$, $(1, 0, 0)$, và hạng lại bằng 2. Trên $\mathbb{F}_3$ và $\mathbb{F}_7$, mà 3 và 7 không chia hết 20, hạng bằng 3. Tổng quát, gọi $r$ là hạng trên $\mathbb{Q}$. Hạng trên $\mathbb{F}_p$ không vượt quá $r$, và nó nhỏ hơn chỉ với các số nguyên tố $p$ chia hết mọi định thức con cấp $r \times r$, ở đây chỉ có 2 và 5.
:::

## Mặt phẳng trên một trường hữu hạn

Không gian $\mathbb{F}_q^2$, với một trường hữu hạn có $q$ phần tử, có $q^2$ điểm. Một đường thẳng qua gốc tọa độ là bao tuyến tính của một vectơ khác không $v$, gồm $q$ bội $tv$. Hai vectơ khác không cho cùng một đường thẳng khi vectơ này là bội của vectơ kia, và mỗi đường thẳng chứa $q - 1$ vectơ khác không. Vậy mặt phẳng có
$$ \frac{q^2 - 1}{q - 1} = q + 1 $$
đường thẳng qua gốc tọa độ. Với $\mathbb{F}_3$, số này là 4, bốn đường thẳng của @fig:fld-opening. Một đường thẳng nói chung là một tập $p + \operatorname{span}(v)$, một đường thẳng qua gốc tọa độ được tịnh tiến bởi một điểm $p$. Các bản tịnh tiến của cùng một đường thẳng qua gốc tọa độ thì song song: chúng không cắt nhau, và cùng nhau chúng phủ kín mặt phẳng. Mỗi đường thẳng qua gốc tọa độ có $q^2 / q = q$ bản tịnh tiến, nên mặt phẳng trên $\mathbb{F}_q$ có $q(q + 1)$ đường thẳng, tức là 12 đường với $q = 3$. @fig:fld-finite-plane-lines cho thấy cả 12 đường.

::: figure fig:fld-finite-plane-lines {fig=a2-fld-finite-plane-lines width=0.95}
Mười hai đường thẳng của mặt phẳng trên $\mathbb{F}_3$, chia thành bốn lớp các đường thẳng song song. Trong mỗi ô, ba đường thẳng cùng một phương được vẽ bằng ba màu, và cùng nhau chúng phủ kín chín điểm. Hai đường thẳng ở hai ô khác nhau cắt nhau tại đúng một điểm.
:::

Hình vẽ cho thấy các tiên đề của một hình học hữu hạn. Hai điểm nằm trên đúng một đường thẳng, và hai đường thẳng có phương khác nhau cắt nhau tại đúng một điểm. Các chứng minh giải một hệ $2 \times 2$, như trên $\mathbb{R}$. Những mặt phẳng như vậy được dùng để thiết kế thí nghiệm, và @exr:fld-plane-design đếm các thành phần của chúng.

::: check chk:fld-spaces
1. Liệt kê các điểm của đường thẳng qua $(0, 0)$ và $(1, 3)$ trong $\mathbb{F}_5^2$. $\mathbb{F}_5^2$ có bao nhiêu đường thẳng qua gốc tọa độ?
2. Tìm một đa thức khác không trong $\mathbb{F}_3[x]$ mà hàm của nó trên $\mathbb{F}_3$ bằng không.
3. Hạng của $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ trên $\mathbb{Q}$, trên $\mathbb{F}_2$ và trên $\mathbb{F}_3$ bằng bao nhiêu?
:::
