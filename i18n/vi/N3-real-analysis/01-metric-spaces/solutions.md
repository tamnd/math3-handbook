---
title: Lời giải
source: content/N3-real-analysis/01-metric-spaces/solutions.md
source_hash: "3ee14c75"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ms-distances
1. Hiệu là $(3, -4)$, nên $d_1 = 7$, $d_2 = 5$ và $d_\infty = 4$.
2. Phương trình $|x_1| + |x_2| = \max(|x_1|, |x_2|)$ đúng khi và chỉ khi số nhỏ hơn trong hai số $|x_1|$ và $|x_2|$ bằng 0. Vậy các điểm đó là các điểm nằm trên hai trục tọa độ.
3. Với $(0, 0)$ và $(1, 1)$: $d_\infty = 1$, $d_2 = \sqrt 2$, $d_1 = 2$ và $2 d_\infty = 2$, và $1 \le \sqrt 2 \le 2 \le 2$. Tổng quát, $d_1 = 2 d_\infty$ khi và chỉ khi $|x_1 - y_1| = |x_2 - y_2|$, tức là khi đoạn thẳng từ $x$ đến $y$ song song với một đường chéo.
:::

::: answer chk:ms-metric-spaces
1. Đây không phải là một mêtric: $d(0, 2) = 4$, trong khi $d(0, 1) + d(1, 2) = 2$.
2. Tích vô hướng của hai điểm bằng 0, nên khoảng cách đường tròn lớn là $\arccos 0 = \pi/2$. Dây cung có độ dài $\sqrt{1 + 1} = \sqrt 2 \approx 1.414$, nhỏ hơn $\pi/2 \approx 1.571$.
3. Mêtric không gian con là mêtric rời rạc trên $Y$: hai điểm khác nhau của $Y$ có khoảng cách 1.
:::

::: answer chk:ms-function-spaces
1. $x_k - y_k = \tfrac1k - \tfrac{1}{k+1} = \tfrac{1}{k(k+1)}$, đạt giá trị lớn nhất tại $k = 1$, nên $d_\infty(x, y) = \tfrac12$. Các tổng riêng khử liên tiếp còn $1 - \tfrac{1}{N+1}$, nên tổng bằng 1. Đây không phải là một khoảng cách của $\ell^1$ vì $x$ và $y$ không thuộc $\ell^1$: chuỗi điều hòa phân kỳ.
2. $f - g = x - x^2 \ge 0$ trên $[0, 1]$, với giá trị lớn nhất $\tfrac14$ tại $x = \tfrac12$. Vậy $d_\infty(f, g) = \tfrac14$ và $d_1(f, g) = \int_0^1 (x - x^2) \, dx = \tfrac12 - \tfrac13 = \tfrac16$.
3. $\sum_k (1/\sqrt k)^2 = \sum_k 1/k$ phân kỳ, nên dãy này không thuộc $\ell^2$. Nó bị chặn bởi 1, nên nó thuộc $\ell^\infty$.
:::

::: answer chk:ms-hamming
1. Hai từ khác nhau tại các vị trí 1, 2 và 4, nên $d_H = 3$. Khoảng cách chỉnh sửa bằng 2: xóa chữ cái đầu tiên để được $\mathtt{0110}$, rồi thêm $\mathtt{0}$ vào cuối. Một phép chỉnh sửa là không đủ: một phép chèn hoặc một phép xóa làm thay đổi độ dài, còn một phép thay chỉ thay đổi một vị trí.
2. Bảng, với một hàng cho mỗi phần đầu của $\mathtt{abc}$ và một cột cho mỗi phần đầu của $\mathtt{ca}$:

| | $\varnothing$ | c | a |
| --- | --- | --- | --- |
| $\varnothing$ | 0 | 1 | 2 |
| a | 1 | 1 | 1 |
| b | 2 | 2 | 2 |
| c | 3 | 2 | 3 |

Vậy $d_E(\mathtt{abc}, \mathtt{ca}) = 3$.

