---
title: Hàm tử phản biến
source: content/F6-category-theory/02-functors/02-fnt-contravariant.md
source_hash: "b5b0d15c"
translator: agent
reviewed_by: ""
---

Một số cách dựng đảo ngược chiều các mũi tên. Một ánh xạ tuyến tính $T \colon V \to W$ cho ánh xạ đối ngẫu $T' \colon W^{*} \to V^{*}$, đi từ đối ngẫu của đích đến đối ngẫu của nguồn. Một ánh xạ giữa các tập $f \colon X \to Y$ kéo một tập con của $Y$ về một tập con của $X$. Một quy tắc như vậy là một hàm tử đi ra từ phạm trù đối.

## Định nghĩa

::: definition def:fnt-contravariant (Hàm tử phản biến)
Một **hàm tử phản biến** từ $\mathcal{C}$ đến $\mathcal{D}$ là một hàm tử $F \colon \mathcal{C}^{\mathrm{op}} \to \mathcal{D}$.
:::

::: lean def:fnt-contravariant
:::

Viết cụ thể ra, một hàm tử phản biến gán cho mỗi vật $X$ một vật $F(X)$, và cho mỗi $f \colon X \to Y$ của $\mathcal{C}$ một cấu xạ $F(f) \colon F(Y) \to F(X)$, sao cho
$$ F(1_X) = 1_{F(X)} , \qquad F(g \circ f) = F(f) \circ F(g) . $$
Thứ tự của hợp thành bị đảo ngược, vì $g \circ f$ trong $\mathcal{C}$ là $f \circ g$ trong $\mathcal{C}^{\mathrm{op}}$. Một hàm tử theo nghĩa của @def:fnt-functor được gọi là hiệp biến khi ta muốn nhấn mạnh sự khác biệt này.

## Ví dụ

::: example ex:fnt-contravariant (Các hàm tử phản biến)
1. *Không gian đối ngẫu.* Biến một không gian vectơ $V$ trên $K$ thành không gian đối ngẫu $V^{*}$ của nó, và biến một ánh xạ tuyến tính $T \colon V \to W$ thành ánh xạ đối ngẫu $T' \colon W^{*} \to V^{*}$ của nó, $T'(\varphi) = \varphi \circ T$ (A2, @def:dual-map). Khi đó $(S \circ T)'(\varphi) = \varphi \circ S \circ T = T'(S'(\varphi))$, nên $(S \circ T)' = T' \circ S'$, và $1_V' = 1_{V^{*}}$. Đây là một hàm tử $\mathsf{Vect}_K^{\mathrm{op}} \to \mathsf{Vect}_K$.
2. *Nghịch ảnh.* Biến một tập $X$ thành $\mathcal{P}(X)$, và biến một ánh xạ $f \colon X \to Y$ thành ánh xạ $\mathcal{P}(Y) \to \mathcal{P}(X)$, $T \mapsto f^{-1}(T)$. Vì $(g \circ f)^{-1}(T) = f^{-1}(g^{-1}(T))$, đây là một hàm tử $\mathsf{Set}^{\mathrm{op}} \to \mathsf{Set}$, gọi là hàm tử tập lũy thừa phản biến.
3. *Tập mở.* Biến một không gian $X$ thành tập các tập mở của nó, sắp thứ tự theo quan hệ bao hàm. Một ánh xạ liên tục $f \colon X \to Y$ cho ánh xạ $U \mapsto f^{-1}(U)$ từ các tập mở của $Y$ đến các tập mở của $X$, và ánh xạ này đơn điệu. Đây là một hàm tử $\mathsf{Top}^{\mathrm{op}} \to \mathsf{Pos}$.
4. *Hàm trên một không gian.* Biến một không gian $X$ thành vành $C(X, \mathbb{R})$ các hàm liên tục $X \to \mathbb{R}$, với phép cộng và phép nhân theo từng điểm. Một ánh xạ liên tục $f \colon X \to Y$ cho ánh xạ $C(Y, \mathbb{R}) \to C(X, \mathbb{R})$, $\varphi \mapsto \varphi \circ f$. Nó là một đồng cấu vành, vì $(\varphi \psi) \circ f = (\varphi \circ f)(\psi \circ f)$. Đây là một hàm tử $\mathsf{Top}^{\mathrm{op}} \to \mathsf{CRing}$.
:::

Trong các cơ sở, ánh xạ đối ngẫu có ma trận chuyển vị. Vậy ý 1 nói rằng $(BA)^{\mathsf T} = A^{\mathsf T} B^{\mathsf T}$, điều mà A1 đã chứng minh bằng cách tính từng phần tử. @fig:fnt-dual vẽ sự đảo chiều này. @fig:fnt-power-set so sánh hai hàm tử tập lũy thừa trên cùng một ánh xạ: ảnh trực tiếp đi tới, còn nghịch ảnh đi lùi.

::: figure fig:fnt-dual {fig=f6-fnt-dual width=0.85}
Không gian đối ngẫu như một hàm tử đảo chiều mũi tên. Hàng trên: các ánh xạ tuyến tính $A \colon U \to V$ và $B \colon V \to W$. Hàng dưới: các ánh xạ đối ngẫu $A' \colon V^{*} \to U^{*}$ và $B' \colon W^{*} \to V^{*}$ của chúng, và $(BA)' = A' B'$. Chương trình kiểm tra tính chất định nghĩa $(A' \varphi)(u) = \varphi(Au)$ và luật $(BA)^{\mathsf T} = A^{\mathsf T} B^{\mathsf T}$ cho một ma trận $3 \times 2$ và một ma trận $2 \times 3$ trên $\mathbb{Q}$.
:::

