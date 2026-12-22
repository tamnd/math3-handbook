---
title: Lời giải
source: content/F7-type-theory/13-strength/solutions.md
source_hash: "5dc2667c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tstr-ways
1. Điều kiện 1 nói rằng mọi hạng thức đóng đều chuẩn hóa, và cùng với các điều kiện 2 và 3 nó cho ra $\mathrm{Con}_T$ bằng một chứng minh mà số học Peano kiểm tra được. Nếu $T$ chứng minh được điều kiện 1 thì nó sẽ chứng minh được $\mathrm{Con}_T$, trái với @prop:tstr-second-incompleteness. Vậy $S$ phải chứng minh được nhiều hơn $T$.
2. Có, nếu $S$ diễn giải được số học Peano. Câu $\neg\mathrm{Con}_T$ nói rằng có một suy dẫn. Số học Peano chứng minh rằng nếu câu này đúng thì $S$ chứng minh được nó, và chứng minh rằng $S$ chứng minh được $\mathrm{Con}_T$. Vậy nó chứng minh rằng $\neg\mathrm{Con}_T$ làm $S$ mâu thuẫn, tức là $\mathrm{Con}_S \to \mathrm{Con}_T$.
:::

::: answer chk:tstr-canonicity
1. Ở trường hợp của đầu $h$: nó không là một tiên đề, vì không có tiên đề nào. Khi có một tiên đề, $h$ có thể là một hằng không có quy tắc nào, và hạng thức là chuẩn tắc.
2. Có. Một bước β cho ra chữ số $\underline{3}$, và `tstr -canon` in ra `numeral 3`. Một tiên đề chỉ chặn một phép tính khi một quy tắc cần giá trị của nó, chẳng hạn khi nó là tiền đề chính của một hàm đệ quy nguyên thủy.
:::

::: answer chk:tstr-set-model
1. Mỗi mệnh đề có giá trị $\emptyset$ hoặc $\{\emptyset\}$, một tập có nhiều nhất một phần tử. Hai chứng minh của nó là các phần tử của tập này, nên chúng là cùng một phần tử $\emptyset$.
2. $n = 1$. Với $k = 1$ các điều kiện là $0 \ge 0$ và $1$ là ước của $n$, nên $n$ nào cũng thỏa. Trên một phần tử chỉ có một hàm, là hàm đồng nhất, và $f^0 = f^1$.
:::

::: answer chk:tstr-strength
1. Hàm tạo `PSet.mk` nhận một kiểu `α : Type 0` làm đối số. Một kiểu `α : Type 0` là một hạng thức của `Type 1`, và một kiểu quy nạp phải nằm trong một vũ trụ chứa các kiểu của các đối số của nó. Vậy `PSet.{0}` và thương `ZFSet.{0}` của nó nằm trong `Type 1`.
2. Phần 1 với $n = 3$ dựng mô hình của $\mathrm{CIC}_3$ trong $\mathsf{ZFC}_2$, nên nó dùng hai bản số không đạt tới được $\kappa_0 < \kappa_1$.
:::

::: answer chk:tstr-weak
1. Chỉ số của $\mathrm{sup}$ phải chạy trên một kiểu. Họ gồm mọi kiểu không là một kiểu, vì $\mathrm{Type} : \mathrm{Type}$ là mâu thuẫn, nên $A$ chạy trên các kiểu nhỏ trong $U$. Khi đó $V$ là một kiểu, nhưng không nằm trong $U$.
2. Điều kiện để bằng nhau có hai phần: mỗi $f\,a$ bằng một $g\,b$ nào đó, và mỗi $g\,b$ bằng một $f\,a$ nào đó. Không có $a : \bot$ và không có $b : \bot$, nên cả hai phần đều đúng mà không có trường hợp nào phải kiểm tra.
:::