3. Với $n = 5$ và $e = 1$, cận cho $6|C| \le 32$, nên $|C| \le 5$. Mã $\{\mathtt{00000}, \mathtt{11111}\}$ có khoảng cách tối thiểu $5 \ge 3$, nên nó sửa được một lỗi.
:::

::: answer chk:ms-p-adic
1. $360 = 2^3 \cdot 3^2 \cdot 5$, nên $|360|_2 = \tfrac18$, $|360|_3 = \tfrac19$, $|360|_5 = \tfrac15$ và $|360|_7 = 1$.
2. $\tfrac12 - 5 = -\tfrac92$ và $\tfrac12 - \tfrac1{11} = \tfrac{9}{22}$, nên cả hai khoảng cách 3-adic đều bằng $\tfrac19$.
3. Hình cầu là tập các số nguyên $x$ sao cho $9$ chia hết $x - 4$. Trong khoảng từ $-10$ đến $10$, đó là $-5$ và $4$.
:::

::: answer chk:ms-balls
1. Hình cầu là tập các $x$ với $|\arctan x| < 1$, tức là khoảng mở $(-\tan 1, \tan 1) \approx (-1.557, 1.557)$.
2. Ba khoảng cách giữa các điểm là $3$, $4$ và khoảng cách giữa $(3, 0)$ và $(0, 4)$, bằng 7 đối với $d_1$, 5 đối với $d_2$ và 4 đối với $d_\infty$. Vậy các đường kính là 7, 5 và 4.
3. Mỗi điểm $a$ với $\lVert a \rVert \le 1$ thỏa mãn $\lVert (3, 4) - a \rVert \ge 5 - \lVert a \rVert \ge 4$ theo @prop:ms-reverse-triangle, với dấu bằng tại $a = (\tfrac35, \tfrac45)$. Điểm này nằm trên đường tròn và trong hình tròn, nên cả hai khoảng cách đều bằng 4.
:::

::: answer chk:ms-isometries
1. Không: $|2x - 2y| = 2|x - y|$. Ánh xạ thứ hai cũng không phải là một phép nhúng đẳng cự, vì nó không phải là đơn ánh: $0$ và $2\pi$ có cùng ảnh.
2. Các khoảng cách trong các thừa số là $a = 3$ và $b = d_H(\mathtt{000}, \mathtt{110}) = 2$. Vậy $d_1 = 5$, $d_2 = \sqrt{13}$ và $d_\infty = 3$.
3. $d_2 \le d_1$ theo @eq:ms-plane-comparison, nên $c = 1$ thỏa mãn. Theo @lem:ms-cauchy-schwarz-sums, $|s| + |t| \le \sqrt 2 \sqrt{s^2 + t^2}$, nên $C = \sqrt 2$ thỏa mãn. Với các điểm $(0, 0)$ và $(1, 1)$, $d_1 = 2 = \sqrt 2 \, d_2$, nên không có $C$ nhỏ hơn nào thỏa mãn.
:::

## Bài tập

::: solution exr:ms-axioms-practice
1. Là một mêtric, theo @ex:ms-metric-from-injection, vì $x \mapsto x^3$ là đơn ánh.
2. Không phải mêtric: $d(1, \tfrac12) = 0$ mặc dù $1 \ne \tfrac12$. Tính đối xứng cũng không thỏa: $d(1, 0) = 1$ và $d(0, 1) = 2$.
3. Là một mêtric. Tính dương và tính đối xứng được kiểm tra trực tiếp. Với bất đẳng thức tam giác, $\sqrt{a + b} \le \sqrt a + \sqrt b$ với $a, b \ge 0$, vì bình phương của vế phải là $a + b + 2\sqrt{ab}$. Vậy $\sqrt{|x - z|} \le \sqrt{|x - y| + |y - z|} \le \sqrt{|x - y|} + \sqrt{|y - z|}$.
4. Không phải mêtric: $d((0, 0), (0, 1)) = 0$ với hai điểm khác nhau.
5. Là một mêtric, theo @ex:ms-metric-from-injection, vì $|\log(x/y)| = |\log x - \log y|$ và $\log$ là đơn ánh.
:::

