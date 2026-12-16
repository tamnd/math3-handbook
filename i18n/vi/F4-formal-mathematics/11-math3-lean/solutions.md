---
title: Lời giải
source: content/F4-formal-mathematics/11-math3-lean/solutions.md
source_hash: "124ede39"
translator: agent
reviewed_by: ""
---

## Đáp án phần tự kiểm tra

::: answer chk:m3l-layout
1. Trong một tệp `Math3/N1/Ch03Completeness.lean` của thư viện N1, trong không gian tên `Math3.N1`.
2. Có. N2 cần N1, và N1 cần F1, nên F1 nằm trong bao đóng của các tập cần có trước của N2. Trong @fig:m3l-libraries có một đường đi gồm các mũi tên từ N2 tới F1.
3. Các thư viện chính là phần toán học đã được chứng minh của sách. `Exercises` chứa các khung với `sorry`, và một thư viện chính import nó có thể dùng một phát biểu mà chưa ai chứng minh. Các bài tập cũng đến sau văn bản, nên văn bản không được phụ thuộc vào chúng.
:::

::: answer chk:m3l-attribute
1. Chỉ `exr:2x2-inverse`. Loại `rmk` không có trong danh sách các loại, và phần tên của `def:dot-product-` kết thúc bằng một dấu gạch nối.
2. `sorry`. Quy tắc cho `sorryAx` đến trước, trước quy tắc cho các tiên đề khác, và dù sao `Classical.choice` cũng là một tiên đề chuẩn.
3. Markdown chỉ nêu nhãn, không bao giờ nêu tên Lean. Một lần đổi tên làm đổi trường `name` của mục trong `book.json`, và văn bản vẫn giữ nguyên.
:::

::: answer chk:m3l-checks
1. Bước đầu tiên, bước tìm trong văn bản, thấy `native_decide` trong một thư viện chính và dừng kịch bản. Nếu thiếu bước đó, `checkaxioms` sẽ từ chối định lý, vì `native_decide` thêm một tiên đề ngoài ba tiên đề chuẩn.
2. Để kiểm tra chính bước kiểm tra. Nếu một thay đổi làm hỏng `checkaxioms` khiến nó chấp nhận mọi khai báo, lần chạy trên các thư viện chính vẫn sẽ qua. Lần chạy trên mô-đun kiểm thử, lần chạy phải thất bại với ba báo cáo, cho thấy chương trình vẫn tìm ra `sorry` và các tiên đề thêm.
3. Với một dấu thời gian, hai lần chạy trên cùng đầu vào cho hai tệp khác nhau. Khi đó bài kiểm thử chuẩn sẽ thất bại ở mỗi lần chạy, và bản sao `book.json` trong sổ tay không thể được so sánh với một lần dựng mới của cùng commit.
:::

::: answer chk:m3l-pin
1. `lean-toolchain` cho `elan` biết chạy Lean nào. `lake-manifest.json` chứa commit của Mathlib.
2. Từ ngày 1 tháng 9 cùng năm, sáu tháng sau lần đánh dấu lỗi thời.
3. Một tên lỗi thời chỉ dùng được cho tới khi bí danh bị xóa. Với `--wfail`, cảnh báo dừng lần dựng ở lần nâng cấp đầu tiên sau khi đổi tên, khi bí danh vẫn còn trỏ tới tên mới, nên cách sửa dễ tìm.
:::

::: answer chk:m3l-book
1. `Math3.A1.finrank_eq_finrank_ker_add_finrank_range`, trong `Math3/A1/Ch06LinearMaps.lean`, các dòng 164 tới 172.
2. Khung không có nhãn, và trong `Exercises` một khai báo không nhãn được phép dùng `sorryAx`. Một lời giải nằm trong `Solutions`, nơi chỉ ba tiên đề chuẩn được phép, và nó còn mang một nhãn.
3. A2, N2, D1 và P1. Trong A2, mọi phát biểu trừ 4 phát biểu đều chưa có cái nào; trong N2 và D1, mọi phát biểu đều như vậy; và trong P1, 90 phát biểu sau Chương 8 như vậy.
:::

## Lời giải các bài tập

::: solution exr:m3l-find-ties
- `thm:cauchy-schwarz` là `Math3.A1.cauchy_schwarz`, trong `Math3/A1/Ch01Vectors.lean`, các dòng 181 tới 214, trạng thái `proved`.
- `thm:rank-nullity` là `Math3.A1.rank_add_finrank_ker`, trong `Math3/A1/Ch02Systems.lean`, các dòng 744 tới 753, trạng thái `proved`.
- `def:orthogonal` là `Math3.A1.Orthogonal`, trong `Math3/A1/Ch01Vectors.lean`, các dòng 166 tới 169, trạng thái `stated`.
:::

::: solution exr:m3l-read-entry
Các tiên đề của nó chứa `Math3Test.fixtureAxiom`, một tiên đề không chuẩn, và không chứa `sorryAx`. Theo các quy tắc của Mục 11.2, trạng thái là `axiom`. Trong A1 nó không được phép: `checkaxioms` từ chối một khai báo của một thư viện chính có một tiên đề ngoài ba tiên đề chuẩn, và bước tìm trong văn bản của `scripts/ci.sh` từ chối chính dòng `axiom`.
:::

