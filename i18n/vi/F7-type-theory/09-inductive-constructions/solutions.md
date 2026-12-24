---
title: Lời giải
source: content/F7-type-theory/09-inductive-constructions/solutions.md
source_hash: "97f72ec5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cic-rules
1. $\mathrm{Prop}$ có kiểu $\mathrm{Sort}\,1$ và $A : \mathrm{Prop}$ có loại $\mathrm{Sort}\,0$, nên $\Pi A{:}\mathrm{Prop}.\,A$ có loại $\mathrm{Sort}\,(\mathrm{imax}(1, 0)) = \mathrm{Prop}$. $\mathrm{Type}$ có kiểu $\mathrm{Sort}\,2$ và $A : \mathrm{Type}$ có loại $\mathrm{Sort}\,1$, nên $\Pi A{:}\mathrm{Type}.\,A$ có loại $\mathrm{Sort}\,(\mathrm{imax}(2, 1)) = \mathrm{Type}\,1$.
2. Một bước δ mở $\mathrm{add}$, hai bước β cho $\mathrm{Nat.rec}\,(\lambda \_.\,\mathrm{Nat})\,2\,(\lambda (k\,\mathit{ih} : \mathrm{Nat}).\,\mathrm{Nat.succ}\,\mathit{ih})\,0$, và một bước ι cho $2$.
:::

::: answer chk:cic-inductives
1. Có. $W\,\alpha : \mathrm{Type}\,1 = \mathrm{Sort}\,2$, nên $\ell = 2$. Kiểu đối số $\alpha \to \mathrm{Type}$ có loại $\mathrm{Sort}\,(\mathrm{imax}(1, 2)) = \mathrm{Sort}\,2$, và $2 \le 2$, nên điều kiện 5 thỏa. Các điều kiện khác thỏa vì $W$ không xuất hiện trong đối số.
2. `RoseList.nil : RoseList` và `RoseList.cons : Rose → RoseList → RoseList`, tức các hàm tạo của `List` với tham số đặt bằng `Rose` và `List Rose` được thay bằng `RoseList`.
:::

::: answer chk:cic-kernel
1. `δ double, β, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec, β, β, ι Nat.rec`. Một bước δ và một bước β cho `Nat.add 2 2`. Vì `4` là một hàm tạo, nhân mở `Nat.add`, và ba vòng β, β và ι đưa hàm đệ quy nguyên thủy đi qua $2 = \mathrm{Nat.succ}\,(\mathrm{Nat.succ}\,0)$, bước ι cuối cùng nằm ở phép so sánh bên trong giữa các đối số.
2. Các đối số chuyển đổi được làm cho hai vế chuyển đổi được mà không cần mở định nghĩa nào, và phép thử này thường ngắn hơn nhiều so với phép tính. Nếu nó thất bại, nhân vẫn mở định nghĩa, nên không đáp án nào bị mất.
:::

## Lời giải

::: solution exr:cic-which-rule
1. Quy tắc const cho $\mathrm{Nat.succ} : \mathrm{Nat} \to \mathrm{Nat}$ và $\mathrm{Nat.zero} : \mathrm{Nat}$, và quy tắc app tại gốc cho $\mathrm{Nat.succ}\,\mathrm{Nat.zero} : \mathrm{Nat}$.
2. Quy tắc var cho $x : \mathrm{Nat}$ trong ngữ cảnh $x : \mathrm{Nat}$. Với tiền đề thứ hai của λ, quy tắc Π áp dụng cho const đối với `Nat` hai lần, với mức $\mathrm{imax}(1, 1) = 1$, cho $\mathrm{Nat} \to \mathrm{Nat} : \mathrm{Type}$. Quy tắc λ tại gốc cho $\lambda x{:}\mathrm{Nat}.\,x : \mathrm{Nat} \to \mathrm{Nat}$.
3. Quy tắc sort cho $\mathrm{Prop} : \mathrm{Sort}\,1$, và quy tắc var cho $A : \mathrm{Prop}$ trong ngữ cảnh $A : \mathrm{Prop}$. Quy tắc Π tại gốc cho mức $\mathrm{imax}(1, 0) = 0$, nên kiểu là $\mathrm{Prop}$.
:::

