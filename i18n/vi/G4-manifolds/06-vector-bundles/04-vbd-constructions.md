---
title: Phân thớ mới từ phân thớ cũ
source: content/G4-manifolds/06-vector-bundles/04-vbd-constructions.md
source_hash: "bd7c1f0a"
translator: agent
reviewed_by: ""
---

Đại số tuyến tính tạo ra các không gian vectơ mới từ các không gian cũ: tổng, đối ngẫu, tích tensor và không gian các ánh xạ tuyến tính. Mỗi phép toán này cũng áp dụng được cho phân thớ, theo từng thớ. Cách làm luôn như nhau. Ta áp dụng phép toán cho từng thớ và cho các hàm chuyển, và @thm:vbd-cocycle cho cấu trúc trơn.

## Phân thớ con

Hãy bắt đầu với một hình ảnh. Trên $S^2$, phân thớ tầm thường $S^2 \times \mathbb{R}^3$ có thớ $\mathbb{R}^3$ tại mỗi điểm $p$. Mặt phẳng tiếp xúc $T_pS^2 = p^\perp$ là một mặt phẳng trong thớ này, và đường thẳng pháp $\mathbb{R}p$ là một đường thẳng trong thớ đó. Cả hai họ không gian con đều thay đổi trơn theo $p$.

Một phân thớ con của một phân thớ vectơ $E \to M$ hạng $k$ là một tập con $D \subseteq E$ sao cho mỗi $D_p = D \cap E_p$ là một không gian con tuyến tính có số chiều $m$. Ta còn đòi hỏi mỗi điểm của $M$ có một lân cận $U$ cùng các lát cắt trơn $s_1, \dots, s_m$ trên $U$ tạo thành một cơ sở của $D_p$ tại mỗi $p \in U$. Bản thân một phân thớ con là một phân thớ vectơ hạng $m$. Để thấy điều này, ta bổ sung $s_1(p_0), \dots, s_m(p_0)$ thành một cơ sở của $E_{p_0}$ bằng các vectơ cố định của một khung địa phương của $E$. Họ đã bổ sung vẫn là một cơ sở ở gần $p_0$, vì một định thức khác không tại $p_0$ thì vẫn khác không ở gần đó. Theo @thm:vbd-frame-trivial, họ này cho một tầm thường hóa địa phương của $E$ biến $D$ thành $U \times (\mathbb{R}^m \times \{0\})$. Khi đó $TS^2$ là một phân thớ con của $S^2 \times \mathbb{R}^3$, và phân thớ đường thẳng $\{ (p, cp) \}$ cũng vậy.

