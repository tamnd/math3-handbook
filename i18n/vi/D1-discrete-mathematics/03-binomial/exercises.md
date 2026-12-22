---
title: Bài tập
source: content/D1-discrete-mathematics/03-binomial/exercises.md
source_hash: "18f8a860"
translator: agent
reviewed_by: ""
---

::: exercise exr:bin-evaluate-sums {level=1}
Tính mỗi tổng sau mà không cộng lần lượt từng số hạng.

1. $\binom{9}{0} + \binom{9}{1} + \dots + \binom{9}{9}$.
2. $\binom{2}{2} + \binom{3}{2} + \dots + \binom{10}{2}$.
3. $\sum_{k=0}^{6} k \binom{6}{k}$.
4. $\sum_{k=0}^{5} 3^k \binom{5}{k}$.
5. $\binom{10}{0} - \binom{10}{1} + \binom{10}{2} - \binom{10}{3} + \binom{10}{4}$.
:::

::: exercise exr:bin-row-small {level=1}
1. Viết các hàng 0 đến 8 của tam giác Pascal.
2. Trên hàng 8, kiểm tra tính đối xứng, tổng hàng $2^8$, tổng đan dấu bằng 0, và @eq:bin-sum-squares.
3. Tìm hai số lớn nhất của hàng 7 và số lớn nhất của hàng 8, rồi so sánh với @prop:bin-unimodal.
:::

::: exercise exr:bin-lucas-small {level=1}
1. Những số nào của hàng 12 là số lẻ? (Trong hệ nhị phân, $12 = 1100$.)
2. Tìm $\binom{20}{7}$ theo môđun 3 bằng định lý Lucas.
3. Tìm $\binom{30}{12}$ theo môđun 5 bằng định lý Lucas, rồi kiểm tra lại với $\binom{30}{12} = 86\,493\,225$.
:::

::: exercise exr:bin-vandermonde-two-ways {level=2}
1. Chứng minh đẳng thức Vandermonde @eq:bin-vandermonde bằng đại số: khai triển cả hai vế của $(1 + x)^m (1 + x)^n = (1 + x)^{m+n}$ bằng @prop:bin-expansion rồi so sánh các hệ số của $x^k$.
2. Chứng minh nó lần thứ ba bằng đường đi trên lưới, như trong @ex:bin-paths-midline: cả hai vế cùng đếm tập nào?
3. Dùng đẳng thức này để chứng minh $\sum_{j} \binom{m}{j}\binom{n}{j} = \binom{m+n}{m}$.
:::

::: exercise exr:bin-sum-squares {level=2}
1. Chứng minh @eq:bin-sum-squares, $\sum_{j=0}^{n} \binom{n}{j}^2 = \binom{2n}{n}$, bằng đường đi trên lưới: phân loại các đường đi từ $(0, 0)$ tới $(n, n)$ theo điểm mà chúng cắt đường thẳng $x + y = n$.
2. Chứng minh rằng $\sum_{j} j \binom{n}{j}^2 = \frac{n}{2}\binom{2n}{n}$. (Gợi ý: dùng phép đối xứng $j \mapsto n - j$.)
:::

::: exercise exr:bin-absorption {level=2}
1. Chứng minh $\frac{1}{k+1}\binom{n}{k} = \frac{1}{n+1}\binom{n+1}{k+1}$ với $0 \le k \le n$.
2. Suy ra $\sum_{k=0}^{n} \frac{1}{k+1}\binom{n}{k} = \frac{2^{n+1} - 1}{n+1}$.
3. Chứng minh lại kết quả của phần 2 bằng cách lấy tích phân @eq:bin-expansion từ 0 đến 1.
:::

::: exercise exr:bin-hockey-algebra {level=2}
1. Chứng minh @thm:hockey-stick bằng quy nạp theo $n$, dùng quy tắc Pascal.
2. Chứng minh đẳng thức gậy khúc côn cầu thứ hai, $\sum_{j=0}^{k} \binom{n + j}{j} = \binom{n + k + 1}{k}$, từ đẳng thức thứ nhất và tính đối xứng. Nó nằm ở đâu trong tam giác Pascal?
3. Dùng đẳng thức gậy khúc côn cầu để tính $\sum_{j=1}^{n} j(j+1)(j+2)$.
:::

::: exercise exr:bin-even-subsets {level=2}
1. Chứng minh rằng $\binom{n}{0} + \binom{n}{2} + \binom{n}{4} + \dots = 2^{n-1}$ với $n \ge 1$, bằng một song ánh giữa các tập con có số phần tử chẵn của $[n]$ và tất cả các tập con của $[n - 1]$.
2. Cho $n \ge 1$. Thay $x = i$, một số thỏa mãn $i^2 = -1$, vào @eq:bin-expansion, rồi tìm $\binom{n}{0} - \binom{n}{2} + \binom{n}{4} - \dots$ với $n = 4$ và $n = 8$.
:::

::: exercise exr:bin-chains {level=2}
Một xích cực đại các tập con của $[n]$ là một dãy $\varnothing = S_0 \subset S_1 \subset \dots \subset S_n = [n]$ với $\lvert S_i \rvert = i$. Trong @fig:subset-layers, nó là một đường đi dọc theo các cạnh từ góc dưới cùng tới góc trên cùng.

