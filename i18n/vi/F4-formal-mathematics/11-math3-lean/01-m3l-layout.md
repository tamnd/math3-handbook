---
title: Cách sắp xếp của math3-lean
source: content/F4-formal-mathematics/11-math3-lean/01-m3l-layout.md
source_hash: "3b48befd"
translator: agent
reviewed_by: ""
---

Kho mã `tamnd/math3-lean` là một gói Lake có tên `Math3` [@math3lean2026]. Chương này dùng commit mà ấn bản này của sách ghim: tag v0.2.8, với Lean và Mathlib v4.36.0. Tại commit đó, gói có 1398 khai báo được liên kết với sách.

## Các thư viện

Một gói Lake chia các tệp của nó thành các thư viện. Tệp `lakefile.toml` liệt kê chúng. Đây là phần đầu của nó, với thư viện của A1 và thư viện của các bài tập.

```toml
name = "Math3"
version = "0.2.0"
defaultTargets = ["Math3Core", "F1", "A1", "A2", "N1", "N2", "D1", "P1", "S1", "S11", "S23"]

[leanOptions]
autoImplicit = false
relaxedAutoImplicit = false

[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "v4.36.0"

[[lean_lib]]
name = "A1"
roots = ["Math3.A1"]
globs = ["Math3.A1.*"]

[[lean_lib]]
name = "Exercises"
roots = ["Math3.Exercises"]
globs = ["Math3.Exercises.*"]
```

Cách sắp xếp tuân theo một vài quy tắc.

- Mỗi tập có Lean là một thư viện, có tên là mã của tập. Các tệp của nó nằm trong `Math3/<code>/`, mỗi chương một tệp, như `Math3/A1/Ch06LinearMaps.lean`. Các khai báo của nó nằm trong không gian tên `Math3.<code>`, như `Math3.A1.Orthogonal`.
- Thư viện `Math3Core` chứa những gì mà hai tập trở lên cần, và không chứa gì thuộc toán học của riêng một tập. Tại điểm ghim, nó chứa thuộc tính `book` của Mục 11.2. Core chỉ import Lean và Mathlib.
- Thư viện `Exercises` chứa các bài tập của sách trong Lean, mỗi bài có một khung chứa `sorry`. Thư viện `Solutions` chứa một chứng minh cho mỗi bài. Không thư viện nào khác import hai thư viện này.
- Thư viện `Math3Test` chứa các bài kiểm thử, và ba chương trình (`bookexport`, `checkaxioms` và `checkimports`) làm các bước kiểm tra của Mục 11.3.

Tùy chọn `autoImplicit = false` làm Lean từ chối một biến mà tệp không khai báo. Các đoạn mã Lean của cuốn sách này chạy với cùng tùy chọn đó.

## Đồ thị của các tập

Một tập chỉ được import các tập mà nó cần. Tệp `volumes.json` nói đó là những tập nào. Mỗi tập nêu các tập cần có trước của nó trong trường `requires`, như trong lộ trình của bộ sách.

```json
{ "code": "A2", "title": "Advanced Linear Algebra", "level": "undergraduate", "year": 1, "requires": ["A1", "N1"] },
{ "code": "P1", "title": "Probability", "level": "undergraduate", "year": 1, "requires": ["N1", "D1"] },
```

Một tệp của P1 có thể import các mô-đun của N1 và D1, và của F1, tập mà N1 và D1 cần. Nó không được import các mô-đun của A1. @fig:m3l-libraries vẽ đồ thị tại điểm ghim. Đó là đồ thị import của Mục 5.3, ở cấp các tập thay cho cấp các tệp.

::: figure fig:m3l-libraries {fig=f4-m3l-libraries width=1.0}
Các thư viện của math3-lean tại điểm ghim. Một mũi tên đi từ một tập tới mỗi tập mà nó cần trong `volumes.json`. Mỗi tập import Core, và Core chỉ import Lean và Mathlib. Exercises import các tập, và Solutions import Exercises. Khung nét đứt là tập này: mục của nó trong `volumes.json` sẽ cần F1 và A1, nhưng tại điểm ghim nó chưa có thư viện.
:::

Tập này, F4, chưa có thư viện tại điểm ghim. Các định nghĩa của nó nói về chính Lean, và chúng mang lý do thay cho liên kết (Mục 11.5).

::: check chk:m3l-layout
1. Bạn chờ đợi dạng Lean của một định lý của Chương 3 của N1 nằm trong tệp nào và trong không gian tên nào?
2. Một tệp của N2 có được import một mô-đun của F1 không? Hãy dùng @fig:m3l-libraries.
3. Vì sao không thư viện chính nào import `Exercises`?
:::
