---
title: Bài tập
source: content/D1-discrete-mathematics/05-inclusion-exclusion/exercises.md
source_hash: "cde5a8eb"
translator: agent
reviewed_by: ""
---

::: exercise exr:ie-survey {level=1}
Trong một cuộc khảo sát 50 người, 28 người uống cà phê, 20 người uống trà và 12 người uống cả hai.

1. Có bao nhiêu người không uống thứ nào?
2. Có bao nhiêu người uống cà phê nhưng không uống trà?
3. Có bao nhiêu người uống đúng một trong hai thứ?
:::

::: exercise exr:ie-divisible-120 {level=1}
Trong các số $1, \dots, 120$:

1. Có bao nhiêu số chia hết cho 2, 3 hoặc 5?
2. Có bao nhiêu số chia hết cho 4 hoặc 6?
3. Có bao nhiêu số chia hết cho 6, 10 hoặc 15? (Hãy tìm từng giao trước, như trong @pit:ie-intersections.)
:::

::: exercise exr:ie-small-derangements {level=1}
1. Liệt kê các hoán vị của $[4]$ có đúng một điểm bất động, và kiểm tra rằng có $4 D_3$ hoán vị như thế.
2. Tính $D_9$ và $D_{10}$ bằng @prop:ie-derangement-step, bắt đầu từ $D_8 = 14833$.
3. Kiểm tra $D_5$ bằng @eq:ie-derangements.
:::

::: exercise exr:ie-totient-values {level=1}
Tính $\varphi(45)$, $\varphi(97)$, $\varphi(360)$, $\varphi(1001)$ và $\varphi(1024)$ bằng @thm:totient-formula. (Lưu ý rằng $1001 = 7 \cdot 11 \cdot 13$.)
:::

::: exercise exr:ie-none-of-235 {level=2}
Trong các số $1, \dots, 1000$:

1. Có bao nhiêu số không chia hết cho số nào trong 2, 3 và 5?
2. Có bao nhiêu số chia hết cho 2 hoặc 3, nhưng không chia hết cho 5?
3. Có bao nhiêu số chia hết cho đúng một trong các số 2, 3 và 5?
:::

::: exercise exr:ie-derangement-recurrence {level=2}
Chứng minh rằng $D_n = (n - 1)(D_{n-1} + D_{n-2})$ với $n \ge 2$ bằng phép đếm, không dùng @eq:ie-derangements. (Gợi ý: gọi $\sigma$ là một hoán vị không điểm bất động của $[n]$ và $i = \sigma(n)$. Xét riêng trường hợp $\sigma(i) = n$ và trường hợp $\sigma(i) \ne n$.)
:::

::: exercise exr:ie-secret-santa {level=2}
Sáu người bạn, mỗi người viết tên mình lên một tấm thẻ, rồi mỗi người rút ngẫu nhiên một tấm thẻ, mọi thứ tự rút đều đồng khả năng.

1. Xác suất để không ai rút được tên mình là bao nhiêu?
2. Xác suất để đúng một người rút được tên mình là bao nhiêu?
3. Chứng minh rằng với $n \ge 1$ người bạn, hai xác suất đó chênh nhau $1/n!$.
:::

::: exercise exr:ie-digit-strings {level=2}
1. Có bao nhiêu xâu gồm 6 chữ số thập phân chứa mỗi chữ số 1, 2 và 3 ít nhất một lần?
2. Có bao nhiêu xâu chứa ít nhất một trong các chữ số 1, 2 và 3?
:::

::: exercise exr:ie-surjection-small {level=2}
1. Tính $\operatorname{Sur}(7, 3)$ bằng @eq:ie-surjections.
2. Một phân hoạch của $[7]$ thành ba khối khác rỗng có các khối với kích thước 5, 1, 1 hoặc 4, 2, 1 hoặc 3, 3, 1 hoặc 3, 2, 2. Đếm số phân hoạch thuộc mỗi loại, và kiểm tra rằng chúng cho $S(7, 3) = \operatorname{Sur}(7, 3) / 3!$.
3. Có bao nhiêu cách giao 7 công việc khác nhau cho 4 người thợ sao cho người nào cũng nhận ít nhất một việc?
:::

