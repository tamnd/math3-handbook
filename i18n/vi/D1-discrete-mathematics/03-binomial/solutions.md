---
title: Lời giải
source: content/D1-discrete-mathematics/03-binomial/solutions.md
source_hash: "8c86ce58"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bin-meanings
1. Các tập con 2 phần tử của $\{1, \dots, 5\}$ không chứa 5 là các tập con 2 phần tử của $\{1, \dots, 4\}$, và có $\binom{4}{2} = 6$ tập như thế. Các tập chứa 5 có dạng $\{x, 5\}$ với $x \in \{1, \dots, 4\}$, và có $\binom{4}{1} = 4$ tập như thế. Vậy $\binom{5}{2} = 4 + 6 = 10$.
2. $\binom{10}{0} + \binom{10}{1} + \binom{10}{2} = 1 + 10 + 45 = 56$.
3. $\binom{6}{2} = 15$ là số tập con 2 phần tử của $[6]$, là số đường đi trên lưới từ $(0, 0)$ tới $(2, 4)$, và là hệ số của $x^2$ trong $(1 + x)^6$.
:::

::: answer chk:bin-counting
1. Theo @thm:hockey-stick với $k = 3$ và $n = 6$, tổng bằng $\binom{7}{4} = 35$. Cộng trực tiếp: $1 + 4 + 10 + 20 = 35$.
2. $\binom{9}{3} = 84$. Phân loại theo số $j$ loại trà: $\binom{4}{3} + \binom{5}{1}\binom{4}{2} + \binom{5}{2}\binom{4}{1} + \binom{5}{3} = 4 + 30 + 40 + 10 = 84$.
3. $\binom{12}{3} = 220$.
:::

::: answer chk:bin-algebra
1. $2^7 = 128$, rồi $0$, rồi $7 \cdot 2^6 = 448$.
2. Tính trực tiếp, $1 - 8 + 28 - 56 = -35$. Theo @prop:bin-partial-alternating với $n = 8$ và $m = 3$, tổng bằng $(-1)^3 \binom{7}{3} = -35$.
3. Nó nói rằng $11^n = \sum_k \binom{n}{k} 10^k$. Với $n = 4$, các số $1, 4, 6, 4, 1$ đều là chữ số, và $11^4 = 14641$. Hàng 5 chứa 10, không phải là một chữ số, nên phép nhớ làm lẫn các hàng chữ số: $11^5 = 161051$.
:::

::: answer chk:bin-central
1. Với $n = 4$: $256/9 \approx 28.4 \le 70 \le 256$.
2. Tỉ số $\binom{9}{k+1}/\binom{9}{k} = (9 - k)/(k + 1)$ lớn hơn 1 khi $k < 4$ và bằng 1 khi $k = 4$. Vậy các số lớn nhất là $\binom{9}{4} = \binom{9}{5} = 126$.
3. $\binom{8}{4} = 4^4 \cdot \frac12 \cdot \frac34 \cdot \frac56 \cdot \frac78 = 256 \cdot \frac{105}{384} = 70$.
:::

::: answer chk:bin-paths
1. Theo @eq:bin-paths-count, $\binom{3 + 3}{3} = 20$.
2. Ở đây $t = 2$, nên $\sigma(3, 0) = (0 - 2, 3 + 2) = (-2, 5)$.
3. $\frac{5 - 3}{5 + 3}\binom{8}{5} = \frac{2}{8} \cdot 56 = 14$.
:::

::: answer chk:bin-mod-p
1. Chữ số nhị phân cuối cùng của 37 là 1, còn của 100 là 0. Vậy theo định lý Lucas với $p = 2$, $\binom{100}{37}$ là số chẵn.
2. Trong hệ nhị phân $31 = 11111$, nên hàng 31 có $2^5 = 32$ số lẻ: mọi số của nó. $32 = 100000$, nên hàng 32 có $2^1 = 2$ số lẻ, ở hai đầu.
3. $14 = 112_3$ và $5 = 012_3$, nên $\binom{14}{5} \equiv \binom{1}{0}\binom{1}{1}\binom{2}{2} = 1 \pmod{3}$. Thật vậy, $\binom{14}{5} = 2002 = 3 \cdot 667 + 1$.
:::

## Bài tập

