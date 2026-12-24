---
title: "Nhóm Brauer"
source: content/A10-homological-algebra/06-group-cohomology/09-grco-brauer.md
source_hash: "ade75769"
translator: agent
reviewed_by: ""
---

## Các đại số từ các đối chu trình {#sec:grco-link-brauer link=A5}

*Nhắc lại từ A5 và A6.* Cho $L/k$ là một mở rộng Galois hữu hạn bậc $n$ có nhóm $G$. Các lớp của các $k$-đại số đơn tâm tạo thành nhóm Brauer $\operatorname{Br}(k)$, với $[A][B] = [A \otimes_k B]$ (@thm:csa-brauer-group). Trường $L$ phân rã $A$ khi $A \otimes_k L$ là một đại số ma trận trên $L$. Các lớp mà $L$ phân rã tạo thành một nhóm con $\operatorname{Br}(L/k)$.

*Đại số đồng điều thêm vào điều gì.* Nó đếm các lớp này. Trong mục mở đầu, một bình phương $u^2$ mô tả một nhóm trên một hạt nhân. Cùng ý tưởng đó, với $L^\times$ thay cho hạt nhân, mô tả một đại số trên một trường. Các quaternion của Hamilton là $\mathbb{C} \oplus \mathbb{C}j$ với $jx = \bar xj$ và $j^2 = -1$, và bình phương $-1$ là một lớp trong $H^2(C_2, \mathbb{C}^\times)$.