::: answer chk:tstr-link-f3
1. Trong F3, $V_\alpha \subseteq V_\beta$ với $\alpha < \beta$, nên một tập ở một tầng thấp là phần tử của mọi tầng cao hơn. Trong Lean mỗi hạng thức có một kiểu, nên một kiểu `A : Type 0` không là một hạng thức của `Type 1`. Ánh xạ `ULift` tạo một bản sao của nó trong `Type 1`.
2. Có. Theo @prop:tstr-lean-zfc, mệnh đề chỉ được phát biểu mà không chứng minh, Lean với ba vũ trụ chứng minh được $\mathrm{Con}_{\mathsf{ZFC}_1}$ bằng một phép mã hóa của $\mathsf{ZFC}_1$, và phép mã hóa này không cần tiên đề nào ngoài ba tiên đề của Lean. Các vũ trụ của Lean đóng vai trò của bản số không đạt tới được.
:::

## Lời giải

::: solution exr:tstr-two-sets
Viết một hàm $f$ trên $X$ dưới dạng danh sách $f(0)\,f(1)$. Khi đó $[\![o \to o]\!]$ có bốn phần tử $00$, $10$, $01$ và $11$: hàm hằng $0$, phép hoán đổi, hàm đồng nhất và hàm hằng $1$. Tập $[\![o \times o]\!]$ có bốn cặp $(0, 0)$, $(0, 1)$, $(1, 0)$ và $(1, 1)$. Khi đó $|[\![(o \to o) \times o]\!]| = 4 \cdot 2 = 8$. Tập $[\![o + o]\!]$ có bốn phần tử $\mathrm{inl}\,0$, $\mathrm{inl}\,1$, $\mathrm{inr}\,0$ và $\mathrm{inr}\,1$, nên $|[\![o \to o + o]\!]| = 4^2 = 16$.
:::

::: solution exr:tstr-stuck-double
Lệnh `tstr -canon 'double (choice Nat (Nonempty.intro Nat 1))'` in ra

```text
1  δ double, β, δ Nat.add, β, β  ⇒  Nat.rec.{1} (λ(_ : Nat). Nat) (choice Nat (Nonempty.intro Nat 1)) (λ(k : Nat). λ(ih : Nat). Nat.succ ih) (choice Nat (Nonempty.intro Nat 1))
stuck after 0 succ: choice blocks the reduction
```

Vòng 1 dừng lại, và nó không đếm được `Nat.succ` nào. Hạng thức `double n` mở ra thành `Nat.add n n`, và `Nat.add` đệ quy theo đối số thứ hai của nó. Ở đây đối số thứ hai là `choice Nat (Nonempty.intro Nat 1)`, tiền đề chính của `Nat.rec`, và đầu của nó là tiên đề `choice`. Trong `Nat.add (choice Nat p) 1` của @sec:tstr-canonicity, tiền đề chính là chữ số $1$, cho ra một `Nat.succ` trước khi dừng.
:::

::: solution exr:tstr-stronger
$\mathsf{PA}_2$ mạnh hơn số học Peano. Như @fig:girsn-strength của Chương 6 cho thấy, số học Peano chứng minh rằng tính chuẩn hóa của mọi hạng thức của Hệ T kéo theo $\mathrm{Con}_{\mathsf{PA}}$. Chứng minh của Tait cho tính chuẩn hóa này (@exr:stlc-tait1967) dùng các tập $\mathrm{Red}_A$ cho mọi kiểu $A$ cùng một lúc, mà tiên đề hiểu cho ra trong $\mathsf{PA}_2$ dưới dạng một tập các cặp. Vậy $\mathsf{PA}_2$ chứng minh được $\mathrm{Con}_{\mathsf{PA}}$.

$\mathsf{ZFC}_1$ mạnh hơn ZFC. Theo @thm:cum-inaccessible-model, $V_\kappa$ là một mô hình của ZFC với một bản số không đạt tới được $\kappa$, nên $\mathsf{ZFC}_1$ chứng minh được $\mathrm{Con}_{\mathsf{ZFC}}$.

Lean mạnh hơn ZFC, theo @prop:tstr-lean-zfc, mệnh đề chỉ được phát biểu mà không chứng minh.

$\mathrm{CIC}_3$, cùng với luật bài trung và TTDA, mã hóa $\mathsf{ZFC}_1$ theo Định lý 20 của Werner với $n = 1$, điều mà Werner đã dự liệu, nên nó sẽ mạnh ít nhất bằng $\mathsf{ZFC}_1$. Carneiro đọc phép mã hóa này như một chứng minh của $\mathrm{Con}_{\mathsf{ZFC}_1}$ trong $\mathrm{CIC}_3$, và khẳng định này làm $\mathrm{CIC}_3$ mạnh hơn [@carneiro2019]. Phần 1 với $n = 3$ chặn nó từ phía trên: nó phi mâu thuẫn nếu $\mathsf{ZFC}_2$ phi mâu thuẫn.
:::

