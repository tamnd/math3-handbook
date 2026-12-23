---
title: "Độ dài từ"
source: content/G17-geometric-group-theory/01-cayley-graphs/02-wmet-length.md
source_hash: "c851c416"
translator: agent
reviewed_by: ""
---

Một khoảng cách trên một nhóm nên phù hợp với cấu trúc nhóm: nếu bạn nhân hai phần tử từ bên trái với cùng một phần tử, khoảng cách của chúng không được thay đổi. Một tập phần tử sinh cho một khoảng cách như vậy, và việc chọn tập nào ít quan trọng.

## Độ dài và khoảng cách

Cho $S$ là một tập phần tử sinh của $G$. Một từ trong $S$ là một dãy hữu hạn $w = x_1 x_2 \cdots x_k$, có các chữ cái là các phần tử $s \in S$ hoặc các nghịch đảo hình thức $s^{-1}$ của chúng (@def:pres-word). Độ dài của nó là $\ell(w) = k$. Nó gọi tên tích các chữ cái của nó trong $G$, và từ rỗng gọi tên $1$.

Tập $S$ có thể chứa $1$, chứa cả $s$ lẫn $s^{-1}$, và chứa các phần tử cấp $2$. Việc thêm $1$ hoặc một nghịch đảo $s^{-1}$ vào $S$ không làm thay đổi độ dài nào, khoảng cách nào hay hình cầu nào.

::: definition def:wmet-word-length (Độ dài từ)
Cho $S$ là một tập phần tử sinh của $G$. **Độ dài từ** $|g|_S$ của $g \in G$ là độ dài nhỏ nhất của một từ trong $S$ gọi tên $g$. Ta viết $|g|$ nếu $S$ đã rõ.
:::

::: definition def:wmet-word-metric (Mêtric từ)
**Mêtric từ** của $S$ là hàm $d_S(g, h) = |g^{-1} h|_S$ trên $G \times G$. Ta viết $d$ nếu $S$ đã rõ. Hình cầu bán kính $n$ quanh $1$ là $B(n) = \{ g \in G : |g| \le n \}$, và $b(n)$ là số phần tử của nó.
:::

::: proposition prop:wmet-word-metric (Các quy tắc cho độ dài)
Với mọi $g, h, k \in G$, các điều sau đúng.

1. Ta có $|g| = 0$ đúng khi $g = 1$. Ngoài ra, ta có $|g^{-1}| = |g|$ và $|gh| \le |g| + |h|$.
2. Hàm $d$ là một mêtric trên $G$, và $d(kg, kh) = d(g, h)$.
3. Nếu $S$ hữu hạn và có $m$ phần tử, thì $b(n) \le (2m + 1)^n$. Vậy mỗi hình cầu là hữu hạn.
:::

::: proof
Chỉ có từ rỗng có độ dài $0$. Nếu $x_1 \cdots x_k$ gọi tên $g$, thì $x_k^{-1} \cdots x_1^{-1}$ gọi tên $g^{-1}$, nên $|g^{-1}| \le |g|$, và đẳng thức suy ra bằng tính đối xứng. Một từ cho $g$, nối tiếp bởi một từ cho $h$, là một từ cho $gh$. Điều này chứng minh phần 1. Vậy $d$ là một mêtric, với bất đẳng thức tam giác suy từ $g^{-1}k = (g^{-1}h)(h^{-1}k)$. Ngoài ra $(kg)^{-1}(kh) = g^{-1}h$. Với phần 3, mỗi phần tử của $B(n)$ là một tích gồm $n$ thừa số lấy từ tập gồm các $s$, các $s^{-1}$ và $1$. Tập này có không quá $2m + 1$ phần tử.
:::

Phần 2 nói rằng $G$ tác động lên $(G, d)$ bằng các phép đẳng cự, qua phép nhân bên trái. Phép nhân bên phải với $k$ dời mỗi phần tử đi cùng một khoảng, $d(g, gk) = |k|$, nhưng không nhất thiết bảo toàn khoảng cách. Trong $F_2$ ta có $d(1, a) = 1$, và sau khi nhân bên phải với $b$, khoảng cách là $d(b, ab) = |b^{-1} a b| = 3$.

## Thay đổi các phần tử sinh

::: proposition prop:wmet-change-generators (Hai tập phần tử sinh hữu hạn)
Cho $S$ và $T$ là hai tập phần tử sinh hữu hạn của $G$. Khi đó có một hằng số $C \ge 1$ sao cho
$$ \frac1C \, d_S(g, h) \le d_T(g, h) \le C \, d_S(g, h) \quad \text{với mọi } g, h \in G . $$ {#eq:wmet-change-generators}
Ta có thể lấy $C$ là số lớn nhất trong các số sau: số $1$, các số $|s|_T$ với $s \in S$, và các số $|t|_S$ với $t \in T$.
:::

::: proof
Cho $|g|_S = k$ và cho $x_1 \cdots x_k$ là một từ trong $S$ cho $g$. Mỗi chữ cái có $|x_i|_T \le C$, nên $|g|_T \le |x_1|_T + \dots + |x_k|_T \le Ck$. Vậy $|g|_T \le C |g|_S$, và bằng tính đối xứng $|g|_S \le C |g|_T$. Hãy áp dụng cả hai cho $g^{-1}h$.
:::

::: example ex:wmet-change-z (Trở lại với các số nguyên)
Cho $S = \{1\}$ và $T = \{2, 3\}$ trong $\mathbb{Z}$. Khi đó $|1|_T = 2$, $|2|_S = 2$ và $|3|_S = 3$, nên $C = 3$. Hai nửa của chứng minh cho các cận tốt hơn $|n|_T \le 2|n|_S$ và $|n|_S \le 3 |n|_T$ của @sec:wmet-opening.
:::

::: pitfall
Tỉ số của hai mêtric bị chặn, nhưng hiệu của chúng thì không: trong ví dụ trên, $|n|_S - |n|_T$ xấp xỉ $\frac23 n$. Ngoài ra, $S$ và $T$ phải hữu hạn. Với $T = G$, mỗi phần tử khác $1$ có độ dài $1$.
:::

Theo @eq:wmet-change-generators, các hình cầu thỏa $b_T(n) \le b_S(Cn)$ và $b_S(n) \le b_T(Cn)$.

::: check chk:wmet-length
1. Trong $\mathbb{Z}$ với $S = \{0, 1, -1\}$, số $b(3)$ bằng bao nhiêu?
2. Cho $G$ hữu hạn và $S = G$. Hãy mô tả mêtric từ.
3. Các chuyển vị $(1\ 2)$ và $(2\ 3)$ sinh ra $S_3$. Hãy tìm độ dài của $(1\ 3)$.
:::
