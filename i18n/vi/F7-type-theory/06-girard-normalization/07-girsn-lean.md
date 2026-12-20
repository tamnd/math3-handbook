---
title: "Các ứng viên trong Lean"
source: content/F7-type-theory/06-girard-normalization/07-girsn-lean.md
source_hash: "49a72eae"
translator: agent
reviewed_by: ""
---

Định nghĩa của một ứng viên lượng hóa trên các hạng thức, và diễn giải của $\forall X.A$ lượng hóa trên mọi ứng viên. Trong Lean, một tập hạng thức là một vị từ `R : T → Prop`, và lượng từ trên mọi ứng viên là một hạng thức có dạng `∀ R : T → Prop, ...`. Mục này viết các điều kiện trong Lean và chỉ ra chỗ tính phi vị từ của `Prop` (@sec:sysf-impredicative) gánh chứng minh.

Đoạn mã dưới đây dùng được cho mọi kiểu `T` của các hạng thức với một phép rút gọn một bước `Step` và một vị từ `Neutral`. SN là một vị từ quy nạp: một hạng thức thuộc SN khi mọi kết quả rút gọn một bước của nó thuộc SN, đây là dạng của chứng minh CR3 trong @prop:girsn-sn-candidate. Một ứng viên là một cấu trúc có một trường cho mỗi điều kiện.

```lean
namespace Girsn
universe u
variable {T : Type u} (Step : T → T → Prop) (Neutral : T → Prop)

inductive SN : T → Prop where
  | intro {m : T} : (∀ n, Step m n → SN n) → SN m

structure Candidate (R : T → Prop) : Prop where
  cr1 : ∀ m, R m → SN Step m
  cr2 : ∀ m n, R m → Step m n → R n
  cr3 : ∀ m, Neutral m → (∀ n, Step m n → R n) → R m

theorem sn_candidate : Candidate Step Neutral (SN Step) where
  cr1 := fun _ h => h
  cr2 := fun _ _ h hs => match h with | .intro k => k _ hs
  cr3 := fun _ _ k => .intro k
```

Giao của @prop:girsn-forall là mệnh đề cho $\forall X.A$ của @def:girsn-interpretation, với `F R` là diễn giải của $A$ khi $X$ được đọc là `R`:

```lean
def Inter (F : (T → Prop) → T → Prop) : T → Prop :=
  fun m => ∀ R, Candidate Step Neutral R → F R m

theorem inter_candidate (F : (T → Prop) → T → Prop)
    (hF : ∀ R, Candidate Step Neutral R → Candidate Step Neutral (F R)) :
    Candidate Step Neutral (Inter Step Neutral F) where
  cr1 := fun m h => (hF _ (sn_candidate Step Neutral)).cr1 m (h _ (sn_candidate Step Neutral))
  cr2 := fun m n h hs R hR => (hF R hR).cr2 m n (h R hR) hs
  cr3 := fun m hn k R hR => (hF R hR).cr3 m hn (fun n hs => k n hs R hR)
end Girsn
```

Chứng minh của `cr1` dùng ứng viên SN, giống chứng minh của @thm:girsn-candidates đã làm: họ phải có một phần tử. Với Lean 4.36.0, tệp được kiểm tra thành công, và `#print axioms Girsn.inter_candidate` báo rằng nó không phụ thuộc vào tiên đề nào.

Kiểu của `Inter` cho thấy tính phi vị từ. `#check @Girsn.Inter` cho

```text
{T : Type u_1} → (T → T → Prop) → (T → Prop) → ((T → Prop) → T → Prop) → T → Prop
```

Giá trị `Inter Step Neutral F m` lượng hóa trên mọi `R : T → Prop`, một kiểu thuộc `Type u`, và nó vẫn là một `Prop`. Vậy `Inter Step Neutral F` lại là một vị từ `T → Prop`, một trong các `R` mà nó lượng hóa trên đó, và một chứng minh về sau có thể đưa nó vào `hF`. Đây là bước của trường hợp ${\forall}\mathrm{E}$ trong @thm:girsn-adequacy, nơi ứng viên $[\![C]\!]\rho$ có thể được dựng bằng chính phép giao đó. Với các tập hạng thức thuộc sort `Type`, cùng định nghĩa đó ra khỏi vũ trụ:

```lean
def InterT (F : (Nat → Type) → Nat → Type) (m : Nat) := ∀ R : Nat → Type, F R m
#check @InterT   -- ((Nat → Type) → Nat → Type) → Nat → Type 1
```

Kết quả thuộc `Type 1`, nên `InterT F` không là một trong các `R : Nat → Type` và không thể được đưa ngược lại vào `F`. Một lý thuyết vị từ, với một phân cấp vũ trụ và không có sort phi vị từ nào, không thể phát biểu diễn giải của $\forall X.A$ theo dạng này. Chứng minh đầy đủ của @thm:girsn-girard trong Lean thêm các hạng thức của Hệ F với chỉ số de Bruijn, các bổ đề thế, và phép quy nạp của @thm:girsn-adequacy, và @exr:girsn-lean-cr2 bắt đầu chứng minh đó.