::: exercise exr:ie-derangements-compute {level=2 compute=true}
Viết một chương trình đếm các hoán vị không điểm bất động của $[n]$ với $n \le 9$ bằng cách liệt kê mọi hoán vị, chẳng hạn bằng quy tắc tìm hoán vị kế tiếp ở Chương 2.

1. So sánh các số đếm được với @eq:ie-derangements và với @prop:ie-derangement-step.
2. Đếm cả các hoán vị của $[n]$ có đúng $k$ điểm bất động, và so sánh với @ex:ie-fixed-points.
3. Chương trình của bạn chạy mất bao lâu với $n = 9$, $10$ và $11$? Giải thích tốc độ tăng của thời gian chạy.
:::

::: exercise exr:ie-totient-lean {level=2 lean=true}
Trong Lean với Mathlib, `Nat.totient n` là $\varphi(n)$, và `Nat.totient_prime_pow` nói rằng với một số nguyên tố `p` và `0 < n`, ta có `φ (p ^ n) = p ^ (n - 1) * (p - 1)`.

1. Chứng minh `Nat.totient 8 = 4` từ `Nat.totient_prime_pow` và `Nat.prime_two`.
2. Phát biểu công thức $\varphi(p^a) = p^a - p^{a-1}$ của @ex:ie-totient-values trong Lean, với một số nguyên tố $p$ và $a \ge 1$, rồi chứng minh nó từ `Nat.totient_prime_pow`.
:::

::: lean exr:ie-totient-lean
:::

::: exercise exr:ie-exactly-k {level=3}
Giữ các ký hiệu của Mục 6, và gọi $N_k$ là số phần tử của $U$ có đúng $k$ tính chất.

1. Chứng minh rằng $N_k = \sum_{j=k}^{n} (-1)^{j-k} \binom{j}{k} S_j$. (Gợi ý: một phần tử có $m$ tính chất được đếm $\sum_j (-1)^{j-k} \binom{j}{k} \binom{m}{j}$ lần; hãy dùng $\binom{m}{j} \binom{j}{k} = \binom{m}{k} \binom{m-k}{j-k}$.)
2. Áp dụng kết quả này cho các hoán vị của $[n]$, với $A_i$ là tập các hoán vị giữ nguyên $i$, và tìm lại số đếm $\binom{n}{k} D_{n-k}$ của @ex:ie-fixed-points.
:::

::: exercise exr:ie-surjection-formula {level=3}
1. Phân loại $k^n$ hàm từ $[n]$ tới $[k]$ theo ảnh của chúng, và chứng minh rằng $k^n = \sum_{j=0}^{k} \binom{k}{j} \operatorname{Sur}(n, j)$.
2. Dùng phần 1 để lần lượt tính $\operatorname{Sur}(n, 1)$, $\operatorname{Sur}(n, 2)$ và $\operatorname{Sur}(n, 3)$, rồi so sánh với @eq:ie-surjections.
3. Chứng minh bằng phép đếm rằng $S(n, n - 1) = \binom{n}{2}$ với $n \ge 2$, và đối chiếu với @prop:ie-stirling-formula khi $n = 4$.
:::

::: exercise exr:ie-totient-product {level=3}
1. Chứng minh lại @prop:pc-phi-multiplicative, lần này từ @thm:totient-formula. Chứng minh dùng điều kiện $\gcd(m, n) = 1$ ở chỗ nào?
2. Chứng minh rằng $\sum_{d \mid n} \varphi(d) = n$, với tổng lấy trên các ước dương $d$ của $n$. (Gợi ý: phân loại các số $m \in [n]$ theo $d = \gcd(m, n)$, và chứng minh rằng với mỗi $d$ có $\varphi(n/d)$ số như thế.)
3. Kiểm tra phần 2 với $n = 30$.
:::

