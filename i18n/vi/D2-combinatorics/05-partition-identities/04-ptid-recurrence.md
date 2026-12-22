---
title: Hệ thức truy hồi của Euler cho p(n)
source: content/D2-combinatorics/05-partition-identities/04-ptid-recurrence.md
source_hash: "666d6f05"
translator: agent
reviewed_by: ""
---

Định lý số ngũ giác cho nghịch đảo của hàm sinh của $p(n)$ dưới dạng một chuỗi thưa. Nhân hai chuỗi với nhau, và bạn được một hệ thức truy hồi cho $p(n)$ với khoảng $\sqrt{n}$ số hạng. Mục này chứng minh nó, biến nó thành một thuật toán, và dùng cùng định lý đó cho một hệ thức truy hồi thứ hai, cho tổng các ước của $n$.

## Hệ thức truy hồi

::: theorem thm:ptid-euler-recurrence (Hệ thức truy hồi của Euler)
Đặt $p(m) = 0$ với $m < 0$. Với mỗi $n \ge 1$,
$$ p(n) = \sum_{k \ge 1} (-1)^{k+1} \Bigl( p\bigl(n - \tfrac{k(3k-1)}{2}\bigr) + p\bigl(n - \tfrac{k(3k+1)}{2}\bigr) \Bigr) , $$ {#eq:ptid-euler-recurrence}
tức là $p(n) = p(n - 1) + p(n - 2) - p(n - 5) - p(n - 7) + p(n - 12) + p(n - 15) - \dots$.
:::

::: proof
Theo @eq:ptid-euler-product, $(q; q)_\infty \cdot \sum_{m \ge 0} p(m) q^m = 1$. Viết thừa số thứ nhất bằng @eq:ptid-pentagonal, và so sánh các hệ số của $q^n$ với $n \ge 1$:
$$ \sum_{k = -\infty}^{\infty} (-1)^k \, p\bigl(n - k(3k - 1)/2\bigr) = 0 . $$
Số hạng $k = 0$ là $p(n)$. Chuyển các số hạng khác sang vế phải, và nhóm $k$ với $-k$.
:::

::: lean thm:ptid-euler-recurrence
:::

Tổng dừng khi các số ngũ giác vượt quá $n$. Với $n = 30$, các số ngũ giác mở rộng đến 30 là $1, 2, 5, 7, 12, 15, 22, 26$, và
$$ p(30) = p(29) + p(28) - p(25) - p(23) + p(18) + p(15) - p(8) - p(4) . $$
Với các giá trị $4565, 3718, 1958, 1255, 385, 176, 22, 5$, tổng này bằng $5604$. @fig:ptid-recurrence đánh dấu tám số hạng này trên đồ thị của $p(n)$.

::: figure fig:ptid-recurrence {fig=d2-ptid-recurrence width=0.95}
Các số phân hoạch $p(n)$ với $n \le 60$, trên thang lôgarit. Tám số hạng của @eq:ptid-euler-recurrence cho $p(30) = 5604$ được tô màu: tô đầy với các số hạng mang dấu $+$ và rỗng với các số hạng mang dấu $-$. Các số hạng lớn nhất đến từ các số ngũ giác nhỏ nhất.
:::

Các số hạng có $p$ lớn đến trước, và tổng của hai số hạng đầu đã vượt quá $p(n)$. Các dấu đi theo cặp, $+ + - - + + \dots$, làm các tổng riêng dao động lên trên và xuống dưới $p(n)$, với biên độ nhỏ dần mỗi lần. Điều này không chứng minh gì, nhưng nó cho thấy các số hạng triệt tiêu nhau thế nào.

## Một thuật toán

Hệ thức truy hồi tính $p(0), p(1), \dots, p(n)$ theo thứ tự. Giá trị $p(m)$ cần các số ngũ giác mở rộng đến $m$. Có khoảng $2\sqrt{2m/3}$ số như vậy, vì $k(3k - 1)/2 \le m$ nghĩa là $k \lesssim \sqrt{2m/3}$.

::: algorithm alg:ptid-euler-recurrence (Các số phân hoạch bằng hệ thức truy hồi của Euler)
1. đầu vào: $n \ge 0$
2. $p_0 \leftarrow 1$
3. với $m = 1, 2, \dots, n$:
4. | $s \leftarrow 0$
5. | với $k = 1, 2, \dots$ chừng nào $k(3k - 1)/2 \le m$:
6. | | với $g$ trong $k(3k - 1)/2$, $k(3k + 1)/2$ thỏa $g \le m$:
7. | | | nếu $k$ lẻ: $s \leftarrow s + p_{m-g}$, ngược lại $s \leftarrow s - p_{m-g}$
8. | $p_m \leftarrow s$
9. trả về $p_0, \dots, p_n$
:::

Thuật toán thực hiện khoảng $\frac{4}{3}\sqrt{2/3} \, n^{3/2}$ phép cộng và phép trừ. Phương pháp của @alg:partition-numbers nhân với $n$ thừa số $1/(1 - q^j)$ và thực hiện khoảng $n^2/2$ phép cộng, nên hệ thức truy hồi nhanh hơn một thừa số cỡ $\sqrt{n}$. Cả hai đều làm việc với số nguyên lớn, vì $p(n)$ có khoảng $1.1 \sqrt{n}$ chữ số thập phân. Hàm `Numbers` của `examples/D2/partitions` theo đúng thuật toán với kiểu `big.Int`:

```go file=examples/D2/partitions/partitions.go region=recurrence
p[0] = big.NewInt(1)
for m := 1; m <= n; m++ {
    s := new(big.Int)
    for k := 1; Pentagonal(k) <= m; k++ {
        for _, g := range []int{Pentagonal(k), Pentagonal(-k)} {
            if g > m {
                continue
            }
            if k%2 == 1 {
                s.Add(s, p[m-g])
            } else {
                s.Sub(s, p[m-g])
            }
        }
    }
    p[m] = s
}
```

Các phép kiểm thử so sánh `Numbers` với tích các chuỗi $1/(1 - q^j)$ với $n \le 1000$, và với số phân hoạch được liệt kê từng cái một với $n \le 30$. Chúng cũng kiểm tra các giá trị
$$ \begin{gathered} p(100) = 190569292 , \quad p(200) = 3972999029388 , \\ p(1000) = 24061467864032622473692149727991 . \end{gathered} $$
D1 tính $p(n)$ trong `examples/D1/partitions` bằng tích. Chương trình đó và chương trình này cho kết quả giống nhau, và định lý của mục trước giải thích vì sao.

## Bảng của MacMahon

Năm 1918, G. H. Hardy và S. Ramanujan tìm ra một công thức cho $p(n)$ dưới dạng tổng các số hạng tăng như $\exp(\pi\sqrt{2n/3})$ [@hardyramanujan1918]. Để thử nó, họ cần các giá trị chính xác. P. A. MacMahon tính tay $p(n)$ với mọi $n \le 200$ bằng hệ thức truy hồi của Euler, và bài báo in bảng của ông. Giá trị $p(200) = 3972999029388$ ra từ công thức với sai số khoảng 0.004, nên tám số hạng đầu tiên của công thức và hệ thức truy hồi cho cùng một số nguyên. Một chiếc máy kiểm tra cùng bảng đó trong vài mili giây bằng @alg:ptid-euler-recurrence. Chương 11 quay lại tốc độ tăng của $p(n)$ và công thức của Hardy và Ramanujan.

## Tổng các ước

Cho $\sigma(n)$ là tổng các ước dương của $n$, nên $\sigma(6) = 1 + 2 + 3 + 6 = 12$. Hàm này đến từ phép nhân còn $p(n)$ đến từ phép cộng, nhưng Euler phát hiện rằng $\sigma(n)$ thỏa mãn hệ thức truy hồi của $p(n)$ với một thay đổi.

::: theorem thm:ptid-sigma-recurrence (Hệ thức truy hồi của Euler cho tổng các ước) {lean="none: needs the logarithmic derivative of the Euler product"}
Đặt $\sigma(m) = 0$ với $m < 0$. Với mỗi $n \ge 1$,
$$ \sigma(n) = \sum_{k \ge 1} (-1)^{k+1} \Bigl( \sigma\bigl(n - \tfrac{k(3k-1)}{2}\bigr) + \sigma\bigl(n - \tfrac{k(3k+1)}{2}\bigr) \Bigr) , $$ {#eq:ptid-sigma-recurrence}
trong đó một số hạng $\sigma(0)$ được đọc là $n$.
:::

::: proof
Cố định $N \ge n$ và đặt $P(q) = (q; q)_N$, một đa thức. Theo quy tắc đạo hàm của tích,
$$ q P'(q) = P(q) \sum_{j=1}^{N} \frac{-j q^j}{1 - q^j} = -P(q) \sum_{j=1}^{N} \sum_{i \ge 1} j q^{ij} . $$
Hệ số của $q^m$ trong tổng kép là tổng các ước $j \le N$ của $m$, tức là $\sigma(m)$ với $m \le N$. Viết $P(q) = \sum_i e_i q^i$. Các thừa số với $j > N$ không ảnh hưởng đến các hệ số đến $q^N$, nên theo @eq:ptid-pentagonal, $e_i = (-1)^k$ khi $i = k(3k - 1)/2 \le N$, và $e_i = 0$ với các $i \le N$ khác. Hệ số của $q^n$ cho
$$ n e_n = -\sum_{i=0}^{n-1} e_i \, \sigma(n - i) , \qquad \text{nên} \qquad \sigma(n) = -\sum_{i=1}^{n-1} e_i \, \sigma(n - i) - n e_n , $$
vì $e_0 = 1$. Số hạng $-n e_n$ chỉ khác không khi $n = k(3k \mp 1)/2$, và khi đó nó bằng $(-1)^{k+1} n$. Đây là số hạng $\sigma(0)$ được đọc là $n$, với dấu của nó trong @eq:ptid-sigma-recurrence.
:::

Với $n = 12$, hệ thức truy hồi cho
$$ \sigma(12) = \sigma(11) + \sigma(10) - \sigma(7) - \sigma(5) + 12 = 12 + 18 - 8 - 6 + 12 = 28 , $$
và quả thật $1 + 2 + 3 + 4 + 6 + 12 = 28$. Euler gọi kết quả này là một quy luật phi thường nhất của các con số. Chứng minh cho thấy vì sao nó đúng: $\sigma(n)$ đi vào qua đạo hàm lôgarit của $(q; q)_\infty$, và định lý số ngũ giác làm cho tích đó thưa. T1 nghiên cứu $\sigma(n)$ bằng các công cụ của lý thuyết số.

::: check chk:ptid-recurrence
1. Tính $p(13)$ từ các giá trị $p(0), \dots, p(12)$ của D1 Chương 7.
2. @eq:ptid-euler-recurrence có bao nhiêu số hạng với $n = 100$?
3. Tính $\sigma(13)$ bằng @eq:ptid-sigma-recurrence.
:::
