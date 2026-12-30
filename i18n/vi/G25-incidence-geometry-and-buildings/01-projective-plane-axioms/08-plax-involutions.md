---
title: "Phép cộng tuyến cấp hai"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/08-plax-involutions.md
source_hash: "37ac3be9"
translator: agent
reviewed_by: ""
---

Trong mục này, một phép đối hợp là một phép cộng tuyến $\alpha$ với $\alpha^2 = 1$ và $\alpha \ne 1$. Trên $\mathbf{P}^2(\mathbb{C})$ có hai loại quen thuộc. Ánh xạ $[x : y : z] \mapsto [-x : y : z]$ là một phép vị tự xạ ảnh. Phép liên hợp phức, $[x : y : z] \mapsto [\bar x : \bar y : \bar z]$, cố định các điểm có tọa độ thực, và các điểm này tạo thành một mặt phẳng con Baer. Định lý của mục này, do Baer tìm ra [@baer1946b], nói rằng không có loại thứ ba, trong bất kỳ mặt phẳng nào.

::: theorem thm:plax-involution (Định lý Baer về các phép đối hợp) {lean="none: this library has not stated it yet"}
Cho $\alpha$ là một phép đối hợp của một mặt phẳng xạ ảnh $\Pi$.

1. Mỗi điểm của $\Pi$ nằm trên một đường thẳng được cố định, và mỗi đường thẳng của $\Pi$ chứa một điểm bất động.
2. Hoặc $\alpha$ là một phép cộng tuyến có tâm, hoặc các điểm bất động và các đường thẳng được cố định của $\alpha$ tạo thành một mặt phẳng con Baer của $\Pi$.
:::

::: proof
*Phần 1.* Cho $P$ là một điểm và $P' = \alpha(P)$. Nếu $P' \ne P$, thì $\alpha$ đổi chỗ $P$ và $P'$, nên đường thẳng $PP'$ được cố định. Cho $P' = P$. Lấy một đường thẳng $L$ qua $P$. Nếu $L$ được cố định thì xong. Nếu không, $L' = \alpha(L)$ là một đường thẳng khác qua $P$. Lấy hai điểm $Q \ne R$ trên $L$ khác $P$, và cho $Q' = \alpha(Q)$ và $R' = \alpha(R)$. Chúng nằm trên $L'$ và khác $P$. Vậy $Q'$ và $R'$ không nằm trên $L$. Các đường thẳng $QQ'$ và $RR'$ được cố định. Chúng khác nhau, vì một đường thẳng chứa $Q$ và $R$ là $L$ và không chứa $Q'$. Vậy điểm chung $S$ của chúng bất động. Nếu $S = P$, thì $QQ'$ chứa $P$ và $Q$, nên nó là $L$, nhưng $Q'$ không nằm trên $L$. Vậy $S \ne P$, và $PS$ là một đường thẳng được cố định qua $P$. Khẳng định thứ hai là đối ngẫu của khẳng định thứ nhất.

*Phần 2.* Trước hết, giả sử có bốn điểm bất động, trong đó không có ba điểm nào cùng nằm trên một đường thẳng. Đường thẳng qua hai điểm bất động được cố định, và điểm chung của hai đường thẳng được cố định thì bất động. Vậy các điểm bất động và các đường thẳng được cố định tạo thành một mặt phẳng con. Nó là thực sự, vì $\alpha \ne 1$. Theo phần 1, nó là một mặt phẳng con Baer.

Bây giờ giả sử không có bốn điểm như vậy. Theo @lem:plax-no-quadrangle, có một đường thẳng $l$ chứa mọi điểm bất động, hoặc mọi điểm bất động trừ một. Ta chỉ ra rằng mỗi điểm $X$ của $l$ bất động. Nếu có một điểm bất động không nằm trên $l$, gọi nó là $C$. Có ít nhất ba đường thẳng qua $X$. Vậy một trong số đó, gọi là $m$, không phải là $l$ và không chứa $C$, nếu $C$ tồn tại. Theo phần 1, $m$ chứa một điểm bất động. Nó không phải là $C$, nên nó nằm trên $l$, và nó là $m \cap l = X$. Vậy $X$ bất động, và $l$ là một trục của $\alpha$. Theo @thm:plax-axis-centre, $\alpha$ là một phép cộng tuyến có tâm.
:::

