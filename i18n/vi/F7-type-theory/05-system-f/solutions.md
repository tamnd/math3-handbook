---
title: Lời giải
source: content/F7-type-theory/05-system-f/solutions.md
source_hash: "eb01b144"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sysf-rules
1. $\mathrm{id} = \Lambda X.\lambda x{:}X.x$ có kiểu $\forall X.X \to X$ nhờ var, ${\to}\mathrm{I}$ và ${\forall}\mathrm{I}$. Khi đó ${\forall}\mathrm{E}$ với $B = \forall X.X \to X$ cho $\vdash \mathrm{id}\,[\forall X.X \to X] : (\forall X.X \to X) \to \forall X.X \to X$, và ${\to}\mathrm{E}$ với bản sao thứ hai của $\mathrm{id}$ cho kiểu $\forall X.X \to X$. `sysf -check` in ra cùng cây đó với $\mathrm{id}$ là một lá.
2. $\forall W.X \to W \to Y$: biến ràng buộc $Y$ được đổi tên, để $Y$ được thế vào không bị bắt.
3. Một bước $\beta\forall$ tới $(\lambda x{:}A.x)\,N$, rồi một bước $\beta$ tới $N$. Các bản xóa kiểu là $(\lambda x.x)\,|N|$, lại $(\lambda x.x)\,|N|$, và $|N|$.
:::

::: answer chk:sysf-encodings
1. $\mathrm{and} = \lambda a{:}\mathrm{Bool}.\lambda b{:}\mathrm{Bool}.a\,[\mathrm{Bool}]\,b\,\mathrm{false}$.
2. Nó không có dạng $\Lambda X.\lambda f.\lambda x.f^n x$, vì nó không có $\lambda x$. Áp dụng cho $[A]$, $f$ và $a$, nó cho $f\,a$, như $\overline{1}$; khai triển η của nó là $\overline{1}$.
3. $\mathrm{cons}\,[A]\,a\,(\mathrm{cons}\,[A]\,b\,(\mathrm{nil}\,[A]))$. Phép nối danh sách cho $\Lambda X.\lambda c{:}A \to X \to X.\lambda n{:}X.c\,a\,(c\,b\,n)$, dạng chuẩn tắc của $[a, b]$; `sysf -norm` tìm ra nó trong $26$ bước với $a = \overline{1}$, $b = \overline{2}$.
:::

::: answer chk:sysf-logic
1. $\lambda p{:}A \wedge B.\Lambda X.\lambda k{:}B \to A \to X.p\,[X]\,(\lambda a{:}A.\lambda b{:}B.k\,b\,a)$.
2. $\Lambda X.\lambda k{:}(\forall Y.Y \to X).k\,[\forall Z.Z \to Z]\,\mathrm{id}$, theo phần 4 của @prop:sysf-connectives với $B = \forall Z.Z \to Z$ và $M = \mathrm{id}$. Công thức nói rằng có một mệnh đề nào đó đúng, và $\forall Z.Z \to Z$ là một mệnh đề đúng.
3. Nếu không, quy tắc chứng minh quá nhiều. Với $A = Y$, $C = Y$ và $N = y$, nó sẽ biến một chứng minh đóng của $\exists Y.Y$ thành một chứng minh của $Y$ không có giả thiết mở nào, và ${\forall}\mathrm{I}$ khi đó sẽ cho một chứng minh đóng của $\bot$. Viết bằng hạng thức, $P\,[Y]$ chờ một đối số có kiểu $\forall Y'.Y' \to Y$, sau khi đổi tên biến ràng buộc, và $\Lambda Y.\lambda y{:}Y.y$ không có kiểu này.
:::

::: answer chk:sysf-parametricity
1. Với mọi kiểu đóng $B$, $C$, mọi $R : B \leftrightarrow C$ và mọi $(b, c), (b', c') \in R$: $(f\,[B]\,b\,b', g\,[C]\,c\,c') \in R$.
2. Nếu $u =_\beta b$ và $u =_\beta u'$ thì $u' =_\beta b$, vì $=_\beta$ là một quan hệ tương đương; điều tương tự đúng với $v$.
3. Cả hai vế đều β-bằng $\mathrm{nil}\,[C]$: ảnh qua map của danh sách rỗng là rỗng. Mệnh đề không nói gì thêm với $r$ này.
:::

## Bài tập

