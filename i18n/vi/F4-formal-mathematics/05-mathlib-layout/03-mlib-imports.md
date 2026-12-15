---
title: Import và đồ thị import
source: content/F4-formal-mathematics/05-mathlib-layout/03-mlib-imports.md
source_hash: "03c7c7c9"
translator: agent
reviewed_by: ""
---

Một tệp Lean chỉ dùng được một khai báo nếu tệp khai báo nó được import, trực tiếp hoặc qua các tệp khác. Dòng `import Mathlib` của các chương trước import tệp `Mathlib.lean`, tệp này import từng tệp trong 8712 tệp của thư viện. Mục này xem xét các import của một tệp, đồ thị mà các import của mọi tệp tạo thành, và cái giá của một import.

## Phần đầu của một tệp

Định lý hạng và số khuyết của A1 cho ánh xạ tuyến tính là `LinearMap.finrank_range_add_finrank_ker`, ở dòng 173 của tệp `Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean`. Tệp bắt đầu bằng những dòng sau.

```text
/-
Copyright (c) 2019 Chris Hughes. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Chris Hughes
-/
module

public import Mathlib.LinearAlgebra.Dimension.DivisionRing
public import Mathlib.LinearAlgebra.Dimension.FreeAndStrongRankCondition
public import Mathlib.LinearAlgebra.FiniteDimensional.Basic
public import Mathlib.Tactic.IntervalCases

/-!
# Finite-dimensional vector spaces

This file contains some further development of finite-dimensional vector spaces, their dimensions,
and linear maps on such spaces.

Definitions are in `Mathlib/LinearAlgebra/FiniteDimensional/Defs.lean`
and results that require fewer imports are in `Mathlib/LinearAlgebra/FiniteDimensional/Basic.lean`.
-/

@[expose] public section

assert_not_exists Monoid.exponent Module.IsTorsion
```

Mỗi tệp của Mathlib có dạng này. Một chú thích cho biết bản quyền, giấy phép và các tác giả. Từ `module` nói rằng tệp dùng hệ thống mô-đun của Lean: các khai báo của nó là riêng tư trừ khi được đánh dấu công khai, và `public section` đánh dấu mọi khai báo theo sau. Thuộc tính `@[expose]` còn cho phép các tệp khác mở các định nghĩa ra. Một `public import` truyền các khai báo được import tới mỗi tệp import tệp này, còn một `import` thường giữ chúng cho riêng tệp này. Chú thích bắt đầu bằng `/-!` ghi tài liệu cho mô-đun, và các trang tài liệu trên web được tạo từ những chú thích như thế.

Dòng cuối cùng là một phép kiểm tra. Lệnh `assert_not_exists` thất bại nếu các khai báo mà nó nêu tên có trong phạm vi. Ở đây nó nói rằng tệp không được phụ thuộc vào số mũ của một vị nhóm hay vào các mô-đun xoắn. Một thay đổi ở nơi khác mà thêm một import như thế sẽ làm dòng này thất bại, và tác giả của thay đổi thấy rằng tệp đã trở nên tốn kém hơn khi import.

## Đồ thị import

::: definition def:mlib-import-graph (Đồ thị import) {lean="none: a graph made from the headers of the files, not a declaration"}
**Đồ thị import** của một thư viện là đồ thị có hướng với một đỉnh cho mỗi tệp và một cạnh $a \to b$ khi tệp $a$ import tệp $b$. Lean từ chối một import khép kín một chu trình, nên đồ thị không có chu trình. *Độ sâu* của một tệp là $0$ nếu nó không import tệp nào của thư viện, và ngược lại là lớn hơn một so với độ sâu lớn nhất của các tệp mà nó import.
:::

Các import từ bên ngoài thư viện, chẳng hạn các tệp của chính Lean, không phải là đỉnh. Một tệp dùng được các khai báo của những tệp mà nó tới được bằng một đường đi trong đồ thị. Vì đồ thị không có chu trình, độ sâu được định nghĩa tốt, và nó có một ý nghĩa trực tiếp.

::: proposition prop:mlib-depth (Độ sâu là đường đi dài nhất) {lean="none: a fact about finite graphs, used here for files"}
Trong một đồ thị có hướng hữu hạn không có chu trình, độ sâu của một đỉnh $a$ là độ dài lớn nhất của một đường đi bắt đầu tại $a$. Với mỗi cạnh $a \to b$, độ sâu của $a$ lớn hơn độ sâu của $b$.
:::

