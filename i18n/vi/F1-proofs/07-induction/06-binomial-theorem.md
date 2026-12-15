---
title: Định lý nhị thức
source: content/F1-proofs/07-induction/06-binomial-theorem.md
source_hash: "a4499e5b"
translator: agent
reviewed_by: ""
---

Hãy khai triển các lũy thừa của $a + b$ và nhìn các số đứng trước các số hạng:
$$ \begin{aligned} (a + b)^1 &= a + b, \\ (a + b)^2 &= a^2 + 2ab + b^2, \\ (a + b)^3 &= a^3 + 3a^2 b + 3ab^2 + b^3, \\ (a + b)^4 &= a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4 . \end{aligned} $$
Các số là $1, 1$, rồi $1, 2, 1$, rồi $1, 3, 3, 1$, rồi $1, 4, 6, 4, 1$. Mỗi số ở bên trong bằng tổng của hai số đứng trên nó: $3 = 1 + 2$, và $6 = 3 + 3$. Để thấy vì sao, hãy nhân $(a + b)^3$ với $a + b$. Số hạng $a^2 b^2$ của kết quả đến từ $a \cdot 3ab^2$ và từ $b \cdot 3a^2 b$, nên số đứng trước nó là $3 + 3$. Mục này biến quy luật đó thành một định nghĩa đệ quy, và chứng minh công thức của $(a + b)^n$ bằng quy nạp.

## Quy tắc Pascal

::: definition def:binomial-coefficient
Các **hệ số nhị thức** $\binom{n}{k}$, với $n, k \in \mathbb{N}$, được định nghĩa bằng đệ quy theo $n$:
$$ \binom{n}{0} = 1, \qquad \binom{0}{k + 1} = 0, \qquad \binom{n + 1}{k + 1} = \binom{n}{k} + \binom{n}{k + 1} . $$
Ta đọc $\binom{n}{k}$ là “tổ hợp chập $k$ của $n$”. Đẳng thức thứ ba là quy tắc Pascal.
:::

Các giá trị ứng với một $n$ đến từ các giá trị ứng với $n - 1$, nên định nghĩa là một phép đệ quy theo $n$, với cả một hàng giá trị ở mỗi bước. Viết thành các hàng, các hệ số nhị thức tạo thành **tam giác Pascal**, @fig:pascal-triangle: hàng $n$ liệt kê $\binom{n}{0}, \binom{n}{1}, \dots, \binom{n}{n}$, và mỗi phần tử ở bên trong bằng tổng của hai phần tử đứng trên nó.

::: figure fig:pascal-triangle {fig=f1-pascal-triangle width=0.64}
Tam giác Pascal, từ hàng 0 đến hàng 7. Mỗi phần tử bằng tổng của hai phần tử đứng trên nó; các phần tử được đánh dấu cho thấy $\binom{4}{1} + \binom{4}{2} = 4 + 6 = 10 = \binom{5}{2}$.
:::

Tam giác dừng ở mép vì các giá trị bên ngoài mép đều bằng 0. Điều này cần chứng minh, vì định nghĩa cho giá trị với mọi $k$.

::: lemma lem:ind-choose-edge (Các mép của tam giác)
Với mỗi $n \in \mathbb{N}$: $\binom{n}{k} = 0$ với mỗi $k > n$, và $\binom{n}{n} = 1$.
:::

::: proof
Quy nạp theo $n$. Với $n = 0$: $\binom{0}{0} = 1$, và $\binom{0}{k} = 0$ với $k \geq 1$, theo định nghĩa. Giả sử các khẳng định đúng với $n$. Nếu $k > n + 1$, viết $k = j + 1$ với $j > n$. Khi đó $\binom{n+1}{j+1} = \binom{n}{j} + \binom{n}{j+1} = 0 + 0 = 0$, vì $j > n$ và $j + 1 > n$. Và $\binom{n+1}{n+1} = \binom{n}{n} + \binom{n}{n+1} = 1 + 0 = 1$.
:::

::: lean lem:ind-choose-edge
:::

## Hai bộ mặt khác của cùng những con số

Các hệ số nhị thức xuất hiện theo hai cách khác: dưới dạng một công thức với giai thừa, và dưới dạng số các tập con.

::: proposition prop:ind-choose-factorial (Công thức giai thừa)
Với $0 \leq k \leq n$,
$$ \binom{n}{k} = \frac{n!}{k! \, (n - k)!} . $$
:::

Chẳng hạn, $\binom{5}{2} = 120 / (2 \cdot 6) = 10$, như trong tam giác.

