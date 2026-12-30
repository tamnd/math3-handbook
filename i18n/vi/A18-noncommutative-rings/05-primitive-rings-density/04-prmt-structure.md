---
title: "Cấu trúc của các vành nguyên thủy trái"
source: content/A18-noncommutative-rings/05-primitive-rings-density/04-prmt-structure.md
source_hash: "dead5579"
translator: agent
reviewed_by: ""
---

Một vành nguyên thủy trái là một vành ma trận trên một vành chia, hoặc mọi vành ma trận trên vành chia đó đều là vành thương của một vành con nào đó của vành nguyên thủy này. Nguyên thủy trái không kéo theo nguyên thủy phải.

Trong mục này, $R$ là một vành nguyên thủy trái, $V$ là một $R$-môđun trái đơn trung thành, và $D$ là vành chia của nó. Đồng cấu $\rho : R \to \operatorname{End}(V_D)$ của @sec:prmt-primitive là đơn ánh, vì $V$ trung thành. Với một không gian con $W$ của $V$, đặt
$$ R_W = \{ r \in R : rW \subseteq W \} . $$

::: theorem thm:prmt-structure (Cấu trúc của các vành nguyên thủy trái) {lean="none: Mathlib has no primitive rings"}
Cho $R$, $V$ và $D$ như trên.

1. Nếu $\dim V_D = n$ hữu hạn, thì $\rho$ là một đẳng cấu $R \cong \operatorname{End}(V_D) \cong M_n(D)$.
2. Cho $W$ là một không gian con của $V$ với $\dim W_D = m$ hữu hạn. Khi đó $R_W$ là một vành con của $R$, iđêan trái $\operatorname{Ann}(W)$ là một iđêan của $R_W$, và phép hạn chế lên $W$ cho một đẳng cấu $R_W / \operatorname{Ann}(W) \cong \operatorname{End}(W_D) \cong M_m(D)$.
3. Nếu $\dim V_D$ vô hạn, thì với mọi $m \geq 1$, vành $M_m(D)$ là một vành thương của một vành con của $R$.
:::

::: proof
1. Ánh xạ $\rho$ là đơn ánh. Cho $T \in \operatorname{End}(V_D)$, và cho $v_1, \dots, v_n$ là một cơ sở của $V_D$. Theo @thm:prmt-density, có $r \in R$ với $r v_i = T v_i$ với mọi $i$. Các ánh xạ $\rho(r)$ và $T$ là $D$-tuyến tính và trùng nhau trên một cơ sở, nên $\rho(r) = T$. Vậy $\rho$ là toàn ánh, và @eq:prmt-end-matrices cho đẳng cấu thứ hai.

2. Tập $R_W$ chứa $0$ và $1$, và nó đóng với phép cộng và phép trừ. Nếu $rW \subseteq W$ và $sW \subseteq W$, thì $rsW \subseteq rW \subseteq W$. Vậy $R_W$ là một vành con. Với $r \in R_W$, hạn chế $r|_W$ là một ánh xạ $D$-tuyến tính của $W$, nên $\pi(r) = r|_W$ xác định một đồng cấu vành $\pi : R_W \to \operatorname{End}(W_D)$. Hạt nhân của nó là tập các $r$ với $rW = 0$. Đó là $\operatorname{Ann}(W)$, tập này nằm trong $R_W$, vì $rW = 0 \subseteq W$. Là một hạt nhân, nó là một iđêan của $R_W$. Kiểm tra trực tiếp: nếu $s \in R_W$ và $a \in \operatorname{Ann}(W)$, thì $(sa)W = s(aW) = 0$ và $(as)W \subseteq aW = 0$.

Ánh xạ $\pi$ là toàn ánh. Cho $T \in \operatorname{End}(W_D)$ và cho $w_1, \dots, w_m$ là một cơ sở của $W$. Theo @thm:prmt-density, có $r \in R$ với $r w_i = T w_i$ với mọi $i$. Khi đó $rW \subseteq W$, nên $r \in R_W$, và $\pi(r) = T$. Vậy $R_W / \operatorname{Ann}(W) \cong \operatorname{End}(W_D)$, và $\operatorname{End}(W_D) \cong M_m(D)$ theo @eq:prmt-end-matrices cho $W$.

