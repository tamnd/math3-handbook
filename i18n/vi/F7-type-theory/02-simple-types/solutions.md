---
title: Lời giải
source: content/F7-type-theory/02-simple-types/solutions.md
source_hash: "63175b3f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stlc-rules
1. Với $\Gamma = x : o, y : o \to o$,
$$ \dfrac{\dfrac{\dfrac{\dfrac{}{\Gamma \vdash y : o \to o}\ \mathrm{var} \quad \dfrac{}{\Gamma \vdash x : o}\ \mathrm{var}}{\Gamma \vdash y x : o}\ {\to}\mathrm{E}}{x : o \vdash \lambda y{:}o \to o.y x : (o \to o) \to o}\ {\to}\mathrm{I}}{\vdash \lambda x{:}o.\lambda y{:}o \to o.y x : o \to (o \to o) \to o}\ {\to}\mathrm{I} $$
2. Chỉ phán đoán thứ hai. Với phán đoán thứ nhất, ${\to}\mathrm{E}$ sẽ cần $x : A \to o$ và $x : A$, và ngữ cảnh cho $x$ một kiểu duy nhất $o \to o$. Vậy $A \to o = o \to o$, cho $A = o$, và $A = o \to o$, và hai điều này cùng cho $o = o \to o$. Phán đoán thứ hai có phép suy dẫn var, var, ${\to}\mathrm{E}$ cho $f x : o$ trong $f : o \to o, x : o$, rồi ${\to}\mathrm{I}$. Trong phán đoán thứ ba, $\lambda x$ bên trong ràng buộc $x$ của thân. Sau phép đổi tên thành $\lambda x{:}o.\lambda x'{:}o \to o.x'$ mà một ngữ cảnh với các biến khác nhau cần, thân có kiểu $o \to o$, nên hạng thức có kiểu $o \to (o \to o) \to o \to o$ chứ không phải $o \to (o \to o) \to o$.
3. $M = \lambda x{:}o \to o.x$.
:::

::: answer chk:stlc-properties
1. Cho $\vdash \lambda x.\lambda y.x y(y x) : C$. Phần 3 của @prop:stlc-generation, được dùng hai lần, cho $x : A, y : B \vdash x y(y x) : D$. Phần 2 cho các kiểu của $x y$ và $y x$, rồi phần 2 một lần nữa và phần 1 cho $A = B \to E$ với $x y$ và $B = A \to F$ với $y x$, với các $E$ và $F$ nào đó. Vậy $A = (A \to F) \to E$, và $A$ sẽ là một phần của chính nó, như trong chứng minh của @prop:stlc-no-omega. Không có kiểu nào như vậy.
2. Hạng thức $(\lambda x.x)(\lambda y.y)$ cũng có kiểu chính $\alpha \to \alpha$: đối số nhận một kiểu $A \to A$ nào đó, và hàm nhận kiểu $(A \to A) \to A \to A$. Hai hạng thức có cùng các kiểu, mọi kiểu $A \to A$, nên bước này không làm tập lớn hơn.
3. Trong trường hợp $M = \lambda y.P$. Ở đó $y \notin \operatorname{FV}(N)$ làm cho $M[x := N] = \lambda y.P[x := N]$, không cần đổi tên theo @def:ulc-substitution, và $y \notin \operatorname{dom}(\Gamma)$ làm cho $\Gamma, y : C$ là một ngữ cảnh, trong đó $N$ giữ kiểu của nó theo @prop:stlc-weakening.
:::

::: answer chk:stlc-inference
1. Với $t_1$ cho $x$, $t_2$ cho $y$ và $t_3$ cho $y x$, $\tau = t_1 \to t_2 \to t_3$ và $E = \{ t_2 = t_1 \to t_3 \}$. Bước 5 đặt $t_1 \to t_3$ vào chỗ $t_2$, và kiểu chính là $t_1 \to (t_1 \to t_3) \to t_3$, được đổi tên thành $\alpha \to (\alpha \to \beta) \to \beta$.
2. Có: đặt $o$ vào chỗ $\alpha$ và $\beta$. Không: $\alpha \to \beta \to \alpha$ là $\alpha \to (\beta \to \alpha)$, và khớp nó với $(o \to o) \to (o \to o)$ cần $\alpha = o \to o$ và $\alpha = o$. Không: một trường hợp riêng của một kiểu có ít nhất bằng số lần xuất hiện của các nguyên tử như kiểu đó, và $\alpha \to \alpha$ có hai, so với ba.
3. Bước 5, tại phép kiểm tra xuất hiện. Các phương trình là $t_1 = t_2 \to t_3$, $t_2 = t_1 \to t_4$ và $t_3 = t_4 \to t_5$. Phương trình thứ nhất đặt $t_2 \to t_3$ vào chỗ $t_1$, và phương trình thứ hai trở thành $t_2 = (t_2 \to t_3) \to t_4$, với $t_2$ ở cả hai vế.
:::

