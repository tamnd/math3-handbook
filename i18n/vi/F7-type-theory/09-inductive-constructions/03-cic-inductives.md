---
title: "Các khai báo quy nạp"
source: content/F7-type-theory/09-inductive-constructions/03-cic-inductives.md
source_hash: "83f4bd10"
translator: agent
reviewed_by: ""
---

Chương 8 đọc một khai báo như các quy tắc. Trước khi nhân thêm các quy tắc đó vào môi trường, nó kiểm tra rằng chúng giữ cho phép tính nhất quán. Sau đó nó đưa các khai báo tương hỗ và lồng về dạng thông thường.

::: definition def:cic-inductive (Các điều kiện trên một khai báo)
Cho $\mathcal{E}$ là một môi trường hợp lệ. Một khai báo của $T$ với các tham số $(\vec{p} : \vec{P})$ và hàm tạo kiểu
$$ T : (\vec{p} : \vec{P}) \to (\vec{\imath} : \vec{I}) \to \mathrm{Sort}\,\ell, $$
cùng các hàm tạo $c_j : (\vec{p} : \vec{P}) \to (a_1 : A_1) \to \cdots \to (a_m : A_m) \to T\,\vec{p}\,\vec{e}$, là chấp nhận được trong $\mathcal{E}$ khi:

1. kiểu của $T$ là một kiểu trong $\mathcal{E}$;
2. kiểu của mỗi $c_j$ là một kiểu trong $\mathcal{E}$ khi thêm $T$ làm một tiên đề;
3. mỗi hàm tạo và mỗi lần xuất hiện của $T$ trong nó có $\vec{p}$, theo đúng thứ tự, làm các đối số đầu tiên, để các tham số là đồng nhất;
4. $T$ dương ngặt trong mỗi $A_i$ (@def:indt-positive);
5. nếu $\ell > 0$, thì mỗi $A_i$ có một kiểu $\mathrm{Sort}\,u_i$ với $u_i \le \ell$.

Khi đó hàm đệ quy nguyên thủy $T.\mathrm{rec}$ của @def:indt-recursor nhận mọi đối số một cách tường minh, theo thứ tự tham số, động cơ, các tiền đề phụ, các chỉ số, tiền đề chính. Động cơ của nó kết thúc ở $\mathrm{Sort}\,u$ với mỗi mức $u$ nếu $\ell > 0$, và ở `Prop` nếu $\ell = 0$.
:::

::: lean def:cic-inductive
:::

Điều kiện 5 là ràng buộc vũ trụ, và nó không áp dụng cho các tham số: `List (α : Type) : Type` là chấp nhận được. Một hàm tạo `Big.mk : Type → Big` của `Big : Type` phá vỡ ràng buộc này, vì `Type` có loại `Type 1`. Lean 4.36.0 từ chối `Big`: tham số của `Big.mk` có kiểu `Type` ở mức vũ trụ 2, không nhỏ hơn hoặc bằng mức 1, mức của `Big`. Với `Big`, kiểu `Type` sẽ nằm vừa bên trong `Type`, và nghịch lý của Chương 10 sẽ theo sau. Trong `Prop` thì không cần ràng buộc này, vì một loại phi vị từ có thể chứa bất cứ thứ gì. Thay vào đó, động cơ bị hạn chế: một kiểu trong `Prop` chỉ khử vào `Prop` trong nhân của chương. Lean cho phép một số mệnh đề, như `Eq` và `Acc`, khử vào mọi loại, và Chương 10 nói đó là những mệnh đề nào.

Nhân của chương kiểm tra năm điều kiện theo thứ tự này. Nó từ chối bốn khai báo của `Rejected` trong `chapter.go`:

```text
rejected: positivity: D.lam, argument 1 of type D → D: D occurs to the left of an arrow, in D
rejected: positivity: Rose.node, argument 1 of type List Rose: Rose occurs inside an argument of List, in List Rose
rejected: Big.mk: the argument A : Type lives in Type 1, above Type
rejected: positivity: V.mk returns V Nat: the parameter α is replaced by Nat
```

Dòng thứ hai từ chối một khai báo mà Lean chấp nhận. Phần còn lại của mục này cho thấy Lean đưa nó về các khai báo thỏa mãn @def:cic-inductive như thế nào.

**Các kiểu quy nạp tương hỗ** được khai báo cùng nhau, và mỗi kiểu có thể xuất hiện trong các hàm tạo của các kiểu kia. Tính chẵn và tính lẻ là một cặp thuộc loại này:

```lean
mutual
  inductive Even : Nat → Prop
    | zero : Even 0
    | succ : (n : Nat) → Odd n → Even (n + 1)
  inductive Odd : Nat → Prop
    | succ : (n : Nat) → Even n → Odd (n + 1)
end
```

