---
title: Bài tập
source: content/F6-category-theory/01-categories/exercises.md
source_hash: "cb038bf6"
translator: agent
reviewed_by: ""
---

::: exercise exr:cat-divisors-of-6 {level=1}
Cho $P = \{1, 2, 3, 6\}$, sắp thứ tự theo quan hệ chia hết. Hãy liệt kê các cấu xạ của phạm trù của $P$, và viết bảng hợp thành của nó cho các cặp không phải là cấu xạ đồng nhất. Hình vuông nào trong hình vẽ của phạm trù này giao hoán, và vì sao nó buộc phải giao hoán?
:::

::: exercise exr:cat-n-plus-isos {level=1}
Tìm các đẳng cấu của $\mathsf{B}(\mathbb{N}, +)$, của $\mathsf{B}(\mathbb{Z}, +)$ và của $\mathsf{B}(\mathbb{Z}, \cdot)$. Trong ba phạm trù đó, phạm trù nào là grupoit?
:::

::: exercise exr:cat-two-objects {level=1}
Mô tả mọi phạm trù có hai vật $a$ và $b$ và không có cấu xạ nào từ $a$ đến $b$ hay từ $b$ đến $a$. Những phạm trù nào trong số đó là grupoit? Những phạm trù nào có đúng hai cấu xạ?
:::

::: exercise exr:cat-opposite-poset {level=1}
Cho $(P, \le)$ là một tập sắp thứ tự bộ phận. Chứng minh rằng phạm trù đối của phạm trù của $P$ là phạm trù của thứ tự ngược $\ge$ trên $P$. Phạm trù đối của $\mathsf{2}$ là gì?
:::

::: exercise exr:cat-one-sided-identity {level=1}
Cho $X$ là một vật của một phạm trù, và cho $e \colon X \to X$ thỏa mãn $e \circ f = f$ với mọi cấu xạ $f$ có đích $X$. Chứng minh rằng $e = 1_X$. Bạn chỉ cần một trong hai luật đơn vị cho $e$.
:::

::: exercise exr:cat-left-right-inverse {level=1}
Cho $f \colon X \to Y$, và cho $g, h \colon Y \to X$ thỏa mãn $g \circ f = 1_X$ và $f \circ h = 1_Y$. Chứng minh rằng $g = h$, và suy ra $f$ là một đẳng cấu.
:::

::: exercise exr:cat-mono-ring {level=2}
Chứng minh rằng một đồng cấu vành là một đơn cấu của $\mathsf{Ring}$ khi và chỉ khi nó là đơn ánh. Hãy viết rõ vai trò của vành $\mathbb{Z}[t]$, và cho biết chứng minh dùng tính chất nào của $\mathbb{Z}[t]$.
:::

::: exercise exr:cat-epi-set {level=2}
Chứng minh rằng một hàm là một toàn cấu của $\mathsf{Set}$ khi và chỉ khi nó là toàn ánh. Sau đó chứng minh rằng điều này cũng đúng trong $\mathsf{FinSet}$, và giải thích vì sao chứng minh vẫn dùng được ở đó.
:::

::: exercise exr:cat-gaussian {level=2}
Chứng minh rằng một đồng cấu vành toàn ánh là một toàn cấu của $\mathsf{Ring}$. Sau đó chứng minh rằng phép nhúng $\mathbb{Z} \to \mathbb{Z}[i]$ không phải là một toàn cấu của $\mathsf{Ring}$, và so sánh với @thm:cat-epi-ring.
:::

::: exercise exr:cat-split-ab {level=2}
1. Chứng minh rằng mọi toàn cấu của $\mathsf{Vect}_K$ đều là toàn cấu chẻ.
2. Chứng minh rằng phép nhúng $\mathbb{Z} \to \mathbb{Q}$ là một đơn cấu của $\mathsf{Ab}$ nhưng không phải là đơn cấu chẻ.
3. Tìm một toàn cấu của $\mathsf{Ab}$ không phải là toàn cấu chẻ.
:::

