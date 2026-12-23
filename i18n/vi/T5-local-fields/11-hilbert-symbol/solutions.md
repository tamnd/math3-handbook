---
title: "Lời giải"
source: content/T5-local-fields/11-hilbert-symbol/solutions.md
source_hash: "1926b38a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lqfm-opening
1. Chẳng hạn $(1, 3, 1)$, vì $1 + 9 = 10 \equiv 3 \pmod 7$. Cả $x$ và $y$ đều khả nghịch, nên ta có thể sửa số nào cũng được. Nếu ta cố định $y = 3$ và $z = 1$ thì $x^2 = -6 \equiv 1 \pmod 7$ có một nghiệm trong $\mathbb{Z}_7$.
2. Cho $(x, y, z)$ là một nghiệm nguyên thủy trong $\mathbb{Z}_3$. Khi đó $x^2 + y^2 \equiv 0 \pmod 3$, nên $x$ và $y$ chia hết cho $3$, và $3z^2$ chia hết cho $9$. Vậy $3 \mid z$, mâu thuẫn. Với $p = 2$, ta lấy $y = 2$ và $z = 1$. Khi đó $x^2 = -3 - 4 = -7$ có nghiệm.
3. Lập luận cho $p > 3$ trong bài dùng được nếu $2 \cdot 15$ không chia hết cho $p$. Vậy chỉ có $2$, $3$ và $5$ có thể là chỗ xấu. Số nguyên tố $3$ là chỗ xấu, với cùng chứng minh như cho $3z^2$. Số nguyên tố $5$ không phải là chỗ xấu, vì $-1$ là một bình phương trong $\mathbb{Q}_5$, và điều này cho một nghiệm với $z = 0$. Trên $\mathbb{R}$, có một nghiệm. Số các chỗ xấu là số chẵn, nên $2$ là chỗ xấu.
:::

::: answer chk:lqfm-forms
1. Dạng $\langle 1, 1, -1 \rangle$ chứa $\langle 1, -1 \rangle \cong H$ trên mỗi trường. Hạng của nó là $3$, nên chỉ số bằng $1$ trong cả hai trường hợp. Dạng $\langle 1, 2, 3 \rangle$ dương trên $\mathbb{R}$, nên chỉ số bằng $0$. Trên $\mathbb{Q}_5$, nó có nghiệm $(1, 1, \sqrt{-1})$, và chỉ số bằng $1$.
2. Dạng $Q \cong H^m \perp Q_0$ có hạng $2m + n_0 = n$, trong đó $n_0 \geq 0$ là hạng của $Q_0$. Vì $d(H) = -1$ nên ta được $d(Q) = (-1)^m d(Q_0)$.
3. Hai dạng đầu tiên tương đương, vì $\langle 2, 3 \rangle$ biểu diễn $2 + 3 = 5$ và có biệt thức $6 = 5 \cdot 30$ modulo bình phương. Dạng $\langle 2, 3 \rangle$ không biểu diễn $1$: một nghiệm nguyên thủy của $2x^2 + 3y^2 = z^2$ trong $\mathbb{Z}_3$ thỏa mãn $2x^2 \equiv z^2 \pmod 3$. Vậy $x$ và $z$ chia hết cho $3$, và khi đó $y$ cũng vậy. Do đó dạng này không tương đương với $\langle 1, 6 \rangle$.
:::

::: answer chk:lqfm-unimodular
1. Ta hỏi $-2$ có phải là một bình phương hay không. Nó bằng $1$ modulo $3$: có. Nó bằng $3$ modulo $5$: không. Nó bằng $5$ modulo $7$: không. Nó bằng $9$ modulo $11$: có.
2. Dạng $\langle 1, 1, 5 \rangle$ đẳng hướng, vì $-1$ là một bình phương modulo $5$. Với $\langle 1, 2, 5 \rangle$, hai phần là $\langle 1, 2 \rangle$ và $\langle 1 \rangle$, và $-2 \equiv 3$ không phải là một bình phương. Vậy dạng này không đẳng hướng. Với $\langle 1, 2, 5, 5 \rangle$, phần thứ hai $\langle 1, 1 \rangle$ đẳng hướng, nên dạng này đẳng hướng.
3. Dạng này biểu diễn $c$ khi và chỉ khi $\langle 1, 1, -c \rangle$ đẳng hướng. Số $-1$ không phải là một bình phương modulo $7$, nên $\langle 1, 1 \rangle$ không đẳng hướng trên $\mathbb{F}_7$. Nếu $v_7(c)$ chẵn thì, sai khác các bình phương, ta có một dạng khả nghịch hạng $3$, và nó đẳng hướng. Nếu $v_7(c)$ lẻ thì hai phần có hạng $2$ và $1$ và không đẳng hướng. Vậy câu trả lời là: mọi $c$ có định giá chẵn.
:::

