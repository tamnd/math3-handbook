---
title: Tiền bó và hàm tử biểu diễn được
source: content/F6-category-theory/04-yoneda/02-yon-representable.md
source_hash: "e52eb655"
translator: agent
reviewed_by: ""
---

Hàm tử $\operatorname{Hom}(-, X)$ là một hàm tử $\mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ trong số rất nhiều hàm tử như vậy. Mục này đặt tên cho loại tổng quát đó, và tách riêng các hàm tử đẳng cấu với một hàm tử Hom. Nhiều phép dựng quen thuộc thuộc loại thứ hai này.

## Tiền bó

::: definition def:yon-presheaf (Tiền bó)
Cho $\mathcal{C}$ là một phạm trù. Một **tiền bó** trên $\mathcal{C}$ là một hàm tử $F \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$. Một cấu xạ giữa các tiền bó là một phép biến đổi tự nhiên. Với một phạm trù nhỏ $\mathcal{C}$, các tiền bó trên $\mathcal{C}$ tạo thành phạm trù hàm tử $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ (@def:fnt-functor-category).
:::

::: lean def:yon-presheaf
:::

Vậy một tiền bó cho một tập $F(X)$ với mỗi vật $X$, và với mỗi $f \colon Y \to X$ cho một ánh xạ $F(f) \colon F(X) \to F(Y)$ theo chiều ngược lại, với $F(1_X) = 1_{F(X)}$ và $F(g \circ f) = F(f) \circ F(g)$. Một phần tử của $F(X)$ được gọi là một phần tử của $F$ tại $X$. Một phép biến đổi tự nhiên $\alpha \colon F \Rightarrow G$ có một ánh xạ $\alpha_X \colon F(X) \to G(X)$ với mỗi $X$, và hình vuông của nó ứng với $f \colon Y \to X$ có dạng $\alpha_Y \circ F(f) = G(f) \circ \alpha_X$. Ta viết $\operatorname{Nat}(F, G)$ cho lớp các phép biến đổi tự nhiên từ $F$ đến $G$. Nó là một tập khi $\mathcal{C}$ nhỏ.

::: example ex:yon-presheaves (Tiền bó)
1. *Hàm tử Hom.* Với mỗi vật $X$ của một phạm trù nhỏ địa phương, $\operatorname{Hom}(-, X)$ là một tiền bó, với $\operatorname{Hom}(f, X) \colon h \mapsto h \circ f$ (@def:fnt-hom-functors).
2. *Tập con và tập mở.* Hàm tử tập lũy thừa phản biến $\mathcal{P} \colon \mathsf{Set}^{\mathrm{op}} \to \mathsf{Set}$ gửi $f$ đến $T \mapsto f^{-1}(T)$ (@ex:fnt-contravariant). Tương tự, $X \mapsto \mathcal{T}_X$, tập các tập mở của một không gian $X$, là một tiền bó $\mathcal{T}$ trên $\mathsf{Top}$, vì nghịch ảnh của một tập mở qua một ánh xạ liên tục là mở. Không gian đối ngẫu $V \mapsto V^{*}$, xem như một tập, là một tiền bó trên $\mathsf{Vect}_K$.
3. *Tác động phải.* Một tiền bó trên $\mathsf{B}G$ là một tập $X = F(\ast)$ cùng các ánh xạ $F(g)$ sao cho $F(g h) = F(h) \circ F(g)$. Với $x \cdot g = F(g)(x)$, điều này trở thành $x \cdot (g h) = (x \cdot g) \cdot h$ và $x \cdot 1 = x$, tức một tác động phải của $G$ lên $X$. Tiền bó $\operatorname{Hom}(-, \ast)$ là $G$ tác động lên chính nó bằng phép nhân phải, $h \cdot g = h g$.
4. *Đồ thị.* Một tiền bó trên cặp song song của @ex:cat-finite, với $u, v \colon 0 \to 1$, là hai tập $F(0)$ và $F(1)$ cùng hai ánh xạ $F(u), F(v) \colon F(1) \to F(0)$. Gọi $F(0)$ là tập các đỉnh và $F(1)$ là tập các cạnh. Cạnh $e$ đi từ đỉnh $F(u)(e)$ đến đỉnh $F(v)(e)$. Vậy một tiền bó là một đồ thị có hướng, trong đó cho phép có khuyên và nhiều cạnh giữa hai đỉnh. Một cấu xạ giữa các tiền bó là một ánh xạ giữa các đỉnh và một ánh xạ giữa các cạnh giữ nguyên các đầu mút của mỗi cạnh.
5. *Thu hẹp.* Cho $X$ là một không gian, và sắp thứ tự các tập mở của nó theo quan hệ bao hàm. Tiền bó $U \mapsto C(U, \mathbb{R})$ gửi $V \subseteq U$ đến phép thu hẹp hàm $C(U, \mathbb{R}) \to C(V, \mathbb{R})$. Tên gọi tiền bó xuất phát từ trường hợp này, được nghiên cứu ở Chương 12.
:::