3. Nếu $\dim V_D$ vô hạn, thì với mọi $m$, $V$ có một không gian con $W$ có số chiều $m$. Chọn lần lượt $v_1, \dots, v_m$, mỗi vectơ nằm ngoài không gian con sinh bởi các vectơ trước nó. Không gian con đó khác $V$, vì nó hữu hạn chiều. Lấy $W$ là không gian con sinh bởi $v_1, \dots, v_m$. Phần 2 kết thúc chứng minh.
:::

Các chứng minh của @thm:fld-basis-exists và @thm:fld-dimension-invariant trong A2 cộng, trừ và chia cho các vô hướng khác không, và chúng không bao giờ dùng việc các vô hướng giao hoán với nhau. Vì vậy chúng vẫn đúng nguyên văn cho các không gian vectơ phải trên một vành chia, và ta dùng chúng dưới dạng này.

Nói chung, iđêan $\operatorname{Ann}(W)$ của $R_W$ chỉ là một iđêan trái của $R$. Trong $R = M_2(\mathbb{Q})$ với $W = \mathbb{Q} e_1$, vành $R_W$ là vành các ma trận tam giác trên, $\pi$ đưa $\left(\begin{smallmatrix} a & b \\ 0 & d \end{smallmatrix}\right)$ tới $a$, và $\operatorname{Ann}(W)$ là tập các ma trận có cột thứ nhất bằng $0$. Tích $E_{12} E_{21} = E_{11}$ chỉ ra rằng $\operatorname{Ann}(W) R \not\subseteq \operatorname{Ann}(W)$.

::: example ex:prmt-column-finite (Các ma trận có cỡ tăng dần)
Cho $k$ là một trường và $V$ là một $k$-không gian với cơ sở $e_1, e_2, \dots$. Cho $R = \operatorname{End}_k(V)$. Trong @sec:prmt-examples, ta chỉ ra rằng $V$ là một $R$-môđun đơn trung thành với $D = k$. Một phần tử $T$ của $R$ là một ma trận vô hạn có hữu hạn phần tử khác không trong mỗi cột, vì $T e_j$ là một tổ hợp hữu hạn của các $e_i$. Gọi $W_m$ là không gian con sinh bởi $e_1, \dots, e_m$. Khi đó $R_{W_m}$ là tập các $T$ mà trong $m$ cột đầu tiên, mọi phần tử ở dưới hàng $m$ đều bằng $0$, và $\pi$ đưa $T$ tới góc trên bên trái cỡ $m \times m$ của nó. @fig:prmt-structure cho thấy các góc này với $m = 1, 2, 3, 4$.
:::

::: figure fig:prmt-structure {fig=a18-prmt-structure width=0.8}
Ma trận của một phần tử $T$ của $\operatorname{End}_k(V)$ nằm trong $R_{W_m}$ với $m = 1, 2, 3, 4$. Các ô ghi $0$ bằng không, vì $m$ cột đầu tiên bằng không ở dưới hàng $m$. Góc trên bên trái cỡ $m$ là ảnh của $T$ trong $M_m(k)$, và bốn góc này lồng vào nhau.
:::

