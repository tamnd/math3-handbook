---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/06-mackey-theory/solutions.md
source_hash: "3facabb6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mck-opening
1. Vì $C_3$ chuẩn tắc, $C_3gC_3 = gC_3C_3 = gC_3$. Vậy các lớp kép là hai lớp kề $C_3$ và $(1\ 2)C_3$.
2. Cả hai lớp kép đều có $12$ phần tử. Với $g = 1$, $H \cap Y = \{1, (1\ 2)\}$, nên $|HY| = 6 \cdot 4/2 = 12$. Lớp kép còn lại có $12$ phần tử còn lại.
3. Lớp kép của $1$ là $HK$. Có đúng một lớp kép khi và chỉ khi nó là toàn bộ $G$.
:::

::: answer chk:mck-formula
1. Ở đây $K \backslash G / 1$ là tập các lớp kề phải $Ks$, và $K_s = 1$. Vậy $\operatorname{Res}_K\chi_{\mathrm{reg}} = [G : K]\operatorname{Ind}_1^K 1$, tức là $[G : K]$ nhân với đặc trưng chính quy của $K$.
2. Vì $H$ chuẩn tắc, $HsH = sH$ và $H_s = H \cap sHs^{-1} = H$. Mỗi số hạng là $\operatorname{Ind}_H^H{}^s\psi = {}^s\psi$, một số hạng cho mỗi lớp kề $sH$.
3. Có hai lớp kép $S_3 \backslash S_4 / Y$ (Mục 6.1, câu hỏi tự kiểm tra 2). Mỗi số hạng là $\langle 1, 1 \rangle = 1$, nên câu trả lời là $2$. Thật vậy, $\operatorname{Ind}_Y 1 = 1 + \chi_2 + \chi_3$ và $\operatorname{Ind}_{S_3}1 = 1 + \chi_3$.
:::

::: answer chk:mck-criterion
1. Ở đây $H$ chuẩn tắc, và các phần tử nằm ngoài $H$ tạo thành một lớp kề $sH$. Vì ${}^{sh}\psi = {}^s({}^h\psi) = {}^s\psi$ với $h \in H$, phép thử của @prop:mck-normal-criterion cho một $s$ bao quát tất cả các phần tử đó.
2. Trong $D_6$, ${}^s\lambda_k = \lambda_{-k}$, và $\lambda_{-k} \ne \lambda_k$ đúng khi $2k \not\equiv 0 \pmod 6$. Vậy $\operatorname{Ind}\lambda_k$ bất khả quy với $k = 1, 2, 4, 5$, và khả quy với $k = 0, 3$.
3. Lấy $s \notin H$. Trên $H_s$, cả hai thu hẹp trong điều kiện 2 đều là đặc trưng tầm thường, nên chúng không rời nhau.
:::

::: answer chk:mck-clifford
1. Mỗi đặc trưng bất khả quy của một nhóm abel đều tuyến tính, nên $\theta(1) = 1$.
2. Với $\lambda_1(r) = i$ và $srs^{-1} = r^{-1}$, ta có ${}^s\lambda_1(r) = \lambda_1(r^{-1}) = -i$. Vậy ${}^s\lambda_1 \ne \lambda_1$, và $I_{D_4}(\lambda_1) = C_4$.
3. Theo @cor:mck-index-two, $\chi$ tách ra đúng khi nó bằng $0$ ngoài $A_3$. Điều này đúng với đặc trưng $2, 0, -1$ bậc $2$, đặc trưng này thu hẹp thành hai đặc trưng tuyến tính của $A_3$ khác $1$. Các đặc trưng $1$ và $\operatorname{sgn}$ vẫn bất khả quy.
:::

::: answer chk:mck-little-group
1. Viết $D_4 = C_4 \rtimes \langle s \rangle$. Các quỹ đạo trên $\hat C_4$ là $\{\lambda_0\}$, $\{\lambda_2\}$ và $\{\lambda_1, \lambda_3\}$. Hai đặc trưng bất động có nhóm nhỏ $C_2$, và cho $4$ đặc trưng tuyến tính. Cặp còn lại cho một đặc trưng bậc $2$.
2. Ở đây $H$ giữ cố định mỗi $\lambda \in \hat A$. Mỗi quỹ đạo là một đặc trưng $\lambda$ với nhóm nhỏ $H$, nên các đặc trưng bất khả quy là các tích $\lambda\rho$, với $\lambda \in \hat A$ và $\rho \in \operatorname{Irr}(H)$.
3. Nó có $q$ đặc trưng bất khả quy. Phép liên hợp bởi $x \mapsto x + c$ biến $x \mapsto ax + b$ thành $x \mapsto ax + b + (1 - a)c$, và phép liên hợp bởi $x \mapsto dx$ biến nó thành $x \mapsto ax + db$. Vậy các lớp là $\{1\}$, $q - 1$ phép tịnh tiến khác $1$, và với mỗi $a \ne 1$, $q$ ánh xạ có hệ số $a$ này. Tức là có $1 + 1 + (q - 2) = q$ lớp.
:::

