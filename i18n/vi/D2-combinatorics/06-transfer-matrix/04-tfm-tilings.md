---
title: Lát domino
source: content/D2-combinatorics/06-transfer-matrix/04-tfm-tilings.md
source_hash: "275fe6ab"
translator: agent
reviewed_by: ""
---

Phần mở đầu chương đã hỏi về các phép lát một dải bằng các quân domino. Mục này trả lời câu hỏi đó cho các dải chiều cao 2 và 3 bằng tay, và cho chiều cao $m$ bất kỳ bằng một ma trận chuyển cỡ $2^m$. Mục kết thúc bằng công thức của Kasteleyn, Temperley và Fisher cho bảng có kích thước bất kỳ, mà ta phát biểu không chứng minh.

## Phép lát và trạng thái của một nhát cắt

::: definition def:tfm-domino-tiling (Phép lát domino)
Một quân domino là một hình chữ nhật gồm $1 \times 2$ hoặc $2 \times 1$ ô vuông đơn vị. Một **phép lát domino** của một bảng gồm $m$ hàng và $n$ cột ô vuông đơn vị là một tập các quân domino phủ mỗi ô của bảng đúng một lần. Mỗi quân domino nằm trên hai ô của bảng có chung một cạnh.
:::

::: lean def:tfm-domino-tiling
:::

Một phép lát là một [[perfect-matching|cặp ghép hoàn hảo]] của đồ thị lưới có các đỉnh là các ô, như trong các bài tập của D1 về cặp ghép. Một bảng có $mn$ lẻ không có phép lát nào, vì mỗi quân domino phủ hai ô.

Đánh số các hàng $0, 1, \dots, m - 1$ và các cột $1, \dots, n$. Cắt bảng dọc theo đường giữa cột $j$ và cột $j + 1$. Một quân domino nằm ngang có thể vắt qua nhát cắt, và trạng thái của nhát cắt là tập các hàng mà tại đó có một quân domino vắt qua. Ta viết một trạng thái thành một từ gồm $m$ bit, hoặc thành số có các chữ số nhị phân là các bit đó, với hàng $r$ là bit của $2^r$. Nhát cắt trước cột đầu tiên và nhát cắt sau cột cuối cùng có trạng thái 0, vì không quân domino nào ra khỏi bảng.

Cách lát cột $j + 1$ chỉ phụ thuộc vào trạng thái $s$ của nhát cắt trước nó. Các hàng thuộc $s$ đã được phủ từ bên trái. Mỗi ô khác của cột được phủ bởi một quân domino dựng đứng cùng với ô bên dưới nó, hoặc bởi một quân domino nằm ngang vắt sang cột tiếp theo. Dựng một đồ thị trên các trạng thái với một cạnh $s \to t$ cho mỗi cách lấp đầy một cột từ trạng thái $s$ sao cho các quân domino nằm ngang đi ra khỏi cột nằm ở các hàng của $t$. Khi đó các phép lát của bảng là các hành trình độ dài $n$ từ trạng thái 0 đến trạng thái 0.

::: proposition prop:tfm-domino-2n (Lát một dải 2 nhân n) {lean="none: thư viện này chỉ có các lũy thừa của ma trận chuyển, chưa có số các cách lát"}
Số phép lát domino của một dải $2 \times n$ là số Fibonacci $F_{n+1}$.
:::

::: proof
Từ trạng thái 0, một cột là một quân domino dựng đứng, quay về trạng thái 0, hoặc hai quân domino nằm ngang, đến trạng thái 3. Từ trạng thái 3 cột đã đầy, và trạng thái tiếp theo là 0. Các trạng thái 1 và 2 không thể đạt tới từ 0. Vậy ma trận chuyển trên các trạng thái 0 và 3 là ma trận Fibonacci của @sec:tfm-walks, và phần tử $(0, 0)$ của lũy thừa bậc $n$ của nó là $F_{n+1}$, theo nghịch đảo ta đã tìm ở đó.
:::

Đây là số đếm $d_n$ của @exr:rec-domino-strip, giờ được tìm ra dưới dạng các hành trình.

## Dải chiều cao 3

