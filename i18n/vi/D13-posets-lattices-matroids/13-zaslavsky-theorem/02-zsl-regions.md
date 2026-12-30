---
title: "Miền"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/02-zsl-regions.md
source_hash: "565852ee"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, trường là $\mathbb{R}$. Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{R}^n$ với $n \ge 0$, với các phương trình cố định $a_H \cdot x = b_H$ của @def:har-arrangement. Đặt
$$ f_H(x) = a_H \cdot x - b_H \qquad (x \in \mathbb{R}^n) , $$
để có $H = \{ x : f_H(x) = 0 \}$. Gọi $\bigcup \mathcal{A}$ là hợp của các siêu phẳng thuộc $\mathcal{A}$, với $\bigcup \emptyset = \emptyset$. Mục này cắt phần bù $\mathbb{R}^n \setminus \bigcup \mathcal{A}$ thành các miền.

## Đoạn thẳng và vectơ dấu

*Đoạn thẳng* nối $x$ và $y$ trong $\mathbb{R}^n$ là tập $[x, y]$ gồm các điểm $(1 - \lambda) x + \lambda y$ với $0 \le \lambda \le 1$. Một tập $S \subseteq \mathbb{R}^n$ là *lồi* nếu $[x, y] \subseteq S$ với mọi $x, y \in S$. Vì $f_H$ là một hàm afin, ta có
$$ f_H\bigl((1 - \lambda) x + \lambda y\bigr) = (1 - \lambda) f_H(x) + \lambda f_H(y) . $$ {#eq:zsl-affine}

Với $x \in \mathbb{R}^n \setminus \bigcup \mathcal{A}$, *vectơ dấu* $\sigma(x)$ gán cho mỗi $H \in \mathcal{A}$ dấu $\sigma_H(x) \in \{+, -\}$ của số $f_H(x)$. Cho $x, y \in \mathbb{R}^n \setminus \bigcup \mathcal{A}$ và $H \in \mathcal{A}$. Nếu $f_H(x)$ và $f_H(y)$ cùng dấu, thì theo @eq:zsl-affine, mỗi điểm của $[x, y]$ cho một giá trị có dấu đó, nên $[x, y]$ không cắt $H$. Nếu hai dấu khác nhau, thì $\lambda = f_H(x) / (f_H(x) - f_H(y))$ nằm hẳn giữa $0$ và $1$, và @eq:zsl-affine cho giá trị $0$ tại điểm tương ứng của $[x, y]$. Vậy
$$ [x, y] \cap \textstyle\bigcup \mathcal{A} = \emptyset \iff \sigma(x) = \sigma(y) . $$ {#eq:zsl-same-sign}
Vế phải là một quan hệ tương đương trên $\mathbb{R}^n \setminus \bigcup \mathcal{A}$, nên vế trái cũng vậy.

::: definition def:zsl-region (Miền) {lean="none: Mathlib has `segment` and `SignType` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{R}^n$. Hai điểm $x, y \in \mathbb{R}^n \setminus \bigcup \mathcal{A}$ nằm trong cùng một miền nếu không có siêu phẳng nào của $\mathcal{A}$ cắt $[x, y]$. Một **miền của một sắp xếp** $\mathcal{A}$ là một lớp của quan hệ tương đương này. Số miền được ký hiệu là $R(\mathcal{A})$.
:::

Theo @eq:zsl-same-sign, các miền là các tập khác rỗng $\{ x \in \mathbb{R}^n \setminus \bigcup \mathcal{A} : \sigma(x) = \sigma \}$ với $\sigma \in \{+, -\}^{\mathcal{A}}$. Vậy mỗi miền $C$ có một vectơ dấu $\sigma(C)$, các miền khác nhau có các vectơ dấu khác nhau, và $R(\mathcal{A}) \le 2^{\lvert \mathcal{A} \rvert}$. Sắp xếp rỗng có một miền duy nhất là $\mathbb{R}^n$, kể cả khi $n = 0$, lúc đó $\mathbb{R}^0 = \{0\}$. Vậy $R(\emptyset) = 1$.

::: proposition prop:zsl-convex (Các miền là mở và lồi) {lean="none: Mathlib has `Convex` and `IsOpen` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $C$ là một miền của một sắp xếp $\mathcal{A}$ trong $\mathbb{R}^n$. Khi đó $C$ là tập lồi. Nó cũng là tập mở: với mỗi $x \in C$ có một $\varepsilon > 0$ sao cho mọi $z \in \mathbb{R}^n$ thỏa mãn $\lvert z_i - x_i \rvert < \varepsilon$ với mọi $i$ đều nằm trong $C$.
:::

::: proof
Cho $x, y \in C$. Khi đó $\sigma(x) = \sigma(y)$, và lập luận thứ nhất dẫn tới @eq:zsl-same-sign cho thấy mỗi điểm $z$ của $[x, y]$ nằm ngoài $\bigcup \mathcal{A}$ và có $\sigma(z) = \sigma(x)$. Vậy $[x, y] \subseteq C$.

Nếu $\mathcal{A} = \emptyset$, thì $C = \mathbb{R}^n$ và mọi $\varepsilon$ đều dùng được. Trong trường hợp còn lại, đặt $\delta = \min_H \lvert f_H(x) \rvert > 0$ và $s = \max_H \sum_i \lvert (a_H)_i \rvert > 0$, rồi đặt $\varepsilon = \delta / s$. Nếu $\lvert z_i - x_i \rvert < \varepsilon$ với mọi $i$, thì với mỗi $H$, ta có
$$ \lvert f_H(z) - f_H(x) \rvert = \lvert a_H \cdot (z - x) \rvert \le \sum_i \lvert (a_H)_i \rvert \, \lvert z_i - x_i \rvert < s \varepsilon = \delta . $$
Vậy $f_H(z)$ cùng dấu với $f_H(x)$, và $z \in C$.
:::

## Các miền bị chặn

Một tập $S \subseteq \mathbb{R}^n$ là *bị chặn* nếu có một số $N$ sao cho $\lvert x_i \rvert \le N$ với mọi $x \in S$ và mọi $i$. Trong trường hợp 4 của @sec:har-opening, không miền nào bị chặn, nhưng hai trong các dải bị chặn theo hướng cắt ngang các đường thẳng. Định nghĩa tiếp theo chỉ đo theo các hướng mà các siêu phẳng nhìn thấy.

::: definition def:zsl-bounded (Miền bị chặn tương đối) {lean="none: Mathlib has `Bornology.IsBounded` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{R}^n$. Một **miền bị chặn tương đối** của $\mathcal{A}$ là một miền $C$ sao cho mỗi hàm $f_H$ với $H \in \mathcal{A}$ đều bị chặn trên $C$. Nghĩa là có một số $N$ sao cho $\lvert f_H(x) \rvert \le N$ với mọi $x \in C$ và mọi $H \in \mathcal{A}$. Một miền là một **miền bị chặn của một sắp xếp** nếu nó là một tập bị chặn. Số miền bị chặn tương đối được ký hiệu là $B(\mathcal{A})$.
:::

Một phương trình khác của $H$ nhân $f_H$ với một số $c \neq 0$ (@lem:har-same-hyperplane), nên định nghĩa không phụ thuộc vào các phương trình được chọn. Miền $\mathbb{R}^n$ của sắp xếp rỗng là bị chặn tương đối, vì không có hàm nào cần chặn, nên $B(\emptyset) = 1$. Trong trường hợp 4, hai dải ở giữa là bị chặn tương đối và hai dải ngoài cùng thì không, nên $B(\mathcal{A}) = 2$.

::: proposition prop:zsl-essential (Bị chặn trong dạng cốt yếu) {lean="none: Mathlib has `Bornology.IsBounded` and `IsCompl` but no arrangements; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp hạng $r$ trong $\mathbb{R}^n$.

1. Mỗi miền bị chặn là bị chặn tương đối. Nếu $\mathcal{A}$ là cốt yếu, thì một miền là bị chặn tương đối khi và chỉ khi nó bị chặn.
2. Lấy $W$, $U$, $\varphi$ và $\mathcal{A}^{e}$ như trong @prop:har-essential. Khi đó $C \mapsto \varphi^{-1}(C \cap U)$ là một song ánh từ tập các miền của $\mathcal{A}$ lên tập các miền của $\mathcal{A}^{e}$, và $C$ là bị chặn tương đối khi và chỉ khi $\varphi^{-1}(C \cap U)$ bị chặn. Vậy $R(\mathcal{A}) = R(\mathcal{A}^{e})$, và $B(\mathcal{A})$ là số miền bị chặn của $\mathcal{A}^{e}$.
:::

::: proof
1. Nếu $\lvert x_i \rvert \le N$ với mọi $x \in C$ và mọi $i$, thì $\lvert f_H(x) \rvert \le N \sum_i \lvert (a_H)_i \rvert + \lvert b_H \rvert$ trên $C$. Bây giờ cho $\mathcal{A}$ là cốt yếu và $C$ là bị chặn tương đối, với cận $N$. Các vectơ $a_H$ sinh ra $\mathbb{R}^n$, nên mỗi vectơ đơn vị là một tổ hợp $e_i = \sum_H c_{iH} a_H$. Khi đó $x_i = \sum_H c_{iH} (f_H(x) + b_H)$, và $\lvert x_i \rvert \le \sum_H \lvert c_{iH} \rvert (N + \lvert b_H \rvert)$ với $x \in C$.
2. Mỗi $x \in \mathbb{R}^n$ có dạng $u + w$ với $u \in U$ và $w \in W$. Khi đó $f_H(x) = f_H(u)$, vì $a_H \cdot w = 0$. Với $y \in \mathbb{R}^r$, đặt $g_H(y) = f_H(\varphi(y))$. Đây là một hàm afin của $y$, và tập các điểm tại đó nó bằng không là $H^{e}$. Hàm này không là hằng, vì $H^{e}$ là một siêu phẳng theo @prop:har-essential, phần 1. Vậy $g_H(y) = 0$ là một phương trình của $H^{e}$, và vectơ dấu của $y$ đối với $\mathcal{A}^{e}$ là $\sigma(\varphi(y))$. Do đó một vectơ dấu xuất hiện đối với $\mathcal{A}^{e}$ khi và chỉ khi nó xuất hiện tại một điểm của $U$, và theo $f_H(u + w) = f_H(u)$, điều này xảy ra khi và chỉ khi nó xuất hiện đối với $\mathcal{A}$. Các miền tương ứng với nhau qua các vectơ dấu của chúng, và miền của $\mathcal{A}^{e}$ có vectơ dấu $\sigma(C)$ là $\varphi^{-1}(C \cap U)$. Cũng theo $f_H(u + w) = f_H(u)$, tập các giá trị của $f_H$ trên $C$ là tập các giá trị của $g_H$ trên $\varphi^{-1}(C \cap U)$. Vậy $C$ là bị chặn tương đối đối với $\mathcal{A}$ khi và chỉ khi $\varphi^{-1}(C \cap U)$ là bị chặn tương đối đối với $\mathcal{A}^{e}$. Theo phần 1 cho sắp xếp cốt yếu $\mathcal{A}^{e}$, điều này nghĩa là bị chặn.
:::

::: example ex:zsl-line (Các điểm trên một đường thẳng)
Cho $\mathcal{A}$ gồm $m \ge 1$ điểm $p_1 < \dots < p_m$ của $\mathbb{R}$. Các miền là $m + 1$ khoảng mở nằm giữa các điểm và nằm ngoài các điểm, và $m - 1$ khoảng $(p_k, p_{k+1})$ là bị chặn. Vậy $R(\mathcal{A}) = m + 1$ và $B(\mathcal{A}) = m - 1$. Các siêu phẳng tọa độ $x_i = 0$ trong $\mathbb{R}^n$ cho $2^n$ góc tọa độ mở, mỗi góc ứng với một vectơ dấu, và với $n \ge 1$ không góc nào bị chặn.
:::

::: check chk:zsl-regions

1. Tìm các vectơ dấu của các miền của ba đường thẳng $x = 0$, $y = 0$, $x + y = 1$ trong $\mathbb{R}^2$. Vectơ dấu nào không xuất hiện?
2. Cho $\mathcal{A}$ là hai đường thẳng $x = 0$ và $x = 1$ trong $\mathbb{R}^2$. Tìm dạng cốt yếu của nó và miền bị chặn tương đối của nó.
:::