Lean 4.36.0 cho `Even.rec` hai động cơ, `motive_1` cho `Even` và `motive_2` cho `Odd`, cùng một tiền đề phụ cho mỗi hàm tạo trong ba hàm tạo. Nhân của Lean kiểm tra các khai báo tương hỗ nguyên như chúng là. Theo kết quả tiếp theo, chúng không thêm gì mới.

::: proposition prop:cic-mutual (Các kiểu tương hỗ như một họ) {lean="none: thư viện này chỉ có ví dụ về cây và rừng, chưa có trường hợp tổng quát"}
Cho $T_1, \dots, T_n$ là các kiểu quy nạp tương hỗ với các tham số $\vec{p} : \vec{P}$ và không có chỉ số, mỗi kiểu nằm trong $\mathrm{Sort}\,\ell$. Cho $K$ là một kiểu quy nạp trong `Type` với $n$ hàm tạo $k_1, \dots, k_n$ không có đối số. Cho $U : (\vec{p} : \vec{P}) \to K \to \mathrm{Sort}\,\ell$, với $\vec{p}$ để ẩn ở dưới, là họ có một hàm tạo $c'$ cho mỗi hàm tạo $c$ của mỗi $T_j$. Hàm tạo $c'$ có các đối số của $c$ với mỗi $T_m$ được thay bằng $U\,k_m$, và kết thúc ở $U\,k_j$. Khi đó $T_j := U\,k_j$ cùng các hàm tạo $c'$ thỏa mãn các quy tắc của khai báo tương hỗ. Các hàm tạo có kiểu đúng, và hàm đệ quy nguyên thủy tương hỗ cùng các quy tắc ι của nó định nghĩa được từ $U.\mathrm{rec}$, với mỗi quy tắc ι là một đẳng thức theo chuyển đổi.
:::

::: proof
Kiểu của các hàm tạo là đúng theo định nghĩa của $U$. Lấy các động cơ $M_j : T_j \to \mathrm{Sort}\,u$ với $j = 1, \dots, n$. Định nghĩa động cơ $M$ của $U$ bằng cách xét trường hợp trên chỉ số với $K.\mathrm{rec}$, hàm khử vào mọi loại, sao cho $M\,k_j\,t \to_\iota M_j\,t$ sai khác β. Khi đó tiền đề phụ của $U.\mathrm{rec}$ cho $c'$ với động cơ $M$ chuyển đổi được với tiền đề phụ của hàm đệ quy nguyên thủy tương hỗ cho $c$ với các động cơ $M_1, \dots, M_n$. Đặt $T_j.\mathrm{rec}$ là $\lambda \vec{f}\,t.\,U.\mathrm{rec}\,M\,\vec{f}\,k_j\,t$. Một bước ι của $U.\mathrm{rec}$ trên $c'\,\vec{a}$ cho trường hợp của $c$ áp dụng vào $\vec{a}$ và vào các giả thiết $U.\mathrm{rec}\,M\,\vec{f}\,k_m\,a_l$ cho các đối số đệ quy $a_l : U\,k_m$. Sai khác β, đây là $T_m.\mathrm{rec}\,\vec{f}\,a_l$, và điều đó cho quy tắc ι của hàm đệ quy nguyên thủy tương hỗ.
:::

Với hai kiểu, chỉ số có thể là `Bool`. Nhân của chương khai báo cây và rừng theo cách này, với `TF Bool.true` cho cây và `TF Bool.false` cho rừng, tức các danh sách cây:

```text
inductive TF : Bool → Type | node : (cs : TF Bool.false) → TF Bool.true | nil : TF Bool.false | cons : (t : TF Bool.true) → (f : TF Bool.false) → TF Bool.false
```

và in ra hàm đệ quy nguyên thủy với một động cơ $\Pi(a : \mathrm{Bool}).\,\mathrm{TF}\,a \to \mathrm{Type}$ thay cho hai động cơ của Lean.

::: definition def:cic-nested (Kiểu quy nạp lồng)
Cho $F$ là một kiểu quy nạp được khai báo trước $T$. Một khai báo của $T$ là một **kiểu quy nạp lồng** khi một đối số của một hàm tạo của $T$ có kiểu chứa $F\,\vec{q}$, và $T$ xuất hiện trong một tham số thuộc $\vec{q}$. Khai báo là chấp nhận được khi việc thay $F\,\vec{q}$ bằng một kiểu mới như dưới đây cho các khai báo tương hỗ chấp nhận được.
:::

::: lean def:cic-nested
:::

Cây hoa hồng (rose tree) là ví dụ đầu tiên: `inductive Rose | node : List Rose → Rose`, trong đó một cây có một danh sách các cây con. Lần xuất hiện của `Rose` bên trong `List Rose` không dương ngặt theo nghĩa của @def:indt-positive, vốn chỉ cho phép $T$ ở vị trí đầu. Nó vô hại, vì `List` chỉ dùng tham số của nó ở những chỗ dương ngặt. Lean thay `List Rose` bằng một kiểu mới `RoseList` với các hàm tạo của `List`, và kiểm tra cặp tương hỗ. Với `#check @Rose.rec`, Lean 4.36.0 in ra