::: answer chk:lqfm-symbol
1. Nếu $a + b = c^2$ với $c \neq 0$ thì $(1, 1, c)$ là một nghiệm. Các tổng là $2 + 7 = 9$, $-3 + 7 = 4$ và $5 - 1 = 4$. Vậy cả ba ký hiệu đều bằng $1$.
2. Nhóm $N_3 = \{1, 5, 6, 14\}$ không chứa $3$ và $7$. Vậy $(3, 3) = -1$ và $(3, 7) = -1$. Theo @eq:lqfm-rules, ta có $(6, 6) = (6, -1) = (6, 7) = (2, 7)(3, 7)$. Vì $7 \in N_2$ nên tích này bằng $1 \cdot (-1) = -1$.
3. Với $a = 1$, mọi lớp $b$ đều tốt, và với mỗi lớp khác, một nửa trong số đó là tốt. Với $N = 4$, ta được $4 + 3 \cdot 2 = 10$ trong số $16$ cặp. Đối với $\mathbb{Q}_2$, ta được $8 + 7 \cdot 4 = 36$ trong số $64$ cặp.
:::

::: answer chk:lqfm-formulas
1. Trên $\mathbb{Q}_2$: ta có $(2, 5) = (-1)^{o(5)} = -1$. Đối với $(6, 10)$ với $u = 3$ và $w = 5$, số mũ là $0 + o(5) + o(3) = 2$, nên ký hiệu bằng $1$. Ngoài ra $(-1, 15) = -1$, vì cả hai phần tử khả nghịch đều bằng $3$ modulo $4$. Trên $\mathbb{Q}_3$: ta có $(2, 5) = 1$, $(6, 10) = \left(\frac{10}3\right) = 1$ và $(-1, 15) = \left(\frac{-1}3\right) = -1$. Trên $\mathbb{Q}_5$: ta có $(2, 5) = \left(\frac25\right) = -1$, $(6, 10) = \left(\frac65\right) = 1$ và $(-1, 15) = \left(\frac{-1}5\right) = 1$.
2. Ký hiệu $(p, p)_p = (p, -1)_p = \left(\frac{-1}p\right)$ bằng $1$ khi và chỉ khi $p \equiv 1 \pmod 4$. Ngoài ra $(p, p)_2 = (-1)^{e(p)}$, và đây là cùng một dấu.
3. Theo @eq:lqfm-ternary với $c = -5$, các dấu là $(5, 10)_v$. Tại $\infty$, dấu là $1$. Tại $2$, dấu là $(-1)^{o(5)} = -1$, với $5 = 5$ và $10 = 2 \cdot 5$. Tại $5$, dấu là $\left(\frac{-1}5\right)\left(\frac25\right) = -1$. Vậy các chỗ xấu là $2$ và $5$.
:::

::: answer chk:lqfm-hasse
1. Biệt thức là $105$. Trên $\mathbb{Q}_2$, ta có $105 \equiv 1 \pmod 8$, nên $d = 1$. Ta có $(3, 7) = -1$, còn các ký hiệu khác bằng $1$, nên $\varepsilon = -1$. Trên $\mathbb{Q}_3$, ta có $105 = 3 \cdot 35$ với $35 \equiv -1$, nên $d = -3$. Ở đây $(3, 5) = -1$, $(3, 7) = 1$, và $\varepsilon = -1$. Trên $\mathbb{Q}_5$, ta có $105 = 5 \cdot 21$, nên $d = 5$. Ở đây $(3, 5) = -1$ và $(5, 7) = -1$, nên $\varepsilon = 1$.
2. Dạng $H^m = \langle 1, \dots, 1, -1, \dots, -1 \rangle$ có $\varepsilon = (-1, -1)^{m(m - 1)/2}$. Trên $\mathbb{Q}_2$, các giá trị là $1, -1, -1, 1$.
3. Với $n$ lẻ, ta có $d(cQ) = c^nd(Q) = c\,d(Q)$ modulo bình phương. Giá trị này bằng $1$ với đúng một lớp, đó là $c = d(Q)$.
:::