## Hàm tử biểu diễn được

::: definition def:yon-representable (Hàm tử biểu diễn được)
Cho $\mathcal{C}$ là một phạm trù nhỏ địa phương. Một tiền bó $F$ trên $\mathcal{C}$ là **biểu diễn được** khi có một vật $A$ và một đẳng cấu tự nhiên $\alpha \colon \operatorname{Hom}(-, A) \Rightarrow F$. Cặp $(A, \alpha)$ là một phép biểu diễn của $F$, và ta nói $A$ biểu diễn $F$. Tương tự, một hàm tử $G \colon \mathcal{C} \to \mathsf{Set}$ là biểu diễn được khi nó đẳng cấu tự nhiên với $\operatorname{Hom}(A, -)$ với một vật $A$ nào đó.
:::

::: lean def:yon-representable
:::

Các hàm tử Hom là biểu diễn được, với $\alpha$ là phép biến đổi đồng nhất. Ví dụ thú vị đầu tiên là tập lũy thừa.

::: proposition prop:yon-power-set (Tập lũy thừa là biểu diễn được)
Hàm tử tập lũy thừa phản biến $\mathcal{P} \colon \mathsf{Set}^{\mathrm{op}} \to \mathsf{Set}$ được biểu diễn bởi $\{0, 1\}$. Các ánh xạ $\alpha_X \colon \operatorname{Hom}(X, \{0, 1\}) \to \mathcal{P}(X)$, $\chi \mapsto \chi^{-1}(1)$, tạo thành một đẳng cấu tự nhiên.
:::

::: proof
Mỗi $\alpha_X$ là một song ánh. Ánh xạ ngược của nó gửi một tập con $S$ đến hàm chỉ thị của nó, hàm này bằng $1$ trên $S$ và bằng $0$ ngoài $S$. Về tính tự nhiên, cho $f \colon Y \to X$ và $\chi \colon X \to \{0, 1\}$. Khi đó
$$ \alpha_Y(\chi \circ f) = (\chi \circ f)^{-1}(1) = f^{-1}(\chi^{-1}(1)) = \mathcal{P}(f)(\alpha_X(\chi)) . $$
Vậy hình vuông của $f$ giao hoán, và $\alpha$ là một đẳng cấu tự nhiên (@def:fnt-natural-iso).
:::

::: lean prop:yon-power-set
:::

@fig:yon-representable vẽ song ánh này cho một tập có ba phần tử. Chứng minh đó cũng đúng cho các không gian, với một thay đổi: tập hai điểm cần một tôpô sao cho $\chi$ liên tục đúng khi $\chi^{-1}(1)$ mở. Không gian Sierpiński $S = \{0, 1\}$, với các tập mở $\varnothing$, $\{1\}$ và $S$ (G1, @ex:tsp-five), chính là không gian này.

