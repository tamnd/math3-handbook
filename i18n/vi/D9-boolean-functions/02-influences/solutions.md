---
title: "Lời giải"
source: content/D9-boolean-functions/02-influences/solutions.md
source_hash: "747bd3ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:infl-opening

1. Người bỏ phiếu 1 quyết định khi bốn người kia chia đều hai và hai. Điều này xảy ra trong $\binom{4}{2} = 6$ của $16$ bộ phiếu.
2. Không. Nếu hai thành viên kia bỏ phiếu giống nhau thì họ quyết định ủy ban thứ nhất, và phiếu của người bỏ phiếu 1 không thay đổi gì.
3. Ánh xạ $x \mapsto -x$ là một song ánh của hình lập phương, nên $-x$ có phân phối đều khi $x$ có phân phối đều. Vì $f(-x) = -f(x)$, $f(x) = -1$ khi và chỉ khi $f(-x) = 1$. Vậy $\Pr[f = -1] = \Pr[f = 1] = \frac{1}{2}$.
:::

::: answer chk:infl-influence

1. $\mathrm{OR}_2$ chỉ bằng $1$ tại $(1, 1)$. Tọa độ $i$ là tọa độ then chốt khi và chỉ khi tọa độ kia bằng $1$, nên $\operatorname{Inf}_i[\mathrm{OR}_2] = \frac{1}{2}$ và $\mathbf{I}[\mathrm{OR}_2] = 1$.
2. Việc đổi một dấu làm đổi giá trị của hàm chẵn lẻ, nên cả $12$ cạnh có hai giá trị.
3. $-f(x) \ne -f(y)$ khi và chỉ khi $f(x) \ne f(y)$. Với $g$, dùng $-(x^{\oplus i}) = (-x)^{\oplus i}$: $g(x) \ne g(x^{\oplus i})$ khi và chỉ khi $f(y) \ne f(y^{\oplus i})$ với $y = -x$, và $y$ có phân phối đều.
:::

::: answer chk:infl-derivative

1. $D_1 f = 3 + x_2$ và $D_2 f = x_1$. Vậy $\operatorname{Inf}_1[f] = \mathbb{E}[(3 + x_2)^2] = 9 + 1 = 10$ và $\operatorname{Inf}_2[f] = 1$. Theo các hệ số, $3^2 + 1^2 = 10$ và $1^2 = 1$.
2. Các hệ số là $\frac{1}{2}$ tại $\emptyset$, $\{1\}$, $\{2\}$ và $-\frac{1}{2}$ tại $\{1, 2\}$. Vậy $\mathbf{I} = 1 \cdot \frac{1}{4} + 1 \cdot \frac{1}{4} + 2 \cdot \frac{1}{4} = 1$.
3. Có. Nếu $x \le y$ và $\mathrm{AND}_3(y) = -1$ thì $y = (-1, -1, -1)$, nên $x = y$. Hệ số là $\mathbb{E}[f x_1] = -2 \cdot \frac{1}{8} \cdot (-1) = \frac{1}{4}$, vì $f = 1 - 2 \cdot 1_{\{(-1, -1, -1)\}}$. Tọa độ $1$ là tọa độ then chốt khi $x_2 = x_3 = -1$, với xác suất $\frac{1}{4}$. Hai số bằng nhau.
:::

::: answer chk:infl-poincare

1. $\Pr[f = -1] = \frac{1}{8}$, nên $\mathbb{E}[f] = \frac{3}{4}$ và $\operatorname{Var}(f) = 1 - \frac{9}{16} = \frac{7}{16}$. Mỗi độ ảnh hưởng là $\frac{1}{4}$, nên $\mathbf{I}[f] = \frac{3}{4}$. Hiệu là $\frac{5}{16}$.
2. $\operatorname{Var}(f) = 1 + c^2$ và $\mathbf{I}[f] = 1 + 2 c^2$. Chúng chỉ bằng nhau khi $c = 0$.
3. $\operatorname{Var}(f) = 4 \cdot \frac{1}{10} \cdot \frac{9}{10} = 0.36$. Vậy $\mathbf{I}[f] \ge 0.36$, và có một tọa độ có độ ảnh hưởng ít nhất là $0.036$.
:::