::: solution exr:bin-evaluate-sums
1. $2^9 = 512$ theo @cor:bin-row-sum.
2. $\binom{11}{3} = 165$ theo @thm:hockey-stick.
3. $6 \cdot 2^5 = 192$ theo @eq:bin-first-moment.
4. $(1 + 3)^5 = 1024$ theo @prop:bin-expansion với $x = 3$.
5. $(-1)^4\binom{9}{4} = 126$ theo @prop:bin-partial-alternating. Kiểm tra: $1 - 10 + 45 - 120 + 210 = 126$.
:::

::: solution exr:bin-row-small
1. Các hàng là $1$; $1, 1$; $1, 2, 1$; $1, 3, 3, 1$; $1, 4, 6, 4, 1$; $1, 5, 10, 10, 5, 1$; $1, 6, 15, 20, 15, 6, 1$; $1, 7, 21, 35, 35, 21, 7, 1$; $1, 8, 28, 56, 70, 56, 28, 8, 1$.
2. Hàng 8 đọc từ hai đầu đều như nhau. Tổng của nó là $2 (1 + 8 + 28 + 56) + 70 = 256$. Tổng đan dấu của nó là $2 (1 - 8 + 28 - 56) + 70 = 0$. Tổng bình phương các số của hàng 4 là $1 + 16 + 36 + 16 + 1 = 70 = \binom{8}{4}$.
3. Hàng 7 có hai số lớn nhất là $\binom{7}{3} = \binom{7}{4} = 35$, tại $k = 3 = (7 - 1)/2$ và $k = 4$. Hàng 8 có một số lớn nhất duy nhất là $\binom{8}{4} = 70$, ở chính giữa.
:::

::: solution exr:bin-lucas-small
1. $\binom{12}{k}$ lẻ khi và chỉ khi các chữ số nhị phân 1 của $k$ nằm trong số các vị trí của các chữ số 1 của $1100$, nên $k \in \{0, 4, 8, 12\}$. Các số đó là $1, 495, 495, 1$.
2. $20 = 202_3$ và $7 = 021_3$. Chữ số ở giữa của 7 là 2, còn của 20 là 0, nên $\binom{20}{7} \equiv 0 \pmod{3}$.
3. $30 = 110_5$ và $12 = 022_5$. Chữ số ở giữa của 12 là 2, lớn hơn chữ số 1 của 30, nên $\binom{30}{12} \equiv 0 \pmod{5}$. Thật vậy, $86\,493\,225$ có chữ số tận cùng là 5.
:::

::: solution exr:bin-vandermonde-two-ways
1. Theo @prop:bin-expansion, $(1+x)^m (1+x)^n = \bigl(\sum_i \binom{m}{i} x^i\bigr)\bigl(\sum_l \binom{n}{l} x^l\bigr)$. Hệ số của $x^k$ trong tích này gom các cặp $(i, l)$ với $i + l = k$, nên nó bằng $\sum_j \binom{m}{j}\binom{n}{k-j}$. Hệ số của $x^k$ trong $(1 + x)^{m+n}$ là $\binom{m+n}{k}$. Hai đa thức bằng nhau thì có các hệ số bằng nhau.
2. Cả hai vế cùng đếm các đường đi trên lưới từ $(0, 0)$ tới $(k, m + n - k)$. Mỗi đường đi như thế cắt đường thẳng $x + y = m$ tại đúng một điểm $(j, m - j)$, sau $m$ bước. Nó tới điểm đó theo $\binom{m}{j}$ cách, rồi đi thêm $n$ bước, trong đó có $k - j$ bước E, theo $\binom{n}{k-j}$ cách. Tổng số đường đi là $\binom{m+n}{k}$.
3. Theo tính đối xứng, $\binom{n}{j} = \binom{n}{n-j}$, nên tổng bằng $\sum_j \binom{m}{j}\binom{n}{n-j} = \binom{m+n}{n} = \binom{m+n}{m}$ theo @thm:vandermonde với $k = n$.
:::