::: solution exr:cic-delta-step
Bước δ là $\mathrm{double} \to_\delta \lambda (n : \mathrm{Nat}).\,\mathrm{Nat.add}\,n\,n$. Khi đó $\mathrm{double}\,1$ đi qua δ và β tới $\mathrm{Nat.add}\,1\,1$, qua δ và hai bước β tới $\mathrm{Nat.rec}\,M\,1\,S\,1$ với $M = \lambda \_.\,\mathrm{Nat}$ và $S = \lambda (k\,\mathit{ih} : \mathrm{Nat}).\,\mathrm{Nat.succ}\,\mathit{ih}$, qua một bước ι tới $S\,0\,(\mathrm{Nat.rec}\,M\,1\,S\,0)$, và qua hai bước β tới
$$ \mathrm{Nat.succ}\,(\mathrm{Nat.rec}\,M\,1\,S\,0), $$
một dạng chuẩn tắc đầu yếu, vì đầu của nó là một hàm tạo. Thêm một bước ι bên trong cho $\mathrm{Nat.succ}\,1 = 2$. `cic -conv 'double 1' -with 2` in ra `true` và các bước `δ double, β, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec`: phép thử so $\mathrm{Nat.succ}\,(\ldots)$ với $\mathrm{Nat.succ}\,1$ qua các đối số của chúng, và bước cuối rút gọn đối số.
:::

::: solution exr:cic-is-nested
1. Lồng, vì `List Tm` có `Tm` làm tham số của `List`. Nó chấp nhận được: phép dịch thay `List Tm` bằng một kiểu có các hàm tạo `nil` và `cons : Tm → L → L`, và hai kiểu đều dương ngặt.
2. Không lồng. Đây là một khai báo thông thường, và `T` dương ngặt trong `Nat → T`.
3. Không lồng, vì `List Nat` không chứa `T`. Đây là một khai báo thông thường.
4. Lồng, với `Option T`. Nó chấp nhận được, vì `Option` chỉ dùng tham số của nó trong đối số của `some`.
5. Lồng theo @def:cic-nested, vì kiểu đối số chứa `List T`. Nó không chấp nhận được: sau phép dịch, `mk` có đối số `L → Nat`, trong đó `L` xuất hiện bên trái một mũi tên, nên khai báo tương hỗ vi phạm điều kiện 4.
:::

::: solution exr:cic-universe-check
1. Có. $\mathrm{Box} : \mathrm{Type}\,1 = \mathrm{Sort}\,2$, và kiểu đối số `Type` có loại $\mathrm{Sort}\,2$.
2. Có. $P$ nằm trong `Prop`, nơi điều kiện 5 không áp dụng. Khi đó `P.rec` chỉ có động cơ vào `Prop`.
3. Không. $S : \mathrm{Type} = \mathrm{Sort}\,1$, và kiểu đối số `Type` của $\alpha$ có loại $\mathrm{Sort}\,2$. Đối số thứ hai, có kiểu $\alpha$, có loại $\mathrm{Sort}\,1$ và không phải là vấn đề.
4. Có. Tham số không bị kiểm tra, và kiểu đối số $\alpha$ có loại $\mathrm{Type}\,1 = \mathrm{Sort}\,2 \le 2$.
:::

::: solution exr:cic-even-odd
Trong Lean 4.36.0:

```lean
inductive EO : Bool → Nat → Prop
  | zero : EO true 0
  | esucc : (n : Nat) → EO false n → EO true (n + 1)
  | osucc : (n : Nat) → EO true n → EO false (n + 1)

def Ev (n : Nat) : Prop := EO true n
def Od (n : Nat) : Prop := EO false n
example : Ev 2 := EO.esucc 1 (EO.osucc 0 EO.zero)
```

`#check @EO.rec` in ra

```text
@EO.rec : ∀ {motive : (a : Bool) → (a_1 : Nat) → EO a a_1 → Prop},
  motive true 0 EO.zero →
    (∀ (n : Nat) (a : EO false n), motive false n a → motive true (n + 1) ⋯) →
      (∀ (n : Nat) (a : EO true n), motive true n a → motive false (n + 1) ⋯) →
        ∀ {a : Bool} {a_1 : Nat} (t : EO a a_1), motive a a_1 t
```

