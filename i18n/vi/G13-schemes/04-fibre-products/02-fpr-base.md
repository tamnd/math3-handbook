---
title: "Lược đồ trên một cơ sở"
source: content/G13-schemes/04-fibre-products/02-fpr-base.md
source_hash: "92fd1c03"
translator: agent
reviewed_by: ""
---

## Lược đồ với một cấu xạ cấu trúc

Một đại số trên $\mathbb{R}$ là một vành cùng với một đồng cấu từ $\mathbb{R}$. Với các lược đồ, mũi tên đi theo chiều ngược lại, và cơ sở có thể là một lược đồ bất kỳ.

::: definition def:fpr-over (Lược đồ trên một cơ sở)
Cho $S$ là một lược đồ. Một **S-lược đồ** là một lược đồ $X$ cùng với một cấu xạ $X \to S$, gọi là *cấu xạ cấu trúc*. Một *$S$-cấu xạ* từ $X$ đến $Y$ là một cấu xạ $h : X \to Y$ mà hợp thành của $h$ với $Y \to S$ là cấu xạ cấu trúc của $X$. Ta viết $\operatorname{Hom}_S(X, Y)$ cho tập các $S$-cấu xạ. Nếu $S = \operatorname{Spec} A$, ta cũng nói *$A$-lược đồ* và *$A$-cấu xạ*.
:::

::: lean def:fpr-over
:::

Theo @thm:aff-adjunction, một $A$-lược đồ là một lược đồ $X$ cùng với một đồng cấu $A \to \Gamma(X, \mathcal{O}_X)$. Vậy mọi vành $\mathcal{O}_X(U)$ là các $A$-đại số, và các phép thu hẹp là $A$-tuyến tính. Một cấu xạ là một $A$-cấu xạ khi và chỉ khi phép kéo lùi các hàm của nó là $A$-tuyến tính. Với một trường, đây là điều kiện của @rem:lrs-linear. Với $S = \operatorname{Spec} k$ ta được các $k$-lược đồ và các $k$-cấu xạ của @sec:schm-points. Mỗi lược đồ là một $\mathbb{Z}$-lược đồ theo đúng một cách (@cor:aff-canonical-map), và mọi cấu xạ đều là $\mathbb{Z}$-cấu xạ.

::: example ex:fpr-over (Cùng một lược đồ trên ba cơ sở)
Cho $X = \operatorname{Spec}\mathbb{C}$. Có bao nhiêu cấu xạ $X \to X$?

1. Trên $\mathbb{C}$ có một, đó là cấu xạ đồng nhất.
2. Trên $\mathbb{R}$ có hai, cấu xạ đồng nhất và phép liên hợp phức.
3. Trên $\mathbb{Z}$ mỗi đồng cấu trường $\mathbb{C} \to \mathbb{C}$ cho một cấu xạ. Có vô hạn đồng cấu như vậy.

Bây giờ cho $X = \mathbb{A}^1_{\mathbb{C}} = \operatorname{Spec}\mathbb{C}[t]$. Một $\mathbb{C}$-cấu xạ $\operatorname{Spec}\mathbb{C} \to X$ là một số $c$, ảnh của $t$. Một cấu xạ trên $\mathbb{Z}$ là một số cùng với một đồng cấu $\mathbb{C} \to \mathbb{C}$.
:::

Một $S$-cấu xạ $S \to X$ được gọi là một *lát cắt* của $X \to S$. Các nghiệm nguyên của đường tròn là các lát cắt của $C \to \operatorname{Spec}\mathbb{Z}$. Với một trường $k$, các lát cắt của $X \to \operatorname{Spec} k$ là các điểm $x$ mà $k \to \kappa(x)$ là một đẳng cấu (@prop:schm-points). Chúng được gọi là các *điểm $k$-hữu tỉ* và tạo thành tập $X(k)$.

## Tích thớ

Cho $X$ và $Y$ là các $S$-lược đồ. Ta tìm $S$-lược đồ có các điểm là các cặp gồm một điểm của $X$ và một điểm của $Y$. Ở đây “điểm” nghĩa là một điểm với giá trị trong một lược đồ $T$. F6 có khái niệm tổng quát (@def:lim-pullback).

::: definition def:fpr-fibre-product (Tích thớ của các lược đồ)
Cho $f : X \to S$ và $g : Y \to S$ là các cấu xạ giữa các lược đồ. Một **tích thớ của các lược đồ** $X$ và $Y$ trên $S$ là một lược đồ $X \times_S Y$ cùng với các cấu xạ $p : X \times_S Y \to X$ và $q : X \times_S Y \to Y$ sao cho $f \circ p = g \circ q$, và có tính chất phổ dụng sau. Với mỗi lược đồ $T$ và mọi cấu xạ $a : T \to X$ và $b : T \to Y$ thỏa mãn $f \circ a = g \circ b$, có đúng một cấu xạ $h : T \to X \times_S Y$ với $p \circ h = a$ và $q \circ h = b$. Ta viết $h = (a, b)$.
:::

::: lean def:fpr-fibre-product
:::

