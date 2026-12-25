---
title: "Lời giải"
source: content/D5-coding-theory/13-list-decoding/solutions.md
source_hash: "0ebd7b35"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ldec-opening
1. Nó không có bán kính giải mã. Với $e = 0$, câu trả lời cho $y = c$ phải chứa $c$, nhưng tập rỗng thì không chứa. Vậy không có $e$ nào có tính chất trong @def:ldec-radius.
2. Với $e \le \lfloor (d - 1)/2 \rfloor$. Nếu $2e \ge d$ thì có một từ $y$ ở khoảng cách không quá $e$ tới cả hai từ mã nào đó có khoảng cách $d$.
3. Chẳng hạn, nhờ một tổng kiểm tra trong thông điệp, hoặc chọn từ mã có khoảng cách nhỏ nhất tới $y$. Ta cũng có thể dùng mức độ chắc chắn của bên nhận về mỗi chữ cái.
:::

::: answer chk:ldec-johnson
1. $J_2(3/8) = \frac12(1 - \sqrt{1/4}) = 1/4$. Ở đây $d = 6 \le 8 = \theta n$, và $e < 4$. Với $e = 3$, cận là $6/(6 - 6 + 9/8) = 16/3$, nên có nhiều nhất 5 từ mã.
2. Trong ước lượng của $S \cdot S$. Các tích với $i \ne j$ không quá $\theta n - d$ vì $c_i \ne c_j$.
3. $64 - \sqrt{192} \approx 50.14$, nên $0 \le e \le 50$.
:::

::: answer chk:ldec-capacity
1. $L = \lceil 33.3 \rceil = 34$. Tốc độ vào khoảng $1 - 0.469 - 0.03 = 0.501$, vì $(\log_2 L)/n$ dần tới 0.
2. Hai trong số các từ ngẫu nhiên có thể bằng nhau. Tính độc lập là một tính chất của các $X_i$ cùng với chỉ số của chúng.
3. Không. Theo @eq:ldec-large-q, $1 - h_q(0.5) \le 0.5$. Với $\varepsilon = 0.1$, tốc độ $0.6$ ít nhất bằng $1 - h_q(0.5) + \varepsilon$. Vậy với $n$ lớn, có một quả cầu chứa ít nhất $q^{0.05n}$ từ mã.
:::

::: answer chk:ldec-sudan
1. $N_3(4) = 5 + 3 + 1 = 9$. Vậy $D = 4$ là đủ khi $n \le 8$.
2. Đa thức $Q = xy - x^2$ có bậc có trọng số 2 và bằng 0 tại mọi điểm có $y = x$. Nhân tử duy nhất của nó có dạng $y - f(x)$ là $y - x$. Thuật toán trả về $f = x$, đa thức này trùng khớp tại 5 vị trí.
3. Các đẳng thức $g(\alpha_i) = 0$ cho hơn $D$ nghiệm khác nhau của $g$ chỉ khi các $\alpha_i$ phân biệt.
:::

::: answer chk:ldec-multiplicity
1. Bội bằng 2 tại $(0, 0)$. Tại $(1, 1)$, đa thức $Q(x + 1, y + 1)$ có phần tuyến tính $2y - 3x$ và không có hạng tử tự do, nên bội bằng 1. Tại $(1, 2)$, bội bằng 0, vì $Q(1, 2) = 3$.
2. $g^{[1]} = 3x^2 = 0$, $g^{[2]} = 3x = 0$ và $g^{[3]} = 1$. Các đạo hàm thông thường đều bằng 0.
3. $32 \cdot 6 = 192$, ở dòng $r = 3$.
:::

::: answer chk:ldec-gs
1. Có 15 phương trình. $N_2(4) = 15$ là chưa đủ, còn $N_2(5) = 21$ là đủ. Vậy $D = 5$, $t = 3$, và bán kính là 2.
2. $e = 50$, so với $\lfloor 60/2 \rfloor = 30$.
3. Đếm số lần mỗi phần tử xuất hiện trong $y$, và trả về các phần tử xuất hiện ít nhất $t$ lần.
:::

::: answer chk:ldec-roots
1. Có một lần gọi với $s = 0$ và một lần với $s = 1$, vì $Q(0, y) = y^2$ chỉ có nghiệm 0. Sau đó $Q(x, xy) = x^2(y^2 - 1)$ cho các nghiệm 1 và 4, nên có hai lần gọi với $s = 2$. Danh sách gồm $x$ và $-x$.
2. Sau khi chia cho $x$, đa thức là $y - 1$, và câu trả lời duy nhất là 1. Nếu bỏ bước 4 thì $Q(0, y) = 0$, và bước 5 thử cả $q$ phần tử. Với $k$ lớn hơn, số lần gọi có thể tăng như $q^k$.
3. Nhiều nhất $\lfloor 32/3 \rfloor = 10$.
:::

