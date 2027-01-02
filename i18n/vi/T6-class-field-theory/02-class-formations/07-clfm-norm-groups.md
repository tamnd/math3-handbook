---
title: "Các nhóm chuẩn"
source: content/T6-class-field-theory/02-class-formations/07-clfm-norm-groups.md
source_hash: "fafb69ac"
translator: agent
reviewed_by: ""
---

Ánh xạ thuận nghịch biến các câu hỏi về các nhóm con $N_{L/K}C_L$ của $C_K$ thành các câu hỏi về các nhóm Galois. Mục này cho hai câu trả lời. Thứ nhất, nhóm chuẩn của một tầng chuẩn tắc chỉ thấy phần abel lớn nhất của tầng. Thứ hai, trên các tầng abel hữu hạn, ánh xạ $L \mapsto N_{L/K}C_L$ là một ánh xạ dàn đảo ngược các bao hàm. Cả hai câu trả lời chỉ dùng @thm:clfm-reciprocity và phần 1 của @thm:clfm-functorial. Ta không dùng định lý tồn tại nào.

## Các nhóm chuẩn và các tầng abel

Cho $(G, C)$ là một thành hệ lớp, và cho $K$ là một trường. Với một tầng chuẩn tắc $L/K$, ta gọi $N_{L/K}C_L$ là *nhóm chuẩn* của $L/K$. Nó là một nhóm con của $C_K$. Theo @thm:clfm-reciprocity, chỉ số của nó là $|\operatorname{Gal}(L/K)^{\mathrm{ab}}|$, một số hữu hạn.

Với các trường $K \subseteq K' \subseteq L$, chuẩn của Mục 2.6 thỏa mãn
$$ N_{L/K} = N_{K'/K} \circ N_{L/K'} \quad \text{trên } C_L . $$ {#eq:clfm-norm-tower}
Để thấy điều này, cho $t$ chạy qua các đại diện của $G_K/G_{K'}$, và cho $s$ chạy qua các đại diện của $G_{K'}/G_L$. Khi đó các tích $ts$ chạy qua các đại diện của $G_K/G_L$, mỗi lớp kề một lần. Vậy $N_{K'/K}(N_{L/K'}a) = \sum_t \sum_s tsa = N_{L/K}a$. Đặc biệt $N_{L/K}C_L \subseteq N_{K'/K}C_{K'}$, vì $N_{L/K'}$ ánh xạ $C_L$ vào $C_{K'}$.

