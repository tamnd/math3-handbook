---
title: "Bài tập"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/exercises.md
source_hash: "ae8c40ff"
translator: agent
reviewed_by: ""
---

::: exercise exr:hsp-abelian {level=1}
Hãy chứng minh rằng các nhóm abel lập thành một đa tạp, và hãy cho một tập $\Sigma$ các đồng nhất thức sao cho $\operatorname{Mod} \Sigma$ bằng đa tạp đó. Hãy chứng minh rằng lớp các nhóm cyclic đóng với $\mathsf{H}$ và $\mathsf{S}$, nhưng không phải là một đa tạp.
:::

::: exercise exr:hsp-fields {level=1}
Trong ngôn ngữ vành, hãy chứng minh rằng lớp các trường không đóng với toán tử nào trong ba toán tử $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$. Với $\mathsf{P}$, hãy dùng $\mathbb{Z}/2 \times \mathbb{Z}/3$ và tìm một vành của A4 đẳng cấu với nó.
:::

::: exercise exr:hsp-torsion-free {level=1}
Một nhóm là không xoắn khi $x^n = 1$ với $n \geq 1$ kéo theo $x = 1$. Hãy chứng minh rằng các nhóm không xoắn lập thành một lớp đóng với $\mathsf{S}$ và $\mathsf{P}$, nhưng không đóng với $\mathsf{H}$.
:::

::: exercise exr:hsp-trivial {level=1}
Hãy chứng minh rằng mỗi đa tạp chứa một đại số một phần tử. Hãy chứng minh rằng các đại số một phần tử lập thành đa tạp $\operatorname{Mod}\{x \approx y\}$, rằng đa tạp này bằng $\mathsf{V}(\varnothing)$, và rằng nó nằm trong mọi đa tạp.
:::

::: exercise exr:hsp-hs-not-sh {level=2}
Cho $\mathcal{K} = \{\mathbb{Q}\}$, trường này xem như một vành trong ngôn ngữ $(+, \cdot, -, 0, 1)$. Hãy chứng minh rằng $\mathbb{Z}/2 \in \mathsf{HS}(\mathcal{K})$ và $\mathbb{Z}/2 \notin \mathsf{SH}(\mathcal{K})$. Vậy $\mathsf{HS} \leq \mathsf{SH}$ không đúng.
:::

::: exercise exr:hsp-sp-not-ps {level=2}
Cho $\mathcal{K} = \{\mathbb{Z}/2\}$, trường có hai phần tử xem như một vành. Cho $B$ là tập các dãy trong $(\mathbb{Z}/2)^{\mathbb{N}}$ là hằng kể từ một vị trí nào đó trở đi. Hãy chứng minh rằng $B \in \mathsf{SP}(\mathcal{K})$ và $B \notin \mathsf{PS}(\mathcal{K})$. Vậy $\mathsf{SP} \leq \mathsf{PS}$ không đúng.
:::

::: exercise exr:hsp-semilattice {level=2 source=burrissankappanavar1981}
Một *nửa dàn* là một đại số $(S, \cdot)$ thỏa mãn $(xy)z \approx x(yz)$, $xy \approx yx$ và $xx \approx x$. Cho $\mathrm{SL}$ là lớp các nửa dàn. Hãy chứng minh rằng $F_{\mathrm{SL}}(X_n)$ đẳng cấu với tập các tập con khác rỗng của $X_n$ với phép toán $\cup$. Suy ra rằng nó có $2^n - 1$ phần tử.
:::