::: proof
Quy nạp theo $n$, với mệnh đề “công thức đúng với mỗi $k$ mà $0 \leq k \leq n$”. Với $n = 0$, trường hợp duy nhất là $k = 0$, và cả hai vế đều bằng 1.

Giả sử mệnh đề đúng với $n$, và cho $0 \leq k \leq n + 1$. Với $k = 0$, cả hai vế đều bằng 1. Với $k = n + 1$, cả hai vế đều bằng 1, theo @lem:ind-choose-edge. Với $1 \leq k \leq n$, cả $k - 1$ và $k$ đều nằm giữa 0 và $n$, nên quy tắc Pascal và giả thiết quy nạp cho
$$ \binom{n+1}{k} = \frac{n!}{(k-1)! \, (n-k+1)!} + \frac{n!}{k! \, (n-k)!} = \frac{n! \, k + n! \, (n + 1 - k)}{k! \, (n + 1 - k)!} = \frac{(n + 1)!}{k! \, (n + 1 - k)!} . $$
Bước ở giữa quy đồng hai phân số về mẫu số $k! \, (n + 1 - k)!$, dùng $k! = k \cdot (k - 1)!$ và $(n + 1 - k)! = (n + 1 - k) \cdot (n - k)!$.
:::

Công thức này tiện để tính một hệ số, và nó cho thấy ngay tính đối xứng $\binom{n}{k} = \binom{n}{n - k}$. Phép đệ quy tiện để tính cả một hàng, và cho các chứng minh bằng quy nạp.

::: proposition prop:ind-choose-subsets (Đếm tập con)
Với $n, k \in \mathbb{N}$, tập $\{1, 2, \dots, n\}$ có $\binom{n}{k}$ tập con gồm $k$ phần tử.
:::

Chẳng hạn, các tập con gồm 2 phần tử của $\{1, 2, 3, 4\}$ là $\{1, 2\}$, $\{1, 3\}$, $\{1, 4\}$, $\{2, 3\}$, $\{2, 4\}$ và $\{3, 4\}$, và $\binom{4}{2} = 6$. Đây là lý do của cách đọc “tổ hợp chập $k$ của $n$”: $\binom{n}{k}$ đếm số cách chọn $k$ vật từ $n$ vật.

::: proof
Gọi $s(n, k)$ là số tập con gồm $k$ phần tử của $\{1, \dots, n\}$. Ta chỉ ra rằng $s$ thỏa mãn ba đẳng thức của @def:binomial-coefficient. Khi đó $s(n, k) = \binom{n}{k}$, bằng quy nạp theo $n$, như trong @prop:recursion-unique.

Mỗi tập có một tập con gồm 0 phần tử, đó là tập rỗng, nên $s(n, 0) = 1$. Tập rỗng không có tập con nào gồm $k + 1$ phần tử, nên $s(0, k + 1) = 0$. Với đẳng thức thứ ba, chia các tập con gồm $k + 1$ phần tử của $\{1, \dots, n + 1\}$ thành hai loại. Các tập con không chứa $n + 1$ là các tập con gồm $k + 1$ phần tử của $\{1, \dots, n\}$, và có $s(n, k + 1)$ tập như vậy. Các tập con chứa $n + 1$ có dạng $A \cup \{n + 1\}$, trong đó $A$ là một tập con gồm $k$ phần tử của $\{1, \dots, n\}$, và có $s(n, k)$ tập như vậy. Vậy $s(n + 1, k + 1) = s(n, k) + s(n, k + 1)$.
:::

Chứng minh này dùng số phần tử của một tập hữu hạn như bạn biết qua việc đếm. Chương 10 trình bày chính xác “số phần tử”, và tập D1 Toán rời rạc xây dựng nghệ thuật đếm trên nền tảng đó.

## Định lý nhị thức

::: theorem thm:binomial-theorem (Định lý nhị thức)
Cho $a$ và $b$ là các số thực. Với mỗi $n \in \mathbb{N}$,
$$ (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k} . $$
:::

Với $n = 4$, tổng là $b^4 + 4ab^3 + 6a^2b^2 + 4a^3b + a^4$, đó là khai triển ở đầu mục.

::: proof
Quy nạp theo $n$. Với $n = 0$, cả hai vế đều bằng 1.

Giả sử công thức đúng với $n$. Nhân nó với $a + b$:
$$ (a + b)^{n+1} = \sum_{k=0}^{n} \binom{n}{k} a^{k+1} b^{n-k} + \sum_{k=0}^{n} \binom{n}{k} a^k b^{n+1-k} . $$
Trong tổng thứ nhất, đặt $j = k + 1$; nó trở thành $\sum_{j=1}^{n+1} \binom{n}{j-1} a^j b^{n+1-j}$. Trong tổng thứ hai, viết $j$ thay cho $k$; nó là $\sum_{j=0}^{n} \binom{n}{j} a^j b^{n+1-j}$. Bây giờ gom các số hạng có cùng lũy thừa $a^j b^{n+1-j}$.

