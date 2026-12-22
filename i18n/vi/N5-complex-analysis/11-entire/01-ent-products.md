---
title: Tích vô hạn
source: content/N5-complex-analysis/11-entire/01-ent-products.md
source_hash: "c37bb0d0"
translator: agent
reviewed_by: ""
---

Một tích của vô hạn số là giới hạn của các tích hữu hạn, giống như một chuỗi. Có một điểm khác biệt. Giới hạn $0$ có thể đến từ các thừa số đều khác $0$, như với $\prod 1/2$. Một tích như vậy không nói gì về các không điểm, nên ta không coi nó là hội tụ.

## Sự hội tụ

::: definition def:ent-infinite-product (Tích vô hạn)
Cho $p_1, p_2, \dots$ là các số phức. **Tích vô hạn** $\prod_{n=1}^{\infty} p_n$ *hội tụ* khi chỉ có hữu hạn $p_n$ bằng $0$, và khi với một $n_0$ nào đó sau thừa số bằng không cuối cùng, các tích riêng phần $\prod_{n = n_0}^{N} p_n$ có giới hạn $Q \ne 0$ khi $N \to \infty$. Khi đó giá trị của tích là
$$ \prod_{n=1}^{\infty} p_n = \lim_{N \to \infty} P_N , \qquad P_N = \prod_{n=1}^{N} p_n , $$
tức là $p_1 \cdots p_{n_0 - 1} Q$. Nếu không, tích phân kỳ.
:::

::: lean def:ent-infinite-product
:::

Giá trị của một tích hội tụ bằng $0$ đúng khi một trong các thừa số của nó bằng $0$. Định nghĩa không phụ thuộc vào cách chọn $n_0$. Nếu tích hội tụ, thì $p_n = P_n/P_{n-1} \to Q/Q = 1$ với $n$ lớn. Vì vậy ta viết các thừa số dưới dạng $p_n = 1 + a_n$ với $a_n \to 0$.

Hai trường hợp đơn giản nhất là tích rút gọn được. Tích $\prod_{n \ge 1} (1 + \frac{1}{n})$ có $P_N = \frac{2}{1} \cdot \frac{3}{2} \cdots \frac{N + 1}{N} = N + 1$, nên nó phân kỳ. Tích $\prod_{n \ge 2} (1 - \frac{1}{n^2})$ có các thừa số $\frac{(n - 1)(n + 1)}{n \cdot n}$, và
$$ \prod_{n=2}^{N} \Big( 1 - \frac{1}{n^2} \Big) = \frac{1 \cdot 3}{2 \cdot 2} \cdot \frac{2 \cdot 4}{3 \cdot 3} \cdots \frac{(N - 1)(N + 1)}{N \cdot N} = \frac{N + 1}{2N} \to \frac{1}{2} . $$
Sự khác biệt nằm ở độ lớn của các $a_n$: chuỗi $\sum 1/n$ phân kỳ còn $\sum 1/n^2$ hội tụ.

