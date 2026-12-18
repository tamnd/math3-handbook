---
title: "Mô hình của Mathlib"
source: content/F5-computability/04-partial-recursive/07-murec-mathlib.md
source_hash: "af00cfa5"
translator: agent
reviewed_by: ""
---

Mathlib, thư viện toán học cho trình chứng minh Lean [@mathlib2026], xây dựng lý thuyết tính được trên các hàm đệ quy bộ phận, không phải trên các máy. Mục này đọc các định nghĩa của nó song song với chương. Các tên dưới đây đã được kiểm tra bằng `#check` với bản Mathlib của tập sách.

## Giá trị bộ phận

Một hàm bộ phận cần một cách để nói rằng một giá trị có thể không có. Mathlib dùng kiểu `Part α`: một phần tử là một mệnh đề `Dom`, nói rằng giá trị tồn tại, cùng với giá trị, khi cho một chứng minh của `Dom`. Một hàm bộ phận `ℕ →. ℕ` là một hàm `ℕ → Part ℕ`, và `x ∈ f n` nói rằng `f n` xác định với giá trị `x`. Đây là $f(n) \downarrow$ và $f(n) = x$ của Chương 1. Mệnh đề `Dom` không nhất thiết quyết định được, và với một hàm tìm kiếm thì nó không quyết định được: đó chính là ý nghĩa của một hàm bộ phận.

Phép tìm kiếm là `Nat.rfind : (ℕ →. Bool) → Part ℕ`. Giá trị của nó là số `n` nhỏ nhất với `true ∈ p n`, với `p m` xác định và bằng `false` với mọi `m < n`, đó là @def:murec-minimization cho vị từ `p`. Hai nửa của định nghĩa là các định lý `Nat.rfind_spec`, giá trị vượt qua phép thử, và `Nat.rfind_min`, không số nào nhỏ hơn vượt qua nó.

## Lớp hàm

`Nat.Partrec : (ℕ →. ℕ) → Prop` là lớp các hàm đệ quy bộ phận một đối số. Nhiều đối số được gói thành một bằng phép ghép cặp `Nat.pair`, như ở Chương 3. Tám quy tắc của nó là:

- `zero`, `succ`, và `left` và `right`, hai nửa của một cặp, `(Nat.unpair n).1` và `(Nat.unpair n).2`;
- `pair`: từ `f` và `g`, hàm `n ↦ Nat.pair (f n) (g n)`;
- `comp`: từ `f` và `g`, hàm `n ↦ f (g n)`;
- `prec`: phép đệ quy nguyên thủy theo nửa thứ hai của một cặp, với bước được áp dụng cho `Nat.pair a (Nat.pair y h)`;
- `rfind`: phép tìm kiếm `Nat.rfind` cho số không đầu tiên của `f (Nat.pair a n)`.

Vậy các phép chiếu được xây dựng từ `left` và `right`, và phép hợp với nhiều hàm được xây dựng từ `pair`. Lớp này là lớp của @def:murec-partial-recursive, đọc qua phép ghép cặp. `Nat.Partrec'` làm việc trên các vectơ $k$ đối số, với các quy tắc gần với các quy tắc của chương này: mọi hàm đệ quy nguyên thủy, phép hợp, và phép tìm kiếm trên một hàm toàn phần, với biến tìm kiếm đứng đầu. Nó không có quy tắc đệ quy nguyên thủy cho các hàm bộ phận, và `Nat.Partrec'.part_iff` chứng minh rằng nó cho cùng các hàm như `Partrec`, phiên bản cho các kiểu bất kỳ có một phép mã hóa vào $\mathbb{N}$. Các hàm toàn phần có `Computable f`, nói rằng `f`, xem như một hàm bộ phận, là `Partrec`, và `Primrec` là lớp đệ quy nguyên thủy của Chương 3.

## Mã như một ngôn ngữ lập trình