::: answer chk:ldec-limits
1. $63/128 \approx 0.49$, rồi $1 - 1/8 = 0.875$, và $1 - (1/32)^{2/3} \approx 0.90$.
2. Các lỗi tại 0, 1, 2 và 3 chỉ làm sai chữ cái đầu tiên. Các lỗi tại 0, 4, 8 và 12 làm sai cả bốn chữ cái.
3. Đi qua hơn $\sqrt{64 \cdot 3} \approx 13.86$ điểm, tức là 14 điểm.
:::

## Bài tập

::: solution exr:ldec-weight
Bậc là $3 + 3 \cdot 2 = 9$. Các đơn thức $x^3$ và $y$ có bậc có trọng số bằng 3.
:::

::: solution exr:ldec-count-six
Với $j = 0, 1, 2, 3$, có lần lượt $7, 5, 3, 1$ giá trị của $i$. Tổng là 16. Ước lượng là $49/4 = 12.25$.
:::

::: solution exr:ldec-johnson-sixteen
Ta có $16 - \sqrt{16} = 12$, và $e$ phải nhỏ hơn số này, nên $e \le 11$. Với $q = 16$, ta có $\theta = 15/16$ và $J_{16}(15/16) = \theta = 15/16$. Vậy @thm:ldec-johnson cho phép $e < 15$, tức là $e \le 14$. Với $e = 14$, cận của nó là $15/(15 - 28 + 196/15) = 225$. Bán kính thứ nhất nhỏ hơn vì nó đúng với mọi $q$.
:::

::: solution exr:ldec-count-lower
Đặt $a = k - 1$ và $\ell = \lfloor D/a \rfloor$. Vế phải là $\sum_{j=0}^{m} (D + 1 - aj)$, và $N_k(D)$ là tổng này với $m = \ell$. Với $m < \ell$, thiếu các số hạng với $m < j \le \ell$, và các số hạng này dương. Với $j > \ell$, ta có $aj \ge D + 1$, nên các số hạng thêm vào không quá 0. Đẳng thức xảy ra với $m = \ell$. Nếu $a(\ell + 1) = D + 1$ thì đẳng thức cũng xảy ra với $m = \ell + 1$.
:::

::: solution exr:ldec-welch
Đặt $Q = N - yE$ và $D = t + k - 1$. Khi đó $Q \ne 0$, vì $E$ là monic. Bậc có trọng số của $N$ không quá $t + k - 1$, và của $yE$ là $t + k - 1$. Ngoài ra $Q(\alpha_i, y_i) = 0$ với mọi $i$. Đa thức $f$ trùng với $y$ tại ít nhất $n - t \ge t + k > D$ vị trí. Theo @prop:ldec-divides, $y - f$ là ước của $Q$. Thay $y = f(x)$. Khi đó $N - fE = 0$.
:::

::: solution exr:ldec-product
Viết $P(x + a, y + b) = P_r + P'$, trong đó $P_r \ne 0$ là tổng các số hạng có bậc toàn phần $r$ và $P'$ chỉ có các số hạng bậc cao hơn. Viết $Q(x + a, y + b) = Q_s + Q'$ theo cùng cách. Tích của chúng là $P_r Q_s$ cộng với các số hạng có bậc toàn phần lớn hơn $r + s$. Vành $F[x, y]$ là một miền nguyên, nên $P_r Q_s \ne 0$, và mọi số hạng của nó có bậc toàn phần $r + s$.
:::

::: solution exr:ldec-range-better
Đặt $s = \delta/\theta \in [0, 1]$ và $w = 1 - s/2 - s^2/8$. Khi đó $w > 0$, và $w^2 = 1 - s + s^3/8 + s^4/64 \ge 1 - s$. Vậy $\sqrt{1 - s} \le w$, và $J_q(\delta) = \theta(1 - \sqrt{1 - s}) \ge \theta(s/2 + s^2/8) = \delta/2 + \delta^2/(8\theta)$.
:::

::: solution exr:ldec-tree
Đa thức $Q(0, y) = (y - 1)^2(y - 3)$ có các nghiệm 1 và 3, nên có hai lần gọi với $s = 1$.

