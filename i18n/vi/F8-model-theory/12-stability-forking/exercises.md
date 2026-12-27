---
title: "Bài tập"
source: content/F8-model-theory/12-stability-forking/exercises.md
source_hash: "8a7cbdea"
translator: agent
reviewed_by: ""
---

::: exercise exr:stbl-four-integers {level=1}
Tìm một bậc thang độ dài $4$ cho $x < y$ trong $(\mathbb{Z}, <)$ sao cho bậc thang ấy dùng tám số nguyên khác nhau. Sau đó chỉ ra rằng với mỗi bậc thang độ dài $4$
$$ b_1 \leq a_1 < b_2 \leq a_2 < b_3 \leq a_3 < b_4 \leq a_4 . $$
:::

::: exercise exr:stbl-divides {level=1}
Chỉ ra rằng công thức “$x$ là ước của $y$” trong các số nguyên dương có tính chất thứ tự. *Gợi ý.* Dùng các lũy thừa của $2$.
:::

::: exercise exr:stbl-class-types {level=1}
Cho $E$ là một quan hệ tương đương trên $M$ có vô hạn lớp, tất cả đều vô hạn, và cho $\varphi(x, y)$ là $x \mathrel{E} y$. Mô tả $S_\varphi(A)$ với $A \subseteq M$. Với những tập vô hạn $A$ nào thì $S_\varphi(A)$ hữu hạn?
:::

::: exercise exr:stbl-half-graph {level=1}
Viết bảng của nửa đồ thị với các hàng $a_1, a_2, a_3$ và các cột $b_1, b_2, b_3$. Sau đó tìm ba điểm và ba đường thẳng $x_2 = y_1 x_1 + y_2$ trong $\mathbb{Q}^2$ có bảng này.
:::

::: exercise exr:stbl-two-equations {level=2}
Trong một tập vô hạn, bậc thang dài nhất của $x = y$ có độ dài $2$. Tìm các bậc thang dài nhất của công thức $x_1 = y_1 \vee x_2 = y_2$. *Gợi ý.* Một bậc thang dùng hữu hạn phần tử. Lấy chúng là các số hữu tỉ và viết công thức thành một phương trình.
:::

::: exercise exr:stbl-parameters {level=2}
1. Trong $(\mathbb{Q}, <)$, cho $\varphi(x, y, z)$ là $x = y \wedge y < z$. Chỉ ra rằng $\varphi$ ổn định với đối tượng $x$ và tham số $(y, z)$, và rằng nó có tính chất thứ tự với đối tượng $(x, y)$ và tham số $z$.
2. Tìm một công thức $\psi(x, (y, z))$ trong $(\mathbb{Q}, <)$ có tính chất thứ tự sao cho $\psi(x, y, c)$ ổn định với mỗi $c \in \mathbb{Q}$ cố định.
:::

::: exercise exr:stbl-omega-stable {level=2}
Không dùng @thm:stbl-stable-theories, chỉ ra rằng trong một lý thuyết ω-ổn định mỗi công thức đều ổn định. *Gợi ý.* Dùng @lem:stbl-staircases với thứ tự $(\mathbb{R}, <)$.
:::

::: exercise exr:stbl-dense-types {level=2}
Những kiểu nào trong $S_1(\mathbb{Q})$ định nghĩa được trong $(\mathbb{Q}, <)$? Nêu $d_p(x < y)$ cho mỗi kiểu trong số đó.
:::

::: exercise exr:stbl-each-order {level=2}
Cho $T$ ổn định, và cho $(c_i)_{i \in I}$ là một dãy vô hạn trong một mô hình, không phân biệt được trên $A$. Chỉ ra rằng dãy này không phân biệt được trên $A$ theo mọi thứ tự. *Gợi ý.* Nếu không thể đổi chỗ hai vị trí kề nhau trong một công thức, hãy dùng các $c_i$ ở vị trí chẵn làm đối tượng và các $c_i$ ở vị trí lẻ làm tham số.
:::

::: exercise exr:stbl-interval {level=2}
Cho $T$ là lý thuyết các thứ tự tuyến tính trù mật không có điểm đầu mút, $A$ là một tập nhỏ và $c < b$ trong $\mathbb{U}$.

1. Chỉ ra rằng $x < b$ không chia trên tập nào.
2. Chỉ ra rằng $c < x < b$ chia trên $A$ khi và chỉ khi không có phần tử $e$ nào của $A$ thỏa mãn $c \leq e \leq b$.
:::

::: exercise exr:stbl-vectors {level=2}
Cho $T$ là lý thuyết các không gian vectơ vô hạn trên một trường $K$, cho $M$ là một mô hình, và cho $a$ và $b$ là các bộ. Với một không gian con $W$, cho $\dim(a / W)$ là số chiều của $(W + \langle a \rangle) / W$, trong đó $\langle a \rangle$ là bao tuyến tính của các thành phần. Chỉ ra rằng $a \mathrel{\perp\!\!\!\perp}_M b$ khi và chỉ khi $\dim(a / M + \langle b \rangle) = \dim(a / M)$.
:::

::: exercise exr:stbl-integers {level=3}
Cho $\mathcal{L}'$ có các ký hiệu $+$, $-$, $0$, $1$ và một quan hệ một ngôi $D_m$ cho mỗi $m \geq 1$, trong đó $D_m(x)$ nói rằng $m$ là ước của $x$. Cho $T'$ là lý thuyết của $\mathbb{Z}$ trong $\mathcal{L}'$.

