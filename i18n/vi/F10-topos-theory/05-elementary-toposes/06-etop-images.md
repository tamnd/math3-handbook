---
title: "Các ảnh và các thương"
source: content/F10-topos-theory/05-elementary-toposes/06-etop-images.md
source_hash: "fb3db4e9"
translator: agent
reviewed_by: ""
---

Trong các tập hợp, mỗi hàm $f \colon X \to Y$ là một toàn ánh lên ảnh của nó theo sau là một phép bao hàm. Mục này chứng minh điều tương tự trong mỗi topos, với các đối giới hạn của @sec:etop-colimits. Sau đó mục này chứng minh các điều kiện về tính khớp của Chương 4. Chương 4 đã chứng minh chúng cho các topos Grothendieck bằng các site (@thm:gira-exactness). Ở đây chỉ dùng các tiên đề của một topos.

## Phân tích ảnh

::: theorem thm:etop-image (Phân tích ảnh) {lean="none: Mathlib có các phân tích ảnh dưới tên CategoryTheory.Limits.HasImages, và chương này không có liên kết với Lean"}
Cho $f \colon X \to Y$ là một ánh xạ trong một topos. Khi đó $f = m e$ với $m$ là một đơn cấu và $e$ là một toàn cấu.

1. Vật con $m$ là vật con nhỏ nhất của $Y$ mà $f$ phân tích qua.
2. Nếu $f = m' e'$ với $m'$ là một đơn cấu và $e'$ là một toàn cấu, thì có đúng một đẳng cấu $c$ với $m = m' c$ và $e' = c e$.
:::

Vật con $m$ là *ảnh* của $f$, ký hiệu $\operatorname{im} f$.

::: proof
*Kế hoạch.* Trong các tập hợp, ảnh của $f$ là tập các $y$ tại đó hai bản sao của $Y$ trong $Y \sqcup_X Y$ trùng nhau. Ta lấy điều này làm định nghĩa, rồi chứng minh các tính chất.

Cho $u, v \colon Y \to C$ là cặp đối hạt nhân của $f$, tức là đối tích thớ của $f$ với chính nó (@cor:etop-finite-colimits). Cho $m \colon I \rightarrowtail Y$ là bộ cân bằng của $u$ và $v$. Vì $u f = v f$, có đúng một $e \colon X \to I$ với $f = m e$.

*Phần 1.* Cho $n \colon N \rightarrowtail Y$ là một đơn cấu với $f = n g$. Theo @prop:etop-balanced, $n$ là bộ cân bằng của hai ánh xạ $h, k \colon Y \to Z$. Khi đó $h f = h n g = k n g = k f$. Vậy theo tính chất của đối tích thớ có một ánh xạ $w \colon C \to Z$ với $w u = h$ và $w v = k$. Khi đó $h m = w u m = w v m = k m$, và $m$ phân tích qua bộ cân bằng $n$. Vậy $m \leq n$.