::: solution exr:tstr-count-functionals
$|[\![(o \to o) \to o]\!]| = 2^4 = 16$ và $|[\![(o \to o) \to o \to o]\!]| = 4^4 = 256$, đúng như `tstr -card '(o->o)->o'` và `tstr -card '(o->o)->o->o'` in ra. Một hạng thức đóng kiểu $N$ có giá trị bằng giá trị của dạng chuẩn tắc của nó theo @thm:tstr-set-model. Theo @lem:stlc-closed-normal, dạng chuẩn tắc của nó là một chữ số $\overline{n}$ hoặc $\lambda f{:}o \to o.f$, và cái sau có giá trị $f \mapsto f$ của $\overline{1}$. Giá trị của $\overline{n}$ là $f \mapsto f^n$, chính là hàng $n$ của bảng ở @sec:tstr-set-model. Bảng đó có ba hàng khác nhau: hàng của $0$, các hàng của các số lẻ, và các hàng của các số chẵn từ $2$ trở đi. Vậy ba trong số 256 phần tử là giá trị của các hạng thức đóng.
:::

::: solution exr:tstr-canonicity-bool
Cho $t : \mathrm{Bool}$ là đóng. Theo @thm:cic-sn và @thm:cic-subject-reduction, $t$ rút gọn về một hạng thức chuẩn tắc đóng $t' : \mathrm{Bool}$. Theo bổ đề hình dạng trong chứng minh của @thm:tstr-canonicity, $t'$ là một hàm tạo của `Bool` áp dụng vào các đối số. Các hàm tạo $\mathrm{Bool.true}$ và $\mathrm{Bool.false}$ không nhận đối số nào, nên $t'$ là một trong hai, và $t \equiv t'$. Hai hàm tạo này là các dạng chuẩn tắc khác nhau, nên theo @thm:cic-confluence chúng không bằng nhau theo định nghĩa, và $t$ bằng đúng một trong hai.
:::

::: solution exr:tstr-propext-model
Kiểu này là một kiểu Π vào một mệnh đề, nên theo cách đọc của @sec:tstr-set-model, giá trị của nó là $\{\emptyset\}$ đúng khi $[\![(a \leftrightarrow b) \to a = b]\!]$ khác rỗng với mọi $a, b \in \{\emptyset, \{\emptyset\}\}$. Kiểu bên trong này lại là một kiểu Π vào một mệnh đề, với giá trị $\{\emptyset\}$ nếu $[\![a \leftrightarrow b]\!]$ rỗng hoặc $[\![a = b]\!]$ khác rỗng. Nếu $[\![a \leftrightarrow b]\!]$ khác rỗng thì $a$ và $b$ cùng rỗng hoặc cùng khác rỗng, nên $a = b$ và $[\![a = b]\!] = \{\emptyset\}$. Vậy mỗi kiểu bên trong có giá trị $\{\emptyset\}$, và kiểu của `propext` cũng vậy.

Với kiểu thứ hai, lấy $a \in \{\emptyset, \{\emptyset\}\}$. Ở đây $[\![\mathrm{True}]\!] = \{\emptyset\}$ và $[\![\mathrm{False}]\!] = \emptyset$. Nếu $a = \{\emptyset\}$ thì $[\![a = \mathrm{True}]\!] = \{\emptyset\}$, và vế trái của phép tuyển có một phần tử. Nếu $a = \emptyset$ thì vế phải có một phần tử. Vậy phép tuyển khác rỗng với mỗi $a$, và kiểu Π có giá trị $\{\emptyset\}$. Chứng minh trong mô hình tách thành hai trường hợp, điều mà logic cổ điển của ZFC cho phép.
:::

