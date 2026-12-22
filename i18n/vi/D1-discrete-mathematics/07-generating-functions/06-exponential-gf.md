---
title: Hàm sinh mũ
source: content/D1-discrete-mathematics/07-generating-functions/06-exponential-gf.md
source_hash: "bdc2a722"
translator: agent
reviewed_by: ""
---

Tích của các hàm sinh thường đếm các cặp đối tượng có tổng các cỡ cho trước. Nhiều đối tượng của Chương 1 tới Chương 5 sống trên một tập nhãn, như $[n]$: hoán vị, hoán vị không điểm bất động, hàm và toàn ánh. Để dựng một đối tượng như vậy từ hai đối tượng nhỏ hơn, ta chia các nhãn thành hai tập và đặt một đối tượng lên mỗi tập. Số cách chia thêm một hệ số nhị thức vào số đếm, và một loại hàm sinh thứ hai hấp thụ hệ số đó.

::: definition def:exponential-generating-function (Hàm sinh mũ)
**Hàm sinh mũ** của một dãy $(a_n)_{n \ge 0}$ là chuỗi lũy thừa hình thức
$$ \hat{A}(x) = \sum_{n \ge 0} a_n \frac{x^n}{n!} = a_0 + a_1 x + a_2 \frac{x^2}{2} + a_3 \frac{x^3}{6} + \dots . $$
:::

::: lean def:exponential-generating-function
:::

Vậy $a_n$ bằng $n!$ nhân với hệ số của $x^n$. Vài ví dụ đầu tiên: dãy $1, 1, 1, \dots$ có hàm sinh mũ
$$ E(x) = \sum_{n \ge 0} \frac{x^n}{n!} = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \dots , $$
và dãy $n!$ các số hoán vị của $[n]$ có $\sum_{n \ge 0} n! \frac{x^n}{n!} = \frac{1}{1 - x}$. Trong N1, chuỗi $E(x)$ là hàm mũ $e^x$. Ở đây nó là một chuỗi hình thức có tên.

## Tích

