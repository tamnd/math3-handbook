---
title: "Lời giải"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/solutions.md
source_hash: "47cff9c9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ogh-opening

1. Điều kiện $(0, 0) < (a, b)$ đòi hỏi $a \ge 0$, và $(a, b) < (1, 0)$ đòi hỏi $a \le 0$. Vậy $a = 0$ và $b > 0$. Các cặp đó là các $(0, b)$ với $b \ge 1$, có vô hạn cặp như thế.
2. Bây giờ $(n, 0) < (0, 1)$ với mọi $n$. Vậy $(1, 0)$ nhỏ vô hạn so với $(0, 1)$.
:::

::: answer chk:ogh-po-groups

1. Ở đây $\{1\}\{1\} = \{1\}$, $\{1\} \cap \{1\} = \{1\}$ và $g 1 g^{-1} = 1$. Thứ tự là $a \le b$ khi $a^{-1} b = 1$, tức là quan hệ bằng nhau.
2. Không. Cả $(1, -1)$ và $(-1, 1)$ đều nằm trong tập này, nên tập này giao với tập đối của nó không chỉ tại $(0, 0)$.
:::

::: answer chk:ogh-l-groups

1. $u^+ = (2, -3) \vee (0, 0) = (2, 0)$ và $u^- = (-2, 3) \vee (0, 0) = (0, 3)$. Thật vậy, $u = u^+ - u^-$.
2. Giả sử $0 < a$. Cộng thêm $a$ hai lần cho $a < 2a < 3a = 0$, nên $0 < 0$, điều này sai. Vậy không có $a$ nào lớn hơn $0$, và $a < b$ sẽ cho $0 < b - a$. Vậy thứ tự là quan hệ bằng nhau. Với quan hệ bằng nhau, $0$ và $1$ không có cận trên, nên thứ tự này không phải là một thứ tự dàn, như @prop:ogh-torsion-free dự đoán.
:::

::: answer chk:ogh-archimedean

1. Nó là nhóm Archimedes, vì nó là một nhóm con của $\mathbb{R}$. Nó không có phần tử dương nhỏ nhất. Số $u = \sqrt{2} - 1$ thỏa mãn $0 < u < 1$, và các lũy thừa của nó nằm trong vành $\mathbb{Z}[\sqrt{2}] = \mathbb{Z} + \mathbb{Z}\sqrt{2}$. Chúng dương và dần tới $0$, nên với mỗi phần tử dương, có một lũy thừa của $u$ nhỏ hơn nó.
2. $m = -3$, vì $-9 \le -7 < -6$.
:::

::: answer chk:ogh-holder

1. $3m \le ng$ khi và chỉ khi $m/n \le g/3$. Vậy $\varphi_e(g) = g/3$.
2. $e^m \le g^n$ nghĩa là $(m, 0) \le (0, n)$, tức là $m \le 0$. Vậy giá trị là $0$, giống như với $(0, 0)$, và ánh xạ không đơn ánh. Bước 4 không thực hiện được: không có bội nào của $g$ vượt quá $e$.
:::

::: answer chk:ogh-convex

1. Không. $0 \le 1 \le 2$ với $0, 2 \in 2\mathbb{Z}$ và $1 \notin 2\mathbb{Z}$.
2. Có ba lớp: các phần tử dương $(0, 0, c)$, các phần tử dương $(0, b, c)$ với $b \ne 0$, và các phần tử dương $(a, b, c)$ với $a \ne 0$. Hai phần tử của cùng một tập chặn lẫn nhau bằng các bội. Một phần tử của một tập đứng sau vượt quá mỗi bội của một phần tử của một tập đứng trước.
:::

::: answer chk:ogh-orderable

1. $(1, 0) = v_1 - v_2$. Hệ số đầu tiên là $1 > 0$, nên $(1, 0)$ là dương.
2. Phần tử $(0, 1)$ có cấp $2$, nên nhóm này không phải là nhóm không xoắn.
:::

::: answer chk:ogh-fields

1. Có: $x + 1$ là đa thức chuẩn hóa và $x^2 - 3x$ có hệ số cao nhất $1$. Ngoài ra $x^2 - 100x$ có hệ số cao nhất $1$, nên $x^2 > 100x$.
2. Gọi thứ tự này là $\le'$ và đặt $\sigma(a + b\sqrt{2}) = a - b\sqrt{2}$. Khi đó $\sigma$ là một đồng cấu vành vào $\mathbb{R}$ bảo toàn $\le'$, theo định nghĩa của $\le'$. Vậy $\le'$ là Archimedes, và theo tính duy nhất, ánh xạ cần tìm là $\sigma$.
:::