::: figure fig:yon-representable {fig=f6-yon-representable width=0.85}
Song ánh của @prop:yon-power-set với $X = \{1, 2, 3\}$. Bên trái: tám tập con của $X$, sắp thứ tự theo quan hệ bao hàm. Bên phải: tám ánh xạ $\chi \colon X \to \{0, 1\}$, mỗi ánh xạ được viết thành xâu $\chi(1)\chi(2)\chi(3)$, đặt tại vị trí của tập con $\chi^{-1}(1)$. Chương trình kiểm tra rằng $\chi \mapsto \chi^{-1}(1)$ là một song ánh, và rằng nó tự nhiên: với mọi ánh xạ $f$ giữa các tập có nhiều nhất ba phần tử, $(\chi \circ f)^{-1}(1) = f^{-1}(\chi^{-1}(1))$.
:::

::: proposition prop:yon-sierpinski (Tập mở là ánh xạ đến không gian Sierpiński)
Tiền bó $\mathcal{T}$ các tập mở trên $\mathsf{Top}$ được biểu diễn bởi không gian Sierpiński $S$. Các ánh xạ $\operatorname{Hom}(X, S) \to \mathcal{T}_X$, $\chi \mapsto \chi^{-1}(1)$, tạo thành một đẳng cấu tự nhiên.
:::

::: proof
Cho $\chi \colon X \to S$ là một ánh xạ bất kỳ. Nghịch ảnh của các tập mở $\varnothing$ và $S$ là $\varnothing$ và $X$, đều là tập mở. Vậy $\chi$ liên tục đúng khi $\chi^{-1}(1)$ mở. Do đó $\chi \mapsto \chi^{-1}(1)$ là một song ánh từ các ánh xạ liên tục $X \to S$ đến các tập mở của $X$, với ánh xạ ngược gửi $U$ đến hàm chỉ thị của nó. Tính tự nhiên chính là phép tính trong chứng minh của @prop:yon-power-set.
:::

::: lean prop:yon-sierpinski
:::

@fig:yon-sierpinski cho thấy một không gian có ba điểm và một tập mở của nó dưới dạng một ánh xạ đến $S$.

::: figure fig:yon-sierpinski {fig=f6-yon-sierpinski width=0.8}
Bên trái: không gian $X = \{a, b, c\}$ với các tập mở $\varnothing$, $\{a\}$, $\{a, b\}$ và $X$, vẽ thành các hộp lồng nhau. Bên phải: không gian Sierpiński $S$, với điểm mở duy nhất $1$ của nó. Tập mở $U = \{a, b\}$ là ánh xạ $\chi_U$ với $\chi_U(a) = \chi_U(b) = 1$ và $\chi_U(c) = 0$, tô bằng màu nhấn. Chương trình liệt kê $29$ tôpô trên một tập có ba phần tử, và với mỗi tôpô kiểm tra rằng các ánh xạ liên tục đến $S$ và các tập mở khớp nhau qua $\chi \mapsto \chi^{-1}(1)$.
:::

Hàm tử biểu diễn được phổ biến trong các hàm tử hiệp biến cũng như trong các tiền bó. Trong ví dụ tiếp theo, các mục 1 đến 3 là các hàm tử hiệp biến, còn mục 4 là một tiền bó.

::: example ex:yon-representable (Hàm tử biểu diễn được)
1. *Nhóm.* Hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$ được biểu diễn bởi $\mathbb{Z}$. Ánh xạ $\operatorname{Hom}(\mathbb{Z}, G) \to U(G)$, $\varphi \mapsto \varphi(1)$, là một song ánh, vì một đồng cấu $\varphi$ được xác định bởi $\varphi(1)$, và mỗi $g \in G$ cho $n \mapsto g^n$. Nó tự nhiên, vì $\psi(\varphi(1)) = (\psi \circ \varphi)(1)$ với mỗi đồng cấu $\psi \colon G \to G'$.
2. *Vành.* Hàm tử quên $\mathsf{CRing} \to \mathsf{Set}$ được biểu diễn bởi $\mathbb{Z}[x]$, qua $\varphi \mapsto \varphi(x)$. Với một vành giao hoán $R$, có đúng một đồng cấu $\mathbb{Z} \to R$, và A4, @prop:pring-universal, mở rộng nó theo đúng một cách thành một đồng cấu với $x \mapsto r$, với mỗi $r \in R$.
3. *Không gian.* Hàm tử quên $\mathsf{Top} \to \mathsf{Set}$ được biểu diễn bởi không gian một điểm $\{\ast\}$, qua $f \mapsto f(\ast)$. Mọi ánh xạ từ một không gian một điểm đều liên tục.
4. *Dạng tuyến tính.* Không gian đối ngẫu, xem như một tiền bó các tập trên $\mathsf{Vect}_K$, là $\operatorname{Hom}(-, K)$, vì một dạng tuyến tính trên $V$ là một ánh xạ tuyến tính $V \to K$. Vậy $K$ biểu diễn nó, với $\alpha$ là phép biến đổi đồng nhất.
:::

