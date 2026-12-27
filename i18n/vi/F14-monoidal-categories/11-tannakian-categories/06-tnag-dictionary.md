---
title: "Một từ điển"
source: content/F14-monoidal-categories/11-tannakian-categories/06-tnag-dictionary.md
source_hash: "82f12773"
translator: agent
reviewed_by: ""
---

Nhóm $\operatorname{SL}_2$ có vô hạn biểu diễn bất khả quy trên $\mathbb{C}$. Nhưng mọi biểu diễn đều có thể được xây dựng từ mặt phẳng bằng các tích tensor, các tổng và các thương con. Làm thế nào để thấy một tính chất của nhóm trong phạm trù của nó?

Trong mục này, $G$ là một lược đồ nhóm afin trên một trường $K$ bất kỳ, $A = \mathcal{O}(G)$, mọi biểu diễn đều hữu hạn chiều, và $\langle V \rangle$ có nghĩa như trong @sec:tnag-coalgebra. Công cụ chính là không gian $C(V)$ các hệ số ma trận.

::: lemma lem:tnag-coefficients (Các hệ số quyết định các thương con)
Cho $V$ và $W$ là các biểu diễn của $G$.

1. Biểu diễn $W$ thuộc $\langle V \rangle$ khi và chỉ khi $C(W) \subseteq C(V)$.
2. Ta có $C(V \oplus W) = C(V) + C(W)$ và $C(V^*) = S(C(V))$. Không gian $C(V \otimes W)$ là không gian $C(V) \, C(W)$ sinh bởi các tích.
3. Mỗi tập con hữu hạn của $A$ được chứa trong $C(U)$ với một biểu diễn $U$ nào đó.
:::

::: proof
*Phần 1.* Một tổng $V^m$ có các hệ số của $V$. Trong một cơ sở mở rộng một cơ sở của một đối môđun con, các hệ số của đối môđun con và của thương đều thuộc các hệ số của cả đối môđun. Vậy $C(W) \subseteq C(V)$ với $W \in \langle V \rangle$. Ngược lại, giả sử $C(W) \subseteq D$ với $D = C(V)$. Khi đó $V$ và $W$ là các đối môđun trên đối đại số hữu hạn chiều $D$. Theo @prop:rphf-dual-modules, chúng là các môđun trên đại số $D^*$, với cùng các môđun con. Một phần tử $a \in D^*$ tác động như $0$ trên $V$ có $a(c_{ij}) = 0$ với mọi hệ số của $V$, nên $a = 0$. Do đó $a \mapsto (a e_1, \dots, a e_n)$ là một ánh xạ môđun đơn ánh $D^* \to V^n$. Môđun $W$ là một thương của $(D^*)^m$ với một $m$ nào đó, nên $W$ là một thương con của $V^{nm}$.

*Phần 2.* Ta thấy khẳng định đầu trong một cơ sở. Hai khẳng định còn lại là các công thức của @prop:rphf-comodule-tensor.

*Phần 3.* Theo @thm:rphf-finiteness, tập con ấy được chứa trong một đối môđun con hữu hạn chiều $U$ của $A$, và $U \subseteq C(U)$ theo @eq:tnag-regular-coefficients.
:::

::: proposition prop:tnag-finite (Nhóm hữu hạn)
Lược đồ nhóm $G$ là hữu hạn, tức là $A$ hữu hạn chiều, khi và chỉ khi $\operatorname{Rep}_K(G) = \langle V \rangle$ với một biểu diễn $V$ nào đó.
:::

::: proof
Nếu $A$ hữu hạn chiều, ta lấy biểu diễn chính quy $V = A$. Khi đó $V \subseteq C(V)$ theo @eq:tnag-regular-coefficients, nên $C(V) = A$, và phần 1 của @lem:tnag-coefficients cho ta khẳng định. Ngược lại, giả sử $\operatorname{Rep}_K(G) = \langle V \rangle$. Theo các phần 1 và 3, mỗi phần tử của $A$ thuộc $C(V)$, và không gian này hữu hạn chiều.
:::

## Vật sinh tensor

::: definition def:tnag-tensor-generator (Vật sinh tensor)
Cho $\mathcal{C}$ là một phạm trù Tannaka trung hòa. Một vật $X$ được gọi là một **vật sinh tensor** của $\mathcal{C}$ nếu mỗi vật là một thương con của một tổng trực tiếp hữu hạn các vật $X^{\otimes m} \otimes (X^*)^{\otimes n}$ với $m, n \geq 0$.
:::