1. Chứng minh rằng $[n]$ có $n!$ xích cực đại.
2. Cho $S$ là một tập con $k$ phần tử của $[n]$. Chứng minh rằng có đúng $k!\,(n-k)!$ xích cực đại đi qua $S$.
3. Suy ra @eq:bin-factorial-formula thêm một lần nữa, bằng cách đếm theo hai cách các cặp (xích cực đại, tập con $k$ phần tử nằm trên xích đó).
:::

::: exercise exr:bin-catalan-paths {level=2}
1. Vẽ năm đường đi trên lưới từ $(0, 0)$ tới $(3, 3)$ không bao giờ đi lên phía trên đường chéo, và kiểm tra @cor:bin-paths-below với $m = n = 3$.
2. Đếm các đường đi từ $(0, 0)$ tới $(5, 3)$ không bao giờ đi lên phía trên đường chéo.
3. Chứng minh rằng $\frac{1}{n+1}\binom{2n}{n} = \binom{2n}{n} - \binom{2n}{n+1}$, do đó các số Catalan là số nguyên.
:::

::: exercise exr:bin-odd-entries {level=2}
1. Dùng định lý Lucas với $p = 2$ để liệt kê các $k$ mà $\binom{13}{k}$ lẻ.
2. Chứng minh rằng mọi số của hàng $n$ đều lẻ khi và chỉ khi $n = 2^j - 1$ với một $j \ge 0$ nào đó.
3. Chứng minh rằng các hàng 0 đến $2^j - 1$ chứa tổng cộng $3^j$ số lẻ. Các số lẻ chiếm tỉ lệ bao nhiêu trong tất cả các số của những hàng này, và tỉ lệ đó thay đổi thế nào khi $j$ tăng?
:::

::: exercise exr:bin-pascal-image {level=2 compute=true}
Viết một chương trình in các hàng 0 đến $N - 1$ của tam giác Pascal theo môđun $p$. Dùng một ký hiệu đậm cho số không chia hết cho $p$ và một ký hiệu nhạt cho số chia hết. Chỉ dùng phép cộng theo môđun $p$, như `PascalMod` trong `examples/D1/binomial`.

1. Vẽ tam giác với $p = 2$ và $N = 64$, rồi so sánh với @fig:sierpinski-pascal.
2. Vẽ tam giác với $p = 3$ và $N = 81$. Mô tả hình mẫu, và giải thích nó bằng định lý Lucas.
3. Đếm các số không chia hết cho 3 trong các hàng 0 đến $3^j - 1$ với $j = 1, 2, 3, 4$. Đoán một công thức và chứng minh nó.
:::

::: exercise exr:bin-lean {level=2 lean=true}
Trong Lean với Mathlib, `Nat.choose n k` là $\binom{n}{k}$ và `Nat.centralBinom n` là $\binom{2n}{n}$. Định lý `Nat.add_choose_eq` nói rằng `(m + n).choose k = ∑ ij ∈ Finset.antidiagonal k, m.choose ij.1 * n.choose ij.2`. Ở đây tổng chạy trên các cặp `(i, j)` với `i + j = k`. Định lý `Nat.four_pow_le_two_mul_self_mul_centralBinom` nói rằng `4 ^ n ≤ 2 * n * n.centralBinom` với `0 < n`.

1. Phát biểu @thm:vandermonde trong Lean bằng tổng trên phản đường chéo, rồi chứng minh nó.
2. Phát biểu bất đẳng thức $4^n \le 2n \binom{2n}{n}$ với $n > 0$ bằng `(2 * n).choose n`, rồi chứng minh nó. (Bổ đề `Nat.centralBinom_eq_two_mul_choose` nói rằng `n.centralBinom = (2 * n).choose n`.)
3. Chặn của phần 2 mạnh hơn hay yếu hơn cận dưới của @prop:central-binomial-bounds?
:::

::: lean exr:bin-lean
:::

::: exercise exr:bin-ballot {level=3 source=feller1968}
Cho $a \ge b \ge 0$. Trong bài tập này, $A$ không được tụt lại phía sau lần nào, nhưng có thể bằng phiếu với $B$.

1. Chứng minh rằng các thứ tự kiểm phiếu trong đó $A$ không bao giờ tụt lại phía sau chính là các đường đi trên lưới từ $(0, 0)$ tới $(a, b)$ không bao giờ chạm đường thẳng $y = x + 1$.
2. Dùng nguyên lý phản xạ để chứng minh rằng có $\frac{a - b + 1}{a + 1}\binom{a + b}{a}$ thứ tự như thế.
3. Chứng minh rằng các thứ tự trong đó $A$ dẫn trước hẳn sau mỗi phiếu tương ứng với các thứ tự trong đó $A$ không bao giờ tụt lại phía sau với $a - 1$ và $b$ phiếu. Dùng điều này để chứng minh lại @thm:ballot từ phần 2.
4. Trong cuộc bầu cử ở phần mở đầu, 6 phiếu so với 4 phiếu, tìm xác suất để $A$ không bao giờ tụt lại phía sau.
:::

