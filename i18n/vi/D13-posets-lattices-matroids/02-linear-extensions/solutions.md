---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/02-linear-extensions/solutions.md
source_hash: "96553483"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lnx-opening

1. Sáu thứ tự là $a b c d$, $a c b d$, $a c d b$, $c a b d$, $c a d b$ và $c d a b$. Câu hỏi “$a$ có về đích trước $c$ không?” có câu trả lời “có” cho ba thứ tự đầu và “không” cho ba thứ tự cuối.
2. Có hai thứ tự có thể xảy ra, $a b c$ và $b a c$. Câu hỏi “$a$ có về đích trước $b$ không?” tách chúng.
3. Một câu hỏi chia năm thứ tự thành hai phần, số thứ tự trong mỗi phần là một số nguyên, và tổng của hai số đó là $5$. Vậy một phần có ít nhất $3$ thứ tự, và cách chia tốt nhất là theo tỉ lệ $2$:$3$.
:::

::: answer chk:lnx-extensions

1. Phần tử $d$ đứng sau $a$, ở một vị trí bất kỳ. Vậy các mở rộng tuyến tính là $a b c d$, $a b d c$ và $a d b c$.
2. Trong một phản xích, $u \le x$ có nghĩa là $u = x$, và $y \le v$ có nghĩa là $v = y$. Vậy $u \le_Q v$ đúng khi và chỉ khi $u = v$, hoặc $u = x$ và $v = y$.
3. Cả ba cặp đều đổi thứ tự, nên theo @prop:lnx-swaps, cần ít nhất ba phép đổi chỗ. Ba phép đổi chỗ là đủ: $x y z \to y x z \to y z x \to z y x$.
:::

::: answer chk:lnx-counting

1. Các tập dưới là $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$, $\{b, d\}$, $\{a, b, d\}$, $\{a, b, c\}$ và $P$. Bảng cho các giá trị $1, 1, 1, 2, 1$ với năm tập đầu. Sau đó $\{a, b, d\}$ nhận giá trị $e(\{b, d\}) + e(\{a, b\}) = 3$, và $\{a, b, c\}$ nhận giá trị $e(\{a, b\}) = 2$. Vậy $e(P) = 3 + 2 = 5$.
2. Theo @prop:lnx-sums, $e((2 + 1) \oplus (2 + 1)) = 3 \cdot 3 = 9$, và $e((2 + 1) + (2 + 1)) = \binom{6}{3} \cdot 3 \cdot 3 = 180$.
3. Không. Cho $a < b$, và lấy danh sách $b, a$. Phần tử đầu tiên của nó cho tập $\{b\}$, và tập này không phải là tập dưới.
:::

::: answer chk:lnx-forests

1. Mỗi phần tử $x, y, z$ có đúng một phần tử phủ trên là $t$, nên $P$ là một rừng. Các tập dưới có kích thước $4, 1, 1, 1$, và $4!/4 = 6$. Đếm trực tiếp: $t$ đứng cuối cùng, và $x, y, z$ đứng trước nó theo một thứ tự bất kỳ trong $3! = 6$ thứ tự.
2. Với một xích, các tập dưới có kích thước $1, 2, \dots, n$, nên $e(P) = n!/n! = 1$. Với một phản xích, mọi kích thước đều bằng $1$, nên $e(P) = n!$.
3. Không, vì $b$ có hai phần tử phủ trên là $c$ và $d$. Kích thước của các tập dưới của $a, b, c, d$ lần lượt là $1, 1, 3, 2$. Vậy $F(P) = 24/6 = 4$, nhỏ hơn $e(P) = 5$, như @prop:lnx-lower-bound khẳng định.
:::

::: answer chk:lnx-order-polynomial