::: solution exr:sysf-derive
Với $\mathrm{id}\,[\mathrm{Bool}]\,\mathrm{true}$: ${\to}\mathrm{E}$ với các tiền đề $\vdash \mathrm{id}\,[\mathrm{Bool}] : \mathrm{Bool} \to \mathrm{Bool}$, nhờ ${\forall}\mathrm{E}$ từ $\vdash \mathrm{id} : \forall X.X \to X$, và $\vdash \mathrm{true} : \mathrm{Bool}$, nhờ ${\forall}\mathrm{I}$ trên hai ${\to}\mathrm{I}$ trên var $x : X, y : X \vdash x : X$. Với $\mathrm{comp}$: trong ngữ cảnh $g : Y \to Z, f : X \to Y, x : X$, ${\to}\mathrm{E}$ cho $f\,x : Y$ rồi $g\,(f\,x) : Z$; ba ${\to}\mathrm{I}$ cho $(Y \to Z) \to (X \to Y) \to X \to Z$ trong ngữ cảnh rỗng, và ba ${\forall}\mathrm{I}$, có điều kiện phụ thỏa vì ngữ cảnh rỗng, cho kiểu cần tìm. `sysf -check` in $\mathrm{id}$ và $\mathrm{true}$ ra như các lá `def`.
:::

::: solution exr:sysf-typable
1. $\forall X.X \to (X \to X) \to X$.
2. Nó thất bại ở ${\to}\mathrm{E}$: $x$ có kiểu $\forall X.X \to X$, không phải một kiểu mũi tên. Hạng thức cần một thể hiện, như trong $x\,[\forall X.X \to X]\,x$.
3. Nó thất bại ở ${\forall}\mathrm{E}$: $x$ có kiểu $X$, không phải một kiểu $\forall X.A$.
:::

::: solution exr:sysf-bool-ops
$\mathrm{or} = \lambda a{:}\mathrm{Bool}.\lambda b{:}\mathrm{Bool}.a\,[\mathrm{Bool}]\,\mathrm{true}\,b$. Theo thứ tự chuẩn tắc, $\mathrm{or}\,\mathrm{false}\,\mathrm{true}$ đi hai bước $\beta$ tới $\mathrm{false}\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{true}$, một bước $\beta\forall$ tới $(\lambda x{:}\mathrm{Bool}.\lambda y{:}\mathrm{Bool}.y)\,\mathrm{true}\,\mathrm{true}$, và hai bước $\beta$ tới $\mathrm{true}$: $4$ bước $\beta$ và $1$ bước $\beta\forall$, như `sysf -norm` in ra.
:::

::: solution exr:sysf-exp
1. Trong $\mathrm{exp}_1$, $n\,[\mathrm{Nat}] : (\mathrm{Nat} \to \mathrm{Nat}) \to \mathrm{Nat} \to \mathrm{Nat}$ và $\mathrm{mul}\,m : \mathrm{Nat} \to \mathrm{Nat}$. Trong $\mathrm{exp}_2$, $m\,[X] : (X \to X) \to X \to X$, chính là $(X \to X) \to (X \to X)$, nên $n\,[X \to X]\,(m\,[X]) : (X \to X) \to X \to X$, và ${\forall}\mathrm{I}$ cho $\mathrm{Nat}$. Theo @prop:sysf-numerals, $\mathrm{exp}_1\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta (\mathrm{mul}\,\overline{m})^n\,\overline{1} \twoheadrightarrow_\beta \overline{m^n}$. Với $\mathrm{exp}_2$, $\overline{m}\,[X]\,f \twoheadrightarrow_\beta \lambda x{:}X.f^m x$ và $\overline{m}\,[X]\,(\lambda x{:}X.f^j x) \twoheadrightarrow_\beta \lambda x{:}X.f^{jm} x$. Vậy bằng quy nạp theo $n \ge 1$, việc áp dụng $n$ lần $\overline{m}\,[X]$ cho $f$ cho ra $\lambda x{:}X.f^{m^n} x$, và $\mathrm{exp}_2\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \overline{m^n}$. Với $n = 0$, việc áp dụng $0$ lần cho $f$, nên $\mathrm{exp}_2\,\overline{m}\,\overline{0} \twoheadrightarrow_\beta \Lambda X.\lambda f{:}X \to X.f$, hạng thức chuẩn tắc thừa ra của @prop:sysf-booleans. Nó là một dạng chuẩn tắc khác $\overline{1}$, nên theo @thm:sysf-church-rosser nó không β-bằng $\overline{1}$, dù $\overline{1}$ là khai triển η của nó.
2. Trên $\overline{2}$, $\overline{3}$: $\mathrm{exp}_1$ mất $206$ bước ($160$ $\beta$, $46$ $\beta\forall$), còn $\mathrm{exp}_2$ mất $24$ ($16$ $\beta$, $8$ $\beta\forall$). Cách thứ nhất dựng mỗi lũy thừa thành một số bằng phép cộng lặp lại; cách thứ hai hợp thành các bộ lặp, và số $\overline{8}$ chỉ xuất hiện trong dạng chuẩn tắc.
3. Không hạng thức nào, với một $N_A$ chung cho tất cả. Bản xóa kiểu $\lambda m.\lambda n.n\,(\mathrm{mul}\,m)\,\overline{1}$ cần $n : N_{N_A}$, và bản xóa kiểu $\lambda m.\lambda n.n\,m$ của $\mathrm{exp}_2$ cần $m : N_A$ và $n : N_{A \to A}$. Trong Hệ F, một số duy nhất được dùng ở cả hai kiểu.
:::

