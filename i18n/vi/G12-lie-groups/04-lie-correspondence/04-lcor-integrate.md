---
title: "Lấy tích phân một đồng cấu"
source: content/G12-lie-groups/04-lie-correspondence/04-lcor-integrate.md
source_hash: "e96481fb"
translator: agent
reviewed_by: ""
---

Cho $G$ và $H$ là các nhóm Lie, và cho $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ là một đồng cấu giữa các đại số Lie của chúng. Ta tìm một đồng cấu $F \colon G \to H$ với $dF_e = \varphi$. Ý tưởng là tìm đồ thị của $F$. [[graph-of-function|Đồ thị]] của một đồng cấu là một nhóm con của $G \times H$, và Mục 4.2 tạo các nhóm con từ các đại số con. @fig:lcor-graph cho thấy hai ví dụ.

::: figure fig:lcor-graph {fig=g12-lcor-graph width=1.0}
Các đồ thị trong $\mathbb{R} \times U(1)$ và trong $U(1) \times U(1)$, với các góc được vẽ theo đơn vị là một vòng đầy đủ. (a) Đồ thị của $t \mapsto e^{2\pi ict}$ với $c = 3/2$ là một nhóm con $K$ có đúng một điểm trên mỗi $t \in \mathbb{R}$. (b) Trên đường tròn, cũng đại số con ấy cho một đường cong đóng có hai điểm trên mỗi $e^{2\pi it}$. Vậy nó không phải là đồ thị của một ánh xạ từ đường tròn.
:::

::: theorem thm:lcor-integrate (Tích phân của các đồng cấu) {lean="none: chứng minh cần định lý Frobenius về đa tạp tích phân, mà Mathlib không có"}
Cho $G$ là một nhóm Lie đơn liên và $H$ là một nhóm Lie, với các đại số Lie $\mathfrak{g}$ và $\mathfrak{h}$. Với mỗi đồng cấu $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ giữa các đại số Lie có đúng một đồng cấu $F \colon G \to H$ giữa các nhóm Lie với $dF_e = \varphi$.
:::

Bước đi từ $\varphi$ đến $F$ là phép lấy **tích phân của đồng cấu đại số Lie**. Ta nói rằng $\varphi$ tích phân được thành $F$, và $F$ là tích phân của $\varphi$.

::: proof
Nhóm $G$ liên thông, nên có nhiều nhất một $F$ (@thm:lgp-homomorphism).

Đại số Lie của $G \times H$ là $\mathfrak{g} \oplus \mathfrak{h}$ với móc @eq:gliea-product. Đồ thị $\mathfrak{k} = \{ (X, \varphi(X)) : X \in \mathfrak{g} \}$ là một đại số con, vì
$$ [(X, \varphi(X)), (Y, \varphi(Y))] = ([X, Y], [\varphi(X), \varphi(Y)]) = ([X, Y], \varphi([X, Y])) . $$
Cho $K$ là nhóm con Lie liên thông của $G \times H$ có đại số $\mathfrak{k}$ (@thm:lcor-subgroup). Hai phép chiếu thu hẹp thành các đồng cấu giữa các nhóm Lie $\pi_G \colon K \to G$ và $\pi_H \colon K \to H$, vì phép bao hàm của $K$ trơn. Vi phân của $\pi_G$ là $(X, \varphi(X)) \mapsto X$, vốn là song ánh từ $\mathfrak{k}$ đến $\mathfrak{g}$. Vì $K$ liên thông và $G$ đơn liên, $\pi_G$ là một đẳng cấu (@lem:lcor-covering-hom). Đặt $F = \pi_H \circ \pi_G^{-1}$. Đây là một đồng cấu giữa các nhóm Lie, và vi phân của nó là $X \mapsto (X, \varphi(X)) \mapsto \varphi(X)$.
:::

@fig:lcor-graph cho thấy bước cần một $G$ đơn liên. Phép phủ $\pi_G$ luôn tồn tại, nhưng trên một đường tròn nó có thể có nhiều hơn một lá.

