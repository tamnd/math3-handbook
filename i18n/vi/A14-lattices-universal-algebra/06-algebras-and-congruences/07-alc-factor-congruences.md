---
title: "Tương đẳng nhân tử"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/07-alc-factor-congruences.md
source_hash: "7e4e201d"
translator: agent
reviewed_by: ""
---

Một tích $B \times C$ có hai tương đẳng, là các hạt nhân của các phép chiếu của nó. Giao của chúng là $\Delta$, và cùng nhau chúng nối mỗi cặp qua hai bước. Tính chất này giúp nhận ra các tích bên trong một đại số.

::: proposition prop:alc-factor (Tích và các cặp tương đẳng) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $A$, $B$ và $C$ là các đại số của cùng một ngôn ngữ. Khi đó $A \cong B \times C$ khi và chỉ khi có $\theta, \varphi \in \operatorname{Con} A$ thỏa mãn
$$ \theta \cap \varphi = \Delta_A, \qquad \theta \circ \varphi = \nabla_A, \qquad A/\theta \cong B, \qquad A/\varphi \cong C . $$ {#eq:alc-factor}
:::

::: proof
Trước hết, cho $h \colon A \to B \times C$ là một đẳng cấu. Đặt $\theta = \ker(\pi_1 \circ h)$ và $\varphi = \ker(\pi_2 \circ h)$. Nếu $(a, a') \in \theta \cap \varphi$, thì $h(a)$ và $h(a')$ trùng nhau ở cả hai tọa độ, nên $a = a'$. Cho $a, a' \in A$. Vì $h$ là toàn ánh, có một $a''$ thỏa mãn $h(a'') = (\pi_1 h(a), \pi_2 h(a'))$. Khi đó $a \mathrel{\theta} a'' \mathrel{\varphi} a'$. Các ánh xạ $\pi_1 \circ h$ và $\pi_2 \circ h$ là toàn ánh, nên @thm:alc-isomorphism (1) cho $A/\theta \cong B$ và $A/\varphi \cong C$.

Ngược lại, cho @eq:alc-factor đúng. Theo @prop:alc-product-universal, $h(a) = (a/\theta, a/\varphi)$ là một đồng cấu $A \to A/\theta \times A/\varphi$ có hạt nhân $\theta \cap \varphi = \Delta_A$. Vậy $h$ là đơn ánh. Với $a$ và $a'$ cho trước, chọn $a''$ thỏa mãn $a \mathrel{\theta} a'' \mathrel{\varphi} a'$. Khi đó $h(a'') = (a/\theta, a'/\varphi)$, nên $h$ là toàn ánh. Cuối cùng, các đẳng cấu $A/\theta \cong B$ và $A/\varphi \cong C$ cho $A/\theta \times A/\varphi \cong B \times C$, theo từng tọa độ.
:::

Quan hệ ngược của $\theta \circ \varphi$ là $\varphi \circ \theta$, vì $\theta$ và $\varphi$ đối xứng. Vậy $\theta \circ \varphi = \nabla_A$ cho $\varphi \circ \theta = \nabla_A$, và điều kiện này không phụ thuộc vào thứ tự. Hai quan hệ $\theta$ và $\varphi$ *giao hoán* khi $\theta \circ \varphi = \varphi \circ \theta$.

::: definition def:alc-factor-congruence (Tương đẳng nhân tử) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Một cặp $\theta, \varphi \in \operatorname{Con} A$ thỏa mãn $\theta \cap \varphi = \Delta_A$ và $\theta \circ \varphi = \nabla_A$ là một *cặp tương đẳng nhân tử*. Một **tương đẳng nhân tử** là một thành viên của một cặp như thế. Một đại số $A$ có nhiều hơn một phần tử là **không phân tích trực tiếp được** khi từ $A \cong B \times C$ suy ra $B$ hoặc $C$ có một phần tử.
:::

Burris và Sankappanavar thay vào đó yêu cầu $\theta \cap \varphi = \Delta_A$, $\theta \vee \varphi = \nabla_A$, và $\theta$ giao hoán với $\varphi$ [@burrissankappanavar1981, Chapter II, Definition 7.4, p. 52]. Hai dạng này tương đương. Cặp của ta giao hoán, và $\theta \circ \varphi \subseteq \theta \vee \varphi$. Ngược lại, nếu $\theta$ và $\varphi$ giao hoán, thì $\theta \circ \varphi \circ \theta \circ \varphi = \theta \circ \varphi$. Vậy $\theta \circ \varphi$ là một quan hệ tương đương chứa $\theta$ và $\varphi$, và nó chứa $\theta \vee \varphi = \nabla_A$.

Cặp $\Delta_A, \nabla_A$ là một cặp tương đẳng nhân tử. Trong một cặp, $\theta = \Delta_A$ cho $\varphi = \theta \circ \varphi = \nabla_A$, và $\varphi = \nabla_A$ cho $\theta = \theta \cap \varphi = \Delta_A$. Ngoài ra $A/\theta$ có một phần tử khi và chỉ khi $\theta = \nabla_A$.

Cho $|A| > 1$. Khi đó $A$ không phân tích trực tiếp được khi và chỉ khi các tương đẳng nhân tử duy nhất của nó là $\Delta_A$ và $\nabla_A$. Trước hết, cho $A$ không phân tích trực tiếp được, và cho $\theta, \varphi$ là một cặp tương đẳng nhân tử. Khi đó $A \cong A/\theta \times A/\varphi$ theo @prop:alc-factor. Vậy $A/\theta$ hoặc $A/\varphi$ có một phần tử. Do đó $\theta = \nabla_A$, hoặc $\varphi = \nabla_A$ và $\theta = \Delta_A$. Ngược lại, cho $A \cong B \times C$. Chứng minh của @prop:alc-factor cho một cặp $\theta, \varphi$ thỏa mãn $A/\theta \cong B$ và $A/\varphi \cong C$. Theo giả thiết, $\theta$ là $\Delta_A$ hoặc $\nabla_A$. Nếu $\theta = \nabla_A$, thì $B$ có một phần tử. Nếu $\theta = \Delta_A$, thì $\varphi = \nabla_A$, và $C$ có một phần tử.

::: example ex:alc-z4 (Một nhóm cyclic không tách được)
Các nhóm con của $\mathbb{Z}/4$ là $\{0\} \subset \{0, 2\} \subset \mathbb{Z}/4$, nên các tương đẳng của nó lập thành một xích, theo @sec:alc-congruences. Trong một xích, $\theta \cap \varphi$ là phần tử nhỏ hơn trong hai phần tử. Vậy $\theta \cap \varphi = \Delta$ buộc $\theta = \Delta$ hoặc $\varphi = \Delta$, và $\mathbb{Z}/4$ không phân tích trực tiếp được. Trái lại, $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$, như @exr:alc-z6 chỉ ra bằng các tương đẳng nhân tử.
:::

::: proposition prop:alc-finite-product (Các đại số hữu hạn tách được) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Mỗi đại số hữu hạn đẳng cấu với một tích của hữu hạn đại số không phân tích trực tiếp được.
:::

::: proof
Bằng quy nạp theo $|A|$. Nếu $|A| = 1$, thì $A$ đẳng cấu với tích rỗng, tích này có một phần tử. Nếu $A$ không phân tích trực tiếp được, thì nó là một tích có một nhân tử. Trong các trường hợp còn lại, $A \cong B \times C$ với $|B|, |C| \ge 2$. Khi đó $|B|, |C| < |A|$, nên $B \cong \prod_{i \in I} B_i$ và $C \cong \prod_{j \in J} C_j$ với $I$, $J$ hữu hạn và rời nhau, và các nhân tử không phân tích trực tiếp được. Chứng minh dùng sự kiện là tích có tính kết hợp sai khác một đẳng cấu. Ở đây $B \times C \cong \prod_{k \in I \cup J} D_k$ với $D_k$ là nhân tử $B_k$ hoặc $C_k$, qua ánh xạ giữ nguyên mỗi tọa độ. Ánh xạ này là một đồng cấu, vì các phép toán tác động theo từng tọa độ.
:::

Burris và Sankappanavar chứng minh kết quả này bằng quy nạp theo $|A|$ [@burrissankappanavar1981, Chapter II, Theorem 7.10, p. 54]. Họ coi một đại số có một phần tử là không phân tích trực tiếp được [@burrissankappanavar1981, Chapter II, Definition 7.6, p. 53], nên phép quy nạp của họ bắt đầu từ đó. Hệ quả 7.7 của họ ở trang 53 là tiêu chuẩn ở trên.

Với một vành giao hoán $R$ và các iđêan $I$, $J$ thỏa mãn $I + J = R$, các tương đẳng $\theta_I$ và $\theta_J$ thỏa mãn $\theta_I \circ \theta_J = \nabla_R$. Viết $1 = i + j$ với $i \in I$ và $j \in J$. Với $a, b \in R$, đặt $c = aj + bi$. Khi đó $c - a = (b - a)i \in I$ và $c - b = (a - b)j \in J$, nên $a \mathrel{\theta_I} c \mathrel{\theta_J} b$. Ngoài ra $\theta_I \cap \theta_J = \theta'$ với $\theta' = \theta_{I \cap J}$. Theo @thm:alc-isomorphism (3), $\theta_I/\theta'$ và $\theta_J/\theta'$ là các tương đẳng của $R/(I \cap J)$, có các đại số thương là $R/I$ và $R/J$. Giao của chúng là $\Delta$: nếu $a/\theta'$ và $b/\theta'$ có quan hệ theo cả hai tương đẳng, thì $a \mathrel{\theta'} b$. Áp dụng $\nu_{\theta'}$ vào xích $a \mathrel{\theta_I} c \mathrel{\theta_J} b$. Ta được $(\theta_I/\theta') \circ (\theta_J/\theta') = \nabla$, vì $\nu_{\theta'}$ là toàn ánh. Vậy @prop:alc-factor cho định lý phần dư Trung Hoa $R/(I \cap J) \cong R/I \times R/J$ (@thm:rcrt-crt). @fig:alc-factor cho thấy một cặp tương đẳng nhân tử của một tích của hai xích.

::: figure fig:alc-factor {fig=a14-alc-factor width=0.6}
Tích $\mathbf{2} \times \mathbf{3}$ của các xích $\mathbf{2}$ và $\mathbf{3}$, vẽ thành một lưới. Các lớp của $\theta$ là các hàng, và các lớp của $\varphi$ là các cột. Mỗi hàng và mỗi cột có đúng một điểm chung, nên $\theta \cap \varphi = \Delta$ và $\theta \circ \varphi = \nabla$.
:::

::: check chk:alc-factor-congruences

1. Hãy chứng minh rằng xích $\mathbf{3}$ không phân tích trực tiếp được.
2. Cho $\theta, \varphi$ là một cặp tương đẳng nhân tử của $A$. Hãy chứng minh rằng $\theta \vee \varphi = \nabla_A$ trong $\operatorname{Con} A$.
:::
