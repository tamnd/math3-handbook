---
title: Lời giải
source: content/D1-discrete-mathematics/07-generating-functions/solutions.md
source_hash: "fba12f57"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gf-formal
1. $a_0 b_3 + a_1 b_2 + a_2 b_1 + a_3 b_0 = -1 + 2 - 3 + 4 = 2$.
2. Đó là hệ số của $x^3$ trong $(1 + x)^4$, tức là $\binom{4}{3} = 4$.
3. Đạo hàm là $\sum_{n \ge 1} n x^{n-1} = \sum_{n \ge 0} (n + 1) x^n$, với các hệ số $1, 2, 3, \dots$.
:::

::: answer chk:gf-inverses
1. Ở đây $a_0 = 1$, $a_1 = a_2 = -1$. Khi đó $b_0 = 1$, $b_1 = 1$, $b_2 = -(a_1 b_1 + a_2 b_0) = 2$ và $b_3 = -(a_1 b_2 + a_2 b_1) = 3$. Đây là các số Fibonacci $F_{n+1}$.
2. Theo @eq:gf-negative-powers với $k = 2$ và $c = -2$, hệ số là $(n + 1)(-2)^n$.
3. $2 + x$ và $-1$ có nghịch đảo. Chuỗi $x + x^2$ có hệ số tự do 0, nên nó không có nghịch đảo.
:::

::: answer chk:gf-recurrences
1. $Q(x) = 1 - 3x + 2x^2$ và $P(x) = a_0 + (a_1 - 3a_0) x = 2 - 3x$. Khi đó phân thức đơn giản cho $a_n = 1 + 2^n$.
2. $\frac{1}{(1 - x)(1 - 2x)} = \frac{2}{1 - 2x} - \frac{1}{1 - x}$, nên hệ số là $2^{n+1} - 1$.
3. $\lfloor 10/2 \rfloor + 1 = 6$ cách.
:::

::: answer chk:gf-catalan
1. $C_9 = \frac{34}{10} \cdot 1430 = 4862$.
2. $UDUDUD = U \, w(L) \, D \, w(R)$ với $w(L)$ rỗng và $w(R) = UDUD$. Vậy gốc chỉ có con phải, và con đó chỉ có con phải.
3. Năm cách là $(((ab)c)d)$, $((a(bc))d)$, $((ab)(cd))$, $(a((bc)d))$ và $(a(b(cd)))$. Cây chỉ có các con phải cho $(a(b(cd)))$.
:::

::: answer chk:gf-partitions
1. Phần phân biệt: $7$, $6 + 1$, $5 + 2$, $4 + 3$, $4 + 2 + 1$. Phần lẻ: $7$, $5 + 1 + 1$, $3 + 3 + 1$, $3 + 1 + 1 + 1 + 1$ và bảy phần 1. Mỗi loại có năm phân hoạch.
2. Phần 3 xuất hiện $3 = 2 + 1$ lần và cho $6$ và $3$; phần 1 xuất hiện hai lần và cho $2$. Ảnh là $6 + 3 + 2$. Với ánh xạ ngược, $12 = 3 \cdot 4$ cho bốn phần 3 và $5$ giữ nguyên: $5 + 3 + 3 + 3 + 3$.
3. Sau lượt với $k = 1$, mọi $r_m = 1$. Lượt với $k = 2$ cho $r_m = 1, 1, 2, 2, 3, 3, 4$ với $m = 0, \dots, 6$.
:::

::: answer chk:gf-egf
1. $E(2x) = \sum 2^n x^n/n!$ và $E(-x) = \sum (-1)^n x^n/n!$.
2. $D_4/4! = 1 - 1 + \frac12 - \frac16 + \frac{1}{24} = \frac{9}{24}$, nên $D_4 = 9$.
3. $S(4, 2) = 2^3 - 1 = 7$.
:::

::: answer chk:gf-convergence
1. Chuỗi là $\sum x^n$, với bán kính 1.
2. Các hệ số của nó là $3^{n+1} - 2^{n+1}$ (@ex:gf-extra-term), và thương của chúng tiến tới 3, nên bán kính là $\frac13$.
3. $\binom{1/2}{2} = \frac{\frac12 \cdot (-\frac12)}{2} = -\frac18$, và $-\frac12 \cdot (-\frac18) \cdot 16 = 1 = C_1$.
:::

## Bài tập