::: solution exr:bin-sum-squares
1. Mỗi đường đi từ $(0, 0)$ tới $(n, n)$ gặp đường thẳng $x + y = n$ tại đúng một điểm $(j, n - j)$, sau $n$ bước. Có $\binom{n}{j}$ đường đi từ $(0, 0)$ tới $(j, n - j)$, và $\binom{n}{n - j} = \binom{n}{j}$ đường đi từ đó tới $(n, n)$. Vậy $\binom{2n}{n} = \sum_j \binom{n}{j}^2$.
2. Đặt $S = \sum_j j \binom{n}{j}^2$. Thay $j$ bởi $n - j$: theo tính đối xứng, $S = \sum_j (n - j)\binom{n}{j}^2$. Cộng hai dạng lại: $2S = n \sum_j \binom{n}{j}^2 = n \binom{2n}{n}$.
:::

::: solution exr:bin-absorption
1. $\frac{1}{k+1}\binom{n}{k} = \frac{n!}{(k+1)!\,(n-k)!} = \frac{1}{n+1} \cdot \frac{(n+1)!}{(k+1)!\,(n-k)!} = \frac{1}{n+1}\binom{n+1}{k+1}$.
2. Lấy tổng phần 1 theo $k$: $\frac{1}{n+1}\sum_{k=0}^{n}\binom{n+1}{k+1} = \frac{1}{n+1}\bigl(2^{n+1} - \binom{n+1}{0}\bigr) = \frac{2^{n+1} - 1}{n+1}$.
3. $\int_0^1 (1+x)^n \, dx = \frac{2^{n+1} - 1}{n + 1}$, và $\int_0^1 \sum_k \binom{n}{k} x^k \, dx = \sum_k \binom{n}{k}\frac{1}{k+1}$.
:::

::: solution exr:bin-hockey-algebra
1. Với $n = k$, cả hai vế đều bằng 1. Nếu đẳng thức đúng với $n$ thì $\sum_{j=k}^{n+1}\binom{j}{k} = \binom{n+1}{k+1} + \binom{n+1}{k} = \binom{n+2}{k+1}$ theo quy tắc Pascal.
2. Theo tính đối xứng, $\binom{n+j}{j} = \binom{n+j}{n}$, nên tổng bằng $\sum_{i=n}^{n+k}\binom{i}{n} = \binom{n+k+1}{n+1} = \binom{n+k+1}{k}$, theo đẳng thức gậy khúc côn cầu thứ nhất và tính đối xứng. Trong tam giác, tổng này chạy xuống theo đường chéo kia, bắt đầu từ $\binom{n}{0}$ ở cạnh trái, và kết thúc ở phía trên bên phải của $\binom{n+k+1}{k}$; nó là ảnh đối xứng của chiếc gậy thứ nhất.
3. $j(j+1)(j+2) = 6\binom{j+2}{3}$, nên tổng bằng $6\sum_{i=3}^{n+2}\binom{i}{3} = 6\binom{n+3}{4} = \frac{n(n+1)(n+2)(n+3)}{4}$.
:::

::: solution exr:bin-even-subsets
1. Cho ứng một tập con chẵn $S$ của $[n]$ với $S \setminus \{n\}$, một tập con của $[n-1]$. Ánh xạ ngược biến $T \subseteq [n-1]$ thành $T$ nếu $\lvert T \rvert$ chẵn và thành $T \cup \{n\}$ nếu nó lẻ. Vậy có $2^{n-1}$ tập con chẵn, và số các tập đó là $\sum_j \binom{n}{2j}$.
2. Vì $i^{2j} = (-1)^j$ và $i^{2j+1} = (-1)^j i$ nên phần thực của $(1 + i)^n = \sum_k \binom{n}{k} i^k$ là $\binom{n}{0} - \binom{n}{2} + \binom{n}{4} - \dots$. Ta có $(1+i)^2 = 2i$, nên $(1+i)^4 = -4$ và $(1+i)^8 = 16$. Kiểm tra: $1 - 6 + 1 = -4$ và $1 - 28 + 70 - 28 + 1 = 16$.
:::

::: solution exr:bin-chains
1. Một xích cực đại thêm một phần tử ở mỗi bước. Bước đầu tiên có $n$ lựa chọn, bước tiếp theo có $n - 1$, và cứ thế, nên theo quy tắc nhân có $n!$ xích. Xích ứng với hoán vị liệt kê các phần tử theo thứ tự chúng được thêm vào.
2. Một xích đi qua $S$ thêm $k$ phần tử của $S$ trước, theo một trong $k!$ thứ tự, rồi thêm $n - k$ phần tử còn lại, theo một trong $(n-k)!$ thứ tự.
3. Mỗi xích trong $n!$ xích có đúng một tập con $k$ phần tử nằm trên nó. Mỗi tập con $k$ phần tử trong $\binom{n}{k}$ tập nằm trên $k!\,(n-k)!$ xích. Vậy $n! = \binom{n}{k}\,k!\,(n-k)!$.
:::