Động cơ duy nhất nhận chỉ số Boole trước. Giá trị của nó tại `true` là `motive_1` của `Even.rec`, và giá trị tại `false` là `motive_2`. Như trong chứng minh của @prop:cic-mutual, động cơ của hàm đệ quy nguyên thủy của họ kiểu `EO` được định nghĩa từ hai động cơ ấy bằng `Bool.rec` trên chỉ số thứ nhất.
:::

::: solution exr:cic-rose-rec
Với các tiền đề phụ theo thứ tự mà Lean in ra:

```lean
noncomputable def Rose.size : Rose → Nat :=
  @Rose.rec (fun _ => Nat) (fun _ => Nat) (fun _ s => s + 1) 0 (fun _ _ a b => a + b)

example : Rose.size (Rose.node [Rose.node [], Rose.node []]) = 3 := rfl
```

Viết $R_1$ cho hàm đệ quy nguyên thủy tại `Rose` và $R_2$ cho hàm đi kèm của nó tại `List Rose`. Khi đó $R_1\,(\mathrm{node}\,l) \to_\iota R_2\,l + 1$, $R_2\,[\,] \to_\iota 0$ và $R_2\,(h :: t) \to_\iota R_1\,h + R_2\,t$. Vậy $R_1\,(\mathrm{node}\,[\,]) \to 0 + 1 = 1$, và
$$ R_1\,(\mathrm{node}\,[a, b]) \to R_2\,[a, b] + 1 \to R_1\,a + R_2\,[b] + 1 \to 1 + (1 + 0) + 1 = 3. $$
Lean 4.36.0 chấp nhận chứng minh bằng `rfl`. Định nghĩa là `noncomputable` vì trình biên dịch của Lean không biên dịch các hàm đệ quy nguyên thủy.
:::

::: solution exr:cic-four-reductions
Các quy tắc const và app cho $\mathrm{Eq.refl}\,(\mathrm{Nat} \to \mathrm{Nat})\,\mathrm{Nat.succ} : \mathrm{Eq}\,(\mathrm{Nat} \to \mathrm{Nat})\,\mathrm{Nat.succ}\,\mathrm{Nat.succ}$. Quy tắc chuyển đổi thay đổi đối số cuối. Viết $M$ và $S$ như trong @exr:cic-delta-step. Khi đó:

1. η: $\mathrm{Nat.succ} \equiv \lambda x{:}\mathrm{Nat}.\,\mathrm{Nat.succ}\,x$, nên chỉ cần chứng tỏ $\mathrm{Nat.succ}\,x \equiv \mathrm{Nat.add}\,x\,1$ với một biến $x$;
2. δ: $\mathrm{Nat.add}\,x\,1 \to_\delta (\lambda (n\,m : \mathrm{Nat}).\,\ldots)\,x\,1$;
3. β, β: kết quả là $\mathrm{Nat.rec}\,M\,x\,S\,1$;
4. ι: $\mathrm{Nat.rec}\,M\,x\,S\,(\mathrm{Nat.succ}\,0) \to_\iota S\,0\,(\mathrm{Nat.rec}\,M\,x\,S\,0)$;
5. β, β: kết quả là $\mathrm{Nat.succ}\,(\mathrm{Nat.rec}\,M\,x\,S\,0)$;
6. ι, trên đối số: $\mathrm{Nat.rec}\,M\,x\,S\,0 \to_\iota x$.

Cả bốn loại đều xuất hiện. @alg:cic-defeq dùng η trước, khi nó gặp một λ-hạng thức đối diện `Nat.succ`, rồi mở `Nat.add` và tính. Nhân in ra `η, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec`.
:::

::: solution exr:cic-guard-fail
1. Nó qua được. Mẫu `S (S k)` là một `match` trên `n` rồi một `match` trên phần của nó, và `k` được gắn với đối số đệ quy của `match` thứ hai, nên nó nhỏ hơn `n` về mặt cấu trúc.
2. Nó thất bại: đối số `pred (S k)` của lời gọi là một phép áp dụng của `pred`, không phải một biến được gắn trong một nhánh. Thế nhưng $\mathrm{pred}\,(S\,k) \twoheadrightarrow k$, và `f n` dừng trên mọi đầu vào, sau $n$ lời gọi, với giá trị 0. Điều kiện canh của @def:cic-guard là một phép thử trên cú pháp, nên nó từ chối điểm bất động này, và nó chấp nhận cùng hàm ấy khi viết với `f k`.
3. Nó qua được. Đối số đệ quy là đối số thứ nhất, theo `{struct n}`, và lời gọi `g k (S m)` có `k`, được gắn trong nhánh `S k` của `match` trên `n`. Đối số thứ hai có thể lớn lên.
4. Nó thất bại: đối số của lời gọi chính là `n`, không phải một phần của nó. Điểm bất động này sẽ không dừng.
:::