::: answer chk:lqfm-classification
1. Với $\langle 1, 1, 7 \rangle$, ta có $d = -1$ và $\varepsilon = 1 = (-1, 1)$: có. Với $\langle 3, 3, 3 \rangle$, ta có $d = 3$, $\varepsilon = (3, 3)^3 = -1$ và $(-1, -3) = (7, 5) = 1$: không. Với $\langle 1, 1, 1, 5 \rangle$, ta có $d = 5 \neq 1$: có. Với $\langle 1, 1, 2, 2 \rangle$, ta có $d = 1$ và $\varepsilon = (2, 2) = 1 \neq (-1, -1)$: không.
2. Cả hai dạng đều có $d = 6$. Các bất biến là $\varepsilon = (2, 3)$ và $\varepsilon = 1$. Vì $(2, 3)_2 = (2, 3)_3 = -1$ và $(2, 3)_5 = 1$ nên hai dạng chỉ tương đương trên $\mathbb{Q}_5$.
3. Ở đây $d = 1$ và $\varepsilon = (3, 3) = -1$, nhưng $(-1, -1) = 1$. Vậy dạng này không đẳng hướng, và lớp còn thiếu là $-d = -1$.
:::

::: answer chk:lqfm-quaternion
1. Đó là $v = 2$ và $v = 3$, theo @ex:lqfm-three-minus-one.
2. Ta có $N(2 + i + 3j) = 4 - 5 - 18 = -19$, nên mức là $0$. Ta có $N(3 + i + 2j) = 9 - 5 - 8 = -4$, nên mức là $2$.
3. Chuẩn này là một dạng hạng $4$. Theo @cor:lqfm-values, nó biểu diễn mỗi $c \in K^\times$.
:::

::: answer chk:lqfm-computing
1. Tại $p = 3$, ta có $\alpha = 4$ và $\beta = 2$. Cả hai đều chẵn, nên không cần ký hiệu Legendre nào, và giá trị là $1$. Tại $p = 5$, ta có $\alpha = 0$ và $\beta = 1$. Cần một ký hiệu, đó là $\left(\frac{1134}5\right) = \left(\frac45\right) = 1$. Tại $p = 7$, ta có $\alpha = 1$ và $\beta = 0$. Cần một ký hiệu, đó là $\left(\frac{45}7\right) = \left(\frac37\right) = -1$.
2. Với $y = 0$ và $z = 1$, ta cần $x^2 = -3 \equiv 4 \pmod 7$. Ta bắt đầu với $x = 2$ và đặt $x = 2 + 7t$. Modulo $49$, ta được $4 + 28t \equiv -3$, nên $4t \equiv -1 \pmod 7$ và $t = 5$. Nghiệm là $(37, 0, 1)$ modulo $49$. Quả vậy, $37^2 + 3 = 1372 = 28 \cdot 49$.
3. Vectơ $(1, 1)$ cho $2 + 6 = 8 \equiv 0 \pmod 8$, và cả hai tọa độ đều khả nghịch. Nhưng $\langle 2, 6 \rangle$ không đẳng hướng, vì $-12$ là $-3$ sai khác các bình phương, và $-3 \equiv 5 \pmod 8$ không phải là một bình phương trong $\mathbb{Q}_2$.
:::

## Bài tập

::: solution exr:lqfm-six-fifteen
Chỉ có $2$, $3$, $5$ và $\infty$ có thể cho $-1$. Cả hai số đều dương, nên $(6, 15)_\infty = 1$. Tại $2$, ta có $6 = 2 \cdot 3$, và $15$ khả nghịch. Số mũ là $e(3)e(15) + o(15) = 1 + 0$, nên dấu là $-1$. Tại $3$, ta có $6 = 3 \cdot 2$ và $15 = 3 \cdot 5$. Dấu là $(-1)^1\left(\frac23\right)\left(\frac53\right) = -(-1)(-1) = -1$. Tại $5$, dấu là $\left(\frac65\right) = 1$. Vậy có hai dấu bằng $-1$, tại $2$ và tại $3$.
:::

::: solution exr:lqfm-two-three-five
Phương trình thứ nhất có nghiệm hữu tỉ $(1, 1, 1)$. Vậy nó có nghiệm trên mỗi trường.