::: answer chk:infl-majority

1. $7 \cdot \binom{6}{3} / 2^6 = 7 \cdot 20 / 64 = \frac{35}{16}$, như trong bảng.
2. Với $n = 1$, $\hat{f}(\{1\}) = 1 = \mathbb{E}|x_1|$, là dấu bằng, và $x_1 = \mathrm{Maj}_1$. Với $n = 3$, vế trái là $1$ và $\mathbb{E}|x_1 + x_2 + x_3| = \frac{3}{2}$, nên không có dấu bằng.
3. $\mathbf{I}[\mathrm{Maj}_9] = 9 \cdot \binom{8}{4} / 2^8 = \frac{630}{256} \approx 2.461$, và $\frac{9}{4} = 2.25$.
:::

::: answer chk:infl-edges

1. $a = 2$ và $e(A) = 1$, nên $|\partial A| = 4 \cdot 2 - 2 = 6$. Cận là $2 (4 - \log_2 2) = 6$. Tập này là một hình lập phương con có số chiều $1$, và cận là chặt.
2. $|\partial A|$ là một số nguyên. Số $3(n - \log_2 3)$ thì không, vì $\log_2 3$ là số vô tỉ: $2^p = 3^q$ không có nghiệm nguyên dương.
3. Bất đẳng thức Poincaré cho $4 \cdot \frac{3}{4} \cdot \frac{1}{4} = 0.75$, và $2 \cdot \frac{3}{4} \log_2 \frac{4}{3} \approx 0.623$. Cận Poincaré lớn hơn. Phần bù, với $\alpha' = \frac{1}{4}$, cho $1$, tốt hơn cả hai.
:::

::: answer chk:infl-tribes

1. $\Pr[\mathrm{Tribes}_{2, 2} = 1] = (\frac{3}{4})^2 = \frac{9}{16}$, nên $\Pr[\mathrm{Tribes}_{2, 2} = -1] = \frac{7}{16}$. Mỗi độ ảnh hưởng là $2^{-1} \cdot \frac{3}{4} = \frac{3}{8}$.
2. Không có tọa độ nào. Việc đổi một tọa độ làm đổi nhiều nhất một bộ lạc, và bộ lạc “đúng” còn lại giữ cho kết quả là “đúng”.
3. $(1 - 2^{-w})^s$ xấp xỉ $e^{-s 2^{-w}}$, và số này bằng $\frac{1}{2}$ khi $s 2^{-w} = \ln 2$. Phần 1 của @prop:infl-tribes làm cho điều này chính xác.
:::

::: answer chk:infl-product

1. $\mathbb{E}_1 f = x_2 \mathbb{E}_1 x_1 = 0$ và $\mathbb{E}_2 f = 0$, nên $\operatorname{Var}_1 f = \operatorname{Var}_2 f = \mathbb{E}_1[(x_1 x_2)^2] = 1$. Với $i \ge 3$, $\mathbb{E}_i f = f$ và $\operatorname{Var}_i f = 0$. Điều này phù hợp với $(D_1 f)^2 = x_2^2 = 1$.
2. Theo phần 3 của @prop:infl-product, $\operatorname{Inf}_1[f] = \operatorname{Var}(X_1) = \frac{1}{12}$, và $\operatorname{Var}(f) = \frac{1}{6} = \mathbf{I}[f]$.
3. Các bước $\Delta_k$ cho biết các tọa độ, mỗi lần một tọa độ, nên chứng minh cần một thứ tự nào đó. Mỗi thứ tự cho một chứng minh, với các bước khác nhưng với cùng cận $\sum_k \operatorname{Inf}_k[f]$.
:::