Định nghĩa nói rằng hình vuông trong @fig:fpr-square là một hình vuông tích thớ trong phạm trù các lược đồ. Theo các điểm với giá trị trong $T$, ta có một song ánh
$$ (X \times_S Y)(T) \to X(T) \times_{S(T)} Y(T) , \qquad h \mapsto (p \circ h, q \circ h) , $$ {#eq:fpr-functor}
với mỗi lược đồ $T$, và nó tự nhiên theo $T$. Ở đây $X(T)$ là tập tất cả các cấu xạ $T \to X$. Chỉ với một $k$-lược đồ $X$ và chính trường $k$ thì $X(k)$ mới có nghĩa là tập các $k$-cấu xạ, như trong @sec:schm-points. Ở vế phải ta có một tích thớ các tập hợp: các cặp $(a, b)$ có cùng ảnh trong $S(T)$. Nếu $T$ là một $S$-lược đồ, ta có thể chỉ xét các $S$-cấu xạ và được
$$ \operatorname{Hom}_S(T, X \times_S Y) = \operatorname{Hom}_S(T, X) \times \operatorname{Hom}_S(T, Y) . $$ {#eq:fpr-functor-base}
Vậy $X \times_S Y$ là tích của $X$ và $Y$ trong phạm trù các $S$-lược đồ.

::: figure fig:fpr-square {fig=g13-fpr-square width=0.66}
Tính chất phổ dụng của tích thớ. Mỗi cặp $(a, b)$ khớp nhau trên $S$ ứng với đúng một cấu xạ $h$, mũi tên nét đứt.
:::

Một tích thớ là duy nhất sai khác một đẳng cấu duy nhất tương thích với $p$ và $q$. Điều này đúng với mỗi hình vuông tích thớ, nhờ tính duy nhất của $h$. Mục tiếp theo chứng minh rằng tích thớ luôn tồn tại. Ta thường viết dấu bằng cho một đẳng cấu như vậy.

Nhiều sự kiện được suy ra chỉ từ tính chất phổ dụng. Ta có $X \times_S S = X$ và $X \times_S Y = Y \times_S X$. Với các $S$-cấu xạ $u : X \to X'$ và $v : Y \to Y'$, có một cấu xạ $u \times v : X \times_S Y \to X' \times_S Y'$, cho bởi cặp $(u \circ p, v \circ q)$. Cặp gồm hai cấu xạ đồng nhất cho *đường chéo*
$$ \Delta_X = (\mathrm{id}_X, \mathrm{id}_X) : X \to X \times_S X . $$ {#eq:fpr-diagonal}
Trên các điểm với giá trị trong $T$ nó là $a \mapsto (a, a)$. Chương 6 dùng đường chéo để loại trừ đường thẳng có hai gốc. Một $S$-cấu xạ $u : X \to Y$ có một *đồ thị* $(\mathrm{id}_X, u) : X \to X \times_S Y$, và @exr:fpr-graph liên hệ nó với đường chéo của $Y$.

::: example ex:fpr-equal-functions (Những tích thớ bạn đã biết)
1. Cho $f_1, f_2 : X \to \mathbb{A}^1_{\mathbb{Z}}$ là hai hàm trên $X$. Tích thớ của $f_1$ và $f_2$ trên $\mathbb{A}^1_{\mathbb{Z}}$ có các điểm với giá trị trong $T$ là các cặp $(a, b)$ với $a^\flat(f_1) = b^\flat(f_2)$. Đó là tập nghiệm của phương trình $f_1(x) = f_2(x')$ với ẩn là hai điểm của $X$.
2. Cho $S$ là một lược đồ con mở của một lược đồ $S'$, và cho $X$ và $Y$ là các $S$-lược đồ. Hai cấu xạ $T \to S$ bằng nhau khi và chỉ khi chúng bằng nhau như các cấu xạ đến $S'$. Vậy $X \times_S Y = X \times_{S'} Y$.
:::

Cơ sở là quan trọng. Khi vành của cơ sở lớn lên, hai điểm phải trùng nhau theo nhiều cách hơn, nên tích trở nên nhỏ hơn. Ta sẽ thấy rằng $\operatorname{Spec}\mathbb{C} \times_{\mathbb{C}} \operatorname{Spec}\mathbb{C}$ là một điểm, tích trên $\mathbb{R}$ có hai điểm, và tích trên $\mathbb{Q}$ có vô hạn điểm. Ở đây $\times_{\mathbb{C}}$ viết tắt cho $\times_{\operatorname{Spec}\mathbb{C}}$.

::: check chk:fpr-base
1. Cho $A$ là một vành. Có những $A$-cấu xạ $\mathbb{A}^1_A \to \mathbb{A}^1_A$ nào?
2. Tìm mọi $\mathbb{R}$-cấu xạ $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{R}[t]$. Ảnh của chúng là gì?
3. Dùng @eq:fpr-functor để chứng tỏ rằng $X \times_X Y = Y$ với mỗi cấu xạ $Y \to X$.
4. Cho $u : X \to Y$ là một $S$-cấu xạ. Cấu xạ $u$ có được xác định bởi đồ thị của nó không? Hợp thành nào trả lại $u$?
:::