::: solution exr:gf-simple-series
1. $\frac{1}{1 - x^2}$.
2. $\frac{1}{1 - 3x}$.
3. $\sum (n + 1) x^n + \sum x^n = \frac{1}{(1 - x)^2} + \frac{1}{1 - x} = \frac{2 - x}{(1 - x)^2}$.
4. $\frac{x^2}{1 - x}$, phép dịch của $\frac{1}{1 - x}$ bởi $x^2$.
5. $\frac{1}{(1 + x)^2}$, từ $\frac{1}{(1 - x)^2}$ khi thay $x$ bằng $-x$.
:::

::: solution exr:gf-read-coefficients
1. $5^n$.
2. $0$ với $n < 3$, và hệ số của $x^{n-3}$ trong $\frac{1}{(1 - x)^2}$, tức là $n - 2$, với $n \ge 3$.
3. $(1 + 2x + x^2) \sum x^j$ có các hệ số $1$ với $n = 0$, $1 + 2 = 3$ với $n = 1$, và $1 + 2 + 1 = 4$ với $n \ge 2$.
4. $1$ nếu 3 chia hết $n$, và $0$ trong trường hợp ngược lại.
:::

::: solution exr:gf-small-catalan
1. $C_5 = 14 + 5 + 4 + 5 + 14 = 42$, $C_6 = 42 + 14 + 10 + 10 + 14 + 42 = 132$ và $C_7 = 132 + 42 + 28 + 25 + 28 + 42 + 132 = 429$.
2. Một gốc có con trái cho $U (UD) D = UUDD$. Một gốc có con phải cho $U D (UD) = UDUD$.
3. Một phép tam giác phân của ngũ giác có hai đường chéo, và chúng gặp nhau tại một đỉnh. Vậy có một phép tam giác phân cho mỗi đỉnh: hai đường chéo xuất phát từ đỉnh đó. Điều này cho $5 = C_3$ phép tam giác phân.
:::

::: solution exr:gf-small-partitions
1. $6$, $5 + 1$, $4 + 2$, $4 + 1 + 1$, $3 + 3$, $3 + 2 + 1$, $3 + 1 + 1 + 1$, $2 + 2 + 2$, $2 + 2 + 1 + 1$, $2 + 1 + 1 + 1 + 1$ và sáu phần 1.
2. Phần phân biệt: $6$, $5 + 1$, $4 + 2$, $3 + 2 + 1$. Phần lẻ: $5 + 1$, $3 + 3$, $3 + 1 + 1 + 1$ và sáu phần 1. Mỗi loại có bốn phân hoạch.
3. Phân hoạch được xác định bởi số phần 2, là $0, 1, 2, 3$ hoặc $4$. Vậy có 5 phân hoạch, và $\lfloor 8/2 \rfloor + 1 = 5$.
:::

::: solution exr:gf-solve-recurrences
1. $Q(x) = 1 - 5x + 6x^2 = (1 - 2x)(1 - 3x)$ và $P(x) = 0 + (1 - 0) x = x$. Vì $x = (1 - 2x) - (1 - 3x)$, ta có $A(x) = \frac{1}{1 - 3x} - \frac{1}{1 - 2x}$, và $a_n = 3^n - 2^n$.
2. $Q(x) = 1 - 6x + 9x^2 = (1 - 3x)^2$ và $P(x) = 1 + (6 - 6) x = 1$. Vậy $A(x) = \frac{1}{(1 - 3x)^2}$ và $a_n = (n + 1) 3^n$. Kiểm tra: $a_2 = 36 - 9 = 27 = 3 \cdot 9$.
3. $A(x) - 1 = x A(x) + \frac{1}{1 - 2x} - 1$, nên $A(x) = \frac{1}{(1 - x)(1 - 2x)} = \frac{2}{1 - 2x} - \frac{1}{1 - x}$ và $a_n = 2^{n+1} - 1$.
:::

::: solution exr:gf-change
1. Theo @prop:gf-change, $\frac{1}{(1 - x^2)(1 - x^3)}$.
2. Nhân $1 + x^2 + x^4 + \dots$ với $1 + x^3 + x^6 + \dots$ và gom lại: $c_0, \dots, c_{12} = 1, 0, 1, 1, 1, 1, 2, 1, 2, 2, 2, 2, 3$.
3. Gọi $e$ là số đồng 3 xu. Phần còn lại $n - 3e$ phải trả bằng các đồng 2 xu, việc này làm được theo một cách khi $n - 3e$ chẵn và không âm, và không có cách nào trong trường hợp ngược lại.
4. 9 cách. Số đồng 10 xu là 0, 1 hoặc 2. Với mỗi lựa chọn, phần còn lại $r = 20, 10$ hoặc $0$ được trả bằng các đồng 1 xu và 5 xu theo $\lfloor r/5 \rfloor + 1$ cách, cho $5 + 3 + 1 = 9$.
:::

