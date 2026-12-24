---
title: Chuẩn hóa và tính chính tắc
source: content/F7-type-theory/13-strength/02-tstr-canonicity.md
source_hash: "5087dc13"
translator: agent
reviewed_by: ""
---

Chuẩn hóa cũng cho biết một hạng thức đóng có kiểu quy nạp là gì: một hàm tạo áp dụng vào các đối số. Với `Nat`, đó là một chữ số. Mục này chứng minh điều đó cho phép tính của Chương 9, và chỉ ra cách các tiên đề của Lean phá vỡ nó.

## Tính chính tắc

Viết $\underline{k}$ cho chữ số $\mathrm{Nat.succ}\,(\cdots(\mathrm{Nat.succ}\,\mathrm{Nat.zero}))$ với $k$ bản sao của $\mathrm{Nat.succ}$.

::: definition def:tstr-canonicity (Tính chính tắc)
Một lý thuyết kiểu có **tính chính tắc** cho `Nat` khi mỗi hạng thức đóng $t : \mathrm{Nat}$ bằng một chữ số $\underline{k}$ theo định nghĩa. Tổng quát hơn, nó có tính chính tắc cho một kiểu quy nạp $T$ khi mỗi hạng thức đóng có kiểu $T$ bằng một hàm tạo của $T$ áp dụng vào các đối số theo định nghĩa.
:::

::: lean def:tstr-canonicity
:::

Với tính chính tắc, một hàm $f : \mathrm{Nat} \to \mathrm{Nat}$ là một chương trình: phép rút gọn tìm ra chữ số của $f\,\underline{k}$.

::: theorem thm:tstr-canonicity (Tính chính tắc của phép tính của Chương 9) {lean="none: chứng minh cần tính chuẩn hóa mạnh của phép tính, mà Lean chưa có"}
Trong phép tính của @thm:cic-sn, khi môi trường không có tiên đề nào, mỗi hạng thức đóng $t : \mathrm{Nat}$ bằng đúng một chữ số theo định nghĩa.
:::

::: proof
Theo @thm:cic-sn, $t$ rút gọn về một dạng chuẩn tắc $t'$, và dạng chuẩn tắc này đóng. Theo @thm:cic-subject-reduction, $t' : \mathrm{Nat}$. Ta chứng minh bổ đề hình dạng: một hạng thức chuẩn tắc đóng $u$ có kiểu là một kiểu quy nạp $T$ là một hàm tạo $c$ của $T$ áp dụng vào các đối số. Chứng minh bằng quy nạp theo kích thước của $u$.

Viết $u = h\,a_1 \cdots a_k$, trong đó $h$ không phải là một phép áp dụng. Đầu $h$ không phải là một biến, vì $u$ đóng. Nó không phải là một loại hay một kiểu Π, vì kiểu của chúng là các loại. Nó không phải là một kiểu quy nạp, vì khi đó kiểu của $u$ là một loại hoặc một kiểu Π, và theo phần 1 của @thm:cic-confluence kiểu này không chuyển đổi được với $T$. Nó không phải là một λ: nếu $k > 0$ thì $u$ là một β-redex, và nếu $k = 0$ thì kiểu của $u$ là một kiểu Π, và theo phần 1 của @thm:cic-confluence kiểu này không chuyển đổi được với $T$. Nó không phải là một định nghĩa, vì khi đó một bước δ sẽ áp dụng được, và nó không phải là một tiên đề, vì không có tiên đề nào. Nếu $h$ là một hàm đệ quy nguyên thủy $T'.\mathrm{rec}$, kiểu của nó là một kiểu Π cho tới khi mọi đối số của nó được cho, nên tiền đề chính $a_j$ có mặt. Đó là một hạng thức chuẩn tắc đóng có kiểu quy nạp, và nhỏ hơn $u$. Theo giả thiết quy nạp, nó là một hàm tạo áp dụng vào các đối số, nên một bước ι áp dụng được cho $u$, trái với tính chuẩn tắc. Vậy $h$ là một hàm tạo.

Với $T = \mathrm{Nat}$, hoặc $t' = \mathrm{Nat.zero}$ hoặc $t' = \mathrm{Nat.succ}\,a$ với $a$ là một hạng thức chuẩn tắc đóng có kiểu `Nat`. Bằng quy nạp theo kích thước, $t'$ là một chữ số. Hai chữ số khác nhau là hai dạng chuẩn tắc phân biệt, nên theo @thm:cic-confluence chúng không bằng nhau theo định nghĩa.
:::

