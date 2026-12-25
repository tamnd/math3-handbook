---
title: Ánh xạ afin
source: content/G2-classical-geometry/05-affine-geometry/03-afg-maps.md
source_hash: "c32be2f2"
translator: agent
reviewed_by: ""
---

Một [[linear-map|ánh xạ tuyến tính]] giữ nguyên tổng các vectơ, và một ánh xạ afin giữ nguyên các tổ hợp afin của các điểm. Trong mục này, $\mathcal{A}$ và $\mathcal{B}$ là các không gian afin trên các không gian vectơ $V$ và $V'$ trên cùng một trường $F$.

::: definition def:afg-affine-map (Ánh xạ afin)
Một ánh xạ $f \colon \mathcal{A} \to \mathcal{B}$ là một **ánh xạ afin** nếu có một ánh xạ tuyến tính $L \colon V \to V'$ với
$$ f(P + v) = f(P) + L(v) $$
với mỗi điểm $P$ và mỗi $v \in V$. Ánh xạ $L$ là [phần tuyến tính]{.idx} của $f$.
:::

::: lean def:afg-affine-map
:::

Điều kiện này nói rằng $f(Q) - f(P) = L(Q - P)$. Các ánh xạ afin $F^n \to F^m$ là các ánh xạ $x \mapsto Mx + t$ với một ma trận $M$ cỡ $m \times n$ và $t = f(0)$, chính là các ma trận của @prop:affine-matrix trong tọa độ thuần nhất. Một phép tịnh tiến $\tau_v(P) = P + v$ là afin với phần tuyến tính $I$.

::: proposition prop:afg-map-combinations (Ánh xạ afin giữ nguyên tổ hợp afin)
Một ánh xạ $f \colon \mathcal{A} \to \mathcal{B}$ là afin khi và chỉ khi
$$ f(\lambda_1 P_1 + \dots + \lambda_k P_k) = \lambda_1 f(P_1) + \dots + \lambda_k f(P_k) $$
với mọi điểm $P_i$ và mọi trọng số với $\lambda_1 + \dots + \lambda_k = 1$.
:::

::: proof
Cho $f$ là afin. Với gốc $P_1$, điểm $\sum_i \lambda_i P_i$ là $P_1 + \sum_i \lambda_i (P_i - P_1)$, và $f$ biến nó thành $f(P_1) + \sum_i \lambda_i L(P_i - P_1) = f(P_1) + \sum_i \lambda_i \bigl(f(P_i) - f(P_1)\bigr)$, chính là $\sum_i \lambda_i f(P_i)$.

Ngược lại, cho $f$ giữ nguyên các tổ hợp afin. Cố định một điểm $O$ và đặt $L(v) = f(O + v) - f(O)$. Điểm $O + tv$ là $(1 - t) O + t (O + v)$, nên $f(O + tv) = (1 - t) f(O) + t f(O + v)$, và $L(tv) = t L(v)$. Điểm $O + u + v$ là $(O + u) + (O + v) - O$, với các trọng số $1$, $1$, $-1$, nên $L(u + v) = L(u) + L(v)$. Do đó $L$ tuyến tính. Cuối cùng, $f(P + v) = f(O + (P - O) + v) = f(O) + L(P - O) + L(v) = f(P) + L(v)$.
:::

::: lean prop:afg-map-combinations
:::

Vậy một ánh xạ afin biến một đường thẳng thành một đường thẳng hoặc một điểm, giữ nguyên trung điểm và tọa độ trọng tâm, và biến $P + W$ thành $f(P) + L(W)$, nên các không gian con song song vẫn song song.

::: theorem thm:afg-maps-basis (Ánh xạ afin và cơ sở) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $P_0, \dots, P_n$ là một cơ sở afin của $\mathcal{A}$, và cho $Q_0, \dots, Q_n$ là các điểm của $\mathcal{B}$. Có đúng một ánh xạ afin $f$ với $f(P_i) = Q_i$ với mỗi $i$. Nó biến điểm có tọa độ trọng tâm $(\lambda_0, \dots, \lambda_n)$ thành $\lambda_0 Q_0 + \dots + \lambda_n Q_n$. Nếu $\mathcal{B}$ có số chiều $n$, thì $f$ là một song ánh khi và chỉ khi $Q_0, \dots, Q_n$ là một cơ sở afin của $\mathcal{B}$.
:::

::: proof
Các vectơ $P_i - P_0$ với $i \ge 1$ tạo thành một cơ sở của $V$, nên theo A1 có đúng một ánh xạ tuyến tính $L$ với $L(P_i - P_0) = Q_i - Q_0$. Ánh xạ $f(P_0 + v) = Q_0 + L(v)$ là afin và biến $P_i$ thành $Q_i$. Nếu $g$ là một ánh xạ thứ hai như vậy, @prop:afg-map-combinations cho $g(\sum_i \lambda_i P_i) = \sum_i \lambda_i Q_i$, và theo @thm:afg-barycentric-unique mỗi điểm đều có dạng này, nên $g = f$. Cuối cùng, $f$ là một song ánh khi và chỉ khi $L$ là song ánh, và $L$ là một song ánh khi và chỉ khi các vectơ $Q_i - Q_0$ tạo thành một cơ sở.
:::

