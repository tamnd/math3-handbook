---
title: "Bó chính tắc"
source: content/G13-schemes/10-smooth-morphisms/10-smo-canonical.md
source_hash: "679e12b2"
translator: agent
reviewed_by: ""
---

## Các định thức

Trên một đường cong trơn, bó các vi phân có hạng $1$. Khi số chiều cao hơn, ta được một bó hạng $1$ từ lũy thừa ngoài cao nhất. Nếu $M$ là một $B$-môđun tự do với cơ sở $m_1, \dots, m_r$ thì $\Lambda^rM$ là tự do với cơ sở $m_1 \wedge \dots \wedge m_r$. Một phép đổi cơ sở nhân phần tử này với định thức (A6, @prop:talg-det-top).

Cho $\mathcal{E}$ là một bó tự do địa phương hạng $r$ trên một lược đồ $X$. *Định thức* $\det\mathcal{E} = \Lambda^r\mathcal{E}$ là bó được cho bởi $\Lambda^r\mathcal{E}(U)$ trên các tập mở afin $U$ mà trên đó $\mathcal{E}$ là tự do. Với một $U'$ nhỏ hơn, một cơ sở đi đến một cơ sở, nên các bó này trùng nhau trên các phần giao và dán lại được. Bó $\det\mathcal{E}$ là tự do địa phương hạng $1$. Chương 9 gọi nó là một bó khả nghịch (@def:lbd-invertible). Đối ngẫu của một bó khả nghịch là $\mathcal{L}^\vee = \mathcal{H}om(\mathcal{L}, \mathcal{O}_X)$.

