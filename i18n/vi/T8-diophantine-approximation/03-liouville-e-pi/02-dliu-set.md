---
title: "Có bao nhiêu số Liouville"
source: content/T8-diophantine-approximation/03-liouville-e-pi/02-dliu-set.md
source_hash: "a8d6ae87"
translator: agent
reviewed_by: ""
---

Hằng số Liouville là một số. Trong mục này, $\mathcal{L}$ là tập mọi số Liouville. Tập này lớn hay nhỏ? Định lý Baire và độ đo Lebesgue cho hai câu trả lời trái ngược nhau.

Với $n \geq 1$, đặt
$$ U_n = \bigcup_{q \geq 2}\ \bigcup_{p \in \mathbb{Z}}\Bigl(\frac pq - \frac1{q^n}, \frac pq + \frac1{q^n}\Bigr) \setminus \Bigl\{\frac pq\Bigr\} . $$ {#eq:dliu-open-sets}
Theo định nghĩa, $\mathcal{L} = \bigcap_{n \geq 1}U_n$. Các tập này nhỏ dần khi $n$ tăng, $U_{n+1} \subseteq U_n$. @fig:dliu-covering cho thấy các khoảng co lại nhanh đến mức nào.

::: figure fig:dliu-covering {fig=t8-dliu-covering width=0.95}
Các khoảng bán kính $q^{-n}$ quanh các phân số $p/q$ trong $[0, 1]$ với $2 \leq q \leq 8$, cho $n = 3$ và $n = 4$. Tổng cộng, chúng phủ các độ dài $0.792$ và $0.338$.
:::

::: theorem thm:dliu-residual-null (Lớn theo Baire, nhỏ theo Lebesgue) {lean="none: Mathlib has both halves, as eventually_residual_liouville and volume_setOfPred_liouville"}
Tập $\mathcal{L}$ là tập phần dư trong $\mathbb{R}$, và nó có độ đo Lebesgue bằng không.
:::

Một [[residual-set]] chứa giao của đếm được các tập mở trù mật. Vì vậy, phần bù của $\mathcal{L}$ là tập gầy, nhưng hầu mọi số đều thuộc phần bù này.

::: proof
Mỗi $U_n$ là tập mở. Mỗi phân số viết được với một mẫu số $q \geq 2$, vì $p/1 = 2p/2$. Vậy mọi điểm gần một phân số cho trước, trừ chính phân số đó, đều thuộc $U_n$. Các phân số trù mật, do đó $U_n$ trù mật. Theo @prop:baire-residual-dense-open, tập $\bigcap U_n = \mathcal{L}$ là tập phần dư.

Để tính độ đo, cho $n \geq 4$ và $x \in \mathcal{L} \cap [0, 1]$. Có $q \geq 2$ và $p$ với $\lvert x - p/q\rvert < q^{-n} \leq 1/q$. Khi đó $-1 < p < q + 1$, nên $p$ là một trong $q + 1$ số $0, \dots, q$. Các khoảng này có độ dài $2q^{-n}$. Vậy chúng phủ $\mathcal{L} \cap [0, 1]$ với tổng độ dài
$$ \sum_{q=2}^{\infty}2(q+1)q^{-n} \leq 3\sum_{q=2}^{\infty}q^{1-n} \leq 3 \cdot 2^{2-n} . $$ {#eq:dliu-cover-sum}
Ta đã dùng $q + 1 \leq \frac32q$, và với $t \geq 3$, ta đã dùng cận
$$ \sum_{q=2}^{\infty}q^{-t} \leq 2^{-t} + \int_2^{\infty}\frac{dx}{x^t} = 2^{-t} + \frac{2^{1-t}}{t-1} \leq 2^{1-t} . $$ {#eq:dliu-tail}
Vế phải của @eq:dliu-cover-sum tiến đến $0$ khi $n \to \infty$. Vậy $\mathcal{L} \cap [0, 1]$ có độ đo không. Nếu $x \in \mathcal{L}$ và $k \in \mathbb{Z}$, thì $x + k \in \mathcal{L}$, với các phân số $p/q + k$. Vậy $\mathcal{L}$ là hợp của đếm được các bản tịnh tiến của $\mathcal{L} \cap [0, 1]$, và nó có độ đo không.
:::

Trong @fig:dliu-baire, độ dài co lại, nhưng mỗi $U_n$ đến gần mọi điểm. Chính các phủ đó còn cho nhiều hơn. Số chiều Hausdorff của N6 đo một tập có độ đo không theo một thang mịn hơn (@def:haus-dimension).

::: figure fig:dliu-baire {fig=t8-dliu-baire width=0.95}
Các phần của $U_3$, $U_4$ và $U_6$ trong $[0, 1]$ đến từ các mẫu số $q \leq 30$. Mỗi tập $U_n$ đầy đủ là mở và trù mật, nhưng các phần được vẽ có độ dài $0.821$, $0.344$ và $0.070$.
:::

::: theorem thm:dliu-dimension-zero (Số chiều không) {lean="none: Mathlib has dimH, but not this statement"}
Tập $\mathcal{L}$ có số chiều Hausdorff bằng không.
:::

::: proof
Cho $s > 0$. Với $n$ thỏa mãn $ns \geq 4$, ta dùng các khoảng của chứng minh trước. Chúng phủ $\mathcal{L} \cap [0, 1]$, và đường kính của chúng không quá $2 \cdot 2^{-n}$, và cận này tiến đến $0$. Theo @eq:dliu-tail với $t = ns - 1$,
$$ \sum_{q=2}^{\infty}(q+1)\bigl(2q^{-n}\bigr)^s \leq \tfrac32 \cdot 2^s\sum_{q=2}^{\infty}q^{1-ns} \leq \tfrac32 \cdot 2^s \cdot 2^{2-ns} \longrightarrow 0 \qquad (n \to \infty) . $$
Theo @def:haus-measure, $\mathcal{H}^s(\mathcal{L} \cap [0, 1]) = 0$. Điều này đúng với mỗi $s > 0$, nên số chiều của $\mathcal{L} \cap [0, 1]$ bằng $0$. Đếm được các bản tịnh tiến tạo thành $\mathcal{L}$ có cùng số chiều, và @prop:haus-countable-stability cho $\dim_H\mathcal{L} = 0$.
:::

Vậy khi đo bằng các phủ, $\mathcal{L}$ nhỏ như một tập đếm được. Nó không đếm được, vì nó là tập phần dư, còn một tập đếm được là tập gầy. @exr:dliu-tree cho một chứng minh trực tiếp.

## Tổng của hai số Liouville

Một tập lớn theo Baire gặp mỗi ảnh đối xứng gương của nó. Điều này có một hệ quả nghe như không thể xảy ra với một tập có số chiều bằng không.

::: theorem thm:dliu-erdos (Erdős) {lean="none: not in Mathlib"}
Mọi số thực đều là tổng của hai số Liouville.
:::

::: proof
Cho $x \in \mathbb{R}$. Ánh xạ $t \mapsto x - t$ là một phép đồng phôi của $\mathbb{R}$. Nó biến các tập mở trù mật thành các tập mở trù mật, nên nó biến $\mathcal{L}$ thành một tập phần dư $x - \mathcal{L}$. Giao của hai tập phần dư là tập phần dư, và theo @cor:baire-category, giao này khác rỗng. Lấy $u \in \mathcal{L} \cap (x - \mathcal{L})$. Khi đó $u$ và $v = x - u$ là các số Liouville, và $u + v = x$.
:::

Số $x$ có thể là số hữu tỉ. Chứng minh này không tìm ra cặp số nào. Với một số có khai triển thập phân đã biết, ta thường viết được một cặp như vậy.

::: example ex:dliu-third (Một phần ba dưới dạng một tổng)
Ta chia các chữ số của $\frac13 = 0.333\dots$ thành các khối. Chữ số ở vị trí $i$ được giao cho $u$ nếu $(2k-1)! \leq i < (2k)!$ với một $k \geq 1$ nào đó. Nó được giao cho $v$ nếu $(2k)! \leq i < (2k+1)!$ với một $k \geq 1$ nào đó. Mọi chữ số khác của $u$ và $v$ là $0$:
$$ u = 0.30000333333333333333333000\dots, \qquad v = 0.03333000000000000000000333\dots $$
Mỗi vị trí thuộc đúng một khối, nên $u + v = \frac13$.

Để thấy rằng $u$ là một số Liouville, ta cắt nó sau vị trí $N = (2k)! - 1$, và đặt $q = 10^N$. Chữ số $3$ tiếp theo ở vị trí $(2k+1)!$, nên
$$ 0 < u - \frac pq < 10^{1 - (2k+1)!} \leq q^{-2k}, \qquad\text{vì}\quad (2k+1)! - 1 \geq 2k\bigl((2k)! - 1\bigr) . $$
Ở đây $k$ lớn tùy ý. Với $v$, ta cắt sau vị trí $(2k+1)! - 1$. Chữ số $3$ tiếp theo ở vị trí $(2k+2)!$, và sai số nhỏ hơn $q^{-(2k+1)}$.
:::

::: pitfall pit:dliu-generic
“Hầu mọi số” và “mọi số trong một tập phần dư” là hai phát biểu khác nhau. Hầu mọi số không phải là số Liouville, nhưng có một tập phần dư chỉ gồm các số Liouville.
:::

::: check chk:dliu-set
1. Vì sao định nghĩa của $U_n$ bỏ tâm $p/q$ ra khỏi mỗi khoảng?
2. Chứng tỏ rằng $\mathcal{L}$ không chứa khoảng nào. Hãy cho hai lý do.
3. Có phải mọi số thực đều là tổng của ba số Liouville không? Có phải mọi số thực đều là hiệu của hai số Liouville không?
:::