*Ánh xạ $e$ là một toàn cấu.* Cho $a, b \colon I \to W$ thỏa mãn $a e = b e$, và cho $n' \colon E \rightarrowtail I$ là bộ cân bằng của chúng. Khi đó $e = n' t$ với một $t$ nào đó, nên $f = (m n') t$, và $m n'$ là một đơn cấu. Theo phần 1, $m = m n' s$ với một $s$ nào đó. Vì $m$ là một đơn cấu, $n' s = 1_I$. Khi đó $n' s n' = n'$ cho $s n' = 1_E$, vì $n'$ là một đơn cấu. Vậy $n'$ là một đẳng cấu, và $a = b$.

*Phần 2.* Theo phần 1, $m = m' c$ với một $c$ nào đó. Khi đó $m' e' = f = m' c e$, nên $e' = c e$, vì $m'$ là một đơn cấu. Ánh xạ $c$ là một đơn cấu, vì $m' c = m$ là một đơn cấu. Nó là một toàn cấu, vì $c e = e'$ là một toàn cấu. Một topos là cân bằng, nên $c$ là một đẳng cấu. Nó là duy nhất, vì $m'$ là một đơn cấu.
:::

Với một vật con $a \colon A \rightarrowtail X$, viết $\exists_f(A)$ cho ảnh của hợp $A \to X \to Y$. Với một đơn cấu $f$ đây là vật con $f(A)$ của @sec:etop-colimits. Theo phần 1, ánh xạ $f a$ phân tích qua một vật con $B$ của $Y$ khi và chỉ khi $\exists_f(A) \leq B$, và theo tính chất của tích thớ, khi và chỉ khi $A \leq f^{-1}(B)$. Vậy
$$ \exists_f(A) \leq B \quad \Longleftrightarrow \quad A \leq f^{-1}(B) . \tag{I1} $$

## Các toàn cấu trong các phạm trù lát cắt và qua phép kéo lùi

Một ánh xạ $h \colon (X, p) \to (Y, q)$ trên $B$ là một toàn cấu trong $\mathcal{E}/B$ khi và chỉ khi nó là một toàn cấu trong $\mathcal{E}$. Một chiều đúng vì các ánh xạ trên $B$ là các ánh xạ. Với chiều kia, cho $a, b \colon Y \to W$ thỏa mãn $a h = b h$. Các ánh xạ $(a, q), (b, q) \colon (Y, q) \to (W \times B, \pi_2)$ là các ánh xạ trên $B$, và chúng trùng nhau sau $h$. Vậy chúng bằng nhau, và $a = b$.

Một ánh xạ $e$ là một toàn cấu khi và chỉ khi hình vuông có các cạnh $e$, $e$, $1$, $1$ là một hình vuông đối tích thớ. Một liên hợp trái bảo toàn các đối tích thớ (@thm:adj-preserves-limits), nên nó bảo toàn các toàn cấu.

::: lemma lem:etop-epi-stable (Các toàn cấu và các ảnh qua phép kéo lùi) {lean="none: chương này không có liên kết với Lean"}
Trong một topos, cho $e \colon X \to Y$ là một toàn cấu và $g \colon Y' \to Y$ là một ánh xạ.

1. Kéo lùi $Y' \times_Y X \to Y'$ của $e$ theo $g$ là một toàn cấu.
2. Ảnh ngược $e^{-1} \colon \operatorname{Sub}(Y) \to \operatorname{Sub}(X)$ là đơn ánh.
3. Với mỗi ánh xạ $f \colon X \to Y$, ảnh của kéo lùi của $f$ theo $g$ là $g^{-1}(\operatorname{im} f)$.
:::

::: proof
1. Ánh xạ $e \colon (X, e) \to (Y, 1_Y)$ là một toàn cấu trong $\mathcal{E}/Y$. Hàm tử $g^*$ là một liên hợp trái theo @thm:etop-pullback-functor, nên $g^*(e)$ là một toàn cấu trong $\mathcal{E}/Y'$, và do đó trong $\mathcal{E}$. Nó là kéo lùi của $e$ theo $g$.

2. Cho $S \rightarrowtail Y$. Ánh xạ $e^{-1}(S) \to S$ là một kéo lùi của $e$, nên nó là một toàn cấu theo phần 1. Vậy $e^{-1}(S) \to S \rightarrowtail Y$ là một toàn cấu theo sau là một đơn cấu, và theo phần 2 của @thm:etop-image, $S = \exists_e(e^{-1}(S))$. Do đó $S$ được xác định bởi $e^{-1}(S)$.

3. Cho $f = m e$ là phân tích ảnh. Kéo lùi cả hai ánh xạ theo $g$. Kéo lùi của $m$ là một đơn cấu (@prop:lim-mono-pullback), và kéo lùi của $e$ là một toàn cấu theo phần 1. Theo @prop:lim-pasting hợp của chúng là kéo lùi của $f$. Phần 2 của @thm:etop-image cho khẳng định.
:::

## Tính khớp

::: lemma lem:etop-pushout-mono (Đối tích thớ của các đơn cấu) {lean="none: chương này không có liên kết với Lean"}
Trong một topos, cho $m \colon A \rightarrowtail X$ là một đơn cấu và $g \colon A \to B$ là một ánh xạ. Cho $\iota_X \colon X \to Q$ và $\iota_B \colon B \to Q$ là đối tích thớ của chúng. Khi đó $\iota_B$ là một đơn cấu, và hình vuông là một hình vuông tích thớ.
:::

::: proof
*Kế hoạch.* Trong các tập hợp, một điểm của $X$ nằm ngoài $A$ đi tới tập rỗng của $B$, và một điểm $m(a)$ đi tới $\{ g(a) \}$. Ánh xạ $X \to PB$ này và ánh xạ tập một phần tử $B \to PB$ trùng nhau trên $A$, nên chúng dán lại thành một ánh xạ $Q \to PB$.

Ánh xạ $(m, g) \colon A \to X \times B$ là một đơn cấu, vì $m$ là một đơn cấu. Cho $R$ là vật con này và $\varphi \colon X \to PB$ là tên của nó. Trước hết, $\varphi m = \{\}_B g$. Thật vậy, $\varphi m$ là tên của $(m \times 1_B)^{-1}(R)$. Một ánh xạ $(t, b) \colon Z \to A \times B$ phân tích qua vật con này khi $(m t, b) = (m a', g a')$ với một $a'$ nào đó. Khi đó $a' = t$, vì $m$ là một đơn cấu, và $b = g t$. Vậy $(m \times 1_B)^{-1}(R)$ là đồ thị $\Gamma_g$, và tên của đồ thị này là $\{\}_B g$ theo @lem:etop-singleton.

Theo tính chất của đối tích thớ có một ánh xạ $h \colon Q \to PB$ với $h \iota_X = \varphi$ và $h \iota_B = \{\}_B$. Vì $\{\}_B$ là một đơn cấu, $\iota_B$ cũng vậy.

Bây giờ cho $x \colon T \to X$ và $b \colon T \to B$ thỏa mãn $\iota_X x = \iota_B b$. Khi đó $\varphi x = h \iota_X x = h \iota_B b = \{\}_B b$. Vậy $(x \times 1_B)^{-1}(R)$ và đồ thị $\Gamma_b$ có cùng tên, và chúng bằng nhau. Ánh xạ $(1_T, b)$ phân tích qua $\Gamma_b$, nên $(x, b)$ phân tích qua $R$. Điều này cho $a \colon T \to A$ với $m a = x$ và $g a = b$, và $a$ là duy nhất vì $m$ là một đơn cấu. Vậy hình vuông là một hình vuông tích thớ.
:::

::: proposition prop:etop-exactness (Tính khớp của một topos) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos.

1. Vật đầu $0$ là ngặt, và mỗi ánh xạ $0 \to X$ là một đơn cấu.
2. Các tổng hữu hạn trong $\mathcal{E}$ là rời và ổn định qua phép kéo lùi (@def:gira-disjoint).
3. Mỗi toàn cấu là hữu hiệu, và các toàn cấu ổn định qua phép kéo lùi.
4. Mỗi quan hệ tương đương nội tại là hữu hiệu (@def:gira-equivalence-relation).

Vậy mỗi topos là một tiền topos (@def:gira-pretopos).
:::

::: proof
*1.* Cho $h \colon Y \to 0$. Ánh xạ $(1_Y, h) \colon Y \to Y \times 0$ có phép co rút $\pi_1$. Topos là đóng Descartes (@thm:etop-ccc) và có các tổng hữu hạn (@cor:etop-finite-colimits). Vậy theo @prop:mcc-distributive, $Y \times 0 \cong 0 \times Y$ là vật đầu. Vậy có một ánh xạ từ $Y$ đến mỗi vật, qua $Y \times 0$. Hai ánh xạ bất kỳ $a, b \colon Y \to Z$ đều thỏa mãn $a \pi_1 = b \pi_1$, vì $Y \times 0$ là vật đầu, và do đó $a = a \pi_1 (1_Y, h) = b$. Do đó $Y$ là vật đầu, và $h$ là một đẳng cấu. Bây giờ cho $a, b \colon T \to 0$. Khi đó $T$ là vật đầu, nên $a = b$. Do đó mỗi ánh xạ đi ra từ $0$ là một đơn cấu.

*2.* Tổng $X_1 + X_2$ là đối tích thớ của các ánh xạ $0 \to X_1$ và $0 \to X_2$, và $0 \to X_2$ là một đơn cấu theo phần 1. Theo @lem:etop-pushout-mono, $\iota_1$ là một đơn cấu và tích thớ của $\iota_1$ và $\iota_2$ là $0$. Điều đó cũng đúng cho $\iota_2$. Các tổng có nhiều hạng tử hơn suy ra bằng quy nạp, và tổng rỗng là $0$. Các tổng hữu hạn là các đối giới hạn hữu hạn, nên chúng ổn định theo @cor:etop-stable.

*3.* Tính ổn định là phần 1 của @lem:etop-epi-stable. Cho $q \colon X \to Y$ là một toàn cấu, với cặp hạt nhân $k_1, k_2 \colon K \to X$. Cho $c \colon X \to C$ là một bộ đối cân bằng của $k_1$ và $k_2$. Vì $q k_1 = q k_2$, ta được $q = h c$ với một ánh xạ $h \colon C \to Y$, và $h$ là một toàn cấu, vì $q$ là một toàn cấu. Ta chỉ ra rằng $h$ là một đơn cấu.

Ánh xạ $c \times 1_X$ là kéo lùi của $c$ theo phép chiếu $C \times X \to C$, nên nó là một toàn cấu, và $1_C \times c$ cũng vậy. Do đó $c \times c$ là một toàn cấu. Cho $L \rightarrowtail C \times C$ là cặp hạt nhân của $h$. Ảnh ngược của nó theo $c \times c$ là vật con của các cặp $(x, x')$ với $h c x = h c x'$, tức là $K$. Ảnh ngược của đường chéo $\Delta_C$ là cặp hạt nhân của $c$. Nó chứa $K$, vì $c k_1 = c k_2$, và nó nằm trong $K$, vì $q = h c$. Vậy $L$ và $\Delta_C$ có cùng ảnh ngược theo toàn cấu $c \times c$. Theo phần 2 của @lem:etop-epi-stable, $L = \Delta_C$. Vậy hai phép chiếu của cặp hạt nhân của $h$ bằng nhau, và $h$ là một đơn cấu. Vì $\mathcal{E}$ là cân bằng, $h$ là một đẳng cấu, và $q$ là một bộ đối cân bằng của $k_1$ và $k_2$.

*4.* Cho $(r_1, r_2) \colon R \rightarrowtail X \times X$ là một quan hệ tương đương nội tại, và cho $\rho \colon X \to PX$ là tên của $R$. Cho $x, x' \colon T \to X$. Ánh xạ $\rho x$ là tên của $(x \times 1_X)^{-1}(R)$, lớp của $x$. Ta chỉ ra rằng $\rho x = \rho x'$ khi và chỉ khi $(x, x')$ phân tích qua $R$.

Cho $(x, x')$ phân tích qua $R$. Một ánh xạ $(t, y) \colon Z \to T \times X$ phân tích qua $(x \times 1_X)^{-1}(R)$ khi $(x t, y)$ phân tích qua $R$. Theo tính đối xứng và tính bắc cầu của quan hệ trên $\mathcal{E}(Z, X)$, điều này đúng khi và chỉ khi $(x' t, y)$ phân tích qua $R$. Vậy hai lớp bằng nhau, và $\rho x = \rho x'$. Ngược lại, cho $\rho x = \rho x'$. Theo tính phản xạ, $(x', x')$ phân tích qua $R$, nên $(1_T, x')$ phân tích qua lớp của $x'$. Đây là lớp của $x$, nên $(x, x')$ phân tích qua $R$.

Vậy $R$, cùng $r_1$ và $r_2$, là cặp hạt nhân của $\rho$. Cho $\rho = m e$ là phân tích ảnh. Vì $m$ là một đơn cấu, $e$ có cùng cặp hạt nhân $R$. Theo phần 3, $e$ là một bộ đối cân bằng của $r_1$ và $r_2$. Vậy $R$ là hữu hiệu.

Bốn phần trên là các điều kiện của @def:gira-pretopos, nên $\mathcal{E}$ là một tiền topos.
:::

::: check chk:etop-images
1. Trong $\mathsf{Set}$, tính cặp đối hạt nhân của phép bao hàm $\{1\} \to \{1, 2\}$ và bộ cân bằng của hai ánh xạ của nó.
2. Trong các đồ thị hữu hạn, ánh xạ từ đồ thị có hai đỉnh và không có cạnh đến đồ thị cạnh $\mathsf{y}(E)$ là một đơn cấu. Nó có là một toàn cấu không? Tìm ảnh của nó.
3. Dùng phần 1 của @prop:etop-exactness để chỉ ra rằng trong một topos có một ánh xạ $1 \to 0$, mỗi vật là vật đầu.
:::