::: solution exr:ms-sequence-distances
1. $d_1(x, 0) = \sum_{k \ge 1} 2^{1-k} = 2$, $d_2(x, 0) = (\sum_k 4^{1-k})^{1/2} = (4/3)^{1/2} = 2/\sqrt 3$, và $d_\infty(x, 0) = 1$.
2. $x_k - z_k$ bằng 0 với $k$ lẻ và bằng $2^{2-k}$ với $k$ chẵn, nên các hiệu là $1, \tfrac14, \tfrac1{16}, \dots$ tại các vị trí $2, 4, 6, \dots$. Do đó $d_1(x, z) = \tfrac43$, $d_2(x, z) = (\tfrac{16}{15})^{1/2} = 4/\sqrt{15}$ và $d_\infty(x, z) = 1$.
3. $1/k$ thuộc $\ell^2$ và $\ell^\infty$ nhưng không thuộc $\ell^1$. $(-1)^k$ chỉ thuộc $\ell^\infty$. $1/k^2$ thuộc cả ba.
:::

::: solution exr:ms-hamming-practice
1. Hai từ đầu tiên khác nhau tại các vị trí 2, 3, 6 và 7, nên khoảng cách bằng 4. $\mathtt{GATTACA}$ và $\mathtt{GACTATA}$ khác nhau tại các vị trí 3 và 6, nên khoảng cách bằng 2.
2. Thay đổi hai trong ba vị trí: $\mathtt{011}$, $\mathtt{110}$ và $\mathtt{000}$.
3. $\binom40 + \binom41 + \binom42 = 1 + 4 + 6 = 11$.
4. Vị trí $i$ của $u \oplus v$ bằng 1 khi và chỉ khi $u_i \ne v_i$, nên các chữ số 1 của $u \oplus v$ đánh dấu đúng các vị trí mà $d_H$ đếm.
:::

::: solution exr:ms-p-adic-practice
1. $\tfrac{3}{40} = \tfrac{3}{2^3 \cdot 5}$, nên các giá trị là $8$, $\tfrac13$, $5$ và $1$. Tích với $\tfrac{3}{40}$ là $8 \cdot \tfrac13 \cdot 5 \cdot \tfrac{3}{40} = 1$.
2. $2^{10} - 1 = 1023 = 3 \cdot 11 \cdot 31$. Vậy $|1023|_2 = 1$, $|1023|_3 = \tfrac13$ và $|1023|_{11} = \tfrac1{11}$.
3. Điều kiện nói rằng $25$ chia hết $x - 1$: các số nguyên đó là $1$, $26$, $51$ và $76$.
4. Với $n \ne 0$, $v_p(n) \ge 0$ là số mũ của $p$ trong $n$, nên $|n|_p = p^{-v_p(n)} \le 1$; và $|0|_p = 0$.
:::

::: solution exr:ms-truncated-metric
1. Nếu $d(x, y) \ge 1$ hoặc $d(y, z) \ge 1$, vế phải của bất đẳng thức tam giác ít nhất bằng $1 \ge d'(x, z)$. Ngược lại, nó bằng $d(x, y) + d(y, z) \ge d(x, z) \ge d'(x, z)$.
2. $\varphi(t) = t/(1 + t) = 1 - 1/(1 + t)$ tăng, nên $\varphi(d(x, z)) \le \varphi(d(x, y) + d(y, z))$, và
$$ \frac{a + b}{1 + a + b} = \frac{a}{1 + a + b} + \frac{b}{1 + a + b} \le \frac{a}{1 + a} + \frac{b}{1 + b} . $$
3. Cả hai mêtric đều không vượt quá 1. Với $r \le 1$, $\min(d, 1) < r$ khi và chỉ khi $d < r$. Với $r < 1$, $d/(1 + d) < r$ khi và chỉ khi $d < r/(1 - r)$.
4. $|x - y| \le C \min(|x - y|, 1)$ không đúng khi $|x - y| > C$.
:::

