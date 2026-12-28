---
title: "Tính hữu hạn và sự triệt tiêu"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/02-sfin-serre.md
source_hash: "5b632244"
translator: agent
reviewed_by: ""
---

## Một đường cong phẳng bậc bốn

Cho $k$ là một trường, và gọi $X \subset \mathbb{P}^2_k$ là đường cong của một dạng $F$ bậc $4$. Phép nhân với $F$ cho ta dãy khớp
$$ 0 \to \mathcal{O}(m - 4) \to \mathcal{O}(m) \to \mathcal{O}_X(m) \to 0 . $$
Với $m \geq 0$, các nhóm $H^1(\mathcal{O}(m))$ và $H^2(\mathcal{O}(m))$ của mặt phẳng bằng $0$, nên $H^1(X, \mathcal{O}_X(m)) \cong H^2(\mathcal{O}(m - 4))$. Theo @cor:cpsp-numbers, số chiều là $3$ với $m = 0$, là $1$ với $m = 1$, và là $0$ với mọi $m \geq 2$.

Ta đã biết được $H^1$ của thương từ $H^2$ của hạt nhân. Ở hạt nhân, bậc $i$ lớn hơn một đơn vị, và với $i > 2$ thì không có đối đồng điều trên mặt phẳng. Đây là ý tưởng của chứng minh dưới đây: đi xuống từ các $i$ lớn.

## Định lý

Cho $A$ là một vành Noether và $X$ là một lược đồ con đóng của $\mathbb{P}^n_A$. Như trong @thm:qcoh-serre, ta viết $\mathcal{F}(m)$ thay cho $\mathcal{F} \otimes \mathcal{O}_X(m)$. Các nhóm $H^i(X, \mathcal{F})$ là các $A$-môđun, theo @thm:shfc-compare.

