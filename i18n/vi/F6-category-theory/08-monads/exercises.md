---
title: Bài tập
source: content/F6-category-theory/08-monads/exercises.md
source_hash: "7c7377ac"
translator: agent
reviewed_by: ""
---

::: exercise exr:mnd-maybe-laws {level=1}
Cho $T$ là đơn tử maybe và $X = \{a\}$. Viết ra các tập $T(X)$, $T(T(X))$ và $T(T(T(X)))$, và các ánh xạ $\eta_X$, $\mu_X$, $\eta_{T(X)}$, $T(\eta_X)$, $\mu_{T(X)}$ và $T(\mu_X)$ dưới dạng bảng. Kiểm tra ba luật của @def:mnd-monad. Sau đó kiểm tra tính tự nhiên của $\mu$ tại ánh xạ $\{a, b\} \to \{a\}$.
:::

::: exercise exr:mnd-maybe-algebras {level=1}
Chứng minh rằng mỗi điểm $x_0 \in X$ cho một đại số $(X, a)$ trên đơn tử maybe với $a(\ast) = x_0$, và mỗi đại số đều xuất hiện theo cách này từ đúng một điểm. Chứng minh rằng các cấu xạ đại số là các ánh xạ bảo toàn các điểm đó.
:::

::: exercise exr:mnd-ab-monad {level=1}
Mô tả đơn tử của phép liên hợp giữa hàm tử nhóm abel tự do $S \mapsto \mathbb{Z}^{(S)}$ và hàm tử quên $\mathsf{Ab} \to \mathsf{Set}$ (@ex:adj-free-three). Với $S = \{x, y\}$, tính $\mu_S$ trên phần tử $2 e_u + 3 e_v$ của $\mathbb{Z}^{(\mathbb{Z}^{(S)})}$, trong đó $u = e_x - e_y$ và $v = e_y$.
:::

::: exercise exr:mnd-two-point {level=1}
Tìm mọi đơn tử trên tập sắp thứ tự bộ phận $\{0 < 1\}$, dùng @prop:mnd-closure-operator. Chứng minh rằng có đúng một trong số chúng không phải là đơn tử đồng nhất, và tìm các đại số của nó.
:::

::: exercise exr:mnd-kleisli-partial {level=2}
Cho $\mathsf{Set}_\ast$ là phạm trù các tập có điểm gốc. Dùng @prop:mnd-maybe-partial để xem hàm tử so sánh $L$ của @thm:mnd-initial-terminal với đơn tử maybe như một hàm tử $\mathsf{Par} \to \mathsf{Set}_\ast$. Chứng minh rằng $L$ đầy đủ và trung thành và [[essentially-surjective-functor|toàn ánh cốt yếu]], nên $\mathsf{Par}$ tương đương với $\mathsf{Set}_\ast$. $L$ có phải là một đẳng cấu phạm trù không?
:::

::: exercise exr:mnd-power-set-algebras {level=2}
Hoàn thành chứng minh của @prop:mnd-power-set-algebras. Cho $X$ là một dàn đầy đủ với $a(A) = \sup A$. Chứng minh rằng $(X, a)$ là một đại số trên đơn tử tập lũy thừa. Sau đó chứng minh rằng một ánh xạ giữa hai đại số như vậy là một cấu xạ đại số khi và chỉ khi nó bảo toàn mọi cận trên nhỏ nhất, và một ánh xạ như vậy là đơn điệu.
:::

::: exercise exr:mnd-action-algebras {level=2}
Cho $G$ là một nhóm. Chứng minh rằng các đại số trên đơn tử $G \times -$ là các tập với một tác động của $G$, và các cấu xạ đại số là các ánh xạ $f$ với $f(g x) = g f(x)$. Chứng minh rằng $G \times -$ là đơn tử của một phép liên hợp giữa $\mathsf{Set}$ và phạm trù các $G$-tập. Tìm $4$ đại số của $\mathbb{Z}/2 \times -$ trên $\{0, 1, 2\}$.
:::

::: exercise exr:mnd-ab-monadic {level=2}
Dùng @thm:mnd-beck để chứng minh rằng hàm tử quên $\mathsf{Ab} \to \mathsf{Set}$ là hàm tử đơn tử. Làm theo chứng minh của @prop:mnd-grp-monadic, và kiểm tra rằng phép nhân trên $C$ giao hoán.
:::