::: corollary cor:plax-involution-order (Phép đối hợp của các mặt phẳng hữu hạn) {lean="none: this library has not stated it yet"}
Cho $\alpha$ là một phép đối hợp của một mặt phẳng có cấp hữu hạn $n$.

1. Nếu $\alpha$ là một phép cộng tuyến có tâm, thì nó là một phép elation nếu $n$ chẵn, và là một phép vị tự xạ ảnh nếu $n$ lẻ.
2. Nếu $\alpha$ không phải là một phép cộng tuyến có tâm, thì $n$ là một số chính phương và các điểm bất động tạo thành một mặt phẳng con cấp $\sqrt{n}$.

Vậy nếu $n$ không phải là một số chính phương, thì mỗi phép đối hợp là một phép elation khi $n$ chẵn và là một phép vị tự xạ ảnh khi $n$ lẻ.
:::

::: proof
*Phần 1.* Cho $l$ là trục và $C$ là tâm. Lấy một đường thẳng $m \ne l$ qua $C$. Nó được cố định, nên $\alpha$ hoán vị $n + 1$ điểm của nó. Các điểm bất động trên $m$ là $C$ và $m \cap l$ theo @thm:plax-axis-centre. Các điểm khác của $m$ tạo thành các cặp $\{Q, \alpha(Q)\}$, nên số các điểm này là số chẵn. Với một phép elation, $C = m \cap l$, nên $n$ chẵn. Với một phép vị tự xạ ảnh, có hai điểm bất động, nên $n - 1$ chẵn.

*Phần 2.* Theo @thm:plax-involution, các điểm bất động và các đường thẳng được cố định tạo thành một mặt phẳng con Baer. Theo @thm:plax-bruck, cấp $m$ của nó thỏa $n = m^2$.
:::

::: example ex:plax-frobenius (Bình phương các tọa độ trên $\mathbb{F}_4$)
Cho $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ với $\omega^2 = \omega + 1$. Phép bình phương là một tự đẳng cấu của $\mathbb{F}_4$ đổi chỗ $\omega$ và $\omega^2$. Vậy $\alpha \colon [x : y : z] \mapsto [x^2 : y^2 : z^2]$ biến đường thẳng $ax + by + cz = 0$ lên đường thẳng $a^2 x + b^2 y + c^2 z = 0$, và nó là một phép cộng tuyến của $\mathbf{P}^2(\mathbb{F}_4)$. Ta có $\alpha^2 = 1$, vì $x^4 = x$ trong $\mathbb{F}_4$. Cho $[x : y : z]$ bất động, và nhân nó với một vô hướng để một tọa độ bằng $1$. Khi đó các bình phương là chính các tọa độ đó, nên mọi tọa độ là $0$ hoặc $1$. Đây là bảy điểm của $\mathbf{P}^2(\mathbb{F}_2)$. Không đường thẳng nào chứa sáu điểm trong số đó, nên $\alpha$ không phải là một phép cộng tuyến có tâm. Nó là một phép đối hợp loại thứ hai.

Mặt phẳng này cũng có các phép đối hợp loại thứ nhất. Cấp $4$ là số chẵn, nên chúng là các phép elation. Một ví dụ là $[x : y : z] \mapsto [y : x : z]$. Trục của nó là đường thẳng $x = y$, và tâm của nó là $[1 : 1 : 0]$, nằm trên trục. Trên $\mathbb{F}_5$, cũng công thức đó cho một phép vị tự xạ ảnh với trục $x = y$ và tâm $[1 : -1 : 0]$.
:::

Phần 1 của định lý có thể sai với các phép cộng tuyến có cấp khác $2$. Các câu hỏi tiếp theo có một ví dụ.

::: check chk:plax-involutions
1. Trong mặt phẳng Fano với các đường thẳng $L_i = \{i, i + 1, i + 3\}$, ánh xạ $i \mapsto 2i$ là một phép cộng tuyến. Tìm cấp của nó, các điểm bất động và các đường thẳng được cố định của nó. Khẳng định nào của @thm:plax-involution sai với nó?
2. Một mặt phẳng cấp $10$ có thể có một phép đối hợp mà các điểm bất động tạo thành một mặt phẳng con Baer không? Các phép đối hợp của nó là gì, nếu một mặt phẳng như vậy có phép đối hợp?
3. Kiểm tra rằng tâm $[1 : -1 : 0]$ trong @ex:plax-frobenius là một điểm bất động, và mỗi đường thẳng qua nó được cố định.
:::
