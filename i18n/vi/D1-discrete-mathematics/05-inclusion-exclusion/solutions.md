---
title: Lời giải
source: content/D1-discrete-mathematics/05-inclusion-exclusion/solutions.md
source_hash: "adbda2a5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ie-two-three
1. Theo @prop:ie-two-sets, có $25 + 20 - 10 = 35$ người thích trà hoặc cà phê, nên có $40 - 35 = 5$ người không thích thứ nào.
2. Có 15 bội của 4 và 10 bội của 6. Các bội chung là các bội của 12, và có 5 số như thế. Vậy đáp số là $15 + 10 - 5 = 20$.
3. Theo @eq:ie-three, $\lvert A \cup B \cup C \rvert = 30 - 12 + 2 = 20$.
:::

::: answer chk:ie-general
1. Với $n = 4$, @eq:ie-general là $\lvert U \rvert - \sum_i \lvert A_i \rvert + \sum_{i < j} \lvert A_i \cap A_j \rvert - \sum_{i < j < k} \lvert A_i \cap A_j \cap A_k \rvert + \lvert A_1 \cap A_2 \cap A_3 \cap A_4 \rvert$. Nó có $1 + 4 + 6 + 4 + 1 = 16 = 2^4$ số hạng.
2. Gọi $A_i$ là tập các từ không chứa chữ cái $i$. Khi đó $\lvert A_J \rvert = (3 - \lvert J \rvert)^4$, và @cor:ie-symmetric cho $3^4 - 3 \cdot 2^4 + 3 \cdot 1^4 - 0 = 81 - 48 + 3 = 36$.
3. Nó thuộc $A_J$ với mỗi tập con $J$ trong $2^5 = 32$ tập con của tập 5 tính chất của nó. Các đóng góp của nó cộng lại bằng $(1 - 1)^5 = 0$.
:::

::: answer chk:ie-derangements
1. 231 và 312.
2. $D_7 = 7 \cdot D_6 - 1 = 7 \cdot 265 - 1 = 1854$, khớp với bảng.
3. Theo @ex:ie-fixed-points, có $\binom{5}{2} D_3 = 10 \cdot 2 = 20$ hoán vị như thế.
:::

::: answer chk:ie-surjections
1. $\operatorname{Sur}(4, 2) = 2^4 - 2 \cdot 1^4 + 0 = 14$. Đếm trực tiếp: trong $2^4 = 16$ hàm từ $[4]$ tới $[2]$, chỉ có hai hàm hằng không phải là toàn ánh.
2. $\operatorname{Sur}(5, 3) = 3^5 - 3 \cdot 2^5 + 3 \cdot 1^5 - 0 = 243 - 96 + 3 = 150$, và $S(5, 3) = 150 / 3! = 25$.
3. Một cách chia thành các đội có tên là một toàn ánh từ tập 5 người lên tập 3 tên, nên có $\operatorname{Sur}(5, 3) = 150$ cách.
:::

::: answer chk:ie-totient
1. $\varphi(36) = 36 \cdot \frac12 \cdot \frac23 = 12$, $\varphi(49) = 49 \cdot \frac67 = 42$, và $\varphi(210) = 210 \cdot \frac12 \cdot \frac23 \cdot \frac45 \cdot \frac67 = 48$.
2. Một số $n$ như thế có một ước $d$ với $1 < d < n$. Khi đó $d$ và $n$ là hai số trong $[n]$ không nguyên tố cùng nhau với $n$, nên $\varphi(n) \le n - 2$. Với $n = 4$, dấu bằng xảy ra.
3. Phân số $m/60$ tối giản khi và chỉ khi $\gcd(m, 60) = 1$, nên có $\varphi(60) = 60 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 16$ phân số như thế.
:::

::: answer chk:ie-bonferroni
1. Trong @ex:ie-none-of-three, $S_0 = 100$, $S_1 = 103$, $S_2 = 32$ và $S_3 = 3$. Với $t = 1$, cận là $100 - 103 = -3 \le 26$, và với $t = 2$, cận là $-3 + 32 = 29 \ge 26$.
2. Với các hoán vị không điểm bất động, $S_j = \binom{5}{j} (5 - j)! = 5!/j!$, nên các tổng riêng phần chia cho $5!$ là $\sum_{j \le t} (-1)^j / j!$. Với $t = 2$, giá trị này là $1 - 1 + \frac12 = \frac12$, một cận trên, và với $t = 3$, nó là $\frac12 - \frac16 = \frac13$, một cận dưới. Thật vậy, $\frac13 < \frac{44}{120} < \frac12$.
3. Với mọi $t \ge 2$. Sai số trong chứng minh của @thm:bonferroni là một tổng các số $\binom{m(x) - 1}{t}$ với $1 \le m(x) \le 2$, và các số này bằng 0 khi $t \ge 2$.
:::