::: answer chk:mck-gl2
1. $|B| = q(q - 1)^2 = 36$, $|T| = (q - 1)^2 = 9$ và $|U| = q = 4$, và $9 \cdot 4 = 36$.
2. Các đường thẳng bất động là $\langle e_1 \rangle$, với trị riêng $a$, và $\langle e_2 \rangle$, với trị riêng $b$. Vì $\det = ab$, ta có $W(\alpha, \beta) = \alpha(a)\beta(b) + \alpha(b)\beta(a)$.
3. Có $q(q - 1)/2 = 6$ đặc trưng cusp, mỗi đặc trưng có bậc $q - 1 = 3$.
:::

## Bài tập

::: solution exr:mck-s3-double-cosets
Lớp kép của $1$ là $H$, có $2$ phần tử, và $|H| \cdot |H|/|H \cap H| = 2$. Với $g = (1\ 3)$, $H \cap gHg^{-1} = \{1, (1\ 2)\} \cap \{1, (2\ 3)\} = 1$, nên $|HgH| = 4$. Nó là phần bù $\{(1\ 3), (2\ 3), (1\ 2\ 3), (1\ 3\ 2)\}$ của $H$. Vậy có hai lớp kép, với $2 + 4 = 6$ phần tử.
:::

::: solution exr:mck-a4-inertia
Phép liên hợp bởi $(1\ 2\ 3)$ hoán vị vòng quanh ba đặc trưng khác $1$ (Mục 6.4). Vậy $A_4/V_4 \cong C_3$ di chuyển $\mu$, và $I_{A_4}(\mu) = V_4$. Theo @prop:mck-normal-criterion, $\operatorname{Ind}\mu$ bất khả quy, và bậc của nó là $[A_4 : V_4] = 3$.
:::

::: solution exr:mck-gl2-order
Cột thứ nhất là một trong $8$ vectơ khác không, và cột thứ hai là một trong $9 - 3 = 6$ vectơ nằm ngoài đường thẳng của cột thứ nhất. Vậy $|G| = 48$. Ngoài ra $|B| = q(q - 1)^2 = 12$, và có $q + 1 = 4 = 48/12$ đường thẳng. Theo @thm:mck-gl2-degrees, có $2$ đặc trưng bậc $1$, $2$ đặc trưng bậc $3$, $1$ đặc trưng bậc $4$ và $3$ đặc trưng bậc $2$. Để kiểm tra, $2 + 18 + 16 + 12 = 48$.
:::

::: solution exr:mck-s4-s3
Ánh xạ $gS_3 \mapsto g(4)$ đồng nhất $S_4/S_3$ với $\{1, 2, 3, 4\}$, nên các lớp kép tương ứng với các quỹ đạo $\{4\}$ và $\{1, 2, 3\}$ của $S_3$. Chúng là $S_3$, có $6$ phần tử, và $S_3(3\ 4)S_3$, có $6 \cdot 6/2 = 18$ phần tử, vì $S_3 \cap (3\ 4)S_3(3\ 4) = \{1, (1\ 2)\}$. Công thức cho
$$ \operatorname{Res}_{S_3}\operatorname{Ind}_{S_3}^{S_4}1 = 1 + \operatorname{Ind}_{\{1, (1\ 2)\}}^{S_3}1 = 2 \cdot 1 + \chi, $$
với các giá trị $4, 2, 1$ tại $1$, $(1\ 2)$ và $(1\ 2\ 3)$. Đây là số điểm bất động của các phần tử này trên $\{1, 2, 3, 4\}$.
:::