Với $\gamma = 1$, ta được $Q(x, xy + 1) = x^2(y - 1)(y - 2)(xy - 2)$. Sau khi chia cho $x^2$, giá trị tại $x = 0$ là $-2(y - 1)(y - 2)$, có các nghiệm 1 và 2. Với $\gamma = 3$, ta được $(xy + 2 - x)(xy + 2 - 2x) \, xy$. Sau khi chia cho $x$, giá trị tại $x = 0$ là $4y$, có nghiệm 0.

Vậy có ba lần gọi với $s = 2$. Cả ba đều qua phép thử, và danh sách gồm $1 + x$, $1 + 2x$ và $3$.
:::

::: solution exr:ldec-unfold
Viết các cột nối tiếp nhau. Ta được một từ của $\operatorname{RS}_q[n, k]$ với các điểm $1, \gamma, \dots, \gamma^{n-1}$. Một cột sai có nhiều nhất $m$ giá trị sai. Vậy có nhiều nhất $em$ lỗi, và $em < n(1 - \sqrt{(k - 1)/n}) = n - \sqrt{n(k - 1)}$. Theo @thm:ldec-guruswami-sudan, thuật toán tìm ra $f$ với một $r$ thích hợp. Vậy phép gấp không bao giờ làm bán kính nhỏ đi. Cái lợi đến từ những bộ giải mã dùng các cột.
:::

::: solution exr:ldec-lean
```lean
import Mathlib.Algebra.Polynomial.RingDivision

open Polynomial

theorem pow_dvd_of_multiplicity {F : Type*} [Field F] {p : F[X]} (hp : p ≠ 0)
    {a : F} {r : ℕ} (h : r ≤ p.rootMultiplicity a) : (X - C a) ^ r ∣ p :=
  (le_rootMultiplicity_iff hp).mp h
```

Với $p = 0$, mọi lũy thừa của $x - a$ đều là ước của $p$, nhưng bội nghiệm bằng 0. Vậy chiều đi từ tính chia hết tới $r \le 0$ là sai khi $r \ge 1$.
:::

::: solution exr:ldec-mean
Trong chứng minh của @thm:ldec-johnson, các khoảng cách tới $y$ chỉ xuất hiện trong $S \cdot \varphi(y) = \sum_i (\theta n - d(c_i, y))$. Số này bằng $M(\theta n - e)$ nếu $e$ là trung bình. Phần còn lại của chứng minh chỉ dùng $e < n J_q(d/n)$, nên @eq:ldec-johnson-count và bất đẳng thức thứ nhất đúng.

Cận $qdn$ cần $q(\theta n d - 2\theta n e + e^2)$ là một số nguyên dương. Nếu $e$ không phải số nguyên thì số này có thể gần 0.
:::

::: solution exr:ldec-random-linear
Giả sử một quả cầu $B(y, \lfloor \rho n \rfloor)$ chứa $mG$ với ít nhất $q^s$ thông điệp $m$. Các thông điệp này sinh ra một không gian có số chiều ít nhất $s$, vì một không gian số chiều $s - 1$ chỉ có $q^{s-1}$ phần tử. Vậy có $s$ thông điệp trong số đó độc lập tuyến tính.

Cố định $y$ và các thông điệp độc lập $m_1, \dots, m_s$. Khi đó $m_1 G, \dots, m_s G$ độc lập và phân phối đều trong $\mathbb{F}_q^n$. Để thấy điều này, hãy bổ sung các $m_i$ thành một cơ sở; ánh xạ từ $G$ tới các tích với cơ sở đó là một song ánh. Xác suất để cả $s$ tích nằm trong quả cầu không quá $q^{(h_q(\rho) - 1)ns}$ (@thm:chan-ball-entropy). Có $q^n$ tâm và nhiều nhất $q^{ks}$ cách chọn các thông điệp. Vậy xác suất có một quả cầu xấu không quá
$$ q^{n + ks + (h_q(\rho) - 1)ns} \le q^{n - \varepsilon n s} \le q^{-\varepsilon n} , $$
vì $\varepsilon s \ge 1 + \varepsilon$. Các danh sách có ít hơn $q^s$ phần tử. Đây là một hằng số, nhưng nó là hàm mũ theo $1/\varepsilon$, trong khi @thm:ldec-capacity cho $\lceil 1/\varepsilon \rceil$.
:::