Ví dụ tiếp theo cần một thương của một vành đa thức hai biến. Cho $\mathbb{Z}[x, x^{-1}]$ là vành $\mathbb{Z}[x, y]/(xy - 1)$, trong đó lớp của $y$ là một nghịch đảo của lớp của $x$.

::: proposition prop:yon-ring-units (Các phần tử khả nghịch là biểu diễn được)
Hàm tử $\mathsf{CRing} \to \mathsf{Set}$ gửi một vành $R$ đến tập $R^{\times}$ các phần tử khả nghịch của nó (A4, @def:rng-unit), và gửi một đồng cấu đến thu hẹp của nó, được biểu diễn bởi $\mathbb{Z}[x, x^{-1}]$. Song ánh gửi $\varphi$ đến $\varphi(x)$.
:::

::: proof
Một đồng cấu giữ $1$, nên nó biến một phần tử khả nghịch $a$ có nghịch đảo $b$ thành một phần tử khả nghịch $\varphi(a)$ có nghịch đảo $\varphi(b)$. Vậy hàm tử được xác định tốt. Theo A4, @prop:rquo-universal, một đồng cấu $\mathbb{Z}[x, y]/(xy - 1) \to R$ cũng chính là một đồng cấu $\Phi \colon \mathbb{Z}[x, y] \to R$ có hạt nhân chứa $xy - 1$. Theo A4, @prop:pring-universal, áp dụng cho $\mathbb{Z}[x]$ rồi cho $\mathbb{Z}[x][y]$, một $\Phi$ như vậy cũng chính là một cặp $(a, b) = (\Phi(x), \Phi(y))$ trong $R$ với $ab = 1$. Một phần tử khả nghịch có đúng một nghịch đảo, nên các cặp này tương ứng với các phần tử khả nghịch $a$ của $R$. Song ánh này tự nhiên, vì một đồng cấu $R \to R'$ tác động lên $a$ theo cùng một cách ở cả hai phía.
:::

::: lean prop:yon-ring-units
:::

Trong mỗi ví dụ, phép biểu diễn được xác định bởi một phần tử. Với $\mathcal{P}$, đó là tập con $\{1\}$ của $\{0, 1\}$, ảnh của ánh xạ đồng nhất. Với $U$ trên các nhóm, đó là $1 \in \mathbb{Z}$, và với các phần tử khả nghịch, đó là $x$. Bổ đề Yoneda ở mục tiếp theo chỉ ra rằng điều này luôn xảy ra.

::: check chk:yon-representable
1. Chứng minh rằng tiền bó $X \mapsto \mathcal{P}(X) \times \mathcal{P}(X)$ trên $\mathsf{Set}$ được biểu diễn bởi một tập có bốn phần tử.
2. Trong đồ thị của một tiền bó trên cặp song song, các đỉnh và các cạnh của $\operatorname{Hom}(-, 0)$ và của $\operatorname{Hom}(-, 1)$ là gì?
3. Tập con nào của $\{0, 1\}$ tương ứng với ánh xạ đồng nhất của $\{0, 1\}$ qua @prop:yon-power-set? Tập mở nào của $S$ tương ứng với ánh xạ đồng nhất của $S$ qua @prop:yon-sierpinski?
:::
