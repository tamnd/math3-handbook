---
title: Mút và đối mút
source: content/F6-category-theory/11-kan-extensions/06-kan-coends.md
source_hash: "6796d95b"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa đối mút và mút, tức là các đối giới hạn và giới hạn của một hàm tử hai biến dọc theo đường chéo của nó. Chúng viết công thức theo điểm, các phép biến đổi tự nhiên và tích tensor của các môđun trong cùng một ký hiệu.

## Đối nêm và đối mút

Cho $H \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{E}$ là một hàm tử. Với $f \colon c \to c'$, viết $H(f, c) \colon H(c', c) \to H(c, c)$ và $H(c', f) \colon H(c', c) \to H(c', c')$ cho các giá trị của $H$ trên $(f, 1_c)$ và trên $(1_{c'}, f)$.

::: definition def:kan-coend (Đối mút và mút)
Một *đối nêm* của $H$ là một vật $e$ cùng một họ cấu xạ $w_c \colon H(c, c) \to e$ sao cho
$$ w_c \circ H(f, c) = w_{c'} \circ H(c', f) \quad \text{với mỗi } f \colon c \to c' . $$ {#eq:kan-cowedge}
Một **đối mút** của $H$ là một đối nêm phổ dụng $(\int^{c} H(c, c), w)$: với mỗi đối nêm $(e, v)$ có đúng một $u \colon \int^{c} H(c, c) \to e$ với $u \circ w_c = v_c$ với mọi $c$. Một cách đối ngẫu, một *nêm* là một họ $w_c \colon e \to H(c, c)$ với $H(c, f) \circ w_c = H(f, c') \circ w_{c'}$, và một *mút* $\int_{c} H(c, c)$ là một nêm phổ dụng.
:::

::: lean def:kan-coend
:::

Với $\mathcal{C}$ nhỏ và $\mathcal{E} = \mathsf{Set}$, đối mút là tập
$$ \int^{c} H(c, c) = \Big( \coprod_c H(c, c) \Big) \Big/ \big( H(f, c)(x) \sim H(c', f)(x) \text{ với } f \colon c \to c' \text{ và } x \in H(c', c) \big) , $$
lấy thương theo quan hệ tương đương sinh bởi quy tắc này. Nó là bộ đối cân bằng của hai ánh xạ $\coprod_{f} H(c', c) \to \coprod_c H(c, c)$, như trong @def:lim-equalizer. Mút là tập các họ $(x_c) \in \prod_c H(c, c)$ với $H(c, f)(x_c) = H(f, c')(x_{c'})$ với mỗi $f \colon c \to c'$. @fig:kan-coend vẽ điều kiện @eq:kan-cowedge, và tính một đối mút và một mút.

::: figure fig:kan-coend {fig=f6-kan-coend width=0.95}
Điều kiện đối nêm, và đối mút của hàm tử hom của $\mathsf{B}S_3$. Bên trái: một đối nêm của $H \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{E}$ là một họ $w_c \colon H(c, c) \to e$ sao cho $w_c \circ H(f, c) = w_{c'} \circ H(c', f)$ với mỗi $f \colon c \to c'$. Đối mút là đối nêm phổ dụng. Bên phải: với $\mathcal{C} = \mathsf{B}S_3$ và $H$ là hàm tử hom, $H(\ast, \ast) = S_3$, và $f$ tác động bởi $x \mapsto x f$ và bởi $x \mapsto f x$. Đối mút là $S_3$ lấy thương theo $x f \sim f x$, tức là tập các lớp liên hợp: $3$ lớp, với $1$, $2$ và $3$ phần tử. Chương trình tính các lớp, và tính mút, tức là tập các phần tử $a$ với $f a = a f$ với mọi $f$. Mút có $1$ phần tử, vì tâm của $S_3$ là $\{1\}$.
:::

Sau đây là ba ví dụ.

1. *Lớp liên hợp.* Với một nhóm $G$ và hàm tử hom của $\mathsf{B}G$, quy tắc $x f \sim f x$ chính là $y \sim f y f^{-1}$ với $y = x f$. Vậy đối mút là tập các lớp liên hợp của $G$ (@def:act-conjugacy-class), và mút là tâm (@def:hom-center).
2. *Tích cân bằng.* Cho $A$ và $X$ lần lượt là một $H$-tập phải và trái, và cho $H$ tác động lên $A \times X$ qua $A$ ở biến thứ nhất và qua $X$ ở biến thứ hai. Đối mút trên $\mathsf{B}H$ là tập $A \times_H X$ các cặp lấy thương theo $(a h, x) \sim (a, h \cdot x)$. Với $A = G$, đó là $G$-tập cảm sinh của @eq:kan-induced.
3. *Phép biến đổi tự nhiên.* Mệnh đề tiếp theo viết $\operatorname{Nat}(F, G)$ dưới dạng một mút. Với hàm tử đồng nhất của $\mathsf{B}G$, nó lại cho tâm.

::: proposition prop:kan-end-nat (Phép biến đổi tự nhiên như một mút)
Cho $\mathcal{C}$ là phạm trù nhỏ, cho $\mathcal{D}$ là phạm trù nhỏ địa phương, và cho $F, G \colon \mathcal{C} \to \mathcal{D}$ là các hàm tử. Khi đó
$$ \operatorname{Nat}(F, G) = \int_{c} \mathcal{D}(F(c), G(c)) , $$ {#eq:kan-end-nat}
tức là mút của hàm tử $(c', c) \mapsto \mathcal{D}(F(c'), G(c))$ trên $\mathcal{C}^{\mathrm{op}} \times \mathcal{C}$.
:::

::: proof
Một phần tử của mút là một họ $\alpha_c \in \mathcal{D}(F(c), G(c))$. Với $f \colon c \to c'$, ánh xạ $H(c, f)$ biến $\alpha_c$ thành $G(f) \circ \alpha_c$, và $H(f, c')$ biến $\alpha_{c'}$ thành $\alpha_{c'} \circ F(f)$. Vậy điều kiện trên họ này là $G(f) \circ \alpha_c = \alpha_{c'} \circ F(f)$, chính là tính tự nhiên của $\alpha$.
:::

::: lean prop:kan-end-nat
:::

## Công thức theo điểm như một đối mút

::: proposition prop:kan-coend-formula (Công thức theo điểm như một đối mút) {lean="none: Mathlib có đối mút như một đối giới hạn nhưng không tính nó cho tập hợp và không nối nó với mở rộng Kan trái theo điểm, và việc so sánh hai đối giới hạn thì dài"}
Cho $K \colon \mathcal{C} \to \mathcal{D}$ và $F \colon \mathcal{C} \to \mathsf{Set}$ là các hàm tử, với $\mathcal{C}$ nhỏ và $\mathcal{D}$ nhỏ địa phương. Khi đó
$$ (\operatorname{Lan}_K F)(d) \cong \int^{c} \mathcal{D}(K(c), d) \times F(c) . $$ {#eq:kan-coend-formula}
:::

::: proof
Đặt $H(c', c) = \mathcal{D}(K(c'), d) \times F(c)$. Với $f \colon c \to c'$, ánh xạ $H(f, c)$ biến $(a, x)$ thành $(a \circ K(f), x)$, và $H(c', f)$ biến $(a, x)$ thành $(a, F(f)(x))$. Vậy đối mút là tập các cặp $(a, x)$ lấy thương theo $(a \circ K(f), x) \sim (a, F(f)(x))$. Đây là quan hệ mà @sec:kan-pointwise cho đối với đối giới hạn của $F \circ P_d$, với $f \colon (c, a \circ K(f)) \to (c', a)$, nên @eq:kan-pointwise cho khẳng định.
:::

Với $\mathcal{E}$ đối đầy đủ và $F \colon \mathcal{C} \to \mathcal{E}$, tích $\mathcal{D}(K(c), d) \times F(c)$ trở thành đối tích của các bản sao của $F(c)$, mỗi bản sao ứng với một cấu xạ $K(c) \to d$, và công thức đúng ở cùng dạng.

## Tích tensor của các môđun như một đối mút {#sec:kan-link-a6 link=A6}

Mục này nối chương với A6, và phần còn lại của cuốn sách không phụ thuộc vào nó. Một vành $R$ là một phạm trù có một vật, với tập hom $R$ là một nhóm abel và phép hợp thành là phép nhân. Một $R$-môđun phải $M$ là một hàm tử trên $R^{\mathrm{op}}$ cộng tính trên các cấu xạ, và một môđun trái $N$ là một hàm tử như vậy trên $R$. Thay tích các tập bằng tích tensor các nhóm abel, và lập hàm tử $(\ast, \ast) \mapsto M \otimes_{\mathbb{Z}} N$. Khi đó một đối nêm tới một nhóm abel $e$ là một đồng cấu $w \colon M \otimes_{\mathbb{Z}} N \to e$ với $w(m r \otimes n) = w(m \otimes r n)$ với mọi $r$. Đây là các ánh xạ cân bằng $M \times N \to e$ của @def:tnsm-balanced-map. Vậy đối mút của hàm tử này là ánh xạ cân bằng phổ dụng, chính là [[tensor-product-modules|tích tensor của các môđun]] $M \otimes_R N$ của @def:tnsm-tensor-product, theo @thm:tnsm-universal. Cách dựng trong @sec:tnsm-construction là công thức bộ đối cân bằng cho đối mút này.

::: check chk:kan-coends
1. Tính đối mút và mút của hàm tử hom của $\mathsf{B}(\mathbb{Z}/3)$.
2. Tính đối mút và mút của hàm tử hom của tập sắp thứ tự bộ phận $\mathsf{2}$.
3. Cho $A$ là một $H$-tập phải. Chứng minh rằng $A \times_H H \cong A$, với $H$ tác động lên chính nó từ bên trái.
:::
