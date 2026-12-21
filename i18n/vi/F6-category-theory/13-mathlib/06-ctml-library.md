---
title: Đọc thư viện
source: content/F6-category-theory/13-mathlib/06-ctml-library.md
source_hash: "6da9cf52"
translator: agent
reviewed_by: ""
---

Mục này vẽ bản đồ của thư mục `Mathlib/CategoryTheory`, cho biết tên các khái niệm của Chương 8 đến 12 trong đó, và chỉ cách tìm một tên. Mục này kết thúc với những chỗ mà các lựa chọn của Mathlib khác với các lựa chọn của cuốn sách.

## Các thư mục

Ở phiên bản Mathlib mà cuốn sách dùng, thư mục `Mathlib/CategoryTheory` chứa $1140$ tệp Lean. $57$ tệp trong số đó nằm ở cấp trên cùng, trong đó có `Iso.lean`, `NatTrans.lean`, `Equivalence.lean` và `Yoneda.lean`, và các tệp còn lại nằm trong $60$ thư mục. @fig:ctml-folders cho thấy các thư mục lớn nhất. Một đoạn script ngắn đếm số tệp của mỗi thư mục.

```python
import os
from collections import Counter

root = "Mathlib/CategoryTheory"
count = Counter()
for folder, _, files in os.walk(root):
    top = os.path.relpath(folder, root).split(os.sep)[0]
    count[top] += sum(f.endswith(".lean") for f in files)
for name, n in count.most_common(15):
    print(n, name)
```

Mục `"."` gom $57$ tệp ở cấp trên cùng, và mỗi mục khác là một thư mục cùng với các tệp trong các thư mục con của nó. Script in ra cấp trên cùng và $14$ thư mục lớn nhất.

::: figure fig:ctml-folders {fig=f6-ctml-folders width=0.95}
$14$ thư mục lớn nhất của Mathlib/CategoryTheory ở phiên bản Mathlib mà cuốn sách dùng, theo số tệp Lean, tính cả các thư mục con. Limits có $214$ tệp, Sites có $119$ và Monoidal có $100$. Các thanh có màu đánh dấu các thư mục chứa các định nghĩa của Chương 1, 2, 5, 6, 7, 9, 10, 11 và 12. Cả $14$ thư mục này chứa tổng cộng $827$ trong số $1140$ tệp.
:::

Tên các khái niệm của Chương 8 đến 12 nằm trong các thư mục này.

- *Đơn tử* (Chương 8) nằm trong `Monad`: cấu trúc `Monad` với đơn vị `Monad.η` và phép nhân `Monad.μ`, các đại số `Monad.Algebra`, phạm trù `Kleisli`, và đơn tử `Adjunction.toMonad` của một phép liên hợp.
- *Phạm trù abel* (Chương 9) nằm trong `Preadditive` và `Abelian`: các lớp `Preadditive` và `Abelian`, với `Limits.kernel` và `Limits.cokernel` trong `Limits`.
- *Phạm trù monoidal và phạm trù đóng* (Chương 10) nằm trong `Monoidal`: lớp `MonoidalCategory`, lớp `BraidedCategory`, và trong thư mục con `Monoidal/Closed`, có $14$ tệp, lớp `MonoidalClosed` và hom trong `ihom`. Không có thư mục `Closed` ở cấp trên cùng. Một phạm trù đóng Descartes là một `CartesianMonoidalCategory` có `MonoidalClosed`.
- *Mở rộng Kan* (Chương 11) nằm trong `Functor/KanExtension`, có $13$ tệp: `Functor.LeftExtension`, `Functor.IsLeftKanExtension` và phép liên hợp `Functor.lanAdjunction`.
- *Bó* (Chương 12) nằm trong `Sites`, cho các bó trên một phạm trù có một `GrothendieckTopology`, và trong `Mathlib/Topology/Sheaves`, có $30$ tệp, cho các bó trên một không gian: `TopCat.Sheaf` và `TopCat.Presheaf.stalk`.

## Tìm một tên