1. Một ánh xạ trên $2 + 2$ là một cặp ánh xạ, mỗi ánh xạ trên một xích $2$. Mỗi ánh xạ có $\binom{m + 1}{2}$ cách chọn, nên $\Omega(2 + 2, m) = \binom{m + 1}{2}^2 = m^2 (m + 1)^2 / 4$. Hệ số cao nhất là $1/4$, nên $e(2 + 2) = 4!/4 = 6$.
2. Ánh xạ duy nhất vào $[1]$ là ánh xạ hằng, và nó bảo toàn thứ tự.
3. Đặt $m = 1$ trong @eq:lnx-omega-sum. Khi đó $\binom{1}{k} = 0$ với $k \ge 2$, nên $1 = \Omega(P, 1) = c_1$.
:::

::: answer chk:lnx-balance

1. Các cặp không so sánh được là $a, b$ và $a, d$ và $c, d$. Cặp $a, b$ có thứ tự này trong $2$ trên $5$ mở rộng, nên $p(a, b) = 2/5$. Ngoài ra $p(a, d) = 4/5$ và $p(c, d) = 2/5$. Vậy $\delta(P) = \max(2/5, 1/5, 2/5) = 2/5$.
2. Các vị trí của $a$ là $1, 1, 2, 2, 3$, nên $\overline{r}(a) = 9/5$. Tương tự, $\overline{r}(b) = 7/5$, $\overline{r}(c) = 18/5$ và $\overline{r}(d) = 16/5$. Các cặp $a, b$ và $c, d$ có hai vị trí trung bình cách nhau $2/5$, còn với $a, d$ thì khoảng cách là $7/5$.
3. Ở đây $P$ là một phản xích có bốn phần tử, và $e(P) = 24$. Vì $\log_2 24 \approx 4.58$, trong trường hợp xấu nhất mỗi phương pháp cần ít nhất $5$ phép so sánh.
:::

::: answer chk:lnx-width-two

1. Không có phần tử nào của $2 + 1$ so sánh được với mọi phần tử khác. Đầu tiên $a_1 = a$ và $b_1 = c$, với $p(a, c) = 2/3 > 1/2$. Vậy chứng minh đổi tên cho nhau: $A = \{c\}$ và $B = \{a < b\}$. Bây giờ $p(c, a) = 1/3$, nên cặp $c, a$ là cân bằng.
2. Chỉ có phần tử ở giữa so sánh được với mọi phần tử khác. Phép rút gọn dẫn tới hai phần $2 + 1$, và mỗi phần cho một cặp cân bằng.
3. Dãy cần hai phần tử nhỏ nhất $a_1$ và $b_1$ không so sánh được với nhau. Cho $z < x$ và $z < y$, với $x$ và $y$ không so sánh được. Phân hoạch thành $z < x$ và $y$ có hai phần tử nhỏ nhất $z$ và $y$ so sánh được với nhau. Phép rút gọn bỏ $z$.
:::

::: answer chk:lnx-known

1. $3/11 \approx 0.2727$ và $(5 - \sqrt{5})/10 \approx 0.2764$, nên số thứ hai lớn hơn.
2. Các tập sắp thứ tự này không phải là xích, và theo @exr:lnx-sums-of-two-one, chúng có $\delta = 1/3$. Vậy một hằng số lớn hơn $1/3$ sẽ sai với chúng.
3. Khi không có phần $3$ nào, có $1$ dãy; khi có một phần $3$, có $5$ dãy; và khi có hai phần $3$, có $3$ dãy. Vậy có $9$ dãy, và $8$ tập sắp thứ tự, vì xích không có dạng đó.
:::

## Bài tập

::: solution exr:lnx-small
Các mở rộng tuyến tính của $V$ là $a b c$ và $a c b$. Các mở rộng tuyến tính của tập sắp thứ tự thứ hai là $b c a$ và $c b a$. Theo @prop:lnx-sums, $e(2 + 1 + 1) = \binom{4}{2} \, e(2) \, e(1 + 1) = 6 \cdot 1 \cdot 2 = 12$. Ngoài ra $e(B_2 + 1) = \binom{5}{4} \, e(B_2) \cdot 1 = 5 \cdot 2 = 10$.
:::