::: solution exr:mck-size-fibers
Ánh xạ là toàn ánh. Giả sử $h'gk' = hgk$. Khi đó $h^{-1}h' = g(kk'^{-1})g^{-1}$, nên $x = h^{-1}h'$ nằm trong $H \cap gKg^{-1}$. Ngược lại, mỗi $x \in H \cap gKg^{-1}$ cho cặp $(hx, g^{-1}x^{-1}gk)$, cặp này được ánh xạ thành $hxg \cdot g^{-1}x^{-1}gk = hgk$. Hai quy tắc này là nghịch đảo của nhau. Vậy mỗi thớ có $|H \cap gKg^{-1}|$ phần tử, và $|H|\,|K| = |HgK| \cdot |H \cap gKg^{-1}|$.
:::

::: solution exr:mck-normal-norm
Theo luật thuận nghịch và câu hỏi tự kiểm tra 2 của Mục 6.2,
$$ \langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle_G = \langle \operatorname{Res}_H\operatorname{Ind}\psi, \psi \rangle_H = \sum_{sH \in G/H}\langle {}^s\psi, \psi \rangle_H. $$
Nếu $\psi$ bất khả quy thì mỗi ${}^s\psi$ cũng vậy, và số hạng bằng $1$ khi ${}^s\psi = \psi$ và bằng $0$ trong trường hợp còn lại (@thm:chor-orthogonality). Các lớp kề với ${}^s\psi = \psi$ là các lớp kề của $H$ trong $I_G(\psi)$. Vậy chuẩn bằng $[I_G(\psi) : H]$, và nó bằng $1$ đúng khi $I_G(\psi) = H$. Nếu $\psi$ khả quy, số hạng với $sH = H$ là $\langle \psi, \psi \rangle \ge 2$, và các số hạng khác ít nhất bằng $0$ (@cor:chor-multiplicity). Vậy $\operatorname{Ind}\psi$ khả quy. Cùng với @thm:chor-irreducibility, điều này chứng minh @prop:mck-normal-criterion.
:::

::: solution exr:mck-rank-pairs
Hạng là $\langle \pi, \pi \rangle$ với $\pi = \operatorname{Ind}_H^G 1$ (@prop:indr-rank). Theo @cor:mck-intertwining với $K = H$ và $\psi = \varphi = 1$, mỗi số hạng là $\langle 1, 1 \rangle = 1$, nên hạng là $|H \backslash G / H|$. Với $S_n$ trên các cặp, cho $H = S_2 \times S_{n-2}$ giữ cố định cặp $\{1, 2\}$. Các lớp kép tương ứng với các quỹ đạo của $H$ trên các cặp. Một cặp giao với $\{1, 2\}$ tại $2$, $1$ hoặc $0$ điểm, và $H$ bắc cầu trên các cặp của mỗi loại. Với $n \ge 4$, cả ba loại đều xuất hiện, nên hạng bằng $3$.
:::

::: solution exr:mck-affine-seven
Nhóm có cấp $42$. Theo câu hỏi tự kiểm tra 3 của Mục 6.5, các lớp là $\{1\}$, $6$ phép tịnh tiến khác $1$, và với mỗi $a \in \{3, 2, 6, 4, 5\}$, $7$ ánh xạ $x \mapsto ax + b$. Các cỡ là $1, 6, 7, 7, 7, 7, 7$. Phần tử $3$ sinh ra $(\mathbb{Z}/7)^{\times}$, với $3^k = 3, 2, 6, 4, 5$ khi $k = 1, \dots, 5$. Đặt $\omega = e^{2\pi i/6}$. Theo @prop:mck-affine-group, bảng là

| | $1$ | $x + b$ | $3x + b$ | $2x + b$ | $6x + b$ | $4x + b$ | $5x + b$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\chi_j$ | $1$ | $1$ | $\omega^j$ | $\omega^{2j}$ | $\omega^{3j}$ | $\omega^{4j}$ | $\omega^{5j}$ |
| $\psi_6$ | $6$ | $-1$ | $0$ | $0$ | $0$ | $0$ | $0$ |