::: theorem thm:sfin-serre (Tính hữu hạn và sự triệt tiêu) {lean="none: phát biểu dùng các bó mạch lạc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành Noether, $X$ là một lược đồ con đóng của $\mathbb{P}^n_A$ với $n \geq 0$, và $\mathcal{F}$ là một bó mạch lạc trên $X$.

1. Nhóm $H^i(X, \mathcal{F})$ là một $A$-môđun hữu hạn sinh với mỗi $i \geq 0$, và bằng $0$ với $i > n$. Đây là **định lý hữu hạn Serre**.
2. Tồn tại một số nguyên $m_0$ sao cho $H^i(X, \mathcal{F}(m)) = 0$ với mọi $i > 0$ và mọi $m \geq m_0$. Đây là **định lý triệt tiêu Serre**.
:::

Kế hoạch của chứng minh có bốn bước:

- chuyển từ $X$ sang $P = \mathbb{P}^n_A$;
- đọc ra định lý đối với các bó $\mathcal{O}(m)$ từ bảng của Chương 3;
- viết một bó mạch lạc thành một thương của $\mathcal{O}(-q)^r$ với hạt nhân $\mathcal{K}$;
- đi xuống theo $i$: nhóm $H^{i+1}$ của $\mathcal{K}$ kiểm soát $H^i$ của thương.

Sau chứng minh, @fig:sfin-induction cho thấy một trường hợp có các số khác $0$ trong mọi hàng từ $0$ đến $3$.

::: proof
*Từ $X$ sang $P$.* Gọi $j : X \to P$ là phép bao hàm. Theo phần 3 của @thm:qcoh-serre, $j_\ast\mathcal{F}$ là mạch lạc, và @prop:cech-projection cho ta $j_\ast(\mathcal{F}(m)) \cong (j_\ast\mathcal{F})(m)$. Các ảnh trực tiếp bậc cao của $j$ bằng $0$ (@prop:shfc-direct-image). Vậy từ @cor:shfc-leray, ta được các đẳng cấu $A$-môđun $H^i(X, \mathcal{F}(m)) \cong H^i(P, (j_\ast\mathcal{F})(m))$. Do đó ta có thể giả sử $X = P$. Nếu $n = 0$ thì $P = \operatorname{Spec} A$. Trong trường hợp này, $H^0(P, \mathcal{F})$ là một môđun hữu hạn, và mọi nhóm khác bằng $0$ (@thm:cech-affine). Vậy giả sử $n \geq 1$.

*Các bó $\mathcal{O}(m)$.* Theo @thm:cpsp-cohomology, mỗi $H^i(P, \mathcal{O}(m))$ là một $A$-môđun tự do hạng hữu hạn. Với $i > 0$, môđun này bằng $0$ nếu $m \geq -n$.

*Hạt nhân.* Cho $\mathcal{G}$ là một bó mạch lạc trên $P$. Theo @thm:qcoh-serre, tồn tại $q$ và $r$ cùng với một dãy khớp
$$ 0 \to \mathcal{K} \to \mathcal{O}(-q)^r \to \mathcal{G} \to 0 . $$ {#eq:sfin-kernel}
Bó $\mathcal{K}$ là mạch lạc, vì $P$ là Noether. Bó $\mathcal{O}(m)$ là khả nghịch, nên dãy vẫn khớp sau khi xoắn với $m$. Với mỗi $i \geq 0$, dãy này cho ta dãy khớp
$$ H^i(P, \mathcal{O}(m - q))^r \to H^i(P, \mathcal{G}(m)) \to H^{i+1}(P, \mathcal{K}(m)) . $$ {#eq:sfin-descend}

*Đi xuống.* Ta chứng minh hai khẳng định cho mọi bó mạch lạc $\mathcal{G}$ cùng một lúc, bằng quy nạp lùi theo $i$.

- (a) Với $i \geq 0$, $A$-môđun $H^i(P, \mathcal{G})$ là hữu hạn.
- (b) Với $i \geq 1$, tồn tại $m_i(\mathcal{G})$ sao cho $H^i(P, \mathcal{G}(m)) = 0$ với mọi $m \geq m_i(\mathcal{G})$.

Không gian $P$ được phủ bởi $n + 1$ tập afin có các giao là afin. Theo @cor:cech-bound, cả hai khẳng định đúng với $i > n$, trong đó mỗi nhóm đều bằng $0$. Giả sử hai khẳng định đúng với $i + 1$ và mọi bó mạch lạc. Khi đó chúng đúng với $\mathcal{K}$. Trong @eq:sfin-descend với $m = 0$, hai môđun ở hai đầu là hữu hạn. Vậy $H^i(P, \mathcal{G})$ là một mở rộng của một môđun con của một môđun hữu hạn bởi một thương của một môđun hữu hạn. Vì $A$ là Noether, môđun này là hữu hạn. Nếu $i \geq 1$ và $m \geq \max(q - n, m_{i+1}(\mathcal{K}))$ thì cả hai nhóm ở hai đầu bằng $0$, và $H^i(P, \mathcal{G}(m))$ cũng vậy. Điều này chứng minh (a) và (b) đối với $i$.

Đối với phần 2 của định lý, ta lấy số lớn nhất trong hữu hạn số $m_1(\mathcal{F}), \dots, m_n(\mathcal{F})$.
:::

::: figure fig:sfin-induction {fig=g14-sfin-induction width=0.95}
Các số $h^i(\mathcal{I}(m))$ đối với bó iđêan của đường cong $C_6$ trong Mục 4.1. Trong hàng $i = 4$, mọi nhóm đều bằng $0$. Trong mỗi hàng thấp hơn, từ một $m$ nào đó trở đi chỉ có các số không. Chứng minh tìm một cận cho vị trí này trong hàng $i$ từ hàng $i + 1$, nhưng là hàng của một bó khác.
:::

Định lý cũng đúng với $A = 0$: khi đó $X$ là rỗng và mọi nhóm bằng $0$.

Số $m_0$ phụ thuộc vào $\mathcal{F}$. Với $n \geq 1$, $A \neq 0$ và $\mathcal{F} = \mathcal{O}(-e)$ trên $\mathbb{P}^n_A$, số $m_0$ nhỏ nhất là $e - n$, theo các phần 2 và 3 của @thm:cpsp-cohomology. Vậy không thể dùng một $m_0$ chung cho mọi bó mạch lạc. Tính mạch lạc cũng là cần thiết: đối với $\bigoplus_{e \geq 0}\mathcal{O}(-e)$, không có $m_0$ nào cả.

Một hệ quả sau đây thường được dùng. Cho $\mathcal{F} \to \mathcal{G} \to \mathcal{H}$ là một dãy khớp các bó mạch lạc trên $X$. Khi đó tồn tại một $m_1$ sao cho
$$ H^0(X, \mathcal{F}(m)) \to H^0(X, \mathcal{G}(m)) \to H^0(X, \mathcal{H}(m)) \quad \text{là khớp với mọi } m \geq m_1 . $$ {#eq:sfin-exact-sections}
Để thấy điều này, gọi $\mathcal{N}$ là hạt nhân của $\mathcal{G} \to \mathcal{H}$ và $\mathcal{M}$ là hạt nhân của $\mathcal{F} \to \mathcal{N}$. Hàm tử $H^0$ là khớp trái, nên $H^0(\mathcal{N}(m))$ là hạt nhân của ánh xạ thứ hai. Đối hạt nhân của $H^0(\mathcal{F}(m)) \to H^0(\mathcal{N}(m))$ được chứa trong $H^1(\mathcal{M}(m))$, và nhóm này bằng $0$ với $m$ đủ lớn.

## Các cấu xạ xạ ảnh

::: corollary cor:sfin-direct-image (Các ảnh trực tiếp qua các cấu xạ xạ ảnh) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao của các bó mạch lạc, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương, cho $f : X \to Y$ là hợp thành của một phép nhúng đóng $X \to \mathbb{P}^n_Y$ và phép chiếu, và gọi $\mathcal{O}_X(1)$ là thu hẹp của $\mathcal{O}(1)$. Cho $\mathcal{F}$ là một bó mạch lạc trên $X$.

1. Bó $R^if_\ast\mathcal{F}$ là mạch lạc với mỗi $i \geq 0$, và bằng $0$ với $i > n$.
2. Nếu $Y$ là Noether thì tồn tại một $m_0$ sao cho $R^if_\ast(\mathcal{F}(m)) = 0$ với mọi $i > 0$ và $m \geq m_0$.
:::

::: proof
Cho $V = \operatorname{Spec} A$ là một tập mở afin của $Y$. Khi đó $A$ là Noether, và $f^{-1}(V)$ là một lược đồ con đóng của $\mathbb{P}^n_A$. Theo @thm:cech-direct-image, $R^if_\ast\mathcal{F}$ là tựa mạch lạc với $\Gamma(V, R^if_\ast\mathcal{F}) \cong H^i(f^{-1}(V), \mathcal{F})$. Đây là một $A$-môđun hữu hạn, theo @thm:sfin-serre, và nó bằng $0$ với $i > n$. Vậy phần 1 đúng. Nếu $Y$ là Noether thì hữu hạn tập $V$ như vậy phủ được $Y$. Mỗi tập $V$ đó có một số $m_0$ ứng với bó $\mathcal{F}$ trên $f^{-1}(V)$, và số lớn nhất trong các số này dùng được cho $Y$.
:::

Phần 2 cần phủ hữu hạn này. Cho $Y$ là hợp rời của các điểm $Y_e = \operatorname{Spec} k$ với $e = 0, 1, 2, \dots$, đặt $X = \mathbb{P}^1_Y$, và gọi $\mathcal{F}$ là bó bằng $\mathcal{O}(-e)$ trên $Y_e$. Khi đó $R^1f_\ast(\mathcal{F}(m))$ khác $0$ trên $Y_e$ với $e \geq m + 2$.

## Điều gì không còn đúng khi thiếu tính riêng

Một lược đồ con đóng của $\mathbb{P}^n_k$ là riêng trên $k$ (@thm:prj-projective-proper). Một lược đồ con mở không nhất thiết là riêng, và khi đó cả hai phần của định lý đều có thể sai.

- Trên đường thẳng afin, $H^0(\mathbb{A}^1_k, \mathcal{O}) = k[t]$ có số chiều vô hạn.
- Đặt $U = \mathbb{A}^2_k \setminus \{0\}$, một tập con mở của mảnh $U_0$ của $\mathbb{P}^2_k$. Theo @ex:cech-direct-image, $H^1(U, \mathcal{O}_U)$ có cơ sở vô hạn $x^{-a}y^{-b}$ với $a, b \geq 1$. Bó $\mathcal{O}(1)$ là tự do trên $U_0$, nên $\mathcal{O}_U(m) \cong \mathcal{O}_U$ với mọi $m$. Không phép xoắn nào làm mất $H^1$.

Trong Mục 4.5, ta chỉ ra rằng tính riêng là điều kiện đúng đắn cho phần 1.

::: check chk:sfin-serre

1. Tìm $m_0$ nhỏ nhất trong phần 2 của @thm:sfin-serre đối với $\mathcal{O}(3) \oplus \mathcal{O}(-5)$ trên $\mathbb{P}^2_k$, và đối với một bó chọc trời $\kappa(x)$ tại một điểm đóng $x$ của $\mathbb{P}^2_k$.
2. Chứng minh dùng giả thiết $A$ là Noether ở hai chỗ nào?
3. Cho $\mathcal{F}$ là mạch lạc trên $X \subseteq \mathbb{P}^n_k$ và $i > 0$. Chỉ ra rằng $\bigoplus_{m \geq 0} H^i(X, \mathcal{F}(m))$ có số chiều hữu hạn. Điều này có đúng với tổng trên mọi $m \in \mathbb{Z}$ không?
:::