::: solution exr:bin-catalan-paths
1. Các từ là EEENNN, EENENN, EENNEN, ENEENN và ENENEN. @cor:bin-paths-below cho $\frac{1}{4}\binom{6}{3} = 5$.
2. $\frac{5 - 3 + 1}{6}\binom{8}{3} = \frac{3}{6} \cdot 56 = 28$.
3. $\binom{2n}{n+1} = \frac{n}{n+1}\binom{2n}{n}$ theo @prop:bin-unimodal với $k = n$, nên $\binom{2n}{n} - \binom{2n}{n+1} = \frac{1}{n+1}\binom{2n}{n}$. Hiệu của hai số nguyên là một số nguyên.
:::

::: solution exr:bin-odd-entries
1. Trong hệ nhị phân $13 = 1101$, nên $k$ có thể dùng các vị trí có giá trị 8, 4 và 1: $k \in \{0, 1, 4, 5, 8, 9, 12, 13\}$, gồm tám giá trị, tức $2^3$.
2. Theo @cor:bin-odd-entries, cả $n + 1$ số đều lẻ khi và chỉ khi $2^{s(n)} = n + 1$. Cho $n \ge 1$ có $b$ chữ số nhị phân, khi đó $2^{b-1} \le n < 2^b$ và $s(n) \le b$. Nếu $2^{s(n)} = n + 1 > 2^{b-1}$ thì $s(n) = b$: mọi chữ số đều là 1, và $n = 2^b - 1$. Ngược lại, $n = 2^b - 1$ có $s(n) = b$ và $2^b = n + 1$. Trường hợp $n = 0 = 2^0 - 1$ cũng đúng.
3. Quy nạp theo $j$, dùng phần 3 của @prop:pascal-mod-2: các hàng $2^j$ đến $2^{j+1} - 1$ chứa hai bản sao của các hàng 0 đến $2^j - 1$, nên số các số lẻ tăng gấp ba, từ $3^j$ lên $3^{j+1}$. Các hàng này chứa tất cả $2^j(2^j + 1)/2$ số, nên tỉ lệ các số lẻ là $2 \cdot 3^j / (2^j (2^j + 1))$, nhỏ hơn $2 (3/4)^j$ và dần tới 0.
:::

::: solution exr:bin-pascal-image
Hàm `Art` của `examples/D1/binomial` in tam giác bằng `#` và `.`, và phép kiểm thử của nó in các hàng 0 đến 7 theo môđun 2.

1. Hình vẽ với $p = 2$ chính là @fig:sierpinski-pascal.
2. Với $p = 3$, các hàng 0 đến 8 chứa sáu bản sao của các hàng 0 đến 2, xếp thành ba tầng: một bản sao ở trên cùng, hai bản sao ở dưới nó, ba bản sao ở dưới cùng, với các tam giác trống xen giữa. Các hàng 0 đến 26 chứa sáu bản sao của các hàng 0 đến 8 theo cùng cách sắp xếp, và cứ thế tiếp tục. Theo định lý Lucas, $\binom{n}{k} \not\equiv 0$ khi và chỉ khi mỗi chữ số trong cơ số 3 của $k$ không vượt quá chữ số tương ứng của $n$. Các hàng $3^j a + r$ với $a \in \{0, 1, 2\}$ và $r < 3^j$ nhận thừa số $\binom{a}{b}$ ứng với chữ số đầu, nên chúng lặp lại $3^j$ hàng đầu tiên $a + 1$ lần.
3. Các số đếm được là 6, 36, 216, 1296, nên công thức là $6^j$. Chứng minh: theo định lý Lucas, các cặp $(n, k)$ với $n < 3^j$ và $\binom{n}{k} \not\equiv 0$ là các cặp có chữ số thỏa mãn $k_i \le n_i$ tại mỗi vị trí trong $j$ vị trí. Mỗi vị trí có $1 + 2 + 3 = 6$ cặp $(n_i, k_i)$ với $k_i \le n_i \le 2$, và các vị trí được chọn độc lập, nên có $6^j$ cặp như thế.
:::

