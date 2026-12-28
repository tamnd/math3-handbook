---
title: "Ảnh trực tiếp và cấu xạ afin"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/06-cech-direct-image.md
source_hash: "6358ae6d"
translator: agent
reviewed_by: ""
---

## Các họ môđun đối đồng điều

Cho $f : X \to Y$ là một cấu xạ lược đồ. Với $V \subseteq Y$ mở, các nhóm $H^i(f^{-1}(V), \mathcal{F})$ là đối đồng điều của phần của $X$ nằm trên $V$. Chương 1 đã gom chúng lại trong bó $R^if_\ast\mathcal{F}$ (@def:shfc-direct-image). Đó là bó hóa của $V \mapsto H^i(f^{-1}(V), \mathcal{F})$ (@prop:shfc-direct-image). Với các bó tựa mạch lạc, ta không cần bước cuối cùng này trên các tập afin $V$.

::: theorem thm:cech-direct-image (Các ảnh trực tiếp bậc cao là tựa mạch lạc) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao của các bó tựa mạch lạc, mà thư viện này chưa phát biểu"}
Cho $f : X \to Y$ là một cấu xạ lược đồ tựa compact và tựa tách, và $\mathcal{F}$ là một bó tựa mạch lạc trên $X$. Khi đó $R^if_\ast\mathcal{F}$ là tựa mạch lạc với mọi $i \geq 0$. Với mỗi tập mở afin $V \subseteq Y$, ánh xạ chính tắc
$$ H^i(f^{-1}(V), \mathcal{F}) \to \Gamma(V, R^if_\ast\mathcal{F}) $$ {#eq:cech-direct-image}
là một đẳng cấu.
:::

::: proof
Cho $V = \operatorname{Spec} B$, và gọi $N = H^i(f^{-1}(V), \mathcal{F})$, một $B$-môđun. Lược đồ $f^{-1}(V)$ là tựa compact và tựa tách. Với $b \in B$, nghịch ảnh của $D(b)$ là tập con của $f^{-1}(V)$ mà trên đó hàm $b$ khả nghịch. Vậy theo @prop:cech-localize, $H^i(f^{-1}(D(b)), \mathcal{F}) = N_b$, và phép thu hẹp từ $D(b)$ lên $D(bb')$ là phép địa phương hóa $N_b \to N_{bb'}$. Do đó tiền bó $V' \mapsto H^i(f^{-1}(V'), \mathcal{F})$ trên $V$ trùng với bó $\widetilde{N}$ trên mọi tập $D(b)$. Các tập này tạo thành một cơ sở, nên hai bó hóa bằng nhau, $R^if_\ast\mathcal{F}|_V = \widetilde{N}$. Các lát cắt của nó trên $V$ là $N$.
:::

::: example ex:cech-direct-image (Một đường thẳng trên một cơ sở, và phép bỏ đi một điểm)

1. Cho $p : \mathbb{P}^1_Y \to Y$ là phép chiếu. Trên mỗi tập mở afin $V = \operatorname{Spec} B$, môđun $H^1(p^{-1}(V), \mathcal{O}(m))$ là tự do trên $B$, với các đơn thức của @ex:cech-line làm cơ sở. Vậy $R^1p_\ast\mathcal{O}(m) \cong \mathcal{O}_Y^{-m-1}$ với $m \leq -2$, và $p_\ast\mathcal{O}(m) \cong \mathcal{O}_Y^{m+1}$ với $m \geq 0$.
2. Cho $j : \mathbb{A}^2_k \setminus \{0\} \to \mathbb{A}^2_k$ là phép bao hàm. Khi đó $j_\ast\mathcal{O} = \mathcal{O}$, và $R^1j_\ast\mathcal{O}$ là bó của $k[x, y]$-môđun có cơ sở $x^{-a}y^{-b}$, $a, b \geq 1$. Mọi thớ của bó này ở ngoài gốc tọa độ bằng $0$. Bó này là tựa mạch lạc, và nó không mạch lạc, vì môđun không hữu hạn sinh: phép nhân với $x$ và $y$ không dẫn đến các số mũ $a$ và $b$ lớn hơn.
:::

## Cấu xạ afin