::: answer chk:ogh-next

1. Bước 1, bước này chứng minh rằng một nhóm sắp thứ tự Archimedes là nhóm abel mà không giả thiết điều đó.
2. `hahnEmbedding_isOrderedAddMonoid`, cùng với `hahnEmbedding_isOrderedModule` cho các môđun sắp thứ tự.
:::

## Bài tập

::: solution exr:ogh-coordinate
Thứ tự theo tọa độ là một thứ tự bộ phận được phép cộng bảo toàn, vì mỗi tọa độ đều như vậy. Với $u, v$, đặt $w_i = \max(u_i, v_i)$. Khi đó $w \ge u$ và $w \ge v$. Mỗi cận trên $z$ có $z_i \ge u_i$ và $z_i \ge v_i$, nên $z \ge w$. Vậy $w = u \vee v$, và cũng như vậy, giá trị nhỏ nhất theo từng tọa độ là $u \wedge v$.
:::

::: solution exr:ogh-lex-total
Nếu $u \ne v$, chúng khác nhau tại một chỉ số đầu tiên, nên $u < v$ hoặc $v < u$. Về tính bắc cầu, cho $u < v$ với chỗ khác nhau đầu tiên tại $i$, và $v < w$ với chỗ khác nhau đầu tiên tại $j$. Cho $k = \min(i, j)$. Ba vectơ trùng nhau trước $k$, và $u_k < w_k$ trong mỗi trường hợp $i < j$, $i = j$ và $j < i$. Vậy $u < w$. Cộng $s$ vào $u$ và $v$ giữ nguyên chỗ khác nhau đầu tiên và dấu của nó, nên phép cộng bảo toàn thứ tự.

Với $n = 1$, đây là $\mathbb{Z}$, là nhóm Archimedes. Với $n \ge 2$, cho $a = (0, \dots, 0, 1)$ và $b = (1, 0, \dots, 0)$. Khi đó $ka < b$ với mọi $k \ge 1$, nên thứ tự này không phải là thứ tự Archimedes.
:::

::: solution exr:ogh-inverse
Nhân $a < b$ ở bên trái với $a^{-1}$ và ở bên phải với $b^{-1}$. Các bất đẳng thức ngặt còn đúng sau phép nhân, nên $b^{-1} < a^{-1}$. Với $a = 1$ và $b = g$, điều này cho: $g > 1$ kéo theo $g^{-1} < 1$. Với $a = g^{-1}$ và $b = 1$, nó cho chiều ngược lại.
:::

::: solution exr:ogh-cone-q
$P = \{ q \in \mathbb{Q} : q \ge 0 \}$. Tổng của các số không âm là không âm, và $q \ge 0$ cùng với $-q \ge 0$ cho $q = 0$. Nhóm này là nhóm abel, nên điều kiện thứ ba đúng. Thứ tự đảo ngược có $a \le' b$ khi $b \le a$, tức là khi $0 \le a - b$, hay $b - a \in -P$. Vậy nón của nó là $-P$.
:::

::: solution exr:ogh-roots
Giả sử $g \ne h$, chẳng hạn $g < h$, vì thứ tự là toàn phần. Ta chứng minh $g^k < h^k$ với $k \ge 1$ bằng quy nạp. Nếu $g^k < h^k$, thì $g^{k+1} = g^k g < h^k g < h^k h = h^{k+1}$, vì các bất đẳng thức ngặt còn đúng sau phép nhân. Vậy $g^n < h^n$, một mâu thuẫn. Nếu $a^n = 1 = 1^n$, điều này cho $a = 1$.
:::

::: solution exr:ogh-chain
Với $g \in G$, đặt $\lvert g \rvert = \max(g, g^{-1})$. Theo @exr:ogh-inverse, $\lvert g \rvert \ge 1$. Một nhóm con chứa $g$ khi và chỉ khi nó chứa $\lvert g \rvert$.

