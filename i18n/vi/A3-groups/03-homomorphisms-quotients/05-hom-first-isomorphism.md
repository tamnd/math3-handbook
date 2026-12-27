---
title: Định lý đẳng cấu thứ nhất
source: content/A3-groups/03-homomorphisms-quotients/05-hom-first-isomorphism.md
source_hash: "d58d5a9a"
translator: agent
reviewed_by: ""
---

Trong @fig:hom-fibres, phép rút gọn $\mathbb{Z}/12 \to \mathbb{Z}/4$ dán các lớp kề của hạt nhân của nó lại, và mỗi lớp kề đi tới một phần tử của $\mathbb{Z}/4$. Vậy các lớp kề của hạt nhân tương ứng một một với ảnh, và song ánh này tôn trọng phép cộng. Điều này đúng với mọi đồng cấu, và đó là công cụ chính của chương.

## Ánh xạ đi ra từ một nhóm thương

::: proposition prop:hom-universal (Ánh xạ đi ra từ một nhóm thương)
Cho $N$ là một nhóm con chuẩn tắc của $G$, và cho $\varphi : G \to H$ là một đồng cấu với $N \subseteq \ker \varphi$. Khi đó có đúng một đồng cấu $\bar\varphi : G/N \to H$ với $\bar\varphi(aN) = \varphi(a)$ với mọi $a$, tức là với $\bar\varphi \circ \pi = \varphi$. Ảnh của nó là $\operatorname{im} \varphi$, và hạt nhân của nó là $\{aN : a \in \ker \varphi\}$.
:::

::: proof
Nếu $aN = bN$ thì $a^{-1}b \in N \subseteq \ker \varphi$, nên $\varphi(a) = \varphi(b)$ theo @prop:hom-injective-kernel. Theo @prop:well-defined-quotient-map, có đúng một hàm $\bar\varphi$ với $\bar\varphi(aN) = \varphi(a)$. Nó là một đồng cấu: $\bar\varphi((aN)(bN)) = \bar\varphi(abN) = \varphi(ab) = \varphi(a)\varphi(b)$. Các giá trị của nó là các giá trị của $\varphi$, và $\bar\varphi(aN) = e$ khi và chỉ khi $a \in \ker \varphi$.
:::

::: lean prop:hom-universal
:::

## Định lý

::: theorem thm:hom-first-isomorphism (Định lý đẳng cấu thứ nhất)
Cho $\varphi : G \to H$ là một đồng cấu. Khi đó
$$ G/\ker \varphi \cong \operatorname{im} \varphi , $$
qua đẳng cấu $\bar\varphi(a \ker \varphi) = \varphi(a)$.
:::

::: proof
Lấy $N = \ker \varphi$, là chuẩn tắc theo @prop:hom-kernel-normal, trong @prop:hom-universal. Ánh xạ $\bar\varphi$ là một đồng cấu lên $\operatorname{im} \varphi$. Hạt nhân của nó là $\{aN : a \in N\} = \{N\}$, chỉ chứa phần tử đơn vị của $G/N$, nên $\bar\varphi$ là đơn ánh theo @prop:hom-injective-kernel.
:::

::: lean thm:hom-first-isomorphism
:::

@fig:hom-first-isomorphism vẽ định lý dưới dạng một tam giác. Ánh xạ $\varphi$ là ánh xạ thương $\pi$, ánh xạ dán mỗi lớp kề của hạt nhân thành một điểm, theo sau là đẳng cấu $\bar\varphi$. Với $G$ hữu hạn, định lý chứa @eq:hom-count, vì $|G|/|\ker \varphi| = |\operatorname{im} \varphi|$.

::: figure fig:hom-first-isomorphism {fig=a3-hom-first-isomorphism width=0.9}
Định lý đẳng cấu thứ nhất. Bên trái: một đồng cấu $\varphi$ phân tích thành ánh xạ thương $\pi : G \to G/\ker \varphi$ theo sau là đẳng cấu $\bar\varphi$. Bên phải: trường hợp $\det$ trên $\mathrm{GL}_n(\mathbb{R})$, với hạt nhân $\mathrm{SL}_n(\mathbb{R})$ và ảnh $\mathbb{R}^{\times}$.
:::

Để chứng minh rằng một nhóm thương $G/N$ đẳng cấu với một nhóm $H$ đã biết, hãy tìm một đồng cấu từ $G$ lên $H$ với hạt nhân $N$. Khi đó định lý làm phần còn lại, và ta không bao giờ phải tính toán với các lớp kề.

