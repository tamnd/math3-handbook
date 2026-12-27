---
title: "Công thức và chứng minh là dữ liệu"
source: content/F9-forcing/12-forcing-proof-assistant/03-fpax-syntax.md
source_hash: "6ed967be"
translator: agent
reviewed_by: ""
---

Hãy lấy tiên đề cặp, $\forall x\, \forall y\, \exists z\, \forall w\, (w \in z \leftrightarrow w = x \vee w = y)$, và viết nó mà không dùng chữ. Ta đánh số các lượng từ theo thứ tự từ ngoài vào: lượng từ đầu tiên ràng buộc biến $0$, lượng từ tiếp theo ràng buộc biến $1$. Khi đó tiên đề trở thành $\forall\, \forall\, \exists\, \forall\, (3 \in 2 \leftrightarrow 3 = 0 \vee 3 = 1)$. Không có gì bị mất đi. Bây giờ một công thức là một cây hữu hạn có các số ở các lá, và một chương trình có thể lưu nó, so sánh nó và đếm các ký hiệu của nó.

## Một công thức là một hạng thức

Có hai cách để cho Lean biết về tiên đề cặp. Theo cách thứ nhất, ta viết một câu của chương trình: với mọi $x$ và $y$ thuộc kiểu `ZFSet` có một $z$ với tính chất cần thiết. Có thể chứng minh câu này, nhưng chương trình không thể hỏi “câu này có bao nhiêu lượng từ?”.

Theo cách thứ hai, ta định nghĩa một *kiểu các công thức*, và tiên đề cặp là một hạng thức có kiểu này, giống như $2$ là một hạng thức có kiểu $\mathbb{N}$. Đây là một **phép nhúng sâu** (deep embedding) của logic. Ta cần nó, vì câu “không có chứng minh nào của CH” nói về các công thức và các chứng minh như những đối tượng.

Mathlib có một kiểu các công thức cho mỗi ngôn ngữ bậc nhất. Sau đây là tiên đề cặp trong kiểu đó.

```lean
open FirstOrder Language

inductive MemRel : ℕ → Type
  | mem : MemRel 2

def setLang : Language := ⟨fun _ => Empty, MemRel⟩

abbrev F (n : ℕ) := setLang.BoundedFormula Empty n

def v {n : ℕ} (i : Fin n) : setLang.Term (Empty ⊕ Fin n) := .var (.inr i)

def mem {n : ℕ} (i j : Fin n) : F n :=
  Relations.boundedFormula₂ (L := setLang) MemRel.mem (v i) (v j)

def pairing : setLang.Sentence :=
  ∀' ∀' ∃' ∀' (mem 3 2 ⇔ ((v 3 =' v 0) ⊔ (v 3 =' v 1)) : F 4)
```

Ngôn ngữ `setLang` không có ký hiệu hàm và có một ký hiệu quan hệ hai ngôi. Kiểu `F n` là kiểu các công thức mà trong đó các biến $0, \dots, n-1$ có thể tự do. Các ký hiệu có một nét nhỏ, như `∀'`, tạo ra các công thức. Chúng không nói gì về việc đúng hay sai.

Tính đúng là một định nghĩa riêng. Trong Mathlib, `M ⊨ φ` nói rằng cấu trúc `M` thỏa mãn `φ`, theo phép đệ quy của @def:fol-satisfaction. Để chứng minh `ZFSet ⊨ pairing`, hãy khai triển định nghĩa này và dùng định lý về các cặp trong `ZFSet`.

## Một chứng minh cũng là một hạng thức

Thứ mà Mathlib không có là một kiểu các phép suy dẫn. Chúng tôi đã tìm trong mã nguồn của Mathlib, phiên bản 4.36.0, vào ngày 25 tháng 12 năm 2026. Có các công thức, tính đúng, các lý thuyết và định lý compact, nhưng không có hệ suy dẫn nào. Vậy ta viết một hệ. Để hệ này ngắn, ta chỉ lấy các ký hiệu $\bot$, $\in$, $=$, $\to$ và $\forall$. Các ký hiệu khác là cách viết tắt: $\neg \varphi$ là $\varphi \to \bot$, còn $\exists x\, \varphi$ là $\neg \forall x\, \neg \varphi$, và $\varphi \wedge \psi$ là $\neg(\varphi \to \neg \psi)$.