Kiểu `Nat.Partrec.Code` biến các hạng thức thành dữ liệu. Các hàm tạo của nó là các quy tắc ở trên: `zero`, `succ`, `left`, `right`, `pair`, `comp`, `prec` và `rfind'`, một phép tìm kiếm bắt đầu từ một số cho trước. Hàm `Code.eval : Code → ℕ →. ℕ` cho ý nghĩa của một mã, và `Code.exists_code` nói rằng `Nat.Partrec f` đúng khi và chỉ khi `f = Code.eval c` với một mã `c` nào đó. Vậy `Code` là một ngôn ngữ lập trình cho các hàm đệ quy bộ phận, với `eval` là trình thông dịch của nó. Hàm `Code.encodeCode` đánh số các mã, như @prop:rgm-numbering đánh số các chương trình thanh ghi.

@fig:murec-code-tree vẽ mã `prec Code.id (comp succ (comp right right))`, trong đó `Code.id = pair left right`. Trên đầu vào `Nat.pair a n`, nó bắt đầu từ `a` và cộng thêm $1$ ở mỗi bước trong $n$ bước, nên nó tính $a + n$. Số của nó theo `encodeCode` là $1\,215\,777\,621$.

::: figure fig:murec-code-tree {fig=f5-murec-code-tree width=1.0}
Mã `prec Code.id (comp succ (comp right right))` của `Nat.Partrec.Code` dưới dạng một cây. Cơ sở `Code.id = pair left right` được áp dụng cho `a` và trả về nó. Bước đọc nửa phải của nửa phải của `Nat.pair a (Nat.pair y h)`, tức là `h`, và cộng thêm $1$. Trên `Nat.pair 3 4` = $19$ nó cho $7$. Bên cạnh mỗi nút là số của nút theo `encodeCode`: $1$, $2$, $3$, $48$, $66$, $17\,434$, và $1\,215\,777\,621$ ở gốc.
:::

Hàm `Code.evaln : ℕ → Code → ℕ → Option ℕ` là bộ tính giá trị với một ngân sách của @alg:murec-eval. `evaln k c n` là `some x` khi lần chạy của `c` trên `n` kết thúc trong ngân sách `k`, và là `none` trong trường hợp ngược lại; ngân sách của Mathlib cũng chặn các đầu vào của các lời gọi, các đầu vào này phải nhỏ hơn `k`. Các định lý `evaln_sound` và `evaln_complete` nói rằng `x ∈ eval c n` khi và chỉ khi `evaln k c n = some x` với một `k` nào đó, và `evaln_mono` nói rằng một ngân sách lớn hơn giữ nguyên câu trả lời. Với mã của @fig:murec-code-tree trên `Nat.pair 3 4`, ngân sách $1\,000$ cho `none` và $2\,000$ cho `some 7`: bước được gọi trên `Nat.pair 3 (Nat.pair 3 6)` = $1\,524$, và ngân sách phải lớn hơn số đó.

## Các chứng minh đi theo chương như thế nào

Định lý `Code.primrec_evaln` nói rằng `evaln` là đệ quy nguyên thủy, như một hàm của ngân sách, mã và đầu vào. Đây là vai trò của @thm:murec-step-primitive và của vị từ $T$: một lần chạy bị chặn là đệ quy nguyên thủy, và một phép tìm kiếm không bị chặn theo ngân sách cho mọi hàm đệ quy bộ phận. Chứng minh của Mathlib rằng bản thân trình thông dịch là đệ quy bộ phận, định lý `Code.eval_part`, đi qua `evaln` theo cách này, và vì vậy nó là một hàm phổ dụng theo nghĩa của Chương 6.

Chiều kia, từ các hạng thức tới các máy, là `Turing.PartrecToTM2.tr_eval`. Nó dịch một mã thành một máy có nhiều ngăn xếp, và chứng minh rằng máy dừng với giá trị của `eval` khi và chỉ khi mã xác định. Các mã của nó là các mã của `Turing.ToPartrec.Code`, một biến thể trên các danh sách số thay vì trên các cặp, nên nó là bản tương tự của @thm:murec-recursive-computable cho một ngôn ngữ hơi khác, không phải cho chính `Nat.Partrec.Code`.

::: check chk:murec-mathlib
1. `Code.eval Code.id (Nat.pair 5 2)` là gì?
2. Quy tắc nào của `Nat.Partrec` thay cho phép hợp $g \circ (f_1, f_2)$ của chương này, và thay như thế nào?
3. Vì sao `evaln 20` cho `none` trên mã của @fig:murec-code-tree tại `Nat.pair 3 4`, mặc dù giá trị xác định?
:::