::: solution exr:ms-quadrilateral
1. Theo bất đẳng thức tam giác, $d(x, y) \le d(x, x') + d(x', y') + d(y', y)$, nên $d(x, y) - d(x', y') \le d(x, x') + d(y, y')$. Đổi vai trò của $(x, y)$ và $(x', y')$ cho ta cận của $d(x', y') - d(x, y)$.
2. Với $n = 1$ không có gì phải chứng minh. Nếu bất đẳng thức đúng cho $n$ điểm sau $x_0$, thì $d(x_0, x_{n+1}) \le d(x_0, x_n) + d(x_n, x_{n+1})$ theo bất đẳng thức tam giác, và giả thiết quy nạp chặn trên $d(x_0, x_n)$.
3. Đặt $x' = x$ và $y' = z$ trong phần 1, rồi đổi tên: $|d(x, y) - d(x, z)| \le d(y, z)$.
:::

::: solution exr:ms-ball-diameters
1. Ký hiệu $D$, $E$ và $S$ là các hình cầu đơn vị đóng của $d_1$, $d_2$ và $d_\infty$.

| Hình cầu | $d_1$ | $d_2$ | $d_\infty$ |
| --- | --- | --- | --- |
| $D$ | 2 | 2 | 2 |
| $E$ | $2\sqrt2$ | 2 | 2 |
| $S$ | 4 | $2\sqrt2$ | 2 |

Các giá trị đạt được tại $(\pm 1, 0)$ với $D$, tại $\pm(1/\sqrt2, 1/\sqrt2)$ và $(\pm 1, 0)$ với $E$, và tại $\pm(1, 1)$ với $S$; @eq:ms-plane-comparison cho các cận trên.

2. $d(y, z) \le d(y, x) + d(x, z) \le 2r$.
3. Các dãy $\pm(r, 0, 0, \dots)$ có khoảng cách $2r$. Trong không gian con $\{0, 5\}$ của $\mathbb{R}$, $\overline{B}(0, 1) = \{0\}$.
:::

::: solution exr:ms-railway
1. Trên một đường thẳng qua $P$, $d(x, y) = \lVert x - y \rVert \le \lVert x \rVert + \lVert y \rVert$. Ngược lại, $d(x, y) = \lVert x \rVert + \lVert y \rVert \ge \lVert x - y \rVert$.
2. Phần 1 cho tính dương, và tính đối xứng là hiển nhiên. Nếu $P$, $x$ và $z$ nằm trên một đường thẳng, $d(x, z) = \lVert x - z \rVert \le \lVert x - y \rVert + \lVert y - z \rVert \le d(x, y) + d(y, z)$. Nếu không, $d(x, z) = \lVert x \rVert + \lVert z \rVert$. Với $y = P$, vế phải cũng bằng giá trị này. Với $y \ne P$, $y$ nằm ngoài một trong hai đường thẳng, chẳng hạn đường thẳng qua $x$. Khi đó $d(x, y) = \lVert x \rVert + \lVert y \rVert$ và $d(y, z) \ge \lVert z \rVert - \lVert y \rVert$.
3. Một điểm $y$ nằm ngoài đường thẳng qua $P$ và $x$ thuộc $B(x, r)$ khi và chỉ khi $\lVert y \rVert < r - \lVert x \rVert$. Với $r \le \lVert x \rVert$, hình cầu là đoạn thẳng mở trên đường thẳng đó có tâm $x$ và độ dài $2r$; với $r > \lVert x \rVert$, nó gồm đoạn thẳng này và hình tròn mở bán kính $r - \lVert x \rVert$ tâm $P$. Hình cầu $B(P, r)$ là hình tròn Euclid.
:::

