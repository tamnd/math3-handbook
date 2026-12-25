---
title: Cấu trúc có hạn chế
source: content/D2-combinatorics/08-labelled-structures/04-lbl-restricted.md
source_hash: "211e02b9"
translator: agent
reviewed_by: ""
---

Một điều kiện trên kích thước các phần là một điều kiện trên lớp $\mathcal{C}$ của công thức mũ. Để đếm các hoán vị không có chu trình độ dài 1, hay các phân hoạch tập hợp thành các cặp, ta chỉ lấy các phần có kích thước được phép, và công thức làm phần còn lại. Một biến thứ hai cho số phần cho các số Stirling của cả hai loại, mỗi loại trong một chuỗi.

## Các phần có kích thước bị hạn chế

::: proposition prop:lbl-restricted-blocks (Chu trình và khối bị hạn chế) {lean="none: rests on the exponential formula"}
Cho $R$ là một tập các số nguyên dương.

1. Các hoán vị của $[n]$ với mỗi độ dài chu trình thuộc $R$ có hàm sinh mũ $\exp \bigl( \sum_{k \in R} x^k/k \bigr)$.
2. Các phân hoạch của $[n]$ với mỗi kích thước khối thuộc $R$ có hàm sinh mũ $\exp \bigl( \sum_{k \in R} x^k/k! \bigr)$.
:::

::: proof
Các chu trình độ dài $k$ trên $[k]$ là $(k - 1)!$ đối tượng, với chuỗi $x^k/k$. Vậy các chu trình có độ dài thuộc $R$ có chuỗi $\sum_{k \in R} x^k/k$, và phần 1 suy ra từ @thm:lbl-exponential-formula. Trong phần 2 có một khối trên $[k]$, với chuỗi $x^k/k!$.
:::

Với $R = \{1, 2\}$ trong phần 1, các hoán vị chỉ có các điểm bất động và các 2-chu trình. Đây là các phép đối hợp, các hoán vị $\sigma$ với $\sigma \circ \sigma$ là ánh xạ đồng nhất.