## Bài tập

::: solution exr:infl-or
Tọa độ $i$ là tọa độ then chốt tại $x$ khi và chỉ khi mọi tọa độ khác bằng $1$: khi đó một mình $x_i$ quyết định $x$ có phải là điểm $(1, \dots, 1)$ hay không. Vậy $\operatorname{Inf}_i[\mathrm{OR}_n] = 2^{1-n}$ và $\mathbf{I}[\mathrm{OR}_n] = n 2^{1-n}$.

Các hàm $f$ và $-f$ có cùng các tọa độ then chốt tại mỗi điểm, nên $\mathbf{I}[-f] = \mathbf{I}[f]$. Lấy $g = -\mathrm{OR}_n$, hàm chỉ bằng $-1$ trên tập $B = \{(1, \dots, 1)\}$ có $\mu(B) = 2^{-n}$. Khi đó @eq:infl-isoperimetry cho $\mathbf{I}[g] \ge 2 \cdot 2^{-n} \cdot n = n 2^{1-n}$, và đây là dấu bằng. Đây là trường hợp của một hình lập phương con có số chiều $0$.

$\Pr[\mathrm{OR}_n = 1] = 2^{-n}$, nên $\mathbb{E}[\mathrm{OR}_n] = 2^{1-n} - 1$ và $\operatorname{Var}(\mathrm{OR}_n) = 1 - (1 - 2^{1-n})^2 = 2^{2-n}(1 - 2^{-n})$. Thương $\mathbf{I} / \operatorname{Var}$ là $\frac{n}{2(1 - 2^{-n})}$: bằng $1$ với $n = 1$, bằng $\frac{4}{3}$ với $n = 2$, và nó tăng như $\frac{n}{2}$.
:::

::: solution exr:infl-parity
Với $i \in S$, việc đổi $x_i$ làm đổi dấu của $\chi_S(x)$ tại mọi điểm. Vậy $i$ là tọa độ then chốt ở khắp nơi và $\operatorname{Inf}_i[\chi_S] = 1$. Với $i \notin S$, giá trị không đổi, nên $\operatorname{Inf}_i[\chi_S] = 0$. Do đó $\mathbf{I}[\chi_S] = k$. Theo @prop:infl-fourier, hệ số duy nhất là $\hat{\chi_S}(S) = 1$. Vậy $\operatorname{Inf}_i = 1$ khi và chỉ khi $i \in S$, và $\mathbf{I} = |S| \cdot 1 = k$.
:::

::: solution exr:infl-zero
$\operatorname{Inf}_i[f] = 2^{-n} \sum_x (D_i f(x))^2$ là một tổng các bình phương, mỗi bình phương có trọng số $2^{-n} > 0$. Nếu tổng này bằng $0$ thì $D_i f(x) = 0$ tại mỗi $x$, tức là $f(x^{i \to 1}) = f(x^{i \to -1})$. Chiều ngược lại là rõ ràng. Trên một không gian tích với một độ đo tổng quát, chỉ còn lại “hầu khắp nơi”, như phần 1 của @prop:infl-product nói.
:::

::: solution exr:infl-majority-seven
Người bỏ phiếu $1$ quyết định khi và chỉ khi sáu người kia chia đều ba và ba. Điều này xảy ra trong $\binom{6}{3} = 20$ của $64$ bộ phiếu, nên $\operatorname{Inf}_1[\mathrm{Maj}_7] = \frac{20}{64} = \frac{5}{16}$. Theo tính đối xứng, cả bảy độ ảnh hưởng bằng nhau, và $\mathbf{I}[\mathrm{Maj}_7] = \frac{35}{16} = 2.1875$. Các cận ở phần 3 của @thm:infl-majority là $\sqrt{3.5} \approx 1.871$ và $\sqrt{7} \approx 2.646$, và $\sqrt{14 / \pi} \approx 2.111$. Thương $2.1875 / 2.111 \approx 1.036$ nằm trong bảng của @sec:infl-majority.
:::