Trong ví dụ trên, phần bù của $T_pS^2$ là phần bù trực giao của nó trong $\mathbb{R}^3$. Mỗi phân thớ vectơ đều có những tích trong làm được việc này. Một mêtric phân thớ trên $E$ là một tích trong trên mỗi thớ $E_p$ sao cho $\langle s, t \rangle$ là một hàm trơn với mọi lát cắt trơn $s$ và $t$. Để dựng một mêtric như vậy, ta lấy các tầm thường hóa địa phương $\Phi_\alpha$ trên một phủ $(U_\alpha)$, và một phân hoạch đơn vị trơn $(\psi_\alpha)$ với $\operatorname{supp}\psi_\alpha \subseteq U_\alpha$ (@thm:pou-partition-exists). Đặt
$$ \langle v, w \rangle = \sum_\alpha \psi_\alpha(p) \, \mathrm{pr}_2\Phi_\alpha(v) \cdot \mathrm{pr}_2\Phi_\alpha(w) , \qquad v, w \in E_p , $$ {#eq:vbd-bundle-metric}
với tích vô hướng của $\mathbb{R}^k$. Mỗi số hạng là một dạng song tuyến tính đối xứng không âm, và có ít nhất một số hạng xác định dương, nên tổng là một tích trong. Nếu $D$ là một phân thớ con, ta chọn gần $p_0$ một khung địa phương của $E$ có $m$ lát cắt đầu tiên sinh ra $D$, như trên, rồi áp dụng quá trình Gram-Schmidt cho khung đó. Kết quả là một khung địa phương có $k - m$ lát cắt cuối cùng sinh ra phần bù trực giao $D^\perp$. Vậy $D^\perp$ là một phân thớ con, và $E \cong D \oplus D^\perp$ theo nghĩa của định nghĩa tiếp theo.

## Tổng Whitney

::: definition def:vbd-whitney-sum (Tổng Whitney)
Cho $E$ và $F$ là các phân thớ vectơ trên $M$ có hạng $k$ và $l$. **Tổng Whitney** $E \oplus F$ của chúng là phân thớ có thớ $E_p \oplus F_p$ tại $p$. Nếu $E$ và $F$ có các hàm chuyển $g_{\alpha\beta}$ và $h_{\alpha\beta}$ trên cùng một phủ thì $E \oplus F$ là phân thớ hạng $k + l$ với các hàm chuyển
$$ \begin{pmatrix} g_{\alpha\beta} & 0 \\ 0 & h_{\alpha\beta} \end{pmatrix} . $$ {#eq:vbd-sum-transition}
:::

Các ma trận khối thỏa @eq:vbd-cocycle vì mỗi khối thỏa nó, nên @thm:vbd-cocycle áp dụng được. Ta luôn có thể dùng cùng một phủ cho cả hai phân thớ: lấy các giao $U_\alpha \cap V_\beta$ của hai phủ. Các tầm thường hóa $\Phi_\alpha \oplus \Psi_\alpha$ đồng nhất $E_p \oplus F_p$ với $\mathbb{R}^k \times \mathbb{R}^l$, và các hàm chuyển của chúng là @eq:vbd-sum-transition. Tên gọi này nhắc đến Whitney, người mở đầu việc nghiên cứu các phân thớ cầu năm 1935.

::: example ex:vbd-sum-tangent-normal (Tiếp xúc cộng pháp)
Cho $\nu$ là phân thớ đường thẳng con $\{ (p, cp) : p \in S^2, c \in \mathbb{R} \}$ của $S^2 \times \mathbb{R}^3$. Mỗi thớ $\mathbb{R}^3$ là tổng trực giao $T_pS^2 \oplus \mathbb{R}p$. Vậy $S^2 \times \mathbb{R}^3$ là tổng Whitney của $TS^2$ và $\nu$. Phân thớ đường thẳng $\nu$ tầm thường, với khung toàn cục $p \mapsto (p, p)$.
:::

Điều bất ngờ là kết quả sau. Một phân thớ không tầm thường có thể trở thành tầm thường khi ta cộng thêm vào nó một phân thớ tầm thường.

::: proposition prop:vbd-ts2-sum (Phân thớ tiếp xúc của S^2 cộng một đường thẳng)
Ánh xạ
$$ TS^2 \oplus \varepsilon^1 \to S^2 \times \mathbb{R}^3 , \qquad (p, v, c) \mapsto (p, \, v + cp) $$ {#eq:vbd-ts2-sum}
là một đẳng cấu của các phân thớ vectơ. Vậy $TS^2 \oplus \varepsilon^1$ tầm thường, nhưng $TS^2$ thì không.
:::

::: proof
Ánh xạ này trơn và tuyến tính trên mỗi thớ. Trên thớ phía trên $p$, nó biến $T_pS^2 \oplus \mathbb{R}$ vào $\mathbb{R}^3$. Nó là đơn ánh: nếu $v + cp = 0$ với $v \perp p$ thì $c = \langle v + cp, p \rangle = 0$ và $v = 0$. Cả hai không gian đều có số chiều $3$, nên nó là một đẳng cấu, và @lem:vbd-fibrewise-iso kết thúc chứng minh. Khẳng định thứ hai là @thm:vbd-ts2-nontrivial.
:::

@fig:vbd-whitney-sum minh họa đẳng cấu này tại một vài điểm. Một phân thớ $E$ sao cho $E \oplus \varepsilon^m$ tầm thường với một $m$ nào đó được gọi là tầm thường ổn định. Vậy hạng của một phân thớ và lớp ổn định của nó không đủ để xác định phân thớ đó sai khác một đẳng cấu. Cùng ánh xạ đó cho thấy $TS^n \oplus \varepsilon^1$ tầm thường với mọi $n$ (@exr:vbd-tsn-sum).

::: figure fig:vbd-whitney-sum {fig=g4-vbd-whitney-sum width=1.0}
Đẳng cấu @eq:vbd-ts2-sum. (a) Tại sáu điểm $p$ của $S^2$, một vectơ tiếp xúc $v$ (xanh lam) và vectơ pháp tuyến $cp$ (cam) của $\varepsilon^1$. (b) Tổng $v + cp$ của chúng là một vectơ của $\mathbb{R}^3$, vẽ từ gốc tọa độ. Mỗi vectơ của $\mathbb{R}^3$ đến từ đúng một cặp $(v, c)$.
:::

## Đối ngẫu, tích tensor và Hom

Cho $E$ và $F$ có các hàm chuyển $g_{\alpha\beta}$ và $h_{\alpha\beta}$ trên cùng một phủ. Trong thớ $E_p^*$, tầm thường hóa $\Phi_\alpha$ cho cơ sở đối ngẫu. Một phép đổi cơ sở bằng ma trận $g$ làm các tọa độ đối ngẫu thay đổi theo $(g^{-1})^{\mathsf T}$, như với [[dual-space|các không gian đối ngẫu]]. Vậy:

1. Phân thớ đối ngẫu $E^*$ có các thớ $E_p^*$ và các hàm chuyển $(g_{\alpha\beta}^{-1})^{\mathsf T}$.
2. Tích tensor $E \otimes F$ có các thớ $E_p \otimes F_p$, [[tensor-product|tích tensor]] của các thớ, và các hàm chuyển $g_{\alpha\beta} \otimes h_{\alpha\beta}$, các tích Kronecker.
3. Phân thớ $\mathrm{Hom}(E, F)$ có các thớ $\mathrm{Hom}(E_p, F_p)$, và các hàm chuyển của nó biến một ma trận cỡ $l \times k$ là $A$ thành $h_{\alpha\beta} A g_{\alpha\beta}^{-1}$.

Mỗi họ này là một đối chu trình, vì phép toán tương thích với phép nhân: $(g g')^{-1 \mathsf T} = g^{-1 \mathsf T} g'^{-1 \mathsf T}$, và $(g \otimes h)(g' \otimes h') = gg' \otimes hh'$. Phân thớ đối tiếp xúc là đối ngẫu của phân thớ tiếp xúc: $T^*M = (TM)^*$. Với các hàm chuyển @eq:tgt-change-components của $TM$, quy tắc $(g^{-1})^{\mathsf T}$ cho phép đổi các thành phần của một đối vectơ. Đẳng cấu quen thuộc $V^* \otimes W \to \mathrm{Hom}(V, W)$, $\lambda \otimes w \mapsto \lambda(\cdot) w$, không phụ thuộc vào cơ sở, nên nó cho một đẳng cấu $E^* \otimes F \cong \mathrm{Hom}(E, F)$. Một lát cắt của $\mathrm{Hom}(E, F)$ là một đồng cấu phân thớ $E \to F$ trên ánh xạ đồng nhất. Chương 7 dùng các cách dựng này để xây dựng các phân thớ tensor của $M$.

Với các phân thớ đường thẳng, các hàm chuyển là các số khác không, và chúng giao hoán với nhau. Khi đó $L \otimes L'$ có các hàm chuyển $g_{\alpha\beta} h_{\alpha\beta}$, và $L^*$ có các hàm chuyển $1/g_{\alpha\beta}$. Với dải Möbius, $g_{12} = \pm 1$, nên $E_1 \otimes E_1$ có hàm chuyển $1$ và tầm thường (@exr:vbd-line-bundles).

## Kéo lùi

Một ánh xạ trơn $f \colon N \to M$ cho phép ta chuyển một phân thớ trên $M$ ngược về $N$. Thớ tại $q \in N$ là thớ của $E$ tại $f(q)$.

::: definition def:vbd-pullback (Phân thớ kéo lùi)
Cho $\pi \colon E \to M$ là một phân thớ vectơ hạng $k$, và $f \colon N \to M$ là một ánh xạ trơn. **Phân thớ kéo lùi** là
$$ f^*E = \{ (q, v) \in N \times E : f(q) = \pi(v) \} , \qquad (q, v) \mapsto q , $$ {#eq:vbd-pullback}
với thớ $(f^*E)_q = \{ q \} \times E_{f(q)}$. Nếu $E$ có các hàm chuyển $g_{\alpha\beta}$ trên phủ $(U_\alpha)$ thì $f^*E$ có các hàm chuyển $g_{\alpha\beta} \circ f$ trên phủ $(f^{-1}(U_\alpha))$.
:::

Các tầm thường hóa địa phương là $(q, v) \mapsto (q, \mathrm{pr}_2 \Phi_\alpha(v))$ trên $f^{-1}(U_\alpha)$, và các hàm chuyển của chúng là $g_{\alpha\beta}(f(q))$. Các hàm này tạo thành một đối chu trình, nên @thm:vbd-cocycle cho cấu trúc trơn. Ánh xạ $(q, v) \mapsto v$ là một đồng cấu phân thớ $f^*E \to E$ trên $f$, và nó là một đẳng cấu trên mỗi thớ.

::: example ex:vbd-pullback-examples (Ba phân thớ kéo lùi)
1. Nếu $f$ là một ánh xạ hằng với giá trị $p_0$ thì $f^*E = N \times E_{p_0}$ tầm thường.
2. Nếu $S \subseteq M$ là một đa tạp con và $\iota$ là phép bao hàm của nó thì $\iota^*E$ là thu hẹp $E|_S = \pi^{-1}(S)$. Chẳng hạn, $TM|_S$ có thớ $T_pM$ tại $p \in S$, và thớ này chứa $T_pS$.
3. Cho $f \colon S^1 \to S^1$ là $f(z) = z^2$. Khi đó $f^*E_1$ tầm thường: đi một vòng quanh đường tròn nguồn là đi hai vòng quanh đường tròn đích, và hai lần lật triệt tiêu nhau (@exr:vbd-pullback-double).
:::

Với hai ánh xạ $g \colon P \to N$ và $f \colon N \to M$ ta có $(f \circ g)^*E \cong g^*(f^*E)$, vì cả hai đều có thớ $E_{f(g(x))}$ tại $x$. Phép kéo lùi cũng tương thích với các cách dựng ở trên: $f^*(E \oplus F) \cong f^*E \oplus f^*F$, và tương tự cho đối ngẫu và tích tensor.

::: check chk:vbd-constructions
1. Với các hạng $k$ và $l$, hạng của $E \oplus F$, $E^*$, $E \otimes F$ và $\mathrm{Hom}(E, F)$ là bao nhiêu?
2. Viết hàm chuyển của $E_1 \oplus E_0$ trên cung dưới $B$, với đối chu trình của @prop:vbd-mobius.
3. Tìm vectơ $(v, c)$ của $T_pS^2 \oplus \mathbb{R}$ mà @eq:vbd-ts2-sum biến thành $(p, (1, 2, 2))$, với $p = (0, 0, 1)$.
:::
