---
title: Lời giải
source: content/F3-set-theory/06-cardinals/solutions.md
source_hash: "ec5175a6"
translator: agent
reviewed_by: ""
---

## Đáp án phần tự kiểm tra

::: answer chk:crd-cardinals
1. Các bản số là $7$ và $\omega$. Các số thứ tự $\omega + 7$, $\omega \cdot 2$ và $\omega^\omega$ đếm được và lớn hơn $\omega$, nên mỗi số cùng lực lượng với số thứ tự nhỏ hơn $\omega$.
2. $|\omega^2 + 3| = \aleph_0$, vì $\omega^2 + 3$ đếm được và vô hạn. $|\{0, 2, 4, 6\}| = 4$.
3. Các phần tử của $\omega \cdot 2$ là các $n$ và các $\omega + n$ với $n < \omega$. Gửi $n$ tới $2n$ và $\omega + n$ tới $2n + 1$.
:::

::: answer chk:crd-hartogs
1. $h(\{a, b, c\}) = 4$, vì $0, 1, 2, 3$ đơn ánh vào được còn $4$ thì không. Tập $\omega + 5$ đếm được, nên các số thứ tự đơn ánh vào nó là các số thứ tự đếm được, và $h(\omega + 5) = \omega_1$.
2. Nó là một tập các số thứ tự, và nó đóng theo chiều đi xuống, nên nó bắc cầu. Một tập bắc cầu các số thứ tự là một số thứ tự, theo @def:wo-ordinal.
3. Không: $\omega_\omega$ là cận trên nhỏ nhất của các $\omega_n$, và mỗi $\omega_n$ có một bản số kế tiếp $\omega_{n + 1} < \omega_\omega$. Có: nó là một bản số vô hạn, nên là một số thứ tự giới hạn theo @prop:crd-initial-limit.
:::

::: answer chk:crd-arithmetic
1. $3 + 4 = 7$, và $3 \cdot \aleph_0 = \aleph_0$, vì $\aleph_0 \le 3 \cdot \aleph_0 \le \aleph_0 \cdot \aleph_0 = \aleph_0$. Tương tự, $\aleph_0 + \aleph_1 = \aleph_1$ suy ra từ @prop:crd-max của mục sau.
2. Với $(2, 3)$, $d = 5$, và vị trí là $15 + 3 = 18$. Với $z = 12$, số $d$ lớn nhất với $d(d + 1)/2 \le 12$ là $d = 4$, cho $10$, nên $y = 2$, $x = 2$, và cặp là $(2, 2)$.
3. $\alpha = \omega$. Tổng số thứ tự là $\omega + 1 \ne \omega$, còn tổng bản số là $\aleph_0 + 1 = \aleph_0 = \omega$.
:::

::: answer chk:crd-hessenberg
1. $(0, 0)$, $(0, 1)$, $(1, 0)$, $(1, 1)$, $(0, 2)$, $(1, 2)$, $(2, 0)$, $(2, 1)$, $(2, 2)$, $(0, 3)$.
2. $m = \lfloor \sqrt{30} \rfloor = 5$ và $r = 30 - 25 = 5$. Vì $r \ge m$, cặp là $(5, r - m) = (5, 0)$.
3. $\aleph_0 \cdot \aleph_1 = \aleph_1$, nên tổng thứ nhất là $\aleph_2 + \aleph_1 = \aleph_2$. Và $\aleph_\omega \cdot 5 = \aleph_\omega$.
:::

::: answer chk:crd-exponentiation
1. $3^2 = 9$, $2^3 = 8$, $1^{\aleph_0} = 1$, vì có đúng một hàm vào một tập một phần tử, và $\aleph_0^2 = \aleph_0 \cdot \aleph_0 = \aleph_0$.
2. Theo phần 2 của @prop:crd-power-laws, $(2^{\aleph_0})^{\aleph_1} = 2^{\aleph_0 \cdot \aleph_1} = 2^{\aleph_1}$.
3. Bản số. Số thứ tự $2^\omega$ là $\omega$, một tập đếm được, còn $2^{\aleph_0}$ thì không đếm được.
:::

