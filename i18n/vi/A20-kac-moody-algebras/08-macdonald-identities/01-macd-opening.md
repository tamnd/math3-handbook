---
title: "Các dấu triệt tiêu nhau"
source: content/A20-kac-moody-algebras/08-macdonald-identities/01-macd-opening.md
source_hash: "07dc266b"
translator: agent
reviewed_by: ""
---

Hãy khai triển $(1 - q)(1 - q^2)(1 - q^3)\cdots$ bằng tay. Hầu hết các hệ số bằng $0$, và các hệ số còn lại bằng $\pm 1$. Lập phương của tích này cho thấy một quy luật thứ hai.

## Tích Euler

Ta làm việc trong vành $\mathbb{Z}[\![q]\!]$ các chuỗi lũy thừa hình thức. Đặt
$$ \varphi(q) = \prod_{n \ge 1} (1 - q^n) . $$ {#eq:macd-phi}
Tích này được xác định. Với $n > N$, nhân tử $1 - q^n$ bằng $1$ modulo $q^{N+1}$. Vậy đến $q^N$, tích vô hạn trùng với tích hữu hạn của các nhân tử có $n \le N$, và ta lấy các hệ số của tích hữu hạn đó làm các hệ số của $\varphi$. Ta dùng quy tắc này cho mọi tích vô hạn trong chương này: mỗi hệ số phải đến từ hữu hạn nhân tử.

Để khai triển $\prod_{n \le k}(1 - q^n)$, từ mỗi nhân tử ta chọn hoặc $1$ hoặc $-q^n$. Một cách chọn có tích $\pm q^k$ là một tập các số phân biệt $n_1 > n_2 > \dots > n_s$ có tổng bằng $k$, và dấu của nó là $(-1)^s$. Vậy hệ số của $q^k$ trong $\varphi$ là
$$ E(k) - O(k) , $$
trong đó $E(k)$ và $O(k)$ đếm các phân hoạch của $k$ thành một số chẵn phần phân biệt và thành một số lẻ phần phân biệt. Bảng liệt kê các phân hoạch này với $k \le 7$.

| $k$ | Một phần | Hai phần | Ba phần | Hệ số |
| --- | --- | --- | --- | --- |
| $1$ | $1$ | | | $-1$ |
| $2$ | $2$ | | | $-1$ |
| $3$ | $3$ | $2 + 1$ | | $0$ |
| $4$ | $4$ | $3 + 1$ | | $0$ |
| $5$ | $5$ | $4 + 1$, $3 + 2$ | | $1$ |
| $6$ | $6$ | $5 + 1$, $4 + 2$ | $3 + 2 + 1$ | $0$ |
| $7$ | $7$ | $6 + 1$, $5 + 2$, $4 + 3$ | $4 + 2 + 1$ | $1$ |

Nếu tiếp tục theo cùng cách đó, ta được
$$ \varphi(q) = 1 - q - q^2 + q^5 + q^7 - q^{12} - q^{15} + q^{22} + q^{26} - q^{35} - q^{40} + \cdots , $$ {#eq:macd-euler-expansion}
trong đó mọi lũy thừa của $q$ dưới $q^{40}$ không được viết ra đều có hệ số $0$. Các số mũ đi theo từng cặp $1, 2$, rồi $5, 7$, rồi $12, 15$, rồi $22, 26$, và dấu của các cặp đổi luân phiên. Hiệu của hai số trong mỗi cặp lần lượt là $1, 2, 3, 4$. Các phân hoạch thành các phần phân biệt thì nhiều: có $10$ phân hoạch như vậy với $k = 10$, và $E(10) = O(10) = 5$. Vậy việc $E(k)$ và $O(k)$ gần cân bằng cần một lý do.

## Lập phương

Bây giờ lấy $\varphi(q)^3$. Hệ số của $q^k$ trong nó là tổng của các $c_a c_b c_d$ trên các bộ ba có thứ tự với $a + b + d = k$, trong đó $c_0, c_1, c_2, \dots = 1, -1, -1, 0, 0, 1, \dots$ là các hệ số của $\varphi$. Với $k = 2$, các bộ ba là $3$ cách sắp thứ tự của $(2, 0, 0)$, với giá trị $c_2 = -1$, và $3$ cách sắp thứ tự của $(1, 1, 0)$, với giá trị $c_1^2 = 1$. Vậy hệ số là $-3 + 3 = 0$. Với $k = 3$, $6$ cách sắp thứ tự của $(2, 1, 0)$ cho $6c_2c_1 = 6$, bộ ba $(1, 1, 1)$ cho $c_1^3 = -1$, và $(3, 0, 0)$ cho $0$, vì $c_3 = 0$. Vậy hệ số là $5$. Theo cùng cách đó,
$$ \varphi(q)^3 = 1 - 3q + 5q^3 - 7q^6 + 9q^{10} - 11q^{15} + 13q^{21} - 15q^{28} + \cdots , $$ {#eq:macd-cube-expansion}
trong đó mọi lũy thừa dưới $q^{36}$ không được viết ra đều có hệ số $0$. Các số mũ $0, 1, 3, 6, 10, \dots$ là các số tam giác $j(j + 1)/2$, và các hệ số là các số lẻ với dấu đổi luân phiên. @fig:macd-opening vẽ cả hai chuỗi đến $q^{30}$.

Các số này từ đâu mà ra? Cả hai quy luật đến từ một đồng nhất thức hai biến, đồng nhất thức mẫu thức của $\widehat{\mathfrak{sl}}_2$ (@eq:wkch-opening). Các số mũ của tổng trong đồng nhất thức đó nằm trên một parabol (@fig:wkch-opening). Các số mũ của Euler là các giá trị của $a + 2b$ tại các điểm $(a, b)$ của parabol này, và các số tam giác là các giá trị của $a$.

Chương trình `examples/A20/macdonald` tính cả hai vế của mỗi đồng nhất thức của chương này dưới dạng các chuỗi cắt cụt với hệ số nguyên chính xác. Hàm `Euler` của chương trình nhân lần lượt từng nhân tử của @eq:macd-phi.

```go file=examples/A20/macdonald/macdonald.go region=euler
// Euler returns φ(q) = Π_{n>=1} (1 - q^n) up to q^N.
func Euler(n int) Series {
    s := One(n)
    for k := 1; k <= n; k++ {
        s.MulBinom(-1, k)
    }
    return s
}

// Pentagonal returns Σ_{j in Z} (-1)^j q^{j(3j-1)/2} up to q^N.
func Pentagonal(n int) Series {
    s := make(Series, n+1)
    for j := -n; j <= n; j++ {
        if e := j * (3*j - 1) / 2; e <= n {
            s[e] = add(s[e], sign(j))
        }
    }
    return s
}

```

::: check chk:macd-opening

1. Liệt kê các phân hoạch của $8$ thành các phần phân biệt, và tìm hệ số của $q^8$ trong $\varphi(q)$.
2. Tìm hệ số của $q^4$ trong $\varphi(q)^3$ từ các hệ số $c_0, \dots, c_4$ của $\varphi$.
:::