1. Chỉ ra rằng $T'$ khử được lượng từ. *Gợi ý.* Dùng @thm:qelm-test. Nếu công thức chứa $k x = a$ với $k \neq 0$, hãy nhân các literal khác với $k$. Trong trường hợp còn lại, hãy dùng số dư.
2. Chỉ ra rằng lý thuyết của $(\mathbb{Z}, +)$ ổn định.
3. Chỉ ra rằng $S_1(\emptyset)$ có $2^{\aleph_0}$ phần tử đối với lý thuyết của $(\mathbb{Z}, +)$. Với một tập đếm được $A$, tập $S_1(A)$ có bao nhiêu phần tử?
:::

::: exercise exr:stbl-half-lines {level=2}
Trong $(\mathbb{Q}, <)$, tìm số chiều VC của họ các nửa đường thẳng $\{x : x < b\}$ và của họ các khoảng $\{x : c < x < b\}$. Một số chiều VC hữu hạn có cho ta một cận của các bậc thang không?
:::

::: exercise exr:stbl-saturated {level=3}
Cho $T$ là một lý thuyết ổn định trong một ngôn ngữ đếm được, và đặt $\kappa = (2^{\aleph_0})^+$.

1. Chỉ ra rằng $\kappa^{\aleph_0} = \kappa$. *Gợi ý.* Một hàm từ $\mathbb{N}$ tới $\kappa$ bị chặn.
2. Chỉ ra rằng $T$ có một mô hình bão hòa cỡ $\kappa$. *Gợi ý.* Dùng một xích có độ dài $\kappa$.
:::

::: exercise exr:stbl-tree-height {level=3}
Cho $\varphi(x, y)$ là một quan hệ giữa hai tập.

1. Cho $p, q \geq 1$. Mỗi nút của một cây nhị phân đầy đủ có chiều cao $p + q - 1$ có màu đỏ hoặc màu xanh. Chỉ ra rằng có một cây con màu đỏ có chiều cao $p$ hoặc một cây con màu xanh có chiều cao $q$. Hai phần bên dưới một nút $s$ của cây con phải lần lượt nằm bên dưới $s0$ và $s1$ trong cây lớn.
2. Bằng quy nạp theo $n \geq 1$, chỉ ra rằng một φ-cây có chiều cao $2^n - 1$ cho ta một bậc thang độ dài $n$. *Gợi ý.* Lấy một nghiệm $a$ ứng với một đường đi bắt đầu bằng “không”, và tô màu các nút $b_s$ trong nửa này theo việc $\varphi(a, b_s)$ đúng hay sai.
:::

::: exercise exr:stbl-ordered-tuples {level=2}
Cho $\mathfrak{M} \models T$. Giả sử một công thức $\rho(x, x', e)$ với một bộ tham số $e$ định nghĩa một thứ tự tuyến tính nghiêm ngặt trên một tập vô hạn $X$ nào đó gồm các bộ trong $M$. Tập $X$ không nhất thiết định nghĩa được. Chỉ ra rằng $T$ không ổn định. Ngược lại, giả sử $T$ không ổn định. Tìm một công thức như vậy, không có tham số, trong một mô hình nào đó của $T$.
:::

::: exercise exr:stbl-dividing-line {level=4}
Cho $\varphi(x, y)$ có tính chất thứ tự và không có tính chất độc lập. Bốn bước sau chỉ ra rằng $T$ có tính chất thứ tự chặt.

1. Lấy một dãy không phân biệt được gồm các bộ $a_i b_i$ với $i \in \mathbb{Q}$ sao cho $\varphi(a_i, b_j)$ đúng khi và chỉ khi $i < j$. Với $S \subseteq \{1, \dots, n\}$, cho $\Psi_S(y)$ nói rằng $\varphi(a_i, y)$ đúng với $i \in S$ và sai với các $i \leq n$ khác. Chỉ ra rằng với một $n$ và một $S$ nào đó, công thức $\Psi_S$ không có nghiệm, và $\Psi_S$ có một nghiệm nếu $S = \{1, \dots, m\}$ với $0 \leq m \leq n$.
2. Tìm $S$ và $r$ với $r \notin S$ và $r + 1 \in S$ sao cho $\Psi_S$ không có nghiệm, nhưng $\Psi_{S'}$ có một nghiệm, trong đó $S'$ chứa $r$ thay cho $r + 1$.
3. Cho $\theta(y)$ là phần của $\Psi_S$ không có $a_r$ và $a_{r+1}$. Với một số hữu tỉ $s$ thỏa mãn $r \leq s \leq r + 1$, cho $D_s$ là tập mà $\theta(y) \wedge \varphi(a_s, y)$ định nghĩa. Chỉ ra rằng $D_t \subsetneq D_s$ với $s < t$.
4. Viết ra một công thức có tính chất thứ tự chặt.
:::

::: exercise exr:stbl-lean {level=2 lean=true}
Hãy định nghĩa trong Lean điều kiện nói rằng một quan hệ `r : α → β → Prop` có một bậc thang độ dài `n`, với `Fin n` cho các chỉ số. Với định nghĩa này, chứng minh phần 1 và phần 2 của @prop:stbl-boolean. *Gợi ý.* Hàm `Fin.rev` đảo ngược thứ tự.
:::

## Cùng trao đổi

- Một người bạn nói: “Một lý thuyết ổn định nếu không có công thức nào định nghĩa một thứ tự tuyến tính trên mô hình.” Ví dụ nào của chương này trả lời câu nói ấy?
- *Giảng lại.* Giải thích bằng các điểm và các đường thẳng vì sao một bảng liên thuộc không có bậc thang nào gồm bốn bậc.
- So sánh kiểu thừa kế và kiểu đối thừa kế của kiểu các phần tử lớn hơn mọi số hữu tỉ. Bạn sẽ gọi kiểu nào trong hai kiểu ấy là độc lập với $b$, và vì sao không có sự lựa chọn như vậy trong một lý thuyết ổn định?
