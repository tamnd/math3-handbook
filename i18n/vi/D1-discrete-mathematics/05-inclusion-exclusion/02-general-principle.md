---
title: Nguyên lý tổng quát
source: content/D1-discrete-mathematics/05-inclusion-exclusion/02-general-principle.md
source_hash: "4090a416"
translator: agent
reviewed_by: ""
---

Với bốn tập trở lên, các hình vẽ của Mục 1 không còn giúp được nữa, nhưng quy luật của các dấu vẫn tiếp tục. Mục này phát biểu quy luật đó cho một số tập bất kỳ và chứng minh nó bằng một ý tưởng duy nhất: cố định một phần tử, rồi đếm xem công thức đếm nó bao nhiêu lần.

## Phát biểu

Cho $U$ là một tập hữu hạn, gọi là tập vũ trụ, và cho $A_1, \dots, A_n$ là các tập con của $U$. Ta xem $A_i$ là tập các phần tử có một tính chất $i$ mà ta muốn tránh. Với một tập chỉ số $J \subseteq [n]$, đặt
$$ A_J = \bigcap_{i \in J} A_i , \qquad A_\varnothing = U , $$
là tập các phần tử có mọi tính chất trong $J$. Như vậy $A_{\{2, 5\}} = A_2 \cap A_5$, còn tập rỗng các tính chất không đặt điều kiện nào, nên $A_\varnothing$ là toàn bộ $U$.