::: answer chk:crd-sums-products
1. Số hạng $n = 0$ không thêm gì, và các số hạng khác khác không, nên @prop:crd-sum-sup cho $\sum_{n < \omega} n = \aleph_0 \cdot \aleph_0 = \aleph_0$. Ngoài ra $\sum_{n < \omega} \aleph_1 = \aleph_0 \cdot \aleph_1 = \aleph_1$.
2. Nó chọn cùng lúc một ánh xạ $f_i$ từ $\kappa$ lên $A_i$ cho mỗi $i$. Ở đây nó cũng dùng một thứ tự tốt trên $I \times \kappa$, do tiên đề chọn cung cấp.
3. Tích $\prod_{n < \omega} 2$ là tập các hàm $f$ trên $\omega$ với $f(n) \in 2$, tức là ${}^{\omega}2$, có lực lượng $2^{\aleph_0}$.
:::

::: answer chk:crd-beth
1. $|\mathcal{P}(\mathcal{P}(\mathbb{N}))| = 2^{2^{\aleph_0}} = \beth_2$.
2. Bằng nhau. Phép thu hẹp về $\mathbb{Q} \cap [0, 1]$ là một đơn ánh vào một tập có lực lượng $\mathfrak{c}^{\aleph_0} = \mathfrak{c}$, và các hàm hằng cho $\mathfrak{c}$ hàm như vậy.
3. Dưới giả thuyết đó, $\beth_\alpha = \aleph_\alpha$ với mỗi $\alpha$, nên $\beth_3 = \aleph_3$.
:::

## Lời giải các bài tập

::: solution exr:crd-compute
1. $12$, $35$, $32$ và $25$.
2. $\aleph_0 + 5 = \aleph_0$ và $\aleph_0 \cdot 5 = \aleph_0$, theo @prop:crd-max. $5^{\aleph_0} = 2^{\aleph_0} = \mathfrak{c}$, theo @ex:crd-finite-powers. $\aleph_0^5 = \aleph_0$, theo @thm:crd-hessenberg.
3. $\aleph_3$, $\aleph_3$ và $\aleph_\omega$, theo @prop:crd-max.
4. $0^0 = 1$, vì hàm rỗng là hàm duy nhất từ $\emptyset$ tới $\emptyset$. $0^{\aleph_0} = 0$, vì không có hàm nào từ một tập khác rỗng tới $\emptyset$. $1^{\aleph_1} = 1$.
:::

::: solution exr:crd-familiar-sizes
- $|\mathbb{Z}| = \aleph_0$, vì F1 đã liệt kê $\mathbb{Z}$ thành $0, 1, -1, 2, -2, \dots$
- $|\mathbb{Q} \times \mathbb{Q}| = \aleph_0 \cdot \aleph_0 = \aleph_0$, theo @ex:crd-rationals.
- Các tập con hữu hạn của $\omega$: gửi $S$ tới $\sum_{n \in S} 2^n$. Theo cách viết nhị phân, đây là một song ánh lên $\omega$, nên có $\aleph_0$ tập như vậy.
- Đặt $\kappa = |\mathbb{R} \setminus \mathbb{Q}|$. Khi đó $\mathfrak{c} = \aleph_0 + \kappa$. Nếu $\kappa$ không vượt quá $\aleph_0$, tổng sẽ là $\aleph_0$. Vậy $\kappa$ vô hạn và $\mathfrak{c} = \max(\aleph_0, \kappa) = \kappa$.
- $|[0, 1]| = \mathfrak{c}$. Nó nằm trong $\mathbb{R}$, và nó chứa khoảng $(0, 1)$, mà F1 đã chứng tỏ là cùng lực lượng với $\mathbb{R}$.
- $|{}^{\omega}\omega| = \aleph_0^{\aleph_0} = \mathfrak{c}$, theo @prop:crd-continuum.
- $|\mathcal{P}(\mathbb{Q})| = 2^{\aleph_0} = \mathfrak{c}$.
:::