::: solution exr:cic-imax
1. $\mathrm{Type} : \mathrm{Sort}\,2$, và $A \to A : \mathrm{Sort}\,(\mathrm{imax}(1, 1)) = \mathrm{Sort}\,1$, nên loại là $\mathrm{Sort}\,(\mathrm{imax}(2, 1)) = \mathrm{Type}\,1$.
2. $\mathrm{Prop} : \mathrm{Sort}\,1$, và $P \to P : \mathrm{Sort}\,(\mathrm{imax}(0, 0)) = \mathrm{Prop}$, nên loại là $\mathrm{Sort}\,(\mathrm{imax}(1, 0)) = \mathrm{Prop}$.
3. $\mathrm{Nat} : \mathrm{Sort}\,1$ và thân là một mệnh đề, nên loại là $\mathrm{Sort}\,(\mathrm{imax}(1, 0)) = \mathrm{Prop}$.
4. $\mathrm{Nat} : \mathrm{Sort}\,1$ và $\mathrm{Prop} : \mathrm{Sort}\,1$, nên loại là $\mathrm{Sort}\,1 = \mathrm{Type}$.
5. $\mathrm{Type}\,1 : \mathrm{Sort}\,3$, và $\alpha \to \mathrm{Prop} : \mathrm{Sort}\,(\mathrm{imax}(2, 1)) = \mathrm{Sort}\,2$, nên loại là $\mathrm{Sort}\,3 = \mathrm{Type}\,2$.

Với $\max$, các mục 2 và 3 thay đổi: chúng có loại $\mathrm{Sort}\,1 = \mathrm{Type}$, và `Prop` không còn phi vị từ nữa. Các mục 1, 4 và 5 có thân ở một mức trên 0, nơi $\mathrm{imax}$ và $\max$ trùng nhau.
:::

::: solution exr:cic-lazy-delta
`Nat.add` có độ cao 1, `double` có độ cao 2, vì giá trị của nó dùng `Nat.add`, và `quad` có độ cao 3. Trên $\mathrm{quad}\,1 \equiv \mathrm{double}\,(\mathrm{double}\,1)$ hai đầu là hai định nghĩa khác nhau, và `quad` cao hơn. Nhân mở nó và đi một bước β, và hai vế khi đó bằng nhau. Các bước là `δ quad, β`. Trên $\mathrm{double}\,(\mathrm{double}\,1) \equiv \mathrm{Nat.add}\,(\mathrm{double}\,1)\,(\mathrm{double}\,1)$, nhân mở `double` ở đầu vế trái, có độ cao 2, và đi một bước β, cho ra vế phải: `δ double, β`. Nhân của chương, khi thêm `quad`, in ra các bước này.

Trên $\mathrm{quad}\,1 \equiv 4$ vế phải là một hàm tạo, nên nhân phải tính vế trái, và không có hai phép áp dụng nào của cùng một định nghĩa để so sánh.
:::

::: solution exr:cic-compute
Hãy khai báo `Vec` và `TF` trong Lean với các hàm tạo của chương. Lean 4.36.0 in ra các hàm đệ quy nguyên thủy của `cic -env`, sai khác ở những điểm sau:

1. Lean có một biến vũ trụ, `Nat.rec.{u}` với động cơ vào `Sort u`, trong khi nhân của chương in ra một mức, `Nat.rec.{1}` với động cơ vào `Type`. `List` nhận `α : Type u` trong Lean.
2. Lean làm cho các tham số, động cơ và các chỉ số thành ẩn, và đặt tên mỗi tiền đề phụ theo hàm tạo của nó, như `(zero : motive Nat.zero)`.
3. Lean in `Nat.zero` và `n.succ` ở chỗ nhân in `0` và `Nat.succ n`, và in `[]` cho `List.nil α`.
4. `Eq.rec.{u, u_1}` của Lean nhận `α : Sort u_1`, và động cơ của nó rơi vào `Sort u`: `Eq` khử vào mọi loại, và `#print` nói rằng nó hỗ trợ phép rút gọn kiểu K. Nhân của chương cho `Eq.rec` một động cơ chỉ vào `Prop`.

