---
title: Các chiến lược
source: content/F7-type-theory/01-untyped-lambda/07-ulc-strategies.md
source_hash: "804cd3d9"
translator: agent
reviewed_by: ""
---

Một hạng thức có thể có nhiều redex. Một chiến lược chọn redex cho bước tiếp theo. Theo @thm:ulc-church-rosser, hai chiến lược đạt tới một dạng chuẩn tắc thì đạt tới cùng một dạng chuẩn tắc, nhưng một chiến lược có thể đạt tới nó trong khi một chiến lược khác chạy mãi mãi. Mục này so sánh hai chiến lược chính, và phát biểu định lý nói rằng một trong hai chiến lược luôn tìm ra dạng chuẩn tắc khi có một dạng chuẩn tắc.

## Thứ tự chuẩn tắc và thứ tự áp dụng

Các redex của một hạng thức được sắp theo vị trí ký hiệu đầu tiên của chúng, từ trái sang phải, như trong `Redexes`. Một redex là ngoài cùng nếu không redex nào khác chứa nó, và là trong cùng nếu nó không chứa redex nào khác.

::: algorithm alg:ulc-reduce (Thứ tự chuẩn tắc và thứ tự áp dụng)
Đầu vào: một hạng thức $M$, một chiến lược và một cận $n$ cho số bước. Đầu ra: các hạng thức của phép rút gọn, và hạng thức cuối có ở dạng chuẩn tắc hay không.

1. Nếu $M$ không có redex nào, dừng: $M$ ở dạng chuẩn tắc.
2. Trong thứ tự chuẩn tắc, chọn redex trái nhất. Nó là ngoài cùng, vì một redex chứa một redex khác bắt đầu ở bên trái redex đó. Trong thứ tự áp dụng, chọn redex trong cùng trái nhất.
3. Co redex đã chọn, và đi tới bước 1 với hạng thức mới, trừ khi đã làm xong $n$ bước.
:::

```go file=examples/F7/ulc/reduce.go region=reduce
// Reduce runs the strategy on m for at most limit steps. It gives the terms
// of the reduction, m first, and says whether the last one is in normal form.
func Reduce(s Strategy, m *Term, limit int) ([]*Term, bool) {
    trace := []*Term{m}
    for len(trace) <= limit {
        p, ok := Choose(s, m)
        if !ok {
            return trace, true
        }
        m = Contract(m, p)
        trace = append(trace, m)
    }
    return trace, Normal(m)
}

```

`ExampleReduce` chạy hai chiến lược trên hạng thức của @fig:ulc-opening. Thứ tự chuẩn tắc co redex ở gốc trước và sao chép đối số, nên nó cần ba bước. Thứ tự áp dụng rút gọn đối số trước, nên nó cần hai bước:

```text
0  (λx.xx)((λy.y)z)
1  (λy.y)z((λy.y)z)
2  z((λy.y)z)
3  zz
normal: true
0  (λx.xx)((λy.y)z)
1  (λx.xx)z
2  zz
normal: true
```

Nhưng thứ tự áp dụng cũng có thể chạy mãi mãi ở chỗ thứ tự chuẩn tắc dừng. Trong $(\lambda x.y)\,\Omega$, redex trái nhất là toàn bộ hạng thức, và redex trong cùng trái nhất là $\Omega$. Vậy `ExampleReduce_strategies` cho, với nhiều nhất ba bước,

```text
0  (λx.y)((λx.xx)(λx.xx))
1  y
normal: true
0  (λx.y)((λx.xx)(λx.xx))
1  (λx.y)((λx.xx)(λx.xx))
2  (λx.y)((λx.xx)(λx.xx))
3  (λx.y)((λx.xx)(λx.xx))
normal: false
```

@fig:ulc-strategies vẽ cả hai ví dụ trong các đồ thị rút gọn của chúng.

::: figure fig:ulc-strategies {fig=f7-ulc-strategies width=1.0}
Hai chiến lược trong hai đồ thị rút gọn. Trái, đồ thị của $(\lambda x.x x)((\lambda y.y)z)$: thứ tự chuẩn tắc đi ba bước tới $z z$ (nét liền), và thứ tự áp dụng đi hai bước (nét đứt). Phải, $(\lambda x.y)\,\Omega$: thứ tự chuẩn tắc đạt tới $y$ trong một bước, còn thứ tự áp dụng ở lại mãi mãi trên vòng tại $(\lambda x.y)\,\Omega$.
:::