Với $m = 3$ có tám trạng thái. Từ trạng thái 0 một cột có thể được lấp đầy theo ba cách. Ba quân domino nằm ngang dẫn đến trạng thái 7. Một quân domino dựng đứng ở các hàng 0 và 1 và một quân nằm ngang ở hàng 2 dẫn đến trạng thái 4. Một quân domino nằm ngang ở hàng 0 và một quân dựng đứng bên dưới nó dẫn đến trạng thái 1. Từ 7 cột đã đầy và trạng thái tiếp theo là 0. Từ 1 các hàng 1 và 2 còn trống, và chúng nhận một quân domino dựng đứng, đến 0, hoặc hai quân nằm ngang, đến 6. Từ 6 chỉ hàng 0 còn trống, và nó nhận một quân domino nằm ngang, đến 1. Các trạng thái 4 và 3 là ảnh đối xứng của 1 và 6. @fig:tfm-domino-states vẽ đồ thị.

::: figure fig:tfm-domino-states {fig=d2-tfm-domino-states width=0.95}
Sáu trạng thái của các nhát cắt của một dải $3 \times n$ có thể đạt tới từ trạng thái 0, và mười cạnh giữa chúng. Mỗi trạng thái là một cột với các hàng đã được phủ từ bên trái được tô màu. Một phép lát của dải $3 \times n$ là một hành trình đóng độ dài $n$ tại trạng thái 0.
:::

Các trạng thái 2 và 5 không bao giờ xuất hiện, vì từ 2 các hàng trống 0 và 2 không kề nhau và cả hai đều cần quân domino nằm ngang, điều này cho 5, và từ 5 trạng thái tiếp theo là 2.