::: solution exr:sysf-sum-swap
$\mathrm{swap} = \Lambda A.\Lambda B.\lambda s{:}A + B.s\,[B + A]\,(\mathrm{inr}\,[B]\,[A])\,(\mathrm{inl}\,[B]\,[A])$; hàm thứ nhất có kiểu $A \to B + A$ và hàm thứ hai có kiểu $B \to B + A$. Khi đó $\mathrm{swap}\,[A]\,[B]\,(\mathrm{inl}\,[A]\,[B]\,a) \twoheadrightarrow_\beta \mathrm{inl}\,[A]\,[B]\,a\,[B + A]\,(\mathrm{inr}\,[B]\,[A])\,(\mathrm{inl}\,[B]\,[A]) \twoheadrightarrow_\beta \mathrm{inr}\,[B]\,[A]\,a$. Với $\overline{2}$, `sysf -norm` mất $12$ bước ($5$ $\beta$, $7$ $\beta\forall$) để tới dạng chuẩn tắc của $\mathrm{inr}\,[\mathrm{Bool}]\,[\mathrm{Nat}]\,\overline{2}$.
:::

::: solution exr:sysf-two-points
$R$ đóng dưới phép chuyển đổi, $(\mathrm{true}, b) \in R$ vì $\mathrm{true}\,[B]\,b\,c =_\beta b$, và $(\mathrm{false}, c) \in R$. Theo @thm:sysf-abstraction, $(M, M) \in [\![\forall X.X \to X \to X]\!]$. Điều 3 với $\mathrm{Bool}$, $B$ và $R$, cùng điều 2 dùng hai lần, cho $(M\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{false}, M\,[B]\,b\,c) \in R$, chính là khẳng định.
:::

::: solution exr:sysf-exists
1. Lấy $A = Y \times (Y \to \mathrm{Bool})$, $B = \mathrm{Bool}$ và $M = \mathrm{pair}\,[\mathrm{Bool}]\,[\mathrm{Bool} \to \mathrm{Bool}]\,\mathrm{true}\,\mathrm{not}$, có kiểu $A[Y := \mathrm{Bool}]$.
2. $\mathrm{run} = \lambda p{:}T.p\,[\mathrm{Bool}]\,(\Lambda Y.\lambda q{:}Y \times (Y \to \mathrm{Bool}).\mathrm{snd}\,[Y]\,[Y \to \mathrm{Bool}]\,q\,(\mathrm{fst}\,[Y]\,[Y \to \mathrm{Bool}]\,q))$, phép loại bỏ với $C = \mathrm{Bool}$. `sysf -norm` mất $31$ bước ($18$ $\beta$, $13$ $\beta\forall$) để tới $\mathrm{false}$, giá trị của $\mathrm{not}\,\mathrm{true}$.
3. Trạng thái có kiểu $Y$. Để trả nó về, phép loại bỏ cần $C = Y$, và điều kiện phụ cấm $Y$ xuất hiện trong $C$. Một chương trình chỉ có thể dùng trạng thái qua phương thức. Đây là cách một kiểu $\exists Y.A$ che giấu kiểu của dữ liệu.
:::