::: exercise exr:hsp-boolean {level=2}
Làm việc trong ngôn ngữ $(\vee, \wedge, {}', 0, 1)$, và cho $\mathrm{BA}$ là đa tạp các đại số Boole. Hãy chứng minh $\mathrm{BA} = \mathsf{V}(\mathbf{2})$ bằng @ex:alc-si-boolean và @thm:alc-birkhoff-subdirect. Sau đó hãy chứng minh $|F_{\mathrm{BA}}(X_n)| = 2^{2^n}$ bằng @prop:hsp-locally-finite và @thm:bool-functional-completeness. Hãy so sánh với @prop:stn-free.
:::

::: exercise exr:hsp-left-axioms {level=2}
Cho $\Sigma$ gồm $(xy)z \approx x(yz)$, $1x \approx x$ và $x^{-1}x \approx 1$. Hãy chứng minh rằng $\Sigma \vdash xx^{-1} \approx 1$ và $\Sigma \vdash x1 \approx x$, nên $\operatorname{Mod} \Sigma$ là lớp các nhóm. Bạn có thể lập luận bằng các đẳng thức trong một mô hình và dùng @thm:hsp-completeness.
:::

::: exercise exr:hsp-compute {level=2 compute=true}
Hãy viết một chương trình nhận một đại số hữu hạn $A$ và $n \geq 1$, rồi tính đại số con của $A^{A^n}$ sinh bởi các phép chiếu. Hãy chạy nó với $n = 1, 2, 3$ trên dàn $\mathbf{2}$, trên nửa dàn $(\{0, 1\}, \wedge)$ và trên nhóm $\mathbb{Z}/3$. Hãy so sánh số phần tử với @ex:hsp-free-distributive và @exr:hsp-semilattice.
:::

::: exercise exr:hsp-integers {level=2}
Hãy chứng minh rằng $\mathsf{V}(\mathbb{Z})$, với nhóm $(\mathbb{Z}, +, -, 0)$, là đa tạp các nhóm abel. Hãy viết một nhóm abel $A$ thành một ảnh của nhóm các ánh xạ $A \to \mathbb{Z}$ có giá hữu hạn, là một nhóm con của $\mathbb{Z}^A$.
:::

::: exercise exr:hsp-z6 {level=2}
Với các nhóm này, hãy chứng minh rằng $\mathsf{V}(\mathbb{Z}/6) = \mathsf{V}(\{\mathbb{Z}/2, \mathbb{Z}/3\})$. Sau đó hãy chứng minh rằng $\mathsf{V}(\mathbb{Z}/2 \times \mathbb{Z}/2)$ nằm trong $\mathsf{V}(\mathbb{Z}/4)$ và không bằng đa tạp đó.
:::

::: exercise exr:hsp-periodic {level=3}
Một nhóm là *nhóm xoắn* (còn gọi là nhóm tuần hoàn) khi mỗi phần tử có cấp hữu hạn. Hãy chứng minh rằng các nhóm xoắn lập thành một lớp đóng với $\mathsf{H}$ và $\mathsf{S}$, nhưng không đóng với $\mathsf{P}$. Sau đó hãy chứng minh rằng đa tạp mà chúng sinh ra là lớp mọi nhóm. Với một từ rút gọn $w \ne 1$ theo $x_1, \dots, x_n$, hãy tìm các hoán vị của một tập hữu hạn tại đó $w$ không phải là ánh xạ đồng nhất.
:::

::: exercise exr:hsp-group-varieties {level=3}
Một nhóm con $N$ của một nhóm $G$ là *bất biến hoàn toàn* khi $\varphi(N) \subseteq N$ với mỗi tự đồng cấu $\varphi$ của $G$. Cho $F$ là nhóm tự do trên $X_\omega$. Hãy chứng minh rằng có một song ánh đảo ngược quan hệ bao hàm, ghép các đa tạp nhóm với các nhóm con bất biến hoàn toàn của $F$. Hãy dùng @ex:hsp-free-groups, @prop:hsp-theories và @exr:alc-group-class.
:::

::: exercise exr:hsp-jacobson {level=3 source=burrissankappanavar1981}
Cho $\Sigma$ là các tiên đề vành, thêm $x^3 \approx x$, trong đó $x^3 = (xx)x$. Hãy chứng minh rằng $\Sigma \vdash xy \approx yx$. Hãy lập luận bằng các đẳng thức trong một mô hình, và dùng @thm:hsp-completeness.
:::

::: exercise exr:hsp-lean {level=2 lean=true}
Trong Lean, ngôn ngữ `magma` dưới đây có một ký hiệu hàm hai ngôi. Nó làm cho $\mathbb{Z}$ thành một cấu trúc, với phép cộng làm phép toán. Lean đánh số các biến từ $0$. Hãy chứng minh rằng hạng thức $x_0 \cdot x_1$ có giá trị $7$ tại $(3, 4)$, và rằng $\mathbb{Z}$ thỏa mãn $x_0 \cdot x_1 \approx x_1 \cdot x_0$.

```lean
import Mathlib.ModelTheory.Semantics

open FirstOrder FirstOrder.Language

/-- The function symbols of a language with one binary symbol. -/
inductive MagmaFunc : ℕ → Type
  | mul : MagmaFunc 2

/-- The language of magmas: one binary function symbol and no relation symbols. -/
def magma : Language := ⟨MagmaFunc, fun _ => Empty⟩

/-- The integers with addition as a structure of `magma`. -/
instance : magma.Structure ℤ where
  funMap := fun {_} f v => match f with
    | .mul => v 0 + v 1
  RelMap := fun r => Empty.elim r

/-- The terms `x * y` and `y * x` in the variables `0` and `1`. -/
def xy : magma.Term (Fin 2) := Term.func MagmaFunc.mul ![Term.var 0, Term.var 1]
def yx : magma.Term (Fin 2) := Term.func MagmaFunc.mul ![Term.var 1, Term.var 0]

example : xy.realize ![3, 4] = (7 : ℤ) := by
  sorry

example : ∀ v : Fin 2 → ℤ, xy.realize v = yx.realize v := by
  sorry
```
:::

## Cùng trao đổi

- Chứng minh của @thm:hsp-birkhoff dùng một tập biến lớn bằng đại số. Một chứng minh chỉ dùng một tập đếm được các biến sẽ hỏng ở đâu?
- Thêm vào ngôn ngữ của trường một ký hiệu một ngôi cho $x^{-1}$, với $0^{-1} = 0$. Bây giờ các trường có phải là một đa tạp không?
- *Dạy lại cho người khác.* Hãy giải thích trên bảng vì sao $\mathbb{Q} \times \mathbb{Q}$ chứng tỏ rằng không có tập đồng nhất thức nào định nghĩa các trường. Sau đó hãy suy dẫn $(x^{-1})^{-1} \approx x$ bằng năm quy tắc.
- Dự án: Mở rộng gói này để liệt kê các đồng nhất thức hai biến của một đại số hữu hạn. Lấy một đồng nhất thức cho mỗi cặp hạng thức khác nhau có cùng phép toán hạng thức. Sau đó hãy tìm một tập nhỏ mà các đồng nhất thức khác suy ra được từ nó.