::: proposition prop:tfm-domino-3n (Lát một dải 3 nhân n) {lean="none: needs a transfer matrix for the `3 × n` strip, long"}
Gọi $t_n$ là số phép lát domino của một dải $3 \times n$. Khi đó
$$ \sum_{n \ge 0} t_n x^n = \frac{1 - x^2}{1 - 4x^2 + x^4} , $$ {#eq:tfm-domino-3n}
nên $t_n = 0$ với $n$ lẻ, và $t_n = 4 t_{n-2} - t_{n-4}$ với $n \ge 4$ chẵn, trong đó $t_0 = 1$ và $t_2 = 3$.
:::

::: proof
Gọi $T(x)$ là hàm sinh của các hành trình từ 0 đến 0, và $U(x)$ là hàm sinh của các hành trình từ 1 đến 0. Theo tính đối xứng, $U(x)$ cũng đếm các hành trình từ 4 đến 0. Một hành trình từ 0 đến 0 độ dài ít nhất 1 bắt đầu bằng $0 \to 7 \to 0$, hoặc bằng bước đến 1, hoặc bằng bước đến 4. Một hành trình từ 1 đến 0 bắt đầu bằng bước $1 \to 0$, hoặc bằng $1 \to 6 \to 1$. Vậy
$$ T = 1 + x^2 T + 2x U , \qquad U = x T + x^2 U . $$
Phương trình thứ hai cho $U = xT/(1 - x^2)$. Thế vào phương trình thứ nhất và nhân với $1 - x^2$:
$$ T \bigl( (1 - x^2)^2 - 2x^2 \bigr) = 1 - x^2 , $$
và $(1 - x^2)^2 - 2x^2 = 1 - 4x^2 + x^4$. Hệ thức truy hồi là mẫu số được đọc như trong @thm:gf-rational.
:::

Ma trận đầy đủ của tám trạng thái cho $\det(I - xA) = (1 - 4x^2 + x^4)(1 - x^2)^2$, và thừa số thừa bị giản ước, như ở các từ có dãy liền lẻ. Các nghiệm của $y^2 - 4y + 1$ là $2 \pm \sqrt 3$, nên $t_{2k}$ tăng như $(2 + \sqrt 3)^k$, và bạn sẽ tìm ra công thức chính xác trong @exr:tfm-domino-three-formula.

## Bảng có chiều cao bất kỳ

Với một bảng chiều cao $m$, ma trận chuyển $T_m$ có cỡ $2^m$. Hàng của nó ứng với trạng thái $s$ được tìm bằng cách lấp đầy cột từ trên xuống. Tại mỗi hàng trống $r$, ta hoặc đặt một quân domino nằm ngang, thêm $r$ vào trạng thái tiếp theo, hoặc đặt một quân domino dựng đứng trên các hàng $r$ và $r + 1$, nếu hàng $r + 1$ cũng còn trống.

::: algorithm alg:tfm-domino (Ma trận chuyển của các phép lát domino)
1. đầu vào: chiều cao $m$; đầu ra: ma trận $2^m \times 2^m$ $T_m$
2. với mỗi trạng thái $s = 0, 1, \dots, 2^m - 1$: gọi $\mathrm{fill}(s, 0, 0)$
3. $\mathrm{fill}(s, r, t)$:
4. | nếu $r = m$: cộng 1 vào phần tử $(s, t)$ và trả về
5. | nếu hàng $r$ thuộc $s$: $\mathrm{fill}(s, r + 1, t)$ và trả về
6. | $\mathrm{fill}(s, r + 1, t \cup \{r\})$
7. | nếu $r + 1 < m$ và hàng $r + 1$ không thuộc $s$: $\mathrm{fill}(s, r + 2, t)$
:::

Hàm `DominoMatrix` của `examples/D2/transfer` làm theo các bước này, với các trạng thái là các mặt nạ bit:

```go file=examples/D2/transfer/transfer.go region=domino
var fill func(r, next int)
fill = func(r, next int) {
    switch {
    case r == m:
        T[s][next]++
    case s&(1<<r) != 0: // covered from the left
        fill(r+1, next)
    default:
        // a horizontal domino reaches into the next column
        fill(r+1, next|1<<r)
        // a vertical domino covers the rows r and r + 1
        if r+1 < m && s&(1<<(r+1)) == 0 {
            fill(r+2, next)
        }
    }
}
fill(0, 0)
```

Hàm `Domino(m, n)` nhân vectơ của trạng thái 0 với $T_m$ $n$ lần và đọc phần tử của trạng thái 0, mất khoảng $4^m n$ phép toán. Với bàn cờ vua nó cho $\texttt{Domino}(8, 8) = 12\,988\,816$. Các phép kiểm thử kiểm tra rằng $T_3$ cho các số của @prop:tfm-domino-3n, và rằng `DetIMinusXA` của $T_3$ là đa thức ở trên.

Với chiều cao $m$ cố định, hàm sinh của các phép lát các bảng $m \times n$ là hữu tỉ, theo @thm:tfm-transfer, với mẫu số bậc nhiều nhất $2^m$. Bậc này tăng nhanh theo $m$, và với các bảng vuông $n \times n$ ma trận chuyển không cho dạng đóng nào. Kasteleyn, cùng Temperley và Fisher, đã tìm ra một dạng đóng năm 1961 bằng một phương pháp khác, viết số đếm thành định thức của một ma trận có dấu của đồ thị lưới.

::: theorem thm:tfm-kasteleyn (Kasteleyn, Temperley và Fisher) {lean="none: Kasteleyn matrices and their eigenvalues, long"}
Số phép lát domino của một bảng gồm $m$ hàng và $n$ cột là
$$ \prod_{j=1}^{\lceil m/2 \rceil} \prod_{k=1}^{\lceil n/2 \rceil} \Bigl( 4 \cos^2 \frac{j \pi}{m + 1} + 4 \cos^2 \frac{k \pi}{n + 1} \Bigr) . $$ {#eq:tfm-kasteleyn}
:::

Ta không chứng minh định lý này. Khi $m$ và $n$ đều lẻ, thừa số với $j = (m + 1)/2$ và $k = (n + 1)/2$ bằng 0, đúng như phải thế. Với $m = n = 2$ tích chỉ có một thừa số $4 \cdot \tfrac14 + 4 \cdot \tfrac14 = 2$. Với $m = n = 8$ nó bằng $12\,988\,816$, số đếm của ma trận chuyển, và @fig:tfm-kasteleyn vẽ một trong các phép lát này. Các phép kiểm thử của `examples/D2/transfer` so sánh @eq:tfm-kasteleyn với `Domino` cho mọi $m, n \le 8$.

::: figure fig:tfm-kasteleyn {fig=d2-tfm-kasteleyn width=0.55}
Một trong 12.988.816 phép lát domino của bảng $8 \times 8$. Các quân domino nằm ngang được tô một màu và các quân dựng đứng được tô một màu khác.
:::

::: check chk:tfm-tilings
1. Vẽ 3 phép lát của dải $3 \times 2$, và cho hành trình trạng thái của mỗi phép lát.
2. Dùng @prop:tfm-domino-3n để tìm $t_8$ và $t_{10}$.
3. Tính @eq:tfm-kasteleyn với $m = 2$ và $n = 3$, và so sánh với @prop:tfm-domino-2n.
:::