```lean
inductive Fml : ℕ → Type
  | fls {n} : Fml n
  | mem {n} (i j : Fin n) : Fml n
  | eq {n} (i j : Fin n) : Fml n
  | imp {n} (φ ψ : Fml n) : Fml n
  | all {n} (φ : Fml (n + 1)) : Fml n
```

Ở đây ta đếm các biến *từ trong ra*, như dự án trong Lean 3 đã làm: sau một lượng từ, biến mới có số $0$, và số của mỗi biến cũ tăng thêm một.

Một phép suy dẫn từ một tập $\Gamma$ các công thức dùng tám quy tắc. Ta viết $\Gamma \vdash \varphi$, và ta viết $\Gamma, \varphi$ thay cho $\Gamma \cup \{\varphi\}$.

| quy tắc | nếu | thì |
|---|---|---|
| ax | $\varphi \in \Gamma$ | $\Gamma \vdash \varphi$ |
| impI | $\Gamma, \varphi \vdash \psi$ | $\Gamma \vdash \varphi \to \psi$ |
| impE | $\Gamma \vdash \varphi \to \psi$ và $\Gamma \vdash \varphi$ | $\Gamma \vdash \psi$ |
| raa | $\Gamma, \neg \varphi \vdash \bot$ | $\Gamma \vdash \varphi$ |
| allI | $\Gamma \vdash \varphi(x)$ với một biến mới $x$ | $\Gamma \vdash \forall x\, \varphi(x)$ |
| allE | $\Gamma \vdash \forall x\, \varphi(x)$ | $\Gamma \vdash \varphi(y)$ |
| eqI | | $\Gamma \vdash x = x$ |
| eqE | $\Gamma \vdash x = y$ và $\Gamma \vdash \varphi(x)$ | $\Gamma \vdash \varphi(y)$ |

Ngôn ngữ này không có hạng thức nào ngoài các biến, nên allE đặt một biến $y$ vào $\varphi$. Trong Lean, bảng này là một định nghĩa có tám dòng. Sau đây là bốn dòng cho $\to$ và $\forall$; văn bản đầy đủ nằm trong phần lời giải, cùng với câu trả lời cho câu hỏi cuối ở dưới.

```lean
  | impI {n} {Γ : Set (Fml n)} {φ ψ} : Prf (insert φ Γ) ψ → Prf Γ (imp φ ψ)
  | impE {n} {Γ : Set (Fml n)} {φ ψ} : Prf Γ (imp φ ψ) → Prf Γ φ → Prf Γ ψ
  | allI {n} {Γ : Set (Fml n)} {φ} : Prf (map Fin.succ '' Γ) φ → Prf Γ (all φ)
  | allE {n} {Γ : Set (Fml n)} {φ} (i) : Prf Γ (all φ) → Prf Γ (inst φ i)
```

Trong dòng `allI`, các số của biến trong tập $\Gamma$ được tăng thêm một, nên biến $0$ không xuất hiện trong công thức nào của tập này. Đây là điều kiện “$x$ là biến mới” của các cuốn sách, @def:fnd-eigenvariable, được viết thành phép tính số học. Trong `allE`, `inst φ i` là $\varphi$ với biến $i$ ở vị trí của $0$. Hệ suy dẫn của F2 có nhiều quy tắc hơn, vì nó có nhiều ký hiệu hơn. Với các cách viết tắt ở trên, có thể suy dẫn các quy tắc đó từ tám quy tắc này. Có một điểm khác: khi không có biến tự do nào, các quy tắc của ta không chứng minh được rằng có một đối tượng nào đó tồn tại. Các tiên đề của ZFC nói điều này, nên với ZFC không có gì thay đổi.

