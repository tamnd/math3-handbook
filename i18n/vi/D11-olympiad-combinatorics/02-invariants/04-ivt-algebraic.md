---
title: "Bất biến đại số"
source: content/D11-olympiad-combinatorics/02-invariants/04-ivt-algebraic.md
source_hash: "63f0bdf1"
translator: agent
reviewed_by: ""
---

Khi trạng thái là một tập hợp các số thực và một nước đi kết hợp một vài số trong đó bằng một công thức, bất biến có thể là một đại lượng chính xác thay vì một số dư. Một tổng, một tổng bình phương hay một tích có thể sống sót qua một nước đi trông phức tạp. Cách tìm nó là nhìn vào công thức của nước đi và hỏi biểu thức nào của các số cũ bằng cùng biểu thức đó của các số mới.

## Một tích trá hình

Các số $1, \frac12, \frac13, \dots, \frac{1}{100}$ nằm trên một tấm bảng. Một nước đi xóa hai số $a$ và $b$ và viết $a + b + ab$. Sau 99 nước đi còn lại một số. Số đó có thể là gì?

Hãy thử một trường hợp nhỏ trước: các số $1$ và $\frac12$ cho $1 + \frac12 + \frac12 = 2$. Với $1, \frac12, \frac13$, ta có thể kết hợp 1 và $\frac12$ thành 2 trước, rồi 2 và $\frac13$ thành $2 + \frac13 + \frac23 = 3$. Một thứ tự khác cho $\frac12 + \frac13 + \frac16 = 1$ trước, rồi $1 + 1 + 1 = 3$. Cả hai thứ tự đều cho 3.

Công thức $a + b + ab$ gần như là một tích: cộng thêm 1 vào nó cho
$$ 1 + a + b + ab = (1 + a)(1 + b) . $$
Vậy nếu ta gắn với mỗi số $x$ trên bảng thừa số $1 + x$, một nước đi thay hai thừa số $(1 + a)(1 + b)$ bằng một thừa số $1 + (a + b + ab)$, và tích vẫn như cũ.

::: proposition prop:ivt-product-board (Tích của các số đã dịch)
Cho một nước đi trên một bảng số xóa $a$ và $b$ và viết $a + b + ab$. Khi đó tích của $1 + x$ trên các số $x$ trên bảng là một bất biến. Trên bảng $1, \frac12, \dots, \frac1n$, số cuối cùng là $n$, bất kể thứ tự các nước đi.
:::

::: proof
Khẳng định thứ nhất là đẳng thức ở trên: các thừa số khác của tích không thay đổi. Lúc đầu tích là
$$ \Bigl(1 + \frac11\Bigr)\Bigl(1 + \frac12\Bigr) \cdots \Bigl(1 + \frac1n\Bigr) = \frac21 \cdot \frac32 \cdots \frac{n+1}{n} = n + 1 . $$
Lúc cuối bảng chứa một số $x$, và tích là $1 + x$. Vậy $1 + x = n + 1$, và $x = n$.
:::

::: lean prop:ivt-product-board
:::

Ở đây bất biến làm được nhiều hơn là cấm các đích: lúc cuối trạng thái là một số, và bất biến cố định số đó. Khi các trạng thái cuối có ít tự do như vậy, một bất biến cho ngay đáp số.

## Một tổng bình phương

Ba số $3, 4, 12$ nằm trên một tấm bảng. Một nước đi chọn hai trong số đó, $a$ và $b$, và thay chúng bằng
$$ \tfrac35 a - \tfrac45 b \qquad \text{và} \qquad \tfrac45 a + \tfrac35 b . $$
Bảng có bao giờ hiện ra $4, 6, 12$ không?

Nước đi là một phép quay điểm $(a, b)$ trong mặt phẳng quanh gốc tọa độ. Một phép quay giữ nguyên khoảng cách tới gốc tọa độ, nên nó giữ nguyên $a^2 + b^2$. Bằng ký hiệu,
$$ \bigl(\tfrac35 a - \tfrac45 b\bigr)^2 + \bigl(\tfrac45 a + \tfrac35 b\bigr)^2 = \tfrac{9 + 16}{25} a^2 + \tfrac{16 + 9}{25} b^2 = a^2 + b^2 , $$
vì các số hạng chứa $ab$ triệt tiêu nhau. Tổng bình phương của cả ba số là một bất biến. Nó bằng $9 + 16 + 144 = 169$ lúc đầu và $16 + 36 + 144 = 196$ ở đích, nên không thể đạt tới đích.

## Biểu thức đối xứng

Trong cả hai ví dụ, bảng chứa một tập hợp các số, và thứ tự của chúng không quan trọng. Vậy một bất biến phải là một biểu thức đối xứng của các số: một tổng $\sum g(x)$ hay một tích $\prod g(x)$ của cùng một hàm $g$ của mỗi số, hoặc một tổ hợp của những biểu thức như vậy. Điều này thu hẹp việc tìm kiếm. Với nước đi $a, b \mapsto c$, hãy tìm một hàm $g$ với
$$ g(a) + g(b) = g(c) \qquad \text{hoặc} \qquad g(a) \, g(b) = g(c) . $$

Với $c = a + b + ab$, dạng tích dùng được với $g(x) = 1 + x$. Với $c = \frac{ab}{a + b}$, dạng tổng dùng được với $g(x) = \frac1x$, vì $\frac{a + b}{ab} = \frac1a + \frac1b$. Với $c = \lvert a - b \rvert$ của Mục 1, không có $g$ chính xác nào, nhưng $g(x) = x$ dùng được theo môđun 2. Khi nước đi đưa hai số tới hai số, như phép quay, ta đòi hỏi $g(a) + g(b) = g(a') + g(b')$ thay vào đó.

::: check chk:ivt-algebraic
1. Trên bảng $1, 2, 3, 4$, một nước đi xóa $a$ và $b$ và viết $a + b + ab$. Số cuối cùng là gì?
2. Trên bảng $\frac12, \frac13, \frac16$, một nước đi xóa $a$ và $b$ và viết $\frac{ab}{a + b}$. Số cuối cùng là gì?
3. Chỉ ra bằng một ví dụ rằng tích của ba số không phải là một bất biến của nước đi quay.
:::