::: exercise exr:mnd-comonad-product {level=2}
Cố định một tập $A$. Kiểm tra rằng $T(X) = X \times A$ với $\varepsilon_X(x, a) = x$ và $\delta_X(x, a) = ((x, a), a)$ là một đối đơn tử trên $\mathsf{Set}$. Một đối đại số là một ánh xạ $c \colon X \to T(X)$ với $\varepsilon_X \circ c = 1$ và $T(c) \circ c = \delta_X \circ c$. Chứng minh rằng các đối đại số là các cặp gồm một tập $X$ và một ánh xạ $X \to A$. Tìm một phép liên hợp có đối đơn tử là $T$.
:::

::: exercise exr:mnd-from-adjunction {level=3}
Chứng minh nửa về đối đơn tử của @thm:mnd-from-adjunction, và gọi tên đẳng thức tam giác hoặc hình vuông tự nhiên được dùng ở mỗi bước. Sau đó tính đối đơn tử $F G$ của phép liên hợp vị nhóm tự do: mô tả $F G(M)$, $\varepsilon_M$ và $\delta_M$ với một vị nhóm $M$, và tính $\delta_M$ trên từ $(m_1)(m_2)$.
:::

::: exercise exr:mnd-list-monoids {level=3}
Hoàn thành chứng minh của @thm:mnd-list-monoids. Cho $M$ là một vị nhóm, và cho $a$ gửi một danh sách đến tích các phần tử của nó, với $a([\,]) = e$. Chứng minh rằng $(M, a)$ là một đại số trên đơn tử danh sách, dùng luật kết hợp tổng quát. Chứng minh rằng hai cách dựng, từ đại số sang vị nhóm và ngược lại, là nghịch đảo của nhau. Suy ra rằng hàm tử so sánh của phép liên hợp vị nhóm tự do là một đẳng cấu phạm trù.
:::

::: exercise exr:mnd-initial-terminal {level=3}
Chứng minh phần 2 của @thm:mnd-initial-terminal. Chứng minh rằng $L$ là một hàm tử, rằng $G \circ L = G_T$ và $L \circ F_T = F$, và rằng không có hàm tử nào khác có hai tính chất này. Sau đó chứng minh rằng $L$ đầy đủ và trung thành, nên $\mathcal{C}_T$ tương đương với phạm trù con đầy của $\mathcal{D}$ trên các vật $F(X)$.
:::

::: exercise exr:mnd-beck {level=3}
Chứng minh nửa đảo của @thm:mnd-beck. Trước hết cho $G = U^T$. Cho $f, g \colon (A, \alpha) \to (B, b)$ là các cấu xạ đại số, và cho $e \colon B \to C$ cùng với $s$ và $t$ là một bộ đối cân bằng chẻ của $f$ và $g$ trong $\mathcal{C}$. Chứng minh rằng $c = e \circ b \circ T(s)$ làm $(C, c)$ thành một đại số, rằng khi đó $e$ là một cấu xạ đại số, và rằng nó là một bộ đối cân bằng trong $\mathcal{C}^T$. Chứng minh rằng $U^T$ tạo bộ đối cân bằng này. Sau đó chuyển sang một hàm tử đơn tử $G$ bất kỳ qua tương đương $K$.
:::

::: exercise exr:mnd-chaus {level=3}
Cho $X$ là một tập. Trang bị cho $\beta X$ tôpô có cơ sở là các tập $\widehat{A}$ với $A \subseteq X$. Chứng minh rằng $\beta X$ là Hausdorff compact. Chứng minh rằng mỗi ánh xạ $f$ từ $X$ vào một không gian Hausdorff compact $K$ mở rộng thành đúng một ánh xạ liên tục $\beta X \to K$, cụ thể là $\mathcal{U} \mapsto \lim f(\mathcal{U})$. Suy ra rằng $X \mapsto \beta X$ là liên hợp trái của hàm tử quên $\mathsf{CHaus} \to \mathsf{Set}$, và đơn tử của nó là đơn tử siêu lọc. Mô tả đơn tử này trên một tập hữu hạn.
:::

