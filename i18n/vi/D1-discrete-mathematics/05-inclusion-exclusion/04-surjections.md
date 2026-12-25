---
title: Toàn ánh
source: content/D1-discrete-mathematics/05-inclusion-exclusion/04-surjections.md
source_hash: "365a9584"
translator: agent
reviewed_by: ""
---

Chương 1 đã đếm mọi hàm từ một tập $n$ phần tử tới một tập $k$ phần tử, và Chương 2 đã đếm các hàm đơn ánh trong số đó. Các hàm [[surjective]], tức là các hàm phủ kín tập đích, vẫn còn bỏ ngỏ: trong bảng mười hai cách đếm, ô của chúng trỏ tới chương này. Nguyên lý bao hàm và loại trừ sẽ điền vào ô đó.

## Các số toàn ánh

Số toàn ánh từ một tập $X$ lên một tập $Y$ chỉ phụ thuộc vào $\lvert X \rvert$ và $\lvert Y \rvert$: các song ánh $X \to [n]$ và $Y \to [k]$ biến mỗi toàn ánh $X \to Y$ thành một toàn ánh $[n] \to [k]$, và ngược lại. Vậy chỉ cần đếm các toàn ánh từ $[n]$ lên $[k]$.

::: definition def:surjection-count (Số toàn ánh)
Với các số nguyên $n, k \ge 0$, **số toàn ánh** $\operatorname{Sur}(n, k)$ là số các hàm toàn ánh từ $[n]$ lên $[k]$.
:::

::: lean def:surjection-count
:::

Một hàm từ $[3]$ tới $[2]$ là toàn ánh trừ khi nó là hàm hằng, nên $\operatorname{Sur}(3, 2) = 2^3 - 2 = 6$. Nếu $n < k$, một hàm xác định trên $[n]$ nhận nhiều nhất $n$ giá trị, nên $\operatorname{Sur}(n, k) = 0$. Một toàn ánh từ $[n]$ lên $[n]$ là một song ánh, nên $\operatorname{Sur}(n, n) = n!$. Ngoài ra $\operatorname{Sur}(0, 0) = 1$, ứng với hàm rỗng, còn $\operatorname{Sur}(n, 0) = 0$ với $n \ge 1$.