::: proof
Một đường đi trong một đồ thị không có chu trình không bao giờ đi qua một đỉnh hai lần, nên một đường đi từ $a$ có ít cạnh hơn số đỉnh của đồ thị, và tồn tại một đường đi dài nhất từ $a$. Gọi $\ell(a)$ là độ dài của nó. Ta quy nạp theo $\ell(a)$. Nếu $\ell(a) = 0$, thì $a$ không có cạnh đi ra, và độ sâu của nó là $0$. Ngược lại, mỗi cạnh $a \to b$ nối tiếp bởi một đường đi dài nhất từ $b$ là một đường đi từ $a$, nên $\ell(b) + 1 \le \ell(a)$. Một đường đi dài nhất từ $a$ bắt đầu bằng một cạnh $a \to b$ nào đó rồi đi tiếp bằng một đường đi từ $b$, nên $\ell(a) \le \ell(b) + 1$ với $b$ này. Do đó $\ell(a)$ là giá trị lớn nhất của $\ell(b) + 1$ trên các cạnh $a \to b$, và mỗi $b$ như thế có $\ell(b) < \ell(a)$. Theo giả thiết quy nạp, $\ell(b)$ là độ sâu của $b$, nên $\ell(a)$ là độ sâu của $a$ theo định nghĩa. Khẳng định thứ hai là bất đẳng thức $\ell(b) + 1 \le \ell(a)$.
:::

Độ sâu quan trọng cho việc dựng. Một tệp chỉ có thể được biên dịch sau mọi tệp mà nó import, nên với đủ số lõi, các tệp có độ sâu $d$ biên dịch cùng lúc, sau các tệp có độ sâu nhỏ hơn. Độ sâu lớn nhất là độ dài của chuỗi tệp dài nhất phải biên dịch lần lượt nối tiếp nhau.

## Đếm đồ thị

Chương trình `examples/F4/mathlibstats` đọc một bản checkout của Mathlib và tính đồ thị import. Hàm `Imports` của nó đọc phần đầu của mỗi tệp: nó bỏ qua các chú thích và các từ `module`, `public` và `meta`, và dừng ở dòng đầu tiên không phải là một import. Sau đó mỗi tệp được thăm một lần: độ sâu của nó được tính từ độ sâu của các import của nó, rồi được lưu lại. Một tệp được gặp lại trong khi nó vẫn đang được thăm thì nằm trên một chu trình.

::: algorithm alg:mlib-count (Độ sâu trong đồ thị import)
1. cho các tệp của một thư viện, mỗi tệp cùng các import của nó
2. với mỗi tệp $a$ mà độ sâu chưa biết, thăm $a$
3. để thăm $a$: đánh dấu $a$ là đang bận, và đặt $d \leftarrow 0$
4. | với mỗi import $b$ của $a$ là một tệp của thư viện
5. | | nếu độ sâu của $b$ chưa biết và $b$ đang bận, dừng: các import có một chu trình
6. | | nếu độ sâu của $b$ chưa biết, thăm $b$
7. | | đặt $d \leftarrow \max(d, \operatorname{depth}(b) + 1)$
8. | gán $\operatorname{depth}(a) \leftarrow d$
:::

Mỗi tệp được thăm một lần và mỗi import được xét một lần, nên thời gian tỉ lệ với số tệp cộng số import. Trong Go:

```go file=examples/F4/mathlibstats/mathlibstats.go region=depth
// Depths gives each file its depth in the import graph: 0 for a file that
// imports no file of the library, and otherwise one more than the largest
// depth of the files that it imports. Imports from outside the library,
// such as Lean itself, do not count.
func Depths(files map[string]*File) (map[string]int, error) {
    depth := map[string]int{}
    busy := map[string]bool{}
    var visit func(m string) (int, error)
    visit = func(m string) (int, error) {
        if d, ok := depth[m]; ok {
            return d, nil
        }
        if busy[m] {
            return 0, fmt.Errorf("import cycle through %s", m)
        }
        busy[m] = true
        d := 0
        for _, im := range files[m].Imports {
            if _, ok := files[im]; !ok {
                continue
            }
            e, err := visit(im)
            if err != nil {
                return 0, err
            }
            d = max(d, e+1)
        }
        depth[m] = d
        return d, nil
    }
    for m := range files {
        if _, err := visit(m); err != nil {
            return nil, err
        }
    }
    return depth, nil
}
```

Các bài kiểm thử của chương trình kiểm tra nó trên một thư viện nhỏ `tiny` gồm bốn tệp với các import hình thoi: `Logic.Basic` ở dưới cùng, `Order.Basic` và `Algebra.Group` ở trên nó, và `Algebra.Order` trên cùng, import cả hai. Các độ sâu là 0, 1, 1 và 2. Tệp trên cùng có độ sâu 2, không phải 3, vì hai đường đi dùng chung tệp dưới cùng.

Bài kiểm thử `TestMathlib` chạy cùng mã đó trên bản checkout tại phiên bản cố định. Nó tìm được các số đếm sau, trong đó một import chỉ được tính nếu cả hai tệp đều thuộc thư viện:

```text
files 8712, lines 2368060, imports 23893
mean depth 77.7, deepest Mathlib.NumberTheory.ModularForms.DimensionFormulas.LevelOne at 178
depth of Mathlib.LinearAlgebra.FiniteDimensional.Lemmas 85, files it needs 1394
```

