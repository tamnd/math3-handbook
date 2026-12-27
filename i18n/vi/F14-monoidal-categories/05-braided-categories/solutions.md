---
title: Lời giải
source: content/F14-monoidal-categories/05-braided-categories/solutions.md
source_hash: "cbbec948"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:brcr-opening
1. Ở chỗ giao cắt trên, sợi của $A$ nằm phía trước, và ở chỗ giao cắt dưới, sợi của $B$ nằm phía trước.
2. Có sáu cặp, và mỗi cặp đổi thứ tự một lần. Dấu là $(-1)^6 = 1$.
3. Sáu. Một phép đổi chỗ chỉ thay đổi thứ tự của một cặp, và cả sáu cặp đều phải đổi thứ tự.
:::

::: answer chk:brcr-braidings
1. Đó là cấu xạ đồng nhất của $I \otimes I$. Theo @prop:brcr-unit, $\lambda_I \circ \sigma_{I, I} = \rho_I$, và $\lambda_I = \rho_I$.
2. Hai. Một song đặc trưng được xác định bởi $\chi(1, 1)$, và $\chi(1, 1)^2 = \chi(1, 0) = 1$. Vậy $\chi(1, 1) = \pm 1$. Cả hai là phép đối xứng, vì $\chi(1, 1)^2 = 1$.
3. Nhóm $S_3$ không phải là nhóm abel. Vậy phần 1 của @prop:brcr-bicharacters nói rằng không có phép bện nào.
:::

::: answer chk:brcr-braid-group
1. Chữ $s_2$ tác động trước. Vậy $1 \mapsto 1 \mapsto 2$, $2 \mapsto 3 \mapsto 3$ và $3 \mapsto 2 \mapsto 1$, và $\pi(s_1 s_2) = (1\ 2\ 3)$. Sợi đi từ vị trí 3 nằm dưới ở cả hai chỗ giao cắt.
2. Ta có $s_1^2 \cdot x_1 = s_1 \cdot x_2 = x_2^{-1} x_1 x_2$. Và $s_1^2 \cdot x_2 = s_1 \cdot (x_2^{-1} x_1 x_2)$ là $(x_2^{-1} x_1^{-1} x_2) \, x_2 \, (x_2^{-1} x_1 x_2) = x_2^{-1} x_1^{-1} x_2 x_1 x_2$. Với $n = 2$, đây là vòng xoắn đầy đủ, và với $X = x_1 x_2$, cả hai kết quả là $X^{-1} x_i X$.
3. Chỉ có $b = 1$. Giả sử $b = s_1^k$ giữ yên $x_1$. Nó cũng giữ yên $X = x_1 x_2$, nên nó giữ yên $x_2$ và toàn bộ $F_2$. Khi đó $s_1^{2k}$ cũng tác động tầm thường, và $X^k$ giao hoán với $x_1$. Trong một nhóm tự do, điều này chỉ đúng khi $k = 0$.
:::

::: answer chk:brcr-symmetric-group
1. Theo trường hợp thứ tư của chứng minh với $j = 3$ và $k = 1$, ta có $s_3 p_1 = s_3 s_1 s_2 s_3 = s_1 s_3 s_2 s_3 = s_1 s_2 s_3 s_2 = p_1 s_2$. Vậy $h = s_2$.
2. Ở đây $p_1 = s_1 s_2$, $p_2 = s_2$ và $p_3 = 1$. Sáu phần tử là $s_1 s_2$, $s_1 s_2 s_1$, $s_2$, $s_2 s_1$, $1$ và $s_1$.
:::

::: answer chk:brcr-coherence
1. Theo @eq:brcr-block, $\beta_{2, 2} = (\beta_{1, 2} \otimes 1)(1 \otimes \beta_{1, 2}) = s_2 s_1 \, s_3 s_2$. Hoán vị là $1 \mapsto 3$, $2 \mapsto 4$, $3 \mapsto 1$, $4 \mapsto 2$.
2. Với $a \, b$, hoán vị phải tầm thường, nên đó là các lũy thừa của $s_1^2$. Với $a \, a$, đó là mọi phần tử của $B_2$.
3. Khi và chỉ khi $\sigma_{B, A} \circ \sigma_{A, B} = 1$. Các bện của chúng là $s_1$ và $s_1^{-1}$. Trong một phạm trù đối xứng, chúng luôn bằng nhau.
:::