::: example ex:afg-map-triangle (Một tam giác lên một tam giác)
Cho $P_0 = (0, 0)$, $P_1 = (1, 0)$, $P_2 = (0, 1)$ và $Q_0 = (1, 1)$, $Q_1 = (3, 2)$, $Q_2 = (2, 4)$. Phần tuyến tính có các cột $Q_1 - Q_0 = (2, 1)$ và $Q_2 - Q_0 = (1, 3)$, nên
$$ f(x, y) = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \end{bmatrix} . $$
Điểm $(1, 1) = -P_0 + P_1 + P_2$ được biến thành $-Q_0 + Q_1 + Q_2 = (4, 5)$. @fig:afg-map minh họa $f$.
:::

::: figure fig:afg-map {fig=g2-afg-map}
Ánh xạ afin của @ex:afg-map-triangle biến một lưới hình vuông thành một lưới các hình bình hành bằng nhau. Đường thẳng, đường song song và trung điểm được giữ nguyên, còn độ dài và góc thì không.
:::

## Nhóm afin

Nghịch đảo của một song ánh afin giữ nguyên các tổ hợp afin, nên nó là afin.

::: definition def:afg-affine-group (Nhóm afin)
**Nhóm afin** của $\mathcal{A}$ là nhóm các song ánh afin $\mathcal{A} \to \mathcal{A}$. Với $\mathcal{A} = F^n$, nó là $\mathrm{AGL}_n(F)$. Ta viết phần tử $x \mapsto Mx + t$ của nó là $(M, t)$, với $M \in \mathrm{GL}_n(F)$ và $t \in F^n$.
:::

::: lean def:afg-affine-group
:::

Quy tắc $M(Nx + s) + t = MNx + (Ms + t)$ cho tích
$$ (M, t)(N, s) = (MN, \ Ms + t) . $$ {#eq:afg-agl-product}
Đây là tích của các ma trận khối của @prop:affine-matrix.

::: proposition prop:afg-semidirect (Nhóm afin là một tích nửa trực tiếp) {lean="none: thư viện này chưa phát biểu kết quả này"}
Các phép tịnh tiến $T = \{ (I, t) \}$ tạo thành một nhóm con chuẩn tắc của $\mathrm{AGL}_n(F)$, đẳng cấu với nhóm cộng $F^n$. Các ánh xạ $H = \{ (M, 0) \}$ giữ cố định $0$ tạo thành một nhóm con đẳng cấu với $\mathrm{GL}_n(F)$. Vậy
$$ \mathrm{AGL}_n(F) \cong F^n \rtimes \mathrm{GL}_n(F) , $$
trong đó $M \in \mathrm{GL}_n(F)$ tác động trên $F^n$ bởi $t \mapsto Mt$.
:::

::: proof
Theo @eq:afg-agl-product, ánh xạ $(M, t) \mapsto M$ là một đồng cấu lên $\mathrm{GL}_n(F)$, và hạt nhân của nó là $T$, nên $T$ chuẩn tắc. Ta có $T \cap H = \{ (I, 0) \}$ và $(M, t) = (I, t)(M, 0)$, nên $H$ là một phần bù của $T$. Liên hợp $(M, 0)(I, t)(M, 0)^{-1} = (I, Mt)$ là phép tịnh tiến theo $Mt$. Bây giờ @thm:sdp-internal-semidirect cho phép đẳng cấu.
:::

Với $n = 1$ và $F = \mathbb{F}_p$, đây là nhóm các ánh xạ $x \mapsto ax + b$ của A3, @sec:sdp-semidirect.

## Tỉ số của các đoạn thẳng song song

Phép trượt $(x, y) \mapsto (x + y, y)$ làm thay đổi độ dài và góc vuông. Thứ còn lại là tỉ số của hai đoạn thẳng có cùng phương.

::: definition def:afg-ratio (Tỉ số của các đoạn thẳng song song)
Cho $A \ne B$ và cho $C$, $D$ là các điểm với $D - C = \lambda (B - A)$ với một $\lambda \in F$. Số $\lambda$ là tỉ số của $CD$ với $AB$, một **tỉ số của hai đoạn thẳng song song**, và ta viết $\lambda = \overline{CD} / \overline{AB}$.
:::

::: lean def:afg-ratio
:::

::: proposition prop:afg-ratio-kept (Ánh xạ afin giữ nguyên tỉ số)
Cho $f$ là một ánh xạ afin với $f(A) \ne f(B)$. Nếu $\overline{CD} / \overline{AB} = \lambda$, thì $\overline{f(C) f(D)} / \overline{f(A) f(B)} = \lambda$.
:::

::: proof
Với phần tuyến tính $L$, $f(D) - f(C) = L(D - C) = \lambda L(B - A) = \lambda \bigl( f(B) - f(A) \bigr)$.
:::

::: lean prop:afg-ratio-kept
:::

::: check chk:afg-maps
1. Tìm ánh xạ afin của $\mathbb{R}^2$ giữ cố định $(0, 0)$ và $(1, 0)$ và biến $(0, 1)$ thành $(2, 1)$. Nó có phải là một song ánh không?
2. Tính $(M, t)(N, s)$ và $(N, s)(M, t)$ với $M = 2I$, $t = (1, 0)$, $N = I$, $s = (0, 1)$. Chúng có giao hoán không?
3. Các điểm $A$, $B$, $C$ nằm trên một đường thẳng với $\overline{AC} / \overline{AB} = 3$. Hỏi $\overline{BC} / \overline{AB}$ bằng bao nhiêu?
:::
