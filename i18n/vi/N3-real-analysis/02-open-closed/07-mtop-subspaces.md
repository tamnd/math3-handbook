---
title: Không gian con
source: content/N3-real-analysis/02-open-closed/07-mtop-subspaces.md
source_hash: "be50b856"
translator: agent
reviewed_by: ""
---

Một tập con $Y$ của một không gian mêtric $X$ là một không gian mêtric với mêtric cảm sinh (@def:ms-subspace-metric), nên nó có các tập mở riêng của nó. Các tập này khác với các tập mở của $X$. Khoảng $[0, 1)$ không mở trong $\mathbb{R}$, nhưng trong không gian $Y = [0, 1]$, hình cầu $B_Y(0, \tfrac12) = [0, \tfrac12)$ quanh $0$ nằm trong $[0, 1)$, và $[0, 1)$ là mở trong $Y$ (@fig:mtop-relative-open).

::: definition def:mtop-relatively-open (Tập mở tương đối)
Cho $Y \subseteq X$ với mêtric cảm sinh. Một tập $U \subseteq Y$ là **mở trong** $Y$, hay **mở tương đối** trong $Y$, khi nó là một tập mở của không gian mêtric $Y$. Một tập là đóng trong $Y$ khi phần bù của nó trong $Y$ là mở trong $Y$.
:::

::: lean def:mtop-relatively-open
:::

Một hình cầu của $Y$ là vết trên $Y$ của một hình cầu của $X$ có cùng tâm: $B_Y(y, r) = Y \cap B(y, r)$, vì cả hai tập đều chứa các điểm của $Y$ có khoảng cách tới $y$ nhỏ hơn $r$. Điều này cho các tập mở của $Y$ từ các tập mở của $X$.

::: proposition prop:mtop-relatively-open (Tập mở của một không gian con)
Cho $Y \subseteq X$. Một tập $U \subseteq Y$ là mở trong $Y$ khi và chỉ khi $U = Y \cap V$ với một tập $V$ nào đó mở trong $X$. Một tập $C \subseteq Y$ là đóng trong $Y$ khi và chỉ khi $C = Y \cap F$ với một tập $F$ nào đó đóng trong $X$.
:::

::: proof
Nếu $V$ là mở trong $X$ và $y \in Y \cap V$, một hình cầu $B(y, r)$ nào đó nằm trong $V$, nên $B_Y(y, r) = Y \cap B(y, r)$ nằm trong $Y \cap V$. Vậy $Y \cap V$ là mở trong $Y$. Ngược lại, cho $U$ là mở trong $Y$. Với mỗi $y \in U$ chọn $r_y > 0$ với $B_Y(y, r_y) \subseteq U$, và cho $V$ là hợp của các hình cầu $B(y, r_y)$ của $X$. Khi đó $V$ là mở trong $X$, và $Y \cap V$ là hợp của các tập $Y \cap B(y, r_y) = B_Y(y, r_y)$, tức là $U$.

Với các tập đóng, ta lấy phần bù: $Y \setminus (Y \cap V) = Y \cap (X \setminus V)$.
:::

::: lean prop:mtop-relatively-open
:::

::: figure fig:mtop-relative-open {fig=n3-mtop-relative-open width=0.8}
Khoảng $[0, 1)$ là mở trong $Y = [0, 1]$, vì nó là vết trên $Y$ của khoảng mở $(-1, 1)$ của $\mathbb{R}$. Hình cầu của $Y$ quanh $0$ bán kính $\tfrac12$ là $[0, \tfrac12)$, một nửa của hình cầu $(-\tfrac12, \tfrac12)$ của $\mathbb{R}$.
:::

::: example ex:mtop-subspace-examples (Tập mở và tập đóng của các không gian con)
1. Trong $Y = [0, 1]$, tập $[0, 1) = Y \cap (-1, 1)$ là mở. Tập $(\tfrac12, 1]$ là mở trong $Y$, và tập $[0, \tfrac12]$ là đóng trong $Y$.
2. Trong $Y = \mathbb{Q}$, tập $A = \{ q \in \mathbb{Q} : q^2 < 2 \}$ vừa mở vừa đóng. Nó là $\mathbb{Q} \cap (-\sqrt2, \sqrt2)$ và cũng là $\mathbb{Q} \cap [-\sqrt2, \sqrt2]$, vì $\pm\sqrt2$ không phải là số hữu tỉ. Vậy $\mathbb{Q}$ tách thành hai mảnh mở, $A$ và phần bù của nó, và Chương 6 nói rằng $\mathbb{Q}$ không liên thông.
3. Trong $Y = \mathbb{Z}$, mỗi tập $\{n\} = \mathbb{Z} \cap (n - \tfrac12, n + \tfrac12)$ là mở. Vậy mỗi tập con của $\mathbb{Z}$ là mở trong $\mathbb{Z}$, như trong một không gian rời rạc.
:::