::: solution exr:gf-sum-of-squares
1. Đạo hàm của $\frac{1}{1 - x}$ là $\frac{1}{(1 - x)^2}$ (Mục 2), nên $\sum n x^n = \frac{x}{(1 - x)^2}$. Theo quy tắc $(A^k)' = k A^{k-1} A'$ với $A = \frac{1}{1 - x}$, đạo hàm của $\frac{1}{(1 - x)^2}$ là $\frac{2}{(1 - x)^3}$. Quy tắc tích cho
$$ \Bigl( \frac{x}{(1 - x)^2} \Bigr)' = \frac{1}{(1 - x)^2} + \frac{2x}{(1 - x)^3} = \frac{1 + x}{(1 - x)^3} , $$
và nhân với $x$ cho điều cần chứng minh.
2. Các tổng riêng $1^2 + \dots + n^2$ có chuỗi $\frac{x + x^2}{(1 - x)^4}$. Theo @eq:gf-negative-powers với $k = 4$, hệ số của $x^n$ là $\binom{n + 2}{3} + \binom{n + 1}{3} = \frac{(n + 1) n}{6} \bigl( (n + 2) + (n - 1) \bigr) = \frac{n (n + 1)(2n + 1)}{6}$.
:::

::: solution exr:gf-egf-basics
1. $E(2x)$; $\sum n \frac{x^n}{n!} = \sum_{n \ge 1} \frac{x^n}{(n - 1)!} = x E(x)$; và $\sum (n + 1)! \frac{x^n}{n!} = \sum (n + 1) x^n = \frac{1}{(1 - x)^2}$.
2. Một từ được xác định bởi tập $S$ các vị trí của chữ $a$ và bởi một từ trên $\{b, c\}$ ở các vị trí còn lại. Trên $S$ có một cấu trúc nếu $\lvert S \rvert$ chẵn và không có cấu trúc nào trong trường hợp ngược lại, với chuỗi $\sum_{m \text{ chẵn}} \frac{x^m}{m!} = \frac{E(x) + E(-x)}{2}$. Trên phần còn lại có $2^m$ từ, với chuỗi $E(2x)$. Theo @prop:gf-binomial-convolution và @prop:gf-exp-add, tích là $\frac{E(3x) + E(x)}{2}$, nên $w_n = \frac{3^n + 1}{2}$.
:::

::: solution exr:gf-partitions-compute
Gói `examples/D1/partitions` có cả hai cách: `ByParts` là @alg:partition-numbers và `Pentagonal` là hệ thức truy hồi. Bài kiểm thử `TestAgree` của gói kiểm tra rằng chúng cho cùng kết quả với $n \le 1000$ và rằng $p(1000) = 24061467864032622473692149727991$. Hệ thức truy hồi ngũ giác dùng khoảng $2\sqrt{2n/3}$ giá trị trước đó cho mỗi $n$, nên tổng cộng nó thực hiện khoảng $n^{3/2}$ phép cộng, so với $n^2/2$ của @alg:partition-numbers. Vậy nó là cách nhanh hơn khi $n$ lớn.

1. Chúng cho cùng kết quả. Với mọi $n \le 1000$, `ByParts` thực hiện khoảng $5 \cdot 10^5$ phép cộng số nguyên lớn và `Pentagonal` khoảng $3.5 \cdot 10^4$. Thời gian chạy tuân theo các số đếm này.
2. $p(405)$ vừa trong một số nguyên có dấu 64 bit, còn $p(406) > 2^{63} - 1$, nên $n = 406$.
3. Phép kiểm tra thành công: $p(4) = 5$, $p(9) = 30$, $p(14) = 135$, và cứ thế tới $p(999)$.
4. Vòng lặp của @alg:partition-numbers với $r_m = r_m + r_{m-k}$ cho $m$ chạy từ $n$ xuống $k$ nhân với $1 + x^k$. Nó cho 444793 phân hoạch của 100 thành các phần phân biệt.
:::