::: solution exr:infl-subcube
$A$ có $2^{n-k}$ điểm. Mỗi điểm có $n - k$ điểm kề trong $A$, khi ta đổi một tọa độ tự do, và $k$ điểm kề ở ngoài, khi ta đổi một tọa độ cố định. Vậy $e(A) = \frac{1}{2}(n - k) 2^{n-k}$ và $|\partial A| = k 2^{n-k}$. Khi đó $2 e(A) + |\partial A| = n 2^{n-k} = n |A|$, như trong @eq:infl-degree-count.

Cho $i$ là một tọa độ tự do. Khi đó $x$ và $x^{\oplus i}$ cùng nằm trong $A$ hoặc cùng ở ngoài, nên $\operatorname{Inf}_i[f] = 0$. Cho $i$ là tọa độ cố định. Khi đó $f(x) \ne f(x^{\oplus i})$ khi và chỉ khi một trong hai điểm $x$, $x^{\oplus i}$ nằm trong $A$, tức là khi $x$ trùng với các giá trị cố định tại $k - 1$ tọa độ cố định còn lại. Vậy $\operatorname{Inf}_i[f] = 2^{1-k}$, và $\mathbf{I}[f] = k 2^{1-k}$. Số này là $2 |\partial A| / 2^n$, và nó là $2 \alpha \log_2 (1/\alpha)$ với $\alpha = 2^{-k}$.
:::

::: solution exr:infl-random
Cố định $x$ và $i$. Các giá trị $f(x)$ và $f(x^{\oplus i})$ độc lập và có phân phối đều, nên chúng khác nhau với xác suất $\frac{1}{2}$. Trung bình của $\operatorname{Inf}_i[f] = 2^{-n} \sum_x 1[f(x) \ne f(x^{\oplus i})]$ là $\frac{1}{2}$, và trung bình của $\mathbf{I}[f]$ là $\frac{n}{2}$.

Theo các hệ số, $\hat{f}(S) = 2^{-n} \sum_x f(x) \chi_S(x)$. Trong trung bình của bình phương, các số hạng với $x \ne y$ triệt tiêu, vì $\mathbb{E}[f(x) f(y)] = 0$. Vậy trung bình của $\hat{f}(S)^2$ là $2^{-2n} \cdot 2^n = 2^{-n}$ với mỗi $S$. Theo @prop:infl-fourier, trung bình của $\mathbf{I}[f]$ là $2^{-n} \sum_S |S| = 2^{-n} \cdot n 2^{n-1} = \frac{n}{2}$. Với $n = 2$, trung bình trên cả $16$ hàm là $1$.
:::

::: solution exr:infl-level-one
Theo @thm:wcub-parseval, $\sum_S \hat{f}(S)^2 = \mathbb{E}[f^2] = 1$ với $f$ là hàm Boole. Tổng trên các tập $\{i\}$ là một phần của tổng này, nên nó không vượt quá $1$.

Với một hàm Boole tăng $f$, @prop:infl-monotone cho $\operatorname{Inf}_i[f] = \hat{f}(\{i\})$, nên $\sum_i \operatorname{Inf}_i[f]^2 \le 1$. Nếu $m$ tọa độ có độ ảnh hưởng ít nhất là $t$ thì $m t^2 \le 1$, nên $m \le 1 / t^2$. Theo bất đẳng thức Cauchy-Schwarz cho $n$ số, $\mathbf{I}[f] = \sum_i \operatorname{Inf}_i[f] \le \sqrt{n} \big( \sum_i \operatorname{Inf}_i[f]^2 \big)^{1/2} \le \sqrt{n}$. Cận này trùng với cận trên ở phần 3 của @thm:infl-majority. Theo giới hạn ở đó, với $n$ lớn hàm đa số đạt khoảng $\sqrt{2 / \pi} \approx 0.80$ của cận này.
:::

