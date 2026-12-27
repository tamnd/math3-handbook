---
title: "Tập hợp trong lý thuyết kiểu"
source: content/F9-forcing/12-forcing-proof-assistant/02-fpax-sets.md
source_hash: "ede9b5b9"
translator: agent
reviewed_by: ""
---

Hãy vẽ tập $2 = \{0, \{0\}\}$ thành một cây. Gốc là tập này, và dưới gốc có một điểm cho mỗi phần tử. Phần tử $0$ là tập rỗng, nên dưới điểm của nó không có gì. Phần tử $\{0\}$ có một điểm ở dưới. Đây là cây bên trái trong @fig:fpax-tree-set.

Cây bên phải lớn hơn nhiều. Gốc có một điểm cho mỗi số tự nhiên. Dưới điểm $0$ không có gì, và dưới mỗi điểm khác có một điểm. Nếu chỉ hỏi những phần tử nào xuất hiện, thì ta lại thấy $0$ và $\{0\}$. Vậy hai cây biểu diễn cùng một tập.

::: figure fig:fpax-tree-set {fig=f9-fpax-tree-set width=0.95}
Hai cây cho tập $\{0, \{0\}\}$. Trong cây bên trái, các nhánh ở gốc mang tên của hai giá trị chân lý. Trong cây bên phải, chúng mang tên của các số tự nhiên. Mọi nhánh trừ nhánh 0 cho cùng một phần tử.
:::

## Cây với một kiểu chỉ số

Một lý thuyết kiểu cho phép ta định nghĩa một kiểu bằng một phép đệ quy thuộc loại này. Định nghĩa đã có trong F3 (@def:stl-pre-set), và ta nhắc lại nó, lần này có chú ý đến vũ trụ.

::: definition def:fpax-pset (Tập hợp như cây)
Cho $\mathcal{U}$ là một vũ trụ các kiểu. Cách nhìn **tập hợp như cây** có ba phần. Một *cây* trên $\mathcal{U}$ là một kiểu $\alpha$ trong $\mathcal{U}$ cùng với một cây $x_i$ cho mỗi $i : \alpha$. Ta viết cây này là $(x_i)_{i : \alpha}$. Bằng đệ quy trên các cây, ta nói rằng $(x_i)_{i : \alpha}$ và $(y_j)_{j : \beta}$ *bằng nhau như các tập hợp* nếu

- với mỗi $i$ có một $j$ sao cho $x_i$ và $y_j$ bằng nhau như các tập hợp, và
- với mỗi $j$ có một $i$ sao cho $x_i$ và $y_j$ bằng nhau như các tập hợp.

Một *tập hợp* trên $\mathcal{U}$ là một lớp các cây bằng nhau như các tập hợp. Tập hợp của một cây $x$ là một phần tử của tập hợp của $(y_j)_{j : \beta}$ nếu có một $j$ sao cho $x$ và $y_j$ bằng nhau như các tập hợp.
:::

Quan hệ bằng nhau này bỏ qua thứ tự của các nhánh và các nhánh lặp lại, đúng như cần thiết. Trong Mathlib, các cây trên vũ trụ `Type u` tạo thành kiểu `PSet.{u}`, với các trường `Type` và `Func`. Quan hệ bằng nhau là `PSet.Equiv`, và kiểu các tập hợp là `ZFSet.{u}`.

::: example ex:fpax-two-trees (Một tập hợp, hai cây)
Sau đây là hai cây của hình trên trong Lean 4, cùng với chứng minh rằng chúng là cùng một tập hợp.

```lean
def tree₁ : PSet.{0} := ⟨Bool, fun b => cond b {∅} ∅⟩

def tree₂ : PSet.{0} := ⟨ℕ, fun n => if n = 0 then ∅ else {∅}⟩

theorem trees_equiv : PSet.Equiv tree₁ tree₂ := by
  refine PSet.equiv_iff.2 ⟨fun b => ?_, fun n => ?_⟩
  · cases b
    · exact ⟨Nat.zero, .refl _⟩
    · exact ⟨Nat.succ .zero, .refl _⟩
  · cases n with
    | zero => exact ⟨false, .refl _⟩
    | succ n => exact ⟨true, .refl _⟩

theorem same_set : ZFSet.mk tree₁ = ZFSet.mk tree₂ := ZFSet.sound trees_equiv
```

Nói bằng lời: với `false` chọn $0$, và với `true` chọn $1$. Theo chiều kia, chọn `false` cho $0$ và chọn `true` cho mỗi số khác. Chứng minh chính là bảng các lựa chọn này. Dòng cuối nói rằng các cây bằng nhau cho *cùng một* đối tượng của kiểu các tập hợp, nên ở mọi nơi ta có thể thay cây này bằng cây kia.
:::

## Những tiên đề nào đúng?

Mọi tiên đề: @thm:stl-zfset-axioms nói rằng các tập hợp trên mỗi vũ trụ thỏa mãn ZFC, và chứng minh của định lý đó cho cây ứng với mỗi tiên đề. Chẳng hạn, tập lũy thừa của $(x_i)_{i : \alpha}$ có một nhánh cho mỗi tập con của kiểu $\alpha$. Tiên đề chính quy đúng vì một cây không có đường đi vô hạn xuống dưới. Mỗi lần đều có hai câu hỏi: kiểu chỉ số mới có còn nằm trong $\mathcal{U}$ không, và phép dựng có tương thích với quan hệ bằng nhau không?