::: theorem thm:surjection-count (Đếm các toàn ánh)
Với các số nguyên $n, k \ge 0$,
$$ \operatorname{Sur}(n, k) = \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n . $$ {#eq:ie-surjections}
:::

::: proof
Gọi $U$ là tập mọi hàm từ $[n]$ tới $[k]$; theo @thm:count-functions, có $k^n$ hàm như vậy. Với $i \in [k]$, gọi $A_i$ là tập các hàm không nhận giá trị $i$. Một hàm là toàn ánh khi và chỉ khi nó không thuộc tập $A_i$ nào. Với $J \subseteq [k]$, các hàm trong $A_J$ không nhận giá trị nào thuộc $J$, nên chúng chính là các hàm từ $[n]$ tới $[k] \setminus J$, và $\lvert A_J \rvert = (k - \lvert J \rvert)^n$. Số này chỉ phụ thuộc vào $\lvert J \rvert$, và @cor:ie-symmetric cho @eq:ie-surjections.
:::

::: lean thm:surjection-count
:::

Với bốn quả bóng trong ba hộp và không hộp nào rỗng, @eq:ie-surjections cho $3^4 - 3 \cdot 2^4 + 3 \cdot 1^4 - 0 = 81 - 48 + 3 = 36$. Bảng dưới đây cho các giá trị đầu tiên của $\operatorname{Sur}(n, k)$ với $1 \le k \le n \le 5$.

| | $k = 1$ | $k = 2$ | $k = 3$ | $k = 4$ | $k = 5$ |
| --- | --- | --- | --- | --- | --- |
| $n = 1$ | 1 | | | | |
| $n = 2$ | 1 | 2 | | | |
| $n = 3$ | 1 | 6 | 6 | | |
| $n = 4$ | 1 | 14 | 36 | 24 | |
| $n = 5$ | 1 | 30 | 150 | 240 | 120 |

Các trường hợp $n < k$ và $n = k$ của định lý cho hai đẳng thức khó nhận ra nếu chỉ nhìn vào bản thân các tổng.

::: corollary cor:ie-surjection-identities (Hai đẳng thức)
Với các số nguyên $k \ge 1$ và $0 \le n < k$,
$$ \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n = 0 , \qquad \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^k = k! . $$
:::

::: lean cor:ie-surjection-identities
:::

Với $k = 3$, đẳng thức thứ hai là $27 - 3 \cdot 8 + 3 \cdot 1 - 0 = 6$.

## Số Stirling loại hai

Một toàn ánh $f$ từ $[n]$ lên $[k]$ chia $[n]$ thành $k$ khối $f^{-1}(1), \dots, f^{-1}(k)$, khối nào cũng khác rỗng. Trong mười hai cách đếm của Chương 2, đây là ô bóng khác nhau, hộp khác nhau, mỗi hộp ít nhất một quả. Nếu ta quên tên các hộp thì chỉ còn lại cách chia: một phân hoạch của $[n]$ thành $k$ khối khác rỗng. Số các phân hoạch như thế là số Stirling loại hai $S(n, k)$, mà Chương 8 sẽ nghiên cứu (@def:stirling-second).

::: proposition prop:ie-stirling-formula (Một công thức cho $S(n, k)$)
Với các số nguyên $n, k \ge 0$, $\operatorname{Sur}(n, k) = k! \, S(n, k)$, và do đó
$$ S(n, k) = \frac{1}{k!} \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n . $$
:::

::: proof
Cho ứng mỗi toàn ánh $f$ với phân hoạch $\{ f^{-1}(1), \dots, f^{-1}(k) \}$ của $[n]$. Mỗi phân hoạch thành $k$ khối khác rỗng đến từ đúng $k!$ toàn ánh, mỗi toàn ánh ứng với một cách đặt $k$ tên $1, \dots, k$ cho $k$ khối (một song ánh từ tập các khối tới $[k]$, @thm:count-permutations). Quy tắc chia, @prop:sel-division-rule, cho $\operatorname{Sur}(n, k) = k! \, S(n, k)$. Sau đó dùng @eq:ie-surjections.
:::

::: lean prop:ie-stirling-formula
:::

@fig:ie-surjections minh họa trường hợp $n = 4$, $k = 3$: sáu phân hoạch, mỗi phân hoạch có $3! = 6$ cách đặt tên, cho 36 toàn ánh.

::: figure fig:ie-surjections {fig=d1-surjection-boxes width=0.8}
Sáu phân hoạch của các quả bóng $1, 2, 3, 4$ thành ba khối khác rỗng; trong mỗi phân hoạch, có một khối chứa hai quả bóng. Vậy $S(4, 3) = 6$, và đặt tên $a$, $b$, $c$ cho các khối theo $3!$ cách cho $\operatorname{Sur}(4, 3) = 36$.
:::

::: example ex:ie-toys (Đồ chơi cho ba đứa trẻ)
Sáu món đồ chơi khác nhau được chia cho ba đứa trẻ sao cho đứa nào cũng nhận được ít nhất một món. Một phương án chia quà là một toàn ánh từ tập đồ chơi lên tập các đứa trẻ, nên có
$$ \operatorname{Sur}(6, 3) = 3^6 - 3 \cdot 2^6 + 3 \cdot 1^6 = 729 - 192 + 3 = 540 $$
phương án. Nếu thay vào đó các món đồ chơi được cho vào ba chiếc túi trơn, không túi nào rỗng và các túi không phân biệt được với nhau, thì có $S(6, 3) = 540 / 6 = 90$ cách.
:::

::: example ex:ie-two-blocks (Hai khối)
Với $k = 2$, công thức cho $S(n, 2) = \frac12 (2^n - 2) = 2^{n-1} - 1$ với $n \ge 1$. Đếm trực tiếp cũng cho kết quả đó: một phân hoạch của $[n]$ thành hai khối được xác định bởi khối $B$ không chứa $n$, và $B$ có thể là một tập con khác rỗng bất kỳ của $[n - 1]$, nên có $2^{n-1} - 1$ lựa chọn.
:::

Công thức của @prop:ie-stirling-formula có các dấu đan xen và một phép chia, nên nó không phải là cách tốt để thấy $S(n, k)$ là một số nguyên không âm. Chương 8 đưa ra một hệ thức truy hồi cho $S(n, k)$ chỉ dùng phép cộng, cùng một bảng các giá trị của nó.

::: check chk:ie-surjections
1. Tính $\operatorname{Sur}(4, 2)$ từ @eq:ie-surjections, rồi kiểm tra lại bằng cách đếm trực tiếp.
2. Tính $\operatorname{Sur}(5, 3)$ và $S(5, 3)$.
3. Có bao nhiêu cách chia 5 người thành 3 đội khác rỗng mang tên Đỏ, Lục và Lam?
:::