Trong các khai báo bị từ chối, Lean từ chối `D` với thông báo rằng `D.lam` có một lần xuất hiện không dương, từ chối `Big` với thông báo về vũ trụ của @sec:cic-inductives, và từ chối `V` vì tham số `α` không cố định. Nó chấp nhận `Rose`, nhờ phép dịch của @thm:cic-nested-reduction.
:::

::: solution exr:cic-lean
`#print Nat.rec` cho `recursor Nat.rec.{u} {motive : Nat → Sort u} (zero : motive Nat.zero) (succ : (n : Nat) → motive n → motive n.succ) (t : Nat) : motive t`, với các quy tắc `Nat.rec zero succ Nat.zero ==> zero` và `Nat.rec zero succ n.succ ==> succ n (Nat.rec zero succ n)`. `#check @Nat.add` cho `Nat.add : Nat → Nat → Nat`.

```lean
example (n : Nat) : Nat.add n 0 = n := rfl

theorem zero_add2 (n : Nat) : Nat.add 0 n = n :=
  Nat.rec (motive := fun m => Nat.add 0 m = m) rfl (fun _ ih => congrArg Nat.succ ih) n
```

`Nat.add` đệ quy trên đối số thứ hai. Với `0` ở đó, hàm đệ quy nguyên thủy gặp một hàm tạo và tính, nên cả hai vế rút gọn về `n`. Với biến `n` ở đó, hàm đệ quy nguyên thủy bị kẹt, như trong @prop:cic-nat-add, và hai vế là hai dạng chuẩn tắc khác nhau. Trường hợp `Nat.succ k` đúng vì `Nat.add 0 (Nat.succ k)` rút gọn về `Nat.succ (Nat.add 0 k)`.
:::

::: solution exr:cic-vec-iota
Viết $M$ cho động cơ, có kiểu $\Pi (a : \mathrm{Nat}).\,\mathrm{Vec}\,\alpha\,a \to \mathrm{Type}$, $z : M\,0\,(\mathrm{Vec.nil}\,\alpha)$, và
$$ s : \Pi (a : \alpha).\,\Pi (n : \mathrm{Nat}).\,\Pi (v : \mathrm{Vec}\,\alpha\,n).\,M\,n\,v \to M\,(\mathrm{Nat.succ}\,n)\,(\mathrm{Vec.cons}\,\alpha\,a\,n\,v). $$
Cho $i : \mathrm{Nat}$ là đối số chỉ số, và cho $\mathrm{Vec.cons}\,\alpha\,a\,n\,v : \mathrm{Vec}\,\alpha\,i$. Bổ đề sinh (generation) cho $\mathrm{Vec}\,\alpha\,(\mathrm{Nat.succ}\,n) \equiv \mathrm{Vec}\,\alpha\,i$, nên $i \equiv \mathrm{Nat.succ}\,n$ theo phần 1 của @thm:cic-confluence. Vế trái $\mathrm{Vec.rec}\,\alpha\,M\,z\,s\,i\,(\mathrm{Vec.cons}\,\alpha\,a\,n\,v)$ có kiểu $M\,i\,(\mathrm{Vec.cons}\,\alpha\,a\,n\,v)$. Bước ι cho
$$ s\,a\,n\,v\,(\mathrm{Vec.rec}\,\alpha\,M\,z\,s\,n\,v). $$
Ở đây $\mathrm{Vec.rec}\,\alpha\,M\,z\,s\,n\,v : M\,n\,v$, đó là kiểu của đối số thứ tư của $s$, nên vế phải có kiểu $M\,(\mathrm{Nat.succ}\,n)\,(\mathrm{Vec.cons}\,\alpha\,a\,n\,v)$. Vì $i \equiv \mathrm{Nat.succ}\,n$, tính tương đẳng làm cho nó chuyển đổi được với kiểu của vế trái.
:::