Lệnh `#check` in ra kiểu của một tên, cùng với các đối số ngầm định của nó. Với `@` đặt trước tên, nó in phát biểu dưới dạng một công thức ∀ duy nhất, với các tên vũ trụ mới `u_1` và `u_2`.

```lean
#check @Category.assoc
```

Lean trả lời bằng phát biểu của tiên đề: với các vật `W X Y Z` và các cấu xạ `f`, `g` và `h`, ta có đẳng thức `(f ≫ g) ≫ h = f ≫ g ≫ h`. Tactic `exact?` tìm trong thư viện một hạng thức đóng được mục tiêu và in nó ra. Xét mục tiêu `m ≤ n` với một cấu xạ `f : m ⟶ n` của tiền thứ tự ℕ trong ngữ cảnh. Khi đó nó tìm được một chứng minh như `leOfHom f` của @prop:ctml-preorder-thin, và nó có thể in ra tên khác `f.le`.

Các tên tuân theo quy tắc, nên thường có thể đoán được. Một định lý được đặt tên theo phát biểu của nó, bằng chữ thường với dấu gạch dưới: `Functor.map_comp` nói rằng `map` bảo toàn `comp`, và `limit.hom_ext` là tính ngoại diên của các cấu xạ vào `limit F`. Một cấu trúc hay một lớp có tên viết hoa, như `IsLimit` hay `HasLimit`. Một tên kết thúc bằng `_assoc` đến từ `@[reassoc]`. Một tên chứa `Iso` nói về một đẳng cấu `X ≅ Y`, cấu trúc của Mathlib cho @def:cat-isomorphism.

## Những chỗ Mathlib khác cuốn sách

1. *Tập hom nằm trong một vũ trụ.* Cuốn sách đòi hỏi các phạm trù nhỏ địa phương, trong đó mỗi $\operatorname{Hom}(X, Y)$ là một tập. Mathlib đòi hỏi mỗi `X ⟶ Y` nằm trong một vũ trụ `Type v`, cố định cùng với phạm trù. Tập của cuốn sách trở thành một kiểu của `Type v`, và lớp `LocallySmall.{w}` so sánh một phạm trù với một vũ trụ khác.
2. *Cấu xạ giữa các kiểu được bọc lại.* Các cấu xạ của `Type u` là các hạng thức của một cấu trúc `TypeCat.Hom` bọc quanh các hàm, được tạo bởi `↾f`, chứ không phải chính các hàm đó (@sec:ctml-categories).
3. *Vật được đóng gói.* $\mathsf{Grp}$ của cuốn sách có các nhóm làm vật. Trong Mathlib, các vật của nó là các cấu trúc có kiểu `GrpCat`, các cấu xạ của nó bọc các đồng cấu, và việc chuyển sang thư viện không đóng gói đi qua `GrpCat.of`, `f.hom` và `GrpCat.ofHom` (@sec:ctml-bundled).
4. *Hợp thành đi theo thứ tự của các mũi tên.* $g \circ f$ của cuốn sách là `f ≫ g`, và $G \circ F$ của cuốn sách cho các hàm tử là `F ⋙ G`.
5. *Sự tồn tại tách khỏi dữ liệu.* Cuốn sách nói “một giới hạn” rồi nói về “giới hạn đó”, duy nhất sai khác một đẳng cấu duy nhất. Mathlib tách mệnh đề `HasLimit F` khỏi dữ liệu `IsLimit`, và `limit F` là một lựa chọn (@sec:ctml-limits).

Không điểm nào trong số này thay đổi một định lý của cuốn sách. Chúng thay đổi cách viết một phát biểu, và chúng buộc các chứng minh trong Lean phải xử lý các vũ trụ, các lớp bọc và các lựa chọn mà cuốn sách để ngầm.

::: check chk:ctml-library
1. Ở phiên bản Mathlib mà cuốn sách dùng, các định nghĩa của Chương 8 nằm trong thư mục nào, và thư mục đó có bao nhiêu tệp, tính cả các thư mục con?
2. `#check @Functor.map_comp` in ra gì, nói bằng lời?
3. $\operatorname{Hom}(X, Y)$ của cuốn sách cho các nhóm $X$ và $Y$ xuất hiện trong Mathlib như thế nào?
:::