::: solution exr:tstr-uip-model
UIP nói rằng với mọi $A$, mọi $a, b : A$ và mọi $p, q : \mathrm{Id}_A(a, b)$, kiểu $\mathrm{Id}(p, q)$ có một phần tử. Trong mô hình, $p$ và $q$ là các phần tử của $[\![\mathrm{Id}_A(a, b)]\!] \subseteq \{\emptyset\}$, nên $p = q = \emptyset$, và $[\![\mathrm{Id}(p, q)]\!] = \{\emptyset\}$. Mỗi thừa số của tích có một phần tử, nên tích có một phần tử. Các quy tắc của kiểu đồng nhất đều đúng: $\mathrm{refl}_a$ có giá trị $\emptyset$, và J chỉ cần một giá trị tại một phần tử của $\mathrm{Id}_A(a, b)$, nơi $a = b$ và chứng minh là $\emptyset$, giá trị của $\mathrm{refl}_a$. Vậy J nhận giá trị của đối số của nó tại $\mathrm{refl}$.

Phủ định của UIP là kiểu Π từ UIP vào $\bot$. Giá trị của UIP khác rỗng và $[\![\bot]\!] = \emptyset$, nên phủ định có giá trị $\emptyset$, và không có hạng thức đóng nào có kiểu này. Theo @thm:idty-hofmann-streicher, UIP cũng không có chứng minh. Vậy UIP độc lập với các quy tắc: cả UIP lẫn phủ định của nó đều không chứng minh được. Một lý thuyết có thể thêm UIP, như Lean làm, hoặc thêm một nguyên lý mâu thuẫn với nó, chẳng hạn tính đơn trị ở Chương 11.
:::

::: solution exr:tstr-separate-k3
Với $k = 3$, các điều kiện là $m \ge 2$ và $1$, $2$ và $3$ đều là ước của $n - m$, tức là $6$ là ước của $n - m$. Với $m < n \le 10$ các cặp là $(2, 8)$, $(3, 9)$ và $(4, 10)$. Với chu trình $f : 0 \mapsto 1 \mapsto 2 \mapsto 0$, $f^3$ là hàm đồng nhất, nên $f^8 = f^2$. Với $g(x) = \min(x + 1, 2)$, $g^2$ gửi mọi điểm về $2$, và $g^8$ cũng vậy. Trong cả hai trường hợp $f^2 = f^8$, đúng như mệnh đề nói.
:::

::: solution exr:tstr-existence
Theo @thm:cic-sn, $p$ rút gọn về một hạng thức chuẩn tắc đóng cùng kiểu. Theo bổ đề hình dạng trong chứng minh của @thm:tstr-canonicity, nó là $\mathrm{Exists.intro}\,m\,q$ với $m : \mathrm{Nat}$ và $q : \mathrm{Nat.add}\,m\,m = \underline{6}$. Hạng thức $m$ đóng và chuẩn tắc, nên nó là một chữ số $\underline{j}$. Chứng minh $q$ là một hạng thức chuẩn tắc đóng kiểu `Eq`, nên nó là $\mathrm{Eq.refl}$, và kiểu của nó buộc $\mathrm{Nat.add}\,\underline{j}\,\underline{j} \equiv \underline{6}$. Theo tính chính tắc, điều này chỉ đúng khi $j = 3$. Vậy chương trình chuẩn hóa $p$ và đọc đối số thứ nhất của `Exists.intro`, là $\underline{3}$.

Chương trình chạy bên ngoài phép tính: hàm đệ quy nguyên thủy của `Exists` chỉ khử vào `Prop`, nên không có hạng thức nào của phép tính trích ra được $m$. Với `Classical.choice`, dạng chuẩn tắc của $p$ có thể bị kẹt tại một tiên đề, như trong @prop:tstr-choice-breaks-canonicity: một hàm đệ quy nguyên thủy mà tiền đề chính có tiên đề ở đầu. Khi đó nó không là $\mathrm{Exists.intro}\,m\,q$, và chương trình không có nhân chứng nào để đọc.
:::

::: solution exr:tstr-sound-compute
Phép kiểm thử `TestSound` chạy `Sound` trên mỗi hạng thức của `tstr.Terms` với $k = 1, 2, 3$, và kiểm tra rằng mỗi hạng thức và dạng chuẩn tắc của nó có giá trị bằng nhau tại mỗi môi trường. Lệnh `tstr -k 2 -sound` in ra bảng của @sec:tstr-set-model, và `go test ./F7/tstr/` chạy qua.