## Bài tập

::: solution exr:ie-survey
1. Theo @prop:ie-two-sets, có $28 + 20 - 12 = 36$ người uống cà phê hoặc trà, nên có $50 - 36 = 14$ người không uống thứ nào.
2. $28 - 12 = 16$.
3. Số người uống cà phê nhưng không uống trà, 16, cộng với số người uống trà nhưng không uống cà phê, $20 - 12 = 8$, cho 24.
:::

::: solution exr:ie-divisible-120
1. Có 60, 40 và 24 bội của 2, 3 và 5; 20, 12 và 8 bội của 6, 10 và 15; và 4 bội của 30. Theo @eq:ie-three, đáp số là $(60 + 40 + 24) - (20 + 12 + 8) + 4 = 88$.
2. Có 30 bội của 4 và 20 bội của 6. Các bội chung là các bội của 12, và có 10 số như thế. Vậy đáp số là $30 + 20 - 10 = 40$.
3. Có 20, 12 và 8 bội của 6, 10 và 15. Bội chung nhỏ nhất của hai số bất kỳ trong 6, 10 và 15 là 30, và bội chung nhỏ nhất của cả ba số cũng là 30. Vậy mỗi giao là tập gồm 4 bội của 30, và số đếm là $(20 + 12 + 8) - (4 + 4 + 4) + 4 = 32$.
:::

::: solution exr:ie-small-derangements
1. Chọn điểm bất động, rồi xếp ba phần tử còn lại sao cho không phần tử nào đứng yên: 1342, 1423, 3241, 4213, 2431, 4132, 2314 và 3124. Có $8 = 4 \cdot D_3$ hoán vị, như trong @ex:ie-fixed-points.
2. $D_9 = 9 \cdot 14833 - 1 = 133496$ và $D_{10} = 10 \cdot 133496 + 1 = 1334961$, khớp với kết quả in ra của chương trình.
3. $D_5 = 120 - 120 + 60 - 20 + 5 - 1 = 44$.
:::

::: solution exr:ie-totient-values
- $45 = 3^2 \cdot 5$, nên $\varphi(45) = 45 \cdot \frac23 \cdot \frac45 = 24$.
- 97 là một số nguyên tố, nên $\varphi(97) = 96$.
- $360 = 2^3 \cdot 3^2 \cdot 5$, nên $\varphi(360) = 360 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 96$.
- $\varphi(1001) = 1001 \cdot \frac67 \cdot \frac{10}{11} \cdot \frac{12}{13} = 6 \cdot 10 \cdot 12 = 720$.
- $1024 = 2^{10}$, nên $\varphi(1024) = 512$.
:::

::: solution exr:ie-none-of-235
Gọi $A$, $B$, $C$ lần lượt là tập các bội của 2, 3 và 5 trong $[1000]$. Khi đó $\lvert A \rvert = 500$, $\lvert B \rvert = 333$, $\lvert C \rvert = 200$, $\lvert A \cap B \rvert = 166$, $\lvert A \cap C \rvert = 100$, $\lvert B \cap C \rvert = 66$ và $\lvert A \cap B \cap C \rvert = 33$.

1. $\lvert A \cup B \cup C \rvert = 1033 - 332 + 33 = 734$, nên đáp số là $1000 - 734 = 266$. Đây là số đếm của chương trình ở Mục 2.
2. $\lvert A \cup B \rvert = 500 + 333 - 166 = 667$. Các số của $A \cup B$ chia hết cho 5 tạo thành tập $(A \cap C) \cup (B \cap C)$, tập này có $100 + 66 - 33 = 133$ phần tử. Vậy đáp số là $667 - 133 = 534$.
3. Có $500 - 166 - 100 + 33 = 267$ số chỉ thuộc $A$. Tương tự, có $333 - 166 - 66 + 33 = 134$ số chỉ thuộc $B$, và $200 - 100 - 66 + 33 = 67$ số chỉ thuộc $C$. Tổng cộng là $267 + 134 + 67 = 468$.
:::

::: solution exr:ie-derangement-recurrence
Gọi $\sigma$ là một hoán vị không điểm bất động của $[n]$ và $i = \sigma(n)$. Khi đó $i \ne n$, nên có $n - 1$ cách chọn $i$. Cố định $i$.