::: solution exr:gf-catalan-lean
```lean
example (n : ℕ) : catalan n = n.centralBinom / (n + 1) :=
  catalan_eq_centralBinom_div n

example : catalan 4 = 14 := by
  rw [catalan_eq_centralBinom_div]
  decide

example (n : ℕ) : (n + 1) * catalan n = n.centralBinom :=
  succ_mul_catalan_eq_centralBinom n
```
Với phần 2, $\binom{8}{4} = 70$ và $70 / 5 = 14$. Với phần 3, định lý cuối nói rằng $n + 1$ chia hết $\binom{2n}{n}$ với thương là `catalan n`. Vậy phép chia số tự nhiên có số dư 0, và nó cho cùng kết quả với phép chia số hữu tỉ trong @eq:gf-catalan-formula.
:::

::: solution exr:gf-catalan-binomial
Với $m \ge 1$,
$$ \binom{1/2}{m} = \frac{\frac12 \bigl( \frac12 - 1 \bigr) \cdots \bigl( \frac12 - m + 1 \bigr)}{m!} = \frac{(-1)^{m-1} \cdot 1 \cdot 3 \cdots (2m - 3)}{2^m \, m!} = \frac{(-1)^{m-1} (2m - 2)!}{2^{2m-1} \, m! \, (m - 1)!} , $$
vì $1 \cdot 3 \cdots (2m - 3) = \frac{(2m - 2)!}{2 \cdot 4 \cdots (2m - 2)} = \frac{(2m - 2)!}{2^{m-1} (m - 1)!}$. Thay $m = n + 1$:
$$ -\frac12 \binom{1/2}{n+1} (-4)^{n+1} = -\frac12 \cdot \frac{(-1)^n (2n)!}{2^{2n+1} (n + 1)! \, n!} \cdot (-1)^{n+1} 2^{2n+2} = \frac{(2n)!}{(n + 1)! \, n!} . $$
Các dấu cho $(-1)^{2n+2} = 1$, và các lũy thừa của 2 triệt tiêu nhau.
:::

::: hint exr:gf-central-binomial
1. Thương $\binom{2n+2}{n+1} / \binom{2n}{n}$ bằng $\frac{2(2n + 1)}{n + 1}$. So sánh các hệ số của $x^n$ ở hai vế.
2. Đạo hàm là $-4B^2 + 2(1 - 4x) B B'$; dùng phần 1. Một chuỗi có đạo hàm 0 thì bằng hệ số tự do của nó, ở đây là 1. Sau đó chia cho $1 - 4x$.
3. So sánh các hệ số của $x^n$ trong $B(x)^2$ và trong $\frac{1}{1 - 4x}$.
:::

::: hint exr:gf-motzkin
1. Một đường khác rỗng bắt đầu bằng một bước ngang theo sau là một đường độ dài $n - 1$, hoặc bằng một bước lên. Trong trường hợp thứ hai, cắt tại lần quay về trục đầu tiên, như trong chứng minh của @prop:gf-dyck-count.
2. Từ phần 1, $x^2 M^2 = (1 - x) M - 1$. Dùng nó để khử $x^4 M^2$ khỏi $D^2$.
3. Lấy đạo hàm $D^2$ và nhân với $D$: $(1 - 2x - 3x^2) D' = -(1 + 3x) D$. Ở đây $d_0 = 1$, $d_1 = -1$ và $d_n = -2 M_{n-2}$ với $n \ge 2$. Các giá trị là $1, 1, 2, 4, 9, 21, 51$.
:::

::: hint exr:gf-glaisher-three
1. Giản ước các nhân tử $1 - x^k$ với $3 \mid k$, với một cận $K$ trên các phần như trong chứng minh của @thm:odd-equals-distinct.
2. Mỗi số nguyên dương viết được theo đúng một cách dưới dạng $m \cdot 3^j$ với $3 \nmid m$. Viết số các phần $m$ trong hệ cơ số 3, và biến một chữ số $e_j \in \{0, 1, 2\}$ thành $e_j$ phần $m \cdot 3^j$.
3. Mỗi loại có bảy phân hoạch. Không có phần nào chia hết cho 3: $5 + 1$, $4 + 2$, $4 + 1 + 1$, $2 + 2 + 2$, $2 + 2 + 1 + 1$, $2 + 1 + 1 + 1 + 1$, sáu phần 1. Không có phần nào xuất hiện ba lần: $6$, $5 + 1$, $4 + 2$, $4 + 1 + 1$, $3 + 3$, $3 + 2 + 1$, $2 + 2 + 1 + 1$.
:::