::: solution exr:infl-balanced-search

1. Một hàm cân bằng được cho bởi tập gồm $2^{n-1}$ điểm mà tại đó nó bằng $-1$. Chương trình `BalancedMinMax` của examples/D9/influence duyệt cả $\binom{16}{8} = 12870$ tập như vậy với $n = 4$, và cả $\binom{32}{16} = 601080390$ tập với $n = 5$. Với mỗi tập và mỗi tọa độ, nó dùng các phép toán trên bit để đếm số điểm mà tại đó tọa độ ấy là tọa độ then chốt. Phép thử `TestBalancedMinMax` kiểm tra các kết quả, được ghi trong bảng dưới đây.
2. Một hàm đối xứng $f$ bằng $-1$ tại các điểm có $j$ tọa độ bằng $-1$ với $j$ thuộc một tập $K \subseteq \{0, \dots, n\}$. Nó cân bằng khi $\sum_{j \in K} \binom{n}{j} = 2^{n-1}$. Với $n = 4$, chỉ $K = \{1, 3\}$ và $K = \{0, 2, 4\}$ thỏa mãn, cho hàm chẵn lẻ và phủ định của nó, với $\operatorname{MaxInf} = 1$. Với $n = 5$ có tám tập $K$. Các tập tốt nhất là $\{3, 4, 5\}$ và $\{0, 1, 2\}$, cho $\mathrm{Maj}_5$ và $-\mathrm{Maj}_5$ với $\frac{3}{8}$, giá trị nhỏ nhất ở phần 1. Các tập khác cho $\frac{1}{2}$, $\frac{7}{8}$ hoặc $1$. Vậy trên $4$ bit, các hàm đối xứng còn xa mới là tốt nhất, và trên $5$ bit, hàm đa số nằm trong số các hàm tốt nhất.

| $n$ | số hàm cân bằng | $\operatorname{MaxInf}$ nhỏ nhất | số hàm đạt giá trị đó | $\frac{1}{n}$ |
| --- | --- | --- | --- | --- |
| $1$ | $2$ | $1$ | $2$ | $1$ |
| $2$ | $6$ | $1$ | $6$ | $0.5$ |
| $3$ | $70$ | $\frac{1}{2}$ | $32$ | $0.333$ |
| $4$ | $12870$ | $\frac{1}{2}$ | $2840$ | $0.25$ |
| $5$ | $601080390$ | $\frac{3}{8}$ | $103296$ | $0.2$ |

Trên $4$ bit, $\mathrm{Maj}_3(x_1, x_2, x_3)$ đạt $\frac{1}{2}$. Trên $5$ bit, $\mathrm{Maj}_5$ đạt $\frac{3}{8}$. Cận $\frac{1}{n}$ từ bất đẳng thức Poincaré không đạt được với $n \ge 2$.
:::

::: solution exr:infl-poincare-equality
Với $f = x_1$: $\operatorname{Var}(f) = 1$, và $\operatorname{Inf}_1[f] = 1$ là độ ảnh hưởng khác không duy nhất. Với $f = (x_1 + x_2)/\sqrt{2}$: $\operatorname{Var}(f) = \frac{1}{2} + \frac{1}{2} = 1$, và $D_1 f = D_2 f = \frac{1}{\sqrt{2}}$, nên $\mathbf{I}[f] = \frac{1}{2} + \frac{1}{2} = 1$. Cả hai hàm có bậc $1$, đúng như trường hợp dấu bằng trong @thm:infl-poincare nói.

Một hàm Boole $f$ đạt dấu bằng có bậc không quá $1$. Theo phần 1 của @exr:infl-mean-zero, nó là một hằng số, $x_i$ hoặc $-x_i$, và mọi hàm này đều cho dấu bằng: $0 = 0$ hoặc $1 = 1$.
:::

::: solution exr:infl-symmetric-threshold