::: solution exr:m3l-labels
- `thm:cauchy-schwarz` là một nhãn.
- `thm:Cauchy-Schwarz` không phải: phần tên có chữ hoa.
- `exr:2x2` là một nhãn. Chữ số được phép, cả ở đầu phần tên.
- `alg:-euclid` không phải: phần tên bắt đầu bằng một dấu gạch nối.
- `ex:sum` không phải: `ex` không phải một loại. Loại của một bài tập là `exr`.
- `lem:a--b` là một nhãn theo nghĩa của định nghĩa, định nghĩa chỉ cấm dấu gạch nối ở hai đầu. Một phần tên có hai dấu gạch nối liền nhau là hợp lệ nhưng là phong cách kém.
- `def:` không phải: phần tên rỗng.
:::

::: solution exr:m3l-extra-axiom
Không gian tên được mở giữ cho các tên của các lời giải tách biệt.

```lean
namespace F4.Sol

axiom two_pow_ten_ax : (2 : ℕ) ^ 10 = 1024

theorem by_axiom : (2 : ℕ) ^ 10 = 1024 := two_pow_ten_ax

theorem by_native : (2 : ℕ) ^ 10 = 1024 := by
  native_decide

theorem by_decide : (2 : ℕ) ^ 10 = 1024 := by
  decide

#print axioms by_axiom
#print axioms by_native
#print axioms by_decide
```

Lean in ra như sau. Bên trong không gian tên, nó viết tên của các tiên đề mà không có tiền tố `F4.Sol`.

```text
'F4.Sol.by_axiom' depends on axioms: [propext, two_pow_ten_ax]
'F4.Sol.by_native' depends on axioms: [propext, by_native._native.native_decide.ax_1_1]
'F4.Sol.by_decide' depends on axioms: [propext]
```

`checkaxioms` sẽ từ chối cả `by_axiom` và `by_native`, vì mỗi định lý dùng một tiên đề ngoài ba tiên đề chuẩn. Bước tìm trong văn bản sẽ dừng kịch bản còn sớm hơn, tại dòng `axiom` và tại `native_decide`. Chứng minh bằng `decide` vượt qua: hạt nhân tự tính $2^{10}$.
:::

::: solution exr:m3l-stub
Trong math3-lean, phát biểu nằm trong `Math3/Exercises/F1/Ch01Statements.lean`, trong không gian tên `Math3.Exercises.F1`, như một `def` kiểu `Prop` mang thuộc tính `@[book "exr:..."]` với nhãn của bài tập. Khung theo sau nó trong cùng tệp, không có thuộc tính:

```text
theorem productEven : ProductEven := by
  sorry
```

Lời giải nằm trong `Math3/Solutions/F1/Ch01Statements.lean`, trong không gian tên `Math3.Solutions.F1`, và nó mang cùng thuộc tính. Ở đây hai phần nằm trong không gian tên của các lời giải của cuốn sách này, không gian tên nằm ngoài `Math3`, nên chúng không thể mang thuộc tính.

```lean
def ProductEven : Prop :=
  ∀ n : ℕ, 2 ∣ n * (n + 1)

theorem productEven : ProductEven :=
  fun n => (Nat.even_mul_succ_self n).two_dvd

#print axioms productEven
```

`#print axioms` liệt kê `propext`, `Classical.choice` và `Quot.sound`, ba tiên đề chuẩn, nên `checkaxioms` chấp nhận lời giải.
:::

::: solution exr:m3l-imports
1. Thất bại: P1 cần N1 và D1, hai tập này cần F1. A1 không nằm trong bao đóng này.
2. Vượt qua: N2 cần N1, tập này cần F1.
3. Thất bại: một thư viện chính không import `Exercises` hay `Solutions`.
4. Vượt qua: các lời giải của một tập chứng minh các phát biểu của các bài tập của cùng tập đó, nên chúng import các phát biểu đó.
5. Vượt qua: Core có thể import Lean, Std, Batteries và Mathlib, và `Mathlib.Order.Basic` là một mô-đun hẹp, không phải toàn bộ `Mathlib`.
:::

::: solution exr:m3l-stated-predicate
`Math3.A1.Orthogonal` là một định nghĩa có kiểu kết thúc bằng `Prop`: với hai vectơ, nó cho một mệnh đề. Theo các quy tắc của Mục 11.2, nó là một phát biểu, và một phát biểu không dùng `sorry` và không dùng tiên đề nào khác là `stated`. `Math3.A1.dot` cho một số, nên nó là `defined`. Một mục `stated` không phải là một lỗ hổng. Định nghĩa của các vectơ trực giao là một vị từ, và tự nó không có gì để chứng minh. Một lỗ hổng sẽ là một định lý có `sorry`, và định lý đó nhận trạng thái `sorry`.
:::