::: solution exr:bin-lean
```lean
import Mathlib

open Finset

theorem vandermonde (m n k : ℕ) :
    (m + n).choose k = ∑ ij ∈ antidiagonal k, m.choose ij.1 * n.choose ij.2 :=
  Nat.add_choose_eq m n k

theorem four_pow_le (n : ℕ) (hn : 0 < n) : 4 ^ n ≤ 2 * n * (2 * n).choose n := by
  rw [← Nat.centralBinom_eq_two_mul_choose]
  exact Nat.four_pow_le_two_mul_self_mul_centralBinom n hn
```
3. Chặn của phần 2 nói rằng $\binom{2n}{n} \ge 4^n/(2n)$. Vì $2n < 2n + 1$ nên chặn này mạnh hơn $4^n/(2n + 1)$. Chặn của @exr:bin-central-sharp còn mạnh hơn nữa.
:::

::: solution exr:bin-ballot
1. Sau $i$ phiếu, đường đi ở tại $(x, y)$, với $x$ phiếu cho $A$ và $y$ phiếu cho $B$. $A$ không bao giờ tụt lại phía sau khi $y \le x$ tại mọi điểm, tức là $y < x + 1$, và vì các tọa độ là số nguyên nên điều này có nghĩa là không có điểm nào nằm trên hoặc phía trên đường thẳng $y = x + 1$. Một đường đi lên phía trên đường thẳng thì phải chạm nó, vì $y - x$ thay đổi 1 đơn vị ở mỗi bước.
2. Các điểm $(0, 0)$ và $(a, b)$ nằm phía dưới $y = x + 1$, vì $b \le a$. Ảnh đối xứng của $(0, 0)$ là $(-1, 1)$. Theo @thm:reflection-principle và @eq:bin-paths-count, số đường đi chạm đường thẳng là $\binom{a+b}{a+1}$, nên số đường đi tốt là $\binom{a+b}{a} - \binom{a+b}{a+1} = \bigl(1 - \frac{b}{a+1}\bigr)\binom{a+b}{a} = \frac{a - b + 1}{a+1}\binom{a+b}{a}$.
3. Một thứ tự trong đó $A$ dẫn trước hẳn phải bắt đầu bằng một phiếu cho $A$. Bỏ phiếu đó đi. Sau thêm $i$ phiếu nữa, trong cách đếm cũ $A$ có $x + 1 > y$ phiếu, trong đó $x$ và $y$ là số phiếu trong cách đếm mới; tức là $x \ge y$. Vậy phần còn lại là một thứ tự của $a - 1$ và $b$ phiếu trong đó $A$ không bao giờ tụt lại phía sau, và phép tương ứng này là một song ánh. Theo phần 2 với $a - 1 \ge b$, số thứ tự là $\frac{a - b}{a}\binom{a+b-1}{a-1} = \frac{a - b}{a} \cdot \frac{a}{a+b}\binom{a+b}{a} = \frac{a-b}{a+b}\binom{a+b}{a}$.
4. $\frac{6 - 4 + 1}{7} = \frac{3}{7}$, tức là 90 trong 210 thứ tự.
:::

::: solution exr:bin-central-sharp
1. $P_n^2 = \prod_k \frac{(2k-1)^2}{(2k)^2} < \prod_k \frac{(2k-1)^2}{(2k-1)(2k+1)} = \prod_k \frac{2k-1}{2k+1} = \frac{1}{3} \cdot \frac{3}{5} \cdots \frac{2n-1}{2n+1} = \frac{1}{2n+1}$.
2. $P_n^2 = \frac14 \prod_{k=2}^{n} \frac{(2k-1)^2}{(2k)^2} \ge \frac14 \prod_{k=2}^{n} \frac{(2k-2)\,2k}{(2k)^2} = \frac14 \prod_{k=2}^{n} \frac{2k-2}{2k} = \frac14 \cdot \frac{2}{2n} = \frac{1}{4n}$, ở đây các thừa số của tích triệt tiêu liên tiếp. Với $n = 1$ thì có dấu bằng.
3. Lấy căn bậc hai rồi nhân với $4^n$. Với $n = 10$: $165\,794 \le 184\,756 \le 228\,818$.
4. Xác suất đó là $P_n \le 1/\sqrt{2n+1}$, dần tới 0. Ngoài ra $P_n \ge 1/(2\sqrt{n})$, và $\frac{1/(2\sqrt{n})}{1/n^{0.6}} = n^{0.1}/2$ tăng không bị chặn, nên từ một lúc nào đó $P_n$ lớn hơn $1/n^{0.6}$.
:::