::: example ex:hom-first-isomorphism (Nhận diện các nhóm thương)
1. Ánh xạ $x \mapsto (\cos 2\pi x, \sin 2\pi x)$, viết là $x \mapsto e^{2\pi i x}$ bằng số phức, là một đồng cấu từ $(\mathbb{R}, +)$ lên nhóm đường tròn, tức là các số phức có giá trị tuyệt đối 1 với phép nhân. Hạt nhân của nó là $\mathbb{Z}$. Vậy $\mathbb{R}/\mathbb{Z}$ đẳng cấu với nhóm đường tròn, như @fig:hom-circle-quotient gợi ý.
2. $\det : \mathrm{GL}_n(\mathbb{R}) \to \mathbb{R}^{\times}$ là toàn ánh với hạt nhân $\mathrm{SL}_n(\mathbb{R})$, nên $\mathrm{GL}_n(\mathbb{R})/\mathrm{SL}_n(\mathbb{R}) \cong \mathbb{R}^{\times}$. Hai ma trận nằm trong cùng một lớp kề của $\mathrm{SL}_n(\mathbb{R})$ khi và chỉ khi chúng có cùng định thức. @fig:hom-det-level-sets vẽ các lớp kề này trên các ma trận đường chéo.
3. Với $n \geq 2$, $\operatorname{sgn} : S_n \to \{1, -1\}$ là toàn ánh với hạt nhân $A_n$, nên $S_n/A_n$ có cấp 2.
4. Với một phần tử $g$ cấp $m$, ánh xạ $k \mapsto g^k$ từ $\mathbb{Z}$ lên $\langle g \rangle$ có hạt nhân $m\mathbb{Z}$. Vậy $\langle g \rangle \cong \mathbb{Z}/m$. Nếu $g$ có cấp vô hạn thì hạt nhân là $\{0\}$ và $\langle g \rangle \cong \mathbb{Z}$. Mọi nhóm cyclic đều đẳng cấu với $\mathbb{Z}$ hoặc với một $\mathbb{Z}/m$ nào đó.
5. Phép rút gọn $\mathbb{Z}/12 \to \mathbb{Z}/4$ là toàn ánh với hạt nhân $\{0, 4, 8\}$, nên nhóm thương của @ex:hom-quotients đẳng cấu với $\mathbb{Z}/4$.
:::

::: figure fig:hom-det-level-sets {fig=a3-hom-det-level-sets width=0.55}
Giao của các lớp kề của $\mathrm{SL}_2(\mathbb{R})$ với các ma trận đường chéo khả nghịch $\operatorname{diag}(a, b)$. Lớp kề có định thức $c$ cắt chúng theo hypebol $ab = c$. Cặp nhánh xanh lam đậm là $c = 1$, tức là các ma trận đường chéo thuộc $\mathrm{SL}_2(\mathbb{R})$. Hai điểm $\operatorname{diag}(2, 1)$ và $\operatorname{diag}(1, 2)$ nằm trong cùng một lớp kề.
:::

## Đếm các đồng cấu

Định lý giới hạn các đồng cấu giữa các nhóm hữu hạn. Nếu $\varphi : G \to H$ là một đồng cấu thì $|\operatorname{im} \varphi|$ chia hết $|G|$, vì nó bằng $[G : \ker \varphi]$, và nó chia hết $|H|$ theo định lý Lagrange. Chẳng hạn, một đồng cấu từ $S_3$ tới $\mathbb{Z}/4$ có ảnh cấp 1 hoặc 2. Một ảnh cấp 2 cần một hạt nhân cấp 3, tức là $A_3$, và khi đó ánh xạ được xác định: nó đưa $A_3$ tới $0$ và các chuyển vị tới $2$. Vậy có đúng hai đồng cấu từ $S_3$ tới $\mathbb{Z}/4$.

::: check chk:hom-first-isomorphism
1. Hãy dùng định lý đẳng cấu thứ nhất để chứng minh rằng $\mathbb{C}^{\times}/\{z : |z| = 1\}$ đẳng cấu với các số thực dương với phép nhân.
2. Có đồng cấu nào từ $\mathbb{Z}/6$ lên $S_3$ không?
3. Hạt nhân của ánh xạ $\mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$, $(a, b) \mapsto a + b$, là gì, và định lý cho ta điều gì?
:::