::: answer chk:brcr-symmetric
1. Ta có $xy = -yx$, nên $xyx = -y x x = -y x^2$. Vì $x$ lẻ, ta có $x^2 = -x^2$, nên $x^2 = 0$.
2. Vật đơn vị $I$ với tích $\lambda_I$. Một cấu xạ vị nhóm $I \to M$ bảo toàn đơn vị, nên nó là $\eta_M$.
3. Chỉ trong chứng minh rằng $M \otimes N$ giao hoán. Các bước khác dùng các luật của một vị nhóm cho $M$ và $N$, và dùng việc $P$ giao hoán.
:::

::: answer chk:brcr-copy
1. Với $p = 0$ và $p = 1$. Bản sao cho $(p, 0, 0, 1 - p)$ và hai đồng xu cho $(p^2, p(1 - p), p(1 - p), (1 - p)^2)$. Chúng khớp nhau khi và chỉ khi $p(1 - p) = 0$.
2. Cả hai đẳng thức về tính tự nhiên. Cho $f(e_1) = e_1 + e_2$. Khi đó $\Delta(f(e_1)) = e_1 \otimes e_1 + e_2 \otimes e_2$, nhưng $f(e_1) \otimes f(e_1)$ còn có các số hạng $e_1 \otimes e_2$ và $e_2 \otimes e_1$. Và $\varepsilon(f(e_1)) = 1 + 1$, nhưng $\varepsilon(e_1) = 1$.
3. Có. Chứng minh trong @thm:brcr-fox chỉ dùng tính tự nhiên của $\operatorname{del}$ và $\operatorname{del}_I = 1$.
:::

::: answer chk:brcr-center
1. Ở hai chỗ. Các ánh xạ $\delta_X$ tự nhiên theo $X$ vì $\gamma_X$ và $\gamma'_X$ tự nhiên. Chứng minh rằng phép bện là một cấu xạ của tâm dùng tính tự nhiên của $\gamma$ đối với cấu xạ $\gamma'_X \colon Z' \otimes X \to X \otimes Z'$.
2. Với $g = 1$, điều kiện @eq:brcr-crossed không đòi hỏi gì. Vậy $V$ là một không gian vectơ với một tác động tuyến tính của $G$, tức là một biểu diễn của $G$.
3. Trước hết $\sigma(v \otimes w) = w \otimes h^{-1} v$. Vì $G$ là nhóm abel, $h^{-1} v$ có bậc $g$. Vậy bước thứ hai cho $h^{-1} v \otimes g^{-1} w$.
:::

## Bài tập

::: solution exr:brcr-four-braids
Ta viết một hoán vị $p$ dưới dạng danh sách $p(1), p(2), p(3), p(4)$, và chữ cuối cùng tác động trước.

- $s_1 s_2 s_3$ có tổng số mũ 3 và hoán vị $2, 3, 4, 1$.
- $s_1 s_2^{-1} s_1 s_2^{-1}$ có tổng số mũ 0. Hoán vị của $s_1 s_2^{-1}$ là $2, 3, 1, 4$, và bình phương của nó là $3, 1, 2, 4$.
- $s_2^2$ có tổng số mũ 2 và hoán vị $1, 2, 3, 4$.
- $s_1 s_3^{-1} s_2$ có tổng số mũ 1. Ta được $1 \mapsto 1 \mapsto 1 \mapsto 2$, $2 \mapsto 3 \mapsto 4 \mapsto 4$, $3 \mapsto 2 \mapsto 2 \mapsto 1$ và $4 \mapsto 4 \mapsto 3 \mapsto 3$. Hoán vị là $2, 4, 1, 3$.
:::

::: solution exr:brcr-unit-strict
Trong một phạm trù ngặt, $I \otimes I = I$. Lục giác thứ nhất cho $A$, $I$, $I$ là $\sigma_{A, I} = (1_I \otimes \sigma_{A, I}) \circ (\sigma_{A, I} \otimes 1_I) = \sigma_{A, I} \circ \sigma_{A, I}$. Một phép bện là khả nghịch, nên $\sigma_{A, I} = 1_A$.
:::

