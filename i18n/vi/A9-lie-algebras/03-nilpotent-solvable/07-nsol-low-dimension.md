---
title: "Các đại số Lie ba chiều"
source: content/A9-lie-algebras/03-nilpotent-solvable/07-nsol-low-dimension.md
source_hash: "1188a9bb"
translator: agent
reviewed_by: ""
---

Chương 1 đã tìm ra hai đại số Lie có số chiều $2$: đại số abel và đại số với $[x, y] = y$. Cả hai đều giải được. Với số chiều $3$ trên $\mathbb{C}$ các định lý của chương này phân loại mọi đại số Lie theo số chiều của $[L, L]$ (@fig:nsol-dim-three). Trong danh sách, các móc của các vectơ cơ sở không được ghi ra là $0$, ngoài quy tắc $[u, v] = -[v, u]$.

::: proposition prop:nsol-dim-three (Các đại số Lie ba chiều) {lean="none: a classification up to isomorphism; Mathlib has no classification of Lie algebras of dimension three"}
Cho $L$ là một đại số Lie có số chiều $3$ trên $\mathbb{C}$. Khi đó $L$ đẳng cấu với đúng một trong các đại số sau, mỗi đại số có một cơ sở $x, y, z$.

1. $\dim [L, L] = 0$: đại số abel.
2. $\dim [L, L] = 1$ và $[L, L] \subseteq Z(L)$: đại số Heisenberg, với $[x, y] = z$.
3. $\dim [L, L] = 1$ và $[L, L] \not\subseteq Z(L)$: đại số với $[x, y] = y$, cộng thêm đường thẳng $\mathbb{C}z$ nằm trong tâm.
4. $\dim [L, L] = 2$: hoặc đại số $L_\mu$ với $[x, y] = y$ và $[x, z] = \mu z$, với một $\mu \ne 0$ nào đó, hoặc đại số với $[x, y] = y$ và $[x, z] = y + z$. Ở đây $L_\mu$ đẳng cấu với $L_\nu$ khi và chỉ khi $\nu = \mu$ hoặc $\nu = 1/\mu$.
5. $\dim [L, L] = 3$: đại số $\mathfrak{sl}_2$.
:::

::: figure fig:nsol-dim-three {fig=a9-nsol-dim-three width=0.95}
Các đại số Lie có số chiều $3$ trên $\mathbb{C}$ trong năm cột, theo số chiều $0$, $1$, $2$ hoặc $3$ của $[L, L]$, trong đó cột cho số chiều $1$ được tách làm hai. Mỗi ô cho các móc khác không của một cơ sở $x, y, z$. Cột cho số chiều $2$ chứa họ $L_\mu$, một đại số cho mỗi cặp $\{\mu, 1/\mu\}$, và đại số có một khối Jordan.
:::

::: proof
Mỗi đại số đều tồn tại. Chương 1 cho đại số abel, $\mathfrak{sl}_2$ và đại số Heisenberg $\mathfrak{n}_3$. Đại số ở mục 3 là không gian sinh bởi $E_{11}, E_{12}, E_{33}$ trong $\mathfrak{gl}_3$. Với mục 4, cho $\varphi$ là một ma trận $2 \times 2$ khả nghịch, và trong $\mathfrak{gl}_3$ cho $x$ là ma trận khối có $\varphi$ ở góc trên bên trái và $0$ ở mọi chỗ khác. Khi đó $[x, E_{13}]$ và $[x, E_{23}]$ là các cột $\varphi e_1$ và $\varphi e_2$ đặt ở cột $3$. Với $\varphi = \operatorname{diag}(1, \mu)$ ta được $L_\mu$, và với $\varphi = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ ta được đại số cuối cùng của mục này. Mỗi đại số là một đại số con của $\mathfrak{gl}_3$, nên đồng nhất thức Jacobi đúng. Một phép đẳng cấu chuyển $[L, L]$ lên $[L, L]$ và $Z(L)$ lên $Z(L)$, nên các đại số ở các mục khác nhau không đẳng cấu.

Mục 2 và mục 3. Cho $[L, L] = \mathbb{C}z$. Nếu $z$ nằm trong tâm, mở rộng nó thành một cơ sở $x, y, z$. Khi đó $[x, y] = cz$ với $c \ne 0$, vì nếu không thì mọi móc triệt tiêu. Thay $z$ bằng $cz$ ta được đại số Heisenberg. Nếu $[L, L] = \mathbb{C}y$ với $y$ không nằm trong tâm, chọn $x$ với $[x, y] \ne 0$. Khi đó $[x, y] = ay$ với $a \ne 0$, và ta thay $x$ bằng $x/a$, để $[x, y] = y$. Mở rộng thành một cơ sở $x, y, w$, với $[x, w] = by$ và $[y, w] = cy$. Khi đó $z = w + cx - by$ có $[x, z] = by - by = 0$ và $[y, z] = cy + c[y, x] = cy - cy = 0$. Vậy $z$ nằm trong tâm.