::: example ex:fpax-derivation (Không có tập nào chứa mọi tập)
Giả sử không có tập nào là phần tử của chính nó. Khi đó không có tập nào chứa mọi tập: $\forall x\, \neg\, x \in x \ \vdash\ \forall x\, \neg \forall y\; y \in x$. @fig:fpax-syntax cho thấy phép suy dẫn này dưới dạng một cây. Cố định $x$, và giả sử $\forall y\; y \in x$. Lấy $y = x$ trong công thức này, ta được $x \in x$. Tiên đề cho $\neg\, x \in x$, mâu thuẫn. Trong Lean, chứng minh là một hạng thức có hình dạng của cây. Trong `mem 0 1`, số $0$ là $y$, và số $1$ là $x$.

```lean
theorem no_universal_set :
    Prf (n := 0) {all (neg (mem 0 0))} (all (neg (all (mem 0 1)))) :=
  .allI (.impI (.impE
    (.allE (φ := neg (mem 0 0)) 0 (.ax (.inr ⟨_, rfl, rfl⟩)))
    (.allE (φ := mem 0 1) 0 (.ax (.inl rfl)))))
```
:::

::: figure fig:fpax-syntax {fig=f9-fpax-syntax width=0.9}
Phép suy dẫn của @ex:fpax-derivation. Các lá ở trên cùng, và kết quả ở dưới cùng. Bên phải mỗi hộp là quy tắc của nó. Các công thức được tô bóng là hai công thức mà ta dùng làm giả thiết: tiên đề và công thức mà impI rút bỏ.
:::

## Phát biểu về tính độc lập

::: definition def:fpax-independence-statement (Câu độc lập)
Cho $T$ là một tập các câu và $\varphi$ là một câu. Khi đó $\varphi$ *độc lập* với $T$ nếu không có phép suy dẫn nào của $\varphi$ từ $T$ và không có phép suy dẫn nào của $\neg \varphi$ từ $T$.
:::

```lean
def Independent (T : Set (Fml 0)) (φ : Fml 0) : Prop :=
  ¬ Prf T φ ∧ ¬ Prf T (neg φ)
```

Định lý mà trợ lý chứng minh phải chỉ ra là `Independent ZFC CH`. Để có phát biểu đầy đủ, cần thêm hai định nghĩa: tập `ZFC : Set (Fml 0)` và câu `CH : Fml 0`. Tập này vô hạn, nhưng định nghĩa của nó ngắn. Sơ đồ tiên đề tách là một *hàm* nhận một công thức và cho một câu, và tập này chứa mọi giá trị của hàm đó. Trong Lean 3, phát biểu này là `theorem independence_of_CH : independent ZFC CH_f`, và hai định nghĩa này nằm trong các tệp `zfc.lean` và `zfc_expanded.lean`.

Với những phần mà Mathlib có, ta có thể phát biểu một định lý khác: CH đúng trong một số mô hình của ZFC và sai trong những mô hình khác. Theo định lý đầy đủ (@thm:henk-completeness), phát biểu này nói cùng một điều, nhưng bạn phải biết định lý đó.

Làm thế nào để chứng minh rằng không có phép suy dẫn nào? Bằng tính đúng đắn. Nếu mỗi quy tắc dẫn từ các công thức đúng đến các công thức đúng, thì một phép suy dẫn từ $T$ cho một công thức đúng ở mọi nơi mà $T$ đúng (@thm:fnd-soundness). Vậy chỉ cần một cấu trúc mà trong đó $T$ đúng và $\varphi$ sai (@cor:fnd-countermodel). Mục 12.5 chứng minh lại tính đúng đắn, với các giá trị trong một đại số Boole thay cho “đúng” và “sai”.

::: check chk:fpax-syntax
1. Viết $\exists x\, \forall y\, \neg\, y \in x$ bằng các số, một lần đếm từ ngoài vào và một lần đếm từ trong ra.
2. Vì sao `Fml` không thể có quy tắc “một công thức cho mỗi danh sách vô hạn các công thức”, nếu nó phải mô tả các công thức của ZFC?
3. Giả sử quy tắc allI bỏ quên điều kiện rằng $x$ là biến mới. Khi đó công thức nào suy dẫn được từ $\{x \in x\}$, và vì sao như vậy là sai?
4. Hãy tìm trong phần lời giải văn bản Lean đầy đủ của các quy tắc. Dòng nào nói rằng một công thức suy dẫn được từ chính nó?
:::