::: solution exr:brcr-klein-signs
Cho $x$ và $y$ là các phần tử sinh. Một song đặc trưng được xác định bởi bốn giá trị $\chi(x, x)$, $\chi(x, y)$, $\chi(y, x)$ và $\chi(y, y)$. Mỗi cách chọn bốn dấu đều có thể xảy ra: nếu $a = x^{i} y^{j}$ và $b = x^{k} y^{l}$ thì tích $\chi(x, x)^{ik} \chi(x, y)^{il} \chi(y, x)^{jk} \chi(y, y)^{jl}$ chỉ phụ thuộc vào các số mũ modulo 2, và nó thỏa @eq:brcr-bicharacter. Vậy có $2^4 = 16$ song đặc trưng. Ta có một phép đối xứng khi và chỉ khi $\chi(a, b) \, \chi(b, a) = 1$ với mọi $a, b$. Với các dấu, điều này nói rằng $\chi(a, b) = \chi(b, a)$, tức là $\chi(x, y) = \chi(y, x)$. Có $2^3 = 8$ song đặc trưng như thế.
:::

::: solution exr:brcr-conjugate
Quan hệ bện là $(s_1 s_2) s_1 = s_2 (s_1 s_2)$. Vậy $(s_1 s_2) \, s_1 \, (s_1 s_2)^{-1} = s_2$.
:::

::: solution exr:brcr-inverse-braiding
Các ánh xạ $\bar\sigma_{A, B} \colon A \otimes B \to B \otimes A$ là các đẳng cấu. Nếu ta nghịch đảo đẳng thức về tính tự nhiên @eq:brcr-natural cho $\sigma_{B, A}$ và $\sigma_{B', A'}$, ta được đẳng thức cho $\bar\sigma$. Nghịch đảo của lục giác thứ hai cho $B$, $C$, $A$ là
$$ \bar\sigma_{A, B \otimes C} = \sigma_{B \otimes C, A}^{-1} = \bigl( (\sigma_{B, A} \otimes 1_C) \circ (1_B \otimes \sigma_{C, A}) \bigr)^{-1} = (1_B \otimes \bar\sigma_{A, C}) \circ (\bar\sigma_{A, B} \otimes 1_C) . $$
Đây là lục giác thứ nhất cho $\bar\sigma$. Theo cùng cách, từ lục giác thứ nhất của $\sigma$ ta được lục giác thứ hai của $\bar\sigma$. Đẳng thức $\bar\sigma_{A, B} = \sigma_{A, B}$ nói rằng $\sigma_{B, A} \circ \sigma_{A, B} = 1$. Đây là định nghĩa của một phép đối xứng.
:::

::: solution exr:brcr-abelianized
Cho $Q$ là thương abel lớn nhất của $B_n$. Trong $Q$, quan hệ bện $s_i s_{i + 1} s_i = s_{i + 1} s_i s_{i + 1}$ cho $s_i = s_{i + 1}$. Vậy $Q$ được sinh bởi một phần tử $s$, là ảnh của mọi $s_i$. Tổng số mũ $e \colon B_n \to \mathbb{Z}$ đi tới một nhóm abel, nên nó cho một đồng cấu $Q \to \mathbb{Z}$ với $s^k \mapsto k$. Đây là một đẳng cấu.
:::

::: solution exr:brcr-pure-three
Một hạt nhân là nhóm con chuẩn tắc, và $\pi(s_1^2) = \pi(s_2^2) = 1$. Vậy cả ba phần tử nằm trong $N$. Với @eq:brcr-sl2, ảnh của chúng trong $\operatorname{SL}_2(\mathbb{Z})$ là
$$ P^2 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} , \qquad Q^2 = \begin{pmatrix} 1 & 0 \\ -2 & 1 \end{pmatrix} , \qquad Q P^2 Q^{-1} = \begin{pmatrix} 3 & 2 \\ -2 & -1 \end{pmatrix} . $$
Vậy chúng khác nhau. Chỉ số của $N$ là cấp của ảnh $S_3$, tức là 6.
:::

::: solution exr:brcr-two-three
Ta có $a = s_1 s_2 s_1 = s_2 s_1 s_2$. Vậy $a^2 = (s_1 s_2 s_1)(s_2 s_1 s_2) = (s_1 s_2)^3 = b^3$. Phần tử này giao hoán với $a$ và với $b$. Vì $s_1 = b^{-1} a$ và $s_2 = s_1^{-1} b = a^{-1} b^2$, các phần tử $a$ và $b$ sinh ra $B_3$. Vậy $a^2$ nằm trong tâm.