::: corollary cor:lcor-simply-connected-iso (Các nhóm đơn liên có cùng đại số) {lean="none: chứng minh cần định lý Frobenius về đa tạp tích phân, mà Mathlib không có"}
Cho $G$ và $H$ là các nhóm Lie đơn liên. Mỗi đẳng cấu $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ tích phân được thành một đẳng cấu $F \colon G \to H$.
:::

::: proof
Cho $F$ là tích phân của $\varphi$, và $F' \colon H \to G$ là tích phân của $\varphi^{-1}$. Khi đó $F' \circ F$ có vi phân $\varphi^{-1} \circ \varphi = \mathrm{id}$, nên nó là ánh xạ đồng nhất của $G$ theo tính duy nhất. Theo cùng cách, $F \circ F'$ là ánh xạ đồng nhất của $H$.
:::

::: example ex:lcor-integrate (Hai tích phân)
1\. Cho $\lambda \colon \mathfrak{g} \to \mathbb{R}$ tuyến tính và bằng $0$ trên mọi móc. Nếu $G$ đơn liên thì có đúng một đồng cấu $F \colon G \to \mathbb{R}$ có vi phân $\lambda$. Nhóm $SO(2)$ cho thấy điều này có thể sai với các nhóm khác: một đồng cấu từ một nhóm compact đến $\mathbb{R}$ có ảnh là một nhóm con compact, và $\{0\}$ là nhóm con compact duy nhất.

2\. Theo @thm:sltw-classification, đại số $\mathfrak{sl}(2, \mathbb{C})$ có một biểu diễn bất khả quy với mỗi số chiều $m + 1 \ge 1$. Nhóm $SL(2, \mathbb{C})$ đơn liên: theo @thm:gsub-polar, nó vi phôi với $SU(2) \times \mathbb{R}^3$. Vậy mỗi biểu diễn trong số đó là vi phân của một biểu diễn của $SL(2, \mathbb{C})$. Mục 4.8 xét lại chúng.
:::

## Các nhóm không đơn liên

Cho $G$ liên thông, với nhóm phủ phổ dụng $p \colon \widetilde G \to G$. Ta đồng nhất đại số của $\widetilde G$ với $\mathfrak{g}$ qua $dp$. Khi đó mỗi $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ tích phân được thành một đồng cấu $\widetilde F \colon \widetilde G \to H$, và câu hỏi là $\widetilde F$ có đến từ $G$ hay không.

::: corollary cor:lcor-descend (Khi nào một đồng cấu đi xuống được) {lean="none: chứng minh cần định lý Frobenius về đa tạp tích phân, mà Mathlib không có"}
Cho $G$ là một nhóm Lie liên thông, $H$ là một nhóm Lie và $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ là một đồng cấu giữa các đại số Lie. Cho $\widetilde F \colon \widetilde G \to H$ là tích phân của nó. Có một đồng cấu $F \colon G \to H$ với $dF_e = \varphi$ đúng khi $\widetilde F(z) = e$ với mỗi $z$ trong một tập sinh của $\ker p \cong \pi_1(G, e)$. Khi đó $F$ là duy nhất, và $F \circ p = \widetilde F$.
:::

::: proof
Nếu $F$ tồn tại thì $F \circ p$ cũng có vi phân $\varphi$, nên $F \circ p = \widetilde F$, và $\widetilde F$ bằng $e$ trên $\ker p$. Đảo lại, cho $\widetilde F$ bằng $e$ trên các phần tử sinh của $\ker p$. Khi đó nó bằng $e$ trên $\ker p$, và $F(p(x)) = \widetilde F(x)$ định nghĩa một đồng cấu trên $p(\widetilde G) = G$. Nó trơn, vì ở gần mỗi điểm nó là một nghịch đảo địa phương của $p$ tiếp theo là $\widetilde F$. Vi phân của $F \circ p$ cho $dF_e = \varphi$. Tính duy nhất là @thm:lgp-homomorphism.
:::