::: solution exr:sysf-lean-connectives
```lean
def ImpOr (A B : Prop) : Prop := ∀ C : Prop, (A → C) → (B → C) → C
def ImpEx {α : Type} (P : α → Prop) : Prop := ∀ C : Prop, (∀ a, P a → C) → C

theorem impOr_iff (A B : Prop) : ImpOr A B ↔ A ∨ B :=
  Iff.intro (fun h => h (A ∨ B) Or.inl Or.inr) (fun h _ f g => h.elim f g)

theorem impEx_iff {α : Type} (P : α → Prop) : ImpEx P ↔ ∃ a, P a :=
  Iff.intro (fun h => h (∃ a, P a) (fun a p => ⟨a, p⟩)) (fun ⟨a, p⟩ _ k => k a p)

#print axioms impOr_iff  -- does not depend on any axioms
#print axioms impEx_iff  -- does not depend on any axioms
```
:::

::: solution exr:sysf-erasure
1. Quy nạp theo $M$; bản xóa kiểu bỏ đi các kiểu, và phép thế một kiểu chỉ thay đổi các kiểu.
2. Tại gốc, $|(\lambda x{:}A.M)\,N| = (\lambda x.|M|)\,|N| \to_\beta |M|[x := |N|] = |M[x := N]|$ theo phần 1, và $|(\Lambda X.M)\,[B]| = |M| = |M[X := B]|$. Một bước bên trong một hạng thức cho một bước ở cùng vị trí của bản xóa kiểu, hoặc không bước nào nếu đó là một bước $\beta\forall$.
3. Một bước $\beta\forall$ bỏ đi một $\Lambda$ và không thêm cái nào, vì $M[X := B]$ chỉ thay đổi các kiểu. Vậy số $\Lambda$ trong hạng thức giảm đi.
4. Theo phần 3, một dãy rút gọn vô hạn của $M$ có vô hạn bước $\beta$, và theo phần 2, bản xóa kiểu của nó là một dãy rút gọn vô hạn của $|M|$.
:::

::: solution exr:sysf-numeral-free
Đặt $\rho X = R$, quan hệ gồm các cặp $(u, v)$ với $h\,u =_\beta v$. Khi đó $(k, k') \in [\![X \to X]\!]\rho$: nếu $h\,u =_\beta v$ thì $h\,(k\,u) =_\beta k'\,(h\,u) =_\beta k'\,v$. Ngoài ra $(b, h\,b) \in R$. Theo @thm:sysf-abstraction và các điều 3 và 2, $(M\,[B]\,k\,b, M\,[C]\,k'\,(h\,b)) \in R$, chính là khẳng định. Với $\overline{n}$, nó nói rằng $h\,(k^n b) =_\beta k'^n (h\,b)$. Với $\Lambda X.\lambda f{:}X \to X.f$, nó nói rằng $h\,(k\,b) =_\beta k'\,(h\,b)$, trường hợp $n = 1$.
:::