::: lemma lem:smo-det (Định thức trong một dãy khớp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $0 \to \mathcal{E}' \to \mathcal{E} \to \mathcal{E}'' \to 0$ là một dãy khớp của các bó tự do địa phương có hạng $a$, $a + b$ và $b$. Khi đó $\det\mathcal{E}' \otimes \det\mathcal{E}'' \cong \det\mathcal{E}$.
:::

::: proof
Cho $U$ là một tập mở afin mà trên đó $\mathcal{E}'$ và $\mathcal{E}''$ là tự do, với các cơ sở $e_1, \dots, e_a$ và $\bar{e}_{a + 1}, \dots, \bar{e}_{a + b}$. Trên $U$, dãy các lát cắt là khớp (@cor:qcoh-sections-exact). Nâng các $\bar{e}_j$ lên $e_j \in \mathcal{E}(U)$. Khi đó $e_1, \dots, e_{a + b}$ là một cơ sở của $\mathcal{E}(U)$. Gửi
$$ (e_1 \wedge \dots \wedge e_a) \otimes (\bar{e}_{a + 1} \wedge \dots \wedge \bar{e}_{a + b}) \mapsto e_1 \wedge \dots \wedge e_{a + b} . $$
Các phép nâng khác nhau một phần tử của $\mathcal{E}'(U)$, và $e_1 \wedge \dots \wedge e_a \wedge e' = 0$ với $e' \in \mathcal{E}'(U)$. Vậy kết quả không phụ thuộc vào các phép nâng. Các cơ sở khác nhân cả hai vế với cùng hai định thức. Vậy các ánh xạ cho tất cả các $U$ trùng nhau trên các phần giao, và chúng dán lại thành một đẳng cấu.
:::

::: definition def:smo-canonical (Bó chính tắc) {lean="none: định nghĩa dùng bó vi phân của một cấu xạ lược đồ, mà Mathlib không có"}
Cho $X \to S$ là trơn với số chiều tương đối $d$. **Bó chính tắc** của $X$ trên $S$ là $\omega_{X/S} = \det\Omega_{X/S} = \Lambda^d\Omega_{X/S}$. Nếu $X$ trơn trên một trường $k$, ta viết $\omega_X$ thay cho $\omega_{X/\operatorname{Spec} k}$.
:::

Theo @thm:smo-euler và bổ đề, $\omega_{\mathbb{P}^n_A/A} \otimes \mathcal{O} \cong \det(\mathcal{O}(-1)^{n + 1}) = \mathcal{O}(-1)^{\otimes(n + 1)}$. Vậy
$$ \omega_{\mathbb{P}^n_A/A} \cong \mathcal{O}(-n - 1) . $$ {#eq:smo-canonical-projective}
Trên $U_0$ với các tọa độ $t_i = x_i/x_0$, dạng $dt_1 \wedge \dots \wedge dt_n$ ứng với $\pm x_0^{-n - 1}$. Một dạng với hệ số hằng có một cực điểm cấp $n + 1$ dọc theo siêu phẳng $x_0 = 0$.

Nếu $X$ là nguyên thì $\omega_X \cong \mathcal{O}_X(K_X)$ với một ước Cartier $K_X$ nào đó (@thm:lbd-cartier-pic). Nó được gọi là một *ước chính tắc*. Với một đường cong xạ ảnh trơn trên một trường đóng đại số có đặc số $0$, nó là ước chính tắc của G7 (@prop:cdiv-canonical). G7 nhận xét rằng điều này vẫn đúng trong đặc số $p$.

## Công thức liên hợp

Cho $Y$ là một đường cong trơn trên một mặt trơn $X$. Tại một điểm của $Y$, các vi phân của $X$ có hai hướng: một hướng dọc theo $Y$, và một hướng cắt ngang $Y$ (@fig:smo-adjunction). Hướng thứ hai thuộc về phương trình của $Y$.

::: figure fig:smo-adjunction {fig=g13-smo-adjunction width=0.75}
Một đường cong trơn $Y$ trên một mặt trơn $X$, với một vectơ tiếp xúc và một vectơ pháp tuyến tại một điểm. Phương trình địa phương $f$ của $Y$ không thay đổi ở cấp một dọc theo vectơ tiếp xúc, và nó thay đổi dọc theo vectơ pháp tuyến.
:::

::: theorem thm:smo-adjunction (Công thức liên hợp) {lean="none: phát biểu dùng bó chính tắc, mà thư viện này chưa phát biểu"}
Cho $X$ trơn với số chiều tương đối $d \ge 1$ trên một trường $k$. Cho $i : Y \to X$ là một lược đồ con đóng mà iđêan $\mathcal{I}$ của nó về mặt địa phương được sinh bởi một phần tử không phải là ước của không. Cho $Y$ trơn trên $k$. Khi đó $Y$ có số chiều tương đối $d - 1$, dãy
$$ 0 \to \mathcal{I}/\mathcal{I}^2 \to i^\ast\Omega_{X/k} \to \Omega_{Y/k} \to 0 $$ {#eq:smo-conormal-exact}
là khớp, và
$$ \omega_Y \cong i^\ast(\omega_X \otimes \mathcal{I}^\vee) . $$ {#eq:smo-adjunction}
:::

::: proof
Cho $y \in Y$, và cho $f$ sinh ra $\mathcal{I}$ gần $y$. Vành $\mathcal{O}_{X,y}$ là một miền nguyên, theo @thm:smo-regular và @thm:rlr-domain. Vậy $\dim\mathcal{O}_{Y,y} = \dim\mathcal{O}_{X,y} - 1$ (A7, @prop:hsam-hypersurface). Theo @thm:smo-regular cho $X$ và $Y$, số chiều tương đối của $Y$ tại $y$ là $d - 1$.

Theo @prop:smo-sheaf-rules, dãy là khớp, có thể trừ ở bên trái. Bó $\mathcal{I}/\mathcal{I}^2 = i^\ast\mathcal{I}$ là tự do hạng $1$ gần $y$, với cơ sở $f$. Trong các thớ thặng dư tại $y$, ta có các số chiều $1$, $d$ và $d - 1$. Vậy $df$ khác $0$ trong thớ thặng dư của $i^\ast\Omega_{X/k}$. Chọn $g_2, \dots, g_d \in \mathcal{O}_{X,y}$ sao cho $dg_2, \dots, dg_d$ là một cơ sở của $\Omega_{Y/k} \otimes \kappa(y)$. Khi đó $df, dg_2, \dots, dg_d$ sinh ra môđun tự do $(i^\ast\Omega_{X/k})_y$ hạng $d$, theo bổ đề Nakayama. Vậy chúng là một cơ sở (A6, @prop:talg-surjective-injective). Do đó $f \mapsto df$ là đơn ánh trên $\mathcal{O}_{Y,y} \cdot f$.

Theo @lem:smo-det, $i^\ast\omega_X \cong i^\ast\mathcal{I} \otimes \omega_Y$. Lấy tích tensor với đối ngẫu của $i^\ast\mathcal{I}$, ta được @eq:smo-adjunction.
:::

Đẳng cấu @eq:smo-adjunction là **công thức liên hợp cho các lược đồ**. Giả thiết rằng $Y$ trơn là cần thiết. Nếu $Y$ không trơn trên $k$ thì $df$ bằng $0$ trong thớ thặng dư tại một điểm nào đó, và $\Omega_{Y/k}$ không tự do địa phương hạng $d - 1$. Nếu $X$ là nguyên thì $\mathcal{I}^\vee = \mathcal{O}_X(Y)$ theo ký hiệu của Chương 9 (@def:lbd-cartier), và công thức trở thành $K_Y = (K_X + Y)|_Y$ cho các lớp ước.

::: corollary cor:smo-hypersurface (Siêu mặt) {lean="none: phát biểu dùng bó chính tắc, mà thư viện này chưa phát biểu"}
Cho $n \ge 2$, cho $k$ là một trường và $F \in k[x_0, \dots, x_n]$ là một dạng khác không có bậc $d \ge 1$. Giả sử $Y = V_+(F) \subset \mathbb{P}^n_k$ trơn trên $k$. Khi đó $\omega_Y \cong \mathcal{O}(d - n - 1)|_Y$.
:::

::: proof
Phép nhân với $F$ là một đẳng cấu từ $\mathcal{O}(-d)$ lên iđêan $\mathcal{I}$ của $Y$. Vậy $\mathcal{I}^\vee \cong \mathcal{O}(d)$. Bây giờ hãy dùng @eq:smo-canonical-projective và @thm:smo-adjunction.
:::

Khi nào thì $Y$ trơn trên $k$? Trên $U_i$, phương trình của nó là $f = F/x_i^d$, một đa thức theo các $x_j/x_i$. Theo @thm:smo-regular, $Y$ trơn tại $y \in U_i$ khi và chỉ khi có một $\partial F/\partial x_j$ với $j \neq i$ khác $0$ tại $y$. Theo công thức Euler $\sum x_j\,\partial F/\partial x_j = d \cdot F$, điều này tương đương với: không phải tất cả $n + 1$ đạo hàm đều triệt tiêu tại $y$.

::: example ex:smo-hypersurfaces (Các đường cong và các mặt)
1. *Đường cong phẳng.* Một đường cong bậc ba trơn có $\omega_Y \cong \mathcal{O}_Y$. Với đường cong bậc ba của @ex:smo-cubic-coordinates, ta đã thấy điều này trên phần afin: $dx/2y$ là một cơ sở của $\Omega$. Với một đường cong trơn bậc $d$, ta được $\mathcal{O}(d - 3)|_Y$. Đây là G7, @thm:cdiv-plane-genus.
2. *Một mặt bậc bốn.* Cho đặc số của $k$ khác $2$, và cho $F = x_0^4 + x_1^4 + x_2^4 + x_3^4$. Các đạo hàm $4x_i^3$ không có không điểm chung trong $\mathbb{P}^3_k$, nên $Y$ là trơn. Ở đây $d - n - 1 = 0$, và $\omega_Y \cong \mathcal{O}_Y$. Vậy $Y$ có một $2$-dạng không có không điểm. Trong đặc số $2$, cùng đa thức $F$ này là $(x_0 + x_1 + x_2 + x_3)^4$, và $Y$ không rút gọn.
3. *Một mặt bậc hai* có $\omega_Y \cong \mathcal{O}(-2)|_Y$. Với $x_0x_3 = x_1x_2$, điều này khớp với $\mathbb{P}^1 \times \mathbb{P}^1$, nơi @exr:smo-products cho $\Omega$ dưới dạng tổng của hai kéo lùi của $\mathcal{O}(-2)$.
:::

::: check chk:smo-canonical
1. Cho $\mathcal{E}$ là tự do địa phương hạng $2$ và $\mathcal{L}$ là tự do địa phương hạng $1$. Chứng tỏ rằng $\det(\mathcal{E} \otimes \mathcal{L}) \cong \det\mathcal{E} \otimes \mathcal{L}^{\otimes 2}$.
2. Với những $d$ nào thì bó chính tắc của một siêu mặt trơn bậc $d$ trong $\mathbb{P}^4_k$ là tầm thường?
3. Tính $\omega_Y$ cho một đường thẳng $Y$ trong $\mathbb{P}^2_k$ bằng hệ quả, và so sánh với $\mathbb{P}^1_k$.
4. Lược đồ $x_0^3 + x_1^3 + x_2^3 = 0$ có trơn trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$ không?
:::