Một tầng chuẩn tắc $L/K$ là *abel* khi $\operatorname{Gal}(L/K)$ là abel. Cho $L/K$ là một tầng chuẩn tắc, và cho $\Gamma = \operatorname{Gal}(L/K)$. Nhóm con hoán tử $[\Gamma, \Gamma]$ của nó là chuẩn tắc trong $\Gamma$. Theo Mục 2.4, nhóm này bằng $\operatorname{Gal}(L/E)$ với một trường $E$ sao cho $K \subseteq E \subseteq L$. Khi đó $G_E$ là nghịch ảnh của $[\Gamma, \Gamma]$ trong $G_K$, nên $G_E$ là chuẩn tắc trong $G_K$, và
$$ \operatorname{Gal}(E/K) = \Gamma/[\Gamma, \Gamma] = \Gamma^{\mathrm{ab}} . $$
Vậy $E/K$ là một tầng abel. Cho $E'$ là một trường với $K \subseteq E' \subseteq L$. Khi đó $E'/K$ là một tầng abel khi và chỉ khi $\operatorname{Gal}(L/E')$ là chuẩn tắc trong $\Gamma$ với thương abel, tức là khi và chỉ khi $\operatorname{Gal}(L/E') \supseteq [\Gamma, \Gamma]$. Điều này đúng khi và chỉ khi $E' \subseteq E$. Ta gọi $E$ là *mở rộng con abel lớn nhất* của $L/K$.

Định lý tiếp theo là **định lý giới hạn chuẩn** (norm limitation theorem). Nó nói rằng một nhóm chuẩn không thể thấy nhiều hơn mở rộng con abel lớn nhất.

::: theorem thm:clfm-norm-limitation (Giới hạn chuẩn) {lean="none: Mathlib không có thành hệ lớp"}
Cho $L/K$ là một tầng chuẩn tắc của một thành hệ lớp, và cho $E$ là mở rộng con abel lớn nhất của $L/K$. Khi đó
$$ N_{L/K}C_L = N_{E/K}C_E . $$
:::

::: proof
Theo @eq:clfm-norm-tower với $K' = E$, $N_{L/K}C_L \subseteq N_{E/K}C_E$. Theo @thm:clfm-reciprocity cho tầng $L/K$,
$$ [C_K : N_{L/K}C_L] = |\operatorname{Gal}(L/K)^{\mathrm{ab}}| = |\Gamma^{\mathrm{ab}}| . $$
Theo @thm:clfm-reciprocity cho tầng $E/K$, và vì $\operatorname{Gal}(E/K) = \Gamma^{\mathrm{ab}}$ là abel,
$$ [C_K : N_{E/K}C_E] = |\operatorname{Gal}(E/K)| = |\Gamma^{\mathrm{ab}}| . $$
Vậy nhóm nhỏ hơn $N_{L/K}C_L$ có cùng chỉ số hữu hạn trong $C_K$ với nhóm lớn hơn $N_{E/K}C_E$. Do đó hai nhóm bằng nhau.
:::

Phần 1 của @thm:clfm-functorial cho một cách nhìn thứ hai về cùng sự kiện này. Phép chiếu $\pi\colon \Gamma^{\mathrm{ab}} \to \operatorname{Gal}(E/K)$ là một đẳng cấu, và $\operatorname{rec}_{E/K}(a) = \pi\big(\operatorname{rec}_{L/K}(a)\big)$. Vậy hai ánh xạ thuận nghịch có cùng hạt nhân, và các hạt nhân này là hai nhóm chuẩn.

::: pitfall pit:clfm-norm-limitation
Định lý không nói rằng $L/K$ được xác định bởi nhóm chuẩn của nó. Một tầng chuẩn tắc không abel có cùng nhóm chuẩn với mở rộng con abel lớn nhất của nó, và đó là một trường khác. Vậy ánh xạ từ các tầng đến các nhóm chuẩn chỉ là đơn ánh trên các tầng abel. Đây là lý do @prop:clfm-lattice là một phát biểu về các tầng abel.
:::

## Dàn các nhóm chuẩn

Cho $L_1$ và $L_2$ là các trường chứa $K$. *Trường hợp thành* $L_1L_2$ của chúng là trường với $G_{L_1L_2} = G_{L_1} \cap G_{L_2}$. Đây là một nhóm con mở, nên $L_1L_2$ là một trường, và nó là trường nhỏ nhất chứa $L_1$ và $L_2$. Nếu $G_{L_1}$ là chuẩn tắc trong $G_K$, thì $G_{L_1}G_{L_2}$ là một nhóm con mở của $G_K$. Trường $L_1 \cap L_2$ với $G_{L_1 \cap L_2} = G_{L_1}G_{L_2}$ là trường lớn nhất nằm trong $L_1$ và trong $L_2$.

Cho $L_1/K$ và $L_2/K$ là các tầng abel. Khi đó $G_{L_1} \cap G_{L_2}$ và $G_{L_1}G_{L_2}$ là chuẩn tắc trong $G_K$. Ánh xạ $G_K/(G_{L_1} \cap G_{L_2}) \to \operatorname{Gal}(L_1/K) \times \operatorname{Gal}(L_2/K)$ là đơn ánh, nên $L_1L_2/K$ là abel. Nhóm $\operatorname{Gal}(L_1 \cap L_2/K)$ là một thương của $\operatorname{Gal}(L_1/K)$, nên $(L_1 \cap L_2)/K$ là abel.

Ta viết $C$ theo lối cộng, như trong Mục 2.6. Vậy tích của hai nhóm con của $C_K$ là tổng của chúng.

::: proposition prop:clfm-lattice (Dàn các nhóm chuẩn) {lean="none: Mathlib không có thành hệ lớp"}
Cho $K$ là một trường của một thành hệ lớp. Với một tầng abel hữu hạn $L/K$, viết $\mathcal{N}(L) = N_{L/K}C_L$. Cho $L_1/K$ và $L_2/K$ là các tầng abel hữu hạn.

1. $L_1 \subseteq L_2$ khi và chỉ khi $\mathcal{N}(L_2) \subseteq \mathcal{N}(L_1)$. Đặc biệt $\mathcal{N}(L_1) = \mathcal{N}(L_2)$ chỉ khi $L_1 = L_2$.
2. $\mathcal{N}(L_1L_2) = \mathcal{N}(L_1) \cap \mathcal{N}(L_2)$.
3. $\mathcal{N}(L_1 \cap L_2) = \mathcal{N}(L_1) + \mathcal{N}(L_2)$.
4. Cho $D$ là một nhóm con của $C_K$ sao cho $D \supseteq \mathcal{N}(L)$ với một tầng abel hữu hạn $L/K$ nào đó. Khi đó $D = \mathcal{N}(E)$ với đúng một tầng abel $E/K$, và $E \subseteq L$.
5. Một nhóm con $D$ của $C_K$ là nhóm chuẩn $N_{L/K}C_L$ của một tầng chuẩn tắc $L/K$ nào đó khi và chỉ khi $D$ chứa nhóm chuẩn của một tầng chuẩn tắc nào đó. Ánh xạ $E \mapsto \mathcal{N}(E)$ là một song ánh từ các tầng abel hữu hạn trên $K$ lên các nhóm con này.
:::

::: proof
*Một bổ đề.* Cho $M/K$ là một tầng abel hữu hạn, cho $\Gamma = \operatorname{Gal}(M/K)$, và cho $r = \operatorname{rec}_{M/K}\colon C_K \to \Gamma$. Theo @thm:clfm-reciprocity, $r$ là một đồng cấu toàn ánh với hạt nhân $\mathcal{N}(M)$. Cho $E$ là một trường với $K \subseteq E \subseteq M$. Vì $\Gamma$ là abel, $E/K$ là một tầng abel. Ta khẳng định rằng
$$ \mathcal{N}(E) = r^{-1}\big(\operatorname{Gal}(M/E)\big) . $$ {#eq:clfm-norm-preimage}
Phép chiếu $\pi\colon \Gamma \to \operatorname{Gal}(E/K)$ có hạt nhân $\operatorname{Gal}(M/E)$. Theo phần 1 của @thm:clfm-functorial, $\operatorname{rec}_{E/K}(a) = \pi(r(a))$ với $a \in C_K$. Theo @thm:clfm-reciprocity cho $E/K$, $a \in \mathcal{N}(E)$ khi và chỉ khi $\operatorname{rec}_{E/K}(a) = 1$. Điều này đúng khi và chỉ khi $r(a) \in \operatorname{Gal}(M/E)$.

Hai sự kiện biến @eq:clfm-norm-preimage thành mệnh đề. Theo Mục 2.4, $E \mapsto \operatorname{Gal}(M/E)$ là một song ánh từ các trường nằm giữa $K$ và $M$ lên các nhóm con của $\Gamma$, và $E_1 \subseteq E_2$ khi và chỉ khi $\operatorname{Gal}(M/E_2) \subseteq \operatorname{Gal}(M/E_1)$. Vì $r$ là toàn ánh, $H \mapsto r^{-1}(H)$ là một song ánh từ các nhóm con của $\Gamma$ lên các nhóm con của $C_K$ chứa $\ker r$. Nghịch đảo của nó là $D \mapsto r(D)$. Nó giữ các bao hàm theo cả hai chiều, và nó ánh xạ các giao thành các giao. Nó cũng ánh xạ các tích thành các tổng. Thật vậy, $r^{-1}(H_1) + r^{-1}(H_2) \subseteq r^{-1}(H_1H_2)$. Ngược lại, cho $r(a) = h_1h_2$ với $h_i \in H_i$. Chọn $a_1$ với $r(a_1) = h_1$. Khi đó $r(a - a_1) = h_2$, nên $a = a_1 + (a - a_1)$ nằm trong $r^{-1}(H_1) + r^{-1}(H_2)$.

Trong các phần 1 đến 3, ta lấy $M = L_1L_2$. Nó là một tầng abel hữu hạn trên $K$, và nó chứa $L_1$, $L_2$ và $L_1 \cap L_2$. Ta viết $H_i = \operatorname{Gal}(M/L_i)$.

*Phần 1.* Theo @eq:clfm-norm-preimage, $\mathcal{N}(L_2) \subseteq \mathcal{N}(L_1)$ khi và chỉ khi $r^{-1}(H_2) \subseteq r^{-1}(H_1)$. Điều này đúng khi và chỉ khi $H_2 \subseteq H_1$, tức là khi và chỉ khi $L_1 \subseteq L_2$. Nếu hai nhóm chuẩn bằng nhau, thì mỗi trường chứa trường kia, nên $L_1 = L_2$.

*Phần 2.* Nhóm $\operatorname{Gal}(M/L_1L_2)$ là tầm thường, và $H_1 \cap H_2 = (G_{L_1} \cap G_{L_2})/G_M$ cũng tầm thường. Vậy $\mathcal{N}(L_1L_2) = \ker r = r^{-1}(H_1 \cap H_2) = r^{-1}(H_1) \cap r^{-1}(H_2) = \mathcal{N}(L_1) \cap \mathcal{N}(L_2)$.

*Phần 3.* Ta có $\operatorname{Gal}(M/L_1 \cap L_2) = G_{L_1}G_{L_2}/G_M = H_1H_2$. Vậy $\mathcal{N}(L_1 \cap L_2) = r^{-1}(H_1H_2) = r^{-1}(H_1) + r^{-1}(H_2) = \mathcal{N}(L_1) + \mathcal{N}(L_2)$.

*Phần 4.* Lấy $M = L$. Vì $D \supseteq \mathcal{N}(L) = \ker r$, ta có $D = r^{-1}(r(D))$. Theo Mục 2.4, có một trường $E$ với $K \subseteq E \subseteq L$ và $\operatorname{Gal}(L/E) = r(D)$. Theo @eq:clfm-norm-preimage, $\mathcal{N}(E) = r^{-1}(r(D)) = D$. Nếu cũng có $\mathcal{N}(E') = D$ với một tầng abel $E'/K$, thì $E' = E$ theo phần 1.

*Phần 5.* Nếu $D = N_{L/K}C_L$, thì $D$ chứa nhóm chuẩn của tầng chuẩn tắc $L/K$. Ngược lại, cho $D \supseteq N_{L/K}C_L$ với một tầng chuẩn tắc $L/K$. Cho $E_0$ là mở rộng con abel lớn nhất của $L/K$. Theo @thm:clfm-norm-limitation, $D \supseteq \mathcal{N}(E_0)$. Theo phần 4, $D = \mathcal{N}(E)$ với một tầng abel $E/K$, nên $D$ là một nhóm chuẩn. Do đó ánh xạ $E \mapsto \mathcal{N}(E)$ là toàn ánh lên tập các nhóm con này, và nó là đơn ánh theo phần 1.
:::

Phần 5 nói chính xác những nhóm con nào của $C_K$ là nhóm chuẩn: đó là các nhóm con chứa một nhóm chuẩn nào đó. Nó không nói những nhóm con có chỉ số hữu hạn nào chứa một nhóm chuẩn. Các tiên đề của @def:clfm-formation không quyết định điều này. Với $G = \mathbb{Z}_p$ và $C = \mathbb{Z}$ với tác động tầm thường, chứng minh của @ex:clfm-zhat với $\mathbb{Z}_p$ thay cho $\widehat{\mathbb{Z}}$ cho thấy ta có một thành hệ lớp. Ở đó các trường trên $K_1$ là các $K_{p^k}$, mọi tầng đều chuẩn tắc, và chuẩn $N_{K_{p^k}/K_1}$ là phép nhân với $p^k$. Vậy các nhóm chuẩn trong $C_{K_1} = \mathbb{Z}$ là các nhóm $p^k\mathbb{Z}$, và với một số nguyên tố $\ell \neq p$, nhóm con $\ell\mathbb{Z}$ có chỉ số hữu hạn không phải là một nhóm chuẩn. Với các trường địa phương và toàn cục, $C_K$ có một tôpô, và định lý tồn tại nói rằng mỗi nhóm con mở có chỉ số hữu hạn là một nhóm chuẩn. Định lý đó được chứng minh trong các chương về lý thuyết Lubin-Tate và về định lý tồn tại, với nhiều dữ kiện hơn các tiên đề.

::: example ex:clfm-zhat-lattice (Các nhóm chuẩn của các trường hữu hạn)
Lấy thành hệ lớp $(\widehat{\mathbb{Z}}, \mathbb{Z})$ của @ex:clfm-zhat và $K = K_1$. Mọi tầng $K_n/K_1$ đều abel, và $\mathcal{N}(K_n) = n\mathbb{Z}$, vì chuẩn là phép nhân với $n$. Phần 1 của @prop:clfm-lattice nói rằng $K_m \subseteq K_n$ khi và chỉ khi $n\mathbb{Z} \subseteq m\mathbb{Z}$, tức là khi và chỉ khi $m \mid n$. Điều này phù hợp với @ex:clfm-zhat.

Lấy $L_1 = K_4$ và $L_2 = K_6$. Khi đó $G_{K_4} \cap G_{K_6} = 4\widehat{\mathbb{Z}} \cap 6\widehat{\mathbb{Z}} = 12\widehat{\mathbb{Z}}$ và $4\widehat{\mathbb{Z}} + 6\widehat{\mathbb{Z}} = 2\widehat{\mathbb{Z}}$. Vậy $K_4K_6 = K_{12}$ và $K_4 \cap K_6 = K_2$. Các phần 2 và 3 cho
$$ \mathcal{N}(K_{12}) = 12\mathbb{Z} = 4\mathbb{Z} \cap 6\mathbb{Z} , \qquad \mathcal{N}(K_2) = 2\mathbb{Z} = 4\mathbb{Z} + 6\mathbb{Z} . $$
Với phần 4, cho $D = 2\mathbb{Z} \supseteq 12\mathbb{Z} = \mathcal{N}(K_{12})$. Theo @ex:clfm-zhat-rec, $\operatorname{rec}_{K_{12}/K_1}(a) = aF_{K_1} = a + 12\widehat{\mathbb{Z}}$. Vậy $\operatorname{rec}_{K_{12}/K_1}(D) = 2\widehat{\mathbb{Z}}/12\widehat{\mathbb{Z}} = \operatorname{Gal}(K_{12}/K_2)$, và trường của phần 4 là $E = K_2$. Thật vậy, $\mathcal{N}(K_2) = 2\mathbb{Z} = D$.
:::

::: check chk:clfm-norm-groups
1. Trong @thm:clfm-norm-limitation, chứng minh dùng sự kiện $\operatorname{Gal}(E/K)$ là abel ở đâu?
2. Cho $L/K$ là một tầng chuẩn tắc với $\operatorname{Gal}(L/K) \cong S_3$. Chỉ số của $N_{L/K}C_L$ trong $C_K$ là bao nhiêu?
3. Trong @ex:clfm-zhat-lattice, trường $E$ nào có $\mathcal{N}(E) = 3\mathbb{Z}$, và nó có nằm trong $K_{12}$ không?
:::