- Với $j = 0$, chỉ tổng thứ hai có số hạng, là $\binom{n}{0} b^{n+1} = \binom{n+1}{0} b^{n+1}$.
- Với $j = n + 1$, chỉ tổng thứ nhất có số hạng, là $\binom{n}{n} a^{n+1} = \binom{n+1}{n+1} a^{n+1}$, theo @lem:ind-choose-edge.
- Với $1 \leq j \leq n$, cả hai tổng đều có số hạng, và số đứng trước là $\binom{n}{j-1} + \binom{n}{j} = \binom{n+1}{j}$, theo quy tắc Pascal.

Vậy $(a + b)^{n+1} = \sum_{j=0}^{n+1} \binom{n+1}{j} a^j b^{n+1-j}$, và đó là công thức với $n + 1$.
:::

Chứng minh này chính là phép tính ở đầu mục, được làm một lần cho mọi $n$. Quy tắc Pascal xuất hiện vì mỗi số hạng của tích nhận một phần từ $a$ nhân với hàng trên, và một phần từ $b$ nhân với hàng trên.

::: corollary cor:ind-row-sums (Tổng của các hàng)
Với mỗi $n \in \mathbb{N}$, $\sum_{k=0}^{n} \binom{n}{k} = 2^n$, và với mỗi $n \geq 1$, $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$.
:::

::: proof
Thay $a = b = 1$ vào @thm:binomial-theorem để được tổng thứ nhất, và $a = -1$, $b = 1$ để được tổng thứ hai; với $n \geq 1$, vế trái là $0^n = 0$.
:::

Tổng thứ nhất cũng là một phép đếm: theo @prop:ind-choose-subsets, nó là số tất cả các tập con của $\{1, \dots, n\}$, nên một tập có $n$ phần tử có $2^n$ tập con. Đây là @prop:sets-power-set-size của Chương 4, giờ có thêm một chứng minh bằng quy nạp. Tổng thứ hai nói rằng một tập có ít nhất một phần tử có số tập con với số phần tử chẵn bằng số tập con với số phần tử lẻ. Hãy kiểm tra trên hàng 4: $1 + 6 + 1 = 4 + 4$.

## Tính tam giác

Một chương trình tính các hàng của tam giác như định nghĩa làm, mỗi hàng từ hàng trước nó. Hai phần tử ở hai đầu bằng 1, và mỗi phần tử ở bên trong đến từ quy tắc Pascal:

```go file=examples/F1/recursion/recursion.go region=pascal
row := []uint64{1} // row 0
for m := 1; m <= n; m++ {
    next := make([]uint64, m+1)
    next[0], next[m] = 1, 1 // C(m, 0) = C(m, m) = 1
    for k := 1; k < m; k++ {
        next[k] = row[k-1] + row[k] // Pascal's rule
    }
    row = next
}
return row
```

Chương trình chỉ làm các phép cộng, và nó không bao giờ tạo ra các giai thừa lớn của @prop:ind-choose-factorial. Các phần tử luôn nhỏ nhất có thể. Với các từ máy 64 bit, các hàng cho đến hàng 67 đều vừa.

::: pitfall pit:ind-freshman-power
Định lý nhị thức cho thấy $(a + b)^2 = a^2 + b^2$ là sai trừ khi $2ab = 0$, và $(a + b)^n = a^n + b^n$ nói chung là sai với $n \geq 2$: thiếu các số hạng ở giữa $\binom{n}{k} a^k b^{n-k}$ với $0 < k < n$. Chẳng hạn, $(1 + 1)^3 = 8$, nhưng $1^3 + 1^3 = 2$. Cùng lỗi đó xuất hiện dưới dạng $\sqrt{a + b} = \sqrt{a} + \sqrt{b}$, và đẳng thức này sai với $a = b = 1$. Khi bạn gặp một lũy thừa của một tổng, hãy khai triển nó bằng định lý nhị thức.
:::

::: check chk:ind-binomial
1. Hãy viết hàng 8 của tam giác Pascal từ hàng 7 ở @fig:pascal-triangle.
2. Hãy tính $\binom{10}{3}$ bằng công thức giai thừa, và $\binom{7}{9}$ bằng @lem:ind-choose-edge.
3. Hãy khai triển $(x + 2)^4$.
4. Một tập có 6 phần tử có bao nhiêu tập con gồm 3 phần tử? Tổng cộng có bao nhiêu tập con?
:::