::: proposition prop:lbl-involutions (Phép đối hợp) {lean="none: rests on the exponential formula; the recurrence needs a bijection on `Perm (Fin n)`"}
Gọi $t_n$ là số phép đối hợp của $[n]$. Khi đó
$$ \sum_{n \ge 0} t_n \frac{x^n}{n!} = \exp \Bigl( x + \frac{x^2}{2} \Bigr) , \qquad t_n = \sum_{j \ge 0} \frac{n!}{j! \, 2^j \, (n - 2j)!} , $$ {#eq:lbl-involutions}
và $t_n = t_{n-1} + (n - 1) t_{n-2}$ với $n \ge 2$.
:::

::: proof
Chuỗi là phần 1 của @prop:lbl-restricted-blocks. Theo phần 1 của @lem:smb-exp-log, nó là $\exp x \cdot \exp(x^2/2) = \sum_i \frac{x^i}{i!} \sum_j \frac{x^{2j}}{2^j j!}$. Hệ số của $x^n$ là tổng trên $i + 2j = n$, cho tổng của $t_n$. Gọi $T(x)$ là chuỗi. Khi đó $T' = (1 + x) T$, và hệ số của $x^{n-1}/(n-1)!$ cho $t_n = t_{n-1} + (n - 1) t_{n-2}$.
:::

Các giá trị đầu tiên là $1, 1, 2, 4, 10, 26, 76, 232$. Điều này hoàn tất @exr:gf-involutions của D1, bài đã đi đến cùng chuỗi đó bằng một con đường dài hơn. Số hạng với $j$ cặp trong @eq:lbl-involutions cũng có một ý nghĩa trực tiếp: chọn $2j$ điểm bị di chuyển và ghép chúng thành cặp.

::: corollary cor:lbl-derangements-egf (Hoán vị không điểm bất động)
[[derangement|Các hoán vị không điểm bất động]] có hàm sinh mũ
$$ D(x) = \exp \Bigl( \log \frac{1}{1 - x} - x \Bigr) = \frac{\exp(-x)}{1 - x} . $$
:::

::: proof
Một hoán vị không điểm bất động là một hoán vị không có chu trình độ dài 1. Vậy $R = \{2, 3, \dots\}$, và tổng trong phần 1 của @prop:lbl-restricted-blocks là $\log \frac{1}{1 - x} - x$. Phần 1 của @lem:smb-exp-log tách hàm mũ thành một tích.
:::

::: lean cor:lbl-derangements-egf
:::

Đây là chuỗi @eq:gf-derangement-egf của D1, ở đó được tìm từ các điểm bất động. Ở đây nó đến từ các chu trình. Các chu trình lẻ cho một chuỗi có căn bậc hai, và một hệ thức truy hồi dễ dùng hơn chuỗi.

::: proposition prop:lbl-odd-cycles (Chu trình lẻ) {lean="none: rests on the exponential formula"}
Gọi $a_n$ là số hoán vị của $[n]$ mà mọi chu trình đều có độ dài lẻ. Chuỗi của chúng $A(x) = \exp \sum_{k \text{ lẻ}} x^k/k$ thỏa mãn $A(x)^2 = \frac{1 + x}{1 - x}$, và
$$ a_{2m} = \bigl( 1 \cdot 3 \cdots (2m - 1) \bigr)^2 , \qquad a_{2m+1} = (2m + 1) \, a_{2m} . $$ {#eq:lbl-odd-cycles}
:::

::: proof
Đặt $L = \sum_{k \text{ lẻ}} x^k/k$. Khi đó $L' = \sum_{j \ge 0} x^{2j} = 1/(1 - x^2)$, nên $A' = A/(1 - x^2)$ theo phần 2 của @lem:smb-exp-log. Dưới dạng $(1 - x^2) A' = A$, các hệ số của $x^n/n!$ cho
$$ a_{n+1} = a_n + n (n - 1) \, a_{n-1} \qquad (n \ge 1) , $$
với $a_0 = a_1 = 1$. Đặt $d_m = 1 \cdot 3 \cdots (2m - 1)$. Nếu $a_{2m} = d_m^2$ và $a_{2m-1} = (2m - 1) d_{m-1}^2$, thì $a_{2m+1} = d_m^2 + 2m (2m - 1)^2 d_{m-1}^2 = (2m + 1) d_m^2$. Tương tự $a_{2m+2} = (2m + 1) d_m^2 + (2m + 1)(2m) d_m^2 = d_{m+1}^2$, và quy nạp cho @eq:lbl-odd-cycles.

Với bình phương, $2L = \log \frac{1}{1 - x} - \log \frac{1}{1 + x}$, vì các số hạng chẵn triệt tiêu và các số hạng lẻ cộng lại. Vậy $A^2 = \exp(2L) = \frac{1}{1 - x} (1 + x)$ theo các phần 1 và 3 của @lem:smb-exp-log.
:::

Với $n = 4$, @eq:lbl-odd-cycles cho $a_4 = 9$: ánh xạ đồng nhất và 8 hoán vị có một 3-chu trình và một điểm bất động.

## Các số Stirling từ một chuỗi

Biến thứ hai của @eq:lbl-exp-bivariate đếm các phần. Với các hoán vị, các phần là các chu trình, và với các phân hoạch tập hợp, chúng là các khối. Vậy các số Stirling của D1 là các hệ số của hai chuỗi hai biến.

::: theorem thm:lbl-stirling-bgf (Chuỗi Stirling) {lean="none: thư viện này chỉ có công thức giai thừa tăng, chưa có hai chuỗi"}
Gọi $c(n, k)$ và $S(n, k)$ là [[stirling-first-kind|các số Stirling]] loại một và loại hai. Khi đó
$$ \sum_{n, k \ge 0} c(n, k) \, u^k \frac{x^n}{n!} = \exp \Bigl( u \log \frac{1}{1 - x} \Bigr) , \qquad \sum_{n, k \ge 0} S(n, k) \, u^k \frac{x^n}{n!} = \exp \bigl( u (\exp x - 1) \bigr) . $$ {#eq:lbl-stirling-bgf}
Hơn nữa, hệ số của $x^n/n!$ trong chuỗi thứ nhất là giai thừa tăng $u^{\overline{n}} = u (u + 1) \cdots (u + n - 1)$.
:::

::: proof
Hai chuỗi là phần 4 của @thm:lbl-exponential-formula cho các chu trình của các hoán vị và cho các khối của các phân hoạch tập hợp. Gọi $F$ là chuỗi thứ nhất, và $f_n(u)$ là hệ số của $x^n/n!$. Theo phần 2 của @lem:smb-exp-log, $F' = \frac{u}{1 - x} F$, nên $(1 - x) F' = u F$. Các hệ số của $x^n/n!$ cho $f_{n+1} - n f_n = u f_n$, nên $f_{n+1} = (u + n) f_n$ với $f_0 = 1$, và $f_n = u^{\overline{n}}$.
:::

Khẳng định cuối là @eq:ptn-rising của D1, và hệ số của $u^k$ trong chuỗi thứ hai là chuỗi @eq:gf-stirling-egf của D1. Chuỗi hai biến cũng cho các trung bình. Số chu trình trung bình của một hoán vị của $[n]$ là đạo hàm của $u^{\overline{n}}$ theo $u$ tại $u = 1$, chia cho $n!$, như trong @thm:smb-mean-variance. Đây là số điều hòa $1 + \frac12 + \dots + \frac1n$, như @exr:lbl-mean-cycles yêu cầu bạn chứng minh.

## Công thức Dobiński

Tại $u = 1$, chuỗi thứ hai của @eq:lbl-stirling-bgf là $\exp(\exp x - 1)$. Nếu ta xem $\exp$ là một hàm của một số thực, thì $\exp(\exp x - 1) = e^{-1} \sum_m \exp(mx)/m!$, và hệ số của $x^n/n!$ trong $\exp(mx)$ là $m^n$. Điều này gợi ý một công thức cho $B_n$ dưới dạng một tổng vô hạn. Chứng minh cần cẩn thận một chút, vì chuỗi hình thức và tổng thực sống trong hai thế giới khác nhau.

::: theorem thm:lbl-dobinski (Công thức Dobiński) {lean="none: needs the Bell series `exp(e^x - 1)`, not in Mathlib"}
Với mỗi $n \ge 0$,
$$ B_n = \frac{1}{e} \sum_{m \ge 0} \frac{m^n}{m!} . $$ {#eq:lbl-dobinski}
:::

::: proof
Theo định lý nhị thức, $(\exp x - 1)^k = \sum_{j=0}^{k} \binom{k}{j} (-1)^{k-j} \exp(jx)$ dưới dạng chuỗi hình thức, và $\exp(jx)$ có các hệ số $j^n/n!$. Vậy hệ số của $x^n/n!$ trong $(\exp x - 1)^k/k!$ là
$$ S(n, k) = \sum_{j=0}^{k} \frac{j^n}{j!} \cdot \frac{(-1)^{k-j}}{(k - j)!} . $$
Nó bằng 0 với $k > n$. Lấy tổng trên $k \le K$ với một $K \ge n$ nào đó, và đặt $i = k - j$:
$$ B_n = \sum_{k=0}^{K} S(n, k) = \sum_{j + i \le K} \frac{j^n}{j!} \cdot \frac{(-1)^i}{i!} . $$
Vế phải là tổng của $K + 1$ số hạng đầu của tích Cauchy của các chuỗi $\sum_j j^n/j!$ và $\sum_i (-1)^i/i!$. Cả hai hội tụ tuyệt đối, với các tổng $\sum_j j^n/j!$ và $e^{-1}$. Theo định lý Mertens về tích Cauchy, từ N1 Giải tích, các tổng riêng này tiến tới tích của hai tổng khi $K \to \infty$. Vế trái không phụ thuộc vào $K$, nên nó bằng tích này.
:::

Với $n = 3$, tổng $\sum_m m^3/m!$ là $1 + 4 + 4.5 + 2.667 + 1.042 + \dots$, bằng $5e$, nên $B_3 = 5$. Điều này hoàn tất @exr:ptn-dobinski của D1. Công thức cũng nói rằng $B_n$ là mômen thứ $n$ của luật Poisson với trung bình 1, nhận giá trị $m$ với xác suất $e^{-1}/m!$.

::: check chk:lbl-restricted
1. Dùng hệ thức truy hồi của @prop:lbl-involutions để tính $t_8$.
2. Viết chuỗi của các phân hoạch tập hợp thành các khối cỡ 2, và tìm số của chúng với $n = 6$.
3. Đọc ra $c(4, 2)$ từ hệ số của $u^2$ trong $u (u + 1)(u + 2)(u + 3)$.
:::