::: proposition prop:tnag-algebraic (Các vật sinh tensor là các biểu diễn trung thành)
Một biểu diễn $V$ của $G$ là một vật sinh tensor của $\operatorname{Rep}_K(G)$ khi và chỉ khi $V$ trung thành theo nghĩa của @def:tnag-faithful. Vậy $G$ là nhóm đại số khi và chỉ khi $\operatorname{Rep}_K(G)$ có một vật sinh tensor.
:::

::: proof
Với $N \geq 0$, gọi $E_N$ là tổng trực tiếp của mọi $V^{\otimes m} \otimes (V^*)^{\otimes n}$ với $m, n \leq N$. Một biểu diễn $W$ là một thương con của một tổng hữu hạn các tích tensor như thế khi và chỉ khi $W \in \langle E_N \rangle$ với một $N$ nào đó. Theo @lem:tnag-coefficients, điều đó có nghĩa là $C(W) \subseteq C(E_N)$, và $C(E_N) = \sum_{m, n \leq N} C(V)^m \, S(C(V))^n$. Các không gian này tăng theo $N$. Vì $A$ giao hoán nên hợp của chúng là đại số con sinh bởi $C(V)$ và $S(C(V))$. Theo @lem:tnag-faithful, đại số con đó là ảnh của $\mathcal{O}(\operatorname{GL}_V)$.

Nếu $V$ trung thành thì hợp ấy là $A$. Mỗi $C(W)$ hữu hạn chiều, nên $C(W)$ được chứa trong một $C(E_N)$, và $V$ là một vật sinh tensor. Ngược lại, giả sử $V$ là một vật sinh tensor, và lấy $f \in A$. Theo phần 3 của @lem:tnag-coefficients, $f \in C(W)$ với một $W$ nào đó, nên $f$ thuộc hợp ấy. Do đó $\mathcal{O}(\operatorname{GL}_V) \to A$ là toàn ánh. Khẳng định cuối suy ra từ phần 1 của @thm:tnag-algebraic.
:::

::: example ex:tnag-generators (Ba vật sinh tensor)
1. Mặt phẳng $K^2$ là một vật sinh tensor đối với $\operatorname{SL}_2$, vì $a, b, c, d$ sinh ra $\mathcal{O}(\operatorname{SL}_2)$. Sai khác dấu, biểu diễn đối ngẫu có cùng các hệ số ma trận. Vậy mỗi biểu diễn là một thương con của một tổng các lũy thừa $V^{\otimes m}$.
2. Đối với $\mathbb{G}_m$, đường thẳng bậc 1 là một vật sinh tensor. Ở đây cần đến đối ngẫu để có các bậc âm.
3. Mặt phẳng của @eq:tnag-unipotent có các hệ số $1$ và $x$. Đó là một vật sinh tensor đối với $\mathbb{G}_a$ trên mỗi trường.
:::

## Các đồng cấu

Cho $G'$ là một lược đồ nhóm afin khác và $A' = \mathcal{O}(G')$. Một đồng cấu $f \colon G \to G'$ biến một biểu diễn $V$ của $G'$ thành một biểu diễn $f^* V$ của $G$ trên cùng không gian: phần tử $g$ tác động như $f(g)$. Viết qua $\varphi \colon A' \to A$ thì đối tác động là $(1 \otimes \varphi) \circ \rho$. Vậy $C(f^* V) = \varphi(C(V))$.

::: proposition prop:tnag-homomorphisms (Đồng cấu và hàm tử)
Gọi $\omega$ và $\omega'$ là các hàm tử quên của $\operatorname{Rep}_K(G)$ và $\operatorname{Rep}_K(G')$.

