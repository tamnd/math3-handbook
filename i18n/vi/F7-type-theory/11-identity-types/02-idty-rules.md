---
title: Kiểu đồng nhất
source: content/F7-type-theory/11-identity-types/02-idty-rules.md
source_hash: "be4faca2"
translator: agent
reviewed_by: ""
---

Martin-Löf cho kiểu đồng nhất bốn quy tắc: hình thành, đưa vào, khử và tính toán [@martinlof1984]. Chúng là các quy tắc của một họ quy nạp với một hàm tạo, được viết ra bằng tay.

::: definition def:idty-identity (Kiểu đồng nhất)
Cho $\Gamma \vdash A : \mathrm{Type}$. **Kiểu đồng nhất** $\mathrm{Id}_A(a, b)$ là kiểu có các quy tắc
$$ \dfrac{\Gamma \vdash a : A \quad \Gamma \vdash b : A}{\Gamma \vdash \mathrm{Id}_A(a, b) : \mathrm{Type}}\ \mathrm{IdF} \qquad \dfrac{\Gamma \vdash a : A}{\Gamma \vdash \mathrm{refl}_a : \mathrm{Id}_A(a, a)}\ \mathrm{IdI} $$
Một hạng thức $p : \mathrm{Id}_A(a, b)$ là một chứng minh của phương trình, hay một đường từ $a$ tới $b$, và $\mathrm{refl}_a$ là đường phản xạ.
:::

::: lean def:idty-identity
:::

Quy tắc khử nói cách dùng một đường. Động cơ của nó là một họ $C$ có thể phụ thuộc vào cả hai đầu mút và vào đường.

::: definition def:idty-j (Hàm khử J)
Cho $\Gamma, x : A, y : A, p : \mathrm{Id}_A(x, y) \vdash C : \mathrm{Type}$, và cho $\Gamma, x : A \vdash c : C[x, y, p := x, x, \mathrm{refl}_x]$. Khi đó
$$ \dfrac{\Gamma \vdash a : A \quad \Gamma \vdash b : A \quad \Gamma \vdash q : \mathrm{Id}_A(a, b)}{\Gamma \vdash \mathrm{J}_C(c, a, b, q) : C[x, y, p := a, b, q]}\ \mathrm{IdE} $$
với quy tắc tính toán $\mathrm{J}_C(c, a, a, \mathrm{refl}_a) \to c[x := a]$. Viết thành một hằng,
$$ \begin{aligned} \mathrm{J} : {} & \Pi A{:}\mathrm{Type}.\,\Pi C{:}(\Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Type}). \\ &(\Pi x{:}A.\,C\,x\,x\,\mathrm{refl}_x) \to \Pi x\,y{:}A.\,\Pi p{:}\mathrm{Id}_A(x, y).\,C\,x\,y\,p. \end{aligned} $$
:::

::: lean def:idty-j
:::

Đọc như một quy tắc chứng minh, J nói: để chứng minh $C\,x\,y\,p$ với mọi $x$, $y$ và mọi đường $p$ từ $x$ tới $y$, chỉ cần chứng minh $C\,x\,x\,\mathrm{refl}_x$ với mỗi $x$. Quy tắc này là **quy nạp đường**. Nó trông giống nguyên lý quy nạp của các số tự nhiên với một trường hợp, và quy tắc tính toán là bước ι của nó. @fig:idty-j vẽ ý tưởng này: một đường có một đầu mút tự do có thể được kéo lùi dọc theo chính nó cho tới khi nó trở thành đường hằng, và tính chất di chuyển theo nó.

::: figure fig:idty-j {fig=f7-idty-j width=1.0}
Quy nạp đường. Bên trái, một điểm $x$ và một đường $p$ tới một đầu mút tự do $y$, cùng tính chất $C\,x\,y\,p$ cần chứng minh. Ở giữa, đầu mút trượt lùi dọc theo $p$, và đường co lại theo nó. Bên phải, $y$ đã tới $x$ và $p$ đã trở thành $\mathrm{refl}_x$, nơi tính chất là trường hợp $c\,x$ mà J đòi hỏi. Một đường có cả hai đầu mút đều cố định thì không thể kéo lùi theo cách này.
:::

Hình vẽ cũng cho thấy quy nạp đường không cho ta điều gì. Cả hai đầu mút của đường đều di chuyển trong động cơ $C\,x\,y\,p$, hoặc ít nhất $y$ di chuyển. Một vòng $p : \mathrm{Id}_A(a, a)$ với cả hai đầu cố định tại $a$ thì không thể kéo lùi, vì khi đó động cơ phải cố định $y$ tại $a$. Vì vậy J không chứng minh rằng mỗi vòng bằng $\mathrm{refl}_a$. Mục 11.4 làm cho điều này chính xác.

Quy tắc có một dạng thứ hai, với một đầu mút cố định. Cố định $a : A$, và lấy động cơ là $C : \Pi y{:}A.\,\mathrm{Id}_A(a, y) \to \mathrm{Type}$. Từ $c : C\,a\,\mathrm{refl}_a$, quy nạp đường có gốc cho một hạng thức của $C\,y\,p$ với mọi $y$ và $p : \mathrm{Id}_A(a, y)$, với cùng quy tắc tính toán. Đây là hàm đệ quy nguyên thủy của họ quy nạp `inductive Id (α : Type) (x : α) : α → Type | refl : Id α x x`, theo nghĩa của @def:indt-recursor, với $a$ là một tham số và $y$ là một chỉ số. J không có gốc suy ra ngay từ dạng có gốc: lấy $C\,x$ làm động cơ tại điểm $x$. Chiều ngược lại cũng đúng, và @rem:idty-based đưa ra một chứng minh ngắn dùng một vũ trụ lớn hơn.