Thứ tự áp dụng thất bại trên $(\lambda x.y)\,\Omega$ vì nó rút gọn một đối số mà sau đó hàm xóa đi. Thứ tự chuẩn tắc không bao giờ làm điều này: nó chỉ co một redex khi không redex nào ở bên trái nó có thể xóa hay sao chép nó. Đây là ý tưởng của định lý tiếp theo.

::: theorem thm:ulc-normalization (Chuẩn hóa)
Nếu $M$ có một dạng chuẩn tắc $N$, thì phép rút gọn của $M$ theo thứ tự chuẩn tắc là hữu hạn và kết thúc tại $N$.
:::

Ta không chứng minh định lý này ở đây. Chứng minh thông thường đi qua định lý tiêu chuẩn hóa của Curry [@curry1958]: nếu $M \twoheadrightarrow_\beta N$, thì có một phép rút gọn từ $M$ tới $N$ làm việc từ trái sang phải: sau mỗi bước, không bước nào về sau co một bản sao của một redex nằm bên trái redex của bước đó. Takahashi đưa ra một chứng minh ngắn của cả hai định lý bằng phép rút gọn song song [@takahashi1995], và Barendregt đưa ra các chứng minh cổ điển [@barendregt1984, Chapters 11 and 13]. Theo @prop:ulc-unique-normal-form, điểm cuối của phép rút gọn là dạng chuẩn tắc $N$ của $M$; định lý thêm vào rằng thứ tự chuẩn tắc đạt tới nó.

## Hai mươi hạng thức

`ExampleReduce_twenty` chạy cả hai chiến lược trên hai mươi hạng thức, với nhiều nhất $50$ bước. Bảng cho số bước của thứ tự chuẩn tắc (NO) và của thứ tự áp dụng (AO), với một gạch ngang khi không có dạng chuẩn tắc trong vòng $50$ bước, và dạng chuẩn tắc. Ở đây $B = \lambda x.\lambda y.\lambda z.x(y z)$ và $Y = \lambda f.(\lambda x.f(x x))(\lambda x.f(x x))$, với $I$, $K$ và $S$ như trong @sec:ulc-beta-eta.

| | Hạng thức | NO | AO | Dạng chuẩn tắc |
|---|---|---|---|---|
| 1 | $(\lambda x.x x)((\lambda y.y)z)$ | 3 | 2 | $z z$ |
| 2 | $(\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$ | 4 | 3 | $w w$ |
| 3 | $(\lambda x.y)\,\Omega$ | 1 | - | $y$ |
| 4 | $\Omega$ | - | - | - |
| 5 | $S K K$ | 4 | 4 | $\lambda z.z$ |
| 6 | $K I \Omega$ | 2 | - | $\lambda x.x$ |
| 7 | $(\lambda x.\lambda y.x)a b$ | 2 | 2 | $a$ |
| 8 | $\lambda x.(\lambda y.y)x$ | 1 | 1 | $\lambda x.x$ |
| 9 | $(\lambda f.\lambda x.f(f x))(\lambda f.\lambda x.f(f x))$ | 6 | 5 | $\lambda x.\lambda x'.x(x(x(x x')))$ |
| 10 | $(\lambda x.x x x)(\lambda x.x x x)$ | - | - | - |
| 11 | $\lambda z.(\lambda x.\lambda y.x)z$ | 1 | 1 | $\lambda z.\lambda y.z$ |
| 12 | $(\lambda x.\lambda y.x y)y$ | 1 | 1 | $\lambda y'.y y'$ |
| 13 | $(\lambda x.x x)(\lambda y.(\lambda z.z)y)$ | 4 | 3 | $\lambda y.y$ |
| 14 | $S I I a$ | 5 | 5 | $a a$ |
| 15 | $B f g x$ | 3 | 3 | $f(g x)$ |
| 16 | $Y f$ | - | - | - |
| 17 | $(\lambda x.\lambda y.y x)a(\lambda z.z)$ | 3 | 3 | $a$ |
| 18 | $(\lambda x.\lambda y.y)\,\Omega$ | 1 | - | $\lambda y.y$ |
| 19 | $(\lambda n.\lambda f.\lambda x.f(n f x))(\lambda f.\lambda x.f x)$ | 3 | 3 | $\lambda f.\lambda x.f(f x)$ |
| 20 | $(\lambda x.x x)(\lambda x.\lambda y.y)$ | 2 | 2 | $\lambda y.y$ |