::: solution exr:crd-which-cardinals
Các bản số là $0$, $1$, $100$, $\omega$, $\omega_1$, $\omega_2$ và $\omega_\omega$. Các số thứ tự $\omega + 1$, $\omega \cdot \omega$, $\omega^\omega$ và $\varepsilon_0$ đếm được và vô hạn, có bản số $\aleph_0$. Các số thứ tự $\omega_1 + \omega$ và $\omega_1 \cdot 2$ có bản số $\aleph_1$, vì chúng nằm giữa $\omega_1$ và $\omega_2$. Số thứ tự $\omega_1 + \omega$ là hợp rời của một bản sao của $\omega_1$ và một bản sao của $\omega$, có lực lượng $\aleph_1 + \aleph_0 = \aleph_1$.
:::

::: solution exr:crd-ordinal-or-cardinal
1. Số thứ tự là $\omega \cdot 2$, và bản số là $\aleph_0$.
2. Theo nghĩa số thứ tự, $1 + \omega = \omega$ và $\omega + 1 > \omega$. Theo nghĩa bản số, cả hai tổng đều là $\aleph_0$.
3. Theo nghĩa số thứ tự, $\omega \cdot 2 = \omega + \omega$ và $2 \cdot \omega = \omega$. Theo nghĩa bản số, cả hai tích đều là $\aleph_0$.
4. Theo nghĩa số thứ tự, $2^\omega = \omega$. Theo nghĩa bản số, $2^{\aleph_0} = \mathfrak{c} > \aleph_0$.
:::

::: solution exr:crd-double
Vì $2 \le \kappa$, phần 5 của @prop:crd-laws cho $\kappa \le \kappa + \kappa = 2 \cdot \kappa \le \kappa \cdot \kappa = \kappa$. Ở đây $\kappa + \kappa = 2 \cdot \kappa$, vì cả hai đều là lực lượng của $\kappa \times 2$. Với khẳng định thứ hai, cho $|A| = \kappa$. Khi đó $A \approx \kappa \approx \kappa \times 2$, vì $2 \cdot \kappa = \kappa$. Cho $g \colon \kappa \times 2 \to A$ là một song ánh. Các tập $g[\kappa \times \{0\}]$ và $g[\kappa \times \{1\}]$ rời nhau, mỗi tập có lực lượng $\kappa$, và hợp của chúng là $A$.
:::

::: solution exr:crd-aleph-zero-n
Với $n = 1$ không có gì phải chứng minh. Nếu $\aleph_0^n = \aleph_0$, thì $\aleph_0^{n + 1} = \aleph_0^n \cdot \aleph_0 = \aleph_0 \cdot \aleph_0 = \aleph_0$, theo phần 1 của @prop:crd-power-laws và hàm ghép cặp của Cantor. Ở đây $\aleph_0^{n + 1}$ là lực lượng của ${}^{n + 1}\omega$, và ${}^{n + 1}\omega \approx {}^{n}\omega \times \omega$ qua phép thu hẹp về $n$ và giá trị cuối. Ký hiệu $C$ cho hàm ghép cặp của Cantor, thì $(x, y, z) \mapsto C(C(x, y), z)$ là một song ánh từ $\omega \times \omega \times \omega$ tới $\omega$. Nó là hợp thành của song ánh $((x, y), z) \mapsto (C(x, y), z)$ với $C$.
:::