::: solution exr:ms-chord-arc
1. $\lVert u - w \rVert^2 = \lVert u \rVert^2 - 2 u \cdot w + \lVert w \rVert^2 = 2 - 2\cos\theta = 4 \sin^2(\theta/2)$, và $\sin(\theta/2) \ge 0$ với $\theta \in [0, \pi]$.
2. Với $0 \le t \le \pi/2$, $\tfrac{2}{\pi} t \le \sin t \le t$: hàm sin lõm trên đoạn đó, nên đồ thị của nó nằm trên dây cung từ $(0, 0)$ đến $(\pi/2, 1)$ và nằm dưới tiếp tuyến tại 0. Đặt $t = \theta/2$ và nhân với 2.
3. Các điểm xuyên tâm đối $u$ và $-u$ cho các giá trị lớn nhất: đường kính bằng $\pi$ đối với khoảng cách đường tròn lớn và bằng 2 đối với dây cung.
:::

::: solution exr:ms-isometry-practice
1. Một song ánh $f$ có $f(x) = f(y)$ khi và chỉ khi $x = y$, nên $d(f(x), f(y)) = d(x, y)$ đối với mêtric rời rạc, và $f$ là toàn ánh.
2. Một phép nhúng đẳng cự là đơn ánh, và một đơn ánh từ một tập hữu hạn vào chính nó là toàn ánh.
3. Một hoán vị các vị trí chuyển các vị trí khác nhau của $u$ và $v$ thành các vị trí khác nhau của các ảnh, nên nó giữ nguyên số lượng các vị trí đó. Việc lật các bit tại một tập vị trí cố định thay đổi cả hai từ tại cùng những vị trí, nên nó giữ nguyên các vị trí mà chúng trùng nhau. Với $n = 2$ có 2 hoán vị và 4 tập vị trí, và 8 hợp thành là các ánh xạ khác nhau. Chúng là 8 phép đối xứng của hình vuông có các đỉnh $\mathtt{00}$, $\mathtt{10}$, $\mathtt{11}$ và $\mathtt{01}$.
:::

::: solution exr:ms-edit-compute
1. Chương trình in ra $d_E(\mathtt{intention}, \mathtt{execution}) = 5$ và $d_E(\mathtt{sunday}, \mathtt{saturday}) = 3$.
2. Tại ô $(i, j)$, lùi về $(i - 1, j - 1)$ nếu số hạng đầu tiên của @eq:ms-edit-recursion cho giá trị nhỏ nhất, và ghi lại một phép thay nếu $a_i \ne b_j$. Nếu không, lùi về $(i - 1, j)$ với một phép xóa, hoặc về $(i, j - 1)$ với một phép chèn. Đảo ngược danh sách ở cuối. Với thứ tự kiểm tra này, chương trình tìm được năm phép thay cho cặp thứ nhất, $\mathtt{inten} \to \mathtt{execu}$, và cho cặp thứ hai là các phép chèn $\mathtt{a}$ và $\mathtt{t}$ sau $\mathtt{s}$ cùng phép thay $\mathtt{n} \to \mathtt{r}$.
3. Hàng $i$ chỉ cần hàng $i - 1$, nên hai mảng độ dài $n + 1$ là đủ. Các bước lùi ở phần 2 cần toàn bộ bảng.
:::

::: solution exr:ms-hamming-lean
Mathlib chứng minh ba sự kiện này cho mọi họ kiểu, nên chúng đúng cho các từ `Fin n → Bool`:

```lean
example (n : ℕ) (x y z : Fin n → Bool) :
    hammingDist x z ≤ hammingDist x y + hammingDist y z :=
  hammingDist_triangle x y z

example (n : ℕ) (x y : Fin n → Bool) :
    hammingDist x y = hammingDist y x :=
  hammingDist_comm x y

example (n : ℕ) (x : Fin n → Bool) : hammingDist x x = 0 :=
  hammingDist_self x
```
:::

