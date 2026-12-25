---
title: Bài tập
source: content/F14-monoidal-categories/03-string-diagrams/exercises.md
source_hash: "9d439eec"
translator: agent
reviewed_by: ""
---

::: exercise exr:strd-layers {level=1}
Lấy các hộp $m \colon a \, a \to a$ và $i \colon () \to a$. Vẽ hình của mỗi công thức, và viết nó thành một danh sách các tầng: $m \circ (m \otimes 1)$, $m \circ (i \otimes m)$ và $(m \otimes 1) \circ (1 \otimes i \otimes 1)$. Công thức nào trong số đó có nhiều hơn một danh sách?
:::

::: exercise exr:strd-formula {level=1}
Cho $f \colon a \to b \, b$, $g \colon b \to ()$ và $h \colon b \to a$. Với mỗi danh sách, tìm các từ trên các đường biên, vẽ hình, và viết một công thức.

1. $((), f, ())$, $((), g, b)$, $((), h, ())$.
2. $(a, f, ())$, $((), f, b \, b)$, $(b, g, b \, b)$.
3. $((), h, b)$, $(a, g, ())$, $((), f, ())$.
:::

::: exercise exr:strd-orders {level=1}
1. Hai cột có 2 và 3 hộp, mỗi hộp có một sợi ở trên và một sợi ở dưới. Có bao nhiêu biểu đồ có tầng thuộc về hình này? Liệt kê chúng thành các từ gồm các chữ L và R, ứng với trái và phải.
2. Ba cột có 1, 1 và 2 hộp cùng loại đó. Bây giờ có bao nhiêu biểu đồ?
:::

::: exercise exr:strd-equal {level=1}
Cho $f, g \colon a \to a$ và $e \colon a \to ()$. Trong sáu biểu đồ sau, có nguồn $a \, a$, những biểu đồ nào tương đương?

1. $((), f, a)$, $(a, g, ())$.
2. $(a, g, ())$, $((), f, a)$.
3. $((), g, a)$, $(a, f, ())$.
4. $((), f, a)$, $((), g, a)$.
5. $((), e, a)$, $((), f, ())$.
6. $(a, f, ())$, $((), e, a)$.
:::

::: exercise exr:strd-floating {level=2}
Cho $s \colon () \to ()$ là một hộp của $\Sigma$, và cho $f \colon p \to q$ là một hộp bất kỳ.

1. Chứng minh rằng $(s \cdot q) \circ f \sim f \circ (s \cdot p)$, và cũng như vậy với $s$ ở bên phải.
2. Chứng minh rằng $s \cdot a \not\sim a \cdot s$ với mỗi chữ $a$.
3. Cho $p = ()$ hoặc $q = ()$. Chứng minh rằng khi đó $(s \cdot q) \circ f \sim (q \cdot s) \circ f$.
:::

::: exercise exr:strd-subsets {level=2}
Cho $\Sigma$ có một chữ $a$ và một hộp $i \colon () \to a$. Viết $a^n$ cho từ có $n$ chữ.

1. Một tầng $(a^j, i, a^k)$ được ghi lại bằng số $j$. Viết bước hoán đổi thành một quy tắc cho hai số kề nhau.
2. Chứng minh rằng mỗi biểu đồ tương đương với một biểu đồ có các số tăng $j_1 < j_2 < \dots$.
3. Chứng minh rằng $\mathcal{D}(\Sigma)$ có đúng $\binom{n}{m}$ cấu xạ $a^m \to a^n$.
:::

::: exercise exr:strd-discrete {level=2}
1. Cho $\Sigma$ có một chữ và không có hộp nào. Chứng minh rằng $\mathcal{D}(\Sigma)$ chỉ có các cấu xạ đồng nhất. Nó là vị nhóm nào?
2. Chứng minh rằng với mỗi bộ ký hiệu, mọi đẳng cấu của $\mathcal{D}(\Sigma)$ đều là cấu xạ đồng nhất.
3. Nêu một bộ ký hiệu $\Sigma$ và các quy tắc $R$ sao cho $\mathcal{D}(\Sigma \mid R)$ có một đẳng cấu giữa hai vật khác nhau.
:::

::: exercise exr:strd-mirror {level=2}
Cho $m$ và $i$ thỏa mãn các quy tắc của @ex:strd-monoid.

1. Quy tắc nào trong ba quy tắc là ảnh gương của chính nó? Những quy tắc nào đổi chỗ cho nhau?
2. Một hộp $z \colon a \to a$ thỏa mãn $m \circ (z \otimes 1) = z \circ m$. Chứng minh rằng $z = m \circ (z i \otimes 1)$. Rồi viết ảnh gương của phát biểu này.
3. Lộn ngược phần 2. Bạn được gì cho một đối vị nhóm?
:::

::: exercise exr:strd-functor-image {level=2}
Cho $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{C}'$ là một hàm tử monoidal mạnh và $X$ là một phép gán của $\Sigma$ trong $\mathcal{C}$. Với một từ có dấu ngoặc $v$, cho $\varphi_v \colon v(FX) \to F(v(X))$ là ánh xạ tiêu chuẩn của @sec:mlch-functors, trong đó $FX$ có các vật $F(X_a)$.