::: solution exr:crd-plane
1. $|\mathbb{R} \times \mathbb{R}| = \mathfrak{c} \cdot \mathfrak{c} = 2^{\aleph_0} \cdot 2^{\aleph_0} = 2^{\aleph_0 + \aleph_0} = 2^{\aleph_0} = \mathfrak{c}$, theo phần 1 của @prop:crd-power-laws.
2. Gửi $(S, T)$ tới $\{2n : n \in S\} \cup \{2n + 1 : n \in T\}$. Ánh xạ ngược gửi $U$ tới $(\{n : 2n \in U\}, \{n : 2n + 1 \in U\})$. Vậy $\mathcal{P}(\omega)^2 \approx \mathcal{P}(\omega)$, và cùng với $\mathbb{R} \approx \mathcal{P}(\omega)$ của @prop:crd-continuum, $\mathbb{R}^2 \approx \mathbb{R}$.
:::

::: solution exr:crd-power-laws
1. Với các tập $A$, $A'$ và $C$, gửi $f \colon C \to A \times A'$ tới cặp $(p \circ f, p' \circ f)$, trong đó $p$ và $p'$ là hai phép chiếu. Ánh xạ ngược gửi $(g, g')$ tới $c \mapsto (g(c), g'(c))$. Hai ánh xạ triệt tiêu lẫn nhau, nên ánh xạ thứ nhất là một song ánh từ ${}^{C}(A \times A')$ tới ${}^{C}A \times {}^{C}A'$.
2. Ở đây $\kappa^\lambda = 0^0 = 1$ và $\kappa'^{\lambda'} = 0^1 = 0$, và $1 \le 0$ là sai.
3. $(2^2)^3 = 4^3 = 64$, còn $2^{(2^3)} = 2^8 = 256$.
:::

::: solution exr:crd-pairings
1. Trong cách liệt kê của Cantor, cả hai cặp nằm trên đường chéo $d = 10$, sau $d(d + 1)/2 = 55$ cặp trước đó. Vậy $(7, 3)$ có vị trí $55 + 3 = 58$, và $(3, 7)$ có vị trí $55 + 7 = 62$. Trong thứ tự chính tắc, $(7, 3)$ có $m = 7$ và $x = m$, nên vị trí của nó là $49 + 7 + 3 = 59$. Cặp $(3, 7)$ có $x < m = 7$, nên vị trí của nó là $49 + 3 = 52$.
2. Trong cách liệt kê của Cantor, vị trí $100$ có $d = 13$, vì $91 \le 100 < 105$, nên $y = 9$ và cặp là $(4, 9)$. Vị trí $1000$ có $d = 44$, vì $990 \le 1000 < 1035$, nên $y = 10$ và cặp là $(34, 10)$. Trong thứ tự chính tắc, vị trí $100$ có $m = 10$ và $r = 0 < m$, nên cặp là $(0, 10)$. Vị trí $1000$ có $m = 31$ và $r = 39 \ge 31$, nên cặp là $(31, 8)$.
3. Các cặp $(0, 0)$, $(0, 3)$ và $(2, 1)$, với các vị trí $0$, $9$ và $7$.
:::

::: solution exr:crd-hartogs-bound
Với $\alpha < h(A)$, đặt $F(\alpha)$ là tập các quan hệ $R \subseteq A \times A$ sao cho $R$ là một thứ tự tốt trên trường $B \subseteq A$ của nó, có kiểu $\alpha$. Mỗi $R$ thuộc $\mathcal{P}(A \times A)$, nên $F(\alpha) \in \mathcal{P}(\mathcal{P}(A \times A))$. Vì $\alpha < h(A)$, có một đơn ánh từ $\alpha$ vào $A$, và nó chuyển thứ tự của $\alpha$ thành một $R$ như vậy, nên $F(\alpha) \ne \emptyset$. Một thứ tự tốt có đúng một kiểu thứ tự, nên các tập $F(\alpha)$ đôi một rời nhau. Hai tập khác rỗng rời nhau thì khác nhau, nên $F$ là đơn ánh. Không bước nào chọn gì cả: $F(\alpha)$ được định nghĩa từ $\alpha$ bằng tiên đề tách.
:::

::: solution exr:crd-omega-one-square
1. Cho $(\beta, \gamma) \in \omega_1 \times \omega_1$ và $\delta = \max(\beta, \gamma)$. Các phần tử đứng trước nó nằm trong $(\delta + 1) \times (\delta + 1)$, theo @prop:crd-canonical-order. Tập $\delta + 1$ đếm được, nên bình phương của nó đếm được, vì $\aleph_0 \cdot \aleph_0 = \aleph_0$. Gọi $\theta$ là kiểu của thứ tự. Mỗi $\xi < \theta$ là kiểu của tập các phần tử đứng trước một cặp nào đó, nên nó đếm được, và $\xi < \omega_1$. Vậy $\theta \le \omega_1$. Ánh xạ $\beta \mapsto (\beta, \beta)$ bảo toàn thứ tự, nên $\theta \ge \omega_1$.
2. Theo Chương 5, $\omega_1 \cdot \omega_1 \ge \omega_1 \cdot 2 = \omega_1 + \omega_1 > \omega_1$. Như một tập, $\omega_1 \cdot \omega_1$ là kiểu của một thứ tự trên $\omega_1 \times \omega_1$, nên bản số của nó là $\aleph_1 \cdot \aleph_1 = \aleph_1$.
:::

::: solution exr:crd-monotone
Cho $f$ không giảm. Tại mỗi $x$ nó có giới hạn trái $f(x^-)$ và giới hạn phải $f(x^+)$, với $f(x^-) \le f(x) \le f(x^+)$. Tại một điểm gián đoạn, $f(x^-) < f(x^+)$. Các khoảng mở $(f(x^-), f(x^+))$ với các điểm $x$ như vậy khác nhau thì rời nhau, và mỗi khoảng chứa một số hữu tỷ, nên tập $D_f$ các điểm này đếm được. Tại mỗi $x \notin D_f$, $f(x)$ là giới hạn của $f(q)$ khi các số hữu tỷ $q \to x$. Vậy $f$ được xác định bởi $f \restriction \mathbb{Q}$ và $f \restriction D_f$. Hàm $f \restriction D_f$ là một tập con đếm được của $\mathbb{R}^2$, và có $\mathfrak{c}$ tập như vậy, theo @exr:crd-countable-subsets cùng với $\mathbb{R}^2 \approx \mathbb{R}$. Vậy có nhiều nhất $\mathfrak{c}^{\aleph_0} \cdot \mathfrak{c} = \mathfrak{c}$ hàm như vậy. Các hàm hằng cho $\mathfrak{c}$ hàm như vậy.
:::

::: solution exr:crd-countable-subsets
1. Mỗi tập con đếm được khác rỗng của $\mathbb{R}$ là tập giá trị của một dãy $\omega \to \mathbb{R}$. Có $\mathfrak{c}^{\aleph_0} = \mathfrak{c}$ dãy, nên có nhiều nhất $\mathfrak{c}$ tập con đếm được. Các tập một phần tử cho $\mathfrak{c}$ tập như vậy.
2. Tương tự, có nhiều nhất $\aleph_1^{\aleph_0}$ tập con đếm được của $\omega_1$, và $\aleph_1^{\aleph_0} \le (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$, vì $\aleph_1 \le 2^{\aleph_0}$. Mỗi tập con của $\omega$ là một tập con đếm được của $\omega_1$, điều này cho $2^{\aleph_0}$ tập như vậy.
:::

::: solution exr:crd-aleph-omega-power
Giả sử các hàm từ $\omega$ tới $\omega_\omega$ là các $g_\xi$ với $\xi < \omega_\omega$. Với mỗi $n$, tập $\{g_\xi(n) : \xi < \omega_n\}$ có nhiều nhất $\aleph_n$ phần tử, ít hơn $\aleph_\omega$. Vậy nó không phải toàn bộ $\omega_\omega$, và ta đặt $h(n)$ là phần tử nhỏ nhất của $\omega_\omega$ nằm ngoài nó. Mỗi $\xi < \omega_\omega$ nằm dưới một $\omega_n$ nào đó, và khi đó $h(n) \ne g_\xi(n)$, nên $h \ne g_\xi$. Vậy $h$ không có trong danh sách, điều này vô lý. Do đó $\aleph_\omega^{\aleph_0} \ne \aleph_\omega$. Vì $\aleph_\omega \le \aleph_\omega^{\aleph_0}$, lũy thừa lớn hơn. Chương 8 biến chứng minh này thành định lý König.
:::

::: solution exr:crd-aleph-fixed-point
1. Bằng quy nạp, $\kappa_n < \kappa_{n + 1}$: $\kappa_0 = \omega < \omega_\omega = \kappa_1$, và nếu $\kappa_n < \kappa_{n + 1}$, thì $\omega_{\kappa_n} < \omega_{\kappa_{n + 1}}$. Vậy $\kappa$ là một số thứ tự giới hạn, và các $\kappa_n$ đồng cuối trong nó. Theo trường hợp 3 của @def:crd-aleph, $\omega_\kappa = \sup_{\alpha < \kappa} \omega_\alpha = \sup_n \omega_{\kappa_n} = \sup_n \kappa_{n + 1} = \kappa$.
2. Cho $\aleph_\mu = \mu$. Khi đó $\mu = \aleph_\mu \ge \omega = \kappa_0$. Nếu $\mu \ge \kappa_n$, thì $\mu = \omega_\mu \ge \omega_{\kappa_n} = \kappa_{n + 1}$. Vậy $\mu \ge \kappa_n$ với mỗi $n$, và $\mu \ge \kappa$.
3. Như một tập, $\kappa = \bigcup_n \kappa_n$, và mỗi $\kappa_n$ là một bản số nhỏ hơn.
:::

::: solution exr:crd-hessenberg-paper
Đây là một bài tập đọc. Hãy tìm thứ tự mà Hessenberg đặt trên các cặp, và tìm bước mà ở đó một tập các cặp nằm dưới một cặp cho trước được chứng tỏ là nhỏ hơn $\aleph_\alpha$. Trong @thm:crd-hessenberg, bước đó là bình phương $(\delta + 1) \times (\delta + 1)$ của @prop:crd-canonical-order, cùng với giả thiết quy nạp cho aleph nhỏ hơn.
:::

::: solution exr:crd-hartogs-paper
Đây là một bài tập đọc. Thay cho một số thứ tự, Hartogs dựng một tập được sắp thứ tự tốt từ các tập con được sắp thứ tự tốt của tập đã cho, và chứng tỏ rằng nó lớn hơn mỗi tập con đó. Với kết quả thứ hai, cho $A$ là một tập. Theo giả thiết, $A \preceq h(A)$ hoặc $h(A) \preceq A$. Điều thứ hai sai, theo @thm:crd-hartogs. Vậy có một đơn ánh $f \colon A \to h(A)$. Định nghĩa $a < b$ trong $A$ khi $f(a) < f(b)$. Khi đó $f$ là một đẳng cấu lên một tập con của số thứ tự $h(A)$, và $A$ có một thứ tự tốt.
:::

::: solution exr:crd-cantor-1878
Đây là một bài tập đọc. Bài báo chứng tỏ rằng các điểm của một hình vuông có thể đặt tương ứng một đối một với các điểm của một đoạn thẳng. Khó khăn là một số thực như $0.1000\dots$ cũng là $0.0999\dots$, nên việc xen kẽ các chữ số không cho ngay một song ánh. Hãy so sánh cách bài báo xử lý điều này với @prop:crd-continuum, vốn không dùng chữ số nào của số thực, và với @exr:crd-plane.
:::