Với $2x^2 + 3y^2 = z^2$, dấu là $(2, 3)_v$. Tại $2$, dấu là $(-1)^{o(3)} = -1$. Tại $3$, dấu là $\left(\frac23\right) = -1$. Tại $5$, cả hai số đều khả nghịch, và dấu là $1$. Vậy phương trình này có nghiệm trên $\mathbb{Q}_5$, và không có nghiệm trên $\mathbb{Q}_2$ và $\mathbb{Q}_3$.
:::

::: solution exr:lqfm-invariants-three
Ta có $d = 6$, và $\varepsilon = (1, 2)(1, 3)(2, 3) = \left(\frac23\right) = -1$. Điều kiện để có nghiệm là $\varepsilon = (-1, -6)$. Ký hiệu này là $\left(\frac{-1}3\right) = -1$. Vậy dạng này đẳng hướng. Ta có thể thấy điều đó một cách trực tiếp: $-2 \equiv 1 \pmod 3$ là một bình phương, và $(\sqrt{-2}, 1, 0)$ là một nghiệm.
:::

::: solution exr:lqfm-steinberg
Với $z^2 = ax^2 - ay^2$, ta lấy $(x, y, z) = (1, 1, 0)$. Với $z^2 = ax^2 + (1 - a)y^2$, ta lấy $(1, 1, 1)$.

Đặt $s = a + b \neq 0$. Khi đó $\frac as + \frac bs = 1$, nên $1 = \left( \frac as, \frac bs \right)$. Modulo bình phương, $\frac1s$ là $s$. Vậy $1 = (as, bs) = (a, b)(s, ab)(s, s) = (a, b)(s, -ab)$, vì $(s, s) = (s, -1)$. Đây chính là khẳng định.
:::

::: solution exr:lqfm-forms-five
Theo @prop:lqfm-finite, có hai lớp, với $d = 1$ và $d = 2$. Đó là $\langle 1, 1 \rangle$ và $\langle 1, 2 \rangle$.

Vì $-1 = 2^2$ nên dạng thứ nhất tương đương với $H = xy$. Phương trình $xy = 0$ có $9$ nghiệm, và $xy = c$ có $4$ nghiệm với mỗi $c \neq 0$. Kiểm tra lại: $9 + 4 \cdot 4 = 25$.

Đối với dạng thứ hai, $-2 = 3$ không phải là một bình phương, nên dạng này chỉ bằng $0$ tại $(0, 0)$. Dạng này là $x^2 - 3y^2$, tức là chuẩn từ trường có $25$ phần tử. Chuẩn là một đồng cấu từ nhóm $24$ phần tử khác không lên toàn bộ $\mathbb{F}_5^\times$ theo @prop:lqfm-finite. Vậy mỗi $c \neq 0$ có $6$ nghiệm. Kiểm tra lại: $1 + 4 \cdot 6 = 25$.
:::

::: solution exr:lqfm-two-squares
Số $a$ được $\langle 1, 1 \rangle$ biểu diễn khi và chỉ khi $\langle a, a \rangle$ biểu diễn $1$, tức là $(a, a) = (a, -1) = 1$.

- Với $p \equiv 1 \pmod 4$: số $-1$ là một bình phương, nên mọi $a \in \mathbb{Q}_p^\times$ đều là tổng của hai bình phương.
- Với $p \equiv 3 \pmod 4$: ta có $(a, -1) = (-1)^{v_p(a)}$. Vậy $a$ là tổng của hai bình phương khi và chỉ khi $v_p(a)$ chẵn.
- Với $p = 2$: khi $a = 2^mu$, ta có $(a, -1) = (-1)^{e(u) + m\,o(-1)} = (-1)^{e(u)}$. Vậy điều kiện là $u \equiv 1 \pmod 4$.
:::

::: solution exr:lqfm-real
1. Trên $\mathbb{C}$, mỗi $b$ đều là một bình phương, nên luôn có $(a, b) = 1$. Định lý đúng, vì mỗi $a$ đều là một bình phương. Trên $\mathbb{R}$, phương trình $z^2 = ax^2 + by^2$ có nghiệm nếu $a > 0$ hoặc $b > 0$: ta lấy $(1, 0, \sqrt a)$ hoặc $(0, 1, \sqrt b)$. Nếu cả hai số đều âm thì không có nghiệm. Vậy $(a, b) = -1$ khi và chỉ khi $a, b < 0$. Ký hiệu này nhân tính theo từng biến. Với $a < 0$, nhóm $N_a$ gồm các số dương có chỉ số $2$. Vậy định lý cũng đúng với $\mathbb{R}$.
2. Chỉ các cặp gồm hai hệ số âm được tính, nên $\varepsilon = (-1)^{s(s - 1)/2}$. Ngoài ra $d = (-1)^s$. Với $s \equiv 0, 1, 2, 3 \pmod 4$, cặp $(d, \varepsilon)$ lần lượt là $(1, 1)$, $(-1, 1)$, $(1, -1)$, $(-1, -1)$. Vậy nó quyết định $s$ modulo $4$. Vì $0 \leq s \leq n$ nên ba bất biến quyết định lớp khi và chỉ khi $n \leq 3$. Với $n = 4$, các giá trị $s = 0$ và $s = 4$ có cùng các bất biến.
:::

