---
title: Đơn tử trong chương trình
source: content/F6-category-theory/08-monads/07-mnd-programs.md
source_hash: "216b809b"
translator: agent
reviewed_by: ""
---

Moggi nhận ra rằng phạm trù Kleisli của một đơn tử là một mô hình của các chương trình có hiệu ứng [@moggi1991]. Một chương trình nhận đầu vào trong $X$ và có thể thất bại, lựa chọn, hoặc thay đổi một trạng thái là một cấu xạ $X \to T(Y)$. Chạy chương trình này sau chương trình khác là hợp thành Kleisli. Wadler biến ý tưởng này thành một phong cách lập trình hàm [@wadler1995].

## Chương trình như các cấu xạ Kleisli

Viết một cấu xạ Kleisli $k \colon X \to T(Y)$ như một chương trình, và một phần tử $m \in T(X)$ như một phép tính sinh ra các giá trị trong $X$. Các ngôn ngữ lập trình dùng phép toán bind, viết là $m \gg\!= k$:
$$ m \gg\!= k = \mu_Y(T(k)(m)) , \qquad \mathrm{return} = \eta . $$
Vậy $g \circ_T f$ gửi $x$ đến $f(x) \gg\!= g$. Các luật của phạm trù Kleisli trở thành ba quy tắc cho bind:
$$ \mathrm{return}(a) \gg\!= k = k(a) , \qquad m \gg\!= \mathrm{return} = m , \qquad (m \gg\!= k) \gg\!= h = m \gg\!= (x \mapsto k(x) \gg\!= h) . $$
Một chương trình theo phong cách này không bao giờ nhắc đến $\mu$. Ngược lại, bind và return xác định đơn tử: $T(f)(m) = m \gg\!= (\eta \circ f)$ và $\mu_X(M) = M \gg\!= 1_{T(X)}$. Sau đây là ba ví dụ.

1. *Maybe.* Một phép chia thất bại tại $0$ là một ánh xạ $\mathbb{N} \times \mathbb{N} \to \mathbb{N} + 1$. Bind dừng ở lần thất bại đầu tiên. Đây là @prop:mnd-maybe-partial trong ngôn ngữ của chương trình.
2. *Danh sách.* Một chương trình trả về mọi câu trả lời là một ánh xạ $X \to Y^\ast$. Bind chạy chương trình tiếp theo trên mỗi câu trả lời và ghép nối các kết quả.
3. *Trạng thái.* Cố định một tập $S$ các trạng thái. Một chương trình đọc và ghi một trạng thái là một ánh xạ $X \to (Y \times S)^S$. Phần tiếp theo mô tả đơn tử này.

## Đơn tử trạng thái

Theo @prop:adj-exponential, $- \times S$ là liên hợp trái của $(-)^S$ trên $\mathsf{Set}$. Theo @thm:mnd-from-adjunction, $T(X) = (X \times S)^S$ là một đơn tử. Đơn vị gửi $x$ đến hàm $s \mapsto (x, s)$, hàm này để trạng thái không đổi. Đối đơn vị tính giá trị của một hàm tại một trạng thái, nên $\mu_X$ gửi $p \colon S \to T(X) \times S$ đến hàm $s \mapsto p_1(s)(p_2(s))$: chạy $p$, rồi chạy chương trình nó trả về trên trạng thái mới. Gói `monad` viết đơn tử này bằng các hàm Go.

```go file=examples/F6/monad/monad.go region=state
// State is a program that reads a state of type S and returns a value of
// type A and a new state.
type State[S, A any] func(S) (A, S)

// Return is the unit: it returns a and keeps the state.
func Return[S, A any](a A) State[S, A] {
    return func(s S) (A, S) { return a, s }
}

// Bind runs p, then runs k on its value: the Kleisli composite.
func Bind[S, A, B any](p State[S, A], k func(A) State[S, B]) State[S, B] {
    return func(s S) (B, S) {
        a, s1 := p(s)
        return k(a)(s1)
    }
}

// Tick returns the counter and adds one to it.
func Tick() State[int, int] {
    return func(n int) (int, int) { return n, n + 1 }
}
```

