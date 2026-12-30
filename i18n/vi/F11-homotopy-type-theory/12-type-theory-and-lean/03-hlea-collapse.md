---
title: "Đường tròn trở thành gì"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/03-hlea-collapse.md
source_hash: "c14d145b"
translator: agent
reviewed_by: ""
---

Lean không có kiểu quy nạp bậc cao. Nhưng đường tròn có một tính chất phổ dụng (@thm:hits-circle-universal), và ta có thể hỏi về một kiểu của Lean có tính chất này. Một kiểu như vậy tồn tại, và nó là một điểm.

## Đường tròn

Cho $C$ là một kiểu trong `Type u` với một điểm $\mathrm{base}$ và một chứng minh $\mathrm{loop} : \mathrm{base} = \mathrm{base}$. Với một kiểu $B$ của `Type u`, xét ánh xạ

$$ \Phi_B : (C \to B) \to \{(b, p) \mid b : B,\ p : b = b\}, \qquad \Phi_B(f) := (f(\mathrm{base}), \mathrm{ap}_f(\mathrm{loop})) . $$

Ta nói rằng $C$ có *tính chất phổ dụng của đường tròn* nếu $\Phi_B$ là một song ánh với mọi $B$ trong `Type u`. Tính chất này có hai nửa. Việc $\Phi_B$ là toàn ánh nói rằng có một ánh xạ với các giá trị đã cho. Việc $\Phi_B$ là đơn ánh nói rằng có nhiều nhất một ánh xạ như vậy.

::: proposition prop:hlea-circle-collapse (Đường tròn của Lean là một điểm) {lean="none: part 1 is compiled in the text as circle_collapse; no tie in math3-lean yet"}
Trong Lean cho $C$, $\mathrm{base}$ và $\mathrm{loop}$ như trên.

1. Nếu $\Phi_C$ là đơn ánh, thì $x = \mathrm{base}$ với mọi $x : C$. Vậy điều này đúng khi $C$ có tính chất phổ dụng của đường tròn.
2. Nếu $x = \mathrm{base}$ với mọi $x : C$, thì $C$ có tính chất phổ dụng của đường tròn.
:::

::: proof
Phần 1. Áp dụng $\Phi_C$ cho ánh xạ đồng nhất của $C$ và cho ánh xạ hằng $k(x) := \mathrm{base}$. Cả hai giá trị đều có thành phần thứ nhất là $\mathrm{base}$. Các thành phần thứ hai là hai chứng minh của $\mathrm{base} = \mathrm{base}$, nên chúng bằng nhau theo @prop:hlea-sets. Do đó $\Phi_C(\mathrm{id}) = \Phi_C(k)$. Vì $\Phi_C$ là đơn ánh nên $\mathrm{id} = k$, và tại $x$ đẳng thức này nói rằng $x = \mathrm{base}$.

Phần 2. Cho $B$ là một kiểu và $(b, p)$ là một cặp với $p : b = b$. Ánh xạ hằng có giá trị $b$ được gửi tới $(b, q)$ với một $q : b = b$ nào đó, và $q = p$ theo @prop:hlea-sets. Vậy $\Phi_B$ là toàn ánh. Nếu $\Phi_B(f) = \Phi_B(g)$, thì $f(\mathrm{base}) = g(\mathrm{base})$. Mỗi $x : C$ bằng $\mathrm{base}$, nên $f(x) = g(x)$, và $f = g$ theo tính ngoại diên của hàm.
:::

@fig:hlea-collapse vẽ hai ánh xạ của phần 1. Lean kiểm tra phần này trong vài dòng. Giả thiết `univ` là toàn bộ tính chất phổ dụng, và chứng minh chỉ dùng nửa đơn ánh `.1` của nó, cho chính kiểu `C`.

```lean
theorem circle_collapse {C : Type u} (base : C) (loop : base = base)
    (univ : ∀ B : Type u, Function.Bijective
      fun f : C → B => (⟨f base, congrArg f loop⟩ : Σ' b : B, b = b))
    (x : C) : x = base := by
  have h : (id : C → C) = fun _ => base := (univ C).1 rfl
  exact congrFun h x
```

::: figure fig:hlea-collapse {fig=f11-hlea-collapse width=0.85}
Hai ánh xạ của chứng minh, từ $C$ tới $C$. Ánh xạ đồng nhất gửi vòng tới chính nó, và ánh xạ hằng gửi vòng tới $\mathrm{refl}$. Trong lý thuyết kiểu, hai vòng này của $S^1$ khác nhau, nên hai ánh xạ khác nhau. Trong Lean các vòng bằng nhau, nên các ánh xạ bằng nhau, và $C$ thu lại thành điểm của nó.
:::

Cùng hai ánh xạ đó tồn tại cho đường tròn $S^1$ của Chương 6, và ở đó chứng minh dừng lại. Ta có $\mathrm{ap}_{\mathrm{id}}(\mathrm{loop}) = \mathrm{loop}$ theo @prop:pths-ap-laws, và $\mathrm{ap}_k(\mathrm{loop}) = \mathrm{refl}$ vì $\mathrm{ap}$ của một ánh xạ hằng là $\mathrm{refl}$ tại mỗi đường, theo quy nạp đường. Các vòng $\mathrm{loop}$ và $\mathrm{refl}$ khác nhau theo @prop:hits-loop-nontrivial. Vậy hai giá trị của $\Phi$ khác nhau, và không có gì buộc $\mathrm{id}$ và $k$ phải trùng nhau.

