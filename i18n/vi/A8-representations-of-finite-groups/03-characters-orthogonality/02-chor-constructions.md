---
title: "Đặc trưng của các phép dựng"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/02-chor-constructions.md
source_hash: "8a7dc6d0"
translator: agent
reviewed_by: ""
---

Chương 1 dựng các biểu diễn mới từ các biểu diễn cũ bằng tổng, đối ngẫu, tích tensor và không gian các ánh xạ tuyến tính. Đặc trưng của chúng suy ra từ vết của các ma trận khối.

::: proposition prop:chor-constructions (Đặc trưng của các phép dựng)
Cho $V$ và $W$ là các biểu diễn của $G$ với các đặc trưng $\chi_V$ và $\chi_W$. Khi đó với mọi $g \in G$:

1. $\chi_{V \oplus W}(g) = \chi_V(g) + \chi_W(g)$;
2. $\chi_{V^{*}}(g) = \overline{\chi_V(g)}$;
3. $\chi_{V \otimes W}(g) = \chi_V(g)\chi_W(g)$;
4. $\chi_{\operatorname{Hom}(V, W)}(g) = \overline{\chi_V(g)}\,\chi_W(g)$.
:::

::: proof
1. Trong một cơ sở gồm một cơ sở của $V$ rồi đến một cơ sở của $W$, ma trận của $g$ trên $V \oplus W$ là ma trận chéo khối với các khối $\rho(g)$ và $\sigma(g)$. Vết của nó là tổng các vết của chúng.
2. Theo @def:rgal-dual, ma trận của $\rho^{*}(g)$ trong cơ sở đối ngẫu là $\rho(g^{-1})^{\mathsf{T}}$. Một ma trận chuyển vị có cùng vết, nên $\chi_{V^{*}}(g) = \chi_V(g^{-1})$, và đây là $\overline{\chi_V(g)}$ theo @prop:chor-basic.
3. Theo @def:rgal-tensor, ma trận của $g$ là tích Kronecker $A \otimes B$ của $A = \rho(g)$ và $B = \sigma(g)$. Các khối chéo của nó là $a_{ii}B$, nên vết của nó là $\sum_i a_{ii}\operatorname{tr}B = \operatorname{tr}A \cdot \operatorname{tr}B$.
4. $\operatorname{Hom}(V, W)$ tương đương với $V^{*} \otimes W$ theo @prop:rgal-dual-tensor-hom, và các biểu diễn tương đương có cùng đặc trưng. Bây giờ áp dụng các phần 2 và 3.
:::

::: lean prop:chor-constructions
:::

Vậy đặc trưng của các biểu diễn của $G$ đóng đối với phép cộng và phép nhân. Chẳng hạn, biểu diễn dấu của $S_3$ tensor với mặt phẳng có đặc trưng $\operatorname{sgn} \cdot \chi$, lại bằng $2, 0, -1$. Mặt phẳng của $S_3$ tensor với chính nó có đặc trưng $\chi^2 = 4, 0, 1$.

## Bình phương đối xứng và bình phương ngoài

Bình phương tensor $V \otimes V$ có phép đổi chỗ $\tau(u \otimes v) = v \otimes u$. Theo A2, @prop:wedge-tensor-square, $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$, trong đó $\mathrm{Sym}$ và $\mathrm{Alt}$ là các tensor với $\tau t = t$ và $\tau t = -t$. Ngoài ra $\mathrm{Sym} \cong S^2 V$ và $\mathrm{Alt} \cong \Lambda^2 V$. Phép đổi chỗ giao hoán với mỗi $\rho(g) \otimes \rho(g)$, nên cả hai phần đều là biểu diễn con. Ta gọi chúng là bình phương đối xứng $S^2 V$ và bình phương ngoài $\Lambda^2 V$ của biểu diễn.

::: proposition prop:chor-sym-alt (Bình phương đối xứng và bình phương ngoài) {lean="none: Mathlib chưa có bình phương đối xứng hay bình phương ngoài của một biểu diễn"}
Cho $\chi$ là đặc trưng của $V$. Khi đó với mọi $g \in G$,
$$ \chi_{S^2 V}(g) = \frac{\chi(g)^2 + \chi(g^2)}{2}, \qquad \chi_{\Lambda^2 V}(g) = \frac{\chi(g)^2 - \chi(g^2)}{2}. $$
:::