Với $k = 2$, các hạng thức `2` và `mult 2 2` có các dạng chuẩn tắc $\overline{2}$ và $\overline{4}$, khác nhau, nhưng chúng nhận cùng một giá trị. Mệnh đề dự đoán điều này: $m = 2 \ge k - 1 = 1$, và cả $1$ lẫn $2$ đều là ước của $n - m = 2$. Hàm `Predicted(2, 2, 4)` trả về true, và các hàng của $2$ và $4$ trong bảng của `tstr -k 2 -table 5` bằng nhau. Các cặp $(2, 16)$ và $(4, 16)$, từ hạng thức `2 2 2`, cũng nhận giá trị bằng nhau, đúng như quy tắc dự đoán. Phép kiểm thử `TestPredicted` kiểm tra quy tắc với các giá trị tính được cho $k \le 3$, $m \le 14$ và $n \le 16$.
:::

::: solution exr:tstr-lean-zfset
Hai lệnh in ra

```text
ZFSet.{u} : Type (u + 1)
Cardinal.IsInaccessible.univ : Cardinal.univ.{u_1, u_2}.IsInaccessible
```

Vậy `ZFSet.{u}` nằm trong `Type (u + 1)`, cao hơn một vũ trụ so với các kiểu `α : Type u` mà `PSet.mk` nhận làm nhánh. Định lý nói rằng `Cardinal.univ.{u_1, u_2}` là không đạt tới được. Bản số này là bản số của `Cardinal.{u_1}`, được nâng lên một vũ trụ cao hơn. Chứng minh dùng định lý tại các mức 0 và 1, và `Cardinal.mk_cardinal`:

```lean
import Mathlib

example : Type 1 := ZFSet.{0}

example : Cardinal.IsInaccessible Cardinal.univ.{0, 1} :=
  Cardinal.IsInaccessible.univ

example : Cardinal.mk Cardinal.{0} = Cardinal.univ.{0, 1} :=
  Cardinal.mk_cardinal
```

Lean 4.36.0 cùng Mathlib chấp nhận ba ví dụ. Trong mô hình tập hợp, `Type 0` là $V_{\kappa_0}$, và các bản số của `Type 0` là các bản số nhỏ hơn $\kappa_0$. Vậy `Cardinal.univ.{0, 1}` được đọc là $\kappa_0$ của @fig:tstr-universes, một phần tử của `Type 1`, và Lean chứng minh được rằng nó không đạt tới được.
:::

::: solution exr:tstr-system-t
Cho $u$ là một hạng thức chuẩn tắc đóng kiểu $\mathbb{N}$, và viết $u = h\,a_1 \cdots a_k$ với $h$ không là một phép áp dụng. Đầu $h$ không là một biến, vì $u$ đóng. Nếu $h$ là một λ thì $k = 0$ sẽ cho một kiểu mũi tên, và $k > 0$ sẽ cho một β-redex. Nếu $h = R_A$ thì mọi đối số của nó đều có mặt, và đối số cuối, $a_3$, là một hạng thức chuẩn tắc đóng kiểu $\mathbb{N}$, nhỏ hơn $u$. Theo quy nạp trên kích thước, nó là $0$ hoặc $S\,n$, nên một bước của $R_A$ áp dụng được cho $u$, trái với tính chuẩn tắc. Vậy $h$ là $0$, với $k = 0$, hoặc $S$, với $k = 1$ và $a_1$ là một hạng thức chuẩn tắc đóng kiểu $\mathbb{N}$. Theo quy nạp, $u$ là một chữ số.

Mỗi hạng thức có kiểu của Hệ T đều chuẩn hóa mạnh theo @exr:stlc-tait1967, và phép rút gọn bảo toàn kiểu và tính đóng. Vậy mỗi hạng thức đóng kiểu $\mathbb{N}$ rút gọn về một chữ số. Tính hợp lưu của Hệ T làm chữ số đó là duy nhất.

