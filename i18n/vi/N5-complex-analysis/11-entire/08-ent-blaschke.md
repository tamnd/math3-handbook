---
title: Tích Blaschke
source: content/N5-complex-analysis/11-entire/08-ent-blaschke.md
source_hash: "3cdc478a"
translator: agent
reviewed_by: ""
---

Trên đĩa đơn vị $\mathbb{D}$, [[disc-automorphism|tự đẳng cấu của đĩa]] $\varphi_a(z) = \frac{z - a}{1 - \bar a z}$ đóng vai trò của thừa số $z - a$. Nó có một không điểm, tại $a$, và có môđun $1$ trên đường tròn. Tích của các thừa số như vậy cho các hàm trên đĩa có các không điểm cho trước và có môđun $1$ trên đường tròn.

## Tích hữu hạn

::: definition def:ent-blaschke (Tích Blaschke)
Một **tích Blaschke hữu hạn** bậc $n \ge 1$ là một hàm
$$ B(z) = e^{i\theta} \prod_{k=1}^{n} \frac{z - a_k}{1 - \bar a_k z} , \qquad a_1, \dots, a_n \in \mathbb{D}, \quad \theta \in \mathbb{R} . $$ {#eq:ent-blaschke}
Với một dãy $a_1, a_2, \dots$ trong $\mathbb{D} \setminus \{0\}$ và $m \ge 0$, **tích Blaschke** vô hạn là
$$ B(z) = z^m \prod_{n=1}^{\infty} \frac{|a_n|}{a_n} \, \frac{a_n - z}{1 - \bar a_n z} , $$ {#eq:ent-blaschke-infinite}
khi tích hội tụ.
:::

::: lean def:ent-blaschke
:::

Một tích Blaschke hữu hạn chỉnh hình trên một đĩa $D(0, R)$ với $R > 1$, có các không điểm $a_k$, và $|B| = 1$ trên đường tròn theo @prop:conf-phi. Theo nguyên lý môđun cực đại, $|B| < 1$ trên $\mathbb{D}$. Với $n = 1$, các tích Blaschke hữu hạn là các tự đẳng cấu của đĩa (@thm:conf-disc-automorphisms). @fig:ent-blaschke cho thấy một tích bậc $3$.

::: figure fig:ent-blaschke {fig=n5-ent-blaschke width=0.42}
Các đường mức $|B| = 0.05$, $0.15$, $0.4$ và $0.8$ của tích Blaschke $B$ bậc $3$ với các không điểm $0.5$, $-0.4 + 0.4i$ và $-0.2 - 0.6i$ (các chấm). Với hai mức nhỏ hơn, đường cong có ba phần đóng, mỗi phần bao quanh một không điểm. Các đường $|B| = 0.4$ và $0.8$ là các đường cong đóng đơn bao quanh cả ba không điểm, và đường thứ hai gần đường tròn đơn vị, nơi $|B| = 1$.
:::

Các tích Blaschke hữu hạn là các hàm duy nhất thuộc loại này.

::: corollary cor:ent-finite-blaschke (Ánh xạ của đĩa có môđun 1 trên đường tròn) {lean="none: needs a product over the zeros in the disc and a count of the solutions; the proof is long"}
Cho $f$ liên tục trên $\bar{\mathbb{D}}$, chỉnh hình trên $\mathbb{D}$, và $|f(z)| = 1$ với $|z| = 1$. Khi đó $f$ là một hằng số có môđun $1$ hoặc là một tích Blaschke hữu hạn. Một tích Blaschke hữu hạn bậc $n$ nhận mỗi giá trị $w \in \mathbb{D}$ đúng $n$ lần trong $\mathbb{D}$, đếm theo cấp.
:::

::: proof
Do tính liên tục, $|f| > \frac{1}{2}$ trên một hình vành khăn $1 - \delta \le |z| \le 1$. Vậy các không điểm của $f$ nằm trong đĩa compact $|z| \le 1 - \delta$. Chúng cô lập (@prop:cif-zeros-isolated), vì $f$ không đồng nhất bằng $0$, nên chỉ có hữu hạn không điểm. Nếu không có không điểm nào, đặt $B = 1$. Nếu có, cho $B$ là tích Blaschke hữu hạn với các không điểm của $f$, lặp lại theo cấp của chúng, và $\theta = 0$.

Các thương $f/B$ và $B/f$ có các kỳ dị khử được tại các không điểm, theo @prop:cif-factor, và không có không điểm trong $\mathbb{D}$. Chúng liên tục trên $\bar{\mathbb{D}}$ và có môđun $1$ trên đường tròn. Theo nguyên lý môđun cực đại (@cor:cif-maximum-boundary), $|f/B| \le 1$ và $|B/f| \le 1$ trên $\mathbb{D}$. Vậy $|f/B| = 1$, và $f/B$ là một hằng số $e^{i\theta}$ theo @prop:hol-modulus-constant.

Cho $B$ có bậc $n$ và cho $|w| < 1$. Trên đường tròn $|z| = r$ gần $1$, $|B| > |w|$, vì $|B| \to 1$. Theo [[rouche-theorem|định lý Rouché]] (@thm:argp-rouche), $B - w$ và $B$ có cùng số không điểm trong $D(0, r)$, và số này bằng $n$ với $r$ gần $1$.
:::

Vậy các tích Blaschke hữu hạn là các ánh xạ từ $\mathbb{D}$ lên $\mathbb{D}$ liên tục tới tận đường tròn và đưa đường tròn vào chính nó. Một đa thức bậc $n$ ánh xạ $\mathbb{C}$ lên $\mathbb{C}$ $n$ lần; một tích Blaschke hữu hạn bậc $n$ làm điều tương tự với $\mathbb{D}$.

## Không điểm của các hàm bị chặn

Một hàm chỉnh hình bị chặn trên $\mathbb{D}$ có thể có vô hạn không điểm, nhưng chúng không thể tiến tới đường tròn quá chậm. Công thức Jensen cho điều kiện chính xác.

::: theorem thm:ent-blaschke-condition (Điều kiện Blaschke) {lean="none: infinite Blaschke products are not in Mathlib; the proof is long"}
1. Cho $f$ chỉnh hình và bị chặn trên $\mathbb{D}$, không đồng nhất bằng $0$, và cho $a_1, a_2, \dots$ là các không điểm của nó, lặp lại theo cấp của chúng. Khi đó $\sum_n (1 - |a_n|) < \infty$.
2. Cho $a_n \in \mathbb{D} \setminus \{0\}$ với $\sum_n (1 - |a_n|) < \infty$. Khi đó tích @eq:ent-blaschke-infinite hội tụ đều địa phương trên $\mathbb{D}$. Các không điểm của nó là $0$, với cấp $m$, và các $a_n$, và $|B| < 1$ trên $\mathbb{D}$.
:::

Ta phác thảo chứng minh. Với phần 1, chia $f$ cho $z^k$ và cho một cận, sao cho $|f| \le 1$ và $f(0) \ne 0$. Khi đó @eq:ent-jensen cho $\sum_{|a_n| < r} \log \frac{r}{|a_n|} \le -\log |f(0)|$ với mỗi $r < 1$, và $\log \frac{1}{x} \ge 1 - x$ cho điều kiện. Với phần 2, trên $|z| \le r$ thừa số ứng với $a$ sai khác $1$ không quá $\frac{1 + r}{1 - r} (1 - |a|)$, và @thm:ent-product-holomorphic áp dụng được.

Thừa số $\frac{|a_n|}{a_n}$ làm cho mỗi thừa số dương tại $0$; nếu không có nó tích có thể phân kỳ. Các không điểm $1 - \frac{1}{n^2}$ thỏa điều kiện, còn các không điểm $1 - \frac{1}{n}$ thì không. Vậy không có hàm chỉnh hình bị chặn nào trên $\mathbb{D}$ khác $0$ triệt tiêu tại mọi điểm $1 - \frac{1}{n}$, mặc dù một hàm nguyên có thể có bất kỳ các không điểm nào không có điểm giới hạn. Trong N7, các tích Blaschke tách mỗi hàm chỉnh hình bị chặn thành các không điểm của nó và một thừa số không có không điểm.

::: check chk:ent-blaschke
1. Tìm tích Blaschke hữu hạn bậc $2$ với các không điểm $0$ và $\frac{1}{2}$ và $B'(0) > 0$.
2. Chứng tỏ rằng $|B(z)| \to 1$ khi $|z| \to 1$ với một tích Blaschke hữu hạn $B$.
3. Một hàm chỉnh hình bị chặn trên $\mathbb{D}$ có thể có các không điểm $1 - 2^{-n}$ với mọi $n \ge 1$ không?
:::