Cho $\Gamma = \langle a, b \mid a^2 = b^3 \rangle$. Phép tính trên cho một đồng cấu $\Gamma \to B_3$ theo @thm:pres-dyck. Trong $\Gamma$, đặt $t_1 = b^{-1} a$ và $t_2 = a^{-1} b^2$. Khi đó $t_1 t_2 = b^{-1} b^2 = b$, nên $t_1 t_2 t_1 = b \, b^{-1} a = a$ và $t_2 t_1 t_2 = a^{-1} b^2 \, b = a^{-1} b^3 = a$. Vậy có một đồng cấu $B_3 \to \Gamma$ với $s_i \mapsto t_i$. Cả hai hợp thành giữ yên các phần tử sinh, nên hai nhóm đẳng cấu với nhau.
:::

::: solution exr:brcr-opposite
Viết $\sigma = \sigma_{M, M}$ và $\mu' = \mu \circ \sigma$. Theo tính tự nhiên, $\sigma \circ (\mu \otimes 1) = (1 \otimes \mu) \circ \sigma_{M \otimes M, M}$ và $\sigma \circ (1 \otimes \mu) = (\mu \otimes 1) \circ \sigma_{M, M \otimes M}$. Các lục giác viết hai phép bện ở vế phải thành các tích của $\sigma_1 = \sigma \otimes 1$ và $\sigma_2 = 1 \otimes \sigma$. Vậy
$$ \mu' \circ (\mu' \otimes 1) = \mu \circ (1 \otimes \mu) \circ \sigma_1 \sigma_2 \sigma_1 , \qquad \mu' \circ (1 \otimes \mu') = \mu \circ (\mu \otimes 1) \circ \sigma_2 \sigma_1 \sigma_2 . $$
Hai cấu xạ này bằng nhau theo luật kết hợp của $\mu$ và theo @thm:brcr-yang-baxter. Với đơn vị, $\sigma \circ (\eta \otimes 1) = 1 \otimes \eta$ theo tính tự nhiên và @prop:brcr-unit. Vậy $\mu' \circ (\eta \otimes 1) = \mu \circ (1 \otimes \eta) = 1$, và phía bên kia làm tương tự. Với $\sigma^{-1}$, ta dùng cùng kết quả cho phép bện $\bar\sigma$ của @exr:brcr-inverse-braiding.
:::

::: solution exr:brcr-super-tensor
Đặt $e = x \otimes 1$ và $f = 1 \otimes x$. Khi đó $e^2 = f^2 = 1$. Theo @eq:brcr-tensor-monoid, $e f = x \otimes x$ và $f e = - x \otimes x$, vì $x$ vượt qua $x$. Vậy $A \otimes A$ có cơ sở $1, e, f, ef$ và các quan hệ $e^2 = f^2 = 1$ và $fe = -ef$. Các ma trận
$$ E = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} , \qquad F = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad E F = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} $$
thỏa cùng các quan hệ ấy. Vậy $e \mapsto E$, $f \mapsto F$ cho một đồng cấu đại số $A \otimes A \to M_2(K)$. Các ma trận $1, E, F, EF$ độc lập tuyến tính vì $2 \neq 0$. Vậy đây là một đẳng cấu.

Với phép đổi chỗ, $e$ và $f$ giao hoán, và ta được một đại số giao hoán. Theo định lý số dư Trung Hoa, $A \cong K \times K$ khi xét như một đại số không có phân bậc, nên kết quả là $K^4$ với tích theo từng thành phần.
:::