::: theorem thm:inclusion-exclusion (Nguyên lý bao hàm và loại trừ)
Cho $A_1, \dots, A_n$ là các tập con của một tập hữu hạn $U$. Số phần tử của $U$ không thuộc tập $A_i$ nào là
$$ \Bigl\lvert U \setminus \bigcup_{i=1}^{n} A_i \Bigr\rvert = \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \, \lvert A_J \rvert . $$ {#eq:ie-general}
Một cách tương đương, $\lvert A_1 \cup \dots \cup A_n \rvert = \sum_{\varnothing \ne J \subseteq [n]} (-1)^{\lvert J \rvert - 1} \lvert A_J \rvert$.
:::

::: lean thm:inclusion-exclusion
:::

Hai dạng này nói cùng một điều: số hạng $J = \varnothing$ của @eq:ie-general là $\lvert U \rvert$, và phần còn lại bằng số đối của số phần tử của hợp. Định lý này là **nguyên lý bao hàm và loại trừ**. Với $n = 2$ và $n = 3$, nó cho @eq:ie-two-none và @eq:ie-three. Tổng có $2^n$ số hạng, mỗi số hạng ứng với một tập con của $[n]$.

## Chứng minh: đếm từng phần tử

::: proof
Với $x \in U$, đặt $M(x) = \{ i \in [n] : x \in A_i \}$ là tập các tính chất của $x$. Khi đó $x \in A_J$ khi và chỉ khi $J \subseteq M(x)$. Ta đếm các cặp $(J, x)$ với $x \in A_J$, mỗi cặp mang trọng số $(-1)^{\lvert J \rvert}$, theo hai cách, như ở @thm:double-counting. Lấy tổng theo $J$ trước, ta được vế phải của @eq:ie-general. Lấy tổng theo $x$ trước, ta được
$$ \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \lvert A_J \rvert = \sum_{x \in U} \; \sum_{J \subseteq M(x)} (-1)^{\lvert J \rvert} . $$
Cố định $x$ và đặt $m = \lvert M(x) \rvert$. Tập $M(x)$ có $\binom{m}{j}$ tập con $j$ phần tử, nên tổng bên trong bằng
$$ \sum_{j=0}^{m} (-1)^j \binom{m}{j} = (1 - 1)^m $$
theo định lý nhị thức. Tổng này bằng 1 khi $m = 0$ và bằng 0 khi $m \ge 1$. Vậy mỗi $x$ không có tính chất nào đóng góp 1, mỗi $x$ còn lại đóng góp 0, và tổng bằng số phần tử không có tính chất nào.
:::

@fig:ie-count minh họa phép đếm cho một phần tử có ba tính chất. Các đóng góp $+1, -3, +3, -1$ của nó triệt tiêu nhau.

::: figure fig:ie-count {fig=d1-inclusion-exclusion-count width=0.8}
Một phần tử $x$ có đúng các tính chất 1, 2 và 3. Nó thuộc $A_J$ với tám tập $J \subseteq \{1, 2, 3\}$, được liệt kê theo số phần tử. Với các dấu $(-1)^{\lvert J \rvert}$, các cột cho $1 - 3 + 3 - 1 = 0$, nên $x$ không đóng góp gì vào số đếm các phần tử không có tính chất nào.
:::

Không cần định lý nhị thức để thấy sự triệt tiêu này. Nếu $m \ge 1$, cố định một chỉ số $i_0 \in M(x)$ và ghép mỗi $J \subseteq M(x)$ với $J \triangle \{i_0\}$, tức là tập $J$ được thêm $i_0$ nếu chưa có và bỏ nó đi nếu đã có. Hai tập trong một cặp có số phần tử chênh nhau một, nên dấu của chúng ngược nhau, và cả tổng triệt tiêu theo từng cặp.

## Trường hợp đối xứng

Trong nhiều bài toán, số phần tử của $A_J$ chỉ phụ thuộc vào số tính chất trong $J$. Khi đó $2^n$ số hạng gộp lại còn $n + 1$.

::: corollary cor:ie-symmetric (Trường hợp đối xứng)
Nếu có các số $a_0, a_1, \dots, a_n$ sao cho $\lvert A_J \rvert = a_{\lvert J \rvert}$ với mọi $J \subseteq [n]$, thì số phần tử không có tính chất nào là
$$ \sum_{j=0}^{n} (-1)^j \binom{n}{j} a_j . $$
:::

::: proof
Nhóm các số hạng của @eq:ie-general theo $j = \lvert J \rvert$. Có $\binom{n}{j}$ tập $J$ có $j$ phần tử, mỗi tập ứng với số hạng $(-1)^j a_j$.
:::

::: lean cor:ie-symmetric
:::

::: example ex:ie-digits (Các xâu chứa 1, 2 và 3)
Có bao nhiêu xâu gồm 5 chữ số thập phân chứa mỗi chữ số 1, 2 và 3 ít nhất một lần? Gọi $U$ là tập tất cả $10^5$ xâu, và gọi $A_i$ là tập các xâu không chứa chữ số $i$, với $i = 1, 2, 3$. Một xâu thuộc $A_J$ chỉ dùng $10 - \lvert J \rvert$ chữ số còn lại, nên $\lvert A_J \rvert = (10 - \lvert J \rvert)^5$, chỉ phụ thuộc vào $\lvert J \rvert$. Theo @cor:ie-symmetric, đáp số là
$$ 10^5 - 3 \cdot 9^5 + 3 \cdot 8^5 - 7^5 = 100\,000 - 177\,147 + 98\,304 - 16\,807 = 4350 . $$
:::

Để dùng nguyên lý này, hãy đặt ba câu hỏi. Tập vũ trụ $U$ là gì? Ta muốn tránh những tính chất nào, sao cho đáp số là tập các phần tử không có tính chất nào trong số đó? Và ta có đếm được $A_J$, các phần tử có mọi tính chất của $J$, với mọi $J$ không? Câu hỏi cuối cùng quyết định nguyên lý có giúp được hay không. Phương pháp này đổi một phép đếm khó, đếm các phần tử không có tính chất nào, lấy nhiều phép đếm dễ, đếm các phần tử bị buộc phải có một số tính chất.

::: pitfall pit:ie-none-or-some (Không có, ít nhất một, đúng một)
@eq:ie-general đếm các phần tử không có tính chất nào. Các phần tử có ít nhất một tính chất là phần bù, tức là $\lvert U \rvert$ trừ đi số đếm đó. Các phần tử có đúng một tính chất cần một tổng khác, và @exr:ie-exactly-k tìm ra tổng đó. Hãy xác định câu hỏi hỏi về trường hợp nào trong ba trường hợp trước khi tính.
:::

## Một chương trình

Hàm dưới đây tính @eq:ie-general cho các số trong $[N]$ không chia hết cho số nào trong các số $d_1, \dots, d_r$. Một số thuộc $A_J$ khi mỗi $d_i$ với $i \in J$ đều chia hết nó, tức là khi bội chung nhỏ nhất của các $d_i$ này chia hết nó. Vòng lặp chạy qua $2^r$ tập con $J$, được mã hóa bằng các bit của một số nguyên `mask`, và cộng thêm $(-1)^{\lvert J \rvert} \lfloor N / \operatorname{lcm} \rfloor$.

```go file=examples/D1/sieve/sieve.go region=none
count := 0
for mask := 0; mask < 1<<len(d); mask++ {
    l, sign := 1, 1
    for i, x := range d {
        if mask>>i&1 == 1 {
            l = l / gcd(l, x) * x // the least common multiple of the chosen numbers
            sign = -sign
        }
    }
    count += sign * (n / l) // n / l multiples of l in 1..n
}
return count
```

Các kiểm thử của `examples/D1/sieve` so sánh hàm này với một phép đếm trực tiếp cho nhiều danh sách và nhiều giá trị $N$. Với $N = 100$ và danh sách 2, 3, 5, hàm trả về 26, như ở @ex:ie-none-of-three, còn với $N = 1000$ nó trả về 266.

::: check chk:ie-general
1. Viết ra @eq:ie-general cho $n = 4$ tập. Nó có bao nhiêu số hạng?
2. Có bao nhiêu từ độ dài 4 trên bảng chữ cái $\{a, b, c\}$ dùng cả ba chữ cái?
3. Một phần tử thuộc đúng 5 trong các tập $A_1, \dots, A_8$. Nó được đếm trong bao nhiêu số hạng của @eq:ie-general, và các đóng góp của nó có tổng bằng bao nhiêu?
:::