Nếu $Y$ là mở trong $X$, thì một tập con của $Y$ là mở trong $Y$ khi và chỉ khi nó là mở trong $X$, vì khi đó $Y \cap V$ là giao của hai tập mở của $X$. Tương tự, nếu $Y$ là đóng trong $X$, các tập đóng trong $Y$ là các tập đóng trong $X$ nằm trong $Y$. Bao đóng của $A \subseteq Y$ trong $Y$ là $Y \cap \overline{A}$, trong đó $\overline{A}$ là bao đóng trong $X$. Vậy $\mathbb{Q}$ trù mật trong $\mathbb{R}$, và bao đóng của nó trong không gian con $\mathbb{Q}$ là chính $\mathbb{Q}$.

::: check chk:mtop-subspaces
1. $(0, 1]$ có mở trong $Y = [-1, 1]$ không? Nó có mở trong $Y = [0, 1]$ không? Nó có đóng trong $Y = (0, 2)$ không?
2. Chứng minh rằng mỗi tập có một điểm là mở trong không gian con $\{ 1/n : n \ge 1 \}$ của $\mathbb{R}$, và $\{0\}$ không mở trong $\{0\} \cup \{ 1/n : n \ge 1 \}$.
3. Trong không gian con $\{ x \in \mathbb{R}^2 : x_2 = 0 \}$ của mặt phẳng, hãy mô tả các tập mở.
:::

## Từ R^n đến không gian mêtric {#sec:mtop-link-n2 link=N2}

N2, Chương 2 xây dựng các tập mở của $\mathbb{R}^n$ từ các hình cầu. Một số kết quả của chương đó chỉ dùng bất đẳng thức tam giác, và chương này đã chứng minh chúng trong mỗi không gian mêtric. Các kết quả khác dùng các tọa độ hoặc tính đầy đủ của $\mathbb{R}$, và chúng sai trong một số không gian mêtric.

Các kết quả đúng trong mỗi không gian mêtric là như sau. Hình cầu mở là tập mở và hình cầu đóng là tập đóng (@prop:top-balls-open, ở đây là @prop:mtop-ball-open). Các quy tắc cho hợp và giao vẫn đúng (@prop:top-unions-intersections, ở đây là @thm:mtop-open-set-algebra). Phần trong là tập mở lớn nhất nằm trong một tập, và bao đóng là tập đóng nhỏ nhất bao quanh nó (@prop:top-interior-closure, ở đây là @thm:mtop-closure-limits). Một tập là đóng khi và chỉ khi nó chứa giới hạn của các dãy hội tụ của nó (@prop:top-closed-sequences, ở đây là @thm:mtop-closed-sequential).

Các kết quả cần đến $\mathbb{R}^n$ là như sau. Sự hội tụ theo từng tọa độ kéo theo sự hội tụ theo mêtric (@prop:coordinatewise-convergence), và $\ell^\infty$ cho thấy điều này sai khi có vô hạn tọa độ. Mỗi dãy bị chặn có một dãy con hội tụ (@thm:bolzano-weierstrass-rn), và dãy $e^{(n)}$ của $\ell^\infty$ cho thấy điều này sai. Mỗi dãy Cauchy đều hội tụ (@prop:top-cauchy-complete), và điều này sai trong $\mathbb{Q}$, như Chương 3 chỉ ra. Các tập đóng và bị chặn là các tập compact (@thm:heine-borel), và Chương 4 chỉ ra rằng điều này sai trong $\ell^\infty$ và trong $C[0, 1]$. Bao đóng của một hình cầu là hình cầu đóng, và @ex:mtop-discrete-closure cho thấy điều này sai trong một không gian rời rạc.