Nếu $\sigma(i) = n$ thì $\sigma$ đổi chỗ $i$ và $n$, và nó là một hoán vị không điểm bất động của $n - 2$ phần tử còn lại. Mỗi hoán vị không điểm bất động của các phần tử đó cho một $\sigma$ như vậy, nên trường hợp này có $D_{n-2}$ hoán vị.

Nếu $\sigma(i) \ne n$, đặt $k = \sigma^{-1}(n)$, khi đó $k \ne i$ và $k \ne n$. Định nghĩa $\tau$ trên $[n-1]$ bởi $\tau(k) = i$ và $\tau(j) = \sigma(j)$ với $j \ne k$. Khi đó $\tau$ là một song ánh của $[n-1]$: giá trị $n$ của $\sigma$ trên $[n-1]$ được thay bằng giá trị $i$, giá trị mà $\sigma$ chỉ nhận tại $n$. Nó không có điểm bất động, vì $\tau(k) = i \ne k$. Ngược lại, từ một hoán vị không điểm bất động $\tau$ của $[n-1]$, ta lấy lại được $\sigma$: đặt $k = \tau^{-1}(i)$, rồi đặt $\sigma(k) = n$, $\sigma(n) = i$ và $\sigma(j) = \tau(j)$ trong các trường hợp còn lại. Khi đó $\sigma(i) = \tau(i) \ne n$. Vậy trường hợp này có $D_{n-1}$ hoán vị.

Lấy tổng theo $n - 1$ cách chọn $i$, ta được $D_n = (n - 1)(D_{n-1} + D_{n-2})$. Chẳng hạn, $D_5 = 4 (9 + 2) = 44$.
:::

::: solution exr:ie-secret-santa
1. Các kết quả rút thăm là $6! = 720$ hoán vị, và không ai rút được tên mình đúng ở các hoán vị không điểm bất động. Xác suất là $D_6 / 6! = 265/720 \approx 0.368$.
2. Theo @ex:ie-fixed-points, có $6 D_5 = 264$ hoán vị có đúng một điểm bất động. Xác suất là $264/720 \approx 0.367$.
3. Hai xác suất là $D_n / n!$ và $n D_{n-1} / n!$. Theo @prop:ie-derangement-step, $D_n - n D_{n-1} = (-1)^n$, nên hai xác suất chênh nhau $1/n!$. Xác suất thứ nhất lớn hơn khi $n$ chẵn.
:::

::: solution exr:ie-digit-strings
1. Như trong @ex:ie-digits, với $A_i$ là tập các xâu không chứa chữ số $i$: $10^6 - 3 \cdot 9^6 + 3 \cdot 8^6 - 7^6 = 1\,000\,000 - 1\,594\,323 + 786\,432 - 117\,649 = 74\,460$.
2. Các xâu không chứa chữ số nào trong ba chữ số đó chỉ dùng 7 chữ số còn lại, nên có $10^6 - 7^6 = 882\,351$ xâu chứa ít nhất một trong ba chữ số.
:::

::: solution exr:ie-surjection-small
1. $\operatorname{Sur}(7, 3) = 3^7 - 3 \cdot 2^7 + 3 \cdot 1^7 - 0 = 2187 - 384 + 3 = 1806$.
2. Kích thước 5, 1, 1: chọn khối 5 phần tử, theo $\binom{7}{5} = 21$ cách. Kích thước 4, 2, 1: $\frac{7!}{4! \, 2! \, 1!} = 105$, vì các khối có kích thước khác nhau. Kích thước 3, 3, 1: $\frac{7!}{3! \, 3! \, 1!} = 140$ cách chọn có thứ tự, và hai khối kích thước 3 có thể đổi chỗ cho nhau, nên có 70. Kích thước 3, 2, 2: $\frac{7!}{3! \, 2! \, 2!} / 2 = 105$. Tổng là $21 + 105 + 70 + 105 = 301$, và $1806 / 6 = 301$.
3. Một cách giao việc là một toàn ánh từ tập 7 công việc lên tập 4 người thợ, nên có $\operatorname{Sur}(7, 4) = 4^7 - 4 \cdot 3^7 + 6 \cdot 2^7 - 4 = 16384 - 8748 + 768 - 4 = 8400$ cách.
:::