1. Cho $\sigma$ là phép chuyển vị của $i$ và $j$, và $y = x^{\sigma}$ với $y_k = x_{\sigma(k)}$. Ánh xạ $x \mapsto y$ là một song ánh, và $(x^{\oplus j})^{\sigma} = y^{\oplus i}$. Vậy $f(x) \ne f(x^{\oplus j})$ khi và chỉ khi $f(y) \ne f(y^{\oplus i})$. Vì $y$ có phân phối đều, $\operatorname{Inf}_j[f] = \operatorname{Inf}_i[f]$.
2. Một hàm đối xứng $f$ có dạng $f(x) = g(k(x))$, trong đó $k(x)$ là số tọa độ bằng $-1$, vì hai điểm có cùng $k$ chỉ khác nhau một hoán vị. Cho $j < j'$. Lấy $x$ có $-1$ ở $j$ vị trí đầu và $y$ có $-1$ ở $j'$ vị trí đầu. Khi đó $y \le x$, nên $g(j') = f(y) \le f(x) = g(j)$. Vậy $g$ giảm. Một hàm giảm trên $\{0, \dots, n\}$ với các giá trị $\pm 1$ bằng $-1$ đúng từ một $t$ nào đó trở đi, với $t = n + 1$ khi nó không bao giờ bằng $-1$.
3. Tọa độ $i$ là tọa độ then chốt đối với $T_t$ khi và chỉ khi có đúng $t - 1$ tọa độ trong $n - 1$ tọa độ kia bằng $-1$. Khi đó $x_i = -1$ cho $t$ và giá trị $-1$, còn $x_i = 1$ cho $t - 1$ và giá trị $1$. Vậy $\operatorname{Inf}_i[T_t] = \binom{n-1}{t-1} / 2^{n-1}$, với $\binom{n-1}{-1} = \binom{n-1}{n} = 0$. Hệ số nhị thức lớn nhất khi $t - 1 = \lfloor (n-1)/2 \rfloor$ hoặc $\lceil (n-1)/2 \rceil$. Với $n$ lẻ, đó là $t = \frac{n+1}{2}$, tức là hàm đa số. Với $n = 5$, các độ ảnh hưởng của $T_1, \dots, T_5$ là $\frac{1}{16}, \frac{1}{4}, \frac{3}{8}, \frac{1}{4}, \frac{1}{16}$.
:::

::: solution exr:infl-recursive-majority
Mỗi $R_h$ là hàm lẻ, $R_h(-x) = -R_h(x)$, theo quy nạp, vì $\mathrm{Maj}_3$ là hàm lẻ. Vì $x \mapsto -x$ đưa một điểm có phân phối đều thành một điểm có phân phối đều, mỗi bản sao của $R_{h-1}$ bằng $1$ hoặc $-1$ với xác suất $\frac{1}{2}$.

Cho $x_1$ nằm trong khối thứ nhất. Việc đổi $x_1$ làm đổi $R_h$ khi và chỉ khi nó làm đổi bản sao thứ nhất của $R_{h-1}$ và hai bản sao kia khác nhau. Hai biến cố này phụ thuộc vào các khối bit rời nhau, nên chúng độc lập. Biến cố thứ hai có xác suất $\frac{1}{2}$. Theo quy nạp, $\operatorname{Inf}_1[R_h] = \frac{1}{2} \operatorname{Inf}_1[R_{h-1}] = 2^{-h}$, với $\operatorname{Inf}_1[R_0] = 1$. Điều này cũng đúng với mỗi tọa độ, theo cùng lập luận trong khối của nó. Vậy $\mathbf{I}[R_h] = 3^h 2^{-h} = (3/2)^h = n^{\log_3 (3/2)} \approx n^{0.369}$. Với $h = 2$, đó là $\frac{9}{4}$, số trong @sec:infl-opening. Nó tăng chậm hơn nhiều so với $\mathbf{I}[\mathrm{Maj}_n] \approx 0.8 \sqrt{n}$.
:::

::: solution exr:infl-entropy

1. Theo quy tắc dây chuyền, $H(X) = \sum_i H(X_i \mid X_1, \dots, X_{i-1})$. Danh sách $X_{-i}$ chứa $X_1, \dots, X_{i-1}$, nên $H(X_i \mid X_{-i}) \le H(X_i \mid X_1, \dots, X_{i-1})$. Cộng theo $i$.
2. Cố định một giá trị $z$ của $X_{-i}$ có xác suất dương. Các điểm của $A$ có $X_{-i} = z$ là một điểm, hoặc là hai đầu của một cạnh theo hướng $i$. Khi biết $X_{-i} = z$, $X_i$ có phân phối đều trên một hoặc hai giá trị, nên entropy của nó là $0$ hoặc $1$. Nó bằng $1$ khi và chỉ khi cả điểm $X$ và điểm $X^{\oplus i}$ đều nằm trong $A$. Vậy $H(X_i \mid X_{-i}) = \Pr[X^{\oplus i} \in A]$.
3. Số các $x \in A$ có $x^{\oplus i} \in A$ bằng hai lần số cạnh theo hướng $i$ bên trong $A$. Vậy $\sum_i \Pr[X^{\oplus i} \in A] = 2 e(A) / |A|$. Phần 1 cho $2 e(A) / |A| \le \log_2 |A|$.
:::

::: solution exr:infl-transitive

1. Đặt $y = x^{\sigma}$, một điểm có phân phối đều. Khi đó $(x^{\oplus \sigma(i)})^{\sigma} = y^{\oplus i}$, vì tọa độ $\sigma(i)$ của $x$ là tọa độ $i$ của $y$. Vậy $f(x) \ne f(x^{\oplus \sigma(i)})$ khi và chỉ khi $f(y) \ne f(y^{\oplus i})$, và $\operatorname{Inf}_{\sigma(i)}[f] = \operatorname{Inf}_i[f]$.
2. Theo phần 1, mọi độ ảnh hưởng bằng nhau, nên $\operatorname{Inf}_i[f] = \mathbf{I}[f] / n \ge \operatorname{Var}(f) / n$ với mọi $i$, theo @thm:infl-poincare.
3. Một hoán vị các thành viên trong một bộ lạc là một phép đối xứng, và một hoán vị di chuyển các bộ lạc theo từng khối cũng vậy. Để đưa $i \in T_c$ đến $j \in T_d$, trước hết đổi chỗ hai khối $T_c$ và $T_d$, rồi đưa ảnh của $i$ đến $j$ bên trong $T_d$.
:::

::: solution exr:infl-mean-zero

1. Cho $f = a_0 + \sum_i a_i x_i$ là hàm Boole. Khi đó $f(x) - f(x^{\oplus i}) = 2 a_i x_i$, số này là $0$ hoặc $\pm 2$, nên $a_i \in \{-1, 0, 1\}$. Theo @thm:wcub-parseval, $a_0^2 + \sum_i a_i^2 = 1$. Nếu có một $a_i = \pm 1$ thì mọi hệ số khác bằng $0$ và $f = \pm x_i$. Trong trường hợp ngược lại, $f = a_0 = \pm 1$.
2. $\operatorname{Var}(f) = 1 - \mathbb{E}[f]^2 = 1$, nên $\mathbf{I}[f] \ge 1$ theo @thm:infl-poincare. Nếu $\mathbf{I}[f] = 1$, trường hợp dấu bằng cho bậc không quá $1$. Theo phần 1, $f$ là $\pm x_i$, vì một hằng số có trung bình $\pm 1$. Ngược lại, $\mathbf{I}[\pm x_i] = 1$. Một phép duyệt trên $70$ hàm cân bằng của $3$ bit tìm thấy đúng $6$ hàm có $\mathbf{I} = 1$: $\pm x_1$, $\pm x_2$, $\pm x_3$.
:::

::: solution exr:infl-subcube-equality
Chứng minh đi theo phép quy nạp của @thm:infl-edge-isoperimetry. Theo @eq:infl-degree-count, $|\partial A| = 2^k(n - k)$ tương đương với $2 e(A) = a \log_2 a$. Ta chứng minh bằng quy nạp theo $n$: nếu $a = 2^k$ và $2 e(A) = a \log_2 a$ thì $A$ là một hình lập phương con. Với $n = 1$, mọi tập khác rỗng là một hình lập phương con. Với $k = 0$, một điểm duy nhất là một hình lập phương con.

1. Chứng minh cho dãy bất đẳng thức $2 e(A) \le 2 e(A_1) + 2 e(A_{-1}) + 2 a_{-1} \le a_1 \log_2 a_1 + a_{-1} \log_2 a_{-1} + 2 a_{-1} \le a \log_2 a$. Nếu hai đầu bằng nhau thì mỗi bước là một đẳng thức. Ở bước thứ nhất, số cạnh loại thứ ba bằng đúng $a_{-1}$, nên mỗi điểm của $A_{-1}$ có bản sao trong $A_1$, tức là $A_{-1} \subseteq A_1$. Bước thứ hai là tổng của hai bất đẳng thức của định lý, nên cả hai đều là đẳng thức. Bước cuối là $a_1 g(t) \ge 0$ với $t = a_{-1} / a_1$, nên $g(t) = 0$ nếu $a_{-1} > 0$.
2. $g$ liên tục trên $[0, 1]$ với $g(0) = g(1) = 0$ và $g'' < 0$ trên $(0, 1)$. Với $0 < t < 1$, viết $t = (1 - t) \cdot 0 + t \cdot 1$. Tính lõm ngặt cho $g(t) > (1 - t) g(0) + t g(1) = 0$. Vậy $t = 0$ hoặc $t = 1$.
3. Nếu $a_{-1} = 0$ thì $A = A_1 \times \{1\}$ và $a_1 = 2^k$, với dấu bằng cho $A_1$ trong số chiều $n - 1$. Theo quy nạp, $A_1$ là một hình lập phương con, và $A$ cũng vậy: cố định thêm $x_n = 1$. Nếu $a_{-1} = a_1 = 2^{k-1}$ thì $A_{-1} \subseteq A_1$ có cùng kích thước cho $A_{-1} = A_1$. Theo quy nạp, $A_1$ là một hình lập phương con $C$ có số chiều $k - 1$, và $A = C \times \{-1, 1\}$ là một hình lập phương con có số chiều $k$: $x_n$ là tự do.

Bước “ta có thể giả sử $a_1 \ge a_{-1}$” thay $A$ bằng ảnh của nó qua phép đối xứng $x_n \mapsto -x_n$, và phép này đưa các hình lập phương con thành các hình lập phương con. Một phép duyệt toàn bộ trong số chiều $4$ cho kết quả phù hợp: biên nhỏ nhất của một tập có $2$, $4$ hoặc $8$ điểm đạt được ở lần lượt $32$, $24$ và $8$ tập, đúng là số các hình lập phương con có những kích thước này.
:::

::: solution exr:infl-lean-majority
Tập `Bool × Bool × Bool` có $8$ phần tử, và điều kiện là quyết định được. Vậy `decide` tính bộ lọc và kích thước của nó. Bốn đầu vào là những đầu vào có `p.2.1 ≠ p.2.2`.

```lean
import Mathlib.Tactic

def maj3 (a b c : Bool) : Bool := (a && b) || (a && c) || (b && c)

example : (Finset.univ.filter
    (fun p : Bool × Bool × Bool => maj3 p.1 p.2.1 p.2.2 ≠ maj3 (!p.1) p.2.1 p.2.2)).card = 4 := by
  decide
```
:::
