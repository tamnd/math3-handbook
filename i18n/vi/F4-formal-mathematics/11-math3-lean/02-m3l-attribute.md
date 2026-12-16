---
title: Thuộc tính book
source: content/F4-formal-mathematics/11-math3-lean/02-m3l-attribute.md
source_hash: "658cccff"
translator: agent
reviewed_by: ""
---

Một phát biểu của sách và một khai báo của math3-lean gặp nhau tại một chuỗi: nhãn của phát biểu. Mục này làm điều đó chính xác.

## Các liên kết

::: definition def:m3l-tie (Liên kết sách) {lean="none: a relation between a text and a Lean project, not a Lean object"}
Một **liên kết sách** là một cặp gồm một nhãn của sổ tay và một khai báo của math3-lean trong không gian tên `Math3`, sao cho khai báo mang thuộc tính `@[book "label"]`. Một nhãn có dạng `kind:slug`. Loại (kind) là một trong `def`, `thm`, `prop`, `lem`, `cor`, `alg` và `exr`. Phần tên (slug) không rỗng, chỉ gồm chữ thường, chữ số và dấu gạch nối, và không bắt đầu hay kết thúc bằng dấu gạch nối.
:::

Một liên kết nói rằng khai báo là dạng Lean của phát biểu có nhãn đó. Markdown không bao giờ nêu tên khai báo Lean, nên một lần đổi tên trong Lean không thay đổi gì trong văn bản. Một nhãn không thay đổi sau một lần phát hành, nên một liên kết vẫn hợp lệ trong khi phía Lean thay đổi.

Đây là một tệp theo dạng của math3-lean, đã được kiểm tra tại điểm ghim. Nó import hai mô-đun hẹp của Mathlib và mô-đun `Math3.Core`, mô-đun tạo ra thuộc tính.

```lean
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring
import Math3.Core

namespace Math3.F4

/-- **Theorem (odd numbers and squares).** For each natural number $n$,
$2n + 1 + n^2 = (n + 1)^2$. -/
@[book "thm:m3l-odd-square"]
theorem odd_add_sq (n : ℕ) : 2 * n + 1 + n ^ 2 = (n + 1) ^ 2 := by
  ring

end Math3.F4
```

Thuộc tính kiểm tra dạng của nhãn khi Lean đọc tệp. Một nhãn có loại viết hoa, hoặc có ký hiệu `_` trong phần tên, cho một lỗi tại nhãn.

```text
error: `Thm:m3l-odd-square` is not a book label: write `kind:slug`, with a kind of def, thm, prop, lem, cor, alg, exr and a slug of lower case letters, digits and hyphens
```

Một khai báo nằm ngoài không gian tên `Math3` hoàn toàn không thể mang nhãn.

```text
error: only a declaration in the namespace `Math3` can carry `@[book]`
```

Thuộc tính này là một *thuộc tính có tham số*: Lean lưu một chuỗi cho mỗi khai báo mang nó, và ghi các chuỗi này vào tệp đã biên dịch của mô-đun. Vậy các nhãn đi cùng thư viện, và một chương trình import thư viện có thể đọc tất cả chúng. Một chi tiết của Lean định hình cách sắp xếp: một thuộc tính mà một mô-đun đăng ký chỉ hoạt động trong các mô-đun import mô-đun đó. Đó là lý do thuộc tính nằm trong Core và các bài kiểm thử nằm trong thư viện riêng của chúng.

## Tệp book.json

Chương trình `lake exe bookexport` import các thư viện, đi qua mọi khai báo, và ghi một mục cho mỗi khai báo có liên kết vào `book.json`. Đây là mục của một định lý của thư viện kiểm thử, như tệp chuẩn (golden file) của Mục 11.3 chứa nó.

```json
{
 "name": "Math3Test.double_add",
 "label": "thm:double-add",
 "kind": "theorem",
 "library": "Math3Test",
 "module": "Math3Test.Fixture",
 "file": "Math3Test/Fixture.lean",
 "lines": [27, 32],
 "statement": "Math3Test.double_add (m n : Nat) : Math3Test.double (m + n) = Math3Test.double m + Math3Test.double n",
 "axioms": ["propext", "Quot.sound"],
 "complete": true,
 "status": "proved"
}
```

Mục này còn có tập, chuỗi tài liệu, và các trường `sorry`, `proves` và `deprecated`. Chúng được bỏ đi ở đây, và tệp liệt kê các trường theo một thứ tự khác. @fig:m3l-attribute đặt khai báo và mục của nó cạnh nhau.

::: figure fig:m3l-attribute {fig=f4-m3l-attribute width=1.0}
Các dòng 27 tới 32 của `Math3Test/Fixture.lean` và một số trường trong mục của chúng trong `book.json`. Nhãn, tên, tệp, các dòng và các tiên đề lấy từ khai báo. Loại và trạng thái được tính từ chúng.
:::

Trạng thái suy ra từ loại và các tiên đề, theo thứ tự sau. Nếu các tiên đề chứa `sorryAx` thì trạng thái là `sorry`. Nếu không, khi chúng chứa một tiên đề ngoài ba tiên đề chuẩn thì trạng thái là `axiom`. Nếu không nữa thì một định lý là `proved`, một định nghĩa có kiểu kết thúc bằng `Prop` là `stated`, và mọi định nghĩa khác là `defined`.

Một phát biểu có thể đến trước chứng minh của nó. Khi đó nó là một `def` kiểu `Prop` có nhãn, và một định lý sau đó có kiểu này mang cùng nhãn. Với định lý này, trường `proves` nêu tên phát biểu. Các bài kiểm thử có một cặp như vậy, `Math3Test.NoLargest` và `Math3Test.noLargest`.

Tại điểm ghim, `book.json` có 1398 mục: 821 proved, 305 stated và 272 defined, không có `sorry` và không có tiên đề nào khác. 305 mục stated là 47 bài tập và các định nghĩa vị từ, như `Math3.A1.Orthogonal`, có kiểu kết thúc bằng `Prop`.

::: check chk:m3l-attribute
1. Những chuỗi nào trong `exr:2x2-inverse`, `rmk:note` và `def:dot-product-` là nhãn?
2. Trạng thái của một định lý có chứng minh dùng `Classical.choice` và `sorry` là gì?
3. Vì sao một lần đổi tên một khai báo Lean không thay đổi văn bản của sách?
:::