::: answer chk:stlc-weak
1. $\delta(o \to o \to o) = 3$, $\delta((o \to o) \to o) = 3$, và $\delta(N_{o \to o}) = 4$, vì $N_{o \to o} = N \to N$ và $\delta(N) = 3$.
2. Bước này cho $(\lambda z{:}o.z)\,y$, một redex mới, theo trường hợp 3: thân $x y$ có hạng thức con $x\,y$, và $Q = \lambda z{:}o.z$ là một phép trừu tượng hóa. Bậc của nó là $\delta(o \to o) = 2$, nhỏ hơn bậc $\delta((o \to o) \to o) = 3$ của redex được co.
3. Redex trái nhất có bậc lớn nhất có thể có một redex khác cùng bậc trong đối số của nó, và bước này sao chép redex đó một lần cho mỗi lần xuất hiện của biến. Khi đó số $n$ tăng lên, và cặp không giảm. @exr:stlc-creation cho một ví dụ.
:::

::: answer chk:stlc-tait
1. Cho $N \in \mathrm{Red}_o = \mathrm{SN}$. Một phép rút gọn của $(\lambda x.x) N$ đi các bước bên trong $N$, và có thể một lần đi bước ở gốc, bước cho một kết quả rút gọn của $N$; sau bước đó, các bước là các bước của một kết quả rút gọn của $N$. Vì $N$ và các kết quả rút gọn của nó thuộc SN, mọi phép rút gọn của $(\lambda x.x) N$ đều hữu hạn. Vậy $(\lambda x.x) N \in \mathrm{Red}_o$, và $\lambda x.x \in \mathrm{Red}_{o \to o}$.
2. Có: $\lambda x.x x$ chuẩn tắc, nên nó thuộc $\mathrm{SN} = \mathrm{Red}_o$. Không: $\lambda x.x x \in \mathrm{SN} = \mathrm{Red}_o$, và $(\lambda x.x x)(\lambda x.x x) = \Omega$ không thuộc SN.
3. CR1 cho $A$ cho $N \in \mathrm{SN}$, nên $\nu(N)$ tồn tại. CR2 cho $A$ cho $N' \in \mathrm{Red}_A$.
:::

::: answer chk:stlc-expressive
1. $\mathit{zero}\,\overline{0} \to_\beta \lambda f.\lambda x.\overline{0}\,(\lambda y.x)\,(f x) \to_\beta \lambda f.\lambda x.(\lambda x'.x')(f x) \to_\beta \lambda f.\lambda x.f x = \overline{1}$, trong $3$ bước, với các kiểu được bỏ đi. Và $\mathit{zero}\,\overline{2} \to_\beta \lambda f.\lambda x.\overline{2}\,(\lambda y.x)\,(f x)$, hạng thức rút gọn về $\lambda f.\lambda x.(\lambda y.x)((\lambda y.x)(f x))$ rồi về $\lambda f.\lambda x.x = \overline{0}$.
2. Nó áp dụng $\lambda y.f x$ cho $x$, $n$ lần. Với $n = 0$ kết quả là $x$, và với $n \ge 1$ nó là $f x$. Vậy nó là hàm bằng $0$ tại $0$ và $1$ ở chỗ khác, đa thức mở rộng $\operatorname{ifzero}(n, 0, 1)$.
3. Một số Church có hai $\lambda$ ở gốc, và $\lambda f{:}o \to o.f$ có một. Nó bằng η với $\overline{1} = \lambda f{:}o \to o.\lambda x{:}o.f x$, số Church rút gọn η về nó.
:::

## Bài tập

::: solution exr:stlc-first-types
1. Với $\Gamma = x : o \to o, y : o$: var cho $\Gamma \vdash x : o \to o$ và $\Gamma \vdash y : o$, ${\to}\mathrm{E}$ cho $\Gamma \vdash x y : o$, và ${\to}\mathrm{I}$ hai lần cho phán đoán.
2. Với $\Gamma = x : o, f : o \to o \to o$: var cho $\Gamma \vdash f : o \to o \to o$ và $\Gamma \vdash x : o$, ${\to}\mathrm{E}$ cho $\Gamma \vdash f x : o \to o$, ${\to}\mathrm{E}$ một lần nữa với $\Gamma \vdash x : o$ cho $\Gamma \vdash f x x : o$, và ${\to}\mathrm{I}$ hai lần cho phán đoán.
3. Với $\Gamma = g : (o \to o) \to o$: var cho $\Gamma, z : o \vdash z : o$, và ${\to}\mathrm{I}$ cho $\Gamma \vdash \lambda z{:}o.z : o \to o$. Var cho $\Gamma \vdash g : (o \to o) \to o$, ${\to}\mathrm{E}$ cho $\Gamma \vdash g(\lambda z{:}o.z) : o$, và ${\to}\mathrm{I}$ cho phán đoán.
4. Không suy dẫn được. Quy tắc cuối cùng sẽ là ${\to}\mathrm{I}$, từ $x : o \to o \vdash x x : o$, và phán đoán đó sẽ đến từ ${\to}\mathrm{E}$ với $x : A \to o$ và $x : A$. Phần 1 của @prop:stlc-generation làm cho cả hai kiểu là $o \to o$, nên $A = o$ và khi đó $A = o \to o$, điều không thể. Lệnh `stlc` in ra `(→E) x needs an argument of type o, but x has type o → o`.
:::