::: solution exr:ie-derangements-compute
Các phép kiểm thử của `examples/D1/sieve` làm phần 1 bằng Go: chúng liệt kê mọi hoán vị của $[n]$ với $n \le 9$, đếm các hoán vị không có điểm bất động, và so sánh với `Derangements`. Để đếm theo số điểm bất động $k$, hãy dùng một mảng gồm $n + 1$ bộ đếm và, với mỗi hoán vị, cộng 1 vào bộ đếm của $k$. Với $n = 5$, các số đếm ứng với $k = 0, \dots, 5$ là 44, 45, 20, 10, 0 và 1, chính là các số $\binom{5}{k} D_{5-k}$ của @ex:ie-fixed-points.

Tính trung bình, chương trình làm một lượng công việc không đổi cho mỗi hoán vị, nên thời gian chạy tăng như $n!$. Đi từ $n = 9$ lên $n = 11$ làm thời gian tăng gấp $10 \cdot 11 = 110$ lần. Công thức chỉ cần $n$ bước.
:::

::: solution exr:ie-totient-lean
Sau đây là một cách chứng minh.

```lean
import Mathlib

example : Nat.totient 8 = 4 := by
  simpa using Nat.totient_prime_pow Nat.prime_two (show 0 < 3 by norm_num)

example (p a : ℕ) (hp : p.Prime) (ha : 1 ≤ a) :
    Nat.totient (p ^ a) = p ^ a - p ^ (a - 1) := by
  rw [Nat.totient_prime_pow hp ha, Nat.mul_sub_one, pow_sub_one_mul (by omega : a ≠ 0)]
```

Trong chứng minh thứ nhất, bổ đề cho `φ (2 ^ 3) = 2 ^ (3 - 1) * (2 - 1)`, và `simpa` tính cả hai vế thành `φ 8 = 4`. Trong chứng minh thứ hai, các phép viết lại biến `p ^ (a - 1) * (p - 1)` thành `p ^ (a - 1) * p - p ^ (a - 1)` rồi thành `p ^ a - p ^ (a - 1)`.
:::

::: solution exr:ie-exactly-k
1. Gợi ý: một phần tử có $m$ tính chất thuộc $\binom{m}{j}$ tập $A_J$ với $\lvert J \rvert = j$. Vậy nó đóng góp $\sum_j (-1)^{j-k} \binom{j}{k} \binom{m}{j} = \binom{m}{k} \sum_{i} (-1)^i \binom{m-k}{i}$ vào vế phải, với $i = j - k$. Số này bằng $\binom{m}{k} (1 - 1)^{m-k}$, tức là bằng 1 khi $m = k$ và bằng 0 trong các trường hợp còn lại.
2. Ở đây $S_j = \binom{n}{j} (n - j)! = n!/j!$. Khi đó $N_k = \sum_{j \ge k} (-1)^{j-k} \frac{j!}{k! \, (j-k)!} \cdot \frac{n!}{j!} = \frac{n!}{k!} \sum_{i=0}^{n-k} \frac{(-1)^i}{i!}$, và theo @eq:ie-derangements, số này bằng $\frac{n!}{k! \, (n-k)!} D_{n-k} = \binom{n}{k} D_{n-k}$.
:::

::: solution exr:ie-surjection-formula
1. Gợi ý: một hàm có ảnh gồm $j$ phần tử ứng với một cách chọn ảnh, theo $\binom{k}{j}$ cách, cùng một toàn ánh lên ảnh đó.
2. $\operatorname{Sur}(n, 0) = 0$ với $n \ge 1$ và $\operatorname{Sur}(n, 1) = 1$. Khi đó $2^n = 2 + \operatorname{Sur}(n, 2)$ cho $\operatorname{Sur}(n, 2) = 2^n - 2$, và $3^n = 3 + 3 (2^n - 2) + \operatorname{Sur}(n, 3)$ cho $\operatorname{Sur}(n, 3) = 3^n - 3 \cdot 2^n + 3$.
3. Gợi ý: $n$ phần tử chia vào $n - 1$ khối khác rỗng thì chỉ có đúng một khối gồm hai phần tử, và cặp đó xác định phân hoạch. Với $n = 4$, $\operatorname{Sur}(4, 3) / 3! = 36/6 = 6 = \binom{4}{2}$.
:::

