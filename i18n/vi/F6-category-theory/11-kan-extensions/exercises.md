---
title: Bài tập
source: content/F6-category-theory/11-kan-extensions/exercises.md
source_hash: "61c47c5a"
translator: agent
reviewed_by: ""
---

::: exercise exr:kan-restriction-functor {level=1}
Cho $K \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử. Chứng minh rằng $K^\ast(S) = S \circ K$ và $K^\ast(\beta) = \beta K$ xác định một hàm tử $K^\ast \colon [\mathcal{D}, \mathcal{E}] \to [\mathcal{C}, \mathcal{E}]$, với phép ghép râu của @def:fnt-horizontal. Suy ra rằng phép thu hẹp các $G$-tập về một nhóm con $H$ là một hàm tử.
:::

::: exercise exr:kan-colimit-point {level=1}
Cho $\mathcal{C}$ là phạm trù rời rạc trên ba vật, và cho $F \colon \mathcal{C} \to \mathsf{Set}$ nhận các tập có $2$, $3$ và $4$ phần tử. Tính $\operatorname{Lan}_{!} F$ và $\operatorname{Ran}_{!} F$ dọc theo $! \colon \mathcal{C} \to \mathsf{1}$, cùng với kích thước của chúng, và cho biết đơn vị và đối đơn vị.
:::

::: exercise exr:kan-trivial-induced {level=1}
Cho $H$ tác động lên $X$ bằng tác động tầm thường. Chứng minh rằng $G \times_H X \cong G/H \times X$, trong đó $G$ chỉ tác động lên các lớp kề. Với $H = \{e, (1\,2)\}$ trong $S_3$ và $|X| = 3$, hãy đếm các phần tử và các quỹ đạo.
:::

::: exercise exr:kan-comma-identity {level=1}
Chứng minh rằng $(d, 1_d)$ là một vật cuối của $(1_{\mathcal{D}} \downarrow d)$, và $(d, 1_d)$ là một vật đầu của $(d \downarrow 1_{\mathcal{D}})$. Suy ra $\operatorname{Lan}_{1} F \cong F \cong \operatorname{Ran}_{1} F$ với mỗi $F \colon \mathcal{D} \to \mathcal{E}$, bằng @eq:kan-pointwise.
:::

::: exercise exr:kan-induced-orbits {level=2}
Cho $H \le G$ và cho $X$ là một $H$-tập. Chứng minh rằng $[g, x] \mapsto H x$ cho một song ánh từ các $G$-quỹ đạo của $G \times_H X$ tới các $H$-quỹ đạo của $X$. Chứng minh rằng nhóm con ổn định của $[e, x]$ trong $G$ là nhóm con ổn định của $x$ trong $H$. Suy ra rằng $G \times_H X$ là hợp rời của các $G$-tập $G/H_x$, mỗi tập ứng với một $H$-quỹ đạo $H x$, và suy ra phép đếm thứ nhất của @prop:kan-counts.
:::

::: exercise exr:kan-coinduced {level=2}
Cho $H = \{e, (1\,2)\}$ trong $S_3$, và cho $X = \{0, 1\}$ với $(1\,2)$ tác động như phép hoán đổi. Liệt kê các phần tử của $\operatorname{Hom}_H(S_3, X)$, và tìm các quỹ đạo của $S_3$ trên chúng cùng với kích thước của các quỹ đạo.
:::

::: exercise exr:kan-discrete-inclusion {level=2}
Cho $K$ là phép bao hàm của phạm trù rời rạc $\{0, 1\}$ vào $\mathsf{2}$, và cho $F(0) = A$ và $F(1) = B$. Tính $\operatorname{Lan}_K F$ và $\operatorname{Ran}_K F$ bằng @eq:kan-pointwise, cùng với giá trị của chúng trên cấu xạ $0 \to 1$. Cho biết các kích thước khi $|A| = 2$ và $|B| = 3$.
:::

::: exercise exr:kan-discrete-presheaf {level=2}
Cho $\mathcal{C}$ là một phạm trù rời rạc. Chứng minh rằng $\operatorname{el}(P)$ rời rạc với mỗi tiền bó $P$ trên $\mathcal{C}$. Từ @thm:kan-density, suy ra rằng $P$ là một đối tích của các tiền bó biểu diễn được, và cho biết nó dùng bao nhiêu bản sao của $\mathsf{y}(c)$.
:::

::: exercise exr:kan-end-nat-compute {level=2}
Cho $F, G \colon \mathsf{2} \to \mathsf{Set}$ với $F(0) = \{0, 1\}$, $F(1) = \{0\}$, $G(0) = G(1) = \{0, 1\}$, và $G(u)$ là ánh xạ đồng nhất. Tính mút của @eq:kan-end-nat như một tập con của $\prod_c \operatorname{Hom}(F(c), G(c))$. Tích có bao nhiêu họ, và mút có bao nhiêu họ?
:::

::: exercise exr:kan-adjoint-pointwise {level=3}
Cho $\mathcal{C}$ nhỏ, $\mathcal{D}$ nhỏ địa phương và $\mathcal{E}$ đối đầy đủ. Dùng @thm:kan-pointwise để dựng một hàm tử $\operatorname{Lan}_K \colon [\mathcal{C}, \mathcal{E}] \to [\mathcal{D}, \mathcal{E}]$. Chứng minh rằng nó là liên hợp trái của $K^\ast$, và từ đó chứng minh trực tiếp trường hợp này của @thm:kan-adjoint.
:::