Khi $\dim V_D$ vô hạn, @lem:prmt-annihilator cho một dây chuyền các iđêan trái giảm thực sự. Chọn lần lượt $v_1, v_2, \dots$ sao cho chúng độc lập trên $D$; việc này dùng tiên đề chọn phụ thuộc. Gọi $W_m$ là không gian con sinh bởi $v_1, \dots, v_m$. Vì $v_{m+1} \notin W_m$, có $r \in \operatorname{Ann}(W_m)$ với $r v_{m+1} \neq 0$, nên $r \notin \operatorname{Ann}(W_{m+1})$. Vậy
$$ \operatorname{Ann}(W_1) \supsetneq \operatorname{Ann}(W_2) \supsetneq \operatorname{Ann}(W_3) \supsetneq \cdots . $$ {#eq:prmt-chain}

::: proposition prop:prmt-artinian (Vành nguyên thủy trái và Artin trái) {lean="none: Mathlib has IsArtinianRing and IsSimpleRing but no primitive rings"}
Với một vành $R$, các điều sau là tương đương.

1. $R$ là Artin trái và nguyên thủy trái.
2. $R$ là vành đơn và Artin trái.
3. $R \cong M_n(D)$ với một vành chia $D$ và một $n \geq 1$ nào đó.
:::

::: proof
Từ 1 suy ra 3. Cho $V$ là một môđun đơn trung thành với vành chia $D$. Nếu $\dim V_D$ vô hạn, thì @eq:prmt-chain sẽ là một dây chuyền vô hạn giảm thực sự các iđêan trái. Vậy $\dim V_D = n$ hữu hạn, và $R \cong M_n(D)$ theo @thm:prmt-structure.

Từ 3 suy ra 2. Vành $M_n(D)$ là đơn theo A6, @thm:artw-matrix-simple. Mỗi iđêan trái của $M_n(D)$ đóng với phép nhân bên trái với các ma trận vô hướng $dI$, nên nó là một $D$-không gian con trái của $M_n(D) \cong D^{n^2}$. Một dây chuyền giảm thực sự các không gian con có nhiều nhất $n^2 + 1$ phần tử, nên $M_n(D)$ là Artin trái.

Từ 2 suy ra 1, theo @prop:prmt-basic, phần 1.
:::

Nói riêng, một vành Artin trái $R$ là nguyên thủy trái khi và chỉ khi nó là nguyên thủy phải. Nếu $R$ là nguyên thủy trái, thì $R \cong M_n(D)$, và các hàng có độ dài $n$ trên $D$ tạo thành một môđun phải đơn trung thành. Ngược lại, cho $R$ là nguyên thủy phải. Theo dạng bên phải của @prop:prmt-basic, phần 2, $R$ là nguyên tố. Vậy $R$ là nửa nguyên tố, và nó là nửa đơn theo @prop:prsr-artinian. Theo A6, @thm:artw-artin-wedderburn, $R$ là một tích các vành ma trận trên các vành chia. Tích của hai vành khác không không phải là vành nguyên tố, nên chỉ có một nhân tử, và điều kiện 3 đúng. Khi không có điều kiện dây chuyền, hai phía khác nhau.

::: theorem thm:prmt-bergman (Ví dụ của Bergman) {lean="none: stated without proof; Mathlib has no primitive rings"}
Có một vành có một môđun phải đơn trung thành nhưng không có môđun trái đơn trung thành nào [@bergman1964]. Vành đối của nó là nguyên thủy trái nhưng không nguyên thủy phải.
:::

Ta không chứng minh định lý này. Ta phát biểu nó để cho thấy phía trong @def:prmt-primitive là quan trọng. Một danh sách đính chính của bài báo đã được in ở trang 1000 của cùng tập tạp chí đó [@bergman1964]. Câu thứ hai của định lý suy ra từ câu thứ nhất, vì các môđun trái của $R^{\mathrm{op}}$ là các môđun phải của $R$.

::: check chk:prmt-structure

1. Cho $R$ là một vành nguyên thủy trái hữu hạn. Chỉ ra rằng $R \cong M_n(\mathbb{F}_q)$ với một trường hữu hạn $\mathbb{F}_q$.
2. Trong $M_3(\mathbb{Q})$ với $W$ là không gian con sinh bởi $e_1$ và $e_2$, mô tả $R_W$ và $\operatorname{Ann}(W)$.
3. Nêu một ví dụ vành nguyên thủy trái không phải là vành Artin trái.
:::