Với một hạng thức đóng $t$ cố định, số học Peano chứng minh được tính khả quy của mỗi hạng thức con của $t$, vì $t$ có hữu hạn kiểu và các tập $\mathrm{Red}_A$ cho các kiểu này được cho bởi các công thức cố định. Vậy nó chứng minh được rằng $t$ rút gọn về một chữ số. Giả sử nó chứng minh được điều này cho mọi hạng thức đóng cùng một lúc. Khi đó hàm $d$ gửi $i$ tới số lớn hơn một đơn vị so với chữ số của $t_i\,\underline{i}$, trong đó $t_i$ là hạng thức đóng kiểu $\mathbb{N} \to \mathbb{N}$ có mã $i$, sẽ chứng minh được là toàn phần. Theo @thm:indt-system-t-pa, một $t_j$ nào đó định nghĩa $d$, và khi đó $d(j)$ vừa là chữ số của $t_j\,\underline{j}$ vừa lớn hơn nó một đơn vị.
:::

::: solution exr:tstr-set-model-sums
Đọc $[\![A \times B]\!] = [\![A]\!] \times [\![B]\!]$ và $[\![A + B]\!] = (\{0\} \times [\![A]\!]) \cup (\{1\} \times [\![B]\!])$. Các giá trị là $[\![\langle M, N \rangle]\!]\rho = ([\![M]\!]\rho, [\![N]\!]\rho)$, với $[\![\mathrm{fst}\,M]\!]\rho$ và $[\![\mathrm{snd}\,M]\!]\rho$ là thành phần thứ nhất và thứ hai của $[\![M]\!]\rho$, $[\![\mathrm{inl}\,M]\!]\rho = (0, [\![M]\!]\rho)$ và $[\![\mathrm{inr}\,M]\!]\rho = (1, [\![M]\!]\rho)$. Với $\mathrm{case}\,M\,\mathrm{of}\,\mathrm{inl}\,x \Rightarrow N_1 \mid \mathrm{inr}\,y \Rightarrow N_2$, giá trị là $[\![N_1]\!]\rho[x \mapsto a]$ nếu $[\![M]\!]\rho = (0, a)$, và $[\![N_2]\!]\rho[y \mapsto b]$ nếu $[\![M]\!]\rho = (1, b)$.

Phần 1 mở rộng được bằng cùng phép quy nạp: mỗi hạng thức mới có giá trị nằm trong tập của kiểu của nó. Bổ đề thế cũng mở rộng được bằng quy nạp. Với các dạng mới, cả hai vế áp dụng cùng một phép toán lên giá trị của các phần, và trong một biểu thức case các biến buộc $x$ và $y$ được xử lý như với λ. Khi đó các quy tắc β đều đúng: $[\![\mathrm{fst}\,\langle M, N \rangle]\!]\rho$ là thành phần thứ nhất của $([\![M]\!]\rho, [\![N]\!]\rho)$, tức là $[\![M]\!]\rho$, và tương tự cho $\mathrm{snd}$. Với một biểu thức case trên $\mathrm{inl}\,M$, giá trị là $[\![N_1]\!]\rho[x \mapsto [\![M]\!]\rho]$, mà theo bổ đề thế chính là $[\![N_1[x := M]]\!]\rho$. Biểu thức case trên $\mathrm{inr}\,M$ cũng vậy. Một bước bên trong một hạng thức bảo toàn giá trị, như trong chứng minh của định lý.
:::

::: solution exr:tstr-em-model
Lấy $p \in \{\emptyset, \{\emptyset\}\}$. Nếu $p = \{\emptyset\}$ thì vế trái của $p \vee \neg p$ có phần tử $\emptyset$. Nếu $p = \emptyset$ thì $\neg p$ là kiểu Π $p \to \bot$ vào một mệnh đề trên tập rỗng $[\![p]\!]$, nên giá trị của nó là $\{\emptyset\}$, và vế phải có một phần tử. Vậy $p \vee \neg p$ khác rỗng với mỗi $p$, và kiểu Π có giá trị $\{\emptyset\}$.

Điều này phù hợp với định lý Diaconescu. Theo @thm:lkern-diaconescu, `propext`, `Classical.choice` và tính ngoại diên của hàm chứng minh được luật bài trung. Hai cái đầu đúng trong mô hình theo @prop:tstr-axioms-sound, và tính ngoại diên của hàm đúng vì các hàm được đọc là các hàm tập hợp. Khi đó một mô hình đúng đắn của các tiên đề cũng phải thỏa luật bài trung. Chứng minh trực tiếp dùng phép phân tích trường hợp theo $p$, vốn là logic cổ điển trong ZFC.
:::

