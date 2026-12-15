---
title: Các thư mục
source: content/F4-formal-mathematics/05-mathlib-layout/02-mlib-folders.md
source_hash: "4e09f538"
translator: agent
reviewed_by: ""
---

Mỗi tệp của Mathlib là một mô-đun, và tên của mô-đun là đường dẫn của tệp với các dấu chấm: tệp `Mathlib/LinearAlgebra/Matrix/ToLin.lean` là mô-đun `Mathlib.LinearAlgebra.Matrix.ToLin`. Các tệp nằm trong 33 thư mục cấp trên cùng. Mục này là một chuyến tham quan các thư mục lớn. Một trong các thư mục nhỏ có tên `Basic`, với 52 tệp. Theo tệp README của nó, nó chứa các đối tượng mà mọi lĩnh vực đều dùng và cần ít import. Ví dụ là các kiểu khác rỗng, hữu hạn và đếm được, logic sơ cấp, và số thực cùng số phức với đại số và thứ tự của chúng.

## Các thư mục cấp trên cùng

Bảng cho mười hai thư mục cấp trên cùng lớn nhất theo số tệp, cùng số dòng của chúng tại phiên bản cố định. Chương trình của Mục 5.3 đã đếm chúng.

| Thư mục | Số tệp | Số dòng | Nội dung |
| ------------------ | -----: | -------: | ------------------------------------------------------------ |
| `Algebra` | 1400 | 337 163 | nhóm, vành, trường, mô-đun, đại số có thứ tự, tổng và tích |
| `CategoryTheory` | 1140 | 278 033 | phạm trù, hàm tử, giới hạn, phạm trù abel |
| `Analysis` | 817 | 256 242 | không gian định chuẩn, đạo hàm, hàm đặc biệt, không gian tích trong |
| `RingTheory` | 735 | 193 835 | ideal, đa thức trên vành, địa phương hóa, vành Noether |
| `Topology` | 707 | 201 318 | không gian tô pô, không gian metric, tính compact, tính liên tục |
| `Data` | 663 | 143 584 | các loại số, danh sách, tập hữu hạn, ma trận, đa thức |
| `Tactic` | 420 | 84 922 | các tactic của Mathlib, như `ring`, `linarith` và `positivity` |
| `LinearAlgebra` | 391 | 115 088 | bao tuyến tính, cơ sở, số chiều, ma trận như ánh xạ, giá trị riêng |
| `MeasureTheory` | 342 | 124 287 | độ đo, tích phân, không gian $L^p$ |
| `Order` | 335 | 101 344 | thứ tự bộ phận, dàn, bộ lọc |
| `NumberTheory` | 254 | 79 557 | số nguyên tố, đồng dư, hàm số học, số $p$-adic |
| `Combinatorics` | 192 | 60 298 | đồ thị, họ hữu hạn các tập hợp, tổ hợp cộng tính |

`Data` chứa các kiểu cơ bản: `Data/Nat` cho số tự nhiên, `Data/List` cho danh sách, `Data/Matrix` cho ma trận như mảng các phần tử. Lý thuyết của một cấu trúc nằm trong thư mục của chủ đề của nó. Định nghĩa ma trận nằm trong `Data/Matrix`, còn định thức của nó nằm trong `LinearAlgebra/Matrix/Determinant`. `Tactic` chứa các chương trình, không phải định lý: mỗi tactic của Chương 7 có một tệp ở đó.

Nội dung của F1 trải trên một vài thư mục. Logic sơ cấp nằm trong `Basic/Logic` và `Logic`, tập hợp trong `Data/Set`, và các hệ thống số trong `Data/Nat`, `Data/Int`, `Data/Rat` và `Basic/Real`. Song ánh nằm trong `Logic/Equiv`, quan hệ và thứ tự trong `Order`, bản số trong `SetTheory/Cardinal`, và đồng dư trong `Data/ZMod` và `NumberTheory`. Nội dung của A1 phần lớn nằm ở hai chỗ, như @fig:mlib-a1-map cho thấy. Phần đại số nằm trong `LinearAlgebra`, còn các chương về độ dài và góc nằm trong `Analysis/InnerProductSpace`, vì Mathlib coi tích trong là một phần của giải tích. Ma trận như mảng nằm trong `Data/Matrix`, và phương trình vi phân tuyến tính nằm trong `Analysis/ODE`.