Cùng chứng minh đó cho các tính chất của chứng minh đóng mà Chương 3 đã tìm ra cho phép tính có kiểu đơn giản (@prop:cuho-disjunction). Một chứng minh đóng của $A \vee B$ chuẩn hóa thành $\mathrm{Or.inl}\,a$ hoặc $\mathrm{Or.inr}\,b$, nên $A$ hoặc $B$ có một chứng minh đóng. Đây là tính chất tuyển. Một chứng minh đóng của $\exists n : \mathrm{Nat},\ P\,n$ chuẩn hóa thành $\mathrm{Exists.intro}\,m\,p$ với $p : P\,m$, và $m$ là một chữ số $\underline{k}$ theo tính chính tắc. Đây là tính chất tồn tại: một chứng minh đóng của một phát biểu tồn tại chứa một nhân chứng, và một phép tính tìm ra phần tử đó.

## Các tiên đề của Lean

Lean thêm ba tiên đề vào nhân kiểm tra của nó: `propext`, `Quot.sound` và `Classical.choice` (@sec:lkern-axioms). Một tiên đề là một hằng không có quy tắc rút gọn nào. Vậy chứng minh ở trên thất bại ở một bước: đầu $h$ có thể là một tiên đề. Một hạng thức có một tiên đề ở đầu là chuẩn tắc, và bổ đề hình dạng không đúng cho nó.

::: proposition prop:tstr-choice-breaks-canonicity (Các tiên đề của Lean phá vỡ tính chính tắc) {lean="none: phát biểu nói về đẳng thức định nghĩa mà Lean kiểm tra, điều mà một phát biểu trong Lean không diễn đạt được"}
Trong Lean với các tiên đề của nó, các hạng thức đóng có kiểu `Nat` sau đây không bằng một chữ số nào theo định nghĩa:

1. `Classical.choice ⟨0⟩`, trong đó `⟨0⟩ : Nonempty Nat`;
2. `@Eq.rec Prop (True ∧ True) (fun _ _ => Nat) 5 True h`, trong đó `h : (True ∧ True) = True` là một chứng minh dùng `propext`.
:::

::: proof
Với phần 1, đầu của hạng thức là tiên đề `Classical.choice`, được áp dụng vào mọi đối số của nó. Không quy tắc rút gọn nào có hằng này ở đầu, nên mỗi kết quả rút gọn của hạng thức là `Classical.choice` áp dụng vào các kết quả rút gọn của các đối số. Mỗi kết quả rút gọn của một chữ số là chính chữ số đó. Các tiên đề không thêm quy tắc nào, nên phần 1 của @thm:cic-confluence vẫn đúng, và hạng thức không có kết quả rút gọn chung nào với một chữ số. Tính không phân biệt chứng minh và η cho cấu trúc không áp dụng được, vì `Nat` không phải là một mệnh đề cũng không phải là một cấu trúc. Vậy hạng thức không bằng một chữ số nào theo định nghĩa.

Với phần 2, một bước ι trên `Eq.rec` cần tiền đề chính `h` rút gọn về `Eq.refl`. Đầu của `h` là `propext`, một tiên đề, nên điều này không xảy ra. Lean cũng chấp nhận một bước ι khi kiểu của tiền đề chính có các chỉ số bằng nhau, tức là khi `True ∧ True ≡ True`. Hai hạng thức này là chuẩn tắc, với hai đầu khác nhau `And` và `True`, nên chúng không bằng nhau theo định nghĩa. Vậy hạng thức bị kẹt, và như ở phần 1, nó không phải là một chữ số.
:::

Trong Lean 4.36.0, với hai hạng thức được đặt tên là `c0` và `e`, `#reduce` in ra `Classical.choice c0._proof_1` và `tt ▸ 5`, trong đó `tt` là chứng minh bằng `propext`. Cả `rfl` lẫn `decide` đều thất bại trên `e = 5`. Mệnh đề này vẫn đúng, và `simp [e]` chứng minh nó: một phép ép kiểu vào một họ hằng bảo toàn giá trị. Các tiên đề phá vỡ tính chính tắc, nhưng không phá vỡ tính phi mâu thuẫn: @sec:tstr-set-model đưa ra một mô hình trong đó cả ba tiên đề đều đúng. @fig:tstr-canonicity cho thấy một hạng thức tính được và một hạng thức dừng lại.

::: figure fig:tstr-canonicity {fig=f7-tstr-canonicity width=1.0}
Hai hạng thức đóng có kiểu `Nat` trong nhân kiểm tra của Chương 9 với tiên đề `choice`. Ở trên, `double 2` rút gọn qua năm vòng dạng chuẩn tắc đầu yếu về chữ số $4$. Ở dưới, `Nat.add (choice Nat p) 1`, với $p$ là chứng minh `Nonempty.intro Nat 0`, cho một `Nat.succ`, và sau đó đối số của nó là tiên đề `choice` áp dụng vào các đối số của nó, mà không quy tắc nào rút gọn được.
:::

