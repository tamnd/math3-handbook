---
title: "Một con đường nhanh tới e"
source: content/S18-exponentials-and-logarithms/06-number-e/05-enum-series.md
source_hash: "441f387b"
translator: agent
reviewed_by: ""
---

Hai dãy $a_n$ và $b_n$ bắt được $e$, nhưng chậm: $a_{1000}$ chỉ cho hai chữ số thập phân đúng. Trong mục này ta khai triển $a_n$ và tìm một tổng cho $e$ tới nhiều chữ số thập phân mà không tốn nhiều công.

## Khai triển các dấu ngoặc

Với số tự nhiên $k \ge 1$, tích $1 \cdot 2 \cdot 3 \cdots k$ được viết là $k!$ và đọc là “$k$ giai thừa”. Vậy $1! = 1$, $2! = 2$, $3! = 6$, $4! = 24$ và $5! = 120$. Ta cũng đặt $0! = 1$. Số $k!$ đếm số cách xếp $k$ vật thành một hàng: $k$ lựa chọn cho chỗ thứ nhất, rồi $k - 1$ cho chỗ thứ hai, và cứ thế.

Bây giờ lấy $n = 3$ và viết $a_3 = \left(1 + \frac13\right)\left(1 + \frac13\right)\left(1 + \frac13\right)$. Để nhân ra, chọn 1 hoặc $\frac13$ từ mỗi dấu ngoặc, rồi cộng các tích của tất cả $2^3 = 8$ cách chọn (@fig:enum-tree). Một cách chọn không lấy $\frac13$ nào, ba cách lấy một, ba cách lấy hai, và một cách lấy ba. Vậy
$$ a_3 = 1 + 3 \cdot \frac13 + 3 \cdot \frac19 + 1 \cdot \frac{1}{27} = \frac{64}{27}. $$

::: figure fig:enum-tree {fig=s18-enum-tree width=0.9}
Tám cách chọn 1 hoặc $\frac13$ từ mỗi dấu ngoặc trong ba dấu ngoặc của $\left(1 + \frac13\right)^3$. Cột bên phải xếp chúng theo số thừa số $\frac13$: 1 cách không có thừa số nào, 3 cách có một, 3 cách có hai và 1 cách có ba. Tổng là $\frac{64}{27} \approx 2.370$.
:::

::: proposition prop:enum-expand (Khai triển các dấu ngoặc của $a_n$)
Với mọi số tự nhiên $n \ge 1$,
$$ a_n = 1 + 1 + \frac{1}{2!}\left(1 - \frac1n\right) + \frac{1}{3!}\left(1 - \frac1n\right)\left(1 - \frac2n\right) + \dots + \frac{1}{n!}\left(1 - \frac1n\right)\cdots\left(1 - \frac{n-1}{n}\right). $$
:::

::: proof
Nhân ra $n$ dấu ngoặc của $\left(1 + \frac1n\right)^n$. Mỗi số hạng của kết quả chọn 1 hoặc $\frac1n$ từ mỗi dấu ngoặc. Một số hạng lấy $\frac1n$ từ đúng $k$ dấu ngoặc là $\frac{1}{n^k}$. Để đếm các số hạng này, trước hết đếm các danh sách có thứ tự gồm $k$ dấu ngoặc khác nhau: $n$ lựa chọn cho dấu ngoặc thứ nhất, $n - 1$ cho dấu ngoặc thứ hai, cho tới $n - k + 1$ cho dấu ngoặc cuối cùng. Mỗi tập $k$ dấu ngoặc xuất hiện theo $k!$ thứ tự trong các danh sách này. Vậy có $\frac{n(n-1)\cdots(n-k+1)}{k!}$ số hạng, và gộp lại chúng cho
$$ \frac{n(n-1)\cdots(n-k+1)}{k! \, n^k} = \frac{1}{k!} \cdot \frac{n}{n} \cdot \frac{n-1}{n} \cdots \frac{n-k+1}{n} = \frac{1}{k!}\left(1 - \frac1n\right)\cdots\left(1 - \frac{k-1}{n}\right). $$
Với $k = 0$ và $k = 1$ biểu thức này bằng 1. Cộng lại theo $k = 0, 1, \dots, n$.
:::

## Chuỗi

Mỗi dấu ngoặc $\left(1 - \frac{i}{n}\right)$ nhỏ hơn 1, nên mỗi số hạng của @prop:enum-expand nhỏ hơn $\frac{1}{k!}$. Khi $n$ lớn dần, mỗi dấu ngoặc đến gần 1, và số hạng đến gần $\frac{1}{k!}$. Điều này gợi ý rằng $e$ là tổng của tất cả các số $\frac{1}{k!}$:
$$ e = 1 + 1 + \frac{1}{2!} + \frac{1}{3!} + \frac{1}{4!} + \dots $$
Đặt $s_j = 1 + 1 + \frac{1}{2!} + \dots + \frac{1}{j!}$ là tổng các số hạng đầu. Định lý cho biết $s_j$ gần $e$ đến đâu.