1. Mỗi hàm tử $K$-tuyến tính, monoidal mạnh và đối xứng $F \colon \operatorname{Rep}_K(G') \to \operatorname{Rep}_K(G)$ với $\omega \circ F = \omega'$ như các hàm tử monoidal là $f^*$ với đúng một đồng cấu $f \colon G \to G'$.
2. Đồng cấu $f$ là một phép nhúng đóng khi và chỉ khi mỗi biểu diễn của $G$ là một thương con của $f^* V$ với một biểu diễn $V$ nào đó của $G'$.
3. Đồng cấu $\varphi$ là đơn ánh khi và chỉ khi với mỗi biểu diễn $V$ của $G'$, mỗi biểu diễn con của $f^* V$ cũng là một biểu diễn con của $V$. Trong trường hợp này, $f^*$ là đầy đủ.
:::

::: proof
*Phần 1.* Cho $g \in G(R)$. Các tác động của $g$ lên các không gian $\omega(F(V)) \otimes R = \omega'(V) \otimes R$ lập thành một tự đẳng cấu tự nhiên monoidal của $\omega'_R$. Theo @thm:tnag-recover, đó là các tác động của đúng một $f(g) \in G'(R)$. Ánh xạ $f$ tương thích với các tích và tự nhiên theo $R$. Vậy $f$ là một đồng cấu, và $F = f^*$.

*Phần 2.* Giả sử $\varphi$ là toàn ánh và $W$ là một biểu diễn của $G$. Không gian hữu hạn chiều $C(W)$ được chứa trong $\varphi(D)$ với một không gian con hữu hạn chiều $D$ nào đó, và theo @lem:tnag-coefficients, $D \subseteq C(U)$ với một biểu diễn $U$ nào đó của $G'$. Vậy $C(W) \subseteq C(f^* U)$, và $W$ là một thương con của $(f^* U)^m = f^*(U^m)$. Ngược lại, mỗi phần tử của $A$ thuộc một $C(W)$ nào đó. Nếu $W$ là một thương con của $f^* V$ thì $C(W) \subseteq \varphi(C(V))$. Vậy $\varphi$ là toàn ánh.

*Phần 3.* Giả sử $\varphi$ là đơn ánh, và ta xem $\varphi$ như một phép nhúng. Cho $U \subseteq V$ là một biểu diễn con đối với $G$. Khi đó $\rho(U) \subseteq (U \otimes A) \cap (V \otimes A') = U \otimes A'$, nên $U$ là một biểu diễn con đối với $G'$. Nếu $h \colon V \to W$ là một ánh xạ giữa các biểu diễn của $G$ thì đồ thị của $h$ là một biểu diễn con của $f^*(V \oplus W)$. Vậy đồ thị ấy cũng là một biểu diễn con đối với $G'$, và $h$ là một ánh xạ giữa các biểu diễn của $G'$. Do đó $f^*$ là đầy đủ.

Ngược lại, giả sử điều kiện về các biểu diễn con đúng, và lấy $b \in \ker \varphi$. Cho $D \subseteq A'$ là một đối môđun con hữu hạn chiều với $b \in D$. Ánh xạ $\varphi \colon f^* D \to A$ là một ánh xạ giữa các biểu diễn của $G$, từ $f^* D$ đến biểu diễn chính quy, vì $\Delta \circ \varphi = (\varphi \otimes 1)(1 \otimes \varphi) \Delta$. Vậy hạt nhân $J$ của nó là một biểu diễn con của $f^* D$. Theo điều kiện, $\Delta(J) \subseteq J \otimes A'$. Vì $\varepsilon = \varepsilon \circ \varphi$ bằng $0$ trên $J$ nên $b = (\varepsilon \otimes 1) \Delta(b) = 0$.
:::

Một $\varphi$ đơn ánh có ý nghĩa gì đối với các nhóm? Khi đó $A$ là phẳng trung thành trên $A'$. Đối với các đại số hữu hạn sinh, có một chứng minh trong [@milne2017], và sách này dẫn đến [@waterhouse1979] và [@takeuchi1972] để biết thêm. Vậy $f$ là một *ánh xạ thương*: với mỗi $g' \in G'(R)$, có một đại số phẳng trung thành $R'$ trên $R$ và một phần tử của $G(R')$ được đưa đến ảnh của $g'$ trong $G'(R')$. Ta phát biểu điều này không kèm chứng minh và không dùng đến nó. Đối với $\mathbb{G}_m \to \mathbb{G}_m$, $t \mapsto t^2$, ánh xạ $\varphi(x) = x^2$ là đơn ánh. Điểm $2 \in \mathbb{Q}^\times$ không phải là một bình phương trong $\mathbb{Q}$, nhưng là một bình phương trong $R' = \mathbb{Q}(\sqrt{2})$.

::: check chk:tnag-dictionary
1. Cho $f \colon 1 \to G$ là đồng cấu từ nhóm tầm thường. Các phần 2 và 3 của @prop:tnag-homomorphisms nói gì về $f$?
2. Với những $n$ nào, đường thẳng bậc $n$ là một vật sinh tensor đối với $\mu_6$?
:::
