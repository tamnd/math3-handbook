---
title: "Lát cắt và ảnh trực tiếp"
source: content/A10-homological-algebra/13-total-derived-functors/06-tdrf-sheaves.md
source_hash: "702319c2"
translator: agent
reviewed_by: ""
---

## Leray như một đẳng cấu

Mọi bó ở đây là bó các nhóm abel. Cho $f\colon X \to Y$ là một ánh xạ liên tục. Các hàm tử $\Gamma(X, -)$ và $f_\ast$ là khớp trái, và các bó trên $X$ có đủ vật nội xạ (@thm:resl-sheaves). Vậy có các hàm tử dẫn xuất
$$ \mathbf{R}\Gamma(X, -)\colon \mathsf{D}^+(\mathsf{Sh}(X)) \to \mathsf{D}^+(\mathsf{Ab}), \qquad \mathbf{R}f_\ast\colon \mathsf{D}^+(\mathsf{Sh}(X)) \to \mathsf{D}^+(\mathsf{Sh}(Y)) , $$ {#eq:tdrf-sheaf-functors}
với đối đồng điều $H^i(X, \mathcal{F})$ và $R^if_\ast\mathcal{F}$ tại một bó $\mathcal{F}$. Nếu $Y$ là một điểm, chúng là cùng một hàm tử.

::: corollary cor:tdrf-leray (Ảnh trực tiếp của một hợp thành) {lean="none: phát biểu dùng ảnh trực tiếp dẫn xuất của các bó, mà Mathlib không có"}
Với các ánh xạ liên tục $f\colon X \to Y$ và $g\colon Y \to Z$ có một đẳng cấu tự nhiên $\mathbf{R}(gf)_\ast \cong \mathbf{R}g_\ast \circ \mathbf{R}f_\ast$. Đặc biệt
$$ \mathbf{R}\Gamma(Y, \mathbf{R}f_\ast\mathcal{F}) \cong \mathbf{R}\Gamma(X, \mathcal{F}) . $$ {#eq:tdrf-leray}
:::

::: proof
Hàm tử $f_\ast$ có liên hợp trái $f^{-1}$ (@thm:shv-image-adjunction). Hàm tử này là khớp, vì các thớ của nó là các thớ của bó đã cho. Vậy $f_\ast$ gửi các bó nội xạ đến các bó nội xạ (@prop:resl-adjoint). Bây giờ áp dụng @thm:tdrf-composite cho các phức bó nội xạ bị chặn dưới.
:::

Cùng với @thm:tdrf-spectral, điều này lại cho dãy phổ Leray của @thm:grss-leray: trang $2$ và giới hạn là như nhau.

::: proposition prop:tdrf-inverse-image (Ảnh ngược và ảnh trực tiếp dẫn xuất) {lean="none: phát biểu dùng ảnh trực tiếp dẫn xuất của các bó, mà Mathlib không có"}
Với $\mathcal{G}$ trong $\mathsf{D}(\mathsf{Sh}(Y))$ và $\mathcal{F}$ trong $\mathsf{D}^+(\mathsf{Sh}(X))$ có một đẳng cấu tự nhiên
$$ \operatorname{Hom}_{\mathsf{D}(\mathsf{Sh}(X))}(f^{-1}\mathcal{G}, \mathcal{F}) \cong \operatorname{Hom}_{\mathsf{D}(\mathsf{Sh}(Y))}(\mathcal{G}, \mathbf{R}f_\ast\mathcal{F}) . $$ {#eq:tdrf-inverse-image}
:::

::: proof
Thay $\mathcal{F}$ bằng một phức bó nội xạ bị chặn dưới $\mathcal{I}$. Phép liên hợp ở từng bậc cho $\operatorname{Hom}_{\mathsf{K}}(f^{-1}\mathcal{G}, \mathcal{I}) \cong \operatorname{Hom}_{\mathsf{K}}(\mathcal{G}, f_\ast\mathcal{I})$. Cả $\mathcal{I}$ và $f_\ast\mathcal{I}$ đều là các phức vật nội xạ bị chặn dưới. Vậy theo @thm:dcat-injectives, đây là các nhóm cấu xạ trong các phạm trù dẫn xuất.
:::

Các bó không có đủ vật xạ ảnh (@prop:resl-no-projectives), nên @prop:tdrf-adjoint-pair không áp dụng được ở đây. Cũng không cần đến nó, vì $f^{-1}$ là khớp.

## Đường tròn và phủ hai lá của nó

::: example ex:tdrf-circle-point (Đường tròn trên một điểm)
Cho $f$ là ánh xạ từ $S^1$ đến một điểm. Phức $\mathbf{R}f_\ast\mathbb{Z} = \mathbf{R}\Gamma(S^1, \mathbb{Z})$ có đối đồng điều $\mathbb{Z}$ ở các bậc $0$ và $1$ (@prop:drvf-circle). Theo @thm:dcat-hereditary
$$ \mathbf{R}f_\ast\mathbb{Z} \cong \mathbb{Z} \oplus \mathbb{Z}[-1] . $$
Vậy với không gian này, phức không biết nhiều hơn các nhóm đối đồng điều của nó.
:::

::: example ex:tdrf-double-cover (Phủ hai lá)
Cho $p\colon S^1 \to S^1$ là $z \mapsto z^2$ trên các số phức có giá trị tuyệt đối $1$. Một cung ngắn $V$ có nghịch ảnh là hai cung, và mỗi cung được ánh xạ đồng phôi lên $V$. Vậy một lớp trong $H^i(p^{-1}(V), \mathcal{F})$ với $i > 0$ trở thành $0$ trên các cung nhỏ hơn (@prop:drvf-locally-zero). Theo @thm:grss-leray, $R^ip_\ast\mathcal{F} = 0$ với $i > 0$, và
$$ \mathbf{R}p_\ast\mathcal{F} = p_\ast\mathcal{F}, \qquad H^i(S^1, p_\ast\mathcal{F}) \cong H^i(S^1, \mathcal{F}) . $$ {#eq:tdrf-double-cover}
Bó $p_\ast\mathbb{Z}$ là $\mathbb{Z}^2$ trên mỗi cung ngắn, và một vòng đi quanh đường tròn đổi chỗ hai hạng tử. Các hàm hằng cho một bó con $\mathbb{Z}$. Bó thương $\mathbb{Z}_-$ là $\mathbb{Z}$ trên các cung ngắn, qua $(a, b) \mapsto a - b$, và một vòng đổi dấu:
$$ 0 \to \mathbb{Z} \to p_\ast\mathbb{Z} \to \mathbb{Z}_- \to 0 . $$ {#eq:tdrf-cover-sequence}

Phủ đường tròn bằng hai cung đóng gặp nhau tại hai điểm. Trên các cung, $\mathbb{Z}_-$ là hằng và không có đối đồng điều bậc cao. Theo @prop:drvf-mayer-vietoris-closed, đối đồng điều của nó là đối đồng điều của $\mathbb{Z}^2 \to \mathbb{Z}^2$, $(a, b) \mapsto (a - b, a + b)$, với định thức $2$. Vậy $H^0(S^1, \mathbb{Z}_-) = 0$ và $H^1(S^1, \mathbb{Z}_-) = \mathbb{Z}/2$. Dãy khớp dài của @eq:tdrf-cover-sequence kết thúc bằng
$$ 0 \to H^1(S^1, \mathbb{Z}) \xrightarrow{\ p^\ast\ } H^1(S^1, \mathbb{Z}) \to \mathbb{Z}/2 \to 0 . $$
Vậy $p^\ast$ là phép nhân với $2$ hoặc $-2$, vì ánh xạ quấn quanh đường tròn hai lần.
:::

::: check chk:tdrf-sheaves
1. Cho $i\colon Z \to X$ là phép nhúng của một tập con đóng. Tìm $\mathbf{R}i_\ast$, và đọc @eq:tdrf-leray cho nó.
2. @eq:tdrf-cover-sequence có chẻ ra không? Hãy nhìn $H^0$ và $H^1$.
3. Lấy $\mathcal{G} = \mathbb{Z}[-n]$ trong @eq:tdrf-inverse-image. Bạn thu được đẳng cấu nào?
:::