## Chạy các hạng thức đóng

Thuật toán tiếp theo đọc ra chữ số của một hạng thức đóng có kiểu `Nat`, hoặc tìm ra chỗ mà một tiên đề làm nó dừng lại.

::: algorithm alg:tstr-canonical (Chữ số của một hạng thức đóng)
Đầu vào: một môi trường và một hạng thức đóng $t : \mathrm{Nat}$. Đầu ra: một chữ số $\underline{k}$ với $t \equiv \underline{k}$, hoặc số các $\mathrm{Nat.succ}$ đã tìm được cùng hạng thức không rút gọn được.

1. Đặt $k := 0$.
2. Đưa $t$ về dạng chuẩn tắc đầu yếu bằng @alg:cic-whnf.
3. Nếu kết quả là $\mathrm{Nat.zero}$, xuất $\underline{k}$.
4. Nếu kết quả là $\mathrm{Nat.succ}\,a$, đặt $k := k + 1$ và $t := a$, rồi quay lại bước 2.
5. Ngược lại, xuất $k$ và kết quả. Nếu đầu của kết quả là một hàm đệ quy nguyên thủy, thì hằng chặn nó là đầu của tiền đề chính của nó.
:::

::: lean alg:tstr-canonical
:::

```go file=examples/F7/tstr/canonical.go region=tstr-canonical
// Canonical evaluates a closed term of type Nat in the kernel k: it puts
// the term in weak head normal form, counts a Nat.succ and goes on with its
// argument, and ends at Nat.zero or at a head that is neither.
func Canonical(k *cic.Kernel, t cic.Term) Result {
    var r Result
    for round := 1; ; round++ {
        var steps []string
        w := k.Whnf(t, &steps)
        name, as := head(w)
        if len(steps) == 0 {
            steps = []string{"no step"}
        }
        shape := cic.Show(w)
        switch {
        case name == "Nat.zero" && len(as) == 0:
            r.Trace = append(r.Trace, fmt.Sprintf("%d  %s  ⇒  Nat.zero", round, strings.Join(steps, ", ")))
            r.Done = true
            return r
        case name == "Nat.succ" && len(as) == 1:
            r.Trace = append(r.Trace, fmt.Sprintf("%d  %s  ⇒  Nat.succ ·", round, strings.Join(steps, ", ")))
            r.N++
            t = as[0]
        default:
            r.Trace = append(r.Trace, fmt.Sprintf("%d  %s  ⇒  %s", round, strings.Join(steps, ", "), shape))
            r.Stuck, r.Blocked = w, blocker(k, w)
            return r
        }
    }
}
```

Theo @thm:tstr-canonicity, trong một môi trường không có tiên đề, vòng lặp kết thúc ở bước 3. Mỗi vòng bỏ đi một $\mathrm{Nat.succ}$, và @thm:cic-sn chặn số bước của mỗi vòng. Môi trường của Chương 9 với `double`, được mở rộng bởi một kiểu quy nạp `Nonempty` trong `Prop` và tiên đề `choice : Π(α : Type). Nonempty α → α`, cho hai lần chạy. Lệnh `tstr -canon 'double 2'` in ra

```text
1  δ double, β, δ Nat.add, β, β, ι Nat.rec, β, β  ⇒  Nat.succ ·
2  ι Nat.rec, β, β  ⇒  Nat.succ ·
3  ι Nat.rec  ⇒  Nat.succ ·
4  no step  ⇒  Nat.succ ·
5  no step  ⇒  Nat.zero
numeral 4
```

và với `Nat.add (choice Nat (Nonempty.intro Nat 0)) 1` nó in ra

```text
1  δ Nat.add, β, β, ι Nat.rec, β, β  ⇒  Nat.succ ·
2  ι Nat.rec  ⇒  choice Nat (Nonempty.intro Nat 0)
stuck after 1 succ: choice blocks the reduction
```

Hàm đệ quy nguyên thủy của `Nonempty` chỉ khử vào `Prop`, nên không hạng thức nào không dùng tiên đề có thể lấy số ra khỏi chứng minh `Nonempty.intro Nat 0`.

::: check chk:tstr-canonicity
1. Trong chứng minh của @thm:tstr-canonicity, chứng minh dùng việc môi trường không có tiên đề ở đâu?
2. Hạng thức `(λ(x : Nat). 3) (choice Nat (Nonempty.intro Nat 0))` chứa tiên đề `choice`. Nó có bằng một chữ số nào theo định nghĩa không?
:::