Cho $C$ và $D$ là lồi, và giả sử $c \in C \setminus D$. Cho $d \in D$. Nếu $\lvert c \rvert \le \lvert d \rvert$, thì $1 \le \lvert c \rvert \le \lvert d \rvert$, và tính lồi của $D$ cho $c \in D$, điều này sai. Vậy $\lvert d \rvert < \lvert c \rvert$. Khi đó $1 \le \lvert d \rvert \le \lvert c \rvert$ cho $\lvert d \rvert \in C$, nên $d \in C$. Do đó $D \subseteq C$.
:::

::: solution exr:ogh-join-identity
Theo @exr:ogh-inverse, $a \le b$ khi và chỉ khi $b^{-1} \le a^{-1}$. Vậy $z \le x$ và $z \le y$ khi và chỉ khi $z^{-1} \ge x^{-1}$ và $z^{-1} \ge y^{-1}$. Ánh xạ $z \mapsto z^{-1}$ là một song ánh, nên nó biến cận dưới lớn nhất của $x, y$ thành cận trên nhỏ nhất của $x^{-1}, y^{-1}$. Đây là $(x \wedge y)^{-1} = x^{-1} \vee y^{-1}$.

Lấy nghịch đảo hai vế của đồng nhất thức của @thm:ogh-l-group-distributive (1): $(x \wedge y)^{-1} = y^{-1} (x \vee y) x^{-1}$. Nhân với $y$ ở bên trái và với $x$ ở bên phải: $y (x \wedge y)^{-1} x = x \vee y$.
:::

::: solution exr:ogh-parts
@thm:ogh-l-group-distributive (1) với $x = 1$ và $y = g$ cho $1 \wedge g = (1 \vee g)^{-1} g$, nên $g = (g \vee 1)(g \wedge 1)$. Theo @exr:ogh-join-identity, $(g \wedge 1)^{-1} = g^{-1} \vee 1 = g^-$, nên $(g^-)^{-1} = g \wedge 1$. Do đó $g^+ (g^-)^{-1} = (g \vee 1)(g \wedge 1) = g$.

Theo @thm:ogh-l-group-distributive (2), $g^+ \wedge g^- = (g \vee 1) \wedge (g^{-1} \vee 1) = (g \wedge g^{-1}) \vee 1$. Đặt $a = g \wedge g^{-1}$. Từ $a \le g$ và $a \le g^{-1}$ ta được $a^2 \le g g^{-1} = 1$. Cho $b = a \vee 1$. Theo @eq:ogh-translate, $b^2 = (a \vee 1) a \vee (a \vee 1) = a^2 \vee a \vee 1 = a \vee 1 = b$, vì $a^2 \le 1$. Vậy $b = 1$, tức là $a \vee 1 = 1$. Do đó $g^+ \wedge g^- = 1$.
:::

::: solution exr:ogh-lex-convex
Ba nhóm con này là lồi: với $\{0\} \times \mathbb{Z}$, đây là @ex:ogh-lex-convex. Cho $C$ là một nhóm con lồi khác $\{(0, 0)\}$, và viết $\lvert u \rvert = \max(u, -u)$.

Giả sử $C \subseteq \{0\} \times \mathbb{Z}$. Khi đó $C = \{0\} \times k\mathbb{Z}$ với ít nhất một $k \ge 1$ (@thm:cos-subgroups-of-z). Vì $(0, 0) \le (0, 1) \le (0, k)$, ta được $(0, 1) \in C$ và $C = \{0\} \times \mathbb{Z}$.

Nếu không, $C$ chứa một $(a, b)$ nào đó với $a \ne 0$, và do đó, sau khi đổi dấu, $(a, b) \in C$ với $a > 0$. Cho $u = (c, d)$, và lấy $n$ thỏa mãn $na > \lvert c \rvert$. Khi đó $(0, 0) \le \lvert u \rvert < (na, nb)$, vì tọa độ thứ nhất của $\lvert u \rvert$ là $\lvert c \rvert$. Vậy $\lvert u \rvert \in C$ và $u \in C$. Do đó $C$ là toàn bộ nhóm.
:::

::: solution exr:ogh-compute
Hàm `Sign` của gói tìm dấu của $a + b\sqrt{2}$ chỉ bằng các số nguyên. Hàm `HolderFloor(g, n)` trả về $m$ lớn nhất thỏa mãn $\operatorname{Sign}(ng - m) \ge 0$, đó là $m_n$. Hàm `HolderBounds(g, N)` trả về $m_n/n$ lớn nhất và $(m_n + 1)/n$ nhỏ nhất với $n \le N$. Phép thử `TestCompute` chạy nó với $g = \sqrt{2}$ và $N = 50$. Đây là phép kiểm tra dấu.