::: definition def:grco-crossed-product (Đại số tích chéo) {lean="none: Mathlib không có các đại số tích chéo"}
Cho $f\colon G \times G \to L^\times$ là một đối chu trình chuẩn hóa, viết theo lối nhân. **Đại số tích chéo** $A_f$ là $L$-không gian vectơ $\bigoplus_{\sigma \in G} L u_\sigma$ với phép nhân
$$ (xu_\sigma)(yu_\tau) = x \, \sigma(y) \, f(\sigma, \tau) \, u_{\sigma\tau} , \qquad x, y \in L . $$ {#eq:grco-crossed-product}
:::

Vậy $u_\sigma x = \sigma(x)u_\sigma$ và $u_\sigma u_\tau = f(\sigma, \tau)u_{\sigma\tau}$. Như trong chứng minh của @thm:grco-extensions, phép nhân là kết hợp vì $f$ là một đối chu trình, và $u_1 = 1$ vì $f$ là chuẩn hóa. Mỗi $u_\sigma$ là một phần tử khả nghịch. Số chiều của $A_f$ trên $k$ là $n^2$. Với $f = 1$ và $n = 3$, @fig:grco-brauer cho thấy $A_f$ như một đại số các ma trận.

::: proposition prop:grco-crossed-product (Tích chéo là đơn tâm) {lean="none: phát biểu dùng các đại số tích chéo, mà Mathlib không có"}
$A_f$ là một $k$-đại số đơn tâm bậc $n$, và $L$ phân rã nó.
:::

::: proof
Cho $J \neq 0$ là một iđêan hai phía, và cho $z = \sum_{\sigma \in S} x_\sigma u_\sigma$ là một phần tử khác không của $J$ có số các số hạng $x_\sigma \neq 0$ nhỏ nhất. Ta có thể nhân với một $u_\sigma^{-1}$ nào đó từ bên phải, nên cho $1 \in S$. Với $y \in L$, phần tử $yz - zy = \sum_{\sigma \in S} x_\sigma(y - \sigma(y))u_\sigma$ nằm trong $J$ và không có số hạng nào với $\sigma = 1$. Vậy nó bằng $0$. Vậy mỗi $\sigma \in S$ cố định mọi $y \in L$, và $S = \{1\}$. Khi đó $z \in L^\times$ là một phần tử khả nghịch, và $J = A_f$.

Cho $z = \sum x_\sigma u_\sigma$ nằm trong tâm. Khi đó $yz = zy$ với mọi $y \in L$, và cùng công thức ấy cho $z = x_1 \in L$. Từ $u_\sigma z = zu_\sigma$ ta được $\sigma(z) = z$ với mọi $\sigma$, nên $z \in k$. Vậy $A_f$ là đơn tâm. Nó chứa trường $L$ bậc $n$, nên $L$ phân rã nó (@prop:csa-subfield-splits).
:::

::: figure fig:grco-brauer {fig=a10-grco-brauer width=0.95}
Tích chéo cho đối chu trình tầm thường và $G = C_3 = \{1, \sigma, \sigma^2\}$, dưới dạng các ma trận trên $L$. Phần tử $x \in L$ là ma trận đường chéo của ba liên hợp của nó, và $u_\sigma$ là một hoán vị vòng quanh. Tích $xu_\sigma$ chiếm một đường chéo gãy, và ba đường chéo gãy lấp đầy ma trận.
:::

## Các lớp đại số là các lớp đối chu trình

::: lemma lem:grco-splitting (Một đại số chứa trường phân rã) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $B$ là một $k$-đại số đơn tâm mà $L$ phân rã. Khi đó lớp của $B$ chứa một đại số $A$ bậc $n = [L : k]$ với $L \subseteq A$.
:::

::: proof
Cho $m$ là bậc của $B$. Đại số đối cũng phân rã, nên $B^{\mathrm{op}} \otimes_k L \cong \operatorname{End}_L(V)$ với một $L$-không gian vectơ $V$ có số chiều $m$. Vậy $V$ là một $k$-không gian vectơ có số chiều $mn$, và $B^{\mathrm{op}}$ là một đại số con của $\operatorname{End}_k(V)$, vì nó đơn. Cho $A$ là tâm hóa tử của nó. Theo @thm:csa-double-centralizer, $A$ là đơn tâm, $B^{\mathrm{op}} \otimes_k A \cong \operatorname{End}_k(V)$ và $\dim_k A = (mn)^2/m^2 = n^2$. Vậy $[A] = [B^{\mathrm{op}}]^{-1} = [B]$. Các phần tử của $B^{\mathrm{op}}$ tác động lên $V$ bằng các ánh xạ $L$-tuyến tính. Vậy các phép nhân với các phần tử của $L$ nằm trong $A$.
:::

::: theorem thm:grco-brauer (Nhóm Brauer như một nhóm đối đồng điều) {lean="none: Mathlib không có nhóm Brauer như một nhóm đối đồng điều"}
Cho $L/k$ là một mở rộng Galois hữu hạn có nhóm $G$. Ánh xạ $f \mapsto [A_f]$ cảm sinh một đẳng cấu $H^2(G, L^\times) \cong \operatorname{Br}(L/k)$.
:::

::: proof
*Được định nghĩa tốt.* Mỗi lớp chứa một đối chu trình chuẩn hóa. Cho $f$ và $f'$ là chuẩn hóa với $f' = f \cdot db$. Khi đó $1 = b(1)$, và các phần tử $b(\sigma)u_\sigma \in A_f$ thỏa các quy tắc của $A_{f'}$, theo phép tính cho một lát cắt khác trong @thm:grco-extensions. Vậy $A_{f'} \cong A_f$.

*Toàn ánh.* Theo @lem:grco-splitting, một lớp trong $\operatorname{Br}(L/k)$ chứa một đại số $A$ bậc $n$ với $L \subseteq A$. Cho $\sigma \in G$. Theo định lý Skolem-Noether (@thm:csa-skolem-noether) cho hai đồng cấu $1, \sigma\colon L \to A$, có một phần tử khả nghịch $u_\sigma \in A$ với $u_\sigma xu_\sigma^{-1} = \sigma(x)$ với mọi $x \in L$. Lấy $u_1 = 1$. Phần tử $f(\sigma, \tau) = u_\sigma u_\tau u_{\sigma\tau}^{-1}$ giao hoán với $L$. Tâm hóa tử của $L$ trong $A$ là $L$ (@prop:csa-maximal-subfield), nên $f(\sigma, \tau) \in L^\times$. Vì $A$ là kết hợp, $f$ là một đối chu trình.

Các $u_\sigma$ độc lập tuyến tính trên $L$. Nếu không, cho $\sum x_\sigma u_\sigma = 0$ là một hệ thức có số các số hạng khác không nhỏ nhất. Nó có ít nhất hai số hạng, ứng với $\sigma \neq \tau$. Chọn $y \in L$ với $\sigma(y) \neq \tau(y)$. Nhân hệ thức với $y$ từ bên phải, và trừ đi $\tau(y)$ lần hệ thức. Kết quả là một hệ thức ngắn hơn, và nó khác $0$. Đây là một mâu thuẫn. Vậy $\bigoplus Lu_\sigma \subseteq A$ có số chiều $n^2$, và $A \cong A_f$.

*Đơn ánh.* Cho $[A_f] = [A_{g}]$. Cả hai đại số có bậc $n$, nên có một đẳng cấu $\theta\colon A_f \to A_g$. Theo Skolem-Noether, ta có thể hợp thành $\theta$ với một tự đẳng cấu trong, sao cho $\theta$ là ánh xạ đồng nhất trên $L$. Cho $v_\sigma$ là cơ sở của $A_g$. Khi đó $b(\sigma) = \theta(u_\sigma)v_\sigma^{-1}$ giao hoán với $L$, nên $b(\sigma) \in L^\times$. Vậy $f = g \cdot db$.

*Tích.* Cho $u_\sigma$, $v_\sigma$, $w_\sigma$ là các cơ sở của $A_f$, $A_g$ và $A_{fg}$. Cho $V = A_f \otimes_L A_g$, trong đó $xa \otimes b = a \otimes xb$ với $x \in L$. Đại số $A_f \otimes_k A_g$ tác động lên $V$ từ bên phải. Cho $A_{fg}$ tác động từ bên trái bởi
$$ (xw_\sigma)(a \otimes b) = xu_\sigma a \otimes v_\sigma b . $$
Điều này được định nghĩa tốt: $u_\sigma xa \otimes v_\sigma b$ và $u_\sigma a \otimes v_\sigma xb$ đều là $\sigma(x)(u_\sigma a \otimes v_\sigma b)$. Nó là một tác động, vì $w_\sigma w_\tau$ tác động như $u_\sigma u_\tau \otimes v_\sigma v_\tau = f(\sigma, \tau)g(\sigma, \tau)(u_{\sigma\tau} \otimes v_{\sigma\tau})$. Hai tác động giao hoán với nhau. Vậy $(A_f \otimes_k A_g)^{\mathrm{op}}$ ánh xạ vào tâm hóa tử $C$ của $A_{fg}$ trong $\operatorname{End}_k(V)$. Ánh xạ này là đơn ánh, vì đại số này đơn. Bây giờ $\dim_LV = n^2$, nên $\dim_kV = n^3$, và $\dim_kC = n^6/n^2 = n^4$. Vậy ánh xạ là một đẳng cấu. Theo @thm:csa-double-centralizer, $[A_{fg}][C] = 1$, và do đó $[A_{fg}] = [A_f][A_g]$.
:::

::: corollary cor:grco-cyclic-algebra (Đại số cyclic) {lean="none: phát biểu dùng nhóm Brauer như một nhóm đối đồng điều, mà Mathlib không có"}
Cho $L/k$ là một mở rộng Galois cyclic bậc $n$ với phần tử sinh $\sigma$ của nhóm của nó, và cho $b \in k^\times$. Đại số cyclic
$$ (L/k, \sigma, b) = \bigoplus_{i=0}^{n-1} Lu^i , \qquad ux = \sigma(x)u , \quad u^n = b , $$
là đơn tâm. Ánh xạ $b \mapsto [(L/k, \sigma, b)]$ cảm sinh một đẳng cấu $k^\times/N(L^\times) \cong \operatorname{Br}(L/k)$, trong đó $N$ là chuẩn. Vậy đại số cyclic của $b$ là một đại số ma trận đúng khi $b$ là chuẩn của một phần tử của $L$.
:::

::: proof
Đây là tích chéo cho đối chu trình $c_b$ của @prop:grco-cyclic-extensions, và $(L^\times)^G/N(L^\times)$ là $k^\times/N(L^\times)$.
:::

::: example ex:grco-quaternions (Các số thực và các trường hữu hạn)
1. Chuẩn từ $\mathbb{C}$ là $N(z) = \lvert z \rvert^2$, nên $\operatorname{Br}(\mathbb{C}/\mathbb{R}) = \mathbb{R}^\times/\mathbb{R}_{>0}$ có hai phần tử. Đại số cyclic của $1$ là $M_2(\mathbb{R})$, và đại số cyclic của $-1$ là đại số Hamilton $\mathbb{H}$. Vì $\mathbb{C}$ đóng đại số, nó phân rã mọi đại số (@prop:csa-dimension-square). Vậy $\operatorname{Br}(\mathbb{R})$ có hai phần tử, và $\mathbb{H} \otimes \mathbb{H} \cong M_4(\mathbb{R})$.
2. Cho $L/\mathbb{F}_q$ có bậc $n$. Phần tử sinh là $x \mapsto x^q$, nên $N(x) = x^{(q^n-1)/(q-1)}$. Trên nhóm cyclic $L^\times$ cấp $q^n - 1$, ánh xạ này có hạt nhân gồm $(q^n-1)/(q-1)$ phần tử. Vậy ảnh của nó có $q - 1$ phần tử, và nó là toàn bộ $\mathbb{F}_q^\times$. Vậy $\operatorname{Br}(L/\mathbb{F}_q) = 0$.
:::

## Mọi trường phân rã cùng một lúc

Cho $k$ là một trường hoàn chỉnh với bao đóng đại số $\bar k$. Mọi đại số đơn tâm $A$ trên $k$ đều được một mở rộng Galois hữu hạn phân rã. Thật vậy, $A \otimes_k \bar k$ là một đại số ma trận, và các ma trận đơn vị cơ sở của nó nằm trong $A \otimes_k L$ với một mở rộng hữu hạn $L$ nào đó của $k$. Ta có thể mở rộng $L$ thành một mở rộng Galois. Vậy $\operatorname{Br}(k)$ là hợp của các nhóm $\operatorname{Br}(L/k)$.

Cho $L \subseteq M$ là hai mở rộng Galois hữu hạn của $k$, cho $f$ là một đối chu trình cho $L$, và cho $f_M(\sigma, \tau) = f(\sigma|_L, \tau|_L)$ với $\sigma, \tau \in \operatorname{Gal}(M/k)$. Khi đó $[A_{f_M}] = [A_f]$. Để thấy điều này, cho $A_{f_M}$ tác động lên $V = M \otimes_L A_f$ bởi $(xw_\sigma)(y \otimes a) = x\sigma(y) \otimes u_{\sigma|_L}a$. Lập luận cho các tích lại dùng được: với $n = [L : k]$ và $m = [M : L]$ ta có $\dim_kV = mn^2$, và tâm hóa tử của $A_{f_M}$ có số chiều $(mn^2)^2/(mn)^2 = n^2$. Vậy nó là $A_f^{\mathrm{op}}$. Theo @thm:grco-profinite ta được
$$ \operatorname{Br}(k) \cong H^2(G_k, \bar k^\times) . $$ {#eq:grco-brauer-full}
Đặc biệt, mọi phần tử của $\operatorname{Br}(k)$ có cấp hữu hạn, vì $[L : k]$ triệt tiêu $H^2(\operatorname{Gal}(L/k), L^\times)$. Khó thấy điều này từ các đại số. Theo phần 2 của ví dụ vừa rồi, $\operatorname{Br}(\mathbb{F}_q) = 0$. Đây là định lý Wedderburn rằng mọi vành chia hữu hạn là một trường, đi theo một con đường khác (@thm:csa-little-wedderburn).

Đẳng cấu này đúng với mọi trường, với $k_s$ thay cho $\bar k$. Khi đó cần biết rằng mỗi đại số có một trường phân rã tách được, điều mà ta phát biểu không chứng minh. Ta cũng phát biểu không chứng minh hai kết quả của số học. Với trường $\mathbb{Q}_p$ các số $p$-adic, $\operatorname{Br}(\mathbb{Q}_p) \cong \mathbb{Q}/\mathbb{Z}$. Với các số hữu tỉ có một dãy khớp
$$ 0 \to \operatorname{Br}(\mathbb{Q}) \to \operatorname{Br}(\mathbb{R}) \oplus \bigoplus_p \operatorname{Br}(\mathbb{Q}_p) \to \mathbb{Q}/\mathbb{Z} \to 0 . $$ {#eq:grco-brauer-q}
Vậy một đại số đơn tâm trên $\mathbb{Q}$ là một đại số ma trận ngay khi nó là đại số ma trận trên $\mathbb{R}$ và trên mỗi $\mathbb{Q}_p$. Kết quả này là của Brauer, Hasse và Noether [@brauerhassenoether1932]. Một cuốn sách đang được lên kế hoạch về lý thuyết số chứng minh cả hai.

::: check chk:grco-brauer
1. Phần tử nào của $A_f$ là nghịch đảo của $u_\sigma$?
2. Cho $p$ là một số nguyên tố lẻ. Đại số cyclic $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, p)$ có phải là một đại số ma trận với $p = 5$ không? Còn với $p = 3$?
3. Cho $[A] \in \operatorname{Br}(L/k)$ với $[L : k] = 6$. Điều này cho phép $[A]$ có những cấp nào?
:::