::: figure fig:fnt-power-set {fig=f6-fnt-power-set width=0.9}
Hai hàm tử tập lũy thừa trên ánh xạ $f \colon \{1, 2, 3\} \to \{a, b\}$ với $f(1) = f(2) = a$ và $f(3) = b$. Ảnh trực tiếp biến $\{1, 2\}$ thành $\{a\}$, và nghịch ảnh biến $\{b\}$ thành $\{3\}$. Chương trình kiểm tra cả hai luật hàm tử cho mọi ánh xạ giữa các tập có nhiều nhất ba phần tử.
:::

Ảnh trực tiếp và nghịch ảnh khác nhau ở những gì chúng giữ nguyên. Nghịch ảnh giữ nguyên hợp, giao và phần bù, còn ảnh trực tiếp chỉ giữ nguyên hợp. Vậy $T \mapsto f^{-1}(T)$ là một đồng cấu đại số Boole, còn $S \mapsto f(S)$ thì không.

## Hàm tử Hom

Mỗi vật của một phạm trù nhỏ địa phương cho hai hàm tử đến $\mathsf{Set}$, mỗi loại một hàm tử.

::: definition def:fnt-hom-functors (Hàm tử Hom)
Cho $\mathcal{C}$ là một phạm trù nhỏ địa phương, và cho $X$ là một vật của $\mathcal{C}$.

1. **Hàm tử Hom** $\operatorname{Hom}(X, -) \colon \mathcal{C} \to \mathsf{Set}$ biến $Y$ thành $\operatorname{Hom}(X, Y)$, và biến $g \colon Y \to Y'$ thành ánh xạ $h \mapsto g \circ h$.
2. Hàm tử Hom $\operatorname{Hom}(-, X) \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ biến $Y$ thành $\operatorname{Hom}(Y, X)$, và biến $f \colon Y' \to Y$ thành ánh xạ $h \mapsto h \circ f$, từ $\operatorname{Hom}(Y, X)$ đến $\operatorname{Hom}(Y', X)$.
:::

::: lean def:fnt-hom-functors
:::

Các luật chính là tính kết hợp và các luật đơn vị của $\mathcal{C}$: $(g' \circ g) \circ h = g' \circ (g \circ h)$ và $1 \circ h = h$. Dấu gạch ngang đánh dấu vị trí của biến.

Các hàm tử Hom cho lại những hàm tử quen thuộc. Trong $\mathsf{Set}$, $\operatorname{Hom}(\{\ast\}, Y)$ tương ứng song ánh với $Y$, và $\operatorname{Hom}(Y, \{0, 1\})$ tương ứng song ánh với $\mathcal{P}(Y)$, qua hàm chỉ thị của một tập con. Qua song ánh thứ hai, $h \mapsto h \circ f$ là nghịch ảnh. Trong $\mathsf{Vect}_K$, $\operatorname{Hom}(V, K)$ là không gian đối ngẫu và $h \mapsto h \circ T$ là ánh xạ đối ngẫu. Trong $\mathsf{Grp}$, $\operatorname{Hom}(\mathbb{Z}, G)$ tương ứng song ánh với $G$, vì một đồng cấu từ $\mathbb{Z}$ được xác định bởi ảnh của $1$. Vậy không gian đối ngẫu, nghịch ảnh và tập nền đều là các hàm tử Hom trá hình. Chương 4 nghiên cứu các hàm tử đẳng cấu với một hàm tử Hom.

::: check chk:fnt-contravariant
1. Cho $T \colon \mathbb{R}^2 \to \mathbb{R}^2$ là phép quay một góc vuông. Ma trận của $T'$ trong cơ sở đối ngẫu là gì?
2. Cho $f \colon \mathbb{Z} \to \mathbb{Z}$, $n \mapsto 2n$. Hãy tính $f^{-1}$ của tập các bội của $3$, và ảnh trực tiếp của cùng tập đó.
3. Trong $\mathsf{Set}$, hãy mô tả $\operatorname{Hom}(\{0, 1\}, Y)$ và ánh xạ $h \mapsto g \circ h$ với $g \colon Y \to Y'$.
:::