::: solution exr:cic-defeq-ends
Gọi $\succ^+$ là bao đóng bắc cầu của $\succ$, và sắp thứ tự các cặp bởi $(a, b) > (a', b')$ khi $a \succ^+ a'$ hoặc $a = a'$, và $b \succ^+ b'$ hoặc $b = b'$, và hai cặp khác nhau. Vì $a$ và $b$ chuẩn hóa mạnh, các rút gọn và các phần của chúng cũng vậy, và một dãy giảm từ $(a, b)$ cho một dãy giảm từ $a$ hoặc từ $b$, nên nó hữu hạn. Ta chứng tỏ rằng mỗi lời gọi của @alg:cic-defeq trên $(a, b)$ chỉ thực hiện hữu hạn lời gọi và vòng lặp, mỗi cái trên một cặp nhỏ hơn, từ đó chứng minh bằng quy nạp theo thứ tự này rằng lời gọi dừng.

Bước 2 dừng, vì nó đi các bước của $\to$ từ một hạng thức chuẩn hóa mạnh. Mỗi lượt của bước 3 có mở định nghĩa thay $a$, hoặc $b$, hoặc cả hai, bằng một hạng thức đạt được sau một hay nhiều bước của $\to$, hạng thức này nhỏ hơn. Khi hai đầu là cùng một định nghĩa, phép thử các đối số gọi thuật toán trên các cặp phần thực sự của $a$ và $b$, chúng nhỏ hơn, và có hữu hạn cặp như vậy. Bước 4 so các phần của các dạng chuẩn tắc đầu yếu $a^*$ và $b^*$, với $a \twoheadrightarrow a^*$ và $b \twoheadrightarrow b^*$. Một phần của $a^*$ nhỏ hơn $a$, vì $a \twoheadrightarrow a^*$ rồi tiếp theo là một bước lấy phần thực sự. Thân của các λ-hạng thức và các kiểu Π được so sau khi đổi tên biến bị buộc, việc này giữ nguyên tính chuẩn hóa mạnh và thứ tự. Khi không có η, không có lời gọi nào khác phát sinh.
:::

::: solution exr:cic-nested-twice
Khai báo tương hỗ là
```text
T'  | node' : L2 → T'
L1  | nil1 : L1 | cons1 : T' → L1 → L1
L2  | nil2 : L2 | cons2 : L1 → L2 → L2
```
và ba kiểu xuất hiện trong nhau, nên chúng tạo thành một khối tương hỗ. Định nghĩa $\varphi_1$ và $\varphi_2$ bằng hàm đệ quy nguyên thủy tương hỗ, và các nghịch đảo bằng `List.rec`:
$$ \varphi_1\,\mathrm{nil1} = [\,], \quad \varphi_1\,(\mathrm{cons1}\,t\,l) = t :: \varphi_1\,l, \qquad \varphi_2\,\mathrm{nil2} = [\,], \quad \varphi_2\,(\mathrm{cons2}\,l\,r) = \varphi_1\,l :: \varphi_2\,r, $$
$$ \psi_1\,[\,] = \mathrm{nil1}, \quad \psi_1\,(t :: l) = \mathrm{cons1}\,t\,(\psi_1\,l), \qquad \psi_2\,[\,] = \mathrm{nil2}, \quad \psi_2\,(l :: r) = \mathrm{cons2}\,(\psi_1\,l)\,(\psi_2\,r). $$
Với $\psi_2\,(\varphi_2\,x) = x$, dùng hàm đệ quy nguyên thủy tương hỗ vào `Prop` với các động cơ $\lambda l.\,\psi_1\,(\varphi_1\,l) = l$ tại `L1`, $\lambda r.\,\psi_2\,(\varphi_2\,r) = r$ tại `L2`, và mệnh đề đúng tại `T'`. Các trường hợp `nil1` và `nil2` đúng nhờ chuyển đổi. Trong trường hợp `cons1 t l`, các bước ι cho $\psi_1\,(\varphi_1\,(\mathrm{cons1}\,t\,l)) \equiv \mathrm{cons1}\,t\,(\psi_1\,(\varphi_1\,l))$, và giả thiết tại $l$ cho $\mathrm{cons1}\,t\,l$. Trong trường hợp `cons2 l r`, $\psi_2\,(\varphi_2\,(\mathrm{cons2}\,l\,r)) \equiv \mathrm{cons2}\,(\psi_1\,(\varphi_1\,l))\,(\psi_2\,(\varphi_2\,r))$, và các giả thiết tại $l$ và tại $r$ cho $\mathrm{cons2}\,l\,r$. Đẳng thức tại `L2` cần đẳng thức tại `L1`, đó là lý do hai mức lồng được chứng minh cùng nhau. Khi đó `node : List (List T') → T'` chính là `node'` sau $\psi_2$.
:::