::: figure fig:mlib-a1-map {fig=f4-mlib-a1-map width=0.8}
Các chương của A1 ở bên trái, nối với các thư mục của Mathlib chứa nội dung của chúng. Sáu chương dùng các tệp của `LinearAlgebra/Matrix`. Chương về vectơ và các chương từ tính trực giao tới SVD đi tới `Analysis/InnerProductSpace` (các đường có màu). Mathlib không có thư mục cho phân tích thành phần chính.
:::

## Mô-đun của một tên

Tài liệu của Mathlib trên web có một trang cho mỗi mô-đun, và mỗi khai báo trên trang có một liên kết tới mã nguồn của nó. Trong Lean, môi trường biết mô-đun của mỗi khai báo. Hàm này hỏi điều đó:

```lean
open Lean in
/-- The module that declares the constant `n`. -/
def F4.moduleOf (n : Name) : CoreM Name := do
  let env ← getEnv
  let some i := env.getModuleIdxFor? n | throwError "{n} is not imported"
  return env.header.moduleNames[i.toNat]!

#eval F4.moduleOf ``Nat.Prime
#eval F4.moduleOf ``Module.finrank
#eval F4.moduleOf ``LinearMap.ker
#eval F4.moduleOf ``LinearMap.finrank_range_add_finrank_ker
#eval F4.moduleOf ``Real
#eval F4.moduleOf ``Real.pi
#eval F4.moduleOf ``Nat.succ_le_iff
#eval F4.moduleOf ``Function.Injective
```

```text
`Mathlib.Data.Nat.Prime.Defs
`Mathlib.LinearAlgebra.Dimension.Finrank
`Mathlib.Algebra.Module.Submodule.Ker
`Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
`Mathlib.Basic.Real.Basic
`Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
`Init.Data.Nat.Basic
`Init.Data.Function
```

Dấu backquote kép trong ``` ``Nat.Prime ``` tạo ra một tên và kiểm tra rằng có một khai báo mang tên đó. Đầu ra cho thấy ba điều. Thứ nhất, định lý hạng và số khuyết ở dạng của A1 nằm trong `FiniteDimensional/Lemmas`, một tệp các kết quả bổ sung, không nằm trong một tệp mang tên rank nullity. Thứ hai, kiểu `Real` nằm trong `Basic/Real`, nhưng số $\pi$ được định nghĩa trong thư mục của các hàm đặc biệt, vì Mathlib định nghĩa nó từ hàm cosin. Thứ ba, một số tên đến từ chính Lean, trong các mô-đun bắt đầu bằng `Init`: Lean có thư viện nhỏ của riêng nó về số tự nhiên và hàm, và Mathlib xây dựng trên đó.

Tên của các mô-đun thường kết thúc bằng `Defs`, `Basic` hoặc `Lemmas`. Một tệp `Defs` chứa các định nghĩa với ít bổ đề và ít import. Một tệp `Basic` chứa các sự kiện đầu tiên. Các tệp khác của thư mục chứa lý thuyết. Cách chia này giữ cho các định nghĩa rẻ khi import, như Mục 5.3 giải thích.

::: check chk:mlib-folders
1. Bạn chờ định nghĩa của hàm liên tục nằm trong thư mục cấp trên cùng nào? Đạo hàm? Số nguyên tố?
2. `#eval F4.moduleOf ``nat.prime` làm gì, với tên viết thường, và nó thất bại vào lúc nào?
3. Vì sao định thức của một ma trận không nằm trong thư mục `Data/Matrix`?
:::