```go file=examples/A14/ordered/ordered.go region=sign
sa, sb := sgn(x.A), sgn(x.B)
if sa == sb || sb == 0 {
    return sa
}
if sa == 0 {
    return sb
}
// A and B have opposite signs. Then A^2 = 2B^2 is impossible, since √2 is irrational, and the term with the
// larger square decides.
if x.A*x.A > 2*x.B*x.B {
    return sa
}
return sb
```

| cận | phân số | giá trị, làm tròn ra phía ngoài |
| --- | --- | --- |
| $m_n/n$ lớn nhất | $41/29$ | $1.4137$ |
| $(m_n + 1)/n$ nhỏ nhất | $58/41$ | $1.4147$ |

Vậy $41/29 \le \varphi_1(\sqrt{2}) \le 58/41$, tức là $1.4137 \le \varphi_1(\sqrt{2}) \le 1.4147$, và quả thật $\sqrt{2} = 1.41421\ldots$. Một phép kiểm tra không cần máy tính: $41/29 < \sqrt{2} < 99/70 < 58/41$, và $99 \cdot 29 - 41 \cdot 70 = 1 = 58 \cdot 70 - 99 \cdot 41$. Vậy mỗi phân số nằm thực sự giữa $41/29$ và $58/41$ hoặc là $99/70$ hoặc có mẫu số ít nhất là $29 + 70 = 99$. Vậy không có phân số nào có mẫu số không quá $50$ nằm thực sự giữa chúng.
:::

::: solution exr:ogh-orders-q
Thứ tự thông thường và thứ tự đảo ngược của nó là hai thứ tự như thế. Cho $P$ là nón dương của một thứ tự bất kỳ như thế. Nếu $p \in P$, thì $np = p + \dots + p \in P$ với $n \ge 1$. Theo @prop:ogh-cone (4), $1 \in P$ hoặc $-1 \in P$; chẳng hạn $1 \in P$, khi đó mỗi số nguyên dương nằm trong $P$. Cho $a, b \ge 1$ là các số nguyên. Nếu $a/b \notin P$, thì $-a/b \in P$, nên $-a = b(-a/b) \in P$. Cùng với $a \in P$, điều này mâu thuẫn với $P \cap (-P) = \{0\}$. Vậy $P$ chứa các số hữu tỉ không âm, và $P \cap (-P) = \{0\}$ buộc $P$ bằng tập các số hữu tỉ không âm. Vậy thứ tự này là thứ tự thông thường. Nếu $-1 \in P$, cùng lập luận đó cho thứ tự đảo ngược.
:::

::: solution exr:ogh-polynomials
Cho $P$ là tập các đa thức dương cùng với $0$. Hệ số cao nhất của $p + q$ là hệ số cao nhất của $p$, của $q$, hoặc tổng của chúng, nên $P + P \subseteq P$. Chỉ có đúng một trong hai đa thức $p$ và $-p$ nằm trong $P$ khi $p \ne 0$. Theo @prop:ogh-cone, điều này cho một nhóm sắp thứ tự. Với mỗi $n$, $x - n$ có hệ số cao nhất $1$, nên $n \cdot 1 < x$, và nhóm này không phải là nhóm Archimedes.

Cho $p, q > 0$. Nếu $\deg p = \deg q = d$, lấy $n > \mathrm{LC}(p)/\mathrm{LC}(q)$. Khi đó $nq - p$ có bậc $d$ và một hệ số cao nhất dương, nên $p \le nq$. Cũng như vậy, $q \le np$ với ít nhất một $n$, nên $p \asymp q$. Nếu $\deg p < \deg q$, thì $q - np$ có hệ số cao nhất của $q$, nên $np < q$ với mọi $n$, và $p \not\asymp q$.
:::

::: solution exr:ogh-subgroups-r
(1) Nếu $S = \{0\}$, thì nó là nhóm cyclic. Nếu không, $S$ có một phần tử dương. Cho $a$ là cận dưới đúng của các phần tử dương của $S$.