::: exercise exr:ie-no-successions {level=3}
Có bao nhiêu hoán vị của $[n]$, viết dưới dạng từ, không có chỗ nào mà $i$ đứng ngay trước $i + 1$? Chẳng hạn 2143 không có chỗ nào như thế, còn 3124 có một chỗ: số 1 đứng ngay trước số 2.

1. Với $1 \le i \le n - 1$, gọi $A_i$ là tập các hoán vị trong đó $i + 1$ đứng ngay sau $i$. Chứng minh rằng $\lvert A_J \rvert = (n - \lvert J \rvert)!$.
2. Suy ra rằng đáp số là $\sum_{j=0}^{n-1} (-1)^j \binom{n-1}{j} (n-j)!$, và tính nó với $n = 4$ và $n = 5$.
:::

::: exercise exr:ie-union-bounds {level=3}
1. Chứng minh cận hợp $\lvert A_1 \cup \dots \cup A_n \rvert \le \sum_i \lvert A_i \rvert$ bằng quy nạp theo $n$, dùng @prop:ie-two-sets.
2. Cũng bằng quy nạp, chứng minh $\lvert A_1 \cup \dots \cup A_n \rvert \ge \sum_i \lvert A_i \rvert - \sum_{i < j} \lvert A_i \cap A_j \rvert$, và so sánh với @thm:bonferroni khi $t = 2$.
3. Chứng minh rằng với ba tập, cận của phần 2 là chính xác khi không có phần tử nào thuộc cả ba tập. Tìm bốn tập mà với chúng cận này là một số âm.
:::

::: exercise exr:ie-menage {level=4 source=touchard1934}
Bài toán ménage của E. Lucas [@lucas1891]: $n$ cặp vợ chồng, $n \ge 2$, ngồi quanh một bàn tròn có $2n$ ghế được đánh số, nam và nữ ngồi xen kẽ, và không ai ngồi cạnh người bạn đời của mình. Gọi $M_n$ là số cách xếp chỗ.

1. Xếp chỗ cho những người phụ nữ trước, theo $2 \cdot n!$ cách. Chứng minh rằng sau đó có $U_n$ cách xếp chỗ cho những người đàn ông, trong đó $U_n$ là số các hoán vị $\sigma$ của $[n]$ với $\sigma(i) \ne i$ và $\sigma(i) \ne i + 1$ với mọi $i$, ở đây $n + 1$ được hiểu là 1.
2. Chứng minh rằng có $\frac{2n}{2n - k} \binom{2n - k}{k}$ cách chọn $k$ cặp đôi một rời nhau trong $2n$ điểm trên một đường tròn, mỗi cặp gồm hai điểm kề nhau.
3. Suy ra công thức Touchard
$$ U_n = \sum_{k=0}^{n} (-1)^k \frac{2n}{2n - k} \binom{2n - k}{k} (n - k)! , $$
rồi tính $U_3$, $U_4$, $U_5$ và $M_4$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao các dấu trong @eq:ie-general đan xen, bằng một phần tử và các tập chứa nó như trong @fig:ie-count, trước khi bạn đưa ra công thức.
- Công thức của $D_n$ có các dấu đan xen, nhưng $D_n$ đếm một thứ cụ thể. Hãy thảo luận về các số đếm khác trong chương này mà một tổng có dấu lại cho ra một số nguyên dương, và cách bạn có thể thấy điều đó mà không cần công thức.
- Trong @thm:totient-formula, tập vũ trụ là $[n]$ và các tính chất là “chia hết cho $p_i$”. Hãy chọn một bài toán khác của chương này rồi nói cho một bạn cùng nhóm biết tập vũ trụ và các tính chất của nó; người đó sẽ viết ra $\lvert A_J \rvert$.
- Khi nào thì dừng tổng sớm, như ở Mục 6, tốt hơn là tính hết $2^n$ số hạng? Hãy thảo luận với một ví dụ mà các tập đều lớn.
- Xác suất để không vị khách nào nhận lại đúng chiếc mũ của mình hầu như không thay đổi theo số khách. Hãy thảo luận vì sao điều này không lạ như thoạt nhìn.