::: solution exr:tstr-quot-stuck
Hạng thức có kiểu `Nat`, vì động cơ `fun _ _ => Nat` là hằng, và nó đóng. Một bước ι trên `Eq.rec` cần tiền đề chính `h` rút gọn về `Eq.refl`. Đầu của `h` là `Quot.sound`, một tiên đề không có quy tắc rút gọn nào, nên `h` không rút gọn về `Eq.refl`. Lean cũng chấp nhận bước ι khi hai chỉ số bằng nhau theo định nghĩa, tức là khi `Quot.mk r true ≡ Quot.mk r false`. Hằng `Quot.mk` không có quy tắc rút gọn nào, nên hai hạng thức này chỉ bằng nhau nếu `true ≡ false`. Chúng là các hàm tạo khác nhau của `Bool`, nên chúng không bằng nhau theo phần 1 của @thm:cic-confluence. Vậy hạng thức bị kẹt với `Eq.rec` ở đầu, và như trong chứng minh của @prop:tstr-choice-breaks-canonicity, nó không có hạng thức rút gọn chung nào với một chữ số.

Trong Lean 4.36.0, với hạng thức được đặt tên `q`, `#reduce q` in ra `h ▸ 5`, và `#print axioms q` liệt kê `[Quot.sound]`. Chứng minh `rfl` của `q = 5` thất bại với lỗi không khớp kiểu, và `decide` bị kẹt tại `q.beq 5`. Như trong @sec:tstr-canonicity, mệnh đề vẫn đúng:

```lean
def r : Bool → Bool → Prop := fun _ _ => True

theorem h : Quot.mk r true = Quot.mk r false := Quot.sound trivial

def q : Nat := @Eq.rec (Quot r) (Quot.mk r true) (fun _ _ => Nat) 5 (Quot.mk r false) h

example : q = 5 := by simp [q]
```
:::

::: solution exr:tstr-infinite-faithful
Cho $x_0, x_1, x_2, \ldots$ là các phần tử khác nhau của $X$, chúng tồn tại vì $X$ vô hạn. Đặt $f(x_i) = x_{i+1}$ với mỗi $i$, và $f(x) = x$ với các phần tử còn lại. Khi đó $f^m(x_0) = x_m$ và $f^n(x_0) = x_n$, và $x_m \ne x_n$ với $m \ne n$. Vậy các giá trị $f \mapsto f^m$ và $f \mapsto f^n$ khác nhau tại $f$.

Nếu hai hạng thức đóng kiểu $N$ bằng nhau theo βη thì chúng có cùng giá trị trên mỗi $X$ theo @thm:tstr-set-model. Với chiều ngược lại, theo @lem:stlc-closed-normal mỗi hạng thức đóng kiểu $N$ bằng theo β với một chữ số $\overline{n}$ hoặc với $\lambda f{:}o \to o.f$, và cái sau là dạng rút gọn η của $\overline{1}$. Vậy mỗi hạng thức bằng theo βη với một chữ số. Cho hai hạng thức bằng theo βη lần lượt với $\overline{m}$ và $\overline{n}$, với $m < n$. Trên một tập có $k = m + 2$ phần tử, $m < k - 1$, nên theo @prop:tstr-finite-model hai giá trị khác nhau. Vậy các hạng thức có cùng giá trị trên mọi $X$ hữu hạn đều bằng nhau theo βη.
:::