::: solution exr:stlc-typable
1. $\alpha \to (\alpha \to \beta) \to \beta$.
2. $((\alpha \to \alpha) \to \beta) \to \beta$.
3. $(\alpha \to \alpha \to \beta) \to \alpha \to \beta$: cả hai đối số của $x$ là $y$, nên chúng có một kiểu.
4. Không có kiểu: hạng thức con $z z$ không có kiểu (@prop:stlc-no-omega). @alg:stlc-infer thất bại tại phép kiểm tra xuất hiện, tại phương trình $t_3 = t_3 \to t_4$ của $z z$. Kết quả rút gọn $\lambda y.y$ của nó có kiểu $\alpha \to \alpha$.
5. $\alpha \to \beta \to \beta$.

Lệnh `stlc -infer` in ra các kiểu này và sự thất bại.
:::

::: solution exr:stlc-twice
1. $\overline{0} : \alpha \to \beta \to \beta$, $\overline{1} : (\alpha \to \beta) \to \alpha \to \beta$, và $\overline{2}$ và $\overline{3}$ đều có $(\alpha \to \alpha) \to \alpha \to \alpha$. Trong $\overline{1}$ hàm $f$ được áp dụng một lần, nên không có gì buộc kiểu của giá trị của nó với kiểu của đối số của nó. Trong $\overline{2}$ giá trị của $f$ lại là một đối số của $f$, và phương trình cho $f(f x)$ làm cho hai kiểu bằng nhau.
2. Kiểu chính của $\mathit{twice}\,\mathit{twice}$ là $(\alpha \to \alpha) \to \alpha \to \alpha$. Trong phép suy dẫn của nó, bản sao thứ hai có kiểu $N_\alpha = (\alpha \to \alpha) \to \alpha \to \alpha$, và bản sao thứ nhất có kiểu $N_{\alpha \to \alpha} = ((\alpha \to \alpha) \to \alpha \to \alpha) \to (\alpha \to \alpha) \to \alpha \to \alpha$, như với $2_{o \to o}\,2_o$ trong @sec:stlc-weak. Theo phong cách Curry một hạng thức có thể nhận cả hai kiểu; theo phong cách Church hai bản sao là hai hạng thức khác nhau.
:::