::: exercise exr:bin-central-sharp {level=3}
Đặt $P_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$, khi đó $\binom{2n}{n} = 4^n P_n$ theo @eq:bin-central-product.

1. Dùng $(2k - 1)(2k + 1) < (2k)^2$ để chứng minh $P_n^2 < \prod_{k=1}^{n} \frac{2k-1}{2k+1} = \frac{1}{2n+1}$.
2. Dùng $(2k - 2)\,2k < (2k - 1)^2$ với $k \ge 2$ để chứng minh $P_n^2 \ge \frac{1}{4n}$ với $n \ge 1$.
3. Kết luận rằng $\frac{4^n}{2\sqrt{n}} \le \binom{2n}{n} \le \frac{4^n}{\sqrt{2n + 1}}$ với $n \ge 1$, và kiểm tra với $n = 10$.
4. Chứng minh rằng xác suất được đúng $n$ lần mặt ngửa khi tung một đồng xu cân đối $2n$ lần dần tới 0 khi $n$ tăng, nhưng chậm hơn $1/n^{0.6}$.
:::

::: exercise exr:bin-primes-product {level=3}
Với $x \ge 1$, ký hiệu $\Pi(x)$ là tích của mọi số nguyên tố $p \le x$, với $\Pi(1) = 1$.

1. Chứng minh rằng tích các số nguyên tố $p$ với $m + 1 < p \le 2m + 1$ chia hết $\binom{2m+1}{m}$.
2. Chứng minh rằng $\binom{2m+1}{m} \le 4^m$. (Gợi ý: số này xuất hiện hai lần trong hàng $2m + 1$.)
3. Chứng minh bằng quy nạp mạnh theo $x$ rằng $\Pi(x) < 4^x$ với mọi số nguyên $x \ge 1$. (Gợi ý: với $x = 2m + 1$ lẻ, chia các số nguyên tố tại $m + 1$; với $x \ge 4$ chẵn, chú ý rằng $x$ không phải là số nguyên tố.)
4. Suy ra rằng với $x \ge 4$, có ít hơn $2x/\log_2 (x/2)$ số nguyên tố $p$ thỏa mãn $x/2 < p \le x$.
:::

::: exercise exr:bin-lucas {level=4 source=lucas1878}
Bài tập này chứng minh @thm:lucas của Lucas. Cho $p$ là một số nguyên tố, và cho $n$ và $k$ có các chữ số trong cơ số $p$ là $n_0, \dots, n_r$ và $k_0, \dots, k_r$.

1. Dùng @prop:bin-prime-row để chứng minh rằng
$$ (1 + x)^n \equiv \prod_{i=0}^{r} \bigl(1 + x^{p^i}\bigr)^{n_i} \pmod{p} . $$
2. Khai triển mỗi thừa số của tích bằng @prop:bin-expansion. Chứng minh rằng mỗi số hạng của tích sau khi khai triển có dạng $\prod_i \binom{n_i}{c_i} x^{c_i p^i}$, với $0 \le c_i \le n_i$ với mọi $i$.
3. Chứng minh rằng hai cách chọn $(c_0, \dots, c_r)$ khác nhau cho hai lũy thừa khác nhau của $x$. (Gợi ý: mỗi $c_i \le n_i \le p - 1$, nên $\sum_i c_i p^i$ là một số viết trong cơ số $p$, và các chữ số trong cơ số $p$ là duy nhất.)
4. So sánh các hệ số của $x^k$ ở hai vế và chứng minh định lý. Điều gì xảy ra khi có một $k_i > n_i$?
5. Dùng định lý để chứng minh rằng $\binom{pn}{pk} \equiv \binom{n}{k} \pmod{p}$ với mọi $n, k \ge 0$.
:::

## Cùng trao đổi

- Chọn một đẳng thức của chương này mà bạn đã chứng minh cả bằng phép đếm lẫn bằng đại số. Bạn sẽ đưa chứng minh nào cho một người bạn còn nghi ngờ đẳng thức đó, và vì sao?
- Chặn $\binom{2n}{n} \le 4^n$ bỏ đi mọi số của hàng $2n$ trừ một số, vậy mà vẫn cho đúng cơ số 4. Hãy thảo luận vì sao một chặn thô như thế lại có thể hữu ích đến vậy.
- Một tờ báo đưa tin rằng người thắng cử đã dẫn trước trong suốt quá trình kiểm phiếu. Dựa vào định lý lá phiếu, hãy thảo luận khi nào điều này đáng ngạc nhiên và khi nào thì không.
- Hãy nhìn @fig:sierpinski-pascal và tam giác theo môđun 3 của @exr:bin-pascal-image. Bạn đoán gì về trường hợp $p = 5$? Giải thích dự đoán của bạn bằng định lý Lucas, rồi kiểm tra nó.
- Tam giác Pascal có trước Pascal. Hãy tìm hiểu lịch sử của nó ở Trung Quốc, Ấn Độ, Ba Tư và châu Âu, rồi so sánh với phần ghi chú.