::: proposition prop:gf-binomial-convolution (Tích của các hàm sinh mũ)
Cho $\hat{A}(x)$ và $\hat{B}(x)$ là các hàm sinh mũ của $(a_n)$ và $(b_n)$. Khi đó $\hat{A}(x) \hat{B}(x)$ là hàm sinh mũ của dãy
$$ c_n = \sum_{k=0}^{n} \binom{n}{k} a_k b_{n-k} . $$ {#eq:gf-binomial-convolution}
:::

::: proof
Theo @eq:gf-convolution, hệ số của $x^n$ trong $\hat{A}(x) \hat{B}(x)$ là
$$ \sum_{k=0}^{n} \frac{a_k}{k!} \cdot \frac{b_{n-k}}{(n-k)!} = \frac{1}{n!} \sum_{k=0}^{n} \frac{n!}{k! \, (n-k)!} a_k b_{n-k} = \frac{c_n}{n!} . $$
:::

::: lean prop:gf-binomial-convolution
:::

Ý nghĩa đếm là dạng có nhãn của quy tắc nhân. Giả sử $a_k$ đếm các cấu trúc loại $\mathcal{A}$ trên mỗi tập $k$ nhãn, và $b_k$ đếm các cấu trúc loại $\mathcal{B}$. Trên tập $[n]$, chọn tập $S$ các nhãn cho phần $\mathcal{A}$, đặt một cấu trúc $\mathcal{A}$ lên $S$ và một cấu trúc $\mathcal{B}$ lên $[n] \setminus S$. Nếu $\lvert S \rvert = k$, có $\binom{n}{k}$ cách chọn $S$, rồi $a_k$ lựa chọn trên $S$ và $b_{n-k}$ lựa chọn trên phần còn lại. Vậy số các cặp cấu trúc như vậy trên $[n]$ là $c_n$, và hàm sinh mũ của chúng là $\hat{A}(x)\hat{B}(x)$.

Bằng quy nạp, tích của $j$ hàm sinh mũ đếm số cách chia $[n]$ thành $j$ tập có nhãn $S_1, \dots, S_j$, có thể có tập rỗng, và đặt một cấu trúc loại thứ $i$ lên $S_i$.

::: proposition prop:gf-exp-add (Chuỗi $E$ biến tổng thành tích)
Với mọi số $a$ và $b$, $E(ax) E(bx) = E((a + b) x)$. Đặc biệt $E(x) E(-x) = 1$, và $E(x)^j = E(jx) = \sum_{n \ge 0} j^n \frac{x^n}{n!}$ với mỗi số nguyên $j \ge 0$.
:::

::: proof
Chuỗi $E(ax)$ là hàm sinh mũ của $a^n$. Theo @prop:gf-binomial-convolution, tích $E(ax)E(bx)$ là hàm sinh mũ của $\sum_k \binom{n}{k} a^k b^{n-k} = (a + b)^n$, theo định lý nhị thức (@prop:bin-expansion). Với $a = 1$ và $b = -1$, điều này cho $E(0 \cdot x) = 1$, và quy nạp theo $j$ cho $E(x)^j = E(jx)$.
:::

::: lean prop:gf-exp-add
:::

Với các số nguyên $j$, công thức cuối cũng có một chứng minh bằng đếm. Một hàm từ $[n]$ tới $[j]$ chia $[n]$ thành $j$ tập có nhãn $f^{-1}(1), \dots, f^{-1}(j)$, với một cấu trúc trên mỗi tập, nên $E(x)^j$ đếm các hàm, và có $j^n$ hàm như vậy theo @thm:count-functions.

## Lại hoán vị không điểm bất động

Một hoán vị $\sigma$ của $[n]$ chia $[n]$ thành hai tập: tập $S$ các điểm bất động của nó, và phần còn lại, trên đó $\sigma$ là một hoán vị không điểm bất động (@def:derangement). Ngược lại, một tập $S$ và một hoán vị không điểm bất động của $[n] \setminus S$ cho một hoán vị của $[n]$ có tập điểm bất động là $S$. @fig:gf-egf-derangements cho thấy phép chia này với một hoán vị của $[7]$.

::: figure fig:gf-egf-derangements {fig=d1-egf-derangements width=0.85}
Một hoán vị của $[7]$ dưới dạng các mũi tên từ hàng trên xuống hàng dưới. Các điểm bất động của nó là 2 và 5, với các mũi tên màu xám. Trên năm số còn lại 1, 3, 4, 6 và 7, hoán vị là một hoán vị không điểm bất động.
:::

Trên một tập $S$ có một cấu trúc “mọi điểm đều cố định”, với hàm sinh mũ $E(x)$. Đặt $\hat{D}(x) = \sum D_n x^n/n!$. Theo @prop:gf-binomial-convolution,
$$ n! = \sum_{k=0}^{n} \binom{n}{k} D_{n-k} \qquad \text{và} \qquad \frac{1}{1 - x} = E(x) \, \hat{D}(x) . $$
Nhân với $E(-x)$, nghịch đảo của $E(x)$ theo @prop:gf-exp-add:
$$ \hat{D}(x) = \frac{E(-x)}{1 - x} . $$ {#eq:gf-derangement-egf}
Theo bảng ở Mục 2, chia cho $1 - x$ tạo ra các tổng riêng. Vậy hệ số của $x^n$ là $\sum_{k=0}^n \frac{(-1)^k}{k!}$, và $D_n = n! \sum_{k=0}^{n} (-1)^k/k!$. Đây là @thm:derangement-count, mà Chương 5 đã chứng minh bằng bao hàm và loại trừ. Phương trình cũng cho một hệ thức truy hồi: $(1 - x)\hat{D}(x) = E(-x)$ nói rằng $\frac{D_n}{n!} - \frac{D_{n-1}}{(n-1)!} = \frac{(-1)^n}{n!}$ với $n \ge 1$, tức là $D_n = n D_{n-1} + (-1)^n$.

## Toàn ánh và phân hoạch tập hợp

Một toàn ánh từ $[n]$ lên $[k]$ chia $[n]$ thành $k$ tập có nhãn $f^{-1}(1), \dots, f^{-1}(k)$, và giờ mỗi tập phải khác rỗng. Trên một tập $m$ nhãn có một cấu trúc “một tập khác rỗng” nếu $m \ge 1$ và không có cấu trúc nào nếu $m = 0$. Hàm sinh mũ của nó là $E(x) - 1$.

::: proposition prop:gf-surjection-egf (Chuỗi của các toàn ánh)
Với mỗi $k \ge 0$,
$$ \sum_{n \ge 0} \operatorname{Sur}(n, k) \, \frac{x^n}{n!} = \bigl( E(x) - 1 \bigr)^k . $$
:::

::: proof
Theo ý nghĩa đếm của tích $k$ hàm sinh mũ, hệ số của $x^n/n!$ trong $(E(x) - 1)^k$ là số cách chia $[n]$ thành $k$ tập có nhãn $S_1, \dots, S_k$, mỗi tập khác rỗng. Các cách chia này tương ứng với các toàn ánh $f$ lên $[k]$, qua $S_i = f^{-1}(i)$ (@def:surjection-count).
:::

::: lean prop:gf-surjection-egf
:::

Khai triển lũy thừa bằng định lý nhị thức, và dùng $E(x)^{k-j} = E((k-j)x)$:
$$ \bigl( E(x) - 1 \bigr)^k = \sum_{j=0}^{k} \binom{k}{j} (-1)^j E(x)^{k-j} = \sum_{n \ge 0} \Bigl( \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n \Bigr) \frac{x^n}{n!} . $$
So sánh các hệ số với @prop:gf-surjection-egf: đây là công thức @eq:ie-surjections của Chương 5, tìm lại được mà không cần bao hàm và loại trừ.

Nếu ta quên các nhãn $1, \dots, k$ của các khối, một toàn ánh lên $[k]$ trở thành một phân hoạch của $[n]$ thành $k$ khối khác rỗng. Mỗi phân hoạch đến từ $k!$ toàn ánh, nên số Stirling loại hai là $S(n, k) = \operatorname{Sur}(n, k)/k!$ (@prop:ie-stirling-formula). Chương 8 nghiên cứu các số này (@def:stirling-second). Hàm sinh mũ của chúng theo $n$ là
$$ \sum_{n \ge 0} S(n, k) \, \frac{x^n}{n!} = \frac{\bigl( E(x) - 1 \bigr)^k}{k!} . $$ {#eq:gf-stirling-egf}
Với $k = 2$, chuỗi này là $\frac12 (E(2x) - 2E(x) + 1)$, nên $S(n, 2) = \frac12 (2^n - 2) = 2^{n-1} - 1$ với $n \ge 1$. Chuỗi $(E(x) - 1)^k$ không có số hạng nào dưới $x^k$, nên chỉ các số hạng với $k \le n$ góp vào hệ số của $x^n$. Vậy tổng của @eq:gf-stirling-egf trên mọi $k \ge 0$ là một chuỗi lũy thừa hình thức, giống như tích vô hạn ở Mục 5, và nó đếm mọi phân hoạch của $[n]$ thành các khối khác rỗng. @exr:gf-bell-egf làm việc với chuỗi này.

## Nên dùng loại nào

Cả hai loại hàm sinh đều chứa cùng một dãy, và việc chọn loại nào tùy vào tích nào hợp với phép đếm. Dùng loại thường khi các đối tượng chỉ được ghép theo cỡ của chúng, không có nhãn nào để chia: các cách lát, các từ dựng từ các mảnh, các tổng đồng xu, các phân hoạch số nguyên và các cây có nút không nhãn. Dùng loại mũ khi các đối tượng sống trên các điểm có nhãn và một cách chia các nhãn là một phần của phép dựng: hoán vị, hàm, toàn ánh và phân hoạch tập hợp. Dãy $n!$ cho thấy sự khác biệt. Hàm sinh thường $\sum n! \, x^n$ của nó không có dạng đơn giản, nhưng hàm sinh mũ của nó là $\frac{1}{1 - x}$.

::: check chk:gf-egf
1. Viết hàm sinh mũ của dãy $2^n$ và của dãy $(-1)^n$.
2. Dùng @eq:gf-derangement-egf để tính $D_4$.
3. Dùng @eq:gf-stirling-egf để tìm $S(4, 2)$.
:::
