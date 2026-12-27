---
title: "Biểu diễn là đối môđun"
source: content/F14-monoidal-categories/11-tannakian-categories/03-tnag-representations.md
source_hash: "5b4719a3"
translator: agent
reviewed_by: ""
---

Nhóm cộng tính tác động lên mặt phẳng bởi các ma trận $\begin{pmatrix} 1 & r \\ 0 & 1 \end{pmatrix}$ với $r \in R$. Làm thế nào để viết tác động này cho mọi đại số $R$ chỉ bằng một ánh xạ tuyến tính trên $K$?

Lấy $R = K[x] = \mathcal{O}(\mathbb{G}_a)$ và $r = x$. Khi đó $e_1$ được đưa đến $e_1$, và $e_2$ được đưa đến $e_2 + x e_1$. Tất cả các ma trận khác đều đến từ ma trận này, nếu ta thay $x$ bằng một giá trị. Vậy tác động được lưu trữ trong ánh xạ tuyến tính $\rho \colon K^2 \to K^2 \otimes K[x]$ với
$$ \rho(e_1) = e_1 \otimes 1 , \qquad \rho(e_2) = e_2 \otimes 1 + e_1 \otimes x . $$ {#eq:tnag-unipotent}

::: definition def:tnag-representation (Biểu diễn)
Cho $G$ là một lược đồ nhóm afin trên $K$. Một *biểu diễn* của $G$ trên một không gian vectơ $V$ là một tác động của nhóm $G(R)$ lên $R$-môđun $V \otimes R$ bởi các ánh xạ $R$-tuyến tính, với mỗi $R$ trong $\mathsf{CAlg}_K$. Với mỗi đồng cấu $u \colon R \to R'$, ánh xạ $1 \otimes u \colon V \otimes R \to V \otimes R'$ phải thỏa mãn $(1 \otimes u)(g z) = u(g) (1 \otimes u)(z)$. Một ánh xạ giữa các biểu diễn là một ánh xạ tuyến tính $f$ sao cho mọi ánh xạ $f \otimes 1_R$ giao hoán với $G(R)$. Phạm trù các biểu diễn hữu hạn chiều là $\operatorname{Rep}_K(G)$.
:::

Ở đây $u(g) = u \circ g$. Với $V$ hữu hạn chiều, một biểu diễn là một đồng cấu $G \to \operatorname{GL}_V$.

::: theorem thm:tnag-comodules (Biểu diễn là đối môđun)
Cho $G$ là một lược đồ nhóm afin trên một trường $K$, $A = \mathcal{O}(G)$, và $V$ là một không gian vectơ có số chiều tùy ý.

1. Các biểu diễn của $G$ trên $V$ tương ứng với các cách biến $V$ thành một [[comodule|đối môđun]] phải trên $A$, theo công thức
$$ g(v \otimes 1) = \sum v_0 \otimes v_1(g) \qquad (g \in G(R), \ v \in V) . $$ {#eq:tnag-action}
2. Một ánh xạ tuyến tính là một ánh xạ giữa các biểu diễn khi và chỉ khi nó là một ánh xạ đối môđun.
3. Tích tensor, biểu diễn tầm thường và đối ngẫu của các biểu diễn là những gì đã cho trong @prop:rphf-comodule-tensor. Vậy $\operatorname{Rep}_K(G)$ là một phạm trù monoidal đối xứng, abel và cứng, với phép đổi chỗ, và vật đơn vị của phạm trù này có đại số các tự đồng cấu là $K$.
:::

::: proof
*Phần 1.* Giả sử một biểu diễn được cho trước. Ánh xạ đồng nhất $1_A$ là một điểm của $G$ trên $A$. Đặt $\rho(v) = 1_A (v \otimes 1) \in V \otimes A$. Mỗi điểm $g \colon A \to R$ là ảnh của $1_A$ qua đồng cấu $g$. Vậy điều kiện về các đồng cấu cho ta $g(v \otimes 1) = (1 \otimes g) \rho(v)$, và đó là @eq:tnag-action. Vì $g$ tác động $R$-tuyến tính nên $\rho$ xác định biểu diễn.

Ngược lại, cho $\rho \colon V \to V \otimes A$ là một ánh xạ tuyến tính bất kỳ. Với $g \in G(R)$, gọi $T_g$ là ánh xạ $R$-tuyến tính của $V \otimes R$ với $T_g(v \otimes 1) = (1 \otimes g) \rho(v)$. Các ánh xạ này thỏa mãn điều kiện về các đồng cấu. Ta tính được
$$ T_g T_h (v \otimes 1) = \bigl( 1 \otimes [g, h] \bigr) (\rho \otimes 1) \rho(v) , \qquad T_{gh}(v \otimes 1) = \bigl( 1 \otimes [g, h] \bigr) (1 \otimes \Delta) \rho(v) . $$
Trong công thức thứ nhất, $h$ được áp dụng cho nhân tử cuối, vì $T_h$ tác động trước. Nếu $\rho$ là một đối tác động thì hai vế phải bằng nhau. Ngược lại, giả sử chúng bằng nhau với mọi $g$ và $h$, rồi lấy $g = i_1$ và $h = i_2$ trong $G(A \otimes A)$. Khi đó $[g, h]$ là ánh xạ đồng nhất, và ta được $(\rho \otimes 1) \rho = (1 \otimes \Delta) \rho$. Phần tử trung hòa tác động lên $V \otimes R$ như ánh xạ đồng nhất khi và chỉ khi $(1 \otimes \varepsilon) \rho = 1_V$. Nếu $\rho$ là một đối tác động thì cả hai luật đều đúng, và mỗi $T_g$ khả nghịch với nghịch đảo $T_{g^{-1}}$. Vậy các biểu diễn chính là các đối tác động.

*Phần 2.* Nếu $f \otimes 1_A$ giao hoán với $1_A \in G(A)$ thì $\rho_W \circ f = (f \otimes 1) \circ \rho_V$. Ngược lại, theo định nghĩa của $T_g$, đẳng thức này cho ta $(f \otimes 1) T_g = T_g (f \otimes 1)$ với mọi $g$.

*Phần 3.* Phần tử $g$ tác động lên $(V \otimes R) \otimes_R (W \otimes R) = V \otimes W \otimes R$ bởi $g \otimes g$. Theo @eq:tnag-action, tác động này đưa $v \otimes w \otimes 1$ đến $\sum v_0 \otimes w_0 \otimes v_1(g) w_1(g)$, và đó là đối tác động trong @eq:rphf-comodule-tensor. Trên đối ngẫu của một không gian hữu hạn chiều $V$, phần tử $g$ tác động bởi $(g \xi)(v) = \xi(g^{-1} v)$. Với $\rho(e_j) = \sum_i e_i \otimes c_{ij}$, ta được $(g e^i)(e_j) = c_{ij}(g^{-1}) = S(c_{ij})(g)$, như trong mệnh đề ấy. Vì $S \circ S = 1$ và phạm trù là đối xứng nên mỗi vật cũng có một vật đối ngẫu phải. Hạt nhân và đối hạt nhân của các ánh xạ đối môđun là các đối môđun, và một tự đồng cấu của $K$ là một vô hướng.
:::

Theo @thm:rphf-finiteness, mỗi biểu diễn của $G$ là hợp của các biểu diễn con hữu hạn chiều của nó. Đại số $A = \mathcal{O}(G)$ với $\rho = \Delta$ là *biểu diễn chính quy*. Theo @eq:tnag-action, điểm $g$ tác động lên một hàm $f$ bởi $(gf)(x) = f(xg)$.

::: example ex:tnag-additive-rep (Hai biểu diễn của $\mathbb{G}_a$)
Đẳng thức @eq:tnag-unipotent cho ta một đối tác động vì $x$ là nguyên thủy. Trong đặc số $p$, phần tử $x^p$ cũng là nguyên thủy. Vậy $\rho(e_2) = e_2 \otimes 1 + e_1 \otimes x^p$ là một biểu diễn khác trên $K^2$, bởi các ma trận $\begin{pmatrix} 1 & r^p \\ 0 & 1 \end{pmatrix}$.
:::

## Biểu diễn trung thành

Cho $V$ là một biểu diễn hữu hạn chiều với một cơ sở $e_1, \dots, e_n$ và $\rho(e_j) = \sum_i e_i \otimes c_{ij}$. Các $c_{ij} \in \mathcal{O}(G)$ là các hệ số ma trận trong @eq:rphf-coefficients. Gọi $C(V) \subseteq \mathcal{O}(G)$ là không gian con sinh bởi chúng. Không gian con này cũng được sinh bởi tất cả các phần tử $\sum \xi(v_0) v_1$ với $v \in V$ và $\xi \in V^*$, nên nó không phụ thuộc vào cơ sở. Đây là một đối đại số con, vì $\Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj}$.

::: definition def:tnag-faithful (Biểu diễn trung thành)
Một biểu diễn của $G$ trên một không gian hữu hạn chiều $V$ là *trung thành* nếu $G \to \operatorname{GL}_V$ là một phép nhúng đóng.
:::

::: lemma lem:tnag-faithful (Tính trung thành và các hệ số)
Ảnh của $\mathcal{O}(\operatorname{GL}_V) \to \mathcal{O}(G)$ là đại số con sinh bởi $C(V)$ và $S(C(V))$. Vậy $V$ là trung thành khi và chỉ khi các phần tử $c_{ij}$ và $S(c_{ij})$ sinh ra đại số $\mathcal{O}(G)$.
:::

::: proof
Ánh xạ này đưa $x_{ij}$ đến $c_{ij}$ và là một đồng cấu đại số Hopf, nên nó đưa $S(x_{ij})$ đến $S(c_{ij})$. Đại số $K[x_{ij}, 1/\det]$ được sinh bởi các $x_{ij}$ và các $S(x_{ij})$: các $S(x_{ij})$ là các hệ số của ma trận nghịch đảo, và định thức của ma trận nghịch đảo là $1/\det$.
:::

::: pitfall pit:tnag-kernel (Một hạt nhân tầm thường)
Nhiều sách gọi một biểu diễn là trung thành nếu $G(R) \to \operatorname{GL}_V(R)$ là đơn ánh với mọi $R$. Một phép nhúng đóng có tính chất này, còn chiều ngược lại cần một định lý về tính phẳng trung thành. Các điểm trên các trường là không đủ: biểu diễn của $\mathbb{G}_a$ bởi $x^p$ trong @ex:tnag-additive-rep là đơn ánh trên các điểm ấy. Hạt nhân của biểu diễn này là $\alpha_p$, và các hệ số của nó chỉ sinh ra $K[x^p]$. Vậy biểu diễn này không trung thành.
:::

::: theorem thm:tnag-algebraic (Nhóm đại số và giới hạn)
Cho $G$ là một lược đồ nhóm afin trên một trường $K$ bất kỳ, và $A = \mathcal{O}(G)$.

1. Lược đồ nhóm afin $G$ là nhóm đại số khi và chỉ khi $G$ có một biểu diễn trung thành hữu hạn chiều.
2. Mỗi tập con hữu hạn của $A$ là tập con của một đại số Hopf con hữu hạn sinh của $A$. Vậy $A$ là hợp có hướng của các đại số Hopf con hữu hạn sinh $A_i$ của nó, và $G(R)$ là giới hạn của các nhóm $G_i(R)$ của các nhóm đại số $G_i$ với $\mathcal{O}(G_i) = A_i$.
:::

::: proof
*Phần 1.* Nếu $V$ là trung thành thì $A$ là một thương của đại số hữu hạn sinh $\mathcal{O}(\operatorname{GL}_V)$. Ngược lại, giả sử $f_1, \dots, f_r$ sinh ra đại số $A$. Theo @thm:rphf-finiteness, chúng thuộc một đối môđun con hữu hạn chiều $V \subseteq A$ đối với $\rho = \Delta$. Cho $e_1, \dots, e_n$ là một cơ sở của $V$ và $\Delta(e_j) = \sum_i e_i \otimes c_{ij}$. Áp dụng $\varepsilon \otimes 1$, ta được
$$ e_j = \sum_i \varepsilon(e_i) \, c_{ij} . $$ {#eq:tnag-regular-coefficients}
Vậy $V \subseteq C(V)$, và các $c_{ij}$ sinh ra $A$. Theo @lem:tnag-faithful, $V$ là trung thành.

*Phần 2.* Một tập con hữu hạn của $A$ là tập con của một đối môđun con $V$ như ở phần 1. Gọi $A_V$ là đại số con sinh bởi các $c_{ij}$ và các $S(c_{ij})$. Theo @eq:tnag-regular-coefficients, $A_V$ chứa $V$. Ta có $\Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj}$, và $\Delta(S(c_{ij})) = \sum_k S(c_{kj}) \otimes S(c_{ik})$ theo @thm:hpfm-antipode. Ta cũng có $S \circ S = 1$. Vậy $\Delta(A_V) \subseteq A_V \otimes A_V$ và $S(A_V) \subseteq A_V$, và $A_V$ là một đại số Hopf con. Các tập sinh hữu hạn của hai đại số con như vậy cùng thuộc một đại số con thứ ba cùng loại, nên hợp này là có hướng. Một đồng cấu $A \to R$ là một họ tương thích gồm các đồng cấu $A_i \to R$, và theo @eq:tnag-group-law, tích được lấy trong mỗi $A_i$. Đó chính là giới hạn.
:::

::: example ex:tnag-limit (Một nhóm không phải là nhóm đại số)
Gọi $\Gamma$ là nhóm tất cả các căn của đơn vị trong $\mathbb{C}$ có cấp là một lũy thừa của 2. Nhóm này là hợp của các nhóm cyclic $\Gamma_k$ có cấp $2^k$. Vậy $D(\Gamma)$ là giới hạn của các nhóm $D(\Gamma_k) \cong \mu_{2^k}$. Phép nhúng $\mathbb{Z}/2^k \cong \Gamma_k \subset \Gamma_{k + 1} \cong \mathbb{Z}/2^{k + 1}$ là phép nhân với 2, nên ánh xạ $\mu_{2^{k + 1}} \to \mu_{2^k}$ là $t \mapsto t^2$. Một điểm của $D(\Gamma)$ là một dãy $(t_0, t_1, \dots)$ với $t_0 = 1$ và $t_{k + 1}^2 = t_k$, như trong @fig:tnag-limit. Nhóm $\Gamma$ không hữu hạn sinh, nên $D(\Gamma)$ không phải là nhóm đại số và không có biểu diễn trung thành hữu hạn chiều nào.
:::

::: figure fig:tnag-limit {fig=f14-tnag-limit width=0.95}
Các điểm của $\mu_1$, $\mu_2$, $\mu_4$ và $\mu_8$ trên $\mathbb{C}$. Mỗi mũi tên là ánh xạ bình phương. Một điểm của giới hạn được đánh dấu: một dãy trong đó mỗi phần tử là bình phương của phần tử tiếp theo.
:::

::: check chk:tnag-representations
1. Một biểu diễn của $\mathbb{G}_m$ trên $K^2$ có $\rho(e_1) = e_1 \otimes x^2$ và $\rho(e_2) = e_2 \otimes x^{-3}$. Biểu diễn này có trung thành không? Câu trả lời thay đổi thế nào nếu ta bỏ $e_2$?
2. Điểm xác định toàn bộ biểu diễn là điểm trên đại số nào?
:::