::: exercise exr:cat-fields-initial {level=2}
Một vật $I$ của một phạm trù là *vật đầu* khi có đúng một cấu xạ từ $I$ đến mỗi vật. Chứng minh rằng $\mathbb{Z}$ là vật đầu trong $\mathsf{Ring}$. Sau đó chứng minh rằng phạm trù các trường và các đồng cấu vành không có vật đầu. (Gợi ý: một đồng cấu trường bảo toàn đặc số.) Tìm một vật đầu của phạm trù các trường có đặc số $p$.
:::

::: exercise exr:cat-monoids-three {level=2 compute=true}
Tìm bằng tay mọi vị nhóm có ba phần tử, sai khác đẳng cấu, tức là các phạm trù có một vật và ba cấu xạ. Hãy dùng các phần tử $1$, $a$ và $b$, và chia trường hợp theo nhóm con các phần tử khả nghịch. So sánh danh sách của bạn với $7$ vị nhóm mà `fincat.Monoids(3)` tìm được. Sau đó chạy `fincat.Monoids(4)` và đếm số vị nhóm cấp $4$.
:::

::: exercise exr:cat-lean-iso-mono {level=2 lean=true}
Trong Mathlib, hợp thành của `g : Z ⟶ X` và `f : X ⟶ Y` được viết là `g ≫ f`, trước là `g` rồi đến `f`. Hãy chứng minh rằng ta có thể giản ước một đẳng cấu:

```lean
import Mathlib.CategoryTheory.Iso
open CategoryTheory

example {C : Type*} [Category C] {X Y Z : C} (f : X ⟶ Y) [IsIso f] (g h : Z ⟶ X)
    (w : g ≫ f = h ≫ f) : g = h := by
  sorry
```

Viết theo ký hiệu $g \circ f$ của cuốn sách, phát biểu này cho luật giản ước nào trong hai luật giản ước của @def:cat-mono-epi?
:::

::: lean exr:cat-lean-iso-mono
:::

::: exercise exr:cat-mono-divisible {level=3}
1. Viết đầy đủ chứng minh của @thm:cat-mono-concrete cho $\mathsf{Grp}$ và cho $\mathsf{Top}$.
2. Một nhóm abel $D$ là *chia được* khi với mỗi $d \in D$ và mỗi số nguyên $n \ge 1$ có $x \in D$ sao cho $nx = d$. Chứng minh rằng $\mathbb{Q}$ và $\mathbb{Q}/\mathbb{Z}$ chia được, và ảnh của một nhóm chia được qua một đồng cấu cũng chia được.
3. Trong phạm trù con đầy của $\mathsf{Ab}$ gồm các nhóm chia được, chứng minh rằng ánh xạ thương $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ là một đơn cấu. Vậy một đơn cấu không nhất thiết là đơn ánh, và phần 1 không còn đúng trong phạm trù này.
:::

::: exercise exr:cat-epi-dense {level=3}
Chứng minh chiều đảo của @prop:cat-epi-hausdorff: một toàn cấu $e \colon X \to Y$ của $\mathsf{Haus}$ có ảnh trù mật. (Gợi ý: gọi $C$ là bao đóng của $e(X)$. Dán hai bản sao của $Y$ dọc theo $C$, chứng minh rằng không gian $Z$ thu được là Hausdorff, và so sánh hai phép nhúng $Y \to Z$.)
:::

::: exercise exr:cat-localization {level=3}
Cho $R$ là một miền nguyên và $S$ là một tập nhân với $0 \notin S$ (A4, @def:idom-ring-of-fractions). Chứng minh rằng ánh xạ $R \to S^{-1}R$, $a \mapsto a/1$, vừa là một đơn cấu vừa là một toàn cấu của $\mathsf{CRing}$. Khi nào nó là một đẳng cấu?
:::

::: exercise exr:cat-slice-iso {level=3}
Cho $X$ là một tập.

1. Chứng minh rằng một cấu xạ $f$ của $\mathsf{Set}/X$ từ $p \colon A \to X$ đến $q \colon B \to X$ là một đẳng cấu của $\mathsf{Set}/X$ khi và chỉ khi $f$ là một song ánh.
2. Suy ra $p$ và $q$ là hai vật đẳng cấu của $\mathsf{Set}/X$ khi và chỉ khi các thớ $p^{-1}(x)$ và $q^{-1}(x)$ có cùng lực lượng với mỗi $x \in X$.
3. Xét phạm trù con đầy của $\mathsf{Set}/\{0, 1\}$ có các vật là các ánh xạ từ các tập có nhiều nhất $3$ phần tử. Phạm trù này có bao nhiêu lớp vật đẳng cấu?
:::