::: solution exr:lnx-dual
Cho $L = x_1, \dots, x_n$ là một mở rộng tuyến tính của $P$, và cho $x_j < x_i$ trong $P^*$. Khi đó $x_i < x_j$ trong $P$, nên $i < j$, và $x_j$ đứng trước $x_i$ trong danh sách đảo ngược. Vậy danh sách đảo ngược là một mở rộng tuyến tính của $P^*$. Phép đảo ngược là nghịch đảo của chính nó, và $P^{**} = P$, nên nó là một song ánh. Nó biến “$x$ trước $y$” thành “$y$ trước $x$”. Vậy $e(P^*) = e(P)$, và $p(x, y)$ trong $P^*$ bằng $p(y, x)$ trong $P$. Giá trị nhỏ nhất của $p(x, y)$ và $p(y, x)$ là như nhau trong cả hai tập sắp thứ tự, nên $\delta(P^*) = \delta(P)$.

Nếu mỗi phần tử của $P$ phủ nhiều nhất một phần tử, thì mỗi phần tử của $P^*$ có nhiều nhất một phần tử phủ trên. Vậy $P^*$ là một rừng, và tập dưới của $x$ trong $P^*$ là $\{y : y \ge x\}$ trong $P$. Bây giờ áp dụng @thm:lnx-forest cho $P^*$, và dùng $e(P^*) = e(P)$.
:::

::: solution exr:lnx-zigzag
Các phần tử tối đại là $b$ và $d$. Khi bỏ $b$, tập sắp thứ tự gồm phần tử $a$ và ba phần tử $c < d > e$. Ba phần tử này có các mở rộng $c e d$ và $e c d$, nên @prop:lnx-sums cho $\binom{4}{1} \cdot 1 \cdot 2 = 8$. Khi bỏ $d$, tập sắp thứ tự gồm $a < b > c$ và phần tử $e$, và cách đếm như trên cho $8$. Theo @eq:lnx-last, $e(P) = 8 + 8 = 16$.
:::

::: solution exr:lnx-omega-small
(a) Một ánh xạ lên $[k]$ là một dãy $f(x_1) \le \dots \le f(x_n)$ nhận mọi giá trị từ $1$ đến $k$. Dãy bắt đầu tại $1$ và tăng thêm $1$ tại đúng $k - 1$ chỗ trong $n - 1$ chỗ nằm giữa hai phần tử kề nhau. Vậy $c_k = \binom{n - 1}{k - 1} = \binom{n - 1}{n - k}$. Theo đẳng thức Vandermonde,
$$ \sum_{k=1}^{n} \binom{n - 1}{n - k} \binom{m}{k} = \binom{m + n - 1}{n} . $$

(b) Cho $f(a) = t$. Khi đó $f(b)$ và $f(c)$ là các giá trị bất kỳ từ $t$ đến $m$, nên có $(m - t + 1)^2$ cách chọn. Tổng theo $t = 1, \dots, m$ là $1^2 + \dots + m^2 = m (m + 1)(2m + 1)/6$. Hệ số cao nhất là $2/6 = 1/3$, nên $e(V) = 3! / 3 = 2$.
:::

::: solution exr:lnx-chain-point
Một mở rộng tuyến tính đặt $c$ vào một trong $n + 1$ chỗ của danh sách $a_1, \dots, a_n$. Phần tử $c$ đứng trước $a_i$ khi và chỉ khi nó nằm ở một trong $i$ chỗ đầu tiên. Vậy $p(c, a_i) = i/(n + 1)$. Hai phần tử $a_i$ và $a_j$ bất kỳ so sánh được với nhau. Vậy
$$ \delta(P) = \max_{1 \le i \le n} \frac{\min(i, n + 1 - i)}{n + 1} = \frac{\lfloor (n + 1)/2 \rfloor}{n + 1} . $$
Với $n$ lẻ, giá trị này bằng $1/2$. Với $n = 2s$, nó bằng $s/(2s + 1)$, và $s/(2s + 1) \ge 1/3$ đúng vì $3s \ge 2s + 1$, với dấu bằng chỉ khi $s = 1$.
:::