::: solution exr:sysf-identity-extension
Đặt $b' = b\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{false}$, và cho trước $B$, $C$, $R$ và $(u, u'), (v, v') \in R$. Ta cần $(b\,[B]\,u\,v, b'\,[C]\,u'\,v') \in R$. Quan hệ $R''$ đóng dưới phép chuyển đổi. Vì $\mathrm{true}\,[C]\,u'\,v' =_\beta u'$ nên $(u, \mathrm{true}) \in R''$, và tương tự $(v, \mathrm{false}) \in R''$. Theo @thm:sysf-abstraction, $(b, b) \in [\![\mathrm{Bool}]\!]$, nên điều 3 với $B$, $\mathrm{Bool}$ và $R''$ cho $(b\,[B]\,u\,v, b') \in R''$, tức là $(b\,[B]\,u\,v, b'\,[C]\,u'\,v') \in R$.
:::

::: solution exr:sysf-filter
Định lý: $\mathrm{map}\,[B]\,[C]\,f\,(s\,[B]\,(\lambda u{:}B.p\,(f\,u))\,l) =_\beta s\,[C]\,p\,l'\,[\mathrm{List}\,C]\,(\mathrm{cons}\,[C])\,(\mathrm{nil}\,[C])$. Đặt $\rho X = R$ là đồ thị của $f$, như trong chứng minh của @prop:sysf-map. Theo @thm:sysf-abstraction, $(t, t) \in [\![\mathrm{Bool}]\!]$ với mỗi $t$ đóng có kiểu $\mathrm{Bool}$, nên theo phần 1 của @lem:sysf-relation, mọi cặp hạng thức đóng β-bằng nhau của $\mathrm{Bool}$ đều thuộc $[\![\mathrm{Bool}]\!]$. Do đó $(\lambda u{:}B.p\,(f\,u), p) \in [\![X \to \mathrm{Bool}]\!]\rho$: nếu $f\,u =_\beta v$ thì $p\,(f\,u) =_\beta p\,v$. Với $(l, l') \in [\![\mathrm{List}\,X]\!]\rho$ lấy từ chứng minh đó, $(s\,[B]\,(\lambda u.p\,(f\,u))\,l, s\,[C]\,p\,l') \in [\![\mathrm{List}\,X]\!]\rho$, và phần cuối của chứng minh đó cho định lý. Với một phép lọc, nó nói rằng áp map $f$ rồi giữ lại các phần tử thỏa $p$ cũng giống như giữ lại các phần tử có ảnh thỏa $p$ rồi áp map $f$.
:::

::: solution exr:sysf-wadler1989
Gọi $E : B \leftrightarrow B$ là quan hệ β-bằng nhau, $G : B \leftrightarrow C$ là đồ thị của $f$, và $\rho$ gửi $X$ tới $E$ và $Y$ tới $G$. Theo @thm:sysf-abstraction và điều 3 dùng hai lần, $(m\,[B]\,[B], m\,[B]\,[C]) \in [\![(X \to Y) \to \mathrm{List}\,X \to \mathrm{List}\,Y]\!]\rho$. Cặp $(\lambda x{:}B.x, f)$ thuộc $[\![X \to Y]\!]\rho$, vì $u =_\beta u'$ cho $f\,((\lambda x.x)\,u) =_\beta f\,u'$. Bước đầu tiên của chứng minh của @prop:sysf-map, với hàm đồng nhất thay cho $f$, cho $(l, l) \in [\![\mathrm{List}\,X]\!]\rho$. Vậy $(m\,[B]\,[B]\,(\lambda x.x)\,l, m\,[B]\,[C]\,f\,l) \in [\![\mathrm{List}\,Y]\!]\rho$, và phần cuối của chứng minh đó, với $c_1 = \lambda a.\lambda t.\mathrm{cons}\,[C]\,(f\,a)\,t$, $c_2 = \mathrm{cons}\,[C]$ và $\mathrm{nil}\,[C]$, cho đẳng thức.
:::

::: solution exr:sysf-reynolds1984
1. $F(\mathrm{id})(\varphi) = \lambda q.\varphi(q) = \varphi$, và $F(g' \circ g)(\varphi) = \lambda q.\varphi(q \circ g' \circ g) = F(g')(F(g)(\varphi))$.
2. $(F(T), F(\mathrm{in}))$ là một đại số, nên có $h \colon T \to F(T)$ với $h \circ \mathrm{in} = F(\mathrm{in}) \circ F(h)$. Khi đó $\mathrm{in} \circ h$ thỏa $(\mathrm{in} \circ h) \circ \mathrm{in} = \mathrm{in} \circ F(\mathrm{in} \circ h)$, như $\mathrm{id}_T$, nên $\mathrm{in} \circ h = \mathrm{id}_T$ theo tính duy nhất. Và $h \circ \mathrm{in} = F(\mathrm{in} \circ h) = \mathrm{id}$.
3. Đặt $U = S \to D$ và $d_0 \ne d_1$ trong $D$. Theo lập luận đường chéo, không có toàn ánh từ $U$ lên $U \to D = F(S)$: với $e \colon U \to F(S)$, hàm $q \mapsto$ (một phần tử khác $e(q)(q)$) không phải là một giá trị của $e$. Ánh xạ gửi $s$ tới hàm bằng $d_1$ tại $s$ và bằng $d_0$ ở mọi chỗ khác là một đơn ánh $S \to U$. Một đơn ánh $F(S) \to S$ sẽ cho một đơn ánh $F(S) \to U$, và vì $F(S)$ khác rỗng, cho một toàn ánh $U \to F(S)$.
4. Theo phần 2, đại số khởi đầu cho một song ánh $\mathrm{in} \colon F(T) \to T$, điều mà phần 3 cấm, vì $D$ có hai phần tử $\mathrm{true}$ và $\mathrm{false}$.
:::