::: solution exr:cic-kernel-complete
Gọi các kiểu dựng từ `Nat` và $\to$ là kiểu đơn. Một kiểu đơn không có redex nào và không có hằng nào ngoài `Nat`. Vậy theo phần 1 của @thm:cic-confluence, hai kiểu đơn chuyển đổi được với nhau đúng khi chúng bằng nhau, và bước 1 của @alg:cic-defeq trả lời có trên chúng. Cho $\Gamma$ gán các kiểu đơn cho các biến của nó.

Ta chứng tỏ bằng quy nạp theo $t$ rằng nếu $t$ có một kiểu trong $\Gamma$, thì nhân trả về một kiểu đơn $A'$ với $\mathcal{E}; \Gamma \vdash t : A'$. Một biến nhận kiểu của nó trong $\Gamma$, `Nat.zero` nhận `Nat`, và `Nat.succ` nhận $\mathrm{Nat} \to \mathrm{Nat}$. Với $\lambda x{:}A_0.b$, nhân tìm loại của $A_0$ bằng const và Π, và một kiểu đơn $B$ của $b$ theo giả thiết quy nạp, rồi trả về $\Pi x{:}A_0.B$, tức là $A_0 \to B$ vì $B$ không có biến. Với $f\,a$, giả thiết quy nạp cho các kiểu đơn $T_f$ của $f$ và $A_2$ của $a$. Bổ đề sinh cho một kiểu Π $\Pi x{:}A_1.B_1$ của $f$ với $a : A_1$. Theo @prop:cic-unique-type, $T_f \equiv \Pi x{:}A_1.B_1$, nên $T_f$ là một mũi tên $A_3 \to B_3$, với $A_3 \equiv A_1$ theo tính đơn ánh của Π. Khi đó $A_2 \equiv A_1 \equiv A_3$, nên $A_2 = A_3$, và phép thử ở bước 5 trả lời có tại bước 1 của @alg:cic-defeq. Nhân trả về $B_3$. Mỗi lời gọi là trên một phần thực sự, nên nhân dừng. Cuối cùng, nếu $\mathcal{E}; \Gamma \vdash t : A$ với $A$ đơn, thì $A \equiv A'$ theo @prop:cic-unique-type, nên $A = A'$, và phép thử cuối cùng trả lời có tại bước 1.

Với $\mathrm{Nat.rec}.\{1\}$, các kiểu phát sinh chứa động cơ áp dụng vào các hạng thức, như $(\lambda \_.\,\mathrm{Nat})\,n$, nên chúng không còn ở dạng chuẩn tắc, và phép thử chuyển đổi phải tính. Khi đó chứng minh cần biết rằng @alg:cic-whnf và @alg:cic-defeq dừng trên các kiểu này, điều này suy ra từ tính chuẩn hóa của Hệ T (@thm:indt-system-t-sn) khi động cơ là hằng.
:::

::: solution exr:cic-coquand1990
(1) Cho $0 = \lambda X\,z\,s.\,z$ và $S = \lambda n\,X\,z\,s.\,s\,(n\,X\,z\,s)$. Với các cặp $A \times A$ được mã hóa trong $*$, lặp $\lambda \langle x, y \rangle.\,\langle y, S\,y \rangle$ từ $\langle 0, 0 \rangle$, và lấy thành phần thứ nhất: $\mathrm{pred}\,n = \pi_1\,(n\,(N \times N)\,\langle 0, 0 \rangle\,(\lambda p.\,\langle \pi_2\,p, S\,(\pi_2\,p) \rangle))$. Trên chữ số $n$ hàm bước được áp dụng $n$ lần, và phép rút gọn trái nhất co mỗi redex trong $n$ redex này, nên nó cần ít nhất $n$ bước β. Với `Nat.rec`, $\mathrm{pred} = \mathrm{Nat.rec}\,(\lambda \_.\,\mathrm{Nat})\,0\,(\lambda k\,\_.\,k)$, và $\mathrm{pred}\,(\mathrm{Nat.succ}\,k)$ cần một bước ι và hai bước β, bất kể $k$ là gì.