Với tiên đề thay thế, câu hỏi thứ hai cần được xét cẩn thận. Cho $f$ là một hàm từ các tập hợp đến các tập hợp, và cho $x$ là tập hợp của $(x_i)_{i : \alpha}$. Ảnh của $x$ phải là tập hợp của một cây có cùng kiểu chỉ số $\alpha$, trong đó nhánh $i$ là một cây cho $f(x_i)$. Nhưng $f(x_i)$ là một lớp các cây. Ta lấy cây nào của lớp đó? Với vô hạn $i$, đây là một phép chọn.

Có hai câu trả lời.

- *Hàm được cho trên các cây.* Giả sử $f$ đến từ một hàm $F$ từ các cây đến các cây, và $F$ tương thích với quan hệ bằng nhau. Khi đó ta lấy $F(x_i)$, và không phải chọn gì. Các hàm dùng hằng ngày, như $x \mapsto \{x\}$ hay $x \mapsto \bigcup x$, thuộc loại này. Trong Mathlib, chúng là các thể hiện của `ZFSet.Definable₁ f`.
- *Hàm là tùy ý.* Khi đó ta dùng tiên đề chọn của lý thuyết kiểu. Trong Mathlib, đây là `Classical.allZFSetDefinable`: khi có tiên đề chọn, mỗi hàm giữa các tập hợp đều có một $F$ như vậy. Trong @exr:fpax-replacement bạn sẽ xem lại hai trường hợp này.

Với câu trả lời thứ hai, mô hình thỏa mãn nhiều hơn những gì ZFC đòi hỏi. ZFC chỉ có tiên đề thay thế cho các hàm được cho bởi một công thức. Các tập hợp trên $\mathcal{U}$ thỏa mãn nó với *mọi* hàm của lý thuyết kiểu.

::: pitfall
Từ `Definable` trong Mathlib không có nghĩa là “được định nghĩa bởi một công thức của lý thuyết tập hợp”. Từ này nói rằng hàm đó đến từ một hàm trên các cây.
:::

## Vũ trụ và bản số không đạt tới được

Kiểu của tất cả các cây trên $\mathcal{U}$ không nằm trong $\mathcal{U}$. Nếu kiểu này nằm trong $\mathcal{U}$, thì ta có thể lấy nó làm một kiểu chỉ số và dựng một cây gồm mọi cây, tức là một tập hợp chứa mọi tập hợp. Trong Lean, các vũ trụ là `Type 0`, `Type 1`, `Type 2`, v.v. Kiểu `ZFSet.{0}` nằm trong `Type 1`, và trong vũ trụ này nó là một kiểu chỉ số như các kiểu khác. Vậy có một *tập hợp* trên `Type 1` mà các phần tử là các bản sao của tất cả các tập hợp trên `Type 0` (@fig:fpax-universes).

::: figure fig:fpax-universes {fig=f9-fpax-universes width=0.9}
Các tập hợp trên hai vũ trụ. Hình nón lớn là `ZFSet.{1}`. Hình nón được tô bóng bên trong là một bản sao của `ZFSet.{0}`, và nó là một phần tử của hình nón lớn. Chiều cao của nó là `univ.{0,1}`, số các số thứ tự của `Type 0`, và đây là một bản số không đạt tới được của hình nón lớn.
:::

Trong lý thuyết tập hợp, ta đã biết bức tranh này. Nếu $\kappa$ là không đạt tới được, thì $V_\kappa$ là một tập mà trong đó mọi tiên đề của ZFC đều đúng (@thm:cum-inaccessible-model). Một vũ trụ đóng vai trò của một $V_\kappa$ như vậy. Mathlib có phát biểu chính xác. Cho `univ.{0,1}` là lực lượng của kiểu `Ordinal.{0}` gồm các số thứ tự của `Type 0`, được đếm trong `Type 1`.

```lean
open Cardinal in
example : (univ.{0, 1}).IsInaccessible := IsInaccessible.univ
```

Dòng này nói rằng bản số đó là không đếm được, chính quy và giới hạn mạnh. Nếu $\alpha$ nằm trong `Type 0`, thì `Set α` cũng nằm trong đó, nên bản số này là giới hạn mạnh. Tổng của các kiểu trong `Type 0`, với một kiểu chỉ số trong `Type 0`, cũng nằm trong đó, nên bản số này là chính quy.

Sức mạnh nói đến trong Mục 12.1 đến từ đây. Trong `Type 1`, chương trình có một mô hình của ZFC là một tập, nên nó có thể chứng minh rằng ZFC phi mâu thuẫn. Mô hình này không giúp gì cho CH. Câu hỏi liệu CH có đúng trong `ZFSet.{0}` hay không chính là câu hỏi liệu CH có đúng cho các kiểu của chương trình hay không. Ta cần một mô hình mà ta có thể thay đổi.

::: check chk:fpax-sets
1. Có bao nhiêu cây với kiểu chỉ số `Bool` mà mọi nhánh đều là cây rỗng hoặc cây của $\{0\}$? Chúng cho bao nhiêu tập hợp khác nhau?
2. Một sinh viên định nghĩa một hàm trên các cây: “số nhánh ở gốc, nếu số này hữu hạn”. Đây có phải là một hàm trên các tập hợp không?
3. Chứng minh rằng `ZFSet.{0}` thỏa mãn tiên đề tập lũy thừa dùng việc `Set α` thuộc cùng một vũ trụ với `α` ở đâu?
:::