::: solution exr:brcr-deterministic
Cho $f \colon X \to Y$ là một cấu xạ. Phần tử của $\operatorname{copy}_Y \circ f$ ứng với $x$ và $(y, y')$ là $f(y \mid x)$ nếu $y = y'$, và là 0 trong trường hợp còn lại. Phần tử của $(f \otimes f) \circ \operatorname{copy}_X$ là $f(y \mid x) \, f(y' \mid x)$. Nếu chúng khớp nhau thì $f(y \mid x) \, f(y' \mid x) = 0$ với $y \neq y'$. Vậy với mỗi $x$, có nhiều nhất một phần tử $f(y \mid x)$ khác 0. Tổng là 1, nên đúng một phần tử bằng 1. Vậy $f$ là một ánh xạ giữa các tập hợp. Ngược lại, với một ánh xạ, hai phần tử khớp nhau, vì $1 \cdot 1 = 1$ và $0 \cdot 0 = 0$.
:::

::: solution exr:brcr-lean
Hạng thức `h` là tính tự nhiên đối với phép bện của $Y$ và $Z$. Lục giác viết lại cả hai vế của `h`. Sau đó ta hợp thành với phép kết hợp cuối cùng, và `simpa` bỏ các phép kết hợp triệt tiêu nhau.

```lean
import Mathlib.CategoryTheory.Monoidal.Braided.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] [BraidedCategory C] (X Y Z : C) :
    (α_ X Y Z).inv ≫ (β_ X Y).hom ▷ Z ≫ (α_ Y X Z).hom ≫ Y ◁ (β_ X Z).hom ≫
      (α_ Y Z X).inv ≫ (β_ Y Z).hom ▷ X ≫ (α_ Z Y X).hom =
    X ◁ (β_ Y Z).hom ≫ (α_ X Z Y).inv ≫ (β_ X Z).hom ▷ Y ≫ (α_ Z X Y).hom ≫
      Z ◁ (β_ X Y).hom := by
  have h : (β_ X (Y ⊗ Z)).hom ≫ (β_ Y Z).hom ▷ X =
      X ◁ (β_ Y Z).hom ≫ (β_ X (Z ⊗ Y)).hom :=
    (BraidedCategory.braiding_naturality_right X (β_ Y Z).hom).symm
  rw [BraidedCategory.braiding_tensor_right_hom,
    BraidedCategory.braiding_tensor_right_hom] at h
  have k := congrArg (· ≫ (α_ Z Y X).hom) h
  simpa using k
```
:::

::: solution exr:brcr-center-count
Hãy cho $D_4$ dưới dạng nhóm các hoán vị của bốn đỉnh một hình vuông, và cho $Q_8$ qua phép nhân trái của nó trên tám phần tử của chính nó. Cả hai nhóm đều có năm lớp liên hợp: $1$, một phần tử $z$ nằm trong tâm, và ba lớp có hai phần tử (@prop:ctab-d4-q8). Với $1$ và $z$, tâm hóa tử là cả nhóm, có 5 biểu diễn bất khả quy. Với mỗi lớp còn lại, tâm hóa tử có cấp $8 / 2 = 4$, nên nó là nhóm abel và có 4 biểu diễn bất khả quy. Tổng là $5 + 5 + 4 + 4 + 4 = 22$, và chương trình tìm được cùng con số ấy cho cả hai nhóm.
:::

::: solution exr:brcr-weighted-flip
1. Cả hai vế gửi $e_i \otimes e_j \otimes e_k$ tới một bội của $e_k \otimes e_j \otimes e_i$. Ở mỗi vế, mỗi cặp đổi thứ tự một lần, với thừa số riêng của nó. Vậy trong cả hai trường hợp, hệ số của bội này là $q_{ij} \, q_{ik} \, q_{jk}$. Ta có $c^2(e_i \otimes e_j) = q_{ij} \, q_{ji} \, e_i \otimes e_j$. Vậy $c^2 = 1$ khi và chỉ khi $q_{11}$ và $q_{22}$ là $\pm 1$ và $q_{12} \, q_{21} = 1$.
2. Lấy $G = \mathbb{Z}^2$ với cơ sở $g_1, g_2$. Có đúng một song đặc trưng $\chi$ thỏa $\chi(g_i, g_j) = q_{ij}$, cụ thể là $\chi(\sum_i a_i g_i, \sum_j b_j g_j) = \prod_{i, j} q_{ij}^{a_i b_j}$. Cho $e_i$ có bậc $g_i$. Khi đó $c = \sigma_{V, V}$ theo @eq:brcr-chi. Vậy phần 1 cũng là một trường hợp của @thm:brcr-yang-baxter.
:::

::: solution exr:brcr-quadratic
1. Một tương đương biến vật đơn thành vật đơn. Vậy $F(K_a) \cong K_{\varphi(a)}$ với một song ánh $\varphi$ của $\mathbb{Z}/3$. Vì $F(K_a) \otimes F(K_b) \cong F(K_a \otimes K_b) \cong F(K_{a + b})$, song ánh này là một tự đẳng cấu. Trên $K_a \otimes K_a$, ánh xạ $\sigma$ là $\chi(a, a)$ nhân với ánh xạ đồng nhất. Vì $F$ tuyến tính, $F(\sigma) = \chi(a, a) \cdot 1$. Trên $F(K_a) \otimes F(K_a)$, phép bện là $\chi'(\varphi(a), \varphi(a)) \cdot 1$. Bây giờ @eq:brcr-braided-functor với $A = B = K_a$ cho $\chi(a, a) = \chi'(\varphi(a), \varphi(a))$.
2. Các tự đẳng cấu là $\varphi(a) = a$ và $\varphi(a) = -a$, và $\chi'(-a, -a) = \chi'(a, a)$. Vậy $\chi(1, 1) = \chi'(1, 1)$. Ba phép bện có các giá trị $1$, $\zeta$ và $\zeta^2$, và chúng khác nhau.

Hàm $a \mapsto \chi(a, a)$ là một dạng toàn phương trên nhóm. Lời giải cho thấy nó không thay đổi qua một tương đương bện.
:::

::: solution exr:brcr-center-double
Các ánh xạ $\sigma_{A, X}$ tự nhiên theo $X$ và khả nghịch, và @eq:brcr-half là lục giác thứ nhất. Vậy $(A, \sigma_{A, -})$ là một vật của tâm. Do tính tự nhiên của $\sigma$ theo đối số thứ nhất, mỗi cấu xạ $f \colon A \to B$ của $\mathcal{C}$ thỏa @eq:brcr-center-morphism. Vậy hàm tử này đầy đủ, và nó trung thành vì nó giữ nguyên $f$. Với tích tensor, @eq:brcr-center-tensor cho $\delta_X = (\sigma_{A, X} \otimes 1_B) \circ (1_A \otimes \sigma_{B, X})$, và đây là $\sigma_{A \otimes B, X}$ theo lục giác thứ hai. Vậy hàm tử này là monoidal, với các cấu xạ đồng nhất làm ánh xạ cấu trúc. Phép bện của hai ảnh là $\sigma_{A, B}$, nên hàm tử là bện đối với $\sigma$.

Theo @exr:brcr-inverse-braiding, $\bar\sigma_{A, X} = \sigma_{X, A}^{-1}$ cũng là một phép bện. Hàm tử thứ hai là hàm tử thứ nhất ứng với $\bar\sigma$, nên nó có cùng các tính chất, và nó là hàm tử bện đối với phép bện $\bar\sigma$ của $\mathcal{C}$.
:::

::: solution exr:brcr-faithful
1. Một phần tử của $B_2$ là $b = s_1^k$. Nếu $b$ giữ yên mọi phần tử của $F_2$ thì $b^2 = s_1^{2k}$ cũng vậy. Ở đây $s_1^2$ là vòng xoắn đầy đủ, và theo @prop:brcr-artin-action, nó tác động bằng $x \mapsto X^{-1} x X$ với $X = x_1 x_2$. Vậy $X^k$ giao hoán với $x_1$ trong nhóm tự do trên $x_1$ và $x_2$. Với $k > 0$, các từ $x_1 X^k$ và $X^k x_1$ là rút gọn và khác nhau, vì chữ thứ hai là $x_1$ trong từ thứ nhất và là $x_2$ trong từ thứ hai. Với $k < 0$, ta lấy nghịch đảo. Vậy $k = 0$.
2. Một chương trình liệt kê $1 + 2 + 4 + \dots + 64 = 127$ từ. Nó ghép hai từ vào một lớp nếu từ này trở thành từ kia bằng một bước $s_1 s_2 s_1 \leftrightarrow s_2 s_1 s_2$. Với các độ dài $0, 1, \dots, 6$, nó tìm được $1, 2, 4, 7, 12, 20, 33$ lớp, tổng cộng 79 lớp. Các từ trong một lớp bằng nhau trong $B_3$. Sau đó nó tính các từ rút gọn $b \cdot x_1$, $b \cdot x_2$, $b \cdot x_3$ cho một từ của mỗi lớp, và tìm được 79 tác động khác nhau. Vậy hai từ có cùng tác động nằm trong cùng một lớp, và chúng bằng nhau trong $B_3$. Phép kiểm thử `TestPositive` của gói `braids` làm việc này.
:::