::: solution exr:bin-primes-product
1. Mỗi số nguyên tố $p$ với $m + 1 < p \le 2m + 1$ chia hết $(2m+1)!$ nhưng không chia hết thừa số nào của $m!$ hay $(m+1)!$, nên như ở Mục 4, nó chia hết $\binom{2m+1}{m} = \frac{(2m+1)!}{m!\,(m+1)!}$. Khi đó tích của các số nguyên tố khác nhau này cũng chia hết số đó (F1 Chương 9).
2. $\binom{2m+1}{m} = \binom{2m+1}{m+1}$, và cả hai đều là số hạng của hàng $2m + 1$, có tổng bằng $2^{2m+1}$. Vậy $2\binom{2m+1}{m} \le 2^{2m+1}$.
3. Với $x = 1$ và $x = 2$: $1 < 4$ và $2 < 16$. Với $x \ge 4$ chẵn, $x$ không phải là số nguyên tố, nên $\Pi(x) = \Pi(x - 1) < 4^{x-1} < 4^x$. Với $x = 2m + 1 \ge 3$ lẻ, các số nguyên tố không vượt quá $x$ gồm các số không vượt quá $m + 1$ và các số trong $(m + 1, 2m + 1]$. Vậy $\Pi(x) \le \Pi(m+1)\binom{2m+1}{m} < 4^{m+1} \cdot 4^m = 4^x$, theo giả thiết quy nạp cho $m + 1 < x$.
4. Gọi $N$ là số các số nguyên tố trong $(x/2, x]$. Mỗi số đều lớn hơn $x/2$, và tích của chúng không vượt quá $\Pi(x) < 4^x$. Vậy $(x/2)^N < 4^x$, tức là $N \log_2(x/2) < 2x$.
:::

::: solution exr:bin-lucas
1. Viết $n = \sum_i n_i p^i$. Khi đó $(1 + x)^n = \prod_i \bigl((1+x)^{p^i}\bigr)^{n_i}$, và theo @prop:bin-prime-row, mỗi $(1+x)^{p^i}$ đồng dư với $1 + x^{p^i}$. Phép nhân bảo toàn đồng dư.
2. Theo @prop:bin-expansion, $(1 + x^{p^i})^{n_i} = \sum_{c_i=0}^{n_i}\binom{n_i}{c_i} x^{c_i p^i}$. Khi nhân khai triển tích theo $i$, ta chọn một số hạng $c_i$ từ mỗi thừa số, và được $\prod_i \binom{n_i}{c_i} x^{c_i p^i}$.
3. Số hạng ứng với $(c_0, \dots, c_r)$ là một bội của $x^e$ với $e = \sum_i c_i p^i$. Vì $0 \le c_i \le p - 1$ nên các $c_i$ là các chữ số của $e$ trong cơ số $p$. Hai số có các chữ số trong cơ số $p$ khác nhau thì khác nhau, do biểu diễn theo cơ số $p$ là duy nhất.
4. Theo phần 3, hệ số của $x^k$ ở vế phải đến từ nhiều nhất một cách chọn, đó là cách chọn có $c_i = k_i$ với mọi $i$. Cách chọn đó tồn tại khi $k_i \le n_i$ với mọi $i$, và hệ số của nó là $\prod_i \binom{n_i}{k_i}$. Ở vế trái, hệ số là $\binom{n}{k}$, nên hai hệ số đồng dư theo môđun $p$. Nếu có một $k_i > n_i$ thì không có số hạng nào cho $x^k$, nên $\binom{n}{k} \equiv 0$; điều này khớp với công thức, vì $\binom{n_i}{k_i} = 0$.
5. Các chữ số trong cơ số $p$ của $pn$ là 0 theo sau là các chữ số của $n$, và $pk$ cũng vậy. Định lý Lucas cho $\binom{pn}{pk} \equiv \binom{0}{0}\prod_i\binom{n_i}{k_i} \equiv \binom{n}{k} \pmod{p}$.
:::