::: solution exr:tstr-werner1997
Định nghĩa $x \approx y$ bằng đệ quy theo $x$, và bên trong đó bằng đệ quy theo $y$: với $x = \mathrm{sup}\,A\,f$ và $y = \mathrm{sup}\,B\,g$,
$$ x \approx y \;:=\; (\forall a{:}A.\ \exists b{:}B.\ f\,a \approx g\,b) \wedge (\forall b{:}B.\ \exists a{:}A.\ f\,a \approx g\,b) , \qquad z \in \mathrm{sup}\,B\,g \;:=\; \exists b{:}B.\ z \approx g\,b . $$
Tính phản xạ, bằng quy nạp theo $x$: với mỗi $a$, lấy $b = a$, và $f\,a \approx f\,a$ theo giả thiết quy nạp. Tính đối xứng, bằng quy nạp theo $x$ cho mọi $y$: định nghĩa với $x$ và $y$ đổi chỗ sẽ hoán đổi hai phần của nó, và giả thiết quy nạp biến $f\,a \approx g\,b$ thành $g\,b \approx f\,a$. Tính bắc cầu, bằng quy nạp theo $x$ cho mọi $y$ và $z$: cho $x \approx y$, $y \approx z$ và $z = \mathrm{sup}\,C\,h$. Với $a : A$ có $b$ sao cho $f\,a \approx g\,b$ và rồi có $c$ sao cho $g\,b \approx h\,c$, nên $f\,a \approx h\,c$ theo giả thiết quy nạp cho $f\,a$. Phần còn lại cũng vậy. Với tính bắc cầu và tính đối xứng, $z \approx z'$ và $z \in y$ cho ra $z' \in y$.

Tiên đề ngoại diên: cho $z \in x \leftrightarrow z \in y$ với mọi $z$, với $x = \mathrm{sup}\,A\,f$ và $y = \mathrm{sup}\,B\,g$. Với $a : A$, $f\,a \in x$ theo tính phản xạ, nên $f\,a \in y$, điều này cho ra $b$ sao cho $f\,a \approx g\,b$. Phần còn lại cũng vậy, nên $x \approx y$. Tập rỗng là $\mathrm{sup}\,\bot\,e$, với $e$ là hàm từ kiểu rỗng, và $z \in \mathrm{sup}\,\bot\,e$ đòi hỏi một phần tử của $\bot$, nên nó không bao giờ đúng. Với tiên đề cặp, cho $x$ và $y$, đặt $p = \mathrm{sup}\,\mathrm{Bool}\,g$ với $g\,\mathrm{true} = x$ và $g\,\mathrm{false} = y$. Khi đó $z \in p$ đúng khi và chỉ khi $z \approx x$ hoặc $z \approx y$.
:::

::: solution exr:tstr-aczel1978
Định nghĩa tập kế tiếp $s(x)$ của $x = \mathrm{sup}\,A\,f$ là $\mathrm{sup}\,(A + 1)\,f'$, với $f'\,(\mathrm{inl}\,a) = f\,a$ và $f'\,(\mathrm{inr}\,\ast) = x$. Các phần tử của nó là các phần tử của $x$ và chính $x$, nên $s(x) = x \cup \{x\}$. Các tập bằng nhau có các tập kế tiếp bằng nhau: nếu $x \approx y$ với $y = \mathrm{sup}\,B\,g$, thì mỗi nhánh $\mathrm{inl}\,a$ của $s(x)$ khớp với một nhánh $\mathrm{inl}\,b$ của $s(y)$ nhờ $x \approx y$, và nhánh $\mathrm{inr}\,\ast$ khớp với $\mathrm{inr}\,\ast$, vì $x \approx y$. Chiều còn lại cũng vậy. Khi đó $\mathrm{en}\,0 = \mathrm{sup}\,\bot\,e$ và $\mathrm{en}\,(n + 1) = s(\mathrm{en}\,n)$, bằng hàm đệ quy nguyên thủy của `Nat` vào $V$.

Với $\emptyset \in \omega$, lấy nhánh $0$: $\emptyset \approx \mathrm{en}\,0$ theo tính phản xạ. Cho $x \in \omega$, tức là $x \approx \mathrm{en}\,n$ với một $n$ nào đó. Khi đó $s(x) \approx s(\mathrm{en}\,n) = \mathrm{en}\,(n + 1)$, nên $s(x) \in \omega$ nhờ nhánh $n + 1$.

Chứng minh dùng $\mathrm{Nat} : U$ trong định nghĩa của $\omega$, vì $\mathrm{sup}$ nhận một kiểu của $U$ làm kiểu các nhánh. Nó cũng dùng $\bot : U$ cho tập rỗng và việc $U$ đóng với $A + 1$ cho tập kế tiếp.
:::