::: hint exr:gf-involutions
1. Hoặc $\sigma(n) = n$, hoặc $\sigma$ hoán đổi $n$ với một trong $n - 1$ số còn lại.
2. Hệ số của $x^n/n!$ trong $\hat{T}'$ là $t_{n+1}$, và trong $(1 + x) \hat{T}$ là $t_n + n t_{n-1}$.
3. Đạo hàm của $\sum \frac{x^{2k}}{2^k k!}$ bằng $x$ nhân với chính chuỗi đó. Phương trình $G' = (1 + x) G$ xác định mỗi hệ số của $G$ từ các hệ số trước nó, và $G$ và $\hat{T}$ có cùng hệ số tự do 1.
4. Dùng @prop:gf-binomial-convolution. Số cách chia $2k$ điểm thành $k$ cặp là $\frac{(2k)!}{2^k k!}$.
:::

::: hint exr:gf-sicherman
Một con xúc xắc có các mặt $f_1, \dots, f_6$ có chuỗi $x^{f_1} + \dots + x^{f_6}$, và cặp xúc xắc cần tích $x^2 (1 + x)^2 (1 + x + x^2)^2 (1 - x + x^2)^2$. Mỗi con xúc xắc có nhân tử $x$, vì các mặt của nó là số dương, và có giá trị 6 tại $x = 1$. Các nhân tử $1 + x$, $1 + x + x^2$ và $1 - x + x^2$ nhận các giá trị 2, 3 và 1 tại $x = 1$. Vậy mỗi con xúc xắc nhận một nhân tử $1 + x$ và một nhân tử $1 + x + x^2$. Đặt cả hai nhân tử $1 - x + x^2$ vào một con: các mặt là $1, 2, 2, 3, 3, 4$ và $1, 3, 4, 5, 6, 8$.
:::

::: hint exr:gf-bell-egf
1. $B_n = \sum_k S(n, k)$, và chỉ các $k \le n$ góp vào hệ số của $x^n$.
2. $E' = E$, nên đạo hàm của $\frac{(E - 1)^k}{k!}$ là $\frac{(E - 1)^{k-1}}{(k - 1)!} E$. Mỗi hệ số của tổng là một tổng hữu hạn, nên có thể lấy đạo hàm tổng theo từng số hạng.
3. So sánh các hệ số của $x^n/n!$ bằng @prop:gf-binomial-convolution. Các giá trị là $1, 1, 2, 5, 15, 52, 203$. Với chứng minh bằng đếm, gọi $k$ là số các phần tử của $[n]$ không nằm trong khối chứa $n + 1$.
:::

::: hint exr:gf-partition-radius
1. Mỗi nhân tử là một chuỗi hình học có các số hạng dương. Tích của $K$ chuỗi là $\sum_m p_{\le K}(m) x^m$, và $p_{\le K}(n) = p(n)$.
2. $-\ln(1 - t) = \sum_{m \ge 1} \frac{t^m}{m} \le \sum_{m \ge 1} t^m$.
3. Lấy logarit của tích trong phần 1, và dùng $1 - x^k \ge 1 - x$.
4. Lấy căn bậc $n$, cho $n \to \infty$, rồi cho $x \to 1$. Công thức Cauchy-Hadamard (@thm:cauchy-hadamard) cho bán kính ít nhất là 1, và $p(n) \ge 1$ cho bán kính không quá 1.
:::

::: hint exr:gf-pentagonal
1. Khai triển $\prod_{k \le K} (1 - x^k)$: mỗi số hạng chọn một tập các phần phân biệt, với dấu $(-1)$ mũ số các phần.
2. Nếu ánh xạ dời phần nhỏ nhất, bậc thang mới dài ít nhất $s$, nên ánh xạ ngược lại bỏ nó đi. Đối chiếu hai trường hợp $s \le \sigma$ và $s > \sigma$ với nhau.
3. Ánh xạ thất bại khi bậc thang chứa phần nhỏ nhất và $s = \sigma$ hoặc $s = \sigma + 1$. Với $j$ phần, các phân hoạch này là $(2j - 1) + \dots + j = \frac{j(3j - 1)}{2}$ và $2j + \dots + (j + 1) = \frac{j(3j + 1)}{2}$.
4. Tích của hai vế bằng 1. So sánh các hệ số của $x^n$ với $n \ge 1$.
:::
