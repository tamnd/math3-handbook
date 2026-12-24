---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/12-exterior-algebra/summary.md
source_hash: "0123b991"
translator: agent
reviewed_by: ""
---

- Một ánh xạ đa tuyến tính tuyến tính theo từng đối số khi các đối số khác được cố định (@def:wedge-multilinear). Nó là thay phiên nếu nó bằng 0 mỗi khi hai đối số bằng nhau (@def:wedge-alternating). Khi đó nó đổi dấu khi đổi chỗ hai đối số và bằng 0 trên các vectơ phụ thuộc (@prop:wedge-alternating-rules).
- Lũy thừa ngoài $\Lambda^k V$ biến mỗi ánh xạ $k$-tuyến tính thay phiên thành đúng một ánh xạ tuyến tính (@def:wedge-exterior-power). Nó là một thương của $V^{\otimes k}$ (@prop:wedge-construction).
- Nếu $e_1, \dots, e_n$ là một cơ sở thì các $e_S$, với $S$ là một tập con $k$ phần tử, lập thành một cơ sở, nên $\dim \Lambda^k V = \binom{n}{k}$, và các hệ số của $v_1 \wedge \dots \wedge v_k$ là các định thức con $k \times k$ của $[v_1 \; \cdots \; v_k]$ (@thm:wedge-basis).
- Một ánh xạ tuyến tính $T$ cho $\Lambda^k T$ (@prop:wedge-induced). Trên đường thẳng $\Lambda^n V$, $T$ tác động bằng phép nhân với $\det T$ (@thm:wedge-det-top), và quy tắc tích suy ra từ đó (@cor:wedge-det-rules).
- Ma trận của $\Lambda^k A$ là ma trận phức hợp $C_k(A)$ gồm các định thức con $k \times k$ (@prop:wedge-compound), và nó cho công thức Cauchy-Binet (@cor:wedge-cauchy-binet).
- Tích ngoài $\Lambda^k V \times \Lambda^l V \to \Lambda^{k+l} V$ (@def:wedge-exterior-product) có tính kết hợp và giao hoán phân bậc, $\beta \wedge \alpha = (-1)^{kl} \alpha \wedge \beta$ (@prop:wedge-product-rules). Với tích này, $\Lambda V$ là một đại số có số chiều $2^n$ (@def:wedge-exterior-algebra).
- Các vectơ độc lập khi và chỉ khi tích ngoài của chúng khác 0 (@thm:wedge-independence), và điều này cho một phép thử để biết một vectơ có thuộc một bao tuyến tính hay không (@cor:wedge-span).
- Một không gian con $k$ chiều cho một tích ngoài sai khác một thừa số (@prop:wedge-subspace), và các hệ số của tích ngoài đó là các tọa độ Plücker (@def:wedge-decomposable).
- Một 2-vectơ là khả phân khi và chỉ khi các tọa độ của nó thỏa mãn các hệ thức Plücker $p_{ab} p_{cd} - p_{ac} p_{bd} + p_{ad} p_{bc} = 0$, và nếu $1 + 1 \ne 0$ thì khi và chỉ khi $\omega \wedge \omega = 0$ (@thm:wedge-decomposable).
- Một tích trong trên $V$ cho một tích trong trên $\Lambda^k V$ bởi $\det[\langle u_i, v_j \rangle]$ (@prop:wedge-inner), và $|v_1 \wedge \dots \wedge v_k|^2 = \det G = \sum_S \det(A_S)^2$ là bình phương thể tích của hình hộp dựng trên các $v_i$ (@thm:wedge-gram-volume).
- Toán tử sao Hodge $\star : \Lambda^k V \to \Lambda^{n-k} V$ được xác định bởi $\alpha \wedge \star \beta = \langle \alpha, \beta \rangle \mathrm{vol}$ (@def:wedge-hodge-star), với $\star e_S = \varepsilon(S) e_{S'}$. Trong $\mathbb{R}^3$, $\star (u \wedge v) = u \times v$ (@ex:wedge-cross).
- Lũy thừa đối xứng $S^k V$ biến các ánh xạ $k$-tuyến tính đối xứng thành các ánh xạ tuyến tính (@def:wedge-symmetric-power). Nó là không gian các đa thức thuần nhất bậc $k$, có số chiều $\binom{n+k-1}{k}$ (@thm:wedge-symmetric-basis).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $u \wedge v$ | tích ngoài của hai vectơ, hoặc tích ngoài của một $k$-vectơ và một $l$-vectơ | @sec:wedge-powers |
| $\Lambda^{k} V$ | lũy thừa ngoài thứ $k$ của một không gian vectơ hoặc của một ánh xạ tuyến tính, như $\Lambda^k V$ và $\Lambda^k T$ | @sec:wedge-powers |
| $C_{k}(A)$ | ma trận phức hợp thứ $k$ của một ma trận, ma trận gồm các định thức con cấp $k$ của nó | @sec:wedge-determinant |
| $\mathbb{P}(W)$ | không gian xạ ảnh của một không gian vectơ $W$, tập các đường thẳng qua 0 trong $W$ | @sec:wedge-plucker |
| $\mathrm{Gr}(k, V)$ | Grassmannian, tập các không gian con $k$ chiều của một không gian vectơ | @sec:wedge-plucker |
| $\mathrm{vol}$ | phần tử thể tích của một không gian tích trong có định hướng, tích ngoài của một cơ sở trực chuẩn dương | @sec:wedge-volume |
| $\star \alpha$ | ảnh của một $k$-vectơ qua toán tử sao Hodge | @sec:wedge-volume |
| $S^{k} V$ | lũy thừa đối xứng thứ $k$ của một không gian vectơ | @sec:wedge-symmetric |