::: proof
Cố định $g$. Theo @prop:chor-basic có một cơ sở $e_1, \dots, e_n$ của $V$ với $\rho(g)e_i = \lambda_i e_i$. Các tensor $e_i \otimes e_j + e_j \otimes e_i$ với $i \le j$ tạo thành một cơ sở của $\mathrm{Sym}$, và các tensor $e_i \otimes e_j - e_j \otimes e_i$ với $i < j$ tạo thành một cơ sở của $\mathrm{Alt}$. Phần tử $g$ nhân mỗi tensor ấy với $\lambda_i\lambda_j$. Vậy
$$ \chi_{S^2 V}(g) = \sum_{i \le j}\lambda_i\lambda_j, \qquad \chi_{\Lambda^2 V}(g) = \sum_{i < j}\lambda_i\lambda_j. $$
Bây giờ $\chi(g)^2 = (\sum_i \lambda_i)^2 = \sum_i \lambda_i^2 + 2\sum_{i<j}\lambda_i\lambda_j$, và $\chi(g^2) = \sum_i \lambda_i^2$, vì $\rho(g^2)$ có các trị riêng $\lambda_i^2$. Giải ra hai tổng.
:::

Hai giá trị cộng lại bằng $\chi(g)^2$, đúng như phải thế, vì $S^2 V \oplus \Lambda^2 V = V \otimes V$. Tại $g = 1$ chúng cho các bậc $n(n+1)/2$ và $n(n-1)/2$.

Với mặt phẳng $V$ của $S_3$, bình phương của $1$, $(1\ 2)$ và $(1\ 2\ 3)$ nằm trong các lớp của $1$, $1$ và $(1\ 2\ 3)$. Vậy $\chi(g^2) = 2, 2, -1$, và $\chi(g)^2 = 4, 0, 1$. Bình phương đối xứng có đặc trưng $3, 1, 0$, và bình phương ngoài có đặc trưng $1, -1, 1$, tức là $\operatorname{sgn}$.

Với biểu diễn chuẩn của $S_4$, có $\chi = 3, 1, -1, 0, -1$, bình phương của các phần tử trong năm lớp nằm trong các lớp của $1$, $1$, $1$, $(1\ 2\ 3)$ và $(1\ 2)(3\ 4)$. Vậy $\chi(g^2) = 3, 3, 3, 0, -1$, và @fig:chor-sym-alt cho thấy kết quả: $S^2 V$ có đặc trưng $6, 2, 2, 0, 0$, và $\Lambda^2 V$ có đặc trưng $3, -1, -1, 0, 1$. Mục 3.4 tách cả hai biểu diễn này.

::: figure fig:chor-sym-alt {fig=a8-chor-sym-alt width=0.95}
Đặc trưng của $V \otimes V$, $S^2 V$ và $\Lambda^2 V$ với biểu diễn chuẩn $V$ của $S_4$, vẽ thành các thanh trên năm lớp. Trong mỗi cột, thanh của $S^2 V$ và thanh của $\Lambda^2 V$ cộng lại bằng thanh của $V \otimes V$: $9 = 6 + 3$, $1 = 2 - 1$, $1 = 2 - 1$, $0 = 0 + 0$ và $1 = 0 + 1$.
:::

## Hàm lớp

Các đặc trưng không đổi trên các lớp liên hợp, nên chúng nằm trong một không gian các hàm có tính chất này.

::: definition def:chor-class-function (Hàm lớp)
Một **hàm lớp** trên $G$ là một hàm $\varphi: G \to \mathbb{C}$ với $\varphi(hgh^{-1}) = \varphi(g)$ với mọi $g, h \in G$. Các hàm lớp tạo thành một không gian vectơ phức $\mathcal{C}(G)$.
:::

::: lean def:chor-class-function
:::

Một hàm lớp được xác định bởi các giá trị của nó trên các lớp $C_1, \dots, C_r$ của $G$, và các giá trị này là tự do. Vậy các hàm chỉ thị của các lớp tạo thành một cơ sở của $\mathcal{C}(G)$, và $\dim \mathcal{C}(G) = r$, số các lớp. Với $S_3$ số này là $3$, và với $S_4$ nó là $5$. Mọi đặc trưng là một hàm lớp theo @prop:chor-basic, và mọi tổng và hiệu của các đặc trưng cũng vậy. Mục 3.5 chỉ ra rằng các đặc trưng bất khả quy tạo thành một cơ sở của $\mathcal{C}(G)$.

::: check chk:chor-constructions
1. Tìm đặc trưng của $V \otimes V^{*}$ với mặt phẳng $V$ của $S_3$.
2. Đặc trưng của $\operatorname{sgn} \otimes \operatorname{sgn}$ với $S_n$ là gì?
3. Với những bậc $n$ nào thì $\Lambda^2 V$ bằng $0$?
:::