::: solution exr:ldec-list-count
Giả sử có hơn $2n/t$ đa thức như vậy. Lấy $M = \lfloor 2n/t \rfloor + 1$ đa thức trong số đó, và cho $A_i$ là tập các vị trí mà $f_i$ trùng với $y$. Nếu $l \in A_i \cap A_j$ thì $f_i(\alpha_l) = f_j(\alpha_l)$. Vậy $|A_i \cap A_j| \le k - 1$ với $i \ne j$. Với một vị trí nằm trong $m \ge 1$ tập, ta có $m - \binom{m}{2} \le 1$. Vậy
$$ n \ge \Bigl| \bigcup_i A_i \Bigr| \ge \sum_i |A_i| - \sum_{i<j} |A_i \cap A_j| \ge tM - \frac{(k - 1)M(M - 1)}{2} . $$
Bây giờ $M - 1 \le 2n/t$ cho $(k - 1)(M - 1) \le 2n(k - 1)/t < t$. Vậy vế phải lớn hơn $tM/2 > n$, mâu thuẫn.
:::

::: solution exr:ldec-soft
1. Đặt $g(x) = Q(x, f(x))$. Theo @prop:ldec-composition, $(x - \alpha_i)^{m_{i, f(\alpha_i)}}$ là ước của $g$ với mỗi $i$; với số mũ 0, điều này là hiển nhiên. Các $\alpha_i$ phân biệt, nên tích của các lũy thừa này là ước của $g$. Bậc của tích lớn hơn $D$, trong khi $\deg g \le D$ hoặc $g = 0$. Vậy $g = 0$, và $y - f$ là ước của $Q$.
2. Có $\sum_{i, \beta} m_{i\beta}(m_{i\beta} + 1)/2$ điều kiện. Để được @thm:ldec-multiplicity, lấy $m_{i, y_i} = r$ và mọi giá trị khác bằng 0.
:::

::: solution exr:ldec-compute
Mục $r$: $e$ có nghĩa là $r$ là bội nhỏ nhất cho bán kính $e$.

| $(n, k)$ | $r$ nhỏ nhất: bán kính | $n - \sqrt{n(k - 1)}$ |
| --- | --- | --- |
| $(16, 2)$ | 1: 10, 2: 11 | 12 |
| $(32, 4)$ | 1: 19, 2: 20, 3: 21, 17: 22 | 22.20 |
| $(64, 4)$ | 1: 45, 2: 47, 3: 48, 5: 49, 38: 50 | 50.14 |
| $(255, 32)$ | 1: 144, 2: 153, 3: 157, 4: 159, 5: 160, 6: 161, 7: 162, 10: 163, 14: 164, 27: 165, 322: 166 | 166.09 |

Trong cả bốn trường hợp, bán kính cuối cùng là số nguyên lớn nhất nhỏ hơn cận, nên không cần $r$ lớn hơn. Với $(16, 2)$, bản thân số 12 không được phép. Với hạt giống 1, danh sách cho 11 lỗi có một phần tử, là đa thức được gửi $3 + 6x$, trong đó 3 và 6 là số hiệu của các phần tử trong gói `gf`. Hàm `TestEleven` làm việc này.
:::

::: solution exr:ldec-paper
1. Đặt $a = k - 1$, $r = \lceil Na/(t^2 - Na) \rceil$ và $D = rt - 1$. Như trong @prop:ldec-parameters, với $N$ thay cho $n$, ta có $1 \le r \le Na$ và $N_k(D) > (rt)^2/(2a) \ge Nr(r + 1)/2$. Vế phải là số điều kiện tuyến tính, nên $Q$ tồn tại. Một đa thức $f$ cắt mỗi đường thẳng đứng tại một điểm. Vậy các điểm của $T$ trên $y = f(x)$ có tọa độ thứ nhất phân biệt, và có ít nhất $t$ điểm như vậy. Như trong @thm:ldec-multiplicity, $Q(x, f(x))$ chia hết cho một tích có bậc ít nhất $rt > D$. Vậy nó bằng 0.
2. Số các $f$ không quá $\deg_y Q \le D/a < rt/a \le Nt$.
3. Ở bước 0 của thuật toán (trong phiên bản tháng 5 năm 1999 của các tác giả), bài báo lấy, với $u = t^2 - Na$,
$$ r = 1 + \left\lfloor \frac{Na + \sqrt{N^2a^2 + 4u}}{2u} \right\rfloor , \qquad D = rt - 1 . $$
Chữ $k$ của bài báo là $a$ của ta, $n$ của bài báo là $N$ của ta, và $l$ của bài báo là $D$ của ta. Phân số trên là nghiệm lớn hơn của $ux^2 - Nax - 1$, và nó lớn hơn $Na/u$. Vậy $r$ của bài báo ít nhất bằng $r$ trong phần 1. Bài báo dùng ước lượng yếu hơn một chút $N_k(D) \ge D(D + 2)/(2a)$, và số hạng $-1$ đến từ ước lượng này.
:::