::: solution exr:ie-totient-product
1. Gợi ý: khi $\gcd(m, n) = 1$, các ước nguyên tố của $mn$ gồm các ước nguyên tố của $m$ và các ước nguyên tố của $n$, và không có số nguyên tố nào thuộc cả hai danh sách. Vậy tích trong @eq:ie-totient tách thành một tích cho $m$ và một tích cho $n$. Nếu một số nguyên tố $p$ chia hết cả $m$ lẫn $n$ thì thừa số $1 - 1/p$ xuất hiện một lần trong $\varphi(mn)$ nhưng hai lần trong $\varphi(m) \varphi(n)$.
2. Gợi ý: các số $m \in [n]$ với $\gcd(m, n) = d$ là các số $m = d m'$ với $m' \in [n/d]$ và $\gcd(m', n/d) = 1$. Vậy có $\varphi(n/d)$ số như thế, và khi $d$ chạy qua các ước của $n$ thì $n/d$ cũng vậy.
3. Các ước của 30 là 1, 2, 3, 5, 6, 10, 15 và 30, và $1 + 1 + 2 + 4 + 2 + 4 + 8 + 8 = 30$.
:::

::: solution exr:ie-no-successions
1. Gợi ý: trong một hoán vị thuộc $A_J$, mỗi $i \in J$ được dán liền với $i + 1$. Các đoạn số được dán liền tạo thành $n - \lvert J \rvert$ khối, và các hoán vị thuộc $A_J$ là các cách sắp thứ tự những khối này.
2. Theo @cor:ie-symmetric, đáp số là $\sum_j (-1)^j \binom{n-1}{j} (n - j)!$. Với $n = 4$: $24 - 3 \cdot 6 + 3 \cdot 2 - 1 = 11$. Với $n = 5$: $120 - 4 \cdot 24 + 6 \cdot 6 - 4 \cdot 2 + 1 = 53$.
:::

::: solution exr:ie-union-bounds
1. Gợi ý: $\lvert B \cup A_{n+1} \rvert \le \lvert B \rvert + \lvert A_{n+1} \rvert$ với $B = A_1 \cup \dots \cup A_n$.
2. Gợi ý: viết $\lvert B \cup A_{n+1} \rvert = \lvert B \rvert + \lvert A_{n+1} \rvert - \lvert B \cap A_{n+1} \rvert$. Dùng giả thiết quy nạp cho $\lvert B \rvert$, và phần 1 cho $B \cap A_{n+1} = \bigcup_{i \le n} (A_i \cap A_{n+1})$.
3. Gợi ý: một phần tử thuộc $m$ trong các tập đóng góp $m - \binom{m}{2}$ vào cận, và số này bằng 1 với $m = 1, 2$ và bằng 0 với $m = 3$. Bốn bản sao của tập $\{1\}$ cho $4 - 6 = -2$.
:::

::: solution exr:ie-menage
1. Gợi ý: khi những người phụ nữ đã ngồi, $n$ ghế trống được xác định. Đánh số những người phụ nữ $1, \dots, n$ quanh bàn sao cho hai ghế trống ở hai bên người phụ nữ $i$ là các ghế $i$ và $i + 1$ dành cho nam. Chồng của người phụ nữ $i$ không được ngồi ở ghế nào trong hai ghế đó.
2. Gợi ý: trên một đường thẳng gồm $r$ điểm, có $\binom{r - k}{k}$ cách chọn $k$ cặp điểm kề nhau rời nhau: thu mỗi cặp lại thành một điểm. Trên đường tròn, xét riêng hai trường hợp theo cặp $\{2n, 1\}$ có được dùng hay không, rồi cộng lại: $\binom{2n - k}{k} + \binom{2n - k - 1}{k - 1} = \frac{2n}{2n - k} \binom{2n - k}{k}$.
3. Gợi ý: có $2n$ điều kiện bị cấm $\sigma(i) = i$ và $\sigma(i) = i + 1$. Đặt chúng quanh một đường tròn theo thứ tự $\sigma(1) = 1$, $\sigma(1) = 2$, $\sigma(2) = 2$, $\sigma(2) = 3$, và cứ thế. Hai điều kiện kề nhau trên đường tròn này không thể cùng đúng, và một tập gồm $k$ điều kiện, không có hai điều kiện nào kề nhau, đúng với $(n - k)!$ hoán vị. Các tập như thế tương ứng với các tập gồm $k$ cặp điểm kề nhau rời nhau ở phần 2, bằng cách nối mỗi điểm được chọn với điểm kế tiếp. Sau đó dùng @thm:inclusion-exclusion. Các giá trị là $U_3 = 1$, $U_4 = 2$, $U_5 = 13$, và $M_4 = 2 \cdot 4! \cdot 2 = 96$.
:::