với $j = 0, \dots, 5$. Với $j \ne j'$, $42\langle \chi_j, \chi_{j'} \rangle = 1 + 6 + 7\sum_{k=1}^{5}\omega^{(j - j')k} = 7 - 7 = 0$. Ngoài ra $42\langle \chi_j, \psi_6 \rangle = 6 - 6 = 0$, $42\langle \psi_6, \psi_6 \rangle = 36 + 6 = 42$, và $42\langle \chi_j, \chi_j \rangle = 7 + 35 = 42$.
:::

::: solution exr:mck-steinberg-norm
Lấy tổng của $|\mathrm{St}|^2$ nhân với cỡ của các lớp trên bốn họ của bảng trong Mục 6.6:
$$ |G|\,\langle \mathrm{St}, \mathrm{St} \rangle = (q - 1)q^2 + \frac{(q - 1)(q - 2)}{2}q(q + 1) + \frac{q(q - 1)}{2}q(q - 1). $$
Biểu thức này bằng $\frac{q(q - 1)}{2}\bigl(2q + (q^2 - q - 2) + (q^2 - q)\bigr) = q(q - 1)(q^2 - 1) = |G|$. Họ một khối đóng góp $0$.
:::

::: solution exr:mck-index-two-induction
Cho $s \notin N$. Vì ${}^s\psi = \psi$, chuẩn của $\operatorname{Ind}\psi$ là $[I_G(\psi) : N] = 2$ theo @exr:mck-normal-norm. Vậy $\operatorname{Ind}\psi = \chi_1 + \chi_2$ với $\chi_1, \chi_2$ bất khả quy và phân biệt. Theo @prop:indr-push-pull, $\varepsilon \cdot \operatorname{Ind}\psi = \operatorname{Ind}(\psi \cdot \operatorname{Res}\varepsilon) = \operatorname{Ind}\psi$, nên phép nhân với $\varepsilon$ hoán vị $\{\chi_1, \chi_2\}$. Bây giờ $\operatorname{Res}_N\operatorname{Ind}\psi = 2\psi$ theo @thm:mck-formula, và $\langle \operatorname{Res}\chi_i, \psi \rangle = \langle \chi_i, \operatorname{Ind}\psi \rangle = 1$. Vậy $\operatorname{Res}\chi_1 = \operatorname{Res}\chi_2 = \psi$. Vì $\operatorname{Res}\chi_1$ bất khả quy, $\chi_1\varepsilon \ne \chi_1$ theo @cor:mck-index-two. Vậy $\chi_1\varepsilon = \chi_2$.
:::

::: solution exr:mck-compute
Phép kiểm thử `TestGL2` trong `examples/A8/mackey/mackey_test.go` gọi `Principal` với $p = 3, 5, 7$ và sắp xếp các bậc lấy từ `Degrees`. Nó tìm được $8$, $24$ và $48$ đặc trưng. Với $q = 3$, các bậc là $1, 1, 2, 2, 2, 3, 3, 4$. Với $q = 5$, chúng là $1$ bốn lần, $4$ mười lần, $5$ bốn lần và $6$ sáu lần, và $4 + 160 + 100 + 216 = 480$. Với $q = 7$, chúng là $1$ sáu lần, $6$ hai mươi mốt lần, $7$ sáu lần và $8$ mười lăm lần, và $6 + 756 + 294 + 960 = 2016$. Số đặc trưng cusp là $3$, $10$ và $21$, tức là $q(q - 1)/2$. Bên trong, `Principal` kiểm tra rằng các đặc trưng được giữ lại là trực chuẩn, và rằng bình phương bậc cusp nhân với số lượng của chúng bằng phần còn lại.
:::

::: solution exr:mck-lean-double-coset
```lean
import Mathlib.GroupTheory.DoubleCoset

example {G : Type*} [Group G] (H K : Subgroup G) (a : G) :
    a ∈ DoubleCoset.doubleCoset a (H : Set G) K := by
  exact DoubleCoset.mem_doubleCoset_self H K a
```
Bổ đề viết $a = 1 \cdot a \cdot 1$ với $1 \in H$ và $1 \in K$. Bổ đề `DoubleCoset.doubleCoset_eq_of_mem` nói rằng $HbK = HaK$ với $b \in HaK$, nên hai lớp kép hoặc bằng nhau hoặc rời nhau.
:::

::: solution exr:mck-intertwining-direct
Theo @def:indr-induced-character,
$$ \langle \operatorname{Ind}\psi, \operatorname{Ind}\varphi \rangle = \frac{1}{|G|\,|H|\,|K|}\sum_{g, x, y \in G}\psi^{\circ}(x^{-1}gx)\overline{\varphi^{\circ}(y^{-1}gy)}. $$
Đặt $g = xhx^{-1}$ và $z = y^{-1}x$. Với mỗi $z$ có $|G|$ cặp $(x, y)$, nên tổng bằng $\frac{1}{|H|\,|K|}\sum_{z \in G}f(z)$, trong đó $f(z) = \sum_{h \in H}\psi(h)\overline{\varphi^{\circ}(zhz^{-1})}$. Vì $\psi$ và $\varphi$ là các hàm lớp, $f(kzh') = f(z)$ với $k \in K$ và $h' \in H$. Vậy $f$ là hằng trên mỗi $KsH$, tập này có $|K|\,|H|/|K_s|$ phần tử theo @prop:mck-double-coset-size. Ngoài ra $shs^{-1} \in K$ đúng khi $shs^{-1} \in K_s$, nên $f(s) = |K_s|\,\langle {}^s\psi, \varphi \rangle_{K_s}$. Lấy tổng ta được @cor:mck-intertwining.

Với công thức, cho $\varphi \in \operatorname{Irr}(K)$. Theo luật thuận nghịch, tích trong của $\operatorname{Res}_K\operatorname{Ind}\psi$ với $\varphi$ là vế trái, và tích trong của $\sum_s\operatorname{Ind}_{K_s}^K\operatorname{Res}{}^s\psi$ với $\varphi$ là vế phải. Hai hàm lớp trên $K$ có cùng các tích trong với mọi phần tử của $\operatorname{Irr}(K)$ thì bằng nhau (@thm:chor-basis).
:::

::: solution exr:mck-clifford-module
Với $n \in N$ và $w \in W$, $n(gw) = g(g^{-1}ng)w \in gW$, vì $g^{-1}ng \in N$. Vậy $gW$ bất biến dưới $N$. Ánh xạ $w \mapsto gw$ là tuyến tính và song ánh từ ${}^gW$ lên $gW$, và nó chuyển tác động ${}^g\sigma(n)w = (g^{-1}ng)w$ thành tác động của $n$ trên $gW$. Vậy $gW \cong {}^gW$, và $gW$ bất khả quy. Tổng $\sum_g gW$ khác không và bất biến dưới $G$, nên nó bằng $V$. Theo định lý Maschke (@thm:msk-maschke) cho $N$, một tổng các $N$-không gian con bất khả quy là tổng trực tiếp của một số trong chúng, nên $\operatorname{Res}_N V = \bigoplus_{g \in R}gW$ với một tập $R$ nào đó.

Với $\theta \in \operatorname{Irr}(N)$, gọi $V_\theta$ là tổng các $N$-không gian con có đặc trưng $\theta$. Theo bước thứ nhất, $g$ biến $V_\theta$ lên $V_{{}^g\theta}$. Mỗi hạng tử $gW$ có đặc trưng ${}^g\theta_W$, trong đó $\theta_W$ là đặc trưng của $W$. Vậy các phần khác không là các $V_{{}^g\theta_W}$, và $G$ hoán vị chúng một cách bắc cầu. Nhóm con ổn định của $V_{\theta_W}$ là $I_G(\theta_W)$. Đây là @thm:mck-clifford cho môđun.
:::

::: solution exr:mck-little-group-count
Phần 1 được chứng minh như trong bài. Mỗi phần tử của $A$ giữ cố định mỗi đặc trưng trong $\hat A$, nên $G_i$ là nhóm con ổn định của $\lambda_i$ trong $G$. Áp dụng @thm:mck-formula cho $\operatorname{Res}_A\operatorname{Ind}_{G_i}^G$. Vì $A$ chuẩn tắc và $A \subseteq G_i$, ta có $AsG_i = sG_i$ và $A_s = A$. Vậy $\operatorname{Res}_A\theta_{i, \rho} = \rho(1)\sum_{sG_i}{}^s\lambda_i$, tức là $\rho(1)$ nhân với tổng trên quỹ đạo của $\lambda_i$. Mỗi thành phần của $\theta_{i, \rho}$ có thu hẹp về $A$ nằm trong quỹ đạo này. Vậy với $i \ne j$, $\theta_{i, \rho}$ và $\theta_{j, \rho'}$ không có thành phần chung, và $\langle \theta_{i, \rho}, \theta_{j, \rho'} \rangle = 0$.

Bây giờ cho $i = j$, và viết $\eta = \tilde\lambda_i\tilde\rho$ và $\eta' = \tilde\lambda_i\tilde\rho'$. Theo luật thuận nghịch, $\langle \theta_{i, \rho}, \theta_{i, \rho'} \rangle = \langle \operatorname{Res}_{G_i}\operatorname{Ind}\eta, \eta' \rangle$. Theo @thm:mck-formula với $H = K = G_i$, số hạng với $s = 1$ là $\eta$. Với $s \notin G_i$, ta có $A \subseteq K_s$, và lập luận tương tự chỉ ra rằng thu hẹp của số hạng về $A$ là một tổng các đặc trưng ${}^{xs}\lambda_i$ với $xs \notin G_i$, nên nó không phải là $\lambda_i$. Nhưng $\operatorname{Res}_A\eta' = \rho'(1)\lambda_i$. Vậy các số hạng này trực giao với $\eta'$, và
$$ \langle \theta_{i, \rho}, \theta_{i, \rho'} \rangle = \langle \eta, \eta' \rangle_{G_i} = \langle \tilde\rho, \tilde\rho' \rangle_{G_i} = \langle \rho, \rho' \rangle_{H_i}, $$
vì $|\tilde\lambda_i| = 1$ và $\tilde\rho\overline{\tilde\rho'}$ là hằng trên các lớp kề của $A$. Vậy các $\theta_{i, \rho}$ là trực chuẩn: chúng bất khả quy và phân biệt, với các bậc $[G : G_i]\rho(1) = [H : H_i]\rho(1)$. Phép đếm sau chứng minh cho $\sum\theta_{i, \rho}(1)^2 = |G|$. Theo @cor:chor-sum-squares, không thiếu đặc trưng bất khả quy nào của $G$.
:::

::: solution exr:mck-borel
Viết $u(b) = \begin{pmatrix} 1 & b \\ 0 & 1 \end{pmatrix}$ và $t = \operatorname{diag}(a, d)$. Khi đó $tu(b)t^{-1} = u(ab/d)$. Với $\tau_c(u(b)) = \tau(cb)$ như trong chứng minh của @prop:mck-affine-group, ta có ${}^t\tau_c = \tau_{cd/a}$. Vậy $T$ có hai quỹ đạo trên $\hat U$. Quỹ đạo $\{\tau_0\}$ có nhóm nhỏ $T$, và cho $(q - 1)^2$ đặc trưng tuyến tính của $B$, tất cả đều bằng $1$ trên $U$. Quỹ đạo gồm $q - 1$ đặc trưng $\tau_c$ với $c \ne 0$ có nhóm nhỏ $Z = \{aI\}$, cấp $q - 1$, và cho $q - 1$ đặc trưng bậc $[T : Z] = q - 1$. Để kiểm tra, $(q - 1)^2 + (q - 1)(q - 1)^2 = |B|$.

Cho $\chi$ là một đặc trưng cusp. Một thành phần tuyến tính của $\operatorname{Res}_B\chi$ bằng $1$ trên $U$, nên nó cho một vectơ bất động dưới $U$. Điều này sai, nên mỗi thành phần có bậc $q - 1$. Vì $\chi(1) = q - 1$, $\operatorname{Res}_B\chi$ là một đặc trưng bất khả quy.
:::

::: solution exr:mck-cuspidal-values
Dùng bảng các lớp của Mục 6.6. Mỗi lớp eliptic là tập các phần tử liên hợp của một phần tử $\zeta \in E^{\times} \setminus F^{\times}$, và nó giao với $E^{\times}$ tại $\{\zeta, \zeta^q\}$. Vậy tổng trên các lớp eliptic của một hàm của $\{\zeta, \zeta^q\}$ bằng một nửa tổng trên $E^{\times} \setminus F^{\times}$. Với $a \in F$, $a^q = a$, nên $\varphi^q = \varphi$ trên $F^{\times}$.

Chuẩn. Đặt $\mu = \varphi\,\overline{\varphi^q}$, một đặc trưng tuyến tính của $E^{\times}$ khác $1$, với $\mu = 1$ trên $F^{\times}$. Khi đó $|\varphi(\zeta) + \varphi(\zeta^q)|^2 = 2 + 2\operatorname{Re}\mu(\zeta)$, và $\sum_{E^{\times} \setminus F^{\times}}\mu = 0 - (q - 1)$. Vậy tổng eliptic bằng $\frac{1}{2}\bigl(2(q^2 - q) - 2(q - 1)\bigr) = (q - 1)^2$, và
$$ |G|\,\langle \chi_{\varphi}, \chi_{\varphi} \rangle = (q - 1)(q - 1)^2 + (q - 1)(q^2 - 1) + q(q - 1)(q - 1)^2 = q(q - 1)^2(q + 1). $$

Danh sách 1 đến 3. Theo phần 4 của @thm:mck-principal-series, $W(\alpha, \beta)$ bằng $(q + 1)\alpha\beta(a)$ tại $aI$, bằng $\alpha\beta(a)$ tại $J(a)$ và bằng $0$ tại các lớp eliptic, còn $\chi_{\varphi}$ bằng $0$ tại các lớp tách. Với $s = \sum_{a \in F^{\times}}\varphi(a)\overline{\alpha\beta(a)}$, tích trong nhân với $|G|$ là $(q - 1)(q + 1)s - (q^2 - 1)s = 0$. Với $\alpha(\det)$, đặt $s' = \sum_a\varphi(a)\overline{\alpha(a^2)}$. Các lớp vô hướng và các lớp một khối cho $(q - 1)s' - (q^2 - 1)s'$. Chuẩn $N(\zeta) = \zeta^{q+1}$ thỏa mãn $\det\zeta = N(\zeta)$, và $\varphi \ne \alpha \circ N$ vì $\alpha \circ N$ bất động dưới $\zeta \mapsto \zeta^q$. Vậy $\sum_{E^{\times}}\varphi\,\overline{\alpha \circ N} = 0$, và các lớp eliptic cho $-q(q - 1)(0 - s') = q(q - 1)s'$. Tổng cộng bằng $0$. Vì $\alpha(\det)\mathrm{St} = W(\alpha, \alpha) - \alpha(\det)$, nó cũng trực giao.

Hai đặc trưng. Cho $\varphi' \notin \{\varphi, \varphi^q\}$ và $s = \sum_{F^{\times}}\varphi\overline{\varphi'}$. Khi đó cũng có $\varphi'^q \notin \{\varphi, \varphi^q\}$, vì $x^{q^2} = x$ trên $E$. Vậy bốn tích $\varphi\overline{\varphi'}$, $\varphi\overline{\varphi'^q}$, $\varphi^q\overline{\varphi'}$, $\varphi^q\overline{\varphi'^q}$ có tổng bằng $0$ trên $E^{\times}$, và mỗi tích có tổng bằng $s$ trên $F^{\times}$. Tổng cộng là $(q - 1)^2s + (q^2 - 1)s + q(q - 1)\frac{1}{2}(-4s) = (q - 1)s\bigl((q - 1) + (q + 1) - 2q\bigr) = 0$.

Tài liệu nguồn chứng minh rằng $\chi_{\varphi}$ là một tổ hợp nguyên của các đặc trưng. Với chuẩn $1$ và $\chi_{\varphi}(1) = q - 1 > 0$, thì nó bất khả quy theo @prop:chor-virtual-irreducible, và nó là cusp vì nó không nằm trong danh sách.
:::

::: solution exr:mck-tensor
Theo @prop:indr-push-pull cho $K \le G$, $\operatorname{Ind}_K\varphi \cdot \operatorname{Ind}_H\psi = \operatorname{Ind}_K(\varphi \cdot \operatorname{Res}_K\operatorname{Ind}_H\psi)$. Khai triển $\operatorname{Res}_K\operatorname{Ind}_H\psi$ bằng @thm:mck-formula. Theo @prop:indr-push-pull cho $K_s \le K$, $\varphi \cdot \operatorname{Ind}_{K_s}^K\operatorname{Res}{}^s\psi = \operatorname{Ind}_{K_s}^K(\operatorname{Res}_{K_s}\varphi \cdot \operatorname{Res}{}^s\psi)$. Khi đó @prop:indr-transitivity cho định lý.

Với $\psi = \varphi = 1$, vế trái là $\pi_{G/H}\pi_{G/K}$, đặc trưng hoán vị của $G$ trên $G/H \times G/K$, vì $g$ giữ cố định một cặp đúng khi nó giữ cố định cả hai thành phần. Mỗi quỹ đạo của $G$ trên các cặp chứa một cặp $(sH, K)$, và hai cặp $(sH, K)$ và $(s'H, K)$ nằm trong cùng một quỹ đạo đúng khi $KsH = Ks'H$. Nhóm con ổn định của $(sH, K)$ là $K \cap sHs^{-1} = K_s$. Vậy định lý tách tác động thành các quỹ đạo của nó, mỗi quỹ đạo đẳng cấu với $G/K_s$, với đặc trưng hoán vị $\operatorname{Ind}_{K_s}^G 1$.
:::