Mục 4. Cho $D = [L, L]$ có số chiều $2$. Cả hai đại số Lie có số chiều $2$ đều giải được, và $L/D$ là abel, nên $L$ giải được theo @prop:nsol-solvable-closed. Theo @cor:nsol-derived-nilpotent, $D$ lũy linh. Đại số với $[x, y] = y$ không lũy linh, vì dãy tâm dưới của nó đứng yên ở $\mathbb{C}y$. Vậy $D$ là abel. Chọn $x \notin D$. Khi đó $L = \mathbb{C}x + D$, và $[L, L]$ được sinh bởi $[x, D]$ và $[D, D] = 0$. Vậy $\varphi = \operatorname{ad} x|_D$ chuyển $D$ lên $D$ và khả nghịch. Một cách chọn khác $x' = sx + d$ với $s \ne 0$ và $d \in D$ cho $\operatorname{ad} x'|_D = s\varphi$, vì $D$ là abel. Theo dạng Jordan (A2, Chương 6), một cơ sở $y, z$ nào đó của $D$ cho $\varphi$ ma trận $\operatorname{diag}(\alpha, \beta)$ hoặc một khối Jordan duy nhất với trị riêng $\alpha$, trong đó $\alpha \ne 0$. Thay $x$ bằng $x/\alpha$ ta được $L_\mu$ với $\mu = \beta/\alpha$. Trong trường hợp Jordan, thay $x$ bằng $x/\alpha$ và $z$ bằng $\alpha z$ ta được đại số cuối cùng của mục này. Giờ cho $\theta \colon L_\mu \to L_\nu$ là một phép đẳng cấu. Nó chuyển $D$ lên $D$ và $x$ thành một $sx + d$ nào đó, nên $s\varphi_\nu$ và $\varphi_\mu$ liên hợp. Các trị riêng của chúng trùng nhau: $\{s, s\nu\} = \{1, \mu\}$. Vậy $s = 1$ và $\nu = \mu$, hoặc $s = \mu$ và $\nu = 1/\mu$. Ngược lại, trong $L_\mu$ cơ sở $x/\mu, z, y$ có các móc của $L_{1/\mu}$. Khối Jordan vẫn là một khối Jordan qua phép liên hợp và phép nhân với một số, nên đại số cuối cùng không phải là một $L_\mu$ nào.

Mục 5. Cho $[L, L] = L$. Khi đó $L^1 = L$, nên $L$ không lũy linh, và theo @thm:nsol-engel một $x \in L$ nào đó có $\operatorname{ad} x$ không lũy linh. Mọi $\operatorname{ad} u$ có vết $0$, vì $\operatorname{ad}[a, b] = [\operatorname{ad} a, \operatorname{ad} b]$ có vết $0$ và các móc sinh ra $L$. Ngoài ra $\operatorname{ad} x(x) = 0$, nên các trị riêng của $\operatorname{ad} x$ là $0, \alpha, \beta$ với $\alpha + \beta = 0$. Nếu $\alpha = 0$, mọi trị riêng là $0$, và $\operatorname{ad} x$ lũy linh theo định lý Cayley-Hamilton. Vậy $\alpha \ne 0$, và ba trị riêng $0, \alpha, -\alpha$ phân biệt. Lấy các vectơ riêng $x, y, z$, với $[x, y] = \alpha y$ và $[x, z] = -\alpha z$. Theo đồng nhất thức Jacobi

$$
[x, [y, z]] = [[x, y], z] + [y, [x, z]] = \alpha[y, z] - \alpha[y, z] = 0,
$$

nên $[y, z] \in \mathbb{C}x$, hạt nhân của $\operatorname{ad} x$. Viết $[y, z] = cx$. Ở đây $c \ne 0$, vì nếu không thì $[L, L]$ nằm trong không gian sinh bởi $y$ và $z$. Đặt $h = 2x/\alpha$, $e = y$ và $f = 2z/(c\alpha)$. Khi đó $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = 2cx/(c\alpha) = h$, là các móc của $\mathfrak{sl}_2$.
:::

Vậy $\mathfrak{sl}_2$ là đại số Lie duy nhất có số chiều $3$ trên $\mathbb{C}$ không giải được.

::: example ex:nsol-dim-three-examples (Tìm một đại số trong danh sách)
Đại số $\mathfrak{b}_2$ có $[\mathfrak{b}_2, \mathfrak{b}_2] = \mathbb{C}E_{12}$, và $E_{12}$ không nằm trong tâm. Vậy nó ở mục 3. Chứng minh của mục 3 bắt đầu với $x = E_{11}$ và $y = E_{12}$. Khi đó $w = E_{22}$ có $[x, w] = 0$ và $[y, w] = E_{12}$, nên $b = 0$ và $c = 1$, và phần tử nằm trong tâm là $z = E_{22} + E_{11}$.
:::

::: check chk:nsol-low-dimension
1. Đại số $L_1$ ở mục nào của @prop:nsol-dim-three? Ở đó $\operatorname{ad} x$ trên $D$ là gì?
2. Tìm $Z(L)$ cho đại số $L_\mu$.
3. Những đại số nào của danh sách lũy linh?
:::