Cho $a > 0$. Nếu $a \notin S$, có $b, c \in S$ thỏa mãn $a < c < b < 2a$, nên $b - c \in S$ và $0 < b - c < a$, điều này sai. Vậy $a \in S$. Với $x \in S$, cho $n$ là số nguyên thỏa mãn $na \le x < (n + 1)a$. Khi đó $x - na \in S$ và $0 \le x - na < a$, nên $x = na$. Vậy $S = \mathbb{Z}a$ là nhóm cyclic.

Cho $a = 0$, và cho $s < t$. Lấy $d \in S$ thỏa mãn $0 < d < t - s$. Cho $n$ là số nguyên nhỏ nhất thỏa mãn $nd > s$; số này tồn tại theo @thm:reals-archimedean. Khi đó $(n - 1)d \le s$, nên $s < nd \le s + d < t$. Vậy $S$ có điểm chung với mỗi khoảng mở, nên $S$ trù mật trong $\mathbb{R}$.

(2) Nếu $G$ có một phần tử nhỏ nhất lớn hơn $1$, thì nó đẳng cấu với $\mathbb{Z}$ theo @prop:ogh-discrete, nên nó là nhóm cyclic. Ánh xạ $\varphi_e$ là một đồng cấu đơn ánh (@thm:ogh-holder), nên $\varphi_e(G)$ là một nhóm con của $\mathbb{R}$ đẳng cấu với $G$. Nó không cyclic, nên nó trù mật theo (1).
:::

::: solution exr:ogh-rational-functions
Bậc không phụ thuộc vào cách chọn $p$ và $q$: $p/q = p'/q'$ cho $pq' = p'q$, nên $\deg p - \deg q = \deg p' - \deg q'$. Nếu $f, g$ và $f + g$ khác không, thì $\deg(f + g) \le \max(\deg f, \deg g)$. Vậy mỗi $R_k$ là một nhóm con. Ta dùng một bổ đề.

(L) Cho $f, g > 0$. Nếu $\deg f < \deg g$, thì $nf < g$ với mọi $n \ge 1$. Nếu $\deg f = \deg g$, thì $g \le nf$ với ít nhất một $n$.

Viết $f = p/q$ và $g = r/s$ với $q, s$ chuẩn hóa. Nếu $\deg f < \deg g$, thì $\deg(rq) > \deg(ps)$, nên $g - nf = (rq - nps)/qs$ có hệ số cao nhất $\mathrm{LC}(r) > 0$. Nếu các bậc bằng nhau, thì $rq$ và $ps$ có cùng một bậc $d$. Với $n > \mathrm{LC}(r)/\mathrm{LC}(p)$, hệ số của $x^d$ trong $nps - rq$ là $n \mathrm{LC}(p) - \mathrm{LC}(r) > 0$, nên $nf - g > 0$.

$R_k$ là lồi. Cho $0 < g \le f$ với $f \in R_k$. Theo (L), $\deg g > \deg f$ sẽ cho $f < g$. Vậy $\deg g \le \deg f \le k$ và $g \in R_k$.

Cho $C$ là lồi và $C \ne \{0\}$. Đặt $\lvert f \rvert = \max(f, -f)$, phần tử này có cùng bậc với $f$. Cho $f \in C$ khác không với $\deg f = k$. Ta khẳng định $R_k \subseteq C$. Cho $g \in R_k$ khác không. Theo (L), $\lvert g \rvert \le n \lvert f \rvert$ với ít nhất một $n \ge 1$, với $n = 1$ khi $\deg g < k$. Vì $n \lvert f \rvert \in C$, tính lồi cho $\lvert g \rvert \in C$, nên $g \in C$. Cho $D$ là tập các bậc của các phần tử khác không của $C$. Khi đó $C$ là hợp của các $R_k$ với $k \in D$, và các tập này tăng theo $k$. Nếu $D$ có một phần tử lớn nhất $k$, thì $C = R_k$. Nếu không, $C$ là toàn bộ trường. Các tập $R_k$ khác nhau, vì $x^k \in R_k \setminus R_{k-1}$.
:::

::: solution exr:ogh-maximal
Viết $\pi \colon G \to G/C$ cho ánh xạ thương. Theo @prop:ogh-quotient, $G/C$ là một nhóm abel sắp thứ tự, và $g \le h$ cho $\pi(g) \le \pi(h)$.