::: hint exr:ms-lp-spaces
1. Với $b > 0$, hàm $g(a) = a^p/p + b^q/q - ab$ có $g'(a) = a^{p-1} - b$, nên giá trị nhỏ nhất của nó đạt tại $a_0 = b^{1/(p-1)}$. Tại đó $a_0^p = a_0 b = b^q$, nên $g(a_0) = b^q(\tfrac1p + \tfrac1q - 1) = 0$.
2. Cả hai vế thay đổi theo cùng một hệ số, nên ta lấy $\lVert x \rVert_p = \lVert y \rVert_q = 1$. Phần 1 cho $\sum_k |x_k y_k| \le \tfrac1p + \tfrac1q = 1$.
3. Với $S_N = \sum_{k \le N} |x_k + y_k|^p$ và $(p - 1)q = p$, phần 2 cho $S_N \le (\lVert x \rVert_p + \lVert y \rVert_p) S_N^{1/q}$. Chia cho $S_N^{1/q}$ và cho $N \to \infty$.
4. Áp dụng phần 3 cho $x - y$ và $y - z$.
5. Với $\lVert x \rVert_p = 1$, mỗi $|x_k| \le 1$, nên $|x_k|^r \le |x_k|^p$ và $\sum_k |x_k|^r \le 1$.
:::