::: solution exr:m3l-solution-form
Phát biểu là một `def` kiểu `Prop` trong `Exercises`, và lời giải là một định lý có kiểu đó trong `Solutions`. Trong math3-lean, cả hai mang thuộc tính với nhãn của bài tập.

```lean
def TraceComm : Prop :=
  ∀ A B : Matrix (Fin 2) (Fin 2) ℝ, (A * B).trace = (B * A).trace

theorem traceComm : TraceComm :=
  fun A B => Matrix.trace_mul_comm A B
```

`book.json` nhận hai mục với nhãn này. Phát biểu có loại `exercise`, vì nó là một `def` kiểu `Prop` trong `Exercises`, và trạng thái `stated`. Lời giải có loại `solution` và trạng thái `proved`, và trường `proves` của nó nêu tên phát biểu. Khung không có nhãn, nên nó không có mục.
:::

::: solution exr:m3l-renamed
Các cảnh báo nêu tên các bổ đề mới. Tại điểm ghim, `Finset.prod_le_prod` có giả thiết và kết luận của `Finset.prod_le_prod'` cũ.

```lean
example : ¬ BddAbove {p | Nat.Prime p} := Nat.not_bddAbove_setOfPred_prime

example (s : Finset ℕ) (f g : ℕ → ℕ) (h : ∀ i ∈ s, f i ≤ g i) :
    ∏ i ∈ s, f i ≤ ∏ i ∈ s, g i :=
  Finset.prod_le_prod h

end F4.Sol
```

Cả hai biên dịch được mà không có cảnh báo. Để dùng `#print axioms`, hãy đặt tên cho mỗi ví dụ bằng `theorem`.
:::

::: solution exr:m3l-golden
Bài kiểm thử chuẩn thất bại: `book.json` mới của mô-đun kiểm thử có một ngày mà `tests/golden/fixture.json` không có, nên `diff` báo cáo một thay đổi. Nếu tác giả ghi ngày vào tệp chuẩn, bài kiểm thử qua vào ngày đó và thất bại vào ngày hôm sau. Sổ tay mất nhiều hơn. Hai lần dựng của cùng một commit sẽ không còn cho cùng một tệp, nên không ai có thể kiểm tra bằng cách so sánh rằng bản sao trong `lean/` đến từ commit được ghim. Commit đã nêu phiên bản, nên ngày không thêm được gì.
:::

::: solution exr:m3l-axioms-exercises
Dạng tương tự: cho $d$ là một khai báo của `Exercises`. Khi đó `checkaxioms` chấp nhận $d$ khi và chỉ khi mỗi tiên đề trong `#print axioms d` là một trong ba tiên đề chuẩn, hoặc là `sorryAx` và $d$ không mang nhãn.

Chứng minh là chứng minh của @prop:m3l-axioms-check. Cả hai chương trình tính cùng một danh sách bằng `collectAxioms`, và trong `Exercises` chương trình cho phép một tiên đề $a$ khi và chỉ khi $a$ là tiên đề chuẩn, hoặc $a$ là `sorryAx` và $d$ không có liên kết.

Hàm `collectAxioms` bắt đầu tại một khai báo, đi qua mọi hằng mà khai báo đó dùng, và giữ lại những hằng là tiên đề. Khi bắt đầu tại một tiên đề, nó giữ tiên đề đó ngay lập tức, nên `#print axioms` trên `Math3Test.fixtureAxiom` liệt kê chính tiên đề này. Chương trình kiểm tra mọi khai báo của gói, kể cả các tiên đề, nên tiên đề này có một dòng riêng.
:::

::: solution exr:m3l-design
Một thiết kế: thuộc tính nhận một danh sách nhãn của các bước, như `@[book "thm:x" step "lem:x-1"]`, hoặc mỗi bổ đề của một chứng minh có một nhãn riêng, như `thm:x/step-2`. Thuộc tính lưu nhãn của định lý và nhãn của bước. Khi đó `book.json` chứa, cho mỗi định lý, danh sách các bước của nó cùng tên Lean, các dòng và trạng thái của chúng, và các cạnh giữa chúng, như một bản thiết kế (Chương 10). Khi đó `mhb check` có thể kiểm tra rằng mỗi bước của một chứng minh của sách có một liên kết. Nó cũng có thể kiểm tra rằng các bước của văn bản và của Lean tạo thành cùng một đồ thị, và rằng tệp PDF in một dấu tại mỗi bước.

Cái giá nằm ở lần nâng cấp. Một định lý có một tên Lean, và một lần đổi tên chỉ đổi nó ở một chỗ. Một chứng minh được cắt thành các bổ đề theo một cách thay đổi thường xuyên hơn nhiều: một tactic hoặc bổ đề mới của Mathlib làm vài bước trở nên ngắn, còn các bước khác gộp lại hoặc biến mất. Mỗi thay đổi như vậy làm hỏng các liên kết ở cấp các bước, trong khi phát biểu vẫn giữ nguyên. Vậy một liên kết mịn hơn chỉ đáng với cái giá của nó cho một vài chứng minh trung tâm.
:::