::: exercise exr:mnd-manes {level=4 source=manes1969}
Chứng minh nửa đảo của @thm:mnd-manes. Cho $(X, a)$ là một đại số trên đơn tử siêu lọc. Gọi $A \subseteq X$ là đóng khi $a(\mathcal{U}) \in A$ với mỗi siêu lọc $\mathcal{U}$ chứa $A$. Chứng minh rằng các tập đóng tạo thành một tôpô, rằng $\mathcal{U}$ hội tụ tới $x$ khi và chỉ khi $a(\mathcal{U}) = x$, và rằng tôpô này là Hausdorff compact. Chứng minh rằng đây là tôpô Hausdorff compact duy nhất với $a = \lim$, và rằng các cấu xạ đại số là liên tục.
:::

::: exercise exr:mnd-moggi {level=4 source=moggi1991}
Cho $T$ là một đơn tử trên $\mathsf{Set}$. Định nghĩa $t_{X, Y} \colon X \times T(Y) \to T(X \times Y)$ bởi $t(x, w) = T(y \mapsto (x, y))(w)$. Chứng minh rằng $t$ tự nhiên theo $X$ và $Y$, rằng $t(x, \eta_Y(y)) = \eta_{X \times Y}(x, y)$, và rằng $t$ giao hoán với $\mu$. Chứng minh rằng $t$ là họ duy nhất tự nhiên theo $X$ và trùng với công thức này khi $X = \{\ast\}$. Sau đó dùng $t$ để gán một ý nghĩa cho chương trình `do let y ← m x; f x y` với $m \colon X \to T(Y)$ và $f \colon X \times Y \to T(Z)$.
:::

::: exercise exr:mnd-compute {level=2 compute=true}
Dùng hàm `Algebras` của gói `monad` với đơn tử tập lũy thừa để đếm các đại số trên một tập có $3$ phần tử. Giải thích câu trả lời bằng @prop:mnd-power-set-algebras: liệt kê các dàn đầy đủ trên $\{0, 1, 2\}$. Sau đó đếm các đại số của đơn tử maybe và của $\mathbb{Z}/3 \times -$ trên $3$ điểm, và giải thích cả hai câu trả lời.
:::

::: exercise exr:mnd-lean {level=2 lean=true}
Trong Mathlib, `Adjunction.toMonad` là đơn tử của @thm:mnd-from-adjunction. Đơn vị của nó là `η` và phép nhân của nó là `μ`. Chứng minh bằng `rfl` rằng các định nghĩa khớp với văn bản:

```lean
import Mathlib.CategoryTheory.Monad.Adjunction
open CategoryTheory

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (X : C) : adj.toMonad.obj X = G.obj (F.obj X) :=
  sorry

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (X : C) :
    adj.toMonad.μ.app X = G.map (adj.counit.app (F.obj X)) :=
  sorry
```
:::

::: lean exr:mnd-lean
:::

## Cùng trao đổi

- Một đơn tử trông giống một vị nhóm, với $\mu$ là phép nhân và $\eta$ là đơn vị. Hãy giải thích cho một người bạn theo nghĩa nào một đơn tử là một vị nhóm, và trong phạm trù nào.
- Phạm trù Kleisli chỉ giữ lại các đại số tự do, còn phạm trù Eilenberg-Moore giữ lại tất cả. Với vị nhóm, những vật nào nằm trong phạm trù thứ nhất và những vật nào nằm trong phạm trù thứ hai?
- Nhóm có tính đơn tử trên $\mathsf{Set}$ còn không gian tôpô thì không, nhưng không gian Hausdorff compact thì có. Hãy thảo luận điều này nói gì về sự khác nhau giữa một cấu trúc đại số và một tôpô.
- Một lập trình viên Go viết `if err != nil { return err }` sau mỗi bước. Hãy giải thích đơn tử maybe, hoặc một đơn tử của lỗi, ẩn các dòng này đi như thế nào.
- Một dự án nhỏ: với gói `monad`, viết đơn tử $M \times -$ cho vị nhóm $\{0, 1\}$ với phép nhân, kiểm tra các luật của nó bằng `CheckLaws`, và đếm các đại số của nó trên $2$ và $3$ điểm.