Ba quy luật hiện ra trong bảng. Ở chỗ cả hai chiến lược đều dừng, chúng cho cùng một dạng chuẩn tắc, như @prop:ulc-unique-normal-form nói. Ở chỗ thứ tự áp dụng dừng, thứ tự chuẩn tắc cũng dừng, như @thm:ulc-normalization nói, và nó có thể cần nhiều bước hơn (các hàng 1, 2, 9 và 13), vì nó sao chép các đối số chưa được rút gọn. Và ở các hàng 3, 6 và 18, thứ tự áp dụng chạy mãi mãi trên một đối số mà hàm xóa đi. Hàng 12 cho thấy một phép đổi tên: $y$ tự do của đối số đi vào dưới $\lambda y$, nên phép thế đổi tên biến ràng buộc thành $y'$. @exr:ulc-twenty yêu cầu tính tay một số con số này.

## Chiến lược trong các ngôn ngữ lập trình

Một ngôn ngữ lập trình cố định một chiến lược, và nó không rút gọn bên dưới một $\lambda$: một hàm là một giá trị, và thân của nó chỉ chạy khi hàm được gọi. Gọi theo giá trị rút gọn đối số về một giá trị trước khi gọi, giống thứ tự áp dụng; phần lớn các ngôn ngữ làm việc theo cách này, và mã mà Lean biên dịch cũng vậy. Gọi theo tên truyền đối số chưa được rút gọn, giống thứ tự chuẩn tắc. Haskell dùng gọi theo nhu cầu, tức là gọi theo tên nhưng các bản sao của một đối số dùng chung một phép rút gọn, để đối số được rút gọn nhiều nhất một lần.

Nhân kiểm tra của Lean và các tactic của nó cũng rút gọn các hạng thức. Một hạng thức ở dạng chuẩn tắc đầu yếu nếu nó là một phép λ-trừu tượng hóa, hoặc nó có dạng $x M_1 \dots M_n$ với một biến $x$ và $n \ge 0$. Hàm `whnf` của Lean dừng tại một hạng thức như vậy, và không rút gọn bên trong một λ hay bên trong các đối số. Lệnh `#reduce` rút gọn về dạng chuẩn tắc đầy đủ.

```lean
import Lean
#reduce fun (f : Nat → Nat) (x : Nat) => (fun (g : Nat → Nat) => g (g x)) f

open Lean Elab Term Meta in
#eval show TermElabM Unit from do
  let e ← elabTerm (← `(fun (f : Nat → Nat) => (fun (g : Nat → Nat) (x : Nat) => g (g x)) f)) none
  let e ← instantiateMVars e
  logInfo m!"whnf: {← whnf e}"
  logInfo m!"reduce: {← reduce e}"
  let a ← elabTerm (← `((fun (g : Nat → Nat) (x : Nat) => g (g x)) (fun n => n + 1))) none
  let a ← instantiateMVars a
  logInfo m!"whnf: {← whnf a}"
```

```text
fun f x => f (f x)
whnf: fun f => (fun g x => g (g x)) f
reduce: fun f x => f (f x)
whnf: fun x => (fun n => n + 1) ((fun n => n + 1) x)
```

`whnf` thứ nhất không thay đổi gì, vì hạng thức đã là một phép λ-trừu tượng hóa. `whnf` thứ hai co redex ở đầu, được một phép λ-trừu tượng hóa, và dừng, với hai redex còn lại bên trong.

::: check chk:ulc-strategies
1. Hãy rút gọn $K I \Omega$ theo thứ tự chuẩn tắc, và cho biết thứ tự áp dụng làm gì.
2. Hãy viết bốn bước của thứ tự chuẩn tắc trên $(\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$.
3. $\lambda x.(\lambda y.y)x$ có ở dạng chuẩn tắc đầu yếu không? Còn $(\lambda y.y)(\lambda x.x)$ thì sao?
:::