1. Định nghĩa $(FX)_f$ cho một hộp $f$, sao cho $FX$ là một phép gán trong $\mathcal{C}'$.
2. Chứng minh rằng $\varphi_w \circ d_{v, w}(FX) = F(d_{v, w}(X)) \circ \varphi_v$ với mỗi biểu đồ $d$.
3. Suy ra: nếu một đẳng thức giữa hai biểu đồ đúng cho $X$, thì nó đúng cho $FX$.
:::

::: exercise exr:strd-composite {level=2}
Trong @ex:strd-nested, viết $\eta'' = (R \eta' L) \circ \eta$ và $\varepsilon'' = \varepsilon' \circ (L' \varepsilon R')$. Vẽ hình của $(\varepsilon'' L' L) \circ (L' L \eta'')$. Chứng minh bằng các bước hoán đổi và các đẳng thức zigzag rằng nó là cấu xạ đồng nhất của $L' L$.
:::

::: exercise exr:strd-random {level=2 compute=true}
Viết một chương trình cho @alg:strd-class. Tính kích thước của lớp cho các biểu đồ ngẫu nhiên có nguồn $a \, a \, a$. Trước tiên, lấy 100 danh sách gồm 8 hộp thuộc các loại $a \to a$, $a \, a \to a$ và $a \to a \, a$. Sau đó, lấy 100 danh sách gồm 6 hộp thuộc các loại $a \to a$, $a \, a \to a$, $() \to a$ và $a \to ()$. So sánh lớp lớn nhất với $8!$ và với $6!$.
:::

::: exercise exr:strd-lean {level=2 lean=true}
Chứng minh quy tắc bốn hộp trong Lean, cho một phạm trù monoidal không ngặt. Đặt con trỏ vào chứng minh và xem các hình của widget.

```lean
import Mathlib.CategoryTheory.Monoidal.Category
import Mathlib.Tactic.Widget.StringDiagram

open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] {A B D A' B' D' : C}
    (f : A ⟶ B) (g : B ⟶ D) (h : A' ⟶ B') (k : B' ⟶ D') :
    (f ▷ A' ≫ B ◁ h) ≫ (g ▷ B' ≫ D ◁ k) = (f ≫ g) ▷ A' ≫ D ◁ (h ≫ k) := by
  sorry
```
:::

::: exercise exr:strd-mates {level=3}
Cho $L, L', L'' \colon \mathcal{C} \to \mathcal{D}$ có các liên hợp phải $R$, $R'$, $R''$, với các đơn vị $\eta, \eta', \eta''$ và các đối đơn vị $\varepsilon, \varepsilon', \varepsilon''$. *Đối tác* (mate) của $\theta \colon L \Rightarrow L'$ là $\hat\theta = (R \varepsilon') \circ (R \theta R') \circ (\eta R') \colon R' \Rightarrow R$.

1. Vẽ $\hat\theta$. Chứng minh rằng đối tác của $1_L$ là $1_R$.
2. Cho $\theta' \colon L' \Rightarrow L''$. Chứng minh rằng đối tác của $\theta' \circ \theta$ là $\hat\theta \circ \hat\theta'$.
3. Chứng minh rằng $\theta \mapsto \hat\theta$ là một song ánh. Suy ra rằng hai liên hợp trái của cùng một hàm tử thì đẳng cấu với nhau.
:::

::: exercise exr:strd-trees {level=3}
Cho $\Sigma$ có chữ $a$ và hộp $m \colon a \, a \to a$, và cho $R$ chỉ có luật kết hợp. Chứng minh rằng $\mathcal{D}(\Sigma \mid R)$ có đúng $\binom{k - 1}{n - 1}$ cấu xạ $a^k \to a^n$ với $k, n \ge 1$.
:::

::: exercise exr:strd-cancel {level=3}
1. Cho $d$ và $e$ là các biểu đồ song song trên $\Sigma$, và cho $a$ là một chữ với $d \cdot a \sim e \cdot a$. Chứng minh rằng $d \sim e$.
2. Tìm một phạm trù monoidal có các cấu xạ $h \neq k$ và một vật $A$ sao cho $h \otimes 1_A = k \otimes 1_A$.
:::

::: exercise exr:strd-normal-form {level=4 source=delpeuchvicary2022}
1. Cho $\Sigma$ là một bộ ký hiệu trong đó không có nguồn nào và không có đích nào là rỗng, và cho $d$ là một biểu đồ. Chỉ dùng bước hoán đổi theo chiều từ cặp thứ nhất của @eq:strd-move tới cặp thứ hai. Chứng minh rằng mỗi dãy các bước như thế kết thúc, và rằng biểu đồ cuối cùng chỉ phụ thuộc vào lớp của $d$.
2. Chứng minh điều tương tự cho một biểu đồ liên thông trên một bộ ký hiệu bất kỳ.
:::

## Cùng trao đổi

- Hãy dạy lại: giải thích cho một người bạn vì sao $s \circ t = t \circ s$ với hai vô hướng, bằng hai đồng xu trên bàn. Rồi giải thích vì sao một đồng xu không thể đi qua một sợi chỉ nằm vắt ngang bàn.
- Một số cuốn sách vẽ các hình từ dưới lên trên. Khi đó những định lý nào và những hình nào của chương này thay đổi?
- Dự án: mở rộng gói Go để nó cũng thay các tầng theo các quy tắc của một vị nhóm. Cho nó tìm một chứng minh rằng hai cây có năm lá là bằng nhau, và vẽ mỗi bước.