```text
@Rose.rec : {motive_1 : Rose → Sort u_1} → {motive_2 : List Rose → Sort u_1} →
  ((a : List Rose) → motive_2 a → motive_1 (Rose.node a)) → motive_2 [] →
  ((head : Rose) → (tail : List Rose) → motive_1 head → motive_2 tail → motive_2 (head :: tail)) →
  (t : Rose) → motive_1 t
```

Động cơ thứ hai và hai tiền đề phụ cuối đến từ cặp tương hỗ, với `RoseList` được dịch ngược về `List Rose`. @fig:cic-nested vẽ phép dịch này.

::: figure fig:cic-nested {fig=f7-cic-nested width=1.0}
Một kiểu lồng và bản dịch tương hỗ của nó. Bên trái, `Rose` với một hàm tạo có đối số là `List Rose`. Bên phải, cặp tương hỗ `Rose` và `RoseList`, trong đó `RoseList` có một bản sao của mỗi hàm tạo của `List` với tham số đặt bằng `Rose`. Các ánh xạ giữa `RoseList` và `List Rose` gửi mỗi hàm tạo tới hàm tạo cùng tên.
:::

::: theorem thm:cic-nested-reduction (Các kiểu lồng là các kiểu tương hỗ) {lean="none: thư viện này chỉ có ví dụ về danh sách các cây, chưa có trường hợp tổng quát"}
Cho $F$ là một kiểu quy nạp với một tham số $\alpha$ và không có chỉ số, trong đó $\alpha$ chỉ xuất hiện dương ngặt, và các đối số đệ quy của nó có kiểu $F\,\alpha$. Cho $T$ là kiểu lồng, với $F\,T$ trong các đối số của các hàm tạo của nó. Cho $T'$ và $F'$ là cặp tương hỗ trong đó mỗi $F\,T$ trong các hàm tạo của $T$ trở thành $F'$. Với mỗi hàm tạo của $F$, kiểu $F'$ có một hàm tạo với $\alpha$ được thay bằng $T'$ và $F\,\alpha$ bằng $F'$. Khi đó có các ánh xạ $\varphi : F' \to F\,T'$ và $\psi : F\,T' \to F'$ với $\psi\,(\varphi\,x) = x$ và $\varphi\,(\psi\,y) = y$ trong `Eq` với mọi $x$ và $y$.
:::

::: proof
Định nghĩa $\varphi$ bằng hàm đệ quy nguyên thủy của cặp tương hỗ, với động cơ $T'$ tại $T'$ và $F\,T'$ tại $F'$. Mỗi trường hợp gửi một phần tử của $T'$ tới chính nó, và một hàm tạo $d'$ của $F'$ tới hàm tạo $d$ của $F$, với các đối số đệ quy kiểu $F'$ được thay bằng ảnh của chúng. Định nghĩa $\psi$ bằng hàm đệ quy nguyên thủy của $F$ tại tham số $T'$, theo chiều ngược lại: $d$ đi tới $d'$, và mỗi đối số đệ quy đi tới ảnh của nó. Cả hai đều định kiểu tốt, vì mỗi đối số của một hàm tạo của $F'$ có kiểu của đối số tương ứng của $F$, với $T'$ thay cho $\alpha$ và $F'$ thay cho $F\,\alpha$.

Để có $\psi\,(\varphi\,x) = x$, ta dùng hàm đệ quy nguyên thủy của cặp tương hỗ vào `Prop`, với động cơ $\lambda x.\,\psi\,(\varphi\,x) = x$ tại $F'$ và động cơ luôn đúng tại $T'$. Trong trường hợp $d'\,\vec{a}$, hai bước ι cho $\psi\,(\varphi\,(d'\,\vec{a})) \equiv d'\,\vec{b}$, trong đó $b_i = \psi\,(\varphi\,a_i)$ khi $a_i$ là một đối số đệ quy và $b_i = a_i$ trong trường hợp còn lại. Các giả thiết quy nạp cho $b_i = a_i$, và tính tương đẳng cho đẳng thức cần tìm. Chứng minh của $\varphi\,(\psi\,y) = y$ cũng vậy, bằng quy nạp trên $y$ với hàm đệ quy nguyên thủy của $F$ vào `Prop`.
:::

Nhân của Lean kiểm tra `Rose` như cặp tương hỗ, với `List Rose` thay cho $F'$, và dịch ngược kiểu của hàm đệ quy nguyên thủy cùng các quy tắc ι của nó. Các ánh xạ $\varphi$ và $\psi$ cho thấy phép dịch không làm mất gì.

::: check chk:cic-inductives
1. `inductive W (α : Type) : Type 1 | mk : (α → Type) → W α` có chấp nhận được không? Điều kiện nào quyết định điều đó?
2. `RoseList` có những hàm tạo nào, và kiểu của chúng là gì?
:::