Ước lượng tiếp theo so sánh một tích với tổng các $|a_n|$ của nó. Với hữu hạn số $a_1, \dots, a_N$,
$$ \Big| \prod_{n=1}^{N} (1 + a_n) - 1 \Big| \le \prod_{n=1}^{N} (1 + |a_n|) - 1 \le e^{\sum_{n=1}^{N} |a_n|} - 1 . $$ {#eq:ent-product-bound}
Bất đẳng thức thứ nhất đúng với $N = 1$. Nếu nó đúng với $N$, viết $P_{N+1} - 1 = (P_N - 1)(1 + a_{N+1}) + a_{N+1}$ và áp dụng bất đẳng thức tam giác. Bất đẳng thức thứ hai suy ra từ $1 + x \le e^{x}$ với $x \ge 0$.

::: theorem thm:ent-product-convergence (Tích hội tụ tuyệt đối)
Cho $\sum_n |a_n| < \infty$. Khi đó tích $\prod_n (1 + a_n)$ hội tụ. Giá trị của nó bằng $0$ đúng khi $a_n = -1$ với một $n$ nào đó.
:::

::: proof
Lấy $n_0$ với $\sum_{n \ge n_0} |a_n| \le \frac{1}{2}$. Khi đó $|a_n| < 1$ với $n \ge n_0$, nên không thừa số nào sau $n_0$ bằng $0$. Đặt $Q_N = \prod_{n = n_0}^{N} (1 + a_n)$. Theo @eq:ent-product-bound, $|Q_N - 1| \le e^{1/2} - 1 < 0.65$, nên $|Q_N| \le 2$ và $|Q_N| \ge 1 - 0.65 = 0.35$. Với $M > N \ge n_0$,
$$ |Q_M - Q_N| = |Q_N| \, \Big| \prod_{n = N + 1}^{M} (1 + a_n) - 1 \Big| \le 2 \big( e^{\sum_{n > N} |a_n|} - 1 \big) . $$
Vế phải dần tới $0$ khi $N \to \infty$, nên các $Q_N$ lập thành một dãy Cauchy và có giới hạn $Q$. Vì $|Q_N| \ge 0.35$, cũng có $|Q| \ge 0.35$, và $Q \ne 0$.
:::

::: lean thm:ent-product-convergence
:::

Với $a_n \ge 0$ chiều ngược lại cũng đúng. Khai triển tích: $\prod_{n \le N} (1 + a_n) \ge 1 + \sum_{n \le N} a_n$. Vậy tích của các $1 + a_n$ hội tụ đúng khi $\sum a_n$ hội tụ. Với $a_n$ phức, chuỗi $\sum a_n$ có thể hội tụ trong khi tích phân kỳ (@exr:ent-products-converge).

Lôgarit cho một cách nhìn thứ hai. Nếu $|a_n| < 1$, lôgarit chính (@def:cps-principal-log) cho $1 + a_n = e^{\operatorname{Log}(1 + a_n)}$, và $P_N = \exp \sum_{n \le N} \operatorname{Log}(1 + a_n)$. Theo @prop:cps-log-series, $|\operatorname{Log}(1 + a) - a| \le |a|^2$ với $|a| \le \frac{1}{2}$. Vậy với $\sum a_n$ hội tụ tuyệt đối, chuỗi các lôgarit cũng hội tụ tuyệt đối.

## Tích của các hàm chỉnh hình

::: theorem thm:ent-product-holomorphic (Tích của các hàm chỉnh hình)
Cho $U$ mở và $f_n = 1 + g_n$ chỉnh hình trên $U$. Giả sử rằng $\sum_n \sup_K |g_n| < \infty$ với mỗi tập compact $K \subseteq U$. Khi đó:

1. Các tích riêng phần $F_N = f_1 \cdots f_N$ hội tụ đều địa phương trên $U$ tới một hàm chỉnh hình $F$.
2. Một điểm $a \in U$ là không điểm của $F$ đúng khi nó là không điểm của một $f_n$ nào đó. Cấp của nó như một không điểm của $F$ bằng tổng các cấp của nó như không điểm của các $f_n$, và chỉ có hữu hạn cấp trong số này là dương.
3. Trên tập mà ở đó $F \ne 0$,
$$ \frac{F'}{F} = \sum_{n=1}^{\infty} \frac{f_n'}{f_n} , $$ {#eq:ent-log-derivative}
và chuỗi hội tụ đều địa phương ở đó.
:::

::: proof
1. Cho $K$ compact và $S = \sum_n \sup_K |g_n|$. Theo @eq:ent-product-bound, $|F_N| \le e^{S}$ trên $K$, và với $M > N$
$$ |F_M - F_N| \le |F_N| \, \Big| \prod_{n = N + 1}^{M} f_n - 1 \Big| \le e^{S} \big( e^{\sum_{n > N} \sup_K |g_n|} - 1 \big) \quad \text{trên } K . $$
Vậy $(F_N)$ là dãy Cauchy đều trên $K$. Giới hạn $F$ chỉnh hình theo @thm:cif-weierstrass.

2. Cho $a \in U$, và lấy một đĩa đóng $K \subseteq U$ tâm $a$. Chọn $n_0$ với $\sum_{n \ge n_0} \sup_K |g_n| \le \frac{1}{2}$. Chứng minh của @thm:ent-product-convergence cho thấy $Q_N = \prod_{n = n_0}^{N} f_n$ hội tụ đều trên $K$ tới một hàm $Q$ với $|Q| \ge 0.35$. Trên phần trong của $K$ ta có $F = f_1 \cdots f_{n_0 - 1} \, Q$, và $Q$ không có không điểm. Vậy các không điểm của $F$ gần $a$ là các không điểm của $n_0 - 1$ thừa số đầu, và các cấp của chúng cộng lại (@prop:cif-factor).

3. Trên phần trong của $K$, bỏ đi các không điểm của $f_1, \dots, f_{n_0 - 1}$,
$$ \frac{F'}{F} = \sum_{n < n_0} \frac{f_n'}{f_n} + \frac{Q'}{Q} , \qquad \frac{Q_N'}{Q_N} = \sum_{n = n_0}^{N} \frac{f_n'}{f_n} . $$
Theo @thm:cif-weierstrass, $Q_N' \to Q'$ đều địa phương. Vì $|Q_N| \ge 0.35$, các thương $Q_N'/Q_N$ hội tụ đều địa phương tới $Q'/Q$.
:::

::: lean thm:ent-product-holomorphic
:::

Công thức @eq:ent-log-derivative là lý do khiến tích và tổng gần gũi nhau: đạo hàm lôgarit (@def:argp-log-derivative) biến một tích thành một tổng. @sec:ent-sine dùng nó cho hàm sin.

::: check chk:ent-products
1. Tích $\prod_{n \ge 1} (1 + \frac{1}{n^3})$ có hội tụ không? Tích $\prod_{n \ge 1} (1 - \frac{1}{n + 1})$ có hội tụ không?
2. Chứng tỏ rằng $\prod_{n \ge 1} (1 + \frac{z}{n^2})$ là một hàm nguyên, và tìm các không điểm của nó.
3. Cho $F = \prod_{n \ge 1} (1 - z^2/n^2)$. Viết $F'/F$ dưới dạng một chuỗi.
:::