::: corollary cor:cech-affine-morphism (Các cấu xạ afin giữ nguyên đối đồng điều) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao của các bó tựa mạch lạc, mà thư viện này chưa phát biểu"}
Cho $f : X \to Y$ là một cấu xạ afin giữa các lược đồ và $\mathcal{F}$ là một bó tựa mạch lạc trên $X$. Khi đó $R^if_\ast\mathcal{F} = 0$ với $i > 0$, và ánh xạ chính tắc
$$ H^i(Y, f_\ast\mathcal{F}) \to H^i(X, \mathcal{F}) $$ {#eq:cech-affine-morphism}
là một đẳng cấu với mọi $i \geq 0$.
:::

::: proof
Với $V \subseteq Y$ afin, lược đồ $f^{-1}(V)$ là afin. Vậy $H^i(f^{-1}(V), \mathcal{F}) = 0$ với $i > 0$ theo @thm:cech-affine. Các tập mở afin là một cơ sở của $Y$, nên bó hóa bằng $0$. Khẳng định thứ hai là @cor:shfc-leray.
:::

Với một phép nhúng đóng, đây là @eq:shfc-closed. Ví dụ tiếp theo có hai lá.

::: example ex:cech-double-cover (Các phủ kép của đường thẳng)
Cho $k$ là một trường, $g \geq 0$ và $q(t) \in k[t]$ là một đa thức khác không có bậc nhiều nhất là $2g + 2$. Gọi $C$ là đường cong được dán từ hai đường cong afin
$$ w^2 = q(t) \quad \text{và} \quad v^2 = u^{2g+2}q(1/u) , \qquad u = t^{-1}, \quad v = t^{-g-1}w . $$ {#eq:cech-double-cover}
Cấu xạ $f : C \to \mathbb{P}^1_k$ quên $w$ là afin. Các hàm trên tập có tọa độ $t$ có cơ sở $1, w$ trên $k[t]$. Trên tập kia, chúng có cơ sở $1, v$ trên $k[t^{-1}]$. Các bội của $w$ trên hai tập là $w\,k[t]$ và $w\,t^{-g-1}k[t^{-1}]$. Đây là phép dán của phân thớ đường $\mathcal{O}(-g-1)$ trong @sec:cech-opening. Vậy
$$ f_\ast\mathcal{O}_C \cong \mathcal{O} \oplus \mathcal{O}(-g-1) , \qquad H^1(C, \mathcal{O}_C) \cong H^1(\mathbb{P}^1_k, \mathcal{O}(-g-1)) , $$ {#eq:cech-double-genus}
và không gian cuối cùng có số chiều $g$. Ta cũng có thể đếm ngay trên $C$. Các đơn thức còn thiếu là $w\,t^m$ với $-g - 1 < m < 0$, và có $g$ đơn thức như vậy. Với $g = 1$ và $q = t^3 + t$, đó là $w/t$, hàm $y/x$ của @eq:cech-cubic.
:::

## Công thức chiếu

Cho $f : X \to Y$ là một cấu xạ không gian vành, $\mathcal{F}$ là một $\mathcal{O}_X$-môđun và $\mathcal{E}$ là một $\mathcal{O}_Y$-môđun. Một lát cắt $e \in \mathcal{E}(V)$ có một kéo lùi $f^\ast e$, là một lát cắt của $f^\ast\mathcal{E}$ trên $f^{-1}(V)$. Ánh xạ $s \mapsto s \otimes f^\ast e$ là một cấu xạ $\mathcal{F} \to \mathcal{F} \otimes f^\ast\mathcal{E}$ trên $f^{-1}(V)$, và nó cảm sinh một ánh xạ giữa các nhóm $H^i(f^{-1}(V), \cdot)$. Kết quả là song tuyến tính trên $\mathcal{O}_Y(V)$ theo lớp và theo $e$, và nó giao hoán với các phép thu hẹp. Vậy ta được một cấu xạ giữa các bó hóa
$$ \pi^i : R^if_\ast\mathcal{F} \otimes_{\mathcal{O}_Y} \mathcal{E} \to R^if_\ast(\mathcal{F} \otimes_{\mathcal{O}_X} f^\ast\mathcal{E}) . $$ {#eq:cech-projection}

::: proposition prop:cech-projection (Công thức chiếu) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao của các môđun trên không gian vành, mà thư viện này chưa phát biểu"}
Cấu xạ $\pi^i$ là tự nhiên theo $\mathcal{F}$ và $\mathcal{E}$. Nếu $\mathcal{E}$ là tự do địa phương có hạng hữu hạn thì $\pi^i$ là một đẳng cấu với mọi $i \geq 0$.
:::

::: proof
Phép xây dựng này là tự nhiên. Việc $\pi^i$ có là một đẳng cấu hay không là một câu hỏi địa phương trên $Y$, nên ta có thể giả sử $\mathcal{E} = \mathcal{O}_Y^r$. Cả hai vế đều cộng tính theo $\mathcal{E}$, và với $\mathcal{E} = \mathcal{O}_Y$, cấu xạ này là ánh xạ đồng nhất của $R^if_\ast\mathcal{F}$.
:::

Với $\mathcal{F} = \mathcal{O}_C$ và $\mathcal{E} = \mathcal{O}(m)$ trong @ex:cech-double-cover, ta được $f_\ast(f^\ast\mathcal{O}(m)) \cong \mathcal{O}(m) \oplus \mathcal{O}(m - g - 1)$. Vậy mọi số $h^i(C, f^\ast\mathcal{O}(m))$ suy ra từ bảng của $\mathbb{P}^1_k$. Với $g = 1$ và $m = 2$, ta có $f_\ast(f^\ast\mathcal{O}(2)) \cong \mathcal{O}(2) \oplus \mathcal{O}$, nên $h^0 = 3 + 1 = 4$ và $h^1 = 0$.

Không thể bỏ giả thiết về $\mathcal{E}$. Với một phép nhúng mở, đây là @exr:cech-projection-fails.

::: check chk:cech-direct-image

1. Cho $f : \mathbb{A}^1_k \setminus \{0\} \to \mathbb{A}^1_k$ là phép bao hàm. Các bó $f_\ast\mathcal{O}$ và $R^1f_\ast\mathcal{O}$ là gì? Bó $f_\ast\mathcal{O}$ có mạch lạc không?
2. Trong @ex:cech-double-cover, cho $q$ có bậc $5$. Ta có thể lấy những $g$ nào, và $h^1(C, \mathcal{O}_C)$ bằng bao nhiêu với $g$ nhỏ nhất?
3. Tính $h^0$ và $h^1$ của $f^\ast\mathcal{O}(1)$ với $g = 1$ và với $g = 2$.
:::
