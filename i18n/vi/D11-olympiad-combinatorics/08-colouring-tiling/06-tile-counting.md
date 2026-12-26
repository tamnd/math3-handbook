---
title: "Đếm các cách lát"
source: content/D11-olympiad-combinatorics/08-colouring-tiling/06-tile-counting.md
source_hash: "328e0a37"
translator: agent
reviewed_by: ""
---

Các mục trước hỏi một bảng có lát được hay không. Mục này hỏi nó có bao nhiêu cách lát. Gọi $T(m, n)$ là số cách lát bằng domino của bảng $m \times n$, với $T(m, 0) = 1$ cho bảng rỗng.

## Hai hàng

Nhìn vào đầu bên trái của một cách lát bảng $2 \times n$, như trong @fig:tile-two-by-n. Hoặc một quân domino dọc phủ cột 0, và phần còn lại là một cách lát bảng $2 \times (n - 1)$, hoặc một quân domino ngang phủ ô $(0, 0)$. Trong trường hợp thứ hai, ô $(0, 1)$ ở trên nó cũng phải chứa một quân domino ngang, và phần còn lại là một cách lát bảng $2 \times (n - 2)$. Vậy
$$ T(2, n) = T(2, n - 1) + T(2, n - 2) \quad (n \ge 2), $$
với $T(2, 0) = T(2, 1) = 1$. Đây là các [[fibonacci-number|số Fibonacci]], dịch đi một chỉ số: $T(2, n) = F_{n+1}$. Đây là @exr:rec-domino-strip của D1 Chương 6.

::: figure fig:tile-two-by-n {fig=d11-tile-two-by-n}
Mọi cách lát bằng domino của bảng $2 \times n$ với $n = 1$ đến 5. Các cách lát được tô đậm bắt đầu bằng một quân domino dọc, và có $T(2, n - 1)$ cách như vậy. Các cách còn lại bắt đầu bằng hai quân domino ngang, và có $T(2, n - 2)$ cách như vậy. Các số đếm là 1, 2, 3, 5 và 8.
:::

## Ba hàng

Bảng $3 \times n$ có $3n$ ô, nên $T(3, n) = 0$ với $n$ lẻ. Với $n$ chẵn, đầu bên trái có nhiều trường hợp hơn, và một trong số đó để lại một bảng không phải hình chữ nhật. Vì vậy ta đếm hai loại bảng cùng lúc. Đặt $f(n) = T(3, n)$, và gọi $g(n)$ là số cách lát bằng domino của bảng $3 \times n$ bớt ô trên cùng bên trái $(0, 2)$.

::: proposition prop:tile-three-by-n (Ba hàng) {lean="none: thư viện này chỉ có bước từ hai công thức truy hồi đến công thức cuối và các giá trị, chưa có công thức truy hồi cho số cách lát"}
Với $n \ge 2$, $f(n) = f(n - 2) + 2 g(n - 1)$, và với $n \ge 3$, $g(n) = f(n - 1) + g(n - 2)$, với $f(0) = 1$, $f(1) = 0$, $g(1) = 1$ và $g(2) = 0$. Vậy
$$ T(3, n) = 4 \, T(3, n - 2) - T(3, n - 4) \quad (n \ge 4), $$
và $T(3, 0), T(3, 2), T(3, 4), \dots$ là $1, 3, 11, 41, 153, 571, 2131, \dots$
:::

::: proof
Nhìn vào cột 0 của bảng đầy đủ, như ở bên trái của @fig:tile-three-by-n. Nếu ba quân domino ngang phủ nó, chúng cũng phủ cột 1, và còn lại một bảng đầy đủ $n - 2$ cột. Nếu không, một quân domino dọc phủ hai ô của cột 0, hoặc hàng 0 và hàng 1, hoặc hàng 1 và hàng 2. Ô thứ ba chứa một quân domino ngang, và phần còn lại là một bảng $n - 1$ cột bớt một ô góc, ở trên cùng hoặc ở dưới cùng. Phép đối xứng qua hàng giữa biến góc dưới thành góc trên, nên cả hai trường hợp đều có $g(n - 1)$ cách lát. Điều này cho hệ thức truy hồi thứ nhất.

Bây giờ lấy bảng bớt ô trên cùng bên trái, như ở bên phải của @fig:tile-three-by-n. Cột 0 có hai ô, ở hàng 0 và hàng 1. Hoặc một quân domino dọc phủ chúng, và còn lại một bảng đầy đủ $n - 1$ cột, hoặc hai quân domino ngang phủ chúng và cũng phủ hàng 0 và hàng 1 của cột 1. Khi đó ô $(1, 2)$ chỉ có thể chứa một quân domino ngang cùng với $(2, 2)$, và còn lại một bảng $n - 2$ cột bớt ô trên cùng bên trái. Điều này cho hệ thức truy hồi thứ hai. Các giá trị ban đầu đến từ các bảng nhỏ: bảng $3 \times 1$ bớt một ô là một quân domino dọc, và bảng $3 \times 2$ bớt một ô có 5 ô.

Hệ thức truy hồi thứ nhất cho $2 g(n - 1) = f(n) - f(n - 2)$, và thay $n$ bằng $n - 2$ cũng có $2 g(n - 3) = f(n - 2) - f(n - 4)$. Hệ thức truy hồi thứ hai cho $n - 1$ cho $2 g(n - 1) - 2 g(n - 3) = 2 f(n - 2)$. Thay vào: $f(n) - 2 f(n - 2) + f(n - 4) = 2 f(n - 2)$, chính là hệ thức truy hồi cho $T(3, n)$. Các giá trị suy ra từ $f(0) = 1$ và $f(2) = 3$.
:::