(2) Cho $P = \mathrm{Nat.rec}.\{1\}\,(\lambda \_.\,\mathrm{Prop})\,\mathrm{True}\,(\lambda \_\,\_.\,\mathrm{False})$, sao cho $P\,0 \equiv \mathrm{True}$ và $P\,1 \equiv \mathrm{False}$ nhờ các bước ι. Từ $h : \mathrm{Eq}\,\mathrm{Nat}\,0\,1$, `Eq.rec` với động cơ $\lambda m\,\_.\,P\,m$ đưa chứng minh của `True` thành một chứng minh của $P\,1 \equiv \mathrm{False}$. Trong Lean 4.36.0:

```lean
theorem zero_ne_one2 : (0 : Nat) = 1 → False := fun h =>
  @Eq.rec Nat 0 (fun m _ => Nat.rec (motive := fun _ => Prop) True (fun _ _ => False) m) True.intro 1 h
```

Động cơ $\lambda \_.\,\mathrm{Prop}$ của $P$ rơi vào `Type`. Đây là phép khử lớn.

(3) Diễn giải $*$ là tập $\{\emptyset, \{\emptyset\}\}$ và một kiểu $A : *$ là một trong hai tập này. Diễn giải mỗi hạng thức có kiểu $A$ thuộc $*$ là $\emptyset$, phần tử duy nhất của $\{\emptyset\}$, và diễn giải $\square$ cùng các kiểu của $\square$ là các tập của các tập theo cách thông thường. Khi đó $\Pi x{:}A.B$ với $B : *$ là $\{\emptyset\}$ khi $B$ là $\{\emptyset\}$ với mọi $x$ và là $\emptyset$ trong trường hợp ngược lại. Các quy tắc đúng đắn với mô hình này, và một mô hình loại này, trong đó các chứng minh không mang thông tin, chứng minh tính nhất quán của phép tính các cấu trúc. Ở đây $N : *$ có phần tử, nên cả $0$ và $1$ đều là $\emptyset$, và $\mathrm{Eq}\,N\,0\,1 = \Pi P{:}N \to *.\,P\,0 \to P\,1$ là $\{\emptyset\}$. Vậy $\neg(\mathrm{Eq}\,N\,0\,1)$ là tập rỗng, và không hạng thức đóng nào có kiểu này. Kiểu quy nạp `Nat` sống trong `Type`, bên ngoài $*$, và phép khử lớn của nó phá vỡ mô hình.
:::

::: solution exr:cic-werner1994
(1) Cho $\mathrm{El} = \mathrm{U.rec}\,(\lambda \_.\,\mathrm{Prop})\,(\lambda A.\,A)$. Động cơ $\lambda \_.\,\mathrm{Prop}$ có kiểu $U \to \mathrm{Type}$, và quy tắc ι cho $\mathrm{El}\,(\mathrm{mk}\,A) \to_\iota (\lambda A.\,A)\,A \to_\beta A$.

(2) Các hạng thức $\mathrm{mk}\,\mathrm{True}$ và $\mathrm{mk}\,\mathrm{False}$ là các chứng minh của mệnh đề `U`, nên chúng bằng nhau theo định nghĩa, và theo tính tương đẳng
$$ \mathrm{True} \equiv \mathrm{El}\,(\mathrm{mk}\,\mathrm{True}) \equiv \mathrm{El}\,(\mathrm{mk}\,\mathrm{False}) \equiv \mathrm{False}. $$
Khi đó quy tắc chuyển đổi cho $\mathrm{True.intro} : \mathrm{False}$.

(3) Hàm tạo `mk` nhận một đối số có kiểu `Prop`, tức loại $*$ của phép tính các cấu trúc, đó là một kiểu thuộc $\square$. Vậy `U` không nhỏ, và @thm:cic-sn không cho nó hàm đệ quy nguyên thủy nào vào $\square$. Lean 4.36.0 cho `U.rec` động cơ `U → Prop`. Một mệnh đề khử vào mọi loại chỉ khi nó có nhiều nhất một hàm tạo, và mỗi đối số của hàm tạo đó là một chứng minh hoặc xuất hiện trong các chỉ số của kết quả. Đối số `A : Prop` không thuộc trường hợp nào.
:::
