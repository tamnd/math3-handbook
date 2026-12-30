---
title: "Đa tạp hữu hạn địa phương"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/08-hsp-locally-finite.md
source_hash: "72b22a6a"
translator: agent
reviewed_by: ""
---

::: definition def:hsp-locally-finite (Đa tạp hữu hạn địa phương) {lean="none: this book found no varieties of algebras in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Một đại số là *hữu hạn địa phương* khi mỗi đại số con của nó sinh bởi một tập hữu hạn đều hữu hạn. Một đa tạp là một **đa tạp hữu hạn địa phương** khi mọi thành viên của nó đều hữu hạn địa phương.
:::

Với một đại số hữu hạn $A$ và $n \geq 1$, lũy thừa $A^{A^n}$ là đại số của mọi ánh xạ $A^n \to A$, với các phép toán lấy theo từng điểm. Nó chứa các phép chiếu $p_1, \dots, p_n$, với $p_i(a_1, \dots, a_n) = a_i$.

::: proposition prop:hsp-locally-finite (Đại số tự do của một đại số hữu hạn) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $A$ là một đại số hữu hạn và $n \geq 1$.

1. Ánh xạ $\bar{t} \mapsto t^A$ là một đẳng cấu từ $F_A(X_n)$ lên đại số con của $A^{A^n}$ sinh bởi $p_1, \dots, p_n$. Vậy $|F_A(X_n)| \leq |A|^{|A|^n}$.
2. Đa tạp $\mathsf{V}(A)$ là hữu hạn địa phương.
:::

::: proof
(1) Cho $h \colon T(X_n) \to A^{A^n}$ là đồng cấu có $h(x_i) = p_i$. Với $a \in A^n$, phép lấy giá trị tại $a$ là phép chiếu từ $A^{A^n}$ lên nhân tử $a$. Theo @prop:hsp-term-preserved (3), $h(t)(a) = t^A(p_1(a), \dots, p_n(a)) = t^A(a)$. Vậy $h(t) = t^A$, và $\ker h = \theta_A(X_n)$. Ảnh của $h$ là một tập con đóng chứa các $p_i$. Ảnh đó nằm trong $\operatorname{Sg}(p_1, \dots, p_n)$, vì tạo ảnh $h^{-1}$ của tập con đóng đó chứa $X_n$. Vậy ảnh đó là $\operatorname{Sg}(p_1, \dots, p_n)$, và @thm:alc-isomorphism (1) cho đẳng cấu. Cận trên đếm mọi ánh xạ $A^n \to A$.

(2) Một đại số con của một thành viên của $\mathsf{V}(A)$ nằm trong $\mathsf{V}(A)$, nên cho $B \in \mathsf{V}(A)$, và cho một tập hữu hạn sinh ra $B$. Nếu $\varnothing$ sinh ra $B$, thì $\{b\}$ cũng vậy, với mỗi $b \in B$, vì $\operatorname{Sg}(\varnothing) \subseteq \operatorname{Sg}(\{b\})$. Vậy có $b_1, \dots, b_n$ với $n \geq 1$ sinh ra $B$. Theo @thm:hsp-free-universal (2), có một đồng cấu $g \colon F_A(X_n) \to B$ với $g(\bar{x}_i) = b_i$. Ảnh của nó là một tập con đóng chứa mỗi $b_i$, nên ảnh đó là $B$. Do đó $|B| \leq |F_A(X_n)|$, là số hữu hạn theo (1).
:::

Vậy các phần tử của $F_A(X_n)$ là các phép toán hạng thức $n$-ngôi của $A$. Theo @thm:hsp-free-universal (2) và nhận xét sau @def:hsp-free-algebra (nhận xét này cho $F_{\mathsf{V}(A)}(X_n) = F_A(X_n)$), đây cũng là đại số tự do trên $n$ phần tử sinh của đa tạp $\mathsf{V}(A)$.

::: example ex:hsp-exponent-two (Nhóm tự do có số mũ hai)
Như trong @sec:hsp-identities, $\mathcal{E} = \operatorname{Mod}(\Sigma_{\mathrm{Grp}} \cup \{xx \approx 1\})$. Theo @ex:hsp-identities, $\mathcal{E} \models xy \approx yx$. Trong $\mathcal{E}$ cũng có $x^{-1} \approx x$, vì $x^{-1} = x^{-1}(xx) = (x^{-1}x)x = x$. Xét tám hạng thức
$$ w_e = x_1^{e_1} x_2^{e_2} x_3^{e_3}, \qquad e \in \{0, 1\}^3 , $$
trong đó $x^0$ thay cho $1$. Tính kết hợp, $xy \approx yx$ và $xx \approx 1$ cho $w_e w_f \approx w_{e + f}$, với $e + f$ lấy theo môđulô $2$ ở mỗi vị trí, và $x^{-1} \approx x$ cùng với $xy \approx yx$ cho $w_e^{-1} \approx w_e$. Các hạng thức $1$ và $x_i$ nằm trong số các $w_e$. Vậy bằng quy nạp theo hạng thức, $\mathcal{E} \models t \approx w_e$ với mỗi hạng thức $t$ theo $x_1, x_2, x_3$ và với ít nhất một $e$, và $F_{\mathcal{E}}(X_3)$ có nhiều nhất tám phần tử. Trong $\mathbb{Z}/2 \in \mathcal{E}$, viết theo lối cộng, $w_e^{\mathbb{Z}/2}(a) = e_1 a_1 + e_2 a_2 + e_3 a_3$. Đây là tám ánh xạ khác nhau, vì $w_e^{\mathbb{Z}/2}$ nhận giá trị $e_i$ tại vectơ đơn vị có $1$ ở vị trí $i$. Vậy tám hạng thức có tám ảnh khác nhau trong $F_{\mathcal{E}}(X_3)$. Vì $\mathbb{Z}/2 \in \mathcal{E}$, ta có $\theta_{\mathcal{E}}(X_3) \subseteq \theta_{\mathbb{Z}/2}(X_3)$. Ngược lại, cho $\mathbb{Z}/2 \models s \approx t$, với $\mathcal{E} \models s \approx w_e$ và $\mathcal{E} \models t \approx w_f$. Khi đó $\mathbb{Z}/2 \models w_e \approx w_f$, nên $e = f$ và $\mathcal{E} \models s \approx t$. Do đó $\theta_{\mathcal{E}}(X_3) = \theta_{\mathbb{Z}/2}(X_3)$.

Theo @prop:hsp-locally-finite, $F_{\mathcal{E}}(X_3)$ là nhóm con gồm tám ánh xạ tuyến tính trong $(\mathbb{Z}/2)^{(\mathbb{Z}/2)^3}$, một lũy thừa có tám nhân tử. Nó đẳng cấu với $(\mathbb{Z}/2)^3$ và có $8$ phần tử, so với cận trên $2^8 = 256$. Cùng lập luận đó với mỗi $n$ cho $2^n$ phần tử và $\operatorname{Id} \mathcal{E} = \operatorname{Id} \mathbb{Z}/2$, nên $\mathcal{E} = \mathsf{V}(\mathbb{Z}/2)$ theo @thm:hsp-birkhoff.
:::

::: example ex:hsp-free-distributive (Dàn phân phối tự do trên ba phần tử sinh)
Cho $\mathbf{2}$ là dàn $0 < 1$, và $\mathrm{DL}$ là đa tạp các dàn phân phối. Theo @exr:alc-si-distributive (3), mỗi dàn phân phối nhúng được vào một tập lũy thừa, tức là vào một lũy thừa của $\mathbf{2}$. Vậy $\mathrm{DL} \subseteq \mathsf{SP}(\mathbf{2})$, và $\mathsf{V}(\mathbf{2}) = \mathrm{DL}$. Theo @prop:hsp-locally-finite, $F_{\mathrm{DL}}(X_3)$ là dàn con của $\mathbf{2}^{\mathbf{2}^3}$ sinh bởi $p_1, p_2, p_3$.

Các phần tử của nó là các phép toán hạng thức dàn ba biến của $\mathbf{2}$. Bằng quy nạp theo hạng thức, mỗi phép toán đó là đơn điệu và nhận giá trị $a$ tại $(a, a, a)$, nên nó không phải là hằng. Chứng minh của @prop:mdi-free-distributive viết mỗi ánh xạ đơn điệu khác hằng thành một hội của các giao của các phép chiếu. Vậy $F_{\mathrm{DL}}(X_3)$ là dàn $A_3$ của mệnh đề đó, và @ex:mdi-free-three liệt kê $18$ phần tử của nó. Với $n = 1, 2, 3, 4$, số phần tử lần lượt là $1, 4, 18, 166$, so với các cận trên $4, 16, 256, 65536$.
:::

::: check chk:hsp-locally-finite

1. @prop:hsp-locally-finite cho cận trên nào đối với $F_{\mathbb{Z}/3}(X_2)$, trong đó $\mathbb{Z}/3$ là nhóm? Nó có bao nhiêu phần tử?
2. Đa tạp $\mathsf{V}(\mathbb{Z})$ của nhóm $(\mathbb{Z}, +, -, 0)$ có hữu hạn địa phương không?
:::