::: exercise exr:cat-linderholm {level=4 source=linderholm1970}
Bài tập này đi qua từng bước của @thm:cat-epi-grp.

1. Cho $H = S_3$ và $K = A_3$. Liệt kê tập $X$ của chứng minh, và viết $g_1(h)$ và $g_2(h)$ thành các hoán vị của $X$ với $h = (1\,2)$. Kiểm tra rằng $g_1$ và $g_2$ trùng nhau trên $A_3$.
2. Chứng minh rằng trong $\mathsf{Ab}$ một toàn cấu là toàn ánh bằng một chứng minh ngắn hơn: so sánh ánh xạ thương $H \to H/K$ với ánh xạ không. Vì sao chứng minh này không dùng được trong $\mathsf{Grp}$?
3. Chứng minh rằng chứng minh của @thm:cat-epi-grp cũng dùng được trong phạm trù con đầy của các nhóm hữu hạn.
:::

::: exercise exr:cat-freyd-outline {level=4 source=freyd1970}
Cho $\mathsf{hTop}_*$ là phạm trù có các vật là các không gian có điểm gốc và các cấu xạ là các lớp đồng luân của các ánh xạ giữ điểm gốc (G1, @def:fsp-homotopy). Ta gọi một phạm trù là *cụ thể* khi có một cách gửi mỗi vật đến một tập và mỗi cấu xạ đến một hàm. Phép gán này phải tôn trọng phép hợp thành và các cấu xạ đồng nhất, và phải gửi các cấu xạ khác nhau có cùng hai đầu đến các hàm khác nhau. Chương 2 làm cho điều này chính xác. Freyd đã chứng minh rằng $\mathsf{hTop}_*$ không cụ thể [@freyd1970].

1. Giải thích vì sao $\mathsf{Set}$, $\mathsf{Grp}$ và mọi phạm trù của @ex:cat-concrete đều cụ thể.
2. Chứng minh rằng mọi phạm trù nhỏ đều cụ thể, bằng cách gửi $X$ đến tập mọi cấu xạ có đích $X$.
3. Đọc lướt bài báo của Freyd. Phát biểu tính chất của các cấu xạ mà một phạm trù cụ thể có còn $\mathsf{hTop}_*$ thì không có.
:::

## Cùng trao đổi

- Trong $\mathsf{B}(\mathbb{Z}/3)$, các phần tử của nhóm trở thành các mũi tên, còn vật không mang thông tin gì. Hãy thảo luận với một người bạn xem $\mathsf{B}(\mathbb{Z}/3)$ và nhóm $\mathbb{Z}/3$ có phải là cùng một thứ hay không, và điều gì được tính là một câu trả lời.
- Phép nhúng $\mathbb{Z} \to \mathbb{Q}$ là một toàn cấu vành. Gọi nó là “toàn cấu” có phải là đặt tên tồi không, hay ví dụ này nói lên một điều đúng về vành? Hãy dùng công thức $f(m/n) = f(m) f(n)^{-1}$ khi thảo luận.
- Với tính đối ngẫu, công sức chứng minh một định lý cho ta hai định lý. Hãy tìm một định lý trong A3 hoặc G1 có phát biểu đối ngẫu cũng đúng, và một định lý có phát biểu đối ngẫu sai, rồi giải thích sự khác nhau.
- Hãy dạy phạm trù các ước của $12$ cho một người biết quan hệ chia hết nhưng chưa biết phạm trù. Để họ vẽ biểu đồ Hasse, rồi yêu cầu họ đếm mọi mũi tên, kể cả các cấu xạ đồng nhất và các cấu xạ hợp thành, trước khi bạn cho họ xem @fig:cat-divisors.
- Một dự án nhỏ: với gói `fincat`, hãy dựng phạm trù các ước của $n$ với mỗi $n \le 200$, và so sánh số cấu xạ của nó với $\sum_{e \mid n} d(e)$, trong đó $d(e)$ là số ước của $e$. Sau đó tìm một công thức cho số này theo các số mũ trong phân tích ra thừa số nguyên tố của $n$.