Giả sử rằng không có nhóm con lồi nào nằm thực sự giữa $C$ và $G$. Cho $x > 0$ và $y$ nằm trong $G/C$, với $x = \pi(a)$. Cho $E = C_x$ trong $G/C$ và $D = \pi^{-1}(E)$. Khi đó $D$ là một nhóm con chứa $C$ và $a$, và $a \notin C$ vì $x \ne 0$. Nó là lồi: $0 \le k \le h \in D$ cho $0 \le \pi(k) \le \pi(h) \in E$, nên $\pi(k) \in E$ và $k \in D$. Vậy $D = G$ và $E = G/C$. Do đó $y \le \lvert y \rvert \le nx < (n + 1)x$ với ít nhất một $n$, và $G/C$ là nhóm Archimedes.

Ngược lại, cho $G/C$ là nhóm Archimedes, và cho $D$ là lồi với $C \subsetneq D$. Lấy $d \in D \setminus C$; sau khi đổi dấu, $d > 0$. Khi đó $\pi(d) > 0$. Cho $g > 0$. Có một $n$ thỏa mãn $\pi(g) < n \pi(d) = \pi(nd)$, nên $g < nd$ theo định nghĩa của thứ tự của $G/C$. Tính lồi cho $g \in D$. Vậy $D$ chứa mỗi $g > 0$, và do đó chứa mỗi $g$. Do đó $D = G$. Bài tập này và lời giải của nó là của chúng tôi.
:::

::: solution exr:ogh-conrad
Phép nhân bên trái bảo toàn thứ tự, nên $a \le b$ khi và chỉ khi $1 \le a^{-1} b$. Nếu $x, y > 1$, thì $xy > x > 1$. Nếu $x \le 1$, thì $x^{k+1} = x x^k \le x \le 1$, nên $x^n \le 1$ với $n \ge 1$ bằng quy nạp. Ngoài ra $x < 1$ cho $1 < x^{-1}$.

Cho $h > 1$. Ta chứng minh rằng $x = g^{-1} h g$ thỏa mãn $x > 1$ với mỗi $g$. Ở đây $x \ne 1$ và $x^n = g^{-1} h^n g$. Với $g = 1$ thì không có gì phải chứng minh. Cho $g > 1$, và lấy $n$ thỏa mãn $g < h^n$. Khi đó $1 < g^{-1} h^n$, nên $x^n = (g^{-1} h^n) g$ là tích của hai phần tử lớn hơn $1$. Vậy $x^n > 1$, và $x \le 1$ là không thể. Cho $g < 1$, và đặt $k = g^{-1} > 1$. Nếu $x < 1$, thì $x^{-1} = k h^{-1} k^{-1} > 1$. Trường hợp $g > 1$, áp dụng cho $x^{-1}$ và $k$, cho $k^{-1} x^{-1} k > 1$. Nhưng $k^{-1} x^{-1} k = h^{-1} < 1$, một mâu thuẫn. Vậy $x > 1$.

Bây giờ cho $a \le b$ và $c \in G$. Khi đó $1 \le a^{-1} b$, nên $1 \le c^{-1} a^{-1} b c = (ac)^{-1} (bc)$, và $ac \le bc$. Chứng minh của chúng tôi theo ý tưởng của Clay và Rolfsen [@clayrolfsen2015, Lemma 2.2, p. 17].
:::

::: solution exr:ogh-lean
`Real.nonemptyOrderRingHom K` cho một đồng cấu vành `f : K →+*o ℝ` bảo toàn thứ tự, và `f.monotone'` là tính đơn điệu của nó. Về tính ngặt, cho $a < b$ với $f(a) = f(b)$. Khi đó $f(b - a) = 0$. Một đồng cấu vành từ một trường có hạt nhân $\{0\}$, đó là `map_eq_zero`, nên $b - a = 0$, một mâu thuẫn. Lời giải đã được kiểm tra với Lean 4.36.0 và Mathlib tại commit fc4f59e vào ngày 2026-12-29.

```lean
import Mathlib.Algebra.Order.Archimedean.Real.Hom

example (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K] [Archimedean K] :
    ∃ f : K →+*o ℝ, StrictMono f := by
  obtain ⟨f⟩ := Real.nonemptyOrderRingHom K
  refine ⟨f, fun a b hab => lt_of_le_of_ne (f.monotone' hab.le) fun h => ?_⟩
  have h1 : f (b - a) = 0 := by rw [map_sub, h, sub_self]
  exact sub_ne_zero.mpr hab.ne' ((map_eq_zero f).mp h1)
```
:::