::: solution exr:lqfm-infinitely-many
Với $n = 2$, ta có $Q \cong H$ theo @prop:lqfm-isotropic. Các nghiệm của $xy$ là các bội của $(1, 0)$ và của $(0, 1)$.

Với $n \geq 3$, ta có $Q \cong H \perp Q'$, trong đó $Q'$ có hạng $n - 2 \geq 1$ và không suy biến. Vậy có một $w$ với $c = Q'(w) \neq 0$. Với $t \in K^\times$, vectơ $\left( t, -\frac ct, w \right)$ là một nghiệm. Hai vectơ như vậy với hai giá trị $t$ khác nhau không phải là bội của nhau, vì chúng có cùng phần cuối $w \neq 0$. Vì $K$ vô hạn nên có vô hạn nghiệm.
:::

::: solution exr:lqfm-ones-threes
Cả hai dạng đều có hạng $2$ và $d = 1$. Các bất biến Hasse là $1$ và $(3, 3) = (3, -1)$. Theo @ex:lqfm-three-minus-one, bất biến thứ hai bằng $-1$ với $p = 2$ và $p = 3$, và bằng $1$ với mọi $p$ khác. Vậy hai dạng tương đương khi và chỉ khi $p \neq 2, 3$.
:::

::: solution exr:lqfm-quaternary-three
Ta lấy $Q = \langle 1, 1, 3, 3 \rangle$. Giả sử $x^2 + y^2 + 3(z^2 + w^2) = 0$ với một vectơ nguyên thủy trong $\mathbb{Z}_3^4$. Khi đó $x^2 + y^2 \equiv 0 \pmod 3$. Vì $-1$ không phải là một bình phương modulo $3$ nên cả $x$ và $y$ đều chia hết cho $3$. Vậy $z^2 + w^2 \equiv 0 \pmod 3$, và $z$ và $w$ cũng chia hết cho $3$, mâu thuẫn.

Ở đây $d = 9 = 1$. Ký hiệu duy nhất khác $1$ là $(3, 3) = -1$, nên $\varepsilon = -1$. Nhưng $(-1, -1) = 1$ trên $\mathbb{Q}_3$. Vậy $\varepsilon \neq (-1, -1)$, đúng như định lý đòi hỏi.
:::

::: solution exr:lqfm-cancellation-integers
1. Cho $Q = x^2 + y^2 - z^2$ với dạng song tuyến tính $B$. Ta lấy $e = (1, 0, 1)$, $f = (0, 1, -1)$ và $g = (1, -1, 1)$. Khi đó $Q(e) = Q(f) = 0$ và $Q(g) = 1$. Ngoài ra $B(e, f) = 1$ và $B(e, g) = B(f, g) = 0$. Vậy $Q(xe + yf + zg) = 2xy + z^2$. Ma trận có các hàng $e, f, g$ có định thức $-1$.
2. Mọi giá trị của $2xy$ tại các số nguyên đều chẵn, nhưng $x^2 - y^2$ có giá trị $1$ tại $(1, 0)$. Các dạng tương đương trên $\mathbb{Z}$ có cùng các giá trị.
3. Bằng cách đổi chỗ các biến, ta có $x^2 + y^2 - z^2 \cong (x^2 - y^2) \perp z^2$. Vậy $2xy \perp \langle 1 \rangle$ và $(x^2 - y^2) \perp \langle 1 \rangle$ tương đương, nhưng ta không thể giản ước $\langle 1 \rangle$.
:::