Hàm `Label` đánh số các phần tử của một danh sách bằng `Tick`. Từ trạng thái $5$, nó gán nhãn danh sách $[a, b, c]$ thành $[5{:}a, 6{:}b, 7{:}c]$ và để lại trạng thái $8$. Phép thử kiểm tra điều này, và kiểm tra rằng hai lần tick từ $0$ trả về $1$ với trạng thái $2$.

Sau đây là ba đơn tử khác của lập trình. Đơn tử ghi $M \times -$ với một vị nhóm $M$ là ví dụ thứ ba sau @def:mnd-monad, và nó thu thập một nhật ký. Đơn tử đọc $X \mapsto X^R$ truyền một môi trường cố định $r \in R$ cho mỗi chương trình. Đơn tử tiếp nối (continuation) $X \mapsto R^{(R^X)}$ đến từ phép liên hợp giữa $R^{(-)} \colon \mathsf{Set} \to \mathsf{Set}^{\mathrm{op}}$ và hàm tử đối của nó.

## Đơn tử trong Lean {#sec:mnd-link-f4 link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Trong Lean, `Monad` là một [[type-class|lớp kiểu]] (F4, @def:cls-type-class) cho các hàm `m : Type → Type`. Nó có `pure`, chính là $\eta$, và `bind`, viết là `>>=`. Ký pháp `do` là một cách viết một chuỗi các bind: mỗi dòng `let x ← e` bind `e` vào phần còn lại của khối. `Option` là đơn tử maybe. `List` là đơn tử danh sách, và thể hiện `Monad` của nó nằm trong Mathlib, ở `Mathlib.Data.List.Monad`.

```lean
def safeDiv (a b : Nat) : Option Nat :=
  if b = 0 then none else some (a / b)

def twoSteps (a b c : Nat) : Option Nat := do
  let x ← safeDiv a b
  let y ← safeDiv x c
  pure (x + y)

example : twoSteps 100 5 2 = some 30 := rfl
example : twoSteps 100 0 2 = none := rfl
example : ([1, 2] >>= fun x => [x, 10 * x]) = [1, 10, 2, 20] := rfl
```

Đơn tử trạng thái là `StateM S`, với `get` và `set` để đọc và ghi trạng thái. Chương trình gán nhãn của gói Go trở thành như sau.

```lean
def tick : StateM Nat Nat := do
  let n ← get
  set (n + 1)
  pure n

def label : List String → StateM Nat (List (Nat × String))
  | [] => pure []
  | x :: xs => do
    let n ← tick
    let rest ← label xs
    pure ((n, x) :: rest)

example : (label ["a", "b", "c"]).run' 5 = [(5, "a"), (6, "b"), (7, "c")] := rfl
```

Lớp `Monad` không chứa các luật. Lớp `LawfulMonad` thêm chúng vào, và ba quy tắc cho bind là các định lý `pure_bind`, `bind_pure` và `bind_assoc`. Các [[instance|thể hiện]] cho `Option` và `List` được tìm bằng tìm kiếm thể hiện, thể hiện thứ hai sau `import Mathlib.Data.List.Monad`. Hợp thành Kleisli là toán tử `>=>`.

```lean
example {m : Type → Type} [Monad m] [LawfulMonad m] {α β γ : Type}
    (x : m α) (f : α → m β) (g : β → m γ) :
    (x >>= f >>= g) = (x >>= fun a => f a >>= g) :=
  bind_assoc x f g

example : (safeDiv 100 >=> fun x => safeDiv x 2) 5 = some 10 := rfl
```

Một `Monad` trong Lean là một đơn tử trên phạm trù các kiểu, ở dạng bind. Mathlib biến nó thành một đơn tử theo nghĩa của @def:mnd-monad bằng `CategoryTheory.ofTypeMonad`, và `kleisliCatEquivKleisli` đồng nhất hai phạm trù Kleisli.

::: check chk:mnd-programs
1. Viết $T(f)$ cho đơn tử danh sách theo bind và return, và tính nó với $f(x) = x + 1$ trên $[1, 2]$.
2. Với đơn tử trạng thái và $S = \mathbb{N}$, $\mathrm{Tick} \gg\!= (n \mapsto \mathrm{Tick})$ trả về gì từ trạng thái $3$, và trạng thái mới là gì?
3. Tính `twoSteps 7 2 0` trong đơn tử `Option` của Lean.
:::