::: solution exr:stlc-church-s
$S_{A,B,C} = \lambda x{:}A \to B \to C.\lambda y{:}A \to B.\lambda z{:}A.x z(y z)$ có kiểu $(A \to B \to C) \to (A \to B) \to A \to C$, và $K_{A,B} = \lambda x{:}A.\lambda y{:}B.x$ có kiểu $A \to B \to A$. Để có $S K K : A \to A$, hãy lấy $C = A$. $K$ thứ nhất phải có kiểu $A \to B \to A$ và cái thứ hai phải có kiểu $A \to B$, nên $B$ phải là một mũi tên $B' \to A$ cho $K$ thứ hai, tức là $K_{A,B'}$. Vậy
$$ S_{A,\,B' \to A,\,A}\;K_{A,\,B' \to A}\;K_{A,\,B'} : A \to A $$
với mọi kiểu $B'$. Với $A = B' = o$, lệnh `go run ./F7/stlc/cmd/stlc '(λx:o->(o->o)->o.λy:o->o->o.λz:o.xz(yz))(λx:o.λy:o->o.x)(λx:o.λy:o.x)'` in ra một phép suy dẫn có dòng đầu tiên, kết luận, kết thúc bằng `: o → o`.
:::

::: solution exr:stlc-expansion
1. $(\lambda x.\lambda y.y)(\lambda z.z z) \to_\beta \lambda y.y$, có kiểu $\alpha \to \alpha$. Hạng thức có hạng thức con $z z$, nên nó không có kiểu theo @prop:stlc-no-omega.
2. Kết quả rút gọn $(\lambda x.x)(\lambda x.x)$ có kiểu $\alpha \to \alpha$, với hai bản sao tại $(\alpha \to \alpha) \to \alpha \to \alpha$ và $\alpha \to \alpha$. Hạng thức có hạng thức con $i\,i$, nên nó không có kiểu: trước bước này hai bản sao là một đối số với một kiểu.
3. Bằng quy nạp theo $P$, đồng thời với mọi $\Gamma$ và $B$. Nếu $P = x$, thì $\Gamma \vdash Q : B$, nên $B = A$ theo @prop:stlc-unique-type, và var cho $\Gamma, x : A \vdash x : A$. Nếu $P = y \ne x$, phép làm yếu cho $\Gamma, x : A \vdash y : B$. Nếu $P = P_1 P_2$ hoặc $P = \lambda y{:}C.P_1$, với $y$ được đổi tên khác $x$ và khác các biến của $\operatorname{dom}(\Gamma)$, các phần 2 và 3 của @prop:stlc-generation tách phép suy dẫn của $P[x := Q]$ ra. Giả thiết quy nạp (với phép làm yếu $Q$ tới $\Gamma, y : C$ trong trường hợp thứ hai) cho cùng các phán đoán cho các phần của $P$ trong ngữ cảnh có $x : A$. Quy tắc ${\to}\mathrm{E}$ hoặc ${\to}\mathrm{I}$ ghép chúng lại. Rồi ${\to}\mathrm{I}$ và ${\to}\mathrm{E}$ cho $\Gamma \vdash (\lambda x{:}A.P) Q : B$. Trường hợp $P = x$ dùng @prop:stlc-unique-type, mệnh đề sai theo phong cách Curry; đó là chỗ các phần 1 và 2 thoát ra.
:::

::: solution exr:stlc-skk
Các biến của $x$, $y$ và $z$ trong $S$ là $t_1$, $t_2$ và $t_3$, và ba phép áp dụng của nó nhận $t_4$, $t_5$ và $t_6$. $K$ thứ nhất có $t_7$ và $t_8$, phép áp dụng $S K$ nhận $t_9$, $K$ thứ hai có $t_{10}$ và $t_{11}$, và cả hạng thức nhận $t_{12}$. Các phương trình là
$$ \begin{gathered} t_1 = t_3 \to t_4, \quad t_2 = t_3 \to t_5, \quad t_4 = t_5 \to t_6, \\ t_1 \to t_2 \to t_3 \to t_6 = (t_7 \to t_8 \to t_7) \to t_9, \quad t_9 = (t_{10} \to t_{11} \to t_{10}) \to t_{12}. \end{gathered} $$
Lệnh `go run ./F7/stlc/cmd/stlc -infer '(λx.λy.λz.xz(yz))(λx.λy.x)(λx.λy.x)'` in chúng ra cùng $15$ bước của phép hợp nhất, và kết thúc bằng `type α → α`. Trên đường đi nó đặt $(t_7 \to t_8) \to t_7 \to t_7$ vào chỗ $t_9$, kiểu của $S K$, rồi $t_{10}$ vào chỗ $t_7$, $t_{11} \to t_{10}$ vào chỗ $t_8$ và $t_{10} \to t_{10}$ vào chỗ $t_{12}$. Kiểu của cả hạng thức là $\tau(M) = t_{12}$, nên nó là $t_{10} \to t_{10}$, kiểu mà lệnh in ra là `α → α`. Vậy $K$ thứ nhất được dùng tại kiểu $t_{10} \to (t_{11} \to t_{10}) \to t_{10}$ và cái thứ hai tại $t_{10} \to t_{11} \to t_{10}$, như trong @exr:stlc-church-s với $A = t_{10}$ và $B' = t_{11}$.
:::

::: solution exr:stlc-weak-trace
Cả hai redex có các hàm kiểu $(o \to o) \to o \to o$, nên cả hai có bậc $3$: gốc, có hàm là $\lambda x{:}o \to o.\lambda y{:}o.x(x y)$, và đối số $(\lambda z{:}o \to o.z)(\lambda w{:}o.w)$, tại đường đi `a`. Lệnh `stlc -weak` in ra

```text
0   (3,2)  contract degree 3 at "a"  (λx.λy.x(xy))((λz.z)(λw.w))
1   (3,1)  contract degree 3 at ""  (λx.λy.x(xy))(λw.w)
2   (2,2)  contract degree 2 at "ba"  λy.(λw.w)((λw.w)y)
3   (2,1)  contract degree 2 at "b"  λy.(λw.w)y
4   (0,0)  normal  λy.y
```

Redex tại `a` bắt đầu ở bên phải của gốc và được co trước. Bước ở gốc tạo ra hai redex bậc $2$, theo trường hợp 3 của @lem:stlc-created, vì $x$ ở vị trí hàm hai lần. Dạng chuẩn tắc là $\lambda y{:}o.y$, sau $4$ bước. Nếu gốc được co trước, kết quả là $\lambda y{:}o.((\lambda z.z)(\lambda w.w))(((\lambda z.z)(\lambda w.w))\,y)$, với hai bản sao của redex bậc $3$, nên cặp vẫn là $(3, 2)$ và không giảm.
:::

::: solution exr:stlc-closed-normal
Như trong chứng minh của @lem:stlc-closed-normal, một hạng thức chuẩn tắc là một phép trừu tượng hóa hoặc $y\,Q_1 \cdots Q_m$ với $m \ge 0$ và $y$ trong ngữ cảnh, vì một phép trừu tượng hóa được áp dụng cho một đối số là một redex. Trong mỗi phần, các biến đã ràng buộc có kiểu $o$, trừ $f$ trong các phần 2 và 3, biến được ràng buộc cuối cùng, khi kiểu còn lại là $o$. Vậy khi kiểu còn lại là một kiểu mũi tên, một hạng thức $y\,Q_1 \cdots Q_m$ sẽ có kiểu $o$, và hạng thức là một phép trừu tượng hóa. Đây là lý do mỗi hạng thức bắt đầu với một λ cho mỗi mũi tên ở đỉnh kiểu của nó.

1. Hạng thức là $\lambda x{:}o.\lambda y{:}o.Q$ với $Q$ chuẩn tắc kiểu $o$ trong $x : o, y : o$. Đầu của $Q$ có kiểu $o$, nên $m = 0$, và $Q$ là $x$ hoặc $y$. Các hạng thức là $\lambda x{:}o.\lambda y{:}o.x$ và $\lambda x{:}o.\lambda y{:}o.y$.
2. Hạng thức là $\lambda f{:}o \to o.Q$ với $Q$ kiểu $o$ trong $f : o \to o$. Khi đó $Q = f\,Q_1$ với $Q_1$ lại có kiểu $o$ trong cùng ngữ cảnh, và một $Q$ ngắn nhất như vậy sẽ cho một hạng thức ngắn hơn. Vậy không có hạng thức nào. Chương 3 đọc điều này như sự kiện $(o \to o) \to o$ không có chứng minh.
3. Hạng thức là $\lambda x{:}o.\lambda f{:}o \to o.Q$ với $Q$ kiểu $o$ trong $x : o, f : o \to o$, nên $Q = x$ hoặc $Q = f\,Q_1$, và $Q = f^n x$. Các hạng thức là $\lambda x{:}o.\lambda f{:}o \to o.f^n x$ với $n \ge 0$, các số Church với các đối số theo thứ tự ngược lại.
:::

::: solution exr:stlc-infer-combinators
Với $C$, với $t_1, t_2, t_3$ cho $x, y, z$ và $t_4, t_5$ cho $x z$ và $x z y$, các phương trình là $t_1 = t_3 \to t_4$ và $t_4 = t_2 \to t_5$, và kiểu là $(t_3 \to t_2 \to t_5) \to t_2 \to t_3 \to t_5$. Với $B$, với $t_4$ cho $y z$ và $t_5$ cho $x(y z)$, chúng là $t_2 = t_3 \to t_4$ và $t_1 = t_4 \to t_5$. Lệnh in ra

| Hạng thức | Kiểu chính |
| --- | --- |
| $S K$ | $(\alpha \to \beta) \to \alpha \to \alpha$ |
| $K I$ | $\alpha \to \beta \to \beta$ |
| $C$ | $(\alpha \to \beta \to \gamma) \to \beta \to \alpha \to \gamma$ |
| $B$ | $(\alpha \to \beta) \to (\gamma \to \alpha) \to \gamma \to \beta$ |
| $\lambda x.\lambda y.x(\lambda z.y)$ | $((\alpha \to \beta) \to \gamma) \to \beta \to \gamma$ |

Kiểu của $S K$ là một trường hợp riêng của kiểu của $K I$, với $\alpha \to \beta$ vào chỗ $\alpha$ và $\alpha$ vào chỗ $\beta$. Cả hai hạng thức đều rút gọn về một hạng thức trả về đối số thứ hai của nó, nhưng $S K$ áp dụng đối số thứ nhất của nó cho đối số thứ hai, và vì thế đòi hỏi nhiều hơn ở nó. Không kiểu nào khác là trường hợp riêng của một kiểu khác. Một trường hợp riêng có ít nhất bằng số lần xuất hiện của các nguyên tử, nên chỉ một kiểu có ít hơn hoặc bằng số đó mới có thể tổng quát hơn. Việc khớp mỗi kiểu trong ba kiểu cuối với $\alpha \to \beta \to \beta$ hoặc $(\alpha \to \beta) \to \alpha \to \alpha$ đòi hỏi một biến bằng hai kiểu khác nhau. Trong ba kiểu cuối, các kiểu của $C$ và $B$ mỗi kiểu có sáu lần xuất hiện của các nguyên tử. Vậy kiểu này là trường hợp riêng của kiểu kia chỉ khi phép thế đặt một nguyên tử vào chỗ mỗi biến, điều không làm thay đổi hình dạng, và hình dạng của chúng khác nhau. Kiểu của $\lambda x.\lambda y.x(\lambda z.y)$ có năm, nên nó là ứng viên duy nhất cho một kiểu tổng quát hơn một trong hai kiểu kia. Kiểu đối số thứ nhất của nó là $(\alpha \to \beta) \to \gamma$, và các kiểu đối số thứ nhất của $C$ và $B$ bắt đầu với một biến, $\alpha \to \beta \to \gamma$ và $\alpha \to \beta$. Một phép thế sẽ phải làm cho mũi tên $\alpha \to \beta$ bằng biến đó, và không phép thế nào làm được.
:::

::: solution exr:stlc-tower-count
Các lệnh, với `N` cho kiểu $(o \to o) \to o \to o$ của $2_o$ và $3_o$ như trong @sec:stlc-weak, là `stlc -weak '(λf:N.λx:o->o.f(fx))(λf:o->o.λx:o.f(f(fx)))'` và các lệnh tương tự. Chúng cho

| Hạng thức | Số bước | Các cặp đầu | Dạng chuẩn tắc |
| --- | --- | --- | --- |
| $2_{o \to o}\,3_o$ | $6$ | $(4,1), (3,2), (3,1), (2,3)$ | $\overline{9}$ |
| $3_{o \to o}\,2_o$ | $10$ | $(4,1), (3,3), (3,2), (3,1)$ | $\overline{8}$ |
| $3_{o \to o}\,3_o$ | $16$ | $(4,1), (3,3), (3,2), (3,1)$ | $\overline{27}$ |

và $3^2 = 9$, $2^3 = 8$ và $3^3 = 27$. Bước đầu tiên tạo ra số redex bậc $3$ bằng số lần xuất hiện của $f$ trong số Church thứ nhất. Rồi các vòng bậc $2$ có $3$, $6$ và $12$ bước: hạng thức $3_{o \to o}\,2_o$ có giá trị nhỏ hơn $2_{o \to o}\,3_o$, nhưng phép rút gọn của nó dài hơn.
:::

::: solution exr:stlc-lean-numerals
Tệp dưới đây đã được kiểm tra với Lean 4.

```lean
def Num (α : Type) := (α → α) → α → α

def num {α : Type} : Nat → Num α
  | 0 => fun _ x => x
  | n + 1 => fun f x => f (num n f x)

def two {α : Type} : Num α := fun f x => f (f x)
def four {α : Type} : Num α := fun f x => f (f (f (f x)))

example : two (α := Nat → Nat) two = (four : Num Nat) := rfl
example : (two : Num Nat) = num 2 := rfl

def pow {α : Type} (m : Num (α → α)) (n : Num α) : Num α := m n

example : pow (num 3) (num 2) = (num 8 : Num Nat) := rfl
example : pow (num 2) (num 3) = (num 9 : Num Nat) := rfl

def toNat (n : Num Nat) : Nat := n Nat.succ 0

example : toNat (pow (num 3) (num 3)) = 27 := rfl

#reduce two (α := Nat → Nat) two
```

Dòng cuối in ra `fun x x_1 => x (x (x (x x_1)))`, số Church $4$. Hàm `pow` tính $n^m$ từ các số Church tại hai kiểu, như $2_{o \to o}\,2_o$ làm trong @sec:stlc-weak; @sec:stlc-expressive chứng tỏ rằng không hạng thức nào làm được điều này tại một kiểu. Hạng thức `two (α := Nat) two` cho một lỗi: đối số `two` có kiểu `Num ?m.1`, nhưng `two` thứ nhất chờ một đối số kiểu `Nat → Nat`. Đây là sự kiện $2_o\,2_o$ không có kiểu: tại một kiểu, một số Church không thể được áp dụng cho một số Church.
:::

::: solution exr:stlc-strengthening
Bằng quy nạp theo phép suy dẫn của $\Gamma \vdash M : A$, đồng thời với mọi $\Gamma$ và $A$. Với var, $\Gamma'$ là $x : A$. Với ${\to}\mathrm{E}$, với $M = P Q$, giả thiết quy nạp định kiểu $P$ và $Q$ trong các phần của $\Gamma$ với các biến tự do của chúng. Cả hai phần đều chứa trong $\Gamma'$, vì $\operatorname{FV}(P Q) = \operatorname{FV}(P) \cup \operatorname{FV}(Q)$, nên phần 2 của @prop:stlc-weakening và ${\to}\mathrm{E}$ cho $\Gamma' \vdash P Q : A$. Với ${\to}\mathrm{I}$, với $M = \lambda x.P$, $A = B \to C$ và $x \notin \operatorname{dom}(\Gamma)$, giả thiết quy nạp định kiểu $P$ trong một phần của $\Gamma, x : B$ chứa trong $\Gamma', x : B$, vì $\operatorname{FV}(P) \subseteq \operatorname{FV}(\lambda x.P) \cup \{ x \}$. Phần 2 và ${\to}\mathrm{I}$ cho $\Gamma' \vdash \lambda x.P : B \to C$.
:::

::: solution exr:stlc-unify-size
1. Với $t_1, t_2$ cho $y, f$ và $t_3, t_4$ cho $f y$ và $f y y$, các phương trình là $t_2 = t_1 \to t_3$ và $t_3 = t_1 \to t_4$, và kiểu là $t_1 \to (t_1 \to t_1 \to t_4) \to t_4$, tức là $\alpha \to (\alpha \to \alpha \to \beta) \to \beta$. Hạng thức $D$ có $2$ phép trừu tượng hóa, $2$ phép áp dụng và $3$ biến, nên kích thước của nó là $7$. Hạng thức $M_k$ có $\lambda x$, $k$ bản sao của $D$, $k$ phép áp dụng và biến $x$, nên kích thước của nó là $1 + 7k + k + 1 = 8k + 2$.
2. Cho $A_0 = \alpha$ và $A_{j + 1} = (A_j \to A_j \to \gamma_{j + 1}) \to \gamma_{j + 1}$, với các biến mới $\gamma_j$. Một bản sao của $D$ có kiểu $t \to (t \to t \to t') \to t'$ với $t$ và $t'$ riêng của nó, nên khi được áp dụng cho một hạng thức kiểu $A_j$ nó có kiểu $A_{j + 1}$. Do đó kiểu chính của $M_k$ là $\alpha \to A_k$. Số $a_j$ các nguyên tử trong $A_j$ thỏa mãn $a_0 = 1$ và $a_{j + 1} = 2 a_j + 2$, nên $a_k = 3 \cdot 2^k - 2$, và kiểu của $M_k$ có $3 \cdot 2^k - 1$ nguyên tử, so với kích thước $8k + 2$ của hạng thức. Như một đồ thị dùng chung các phần bằng nhau, kiểu có kích thước tuyến tính theo $k$.
3. Lệnh `stlc -infer` cho $\alpha \to (\alpha \to \alpha \to \beta) \to \beta$ với $M_1$, $\alpha \to (((\alpha \to \alpha \to \beta) \to \beta) \to ((\alpha \to \alpha \to \beta) \to \beta) \to \gamma) \to \gamma$ với $M_2$, và với $M_3$ một kiểu có $23$ nguyên tử, như công thức cho với $k = 1, 2, 3$: $5$, $11$ và $23$.
:::

::: solution exr:stlc-creation
1. $M$ có hai redex, cả hai với một hàm kiểu $N$, nên cả hai có bậc $3$: $3_o(2_o\,x)$ tại đường đi `b` và $2_o\,x$ tại đường đi `ba`. Cặp là $(3, 2)$.
2. Redex trái nhất ở tại `b`. Co nó cho $\lambda x{:}o \to o.\lambda y{:}o.(2_o\,x)((2_o\,x)((2_o\,x)\,y))$, với ba bản sao của redex $2_o\,x$ bậc $3$. Cặp là $(3, 3)$.
3. Cho $R$ là một redex bậc $d$, bậc lớn nhất, không có redex bậc $d$ nào bên trong. Các redex bậc $d$ khác ở bên ngoài $R$ hoặc chứa $R$, nên mỗi redex có một phần dư, bậc $d$. Các phần dư của các redex bên trong $R$ có bậc nhỏ hơn $d$, và theo @lem:stlc-created các redex được tạo ra cũng vậy. Vậy $n$ giảm đi một, và phần còn lại của chứng minh của @thm:stlc-weak-normalization không thay đổi. Một redex bên trong $R = (\lambda x.P) Q$ bắt đầu ở bên phải ký hiệu đầu tiên của $R$. Vậy nếu $R$ là redex bậc $d$ bắt đầu xa nhất về bên phải, thì không có redex bậc $d$ nào bên trong nó.
:::

::: solution exr:stlc-products
1. Mỗi dạng mới là kết luận của một quy tắc, nên bổ đề sinh được mở rộng: từ $\Gamma \vdash \operatorname{fst} \langle M, N \rangle : A$ nó cho $\Gamma \vdash \langle M, N \rangle : A \times B$ rồi $\Gamma \vdash M : A$, đây là trường hợp mới của tính bảo toàn kiểu qua rút gọn. Trường hợp $\operatorname{snd}$ cũng vậy, và một bước bên trong một cặp hoặc một phép chiếu dùng giả thiết quy nạp.
2. CR1: một phép rút gọn vô hạn của $M$ sẽ cho một phép rút gọn vô hạn của $\operatorname{fst} M \in \mathrm{Red}_A \subseteq \mathrm{SN}$. CR2: nếu $M \to M'$, thì $\operatorname{fst} M \to \operatorname{fst} M'$, và CR2 cho $A$ áp dụng được. CR3: nếu $M$ trung tính, nó không phải là một cặp, nên các kết quả rút gọn một bước của $\operatorname{fst} M$ là các hạng thức $\operatorname{fst} M'$ với $M \to M'$; chúng thuộc $\mathrm{Red}_A$, và CR3 cho $A$ cho $\operatorname{fst} M \in \mathrm{Red}_A$. Điều tương tự đúng với $\operatorname{snd}$. Các chứng minh cũ vẫn đúng, vì một phép áp dụng của một hạng thức không phải là một phép trừu tượng hóa cũng không phải là một cặp thì không phải là một redex ở gốc.
3. Hãy chứng tỏ $\operatorname{fst} \langle M, N \rangle \in \mathrm{Red}_A$ bằng CR3 và quy nạp theo $\nu(M) + \nu(N)$: các kết quả rút gọn một bước của nó là $M$ và các hạng thức $\operatorname{fst} \langle M', N \rangle$ và $\operatorname{fst} \langle M, N' \rangle$. Cách tương tự dùng được cho $\operatorname{snd}$. Điều này cho trường hợp ${\times}\mathrm{I}$ của @thm:stlc-tait, định nghĩa của $\mathrm{Red}_{A \times B}$ cho các trường hợp ${\times}\mathrm{E}_1$ và ${\times}\mathrm{E}_2$, và @thm:stlc-strong-normalization suy ra như trước.
:::

::: solution exr:stlc-extended
Với các kiểu được bỏ đi, $\mathit{add}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \lambda f.\lambda x.f^m(f^n x) = \overline{m + n}$ và $\mathit{mul}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \lambda f.\lambda x.(\lambda x.f^n x)^m x \twoheadrightarrow_\beta \overline{m n}$. Hạng thức $\mathit{zero}\,\overline{n}$ là $\overline{1}$ với $n = 0$ và $\overline{0}$ trong trường hợp còn lại, và $\mathit{nz}\,\overline{n}$ thì ngược lại (@chk:stlc-expressive).

Hãy viết $\lambda \vec{n}$ cho $\lambda n_1{:}N \cdots \lambda n_k{:}N$. Bằng quy nạp theo các quy tắc, mỗi đa thức mở rộng $f$ có một hạng thức $F$ định nghĩa nó. Các hằng là $\lambda \vec{n}.\overline{0}$ và $\lambda \vec{n}.\overline{1}$, và các phép chiếu là $\lambda \vec{n}.n_i$. Nếu $F$ và $G$ định nghĩa $f$ và $g$, thì $\lambda \vec{n}.\mathit{add}\,(F \vec{n})\,(G \vec{n})$ định nghĩa $f + g$, vì $=_\beta$ là một quan hệ tương đẳng, và $\mathit{mul}$ cho $f \cdot g$ theo cùng cách. Với quy tắc 3, $\operatorname{ifzero}(f, g, h) = \mathit{zero}(f) \cdot g + \mathit{nz}(f) \cdot h$, và hạng thức $\lambda \vec{n}.\mathit{add}\,(\mathit{mul}\,(\mathit{zero}\,(F \vec{n}))\,(G \vec{n}))\,(\mathit{mul}\,(\mathit{nz}\,(F \vec{n}))\,(H \vec{n}))$ định nghĩa nó. Mỗi hạng thức này có kiểu $N \to \cdots \to N \to N$.
:::

::: solution exr:stlc-tait1967
CR1 tới CR3 đúng với $\mathbb{N}$ như với một nguyên tử, và với các mũi tên như trước, vì các hạng thức trung tính mới không phải là các phép trừu tượng hóa: một $M$ trung tính được áp dụng cho $N$ không tạo ra redex ở gốc. Các hạng thức $0$ và $S\,n$ với $n \in \mathrm{SN}$ thuộc $\mathrm{SN} = \mathrm{Red}_{\mathbb{N}}$.

Một hạng thức $n \in \mathrm{SN}$ có hữu hạn kết quả rút gọn, vì mỗi hạng thức có hữu hạn kết quả rút gọn một bước và cây các phép rút gọn từ $n$ không có đường đi vô hạn, nên theo bổ đề König cây đó hữu hạn. Với một $n$ như vậy kiểu $\mathbb{N}$, cho $\ell(n)$ là số lớn nhất các ký hiệu $S$ ở đầu một kết quả rút gọn của $n$. Nếu $n \to n'$, thì $\ell(n') \le \ell(n)$, vì các kết quả rút gọn của $n'$ là các kết quả rút gọn của $n$. Nếu $n = S\,m$, thì $\ell(m) < \ell(n)$, vì $m \to^* m'$ cho $S\,m \to^* S\,m'$. Điều này không cần tính hợp lưu. Hãy chứng minh $R_A\,a\,g\,n \in \mathrm{Red}_A$ bằng quy nạp theo cặp $(\ell(n), \nu(a) + \nu(g) + \nu(n))$ theo thứ tự từ điển. Hạng thức là trung tính, nên theo CR3 chỉ cần chứng tỏ rằng các kết quả rút gọn một bước của nó thuộc $\mathrm{Red}_A$. Một bước bên trong $a$, $g$ hoặc $n$ giữ ba hạng thức khả quy theo CR2, không làm tăng $\ell(n)$, và làm giảm tổng, nên giả thiết áp dụng được. Nếu $n = 0$, bước ở gốc cho $a \in \mathrm{Red}_A$. Nếu $n = S\,m$, bước ở gốc cho $g\,m\,(R_A\,a\,g\,m)$. Ở đây $m \in \mathrm{SN}$ và $\ell(m) < \ell(n)$, nên giả thiết cho $R_A\,a\,g\,m \in \mathrm{Red}_A$; khi đó $g\,m \in \mathrm{Red}_{A \to A}$ và $g\,m\,(R_A\,a\,g\,m) \in \mathrm{Red}_A$. Thành phần thứ nhất cần ở đây: $\nu(m) = \nu(S\,m)$, nên tổng không giảm từ $R_A\,a\,g\,(S\,m)$ xuống $R_A\,a\,g\,m$.

Chứng minh của @thm:stlc-tait khi đó có thêm ba trường hợp: $0$, $S\,n$ và $R_A\,a\,g\,n$, mỗi trường hợp từ giả thiết quy nạp và các sự kiện ở trên, và @thm:stlc-strong-normalization suy ra như trước. Trình bày của Girard chứng minh tính chuẩn hóa mạnh của Hệ T theo dạng này [@girard1989, Chapter 7].
:::

::: solution exr:stlc-milner
1. Với $\Gamma = i : \forall \alpha.\alpha \to \alpha$, var cho $i$ hai trường hợp riêng $(\alpha \to \alpha) \to \alpha \to \alpha$ và $\alpha \to \alpha$, và ${\to}\mathrm{E}$ cho $\Gamma \vdash i\,i : \alpha \to \alpha$. Vì $\vdash \lambda x.x : \alpha \to \alpha$ và $\alpha$ không tự do trong ngữ cảnh rỗng, quy tắc let cho $\vdash \operatorname{let} i = \lambda x.x \operatorname{in} i\,i : \alpha \to \alpha$.
2. Cho $A$ là kiểu chính của $N$ và $\sigma = \forall \vec{\alpha}.A$. Nếu hạng thức let có kiểu $B$, mỗi lần dùng var cho $x$ cho một trường hợp riêng của một kiểu của $N$, nên là một kiểu của $N$. Việc đặt một phép suy dẫn của $N$ vào mỗi chỗ cho $\vdash M[x := N] : B$. Ngược lại, nếu $\vdash N : A'$ và $\vdash M[x := N] : B$, mỗi bản sao của $N$ có một kiểu là một trường hợp riêng của $A$, và thay các bản sao bằng $x$, như trong phần 3 của @exr:stlc-expansion, cho $x : \sigma \vdash M : B$. Rồi quy tắc let cho phán đoán. Giả thiết $\vdash N : A'$ cần khi $x$ không xuất hiện trong $M$.
3. Với một biến, W lấy một trường hợp riêng mới của lược đồ của nó. Với $\lambda x$ và với một phép áp dụng nó làm như @alg:stlc-infer, nhưng hợp nhất ngay lập tức. Với $\operatorname{let} x = N \operatorname{in} M$ nó tìm một phép thế $s_1$ và một kiểu $A$ cho $N$, tổng quát hóa các biến của $A$ không tự do trong $s_1(\Gamma)$, và đi tiếp với $M$ trong $s_1(\Gamma), x : \forall \vec{\alpha}.A$.
:::