::: hint exr:ms-sequence-ultrametric
1. Gọi $m$ và $m'$ là các vị trí đầu tiên mà $x, y$ và $y, z$ khác nhau. Trước vị trí $\min(m, m')$ cả ba dãy trùng nhau, nên $d(x, z) \le 2^{-\min(m, m')} = \max(d(x, y), d(y, z))$.
2. $d(x, y) \le 2^{-m}$ nghĩa là $x$ và $y$ không khác nhau trước vị trí $m$, nên $m - 1$ số hạng đầu tiên trùng nhau. Số hạng thứ $m$ chia hình cầu thành hai hình cầu bán kính $2^{-m-1}$.
3. Nếu $m$ là vị trí khác nhau đầu tiên, $f(x) - f(y) = \pm 2 \cdot 3^{-m} + \sum_{k > m} 2(x_k - y_k) 3^{-k}$, và tổng có giá trị tuyệt đối không vượt quá $3^{-m}$.
4. Hai dãy 0-1 khác nhau sai khác 1 tại một vị trí nào đó và sai khác nhiều nhất 1 tại mỗi vị trí.
:::

::: hint exr:ms-indel-distance
1. Trong một danh sách ngắn nhất, không có chữ cái được chèn vào nào bị xóa sau đó. Các chữ cái của $s$ không bao giờ bị xóa tạo thành một dãy con chung độ dài $\ell \le L$, và danh sách có $(m - \ell) + (n - \ell)$ phép chỉnh sửa. Ngược lại, giữ lại một dãy con chung dài nhất rồi xóa và chèn phần còn lại.
2. Làm theo chứng minh của @thm:ms-edit-distance.
3. Một phép thay là một phép xóa và một phép chèn. Với $\mathtt{a}$ và $\mathtt{b}$, $d_E = 1$ và $d_{ID} = 2$.
4. $D(i, j) = D(i - 1, j - 1)$ khi $a_i = b_j$, và bằng $\min(D(i - 1, j), D(i, j - 1)) + 1$ trong trường hợp ngược lại. Với $\mathtt{flaw}$ và $\mathtt{lawn}$, $L = 3$ và $d_{ID} = 2$.
:::

::: solution exr:ms-hamming-perfect
1. $x_1$ chỉ xuất hiện trong $s_1$, $x_2$ chỉ trong $s_2$ và $x_4$ chỉ trong $s_3$, nên các phương trình xác định chúng từ $x_3$, $x_5$, $x_6$ và $x_7$.
2. Mỗi $s_j$ của $c \oplus c'$ là tổng của các bit tương ứng của $c$ và $c'$ theo modulo 2. Theo @exr:ms-hamming-practice, $d_H(c, c')$ là số chữ số 1 của $c \oplus c'$, và $d_H(c, \mathtt{0000000})$ là số chữ số 1 của $c$.
3. Một chữ số 1 duy nhất tại vị trí $i$ cho $s_1 + 2s_2 + 4s_3 = i \ne 0$. Các chữ số 1 tại các vị trí $i \ne j$ cho các chữ số nhị phân của $i$ và $j$ cộng theo modulo 2, kết quả này khác không. Từ $\mathtt{1110000}$ thuộc $C$.
4. $16 \cdot (1 + 7) = 2^7$, và 16 tập rời nhau $S_c$ có tổng cộng 128 từ.
5. Lật vị trí $i$ cộng các chữ số nhị phân của $i$ vào $(s_1, s_2, s_3)$. Với $\mathtt{1111010}$, $(s_1, s_2, s_3) = (0, 1, 0)$, nên $i = 2$ và từ mã là $\mathtt{1011010}$.
:::

::: hint exr:ms-kuratowski
1. Theo @prop:ms-reverse-triangle, $|d(z, x) - d(z, a)| \le d(x, a)$.
2. $|f_x(z) - f_y(z)| = |d(z, x) - d(z, y)| \le d(x, y)$, với dấu bằng tại $z = y$.
3. Phần 1 và 2.
4. Lập luận tương tự nhưng không có $a$.
5. Với $X = \{x_1, \dots, x_n\}$, $B(X)$ là $\mathbb{R}^n$ với $d_\infty$, và phần 4 đưa $x$ tới $(d(x_1, x), \dots, d(x_n, x))$.
:::

::: hint exr:ms-ostrowski
1. $\lVert 1 \rVert^2 = \lVert 1 \rVert \ne 0$ cho $\lVert 1 \rVert = 1$, và $\lVert -1 \rVert^2 = \lVert 1 \rVert$. Khi đó $\lVert n \rVert \le n \lVert 1 \rVert$ theo bất đẳng thức tam giác, và $\lVert a/b \rVert = \lVert a \rVert / \lVert b \rVert$.
2. Viết $m^k = \sum_{i=0}^{L} a_i n^i$ với các chữ số $0 \le a_i < n$ và $n^L \le m^k$, nên $L \le k \log m / \log n$. Khi đó $\lVert m \rVert^k \le \sum_i \lVert a_i \rVert \lVert n \rVert^i \le (L + 1)\, n \max(1, \lVert n \rVert)^L$. Căn bậc $k$ của $(1 + k \log m / \log n)\, n$ tiến tới 1.
3. Phần 2 với $m = n_0$ cho $1 < \lVert n_0 \rVert \le \max(1, \lVert n \rVert)^{\log n_0 / \log n}$, nên $\lVert n \rVert > 1$. Khi đó phần 2 cho $\lVert m \rVert^{1/\log m} \le \lVert n \rVert^{1/\log n}$, và đổi vai trò của $m$ và $n$ cho ta đẳng thức. Gọi giá trị chung là $e^\alpha$ với $\alpha > 0$, khi đó $\lVert n \rVert = n^\alpha$. Từ đó $2^\alpha = \lVert 1 + 1 \rVert \le 2$.
4. $\lVert x + y \rVert^k \le \sum_{i=0}^{k} \lVert \tbinom{k}{i} \rVert \lVert x \rVert^i \lVert y \rVert^{k-i} \le (k + 1) \max(\lVert x \rVert, \lVert y \rVert)^k$; lấy căn bậc $k$ và cho $k \to \infty$. Các số nguyên với $\lVert n \rVert < 1$ đóng đối với phép cộng và phép nhân với số nguyên, và chúng chứa một số nguyên khác không, vì nếu không thì giá trị tuyệt đối là tầm thường. Vậy chúng là các bội của phần tử dương nhỏ nhất $p$ của chúng. Nếu $p = ab$ với $1 < a, b < p$, thì $\lVert a \rVert = \lVert b \rVert = 1$ và $\lVert p \rVert = 1$, điều này sai; vậy $p$ là số nguyên tố. Viết $n = p^k m$ với $p \nmid m$: khi đó $\lVert m \rVert = 1$ và $\lVert n \rVert = \lVert p \rVert^k = |n|_p^\alpha$.
:::