::: solution exr:lqfm-gaussian
1. Không gian này có số chiều $2 + 2 = 4$, nên chỉ cần chứng tỏ rằng bốn lớp độc lập tuyến tính. Giả sử $s = 5^ai^b\eta^c\pi^d$ là một bình phương, với các số mũ bằng $0$ hoặc $1$. Định giá của một bình phương là số chẵn, nên $d = 0$. Chuẩn của một bình phương là một bình phương trong $\mathbb{Q}_2$. Các chuẩn của $5$, $i$ và $\eta$ là $25$, $1$ và $9 + 4 = 13$. Vì $13 \equiv 5 \pmod 8$ không phải là một bình phương nên $c = 0$. Bây giờ xét $(x + yi)^2 = x^2 - y^2 + 2xyi$ với $x, y \in \mathbb{Q}_2$. Nếu số này bằng $5$ thì $xy = 0$, và $5$ hoặc $-5$ là một bình phương trong $\mathbb{Q}_2$, điều này sai. Nếu số này bằng $i$ hoặc $5i$ thì $x = \pm y$ và $2x^2 = \pm1$ hoặc $2x^2 = \pm5$. Vế trái có định giá lẻ, còn vế phải khả nghịch. Vậy $a = b = 0$.
2. Trường thặng dư của $K$ là $\mathbb{F}_2$, vì $K/\mathbb{Q}_2$ phân nhánh. Trường $\mathbb{Q}_2(\sqrt5)$ chứa một nghiệm $\zeta$ của $x^2 + x + 1$, và đa thức này không có nghiệm trong $\mathbb{F}_2$. Vậy $K(\sqrt5) = K(\zeta)$ là mở rộng bậc hai không phân nhánh của $K$. Theo @prop:lunr-norm-units, các chuẩn từ mở rộng này là các phần tử có định giá chẵn, và $(5, b) = (-1)^{v_K(b)}$. Tiếp theo, $(a, a) = (a, -1) = 1$, vì $-1 = i^2$ là một bình phương.
3. Ta dùng việc $(a, b) = 1$ nếu $ax^2 + by^2 = 1$ với $x, y$ nào đó. Từ $\pi = 1 - i^3$, ta được $i \cdot i^2 + \pi \cdot 1^2 = 1$, nên $(i, \pi) = 1$. Từ $\pi^2 = 2i$, ta được $i\pi^3 = -2\pi = -2 - 2i$, nên quả thật $\eta = 1 - i\pi^3$. Khi đó $i\pi \cdot \pi^2 + \eta \cdot 1^2 = 1$ và $(i\pi, \eta) = 1$. Do đó $(i, \eta) = (\pi, \eta)$. Mặt khác, $i$ không phải là một bình phương, nên có một lớp $b$ với $(i, b) = -1$. Nhưng $(i, 5) = (i, i) = (i, \pi) = 1$. Vậy $(i, \eta) = -1$, và $(\pi, \eta) = -1$.

| Ký hiệu | với $5$ | với $i$ | với $\eta$ | với $\pi$ |
| --- | --- | --- | --- | --- |
| hàng của $5$ | $1$ | $1$ | $1$ | $-1$ |
| hàng của $i$ | $1$ | $1$ | $-1$ | $1$ |
| hàng của $\eta$ | $1$ | $-1$ | $1$ | $-1$ |
| hàng của $\pi$ | $-1$ | $1$ | $-1$ | $1$ |
:::

::: solution exr:lqfm-nine-variables
Ta nhân $Q_1$ và $Q_2$ với một lũy thừa của $t$ để mọi hệ số thuộc $\mathcal{O} = \mathbb{F}_q[[t]]$. Theo phần 2 của @prop:lhen-compactness, chỉ cần tìm, với mỗi $r \geq 1$, một nghiệm chung nguyên thủy modulo $t^r$.

Ta cố định $r$. Modulo $t^r$, ta có thể lấy các hệ số là các đa thức có bậc không quá $r - 1$. Ta tìm một nghiệm với $x_i = \sum_{j < m}x_{ij}t^j$ và $x_{ij} \in \mathbb{F}_q$. Ở đây có $9m$ ẩn. Giá trị $Q_1(x)$ là một đa thức theo $t$ có bậc không quá $2(m - 1) + r - 1$. Đa thức này có $2m + r - 2$ hệ số, và mỗi hệ số là một dạng toàn phương theo các $x_{ij}$, hoặc bằng không. Điều tương tự đúng với $Q_2$. Tổng của mọi bậc không quá $2 \cdot 2 \cdot (2m + r - 2) = 8m + 4r - 8$. Số này nhỏ hơn $9m$ nếu $m > 4r - 8$. Với một $m \geq 1$ như vậy, định lý cho một nghiệm chung $x \neq 0$ mà các tọa độ là các đa thức.