Để dùng hệ quả, ta cần giá trị của $\widetilde F$ tại điểm cuối của phép nâng của một vòng. Ta có thể tìm nó mà không cần $\widetilde G$. Cho $\gamma \colon [0, 1] \to G$ là một đường trơn với $\gamma(0) = e$, và cho $\tilde\gamma$ là phép nâng của nó từ $\tilde e$. Khi đó $h(t) = \widetilde F(\tilde\gamma(t))$ là nghiệm của
$$ h^{-1}h' = \varphi(\gamma^{-1}\gamma') , \qquad h(0) = e . $$ {#eq:lcor-development}
Thật vậy, một đồng cấu đưa vận tốc trái của một đường cong đến vận tốc trái của ảnh của nó, và $\tilde\gamma$ và $\gamma$ có cùng vận tốc trái trong $\mathfrak{g}$. Theo @lem:gexp-left-velocity, chỉ có một nghiệm. Vậy $\varphi$ tích phân được lên $G$ đúng khi @eq:lcor-development có một nghiệm đóng với mỗi vòng trong một tập sinh của $\pi_1(G, e)$.

::: example ex:lcor-descend-so3 (Hai phép thử trên $SO(3)$)
Theo @thm:gsub-pi1-classical, nhóm $\pi_1(SO(3))$ có hai phần tử, và vòng $\gamma(t) = R(\mathbf{n}, 2\pi t)$ gồm một vòng xoay đầy đủ là phần tử sinh. Vận tốc trái của nó là hằng số $2\pi\hat{\mathbf{n}}$, ở đó $\hat{\mathbf{n}}$ là ma trận của $v \mapsto \mathbf{n} \times v$. Vậy nghiệm của @eq:lcor-development là $h(t) = \exp(2\pi t\varphi(\hat{\mathbf{n}}))$, và $\varphi$ tích phân được lên $SO(3)$ đúng khi $\exp(2\pi\varphi(\hat{\mathbf{n}})) = e$.

1\. Cho $\varphi = (d\rho_1)^{-1}$. Theo @thm:lgp-su2-so3, nó đưa $\hat{\mathbf{n}}$ đến $\mathbf{n}/2$, và $\exp(\pi\mathbf{n}) = \cos\pi + \sin\pi \, \mathbf{n} = -1$. Vậy $\varphi$ không tích phân được. Đây lại là @ex:lcor-no-inverse.

2\. Cho $\varphi \colon \mathfrak{so}(3) \to \mathfrak{gl}(V)$ là một biểu diễn trên một không gian phức hữu hạn chiều $V$. Với $\mathbf{n} = \mathbf{e}_3$, toán tử $\varphi(\hat{\mathbf{e}}_3)$ chéo hóa được với các trị riêng $-is$, ở đó $2s$ là một số nguyên: trong $\mathfrak{sl}(2, \mathbb{C})$, phần tử $2i\varphi(\hat{\mathbf{e}}_3)$ đóng vai trò của $h$ trong @cor:ssla-integer-eigenvalues. Vậy $\varphi$ tích phân được lên $SO(3)$ đúng khi mọi $s$ là số nguyên.
:::

::: pitfall pit:lcor-connected (Hai giả thiết về $G$)
@thm:lcor-integrate cần $G$ liên thông và cần các vòng trong $G$ có thể co lại được. Thiếu điều thứ hai, $F$ có thể không tồn tại. Thiếu điều thứ nhất, $F$ có thể không duy nhất. Hai đồng cấu $A \mapsto 1$ và $A \mapsto \det A$ từ $O(3)$ đến $\{1, -1\}$ có cùng vi phân $0$.
:::

::: check chk:lcor-integrate
1. Cho $G$ đơn liên và $H$ giao hoán và liên thông. Cho $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$. Tìm mọi đồng cấu $G \to H$.
2. Vì sao nhóm $K$ trong chứng minh của @thm:lcor-integrate không phải lúc nào cũng đóng trong $G \times H$ nếu $G$ là một xuyến?
3. Với những $c$ nào thì ánh xạ tuyến tính $\varphi(ix) = icx$ trên $i\mathbb{R}$ tích phân được thành một đồng cấu $U(1) \to U(1)$? Dùng @eq:lcor-development với vòng $\gamma(t) = e^{2\pi it}$.
:::
