---
title: "Những ánh xạ nào đến từ đại số?"
source: content/G12-lie-groups/04-lie-correspondence/01-lcor-opening.md
source_hash: "8d226468"
translator: agent
reviewed_by: ""
---

Cho $\rho \colon SU(2) \to SO(3)$ là phép phủ của @thm:lgp-su2-so3. Ta viết các phần tử của $SU(2)$ thành các quaternion đơn vị $q$, và $\rho(q)$ là phép quay $v \mapsto qv\bar q$ của không gian các quaternion thuần ảo. Vi phân $d\rho_1 \colon \mathfrak{su}(2) \to \mathfrak{so}(3)$ là một đẳng cấu. Vậy ánh xạ ngược
$$ \varphi = (d\rho_1)^{-1} \colon \mathfrak{so}(3) \to \mathfrak{su}(2) $$
cũng là một đồng cấu giữa các đại số Lie. Ánh xạ $d\rho_1$ đến từ một đồng cấu giữa các nhóm. $\varphi$ có như vậy không?

::: example ex:lcor-no-inverse (Một đẳng cấu mà không đồng cấu nào cho)
Giả sử rằng $F \colon SO(3) \to SU(2)$ là một đồng cấu giữa các nhóm Lie với $dF_I = \varphi$. Khi đó $F \circ \rho$ là một đồng cấu từ $SU(2)$ đến chính nó, và vi phân của nó tại $1$ là $\varphi \circ d\rho_1$, tức là ánh xạ đồng nhất. Ánh xạ đồng nhất của $SU(2)$ có cùng vi phân. Vì $SU(2)$ liên thông, @thm:lgp-homomorphism cho $F \circ \rho = \mathrm{id}$. Nhưng $\rho(-1) = I = \rho(1)$, nên $F(\rho(-1)) = F(\rho(1))$. Điều này nói rằng $-1 = 1$, và đó là điều sai. Vậy không có $F$ nào như thế.
:::

Để thấy chỗ hỏng, hãy thử dựng $F$. Một đồng cấu có vi phân $\varphi$ phải đưa $\exp X$ đến $\exp \varphi(X)$. Khi đó phép xoay góc $\theta$ quanh trục $\mathbf{n}$ đi đến quaternion $\cos(\theta/2) + \sin(\theta/2)\mathbf{n}$. Với các góc nhỏ, đây là một quy tắc tốt. Hãy theo nó dọc theo đường gồm các phép xoay quanh một trục, từ $0$ đến $2\pi$. Đường của các phép quay trở lại $I$, còn đường của các quaternion kết thúc tại $-1$. Vậy quy tắc cho hai giá trị tại $I$.

Vấn đề nằm ở một vòng. Nếu vòng gồm các phép xoay ấy có thể co về một điểm trong $SO(3)$ thì điểm cuối trong $SU(2)$ sẽ di chuyển liên tục trong lúc co. Nó sẽ ở lại trong tập $\rho^{-1}(I) = \{1, -1\}$, nên nó không hề di chuyển, và với vòng hằng nó là $1$. Vì nó là $-1$, vòng ấy không thể co lại được.

Ta sẽ chứng minh rằng các vòng là vấn đề duy nhất. Bảng sau cho các kết quả chính của chương này. Trong bảng, $\mathfrak{g}$ và $\mathfrak{h}$ là các đại số Lie của $G$ và $H$.

| Đại số | Nhóm | Ở đâu |
| --- | --- | --- |
| một đại số con của $\mathfrak{g}$ | đúng một nhóm con Lie liên thông của $G$ | @thm:lcor-subgroup |
| một đồng cấu $\mathfrak{g} \to \mathfrak{h}$ | đúng một đồng cấu $G \to H$, nếu $G$ đơn liên | @thm:lcor-integrate |
| một đại số Lie thực hữu hạn chiều | đúng một nhóm Lie đơn liên, sai khác một đẳng cấu | @thm:lcor-lie-third |
| cũng đại số ấy | các thương của nhóm này theo các nhóm con rời rạc nằm trong tâm của nó | @cor:lcor-equivalence |

Các kết quả này cùng nhau là **tương ứng Lie**. Một không gian là [[simply-connected-space|đơn liên]] khi nó liên thông đường và mỗi vòng trong nó có thể co về một điểm (@def:fgrp-simply-connected). Vậy một nhóm đơn liên luôn liên thông.

Ta dùng đi dùng lại hai sự kiện. Một đồng cấu $F$ giữa các nhóm Lie thỏa mãn $F(\exp X) = \exp dF_e(X)$. Hai đồng cấu từ một nhóm liên thông có cùng vi phân tại $e$ thì bằng nhau. Cả hai đều là các phần của @thm:lgp-homomorphism.

::: check chk:lcor-opening
1. Cho $\gamma(\theta)$ là phép xoay góc $\theta$ quanh trục $\mathbf{n}$, với $0 \le \theta \le 6\pi$. Đường của các quaternion nằm trên nó kết thúc ở đâu, nếu nó bắt đầu tại $1$?
2. Đồng cấu $SU(2) \to SO(3)$ nào có vi phân $0$?
3. Với $c \in \mathbb{R}$, ánh xạ $x \mapsto cx$ là một đồng cấu của đại số Lie $\mathbb{R}$. Với những $c$ nào thì nó là vi phân của một đồng cấu từ nhóm đường tròn $U(1)$ đến chính nó, nếu ta viết đại số của $U(1)$ là $i\mathbb{R}$?
:::