::: remark rem:idty-based (Dạng có gốc suy ra từ J)
Cho $D\,x\,y\,p$ là kiểu $\Pi C{:}(\Pi z{:}A.\,\mathrm{Id}_A(x, z) \to \mathrm{Type}).\,C\,x\,\mathrm{refl}_x \to C\,y\,p$, và $d\,x = \lambda C\,c.\,c$, một hạng thức của $D\,x\,x\,\mathrm{refl}_x$. Khi đó $\mathrm{J}_D(d, a, b, q)$ áp dụng cho $C$ và $c$ là hạng thức mà quy nạp đường có gốc đòi hỏi, và quy tắc tính toán của J cho quy tắc tính toán của nó. Họ $D$ lượng hóa trên mọi họ $C$ vào $\mathrm{Type}$, nên $D$ sống trong $\mathrm{Type}\,1$, và J phải khử vào $\mathrm{Type}\,1$. Sách HoTT đưa ra chứng minh này ở Mục 1.12 của nó [@hottbook2013].
:::

`Eq.rec` của Lean là dạng có gốc, với động cơ vào một loại bất kỳ $\mathrm{Sort}\,u$. Vì `Eq` sống trong `Prop`, một động cơ vào `Type` là một phép khử lớn từ `Prop`. Lean cho phép điều này với `Eq`, vì `Eq` có một hàm tạo không có đối số nào ngoài các tham số của nó, một quy tắc mà Chương 10 nghiên cứu. Vậy Lean có J ở dạng có gốc, với quy tắc tính toán `Eq.rec c (Eq.refl a) ≡ c` là một bước ι.

## J trong nhân kiểm tra

Nhân kiểm tra của Chương 9 đã chấp nhận khai báo của `Id` ở trên. Hàm đệ quy nguyên thủy `Id.rec.{1}` của nó là quy nạp đường có gốc với động cơ vào `Type`, và mọi phép toán trên đường của chương này là các định nghĩa dựng trên nó.

::: algorithm alg:idty-j (Kiểu đồng nhất và J trong nhân kiểm tra) {lean="none: nhân của Chương 9 không có khai báo quy nạp, nên Id và hàm đệ quy của nó không kiểm tra được bằng nhân này"}
Đầu vào: môi trường của @alg:cic-kernel với `Nat` và `Bool`. Đầu ra: môi trường với `Id`, hàm đệ quy nguyên thủy của nó và định nghĩa `J`, mỗi cái đều đã được kiểm tra.

1. Thêm khai báo của `Id`. Nhân kiểm tra xét năm điều kiện của @def:cic-inductive và tạo ra hàm tạo kiểu, hàm tạo `Id.refl` và hàm đệ quy nguyên thủy `Id.rec.{u}`.
2. Định nghĩa $\mathrm{J}\,\alpha\,C\,c\,x\,y\,p$ là $\mathrm{Id.rec}.\{1\}\,\alpha\,x\,(\lambda z\,q.\,C\,x\,z\,q)\,(c\,x)\,y\,p$, và kiểm tra thân này với kiểu của @def:idty-j.
3. Với mỗi định nghĩa sau đó bằng quy nạp đường, kiểm tra thân của nó với kiểu của nó theo cùng cách.
:::

Lệnh `idty -env` chạy thuật toán. Kết quả in ra liệt kê `Nat` và `Bool`, rồi các dòng sau trong ký hiệu của nhân kiểm tra, rồi các định nghĩa sau đó `sym`, `trans`, `ap` và `transport`:

```text
inductive Id : Π(α : Type). α → α → Type
  constructor Id.refl : Π(α : Type). Π(x : α). Id α x x
  recursor Id.rec.{1} : Π(α : Type). Π(x : α). Π(motive : Π(a : α). Id α x a → Type). motive x (Id.refl α x) → Π(a : α). Π(t : Id α x a). motive a t
def J : Π(α : Type). Π(C : Π(x : α). Π(y : α). Id α x y → Type). (Π(x : α). C x x (Id.refl α x)) → Π(x : α). Π(y : α). Π(p : Id α x y). C x y p
```

Hàm đệ quy nguyên thủy là dạng có gốc, với `x` là một tham số và đầu mút `a` là một chỉ số của động cơ. Phép kiểm tra `J` ở bước 2 cần một phép chuyển đổi: kiểu của `c x` là `C x x (Id.refl α x)`, và tiền đề phụ phải có kiểu `(λz q. C x z q) x (Id.refl α x)`, mà hai bước β biến thành cùng hạng thức đó. Quy tắc tính toán là một bước ι của nhân kiểm tra. Lệnh `idty -whnf` cho thấy nó trên hạng thức đóng `transport Nat (λ(_ : Nat). Bool) 2 2 (Id.refl Nat 2) Bool.true`, và in ra dạng chuẩn tắc đầu yếu của hạng thức này cùng các bước:

```text
Bool.true
δ transport, β, β, β, β, β, β, ι Id.rec
```

Ở đây `transport` là định nghĩa của @def:idty-transport trong mục sau. Một bước δ mở nó ra, sáu bước β đưa sáu đối số của nó vào thân, và một bước ι của `Id.rec` gặp hàm tạo `Id.refl`.

::: check chk:idty-rules
1. Hãy viết động cơ $C$ của J chứng minh $\Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Id}_A(y, x)$.
2. Vì sao khai báo của `Id` sống trong `Type` trong nhân kiểm tra, chứ không sống trong `Prop` như `Eq`?
:::