::: theorem thm:enum-series (Chuỗi của e)
Với mọi số tự nhiên $j \ge 1$,
$$ s_j < e \le s_j + \frac{1}{j! \cdot j}. $$
:::

::: proof
Cận trên. Với $n > j$, @prop:enum-expand cho $a_n < s_n = s_j + \frac{1}{(j+1)!} + \dots + \frac{1}{n!}$. Mỗi số hạng của phần đuôi này nhiều nhất bằng $q = \frac{1}{j+1}$ lần số hạng đứng trước nó, nên phần đuôi nhỏ hơn
$$ \frac{1}{(j+1)!}\left(1 + q + \dots + q^{n-j-1}\right) < \frac{1}{(j+1)!} \cdot \frac{1}{1 - q} = \frac{1}{(j+1)!} \cdot \frac{j+1}{j} = \frac{1}{j! \cdot j}. $$
Ở đây ta đã dùng $1 + q + \dots + q^m = \frac{1 - q^{m+1}}{1 - q} < \frac{1}{1 - q}$, như trong Chương 1. Đặt $c = s_j + \frac{1}{j! \, j}$. Khi đó $a_n < c$ với mọi $n$, vì dãy tăng. Giả sử $e > c$. Khi đó $e - a_n > e - c$ với mọi $n$. Nhưng $e - a_n < b_n - a_n < \frac3n$, và $\frac3n < e - c$ với $n$ lớn. Điều này không thể xảy ra, nên $e \le c$.

Cận dưới. Cố định $k \le j < n$. Với các số $x$ và $y$ nằm giữa 0 và 1, $(1 - x)(1 - y) = 1 - x - y + xy \ge 1 - x - y$. Dùng điều này nhiều lần, ta được
$$ \left(1 - \frac1n\right)\cdots\left(1 - \frac{k-1}{n}\right) \ge 1 - \frac{1 + 2 + \dots + (k - 1)}{n} \ge 1 - \frac{j^2}{n}. $$
Vậy các số hạng của @prop:enum-expand với $k \le j$ không nhỏ hơn $\left(1 - \frac{j^2}{n}\right)\frac{1}{k!}$, và $e > a_n \ge \left(1 - \frac{j^2}{n}\right) s_j > s_j - \frac{3j^2}{n}$, vì $s_j < 3$. Điều tương tự đúng khi thay $j$ bằng $j + 1$. Nếu $e$ nhỏ hơn $s_{j+1}$, một $n$ lớn sẽ cho $\frac{3(j+1)^2}{n} < s_{j+1} - e$, điều không thể xảy ra. Vậy $e \ge s_{j+1} > s_j$.
:::

Cận $\frac{1}{j! \, j}$ giảm rất nhanh. Với $j = 10$ nó nhỏ hơn $0.000\,000\,03$, nên mười một số hạng từ $\frac{1}{0!}$ tới $\frac{1}{10!}$ cho $e$ tới bảy chữ số thập phân. Hãy so sánh với dãy $a_n$, cần $n$ cỡ vài triệu để có sáu chữ số thập phân (@fig:enum-race).

| $j$ | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|
| $s_j$ | 2,5 | 2,708 33 | 2,718 06 | 2,718 279 | 2,718 281 80 |
| $\frac{1}{j! \, j}$ | 0,25 | 0,0104 | 0,000 23 | 0,000 003 1 | 0,000 000 028 |

::: figure fig:enum-race {fig=s18-enum-race width=0.85}
Hai con đường tới $e$. Các tổng $s_j$ với $j = 1, \dots, 8$ (hình vuông) chạm tới đường nét đứt $y = e$ sau vài bước. Các số tiền $a_n$ với $n = 1, \dots, 8$ (chấm tròn) vẫn còn ở xa phía dưới nó.
:::

::: example ex:enum-three-decimals (e tới ba chữ số thập phân)
Bao nhiêu số hạng của chuỗi cho $e$ tới ba chữ số thập phân?

Ta cần cận $\frac{1}{j! \, j}$ nhỏ hơn $0.0005$. Với $j = 6$ nó bằng $\frac{1}{4320} \approx 0.000\,23$. Vậy $2.718\,05 < e < 2.718\,29$, và $e = 2.718$ tới ba chữ số thập phân. Bảy số hạng, từ $\frac{1}{0!}$ tới $\frac{1}{6!}$, là đủ.
:::

::: check chk:enum-series
1. Tính $5!$, $6!$ và $\frac{8!}{6!}$.
2. Viết ra @prop:enum-expand với $n = 4$, và kiểm tra rằng nó cho $\left(\frac54\right)^4 = \frac{625}{256}$.
3. Tính $s_5$ dưới dạng phân số, và dùng @thm:enum-series để cho một khoảng chứa $e$.
4. Vì sao mỗi số hạng của @prop:enum-expand nhỏ hơn số hạng tương ứng $\frac{1}{k!}$ của chuỗi?
:::