Ta chia $x$ cho lũy thừa lớn nhất của $t$ chia hết mọi tọa độ. Kết quả là một nghiệm chung nguyên thủy của $Q_1$ và $Q_2$ modulo $t^r$.
:::

::: solution exr:lqfm-class-count
Theo @cor:lcdv-square-classes, có $N = 2^{d + 2}$ lớp bình phương. @prop:lqfm-existence cho $2^{d + 2}$ lớp hạng $1$, $2^{d + 3} - 1$ lớp hạng $2$, và $2^{d + 3}$ lớp với mỗi hạng $n \geq 3$.

Theo @cor:lqfm-anisotropic, số các lớp không đẳng hướng là $N + 2(N - 1) + N + 1 = 4N - 1 = 2^{d + 4} - 1$. Đối với $\mathbb{Q}_2$, số này là $8 + 14 + 8 + 1 = 31$.
:::

::: solution exr:lqfm-other-convention
Các nhân tử mới là $(a_i, a_i) = (a_i, -1)$, và tích của chúng là $(-1, a_1 \cdots a_n) = (-1, d)$.

*Các tổng.* Ta có $(-1, d(Q \perp Q')) = (-1, d(Q))(-1, d(Q'))$. Vậy $\tilde\varepsilon(Q \perp Q') = \tilde\varepsilon(Q)\,\tilde\varepsilon(Q')\,(d(Q), d(Q'))$, cùng quy tắc như trước.

*Các nghiệm.* Với $n = 2$, điều kiện vẫn là $d = -1$ như trước, và khi đó $\tilde\varepsilon = (-1, -1)$. Với $n = 3$, điều kiện $\varepsilon = (-1, -d)$ trở thành $\tilde\varepsilon = (-1, -d)(-1, d) = (-1, -1)$. Với $n = 4$, điều kiện là $d \neq 1$ hoặc $\tilde\varepsilon = (-1, -1)$, vì $\tilde\varepsilon = \varepsilon$ khi $d = 1$.
:::

::: solution exr:lqfm-even-clifford
Cho $Q \cong \langle a, b, c \rangle$ với cơ sở trực giao $e_1, e_2, e_3$. Tích $abc$ là một bình phương, nên sau khi nhân $e_3$ với một số, ta có thể lấy $abc = 1$. Trong đại số Clifford, ta có $e_1^2 = a$, $e_2^2 = b$, $e_3^2 = c$, và các $e_i$ khác nhau phản giao hoán. Phần chẵn có cơ sở $1, e_1e_2, e_2e_3, e_1e_3$.

Đặt $u = e_1e_2$ và $w = e_2e_3$. Khi đó $u^2 = -ab$ và $w^2 = -bc$. Ngoài ra $uw = e_1e_2^2e_3 = b\,e_1e_3$, và $wu = e_2e_3e_1e_2 = e_3e_1e_2^2 = -b\,e_1e_3$. Vậy $wu = -uw$. Theo @lem:csa-quaternion-maps, có một đồng cấu $\mathsf A_{-ab, -bc} \to \operatorname{Cl}^0(Q)$. Đại số ở vế trái là đại số đơn, và cả hai vế đều có số chiều $4$. Vậy $\operatorname{Cl}^0(Q) \cong \mathsf A_{-ab, -bc}$.

Theo @eq:lqfm-quaternion-norm, chuẩn của nó trên các quaternion thuần ảo là $\langle ab, bc, ab^2c \rangle \cong \langle ab, bc, ac \rangle$. Vì $abc = 1$ nên, sai khác các bình phương, đây là $\langle c, a, b \rangle \cong Q$, và toàn bộ chuẩn là $\langle 1 \rangle \perp Q$.

Theo @lem:lqfm-quaternion-norm, $\operatorname{Cl}^0(Q) \cong \operatorname{Cl}^0(Q')$ khi và chỉ khi $\langle 1 \rangle \perp Q \cong \langle 1 \rangle \perp Q'$. Theo @thm:lqfm-cancellation, điều này tương đương với $Q \cong Q'$.
:::

::: solution exr:lqfm-compute-random
Hàm `Invariants` trong `examples/T5/hilbert` cho lớp của dạng. Với các số ngẫu nhiên của `TestRandomForms` trong tệp kiểm thử, ta được bảng sau:

| Giá trị của $d$ | $1$ | $3$ | $5$ | $7$ | $2$ | $6$ | $10$ | $14$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| các dạng với $\varepsilon = 1$ | $47$ | $84$ | $31$ | $80$ | $55$ | $63$ | $49$ | $61$ |
| các dạng với $\varepsilon = -1$ | $79$ | $61$ | $92$ | $52$ | $54$ | $63$ | $70$ | $59$ |

Cả $16$ lớp đều xuất hiện, và $583$ trong số $1000$ dạng là đẳng hướng.

*Các tỉ lệ dự đoán.* Một số nguyên ngẫu nhiên có định giá $2$-adic chẵn với xác suất $\frac12 + \frac18 + \dots = \frac23$. Bốn lớp của các phần tử khả nghịch xuất hiện thường xuyên như nhau. Vậy mỗi lớp trong các lớp $1, 3, 5, 7$ có xác suất $\frac16$, và mỗi lớp trong các lớp $2, 6, 10, 14$ có xác suất $\frac1{12}$. Tổng trên $8^3$ bộ ba lớp cho tỉ lệ của mỗi lớp các dạng. Với $d$ trong $1, 3, 5, 7$, lớp đẳng hướng có tỉ lệ $\frac1{12}$ và lớp không đẳng hướng có tỉ lệ $\frac5{108}$. Với $d$ trong $2, 6, 10, 14$, các tỉ lệ là $\frac1{16}$ và $\frac{25}{432}$. Vậy tỉ lệ của các dạng đẳng hướng là $4 \cdot \frac1{12} + 4 \cdot \frac1{16} = \frac7{12}$, tức là khoảng $583$ trên $1000$.
:::

::: solution exr:lqfm-lean-three-squares
```lean
import Mathlib.NumberTheory.Padics.RingHoms

theorem one_add_ne (b c : ℤ_[2]) : 1 + b ^ 2 + c ^ 2 ≠ 0 := by
  intro h
  have h' := congrArg (PadicInt.toZModPow 2) h
  simp only [map_add, map_one, map_pow, map_zero] at h'
  revert h'
  generalize PadicInt.toZModPow 2 b = u
  generalize PadicInt.toZModPow 2 c = v
  revert u v
  decide

theorem all_zero (x y z : ℚ_[2]) (hy : ‖y‖ ≤ ‖x‖) (hz : ‖z‖ ≤ ‖x‖)
    (h : x ^ 2 + y ^ 2 + z ^ 2 = 0) : x = 0 ∧ y = 0 ∧ z = 0 := by
  by_cases hx : x = 0
  · subst hx
    simp only [norm_zero, norm_le_zero_iff] at hy hz
    exact ⟨rfl, hy, hz⟩
  · have h1 : ‖y / x‖ ≤ 1 := by
      rw [norm_div]; exact div_le_one_of_le₀ hy (norm_nonneg x)
    have h2 : ‖z / x‖ ≤ 1 := by
      rw [norm_div]; exact div_le_one_of_le₀ hz (norm_nonneg x)
    have e : 1 + (y / x) ^ 2 + (z / x) ^ 2 = 0 := by
      field_simp
      linear_combination h
    exact absurd (Subtype.ext e) (one_add_ne ⟨y / x, h1⟩ ⟨z / x, h2⟩)

example (x y z : ℚ_[2]) (h : x ^ 2 + y ^ 2 + z ^ 2 = 0) :
    x = 0 ∧ y = 0 ∧ z = 0 := by
  rcases le_total ‖y‖ ‖x‖ with a | a
  · rcases le_total ‖z‖ ‖x‖ with b | b
    · exact all_zero x y z a b h
    · obtain ⟨hz, hx, hy⟩ := all_zero z x y b (a.trans b) (by linear_combination h)
      exact ⟨hx, hy, hz⟩
  · rcases le_total ‖z‖ ‖y‖ with b | b
    · obtain ⟨hy, hx, hz⟩ := all_zero y x z a b (by linear_combination h)
      exact ⟨hx, hy, hz⟩
    · obtain ⟨hz, hx, hy⟩ := all_zero z x y (a.trans b) b (by linear_combination h)
      exact ⟨hx, hy, hz⟩
```
Bổ đề thứ nhất kiểm tra $16$ cặp lớp thặng dư modulo $4$. Bổ đề thứ hai chia cho tọa độ lớn nhất $x$. Phần còn lại là việc chọn tọa độ này.
:::