::: figure fig:tile-three-by-n {fig=d11-tile-three-by-n}
Các trường hợp của @prop:tile-three-by-n. Trái: ba cách phủ cột trái của bảng $3 \times n$ đầy đủ, để lại $f(n - 2)$, $g(n - 1)$ và $g(n - 1)$ cách lát. Phải: hai cách phủ cột trái của bảng bớt ô trên cùng bên trái, để lại $f(n - 1)$ và $g(n - 2)$ cách lát.
:::

Hệ thức truy hồi cho $T(3, 2k)$ là một [[linear-recurrence|hệ thức truy hồi tuyến tính]] theo $k$ với đa thức đặc trưng $x^2 - 4x + 1$, có các nghiệm $2 \pm \sqrt3$. Vậy $T(3, 2k)$ tăng như một hằng số nhân với $(2 + \sqrt3)^k$, và @exr:tile-three-closed tìm hằng số đó. Mỗi cặp cột thêm vào nhân số cách lát lên khoảng 3.73 lần.

## Một chương trình cho mọi bảng

Với nhiều hàng hơn, các trường hợp ở đầu bên trái tăng lên nhiều lần, và một chương trình có thể liệt kê chúng. Lấp bảng từng cột một, từ trái sang phải. Khi một cột xong, một số quân domino ngang chìa ra sang cột tiếp theo. Tập các hàng mà chúng chìa ra là hồ sơ, và đó là tất cả những gì phần lấp còn lại cần biết. Lưu một hồ sơ dưới dạng một số nguyên có bit $r$ bằng 1 khi hàng $r$ đã được phủ.

::: algorithm alg:tile-count (Đếm cách lát bằng domino theo từng cột)
1. đặt $\mathrm{ways}[0] = 1$ và $\mathrm{ways}[p] = 0$ với mọi hồ sơ $p$ khác
2. với mỗi cột trong $n$ cột, bắt đầu một bảng mới $\mathrm{next}$ gồm toàn số 0
3. với mỗi hồ sơ $p$ có $\mathrm{ways}[p] > 0$, phủ các ô trống của cột theo mọi cách có thể bằng các quân domino dọc và các nửa trái của quân domino ngang. Với mỗi cách, gọi $q$ là các hàng của các quân domino ngang, và cộng $\mathrm{ways}[p]$ vào $\mathrm{next}[q]$
4. thay $\mathrm{ways}$ bằng $\mathrm{next}$
5. trả về $\mathrm{ways}[0]$, các cách lát trong đó không có gì chìa ra quá cột cuối cùng
:::

Chương trình `examples/D11/tiling` thực hiện thuật toán này. Hàm `Fill` liệt kê các hồ sơ $q$ mà một cột có thể để lại khi hồ sơ $p$ đi vào, và vòng lặp chính là

```go file=examples/D11/tiling/tiling.go region=count
ways := make([]int64, 1<<m)
ways[0] = 1
for col := 0; col < n; col++ {
    next := make([]int64, 1<<m)
    for p, w := range ways {
        if w == 0 {
            continue
        }
        for _, q := range Fill(m, p) {
            next[q] += w // fill this column from p, leaving q
        }
    }
    ways = next
}
return ways[0]
```

Có $2^m$ hồ sơ, nên khối lượng công việc vào khoảng $n \cdot 2^m$ nhân với số cách lấp một cột. Các bài kiểm thử đối chiếu chương trình với $T(2, n) = F_{n+1}$ với $n \le 40$ và với @prop:tile-three-by-n với $n \le 30$. Chúng cũng kiểm tra $T(m, n) = T(n, m)$ và công thức dưới đây với mọi $m \le 8$ và $n \le 10$. Bảng $\mathrm{ways}$ đi từ một cột sang cột tiếp theo bằng một ánh xạ tuyến tính, và ma trận của ánh xạ này là một ma trận chuyển, mà D2 nghiên cứu.

## Công thức của Kasteleyn, Temperley và Fisher

Năm 1961, P. W. Kasteleyn [@kasteleyn1961], và độc lập với ông, H. N. V. Temperley và M. E. Fisher [@temperley1961], tìm ra một công thức dạng đóng cho mọi bảng. Cả hai nhóm đều nghiên cứu dimer, các phân tử phủ hai vị trí láng giềng của một tinh thể, đó là tên gọi của domino trong vật lý. Công thức là
$$ T(m, n) = \prod_{j=1}^{\lceil m/2 \rceil} \prod_{k=1}^{\lceil n/2 \rceil} \left( 4 \cos^2 \frac{\pi j}{m + 1} + 4 \cos^2 \frac{\pi k}{n + 1} \right). $$ {#eq:tile-kasteleyn}
Mỗi thừa số là một số thực, và tích là một số nguyên, dù không thừa số nào nhất thiết phải là số nguyên. Với bàn cờ vua, nó cho $T(8, 8) = 12{,}988{,}816$, và chương trình của mục này tìm ra cùng số đó. Các chứng minh viết $T(m, n)$ dưới dạng một định thức, một phương pháp vượt ra ngoài chương này. Với $m = 2$, công thức cho một dạng tích của các số Fibonacci, và @exr:tile-kasteleyn-two kiểm tra nó với $n$ nhỏ.

::: check chk:tile-counting
1. Tìm $T(2, 7)$ và $T(3, 8)$ từ các hệ thức truy hồi.
2. Liệt kê các hồ sơ mà một cột cao 3 có thể để lại khi hồ sơ $\{1\}$ đi vào, tức là khi hàng giữa đã được phủ.
3. Tính @eq:tile-kasteleyn với $m = n = 2$.
:::