## Phép treo

Phép treo $\Sigma A$ là một đối tích thớ với hai cực và một đường giữa chúng cho mỗi $a : A$ (@def:hits-suspension). Với các tập hợp, Lean có thể dán hai cực bằng một thương. Ta bắt đầu từ `Bool`, cho `false` quan hệ với `true` một lần cho mỗi `a : A`, và lấy thương của @def:lkern-quot.

```lean
inductive Merid (A : Type u) : Bool → Bool → Prop
  | merid (a : A) : Merid A false true

def Susp (A : Type u) := Quot (Merid A)
def Susp.N {A : Type u} : Susp A := Quot.mk _ false
def Susp.S {A : Type u} : Susp A := Quot.mk _ true
```

Kết quả sau đây trước hết cho thấy thương này xứng với tên gọi của nó, rồi tính nó.

::: proposition prop:hlea-suspension-collapse (Phép treo ở mức tập hợp) {lean="none: the case with an element is an exercise in Lean of this chapter; no tie in math3-lean yet"}
Trong Lean cho `A : Type u`, cho $T$ là `Susp A`, và cho $\mathrm{N}, \mathrm{S} : T$ là hai cực của nó.

1. Với mọi kiểu $B$, ánh xạ $t \mapsto (t(\mathrm{N}), t(\mathrm{S}))$ là một song ánh từ $T \to B$ tới tập các cặp $(n, s)$ trong $B \times B$ sao cho $n = s$ đúng với mỗi $a : A$.
2. Nếu $A$ có ít nhất một phần tử, thì mọi $x : T$ đều bằng $\mathrm{N}$.
3. Nếu $A$ không có phần tử nào, thì $\mathrm{N} \ne \mathrm{S}$, và mỗi $x : T$ là $\mathrm{N}$ hoặc $\mathrm{S}$. Vậy $T$ có đúng hai phần tử.
:::

::: proof
Phần 1. Với $a : A$, hàm tạo `merid a` cho `false` quan hệ với `true`, nên `Quot.sound` cho $\mathrm{N} = \mathrm{S}$ và do đó $t(\mathrm{N}) = t(\mathrm{S})$. Vậy ánh xạ nhận giá trị trong tập của phát biểu. Ngược lại, cho $(n, s)$ là một cặp như vậy. Cho $h$ gửi `false` tới $n$ và `true` tới $s$. Quan hệ chỉ có các trường hợp `merid a`, và với mỗi trường hợp đó $n = s$ đúng. Vậy $h$ tôn trọng quan hệ, và `Quot.lift` cho $t : T \to B$ với $t(\mathrm{N}) \equiv n$ và $t(\mathrm{S}) \equiv s$. Theo `Quot.ind`, mỗi phần tử của $T$ là lớp của `false` hoặc của `true`, tức là $\mathrm{N}$ hoặc $\mathrm{S}$. Vậy $t$ được xác định bởi hai giá trị của nó, theo tính ngoại diên của hàm.

Phần 2. Cho $a : A$ và $x : T$. Theo `Quot.ind`, $x$ là $\mathrm{N}$ hoặc $\mathrm{S}$. Trong trường hợp thứ hai $x = \mathrm{S} = \mathrm{N}$, theo `Quot.sound` tại `merid a`.

Phần 3. Lấy $B := \mathbf{2}$ và cặp $(0_{\mathbf{2}}, 1_{\mathbf{2}})$. Điều kiện của phần 1 đúng, vì không có $a : A$ nào. Vậy có $t : T \to \mathbf{2}$ với $t(\mathrm{N}) = 0_{\mathbf{2}}$ và $t(\mathrm{S}) = 1_{\mathbf{2}}$, và $\mathrm{N} \ne \mathrm{S}$. Phần còn lại là `Quot.ind`.
:::

Vậy `Susp Bool` có một phần tử, mặc dù $\Sigma \mathbf{2}$ là đường tròn (@thm:hits-circle-suspension). Nếu ta áp dụng `Susp` lặp đi lặp lại, mỗi lần ta đều được một phần tử, và mọi mặt cầu có số chiều dương đều mất. Thương giữ lại sự kiện rằng $\mathrm{N}$ và $\mathrm{S}$ được dán với nhau. Nó quên rằng chúng được dán bởi $a$ nào, còn đối tích thớ đồng luân giữ điều này dưới dạng các đường khác nhau $\mathrm{merid}(a)$.

Thương vẫn là công cụ đúng ở những chỗ ta muốn nói về các tập hợp. Nó có tính chất phổ dụng của đối tích thớ với các ánh xạ vào các tập hợp, và @exr:hlea-set-pushout chứng minh điều này với mỗi span.

::: check chk:hlea-collapse

1. `Susp Empty` có bao nhiêu phần tử? Trong Chương 6, $\Sigma \mathbf{0}$ là gì?
2. Quy tắc của @sec:hlea-sets được dùng ở dòng nào của chứng minh @prop:hlea-circle-collapse?
3. `Susp ℕ` có bằng `Susp Bool` không, sai khác một song ánh?
:::