::: solution exr:lnx-grid-three
Cho $D$ là một tập dưới, và gọi $R_i$ là tập các $j$ với $(i, j) \in D$. Nếu $(i, j) \in D$ và $j' \le j$, thì $(i, j') \in D$, nên $R_i = \{1, \dots, \lambda_i\}$. Nếu $(i, j) \in D$ và $i' \le i$, thì $(i', j) \in D$, nên $\lambda_{i'} \ge \lambda_i$. Ngược lại, các số như vậy cho một tập dưới. Một dãy $3 \ge \lambda_1 \ge \lambda_2 \ge \lambda_3 \ge 0$ là một đa tập có kích thước $3$ lấy từ bốn giá trị, nên có $\binom{6}{3} = 20$ dãy như vậy.

Các phần tử tối đại của $D$ là các $(i, \lambda_i)$ với $\lambda_i > \lambda_{i+1}$, trong đó $\lambda_4 = 0$. Việc bỏ một phần tử như vậy giảm $\lambda_i$ đi $1$. Viết $\lambda_1 \lambda_2 \lambda_3$ cho tập dưới đó. Bảng, theo kích thước, là:

- $000$: $1$; $100$: $1$; $200$ và $110$: $1$; $300$: $1$, $210$: $2$, $111$: $1$;
- $310 = 300 + 210 = 3$, $220 = 210 = 2$, $211 = 210 + 111 = 3$;
- $320 = 310 + 220 = 5$, $311 = 310 + 211 = 6$, $221 = 220 + 211 = 5$;
- $330 = 320 = 5$, $321 = 320 + 311 + 221 = 16$, $222 = 221 = 5$;
- $331 = 330 + 321 = 21$, $322 = 321 + 222 = 21$, $332 = 331 + 322 = 42$, và $333 = 332 = 42$.

Vậy $e(P) = 42$.
:::

::: solution exr:lnx-disjoint-union
(a) Dùng quy nạp theo $k$. Trường hợp $k = 1$ là hiển nhiên. Với $k \ge 2$, viết tập sắp thứ tự dưới dạng $(P_1 + \dots + P_{k-1}) + P_k$. Theo @prop:lnx-sums và giả thiết quy nạp, số mở rộng tuyến tính của nó là
$$ \binom{n}{n_k} \frac{(n - n_k)!}{n_1! \cdots n_{k-1}!} \, e(P_1) \cdots e(P_k) = \frac{n!}{n_1! \cdots n_k!} \, e(P_1) \cdots e(P_k) . $$

(b) Với $x \in P$, tập dưới của $x$ trong $P + Q$ là tập dưới của nó trong $P$. Điều tương tự đúng trong $Q$. Vậy tích trong $F(P + Q)$ bằng tích của $P$ nhân với tích của $Q$, và
$$ F(P + Q) = \frac{(k + m)!}{k! \, m!} \cdot \frac{k!}{\prod_P} \cdot \frac{m!}{\prod_Q} = \binom{k + m}{k} F(P) \, F(Q) . $$
Nếu $e(P) = F(P)$ và $e(Q) = F(Q)$, thì @prop:lnx-sums cho $e(P + Q) = F(P + Q)$.

(c) Theo (a), $e(2 + 2 + 2) = 6!/(2! \, 2! \, 2!) = 90$.
:::

::: solution exr:lnx-binary-15
Mỗi nút khác gốc có đúng một phần tử phủ trên là nút cha của nó, nên $T$ là một rừng. Tập dưới của một nút là cây con bên dưới nút đó. Gốc có $15$ nút nằm dưới nó hoặc bằng nó, mỗi nút con của gốc có $7$ nút như vậy, mỗi nút trong bốn nút của tầng tiếp theo có $3$ nút, và mỗi lá trong tám lá có $1$ nút. Theo @thm:lnx-forest,
$$ e(T) = \frac{15!}{15 \cdot 7^2 \cdot 3^4} = \frac{1307674368000}{59535} = 21964800 . $$
:::

::: solution exr:lnx-strict-chains
(a) Cho $g$ là một ánh xạ từ $P$ lên $[k]$, và đặt $D_i = \{x : g(x) \le i\}$. Mỗi $D_i$ là một tập dưới, vì $x \le y$ kéo theo $g(x) \le g(y)$. Ngoài ra $D_0 = \varnothing$ và $D_k = P$. Xích này là ngặt, vì có một $x$ với $g(x) = i$. Ngược lại, một xích ngặt cho $g(x)$ là số $i$ nhỏ nhất với $x \in D_i$. Nếu $x \le y$ và $y \in D_i$, thì $x \in D_i$, nên $g$ bảo toàn thứ tự. Ánh xạ $g$ là toàn ánh, vì $D_i \setminus D_{i-1}$ khác rỗng. Hai ánh xạ là ngược của nhau.

(b) Với $k = n$, có $n$ bước ngặt đi từ $0$ đến $n$ phần tử, nên mỗi bước thêm đúng một phần tử $x_i$. Khi đó $D_i = \{x_1, \dots, x_i\}$. Nếu $x_j < x_i$, thì $x_j \in D_i$, nên $j < i$. Vậy $x_1, \dots, x_n$ là một mở rộng tuyến tính. Ngược lại, theo @prop:lnx-last, các đoạn đầu của một mở rộng tuyến tính là các tập dưới. Vậy $c_n = e(P)$.

(c) Trong một phản xích, mọi tập con đều là tập dưới. Một xích $\varnothing \subsetneq D_1 \subsetneq P$ là một cách chọn $D_1$ khác rỗng và khác $P$, nên $c_2 = 2^n - 2$. Với $2 + 1$, các cách chọn là $\{a\}$, $\{c\}$, $\{a, b\}$ và $\{a, c\}$, nên $c_2 = 4$, như trong @sec:lnx-order-polynomial.
:::

::: solution exr:lnx-omega-ordinal
Một ánh xạ $f$ bảo toàn thứ tự khi và chỉ khi $f(x) \le f(y)$ với mọi $x \in A_k$ và mọi $y \in A_l$. Gọi $t$ là giá trị lớn nhất của $f$ trên $A_k$. Có $t^k - (t - 1)^k$ ánh xạ từ $A_k$ vào $[t]$ nhận giá trị $t$. Khi đó các giá trị trên $A_l$ là các giá trị bất kỳ trong $m - t + 1$ giá trị từ $t$ đến $m$. Tổng theo $t$ là công thức cần chứng minh.

Với $k = l = 1$, tổng là $\sum_t (m - t + 1) = \binom{m + 1}{2}$, giá trị cho một xích có hai phần tử. Với $k = l = 2$ và $m = 2$, tổng là $1 \cdot 4 + 3 \cdot 1 = 7$. Đếm trực tiếp, ta có hai trường hợp. Nếu phản xích dưới nhận giá trị $1$ trên cả hai phần tử, thì phản xích trên có thể nhận một ánh xạ bất kỳ trong $4$ ánh xạ. Trong trường hợp ngược lại, phản xích dưới nhận giá trị $2$ theo một trong $3$ cách, và phản xích trên nhận giá trị $2$ trên cả hai phần tử. Theo @prop:lnx-sums, $e(A_k \oplus A_l) = k! \, l!$.
:::

::: solution exr:lnx-compute-delta
Mỗi tập sắp thứ tự đều có một mở rộng tuyến tính. Vậy mỗi tập sắp thứ tự có $n$ phần tử đẳng cấu với một tập sắp thứ tự trên $0, \dots, n - 1$ trong đó $i < j$ trong $P$ kéo theo $i < j$ như các số. Chương trình duyệt qua các tập gồm các cặp số $i < j$ và giữ lại các tập có tính bắc cầu. Với mỗi tập như vậy, chương trình tính $\delta(P)$ bằng các tỉ phần của @sec:lnx-balance, và thu thập các giá trị. Với bốn và năm phần tử, các danh sách khớp với @sec:lnx-balance.

Một tập sắp thứ tự với $\delta(P) = 4/11$ có các quan hệ $a < b < c$, $a < d$ và $e < c$. Nó có $11$ mở rộng tuyến tính: $e$ được đặt vào một trong $3$ chỗ trong $a b c$, và sau đó có lần lượt $3$, $4$ hoặc $4$ cách đặt $d$ sau $a$. Các cặp không so sánh được có các tỉ phần $p(a, e) = 8/11$, $p(b, e) = 4/11$, $p(b, d) = 7/11$, $p(e, d) = 8/11$ và $p(c, d) = 3/11$. Giá trị lớn nhất của các giá trị nhỏ nhất là $4/11$.
:::

::: solution exr:lnx-swap-graph-antichain
Cả $n!$ danh sách đều là mở rộng tuyến tính, và mọi cặp phần tử kề nhau đều không so sánh được. Vậy mỗi danh sách có $n - 1$ phép đổi chỗ, và chúng cho $n - 1$ danh sách khác nhau. Theo @prop:lnx-swaps, khoảng cách giữa $L$ và $L'$ là số $d$ các cặp có thứ tự khác nhau. Số này nhiều nhất là $\binom{n}{2}$, với dấu bằng cho một danh sách và danh sách đảo ngược của nó.

Cố định một danh sách $L_0$, và tô màu mỗi $L$ theo tính chẵn lẻ của số cặp mà $L$ và $L_0$ xếp khác nhau. Một phép đổi chỗ chỉ đổi thứ tự của một cặp, nên nó làm số này thay đổi $1$. Vậy mỗi cạnh nối hai màu khác nhau, và đồ thị là đồ thị hai phía. Với $n = 3$, đồ thị là chu trình $x y z$, $y x z$, $y z x$, $z y x$, $z x y$, $x z y$ có sáu đỉnh.
:::

::: solution exr:lnx-sums-of-two-one
(a) Theo chứng minh của @prop:lnx-sums, một cặp $(L_P, L_Q)$ cho mở rộng gồm $L_P$ rồi đến $L_Q$, và mỗi mở rộng của $P \oplus Q$ đến từ một cặp. Với $x, y \in P$, danh sách có $x$ trước $y$ khi và chỉ khi $L_P$ có $x$ trước $y$. Vậy số mở rộng có $x$ trước $y$ bằng số tương ứng trong $P$ nhân với $e(Q)$. Chia cho $e(P \oplus Q) = e(P) \, e(Q)$. Điều tương tự đúng cho $Q$. Một cặp có một phần tử trong $P$ và một phần tử trong $Q$ thì so sánh được, và nó đóng góp $0$ vào giá trị lớn nhất. Vậy $\delta(P \oplus Q) = \max(\delta(P), \delta(Q))$.

(b) Theo (a) và quy nạp theo số phần, $\delta$ của tổng là $\delta$ lớn nhất của một phần. Một phần tử đơn lẻ có $\delta = 0$, và theo @ex:lnx-shares, $\delta(2 + 1) = 1/3$. Vậy tổng có $\delta = 1/3$.

(c) Năm tập sắp thứ tự là xích, $2 + 1$, phản xích $1 + 1 + 1$, $1 \oplus (1 + 1)$ và $(1 + 1) \oplus 1$. Xích có $\delta = 0$, và $2 + 1$ có $\delta = 1/3$. Theo @ex:lnx-shares, phản xích có $\delta = 1/2$. Vì $\delta(1 + 1) = 1/2$, phần (a) cho giá trị $1/2$ với hai tập cuối. Vậy chỉ có $2 + 1$ có $\delta = 1/3$.
:::

::: solution exr:lnx-automorphism
(a) Cho $L = x_1, \dots, x_n$ là một mở rộng tuyến tính, và đặt $\sigma L = \sigma(x_1), \dots, \sigma(x_n)$. Nếu $\sigma(x_j) < \sigma(x_i)$, thì $x_j < x_i$, nên $j < i$. Vậy $\sigma L$ là một mở rộng tuyến tính, và $\sigma^{-1}$ cho ánh xạ ngược. Danh sách $L$ có $u$ trước $v$ khi và chỉ khi $\sigma L$ có $\sigma(u)$ trước $\sigma(v)$. Vậy hai số đếm bằng nhau.

(b) Nếu $x < y$, thì $\sigma(x) < \sigma(y)$, tức là $y < x$. Điều này sai, và tương tự $y < x$ cũng sai. Theo (a), $p(x, y) = p(y, x)$, và hai tỉ phần có tổng bằng $1$. Vậy $p(x, y) = 1/2$.

(c) Viết $x_0 = x$, $x_1 = \sigma(x)$, $x_2 = \sigma^2(x)$, với các chỉ số lấy theo modulo $3$, để có $\sigma(x_i) = x_{i+1}$. Nếu $x_0 < x_1$, áp dụng $\sigma$ hai lần: $x_0 < x_1 < x_2 < x_0$, điều này sai. Nếu $x_1 < x_0$, thì tương tự $x_0 < x_2 < x_1 < x_0$. Vậy $x_0$ và $x_1$ không so sánh được. Áp dụng $\sigma$: mỗi cặp $x_i, x_{i+1}$ không so sánh được, và đó là cả ba cặp.

Đặt $q = p(x_0, x_1)$. Theo (a), $p(x_1, x_2) = p(x_2, x_0) = q$. Trong một mở rộng tuyến tính, ba biến cố “$x_i$ trước $x_{i+1}$” không thể cùng xảy ra, vì khi đó chúng sẽ tạo thành một chu trình. Vì cùng lý do đó, chúng không thể cùng không xảy ra. Vậy có từ $1$ đến $2$ biến cố trong số đó xảy ra. Lấy trung bình trên mọi mở rộng tuyến tính: $1 \le 3q \le 2$. Vậy $1/3 \le q \le 2/3$, và $x_0, x_1$ là một cặp cân bằng.
:::

::: solution exr:lnx-sorting
(a) Đặt $P_0 = P$. Khi $P_k$ chưa phải là xích, giả thuyết cho một cặp cân bằng $x, y$ của $P_k$, và ta hỏi về cặp đó. Theo @sec:lnx-balance, câu trả lời “$x$ trước $y$” để lại các mở rộng tuyến tính của một tập sắp thứ tự $P_{k+1}$, và $e(P_{k+1}) = p(x, y) \, e(P_k) \le \frac{2}{3} e(P_k)$. Câu trả lời kia cho cùng cận đó khi đổi vai trò của $x$ và $y$. Vậy $e(P_k) \le (2/3)^k e(P)$. Vì $e(P_k) \ge 1$, ta có $(3/2)^k \le e(P)$, nên $k \le \log_{3/2} e(P)$. Khi $P_k$ là một xích, $e(P_k) = 1$, và thứ tự chưa biết chính là xích này.

(b) Tập sắp thứ tự $P_{k+1}$ có mọi quan hệ của $P_k$, và thêm các quan hệ khác. Vậy mỗi phản xích của $P_{k+1}$ là một phản xích của $P_k$, và độ rộng không tăng. Nếu $P$ có độ rộng nhiều nhất là $2$, thì mỗi $P_k$ cũng vậy. Vậy @thm:lnx-width-two cho cặp cân bằng ở mỗi bước, mà không cần giả thuyết.
:::

::: solution exr:lnx-centroid
1. Tập $\Delta_L$ là đơn hình $0 \le t_1 \le \dots \le t_n \le 1$ với các tọa độ được đặt tên lại, nên cả $n!$ tập như vậy ứng với các thứ tự của các tọa độ có cùng thể tích. Chúng phủ hình lập phương $[0, 1]^n$. Hai tập trong số đó chỉ gặp nhau ở nơi hai tọa độ bằng nhau, và tập này có thể tích $0$. Vậy mỗi tập có thể tích $1/n!$. Nếu $u < v$, thì $u$ đứng trước $v$ trong $L$, nên mỗi $f \in \Delta_L$ thỏa mãn $f(u) \le f(v)$. Vậy $\Delta_L \subseteq \mathcal{O}(P)$. Ngược lại, cho $f \in \mathcal{O}(P)$, và cố định một mở rộng tuyến tính $L_0$. Sắp xếp $P$ theo các giá trị của $f$, và khi hai giá trị bằng nhau thì xếp theo thứ tự của $L_0$. Nếu $u < v$, thì $f(u) \le f(v)$, và khi hai giá trị bằng nhau thì thứ tự được quyết định bởi $L_0$, trong đó $u$ đứng trước $v$. Vậy danh sách đã sắp xếp $L$ là một mở rộng tuyến tính, và $f \in \Delta_L$. Nếu $L \ne L'$, thì có một cặp $u, v$ có thứ tự khác nhau, và mỗi $f \in \Delta_L \cap \Delta_{L'}$ thỏa mãn $f(u) = f(v)$. Vậy thể tích của $\mathcal{O}(P)$ là $e(P)/n!$.
2. Vectơ $(U_{(1)}, \dots, U_{(n)})$ có phân phối đều trên đơn hình $0 \le t_1 \le \dots \le t_n \le 1$. Vậy với một điểm $f$ có phân phối đều trên $\Delta_L$, $f(x)$ có cùng phân phối với $U_{(k)}$, trong đó $k = r_L(x)$, và kỳ vọng của nó là $r_L(x)/(n + 1)$. Giá trị $\mathbb{E}\, U_{(k)}$ suy ra từ hàm mật độ $\frac{n!}{(k - 1)! \, (n - k)!} t^{k - 1} (1 - t)^{n - k}$ và tích phân beta. Mỗi $\Delta_L$ có trọng số $1/e(P)$ trong $\mathcal{O}(P)$, nên $g(x) = \frac{1}{e(P)} \sum_L \frac{r_L(x)}{n + 1} = \frac{\overline{r}(x)}{n + 1}$.
3. Nếu $f \in \Delta_L$ và $L$ có $x$ trước $y$, thì $f(x) \le f(y)$. Nếu $f \in \mathcal{O}(P)$ và $f(x) < f(y)$, thì mỗi $L$ với $f \in \Delta_L$ đều có $x$ trước $y$. Các điểm với $f(x) = f(y)$ có thể tích $0$. Vậy, sai khác một tập có thể tích $0$, phần của $\mathcal{O}(P)$ nằm trong nửa không gian là hợp của các $\Delta_L$ có $x$ trước $y$. Tỉ phần thể tích của phần này là $p(x, y)$.
4. Tập $\mathcal{O}(P)$ là giao của các nửa không gian đóng, nên nó lồi và compact. Nó chứa một tập $\Delta_L$ có thể tích dương, nên nó là một vật lồi. Siêu phẳng đi qua $g$. Phía đóng $f(y) - f(x) \ge g(y) - g(x)$ của nó nằm trong nửa không gian $f(x) \le f(y)$, vì $g(y) - g(x) = (\overline{r}(y) - \overline{r}(x))/(n + 1) \ge 0$. Theo bất đẳng thức Grünbaum và phần 3, $p(x, y) \ge (n/(n + 1))^n$. Cuối cùng, $\ln(1 + t) < t$ với $t > 0$, nên $n \ln(1 + 1/n) < 1$, và $(1 + 1/n)^n < e$. Vậy $(n/(n + 1))^n > 1/e$.
:::

::: solution exr:lnx-lean-extension
Phát biểu thứ nhất có hữu hạn trường hợp, nên `decide` kiểm tra tất cả các trường hợp đó. Phát biểu thứ hai là định lý `extend_partialOrder` của Mathlib [@mathlib2026], với cùng một phát biểu. Chứng minh của nó trong Mathlib dùng bổ đề Zorn.

```lean
import Mathlib

example : ∀ x y : Fin 3, (x = y ∨ (x = 0 ∧ y = 1)) → x ≤ y := by
  decide

example {α : Type*} (r : α → α → Prop) [IsPartialOrder α r] :
    ∃ s : α → α → Prop, IsLinearOrder α s ∧ r ≤ s :=
  extend_partialOrder r
```
:::
