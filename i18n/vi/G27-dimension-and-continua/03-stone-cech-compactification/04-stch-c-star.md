---
title: "Bao đóng trong compact hóa Stone-Čech"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/04-stch-c-star.md
source_hash: "8ccc1983"
translator: agent
reviewed_by: ""
---

Với $\beta X = \beta_z X$, ta có thể tính các bao đóng trong $\beta X$. Sau đó ta chỉ ra rằng trong $\beta \mathbb{N}$ không có dãy hội tụ nào ngoài các dãy tầm thường.

Từ đây trở đi, ta đồng nhất $X$ với $\iota(X) \subseteq \beta X$ và viết $\overline{A}$ cho bao đóng của $A \subseteq X$ trong $\beta X$.

## Các bao đóng rời nhau

::: theorem thm:stch-c-star (Bao đóng trong $\beta X$) {lean="none: Mathlib has stoneCechExtend; these statements on closures are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $X$ là một không gian Tychonoff.

1. $X$ nhúng C* trong $\beta X$.
2. Với các tập không điểm $Z_1, Z_2$ của $X$, ta có $\overline{Z_1 \cap Z_2} = \overline{Z_1} \cap \overline{Z_2}$. Vậy $\overline{Z_1}$ và $\overline{Z_2}$ rời nhau khi và chỉ khi $Z_1$ và $Z_2$ rời nhau.
3. Hai tập $A, B \subseteq X$ có các bao đóng rời nhau trong $\beta X$ khi và chỉ khi chúng tách hoàn toàn trong $X$.
4. Nếu $X$ chuẩn tắc và $A, B$ đóng trong $X$ thì $\overline{A \cap B} = \overline{A} \cap \overline{B}$.
:::

::: proof
1. Đây là @prop:stch-c-star-criterion.

2. Trong $\beta_z X$, bao đóng của $Z$ là $\hat{Z}$, và $\hat{Z}_1 \cap \hat{Z}_2 = (Z_1 \cap Z_2)^{\wedge}$ (@thm:stch-z-construction, Bước 1).

3. Nếu $h$ tách $A$ và $B$ thì mở rộng $\bar{h}$ của nó bằng $0$ trên $\overline{A}$ và bằng $1$ trên $\overline{B}$. Ngược lại, nếu $\overline{A} \cap \overline{B} = \varnothing$ thì @thm:ury-urysohn, áp dụng cho không gian chuẩn tắc $\beta X$ (@thm:sax-compact-normal), cho một hàm tách $\overline{A}$ và $\overline{B}$, và ta thu hẹp hàm đó về $X$.

4. Mục 3.7 chứng minh điều này bằng @thm:stch-wallman.
:::

Vậy một điểm $p$ của $\beta X$ là họ các tập không điểm $Z$ với $p \in \overline{Z}$. @fig:stch-z-sets minh họa phần 2 với $X = (0, 1]$.

::: figure fig:stch-z-sets {fig=g27-stch-z-sets width=0.9}
Các tập không điểm $A = \{ t : \sin(1/t) = 1 \}$ (chấm đặc) và $B = \{ t : \sin(1/t) = -1 \}$ (chấm rỗng) của $(0, 1]$. Trong $[0, 1]$, cả hai bao đóng đều chứa $0$. Trong $\beta (0, 1]$, hai bao đóng rời nhau, và chúng giao phần dư theo hai tập đóng rời nhau, được vẽ ở bên trái: mở rộng của $\sin(1/t)$ bằng $1$ trên tập thứ nhất và bằng $-1$ trên tập thứ hai.
:::

::: corollary cor:stch-closure-beta (Bao đóng của một tập nhúng C*) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $A$ là một tập con nhúng C* của một không gian Tychonoff $X$. Khi đó $\overline{A}$, cùng với phép bao hàm của $A$ vào nó, là một compact hóa Stone-Čech của $A$. Điều này đúng với mỗi tập đóng $A$ của một không gian chuẩn tắc $X$.
:::

::: proof
Một hàm liên tục bị chặn trên $A$ mở rộng thành một hàm bị chặn trên $X$, rồi theo phần 1, mở rộng lên $\beta X$. Vậy $A$ nhúng C* trong không gian Hausdorff compact $\overline{A}$, và ta áp dụng được @prop:stch-c-star-criterion. Với một tập đóng của một không gian chuẩn tắc, hãy dùng @thm:ury-tietze.
:::

::: example ex:stch-two-ends (Hai đầu của $\mathbb{R}$)
Cho $\mathbb{R}^* = \beta \mathbb{R} \setminus \mathbb{R}$, $A = [1, \infty)$ và $B = (-\infty, -1]$. Theo phần 2, $\overline{A} \cap \overline{B} = \varnothing$, và $\beta \mathbb{R} = \overline{A} \cup [-1, 1] \cup \overline{B}$. Vì $\mathbb{R}$ mở trong $\beta \mathbb{R}$ (@prop:stch-order, phần 3) và $\overline{A} \cap \mathbb{R} = A$ nên tập $\mathbb{R}^*$ là hợp của hai tập compact rời nhau $\overline{A} \setminus A$ và $\overline{B} \setminus B$. Theo @cor:stch-closure-beta, $\overline{A} \setminus A$ là phần dư của một bản sao của $[0, \infty)$, và Mục 3.6 chỉ ra rằng phần dư này liên thông (@exr:stch-two-components).
:::

## Không gian cực không liên thông

::: definition def:stch-extremally-disconnected (Không gian cực không liên thông) {lean="none: Mathlib has the class ExtremallyDisconnected; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Một không gian là cực không liên thông (extremally disconnected) khi bao đóng của mỗi tập mở là tập mở.
:::

Trong một không gian như vậy, hai tập mở rời nhau $U, V$ có các bao đóng rời nhau: $\overline{U}$ mở và không giao $V$, nên nó không giao $\overline{V}$.

::: proposition prop:stch-beta-n-ed (Không gian $\beta \mathbb{N}$ là cực không liên thông) {lean="none: Mathlib has StoneCech.projective for discrete spaces, from which this follows by Gleason's theorem; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Với mỗi tập mở $U$ của $\beta \mathbb{N}$, bao đóng của $U$ là tập mở $\hat{A}$ với $A = U \cap \mathbb{N}$.
:::

::: proof
Trong mô hình của @thm:tych-beta-n, các tập $\hat{A}$ là một cơ sở của các tập mở, và $\beta \mathbb{N} \setminus \hat{A} = (\mathbb{N} \setminus A)^{\wedge}$. Vậy $\hat{A}$ đóng, và nó chứa $A$. Nếu $p \in \hat{A}$ và $p \in \hat{B}$ thì $A \cap B \in p$ khác rỗng, nên $\hat{B}$ giao $A$. Vậy $\overline{A} = \hat{A}$. Vì $\mathbb{N}$ trù mật và $U$ mở nên $\overline{U} = \overline{U \cap \mathbb{N}} = \hat{A}$.
:::

::: proposition prop:stch-no-sequences (Không có dãy hội tụ) {lean="none: Mathlib has the class ExtremallyDisconnected; this result is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Trong một không gian Hausdorff cực không liên thông, mỗi dãy hội tụ là hằng kể từ một chỉ số nào đó. Nói riêng, một dãy trong $\beta \mathbb{N}$ chỉ hội tụ khi nó là hằng kể từ một chỉ số nào đó.
:::

::: proof
Cho $x_n \to x$ sao cho $x_n \ne x$ với vô hạn chỉ số $n$. Theo @prop:tcpt-unique-limits, một giá trị $y \ne x$ chỉ xuất hiện hữu hạn lần. Vậy có một dãy con $(y_k)$ gồm các điểm đôi một khác nhau, tất cả đều khác $x$, với $y_k \to x$. Với mỗi $k$, chọn các tập mở rời nhau $G_k \ni y_k$ và $H_k \ni x$.

Đặt $k_1 = 1$. Khi đã chọn $k_1 < \dots < k_j$, tập $H_{k_1} \cap \dots \cap H_{k_j}$ chứa $y_k$ với mọi $k$ đủ lớn, và ta chọn một $k_{j+1} > k_j$ như vậy. Tập mở $U_j = G_{k_j} \cap H_{k_1} \cap \dots \cap H_{k_{j-1}}$ chứa $y_{k_j}$. Với $i < j$ ta có $U_j \subseteq H_{k_i}$ và $U_i \subseteq G_{k_i}$, nên $U_i \cap U_j = \varnothing$. Hợp $U$ của các tập $U_j$ với $j$ lẻ và hợp $V$ của các tập $U_j$ với $j$ chẵn là hai tập mở rời nhau. Các điểm $y_{k_j}$ hội tụ về $x$, và chúng nằm trong $U$ khi $j$ lẻ và trong $V$ khi $j$ chẵn, nên $x \in \overline{U} \cap \overline{V}$. Điều này sai trong một không gian cực không liên thông. Khẳng định thứ hai suy ra từ @prop:stch-beta-n-ed.
:::

::: example ex:stch-no-limit (Một dãy trong $\beta \mathbb{N}$ không có giới hạn)
Dãy $0, 1, 2, \dots$ không có giới hạn trong $\beta \mathbb{N}$. Một giới hạn $p$ không phải là một điểm cô lập $n$, nên $p \in \mathbb{N}^*$. Nếu tập $E$ các số chẵn thuộc $p$ thì $\hat{E}$ là một lân cận của $p$ mà các số hạng lẻ không bao giờ đi vào; trường hợp còn lại cũng như vậy. Theo @prop:stch-no-sequences, không có dãy con nào hội tụ, nên $\beta \mathbb{N}$ compact nhưng không compact theo dãy.
:::

Một không gian Hausdorff compact $P$ là xạ ảnh khi với mọi không gian Hausdorff compact $X$ và $Y$, với mỗi ánh xạ liên tục $g$ từ $X$ lên $Y$ và với mỗi ánh xạ liên tục $f \colon P \to Y$, đều có một ánh xạ liên tục $h \colon P \to X$ với $f = g \circ h$. Gleason đã chứng minh rằng các không gian Hausdorff compact xạ ảnh chính là các không gian cực không liên thông [@gleason1958, Theorem 2.5]; ta không chứng minh điều này. Chứng minh của @prop:stch-beta-n-ed đúng với mỗi không gian rời rạc $D$, nên $\beta D$ là xạ ảnh.

::: check chk:stch-c-star
1. Các tập $\mathbb{N}$ và $\{ n + \frac{1}{n+2} : n \in \mathbb{N} \}$ là hai tập đóng rời nhau của $\mathbb{R}$. Các bao đóng của chúng trong $\beta \mathbb{R}$ có giao nhau không? Các bao đóng của chúng trong $[-\infty, \infty]$ có giao nhau không?
2. Chỉ ra rằng một không gian rời rạc là cực không liên thông, và $\mathbb{R}$ thì không.
3. Dãy $0, 2, 4, \dots$ có hội tụ trong $\beta \mathbb{N}$ không?
:::