Trung bình một tệp có ít hơn ba import từ thư viện, nhưng các chuỗi thì dài. @fig:mlib-import-depth cho thấy có bao nhiêu tệp ở mỗi độ sâu. Dưới độ sâu 6 là 41 tệp của `Tactic`, `Lean` và `Util`, phần lớn là linter. Ở độ sâu 6 là `Mathlib.Init`, tệp import các linter, để mỗi tệp ở trên nó đều có chúng. 193 tệp chỉ import `Mathlib.Init`, trong đó 109 tệp là tactic, tạo ra đỉnh nhọn ở độ sâu 7. Một nửa thư viện nằm giữa độ sâu 54 và độ sâu 98. Tệp sâu nhất là về dạng modular, thứ dùng đại số, giải tích và tô pô cùng một lúc.

::: figure fig:mlib-import-depth {fig=f4-mlib-import-depth width=0.9}
Số tệp của Mathlib ở mỗi độ sâu của đồ thị import, tại phiên bản cố định. Đường nét đứt là độ sâu trung bình, 77.7. Cột có màu chứa tệp của định lý hạng và số khuyết, ở độ sâu 85. Tệp sâu nhất có độ sâu 178.
:::

Tệp của định lý hạng và số khuyết có độ sâu 85, gần mức trung bình, và nó cần 1394 tệp, kể cả chính nó. @fig:mlib-imports-slice cho thấy hai tầng đầu tiên bên dưới nó. Bốn import dẫn tới mười hai tệp nữa, từ số chiều của một mô-đun trên một vành tới một tactic xét các trường hợp trên các số bị chặn.

::: figure fig:mlib-imports-slice {fig=f4-mlib-imports-slice width=0.85}
Tệp `FiniteDimensional.Lemmas`, bốn import của nó, và mười hai tệp mà các import này import. Tiền tố `Mathlib.LinearAlgebra.` được lược khỏi các tên. Bên dưới các tầng này, tệp cần tổng cộng 1394 tệp.
:::

## Một import tốn kém những gì

Import một tệp là nạp dạng đã biên dịch của tệp đó và của mỗi tệp bên dưới nó. Một tệp import ít hơn thì khởi động nhanh hơn. Tệp này import đúng một tệp chứa định lý:

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

#check LinearMap.finrank_range_add_finrank_ker
```

```text
LinearMap.finrank_range_add_finrank_ker.{u, v, v'} {K : Type u} {V : Type v} [Ring K] [HasRankNullity.{v, u} K]
  [StrongRankCondition K] [AddCommGroup V] [Module K V] {V₂ : Type v'} [AddCommGroup V₂] [Module K V₂]
  [Module.Finite K V] (f : V →ₗ[K] V₂) : Module.finrank K ↥f.range + Module.finrank K ↥f.ker = Module.finrank K V
```

Phát biểu này tổng quát hơn trong A1. Các vô hướng tạo thành một vành `K` với hai điều kiện trên các mô-đun của nó, và một trường có cả hai, nên nó bao gồm mỗi không gian vectơ của A1. Trên máy chủ của cuốn sách này, khi đang chịu tải cao từ các công việc khác, tệp này mất 14 tới 17 giây và 2.2 GB bộ nhớ để kiểm tra. Cùng lệnh `#check` đó sau `import Mathlib` mất 29 tới 41 giây và 6.6 GB.

Một import hẹp có một rủi ro: tên phải nằm trong các tệp mà bạn import. Tệp `Dimension.RankNullity`, có cái tên trông có vẻ đúng, nằm ở độ sâu 82 và không import `FiniteDimensional.Lemmas`:

```text
import Mathlib.LinearAlgebra.Dimension.RankNullity

#check LinearMap.finrank_range_add_finrank_ker
#check Real.pi
```

```text
error: Unknown constant `LinearMap.finrank_range_add_finrank_ker`
error: Unknown identifier `Real.pi`
```

Với các dự án của riêng bạn, `import Mathlib` là lựa chọn đơn giản, và cuốn sách này dùng nó. Bản thân Mathlib phải import hẹp, vì một thay đổi ở một tệp có nghĩa là biên dịch lại mỗi tệp ở trên nó trong đồ thị. Trong 8712 tệp, 7933 tệp import `Mathlib.Order.Basic` trực tiếp hoặc qua các tệp khác, và 1673 tệp import tệp của định lý hạng và số khuyết. Một thay đổi ở `Order.Basic` khiến gần như toàn bộ thư viện phải biên dịch lại. Đây là lý do Mathlib có một bộ nhớ đệm các tệp đã biên dịch, thứ mà `lake exe cache get` tải về, và là lý do một người duyệt hỏi về mỗi import mới trong một tệp ở tầng thấp.

::: check chk:mlib-imports
1. Hãy cho độ sâu của bốn tệp của `tiny` nếu tệp `Mathlib.Algebra.Group` cũng import `Mathlib.Order.Basic`.
2. Vì sao không tính được độ sâu của một tệp nếu hai tệp import lẫn nhau?
3. Tệp `Mathlib.Order.Basic` có 7933 tệp ở trên nó. Những tệp nào phải biên dịch lại sau một thay đổi ở một tệp mà không tệp nào khác import?
:::