::: exercise exr:kan-ran-pointwise {level=3}
Phát biểu chi tiết công thức theo điểm cho $\operatorname{Ran}_K F$, với nón $\rho^d$ trên $(d \downarrow K)$ và đối đơn vị. Chứng minh công thức đó bằng cách đối ngẫu hóa từng bước chứng minh của @thm:kan-pointwise, và kiểm tra từng hợp thành.
:::

::: exercise exr:kan-density-covariant {level=3}
Cho $\mathcal{C}$ nhỏ, và cho $F \colon \mathcal{C} \to \mathsf{Set}$ là một hàm tử. Chứng minh rằng $F$ là một đối giới hạn của các hàm tử $\operatorname{Hom}(c, -)$ trên $\operatorname{el}(F)^{\mathrm{op}}$, với đối nón cho bởi bổ đề Yoneda hiệp biến (@cor:yon-covariant).
:::

::: exercise exr:kan-yoneda-unique {level=3}
Cho $\mathcal{C}$ nhỏ và $\mathcal{E}$ nhỏ địa phương và đối đầy đủ. Chứng minh phần 2 của @thm:kan-yoneda-extension bằng mô tả các đối nón từ @eq:kan-realization tới $e$. Sau đó chứng minh rằng $F \mapsto \operatorname{Lan}_{\mathsf{y}} F$ và $L \mapsto L \circ \mathsf{y}$ cho một tương đương giữa $[\mathcal{C}, \mathcal{E}]$ và phạm trù các hàm tử $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}] \to \mathcal{E}$ bảo toàn đối giới hạn.
:::

::: exercise exr:kan-prove-adjoints {level=3}
Hoàn thành chứng minh của @thm:kan-adjoints. Chứng minh rằng $\beta_Y = S(\varepsilon_Y) \circ \alpha_{G(Y)}$ tự nhiên theo $Y$, rằng $\beta F \circ A \eta = \alpha$, và rằng mỗi $\beta'$ với $\beta' F \circ A \eta = \alpha$ đều bằng $\beta$.
:::

::: exercise exr:kan-realization {level=4 source=kan1958}
Bài báo của Kan đưa ra các mở rộng mà nay mang tên ông. Dùng @thm:kan-yoneda-extension, hãy mô tả hiện thực hóa của một tập đơn hình như một đối giới hạn của các đơn hình chuẩn trên phạm trù các phần tử của nó. Chứng minh rằng hiện thực hóa của tập đơn hình $\mathsf{y}([n])$ là $n$-đơn hình chuẩn, và hiện thực hóa là liên hợp trái của phức kỳ dị.
:::

::: exercise exr:kan-nerve {level=4 source=riehl2016}
Cho $F$ gửi $[n]$ tới xích $\{0 < 1 < \dots < n\}$ xem như một phạm trù. Chứng minh rằng hàm tử $R$ của @thm:kan-yoneda-extension là thần kinh, và nó đầy đủ và trung thành. Hãy mô tả phác thảo $\operatorname{Lan}_{\mathsf{y}} F$ của một tập đơn hình: đó là phạm trù sinh bởi các $1$-đơn hình của nó, với một quan hệ cho mỗi $2$-đơn hình.
:::

::: exercise exr:kan-compute {level=2 compute=true}
Với gói `kan`, cho $\mathcal{C}$ là cặp song song $u, v \colon 0 \to 1$ và $\mathcal{D}$ là phạm trù có thêm đỉnh nón $2$ của @sec:kan-compute. Với các ánh xạ ngẫu nhiên $F(u), F(v) \colon F(0) \to F(1)$, tính $\operatorname{Lan}_K F$ và $\operatorname{Ran}_K F$. Kiểm tra rằng Lan tại $2$ khớp với `finlim.Coequalizer`, và giải thích vì sao Ran tại $2$ có một phần tử.
:::

::: exercise exr:kan-lean {level=2 lean=true}
Trong Mathlib, `L.lan` là mở rộng Kan trái dọc theo `L` dưới dạng một hàm tử, và `(Functor.whiskeringLeft C D H).obj L` là phép thu hẹp $L^\ast$. Phép liên hợp của @thm:kan-adjoint là `Functor.lanAdjunction`. Chứng minh rằng nó tồn tại dưới dạng này.

```lean
import Mathlib.CategoryTheory.Functor.KanExtension.Adjunction
open CategoryTheory

example {C D H : Type*} [Category C] [Category D] [Category H] (L : C ⥤ D)
    [∀ F : C ⥤ H, L.HasLeftKanExtension F] :
    Nonempty (L.lan ⊣ (Functor.whiskeringLeft C D H).obj L) := by
  sorry
```
:::

::: lean exr:kan-lean
:::

## Cùng trao đổi

- Từ “mở rộng” gợi ý rằng $\operatorname{Lan}_K F$ khớp với $F$ dọc theo $K$. Hãy thảo luận khi nào điều đó đúng, và tìm một ví dụ nhỏ trong đó $\eta$ không phải là một đẳng cấu.
- Chọn một khái niệm từ một tập khác, chẳng hạn nhóm tự do trên một tập, và thử viết nó thành một mở rộng Kan.
- Một dự án nhỏ: với gói `kan`, tính các $G$-tập cảm sinh và đối cảm sinh cho các nhóm con của $S_4$, và so sánh các kích thước với @prop:kan-counts.
