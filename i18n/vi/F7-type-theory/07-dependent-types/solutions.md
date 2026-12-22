---
title: Lời giải
source: content/F7-type-theory/07-dependent-types/solutions.md
source_hash: "25096439"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dept-why
1. `Fin 3` chứa hạng thức `3`, và trong `(n : Nat) → Fin (n + 1)` kiểu kết quả phụ thuộc vào đối số `n`. `Nat → Nat` không có sự phụ thuộc nào, còn `(α : Type) → α → α` phụ thuộc vào một kiểu, như trong Hệ F.
2. $\mathrm{cons}\,\mathrm{zero} : \mathrm{Nat} \to \mathrm{Vec}\,\mathrm{zero} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
:::

::: answer chk:dept-pi
1. $\Pi\mathrm{E}$ với $\mathrm{zero}$ cho $\mathrm{cons}\,\mathrm{zero} : \mathrm{Nat} \to \mathrm{Vec}\,\mathrm{zero} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$. Hai lần dùng trường hợp mũi tên, với $\mathrm{zero} : \mathrm{Nat}$ và $\mathrm{nil} : \mathrm{Vec}\,\mathrm{zero}$, cho $\mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
2. Không. Biến $n$ tự do trong $\mathrm{Vec}\,n \to \mathrm{Nat}$. Kiểu bên trong $\mathrm{Vec}\,n \to \mathrm{Nat}$ là một mũi tên.
3. Kiểu $\mathrm{Vec}\,n$ nhắc đến $n$ trước khi $n$ được khai báo, nên nó không phải là một kiểu trong ngữ cảnh đứng trước nó.
:::

::: answer chk:dept-sigma
1. $\mathrm{fst}\,(\mathrm{zero}, \mathrm{nil}) : \mathrm{Nat}$ và $\mathrm{snd}\,(\mathrm{zero}, \mathrm{nil}) : \mathrm{Vec}\,(\mathrm{fst}\,(\mathrm{zero}, \mathrm{nil}))$, kiểu này chuyển đổi được với $\mathrm{Vec}\,\mathrm{zero}$.
2. `PSigma`, `Subtype` và `Exists`. Trong mỗi kiểu đó, thành phần thứ nhất có kiểu nằm trong một loại `Sort u` bất kỳ, loại này có thể là `Prop`. `Sigma` đòi cả hai thành phần nằm trong `Type`.
:::

::: answer chk:dept-cube
1. Kind $\mathrm{Nat} \to *$ là một Π đi từ một kiểu vào một kind, nên nó cần $(*, \square)$. Các đỉnh $\lambda P$, $\lambda P2$, $\lambda P\underline{\omega}$ và $\lambda C$ có quy tắc này.
2. Kiểu là $(* \to *) \to *$, và cả $* \to *$ lẫn kiểu này đều cần quy tắc $(\square, \square)$, và không cần quy tắc nào khác. Vậy hạng thức có kiểu trong $\lambda\underline{\omega}$, $\lambda\omega$, $\lambda P\underline{\omega}$ và $\lambda C$.
3. Một loại có kiểu chỉ khi có một tiên đề $s : s'$ cho nó kiểu đó. Tiên đề duy nhất là $* : \square$, có $*$ ở vế trái.
:::

::: answer chk:dept-coc
1. Có loại $*$. Trong $\lambda C$ các quy tắc là $(s_1, s_2, s_2)$, và thân $P$ có loại $*$, nên quy tắc $(\square, *)$ làm cho tích là một kiểu. Đây là tính phi vị từ của $*$.
2. $A \vee B := \Pi C{:}*.\,(A \to C) \to (B \to C) \to C$.
3. $\mathrm{Eq}\,A : A \to A \to *$, và cả hai tích trong kind này đều đi từ một kiểu vào một kind, theo quy tắc $(*, \square)$.
:::

::: answer chk:dept-checking
1. Kết luận của nó có cùng hạng thức với tiền đề, nên dạng của hạng thức không cho biết khi nào dùng nó.
2. $x\,y$, nếu $x$ có một kiểu Π trong ngữ cảnh, và hạng thức có chú thích, hạng thức này suy ra $A \to A$. Một λ trần chỉ có thể được kiểm tra.
3. Nó gọi bao đóng trên một biến mới, $x'$, và trả về $\lambda x'.\,x'$.
:::

::: answer chk:dept-lean
1. $\Pi \alpha{:}\mathrm{Type}\,u.\,\Pi n{:}\mathrm{Nat}.\,\Pi m{:}\mathrm{Nat}.\,\mathrm{Vector}\,\alpha\,n \to \mathrm{Vector}\,\alpha\,m \to \mathrm{Vector}\,\alpha\,(n + m)$.
2. Nó giải các biến meta ${?}\alpha$, ${?}n$ và ${?}m$, và được $\mathrm{Nat}$, $2$ và $3$. Nhân kiểm tra hạng thức với các nghiệm đã được thay vào.
3. Có. `n + 1 + 0` tính ra `n + 1`, nên quy tắc chuyển đổi áp dụng được.
:::

## Bài tập

::: solution exr:dept-replicate
Kiểu là $\mathrm{replicate} : \Pi n{:}\mathrm{Nat}.\,\mathrm{Nat} \to \mathrm{Vec}\,n$. Vì $\mathrm{succ}\,\mathrm{zero} : \mathrm{Nat}$, quy tắc $\Pi\mathrm{E}$ cho $\mathrm{replicate}\,(\mathrm{succ}\,\mathrm{zero}) : (\mathrm{Nat} \to \mathrm{Vec}\,n)[n := \mathrm{succ}\,\mathrm{zero}]$, tức là $\mathrm{Nat} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$. Lần dùng thứ hai với $\mathrm{zero} : \mathrm{Nat}$, trong đó biến buộc không tự do trong miền đích, cho $\mathrm{replicate}\,(\mathrm{succ}\,\mathrm{zero})\,\mathrm{zero} : \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
:::

::: solution exr:dept-arrow
Theo @prop:dept-arrow, $\Pi x{:}A.B$ là một mũi tên khi $x$ không tự do trong $B$.

1. Không phải mũi tên: $n$ tự do trong $\mathrm{Vec}\,n$.
2. Là mũi tên: $\mathrm{Nat} \to \mathrm{Nat}$.
3. Là mũi tên: $\mathrm{Vec}\,\mathrm{zero} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
4. Không phải mũi tên: $A$ tự do trong $A \to A$. Kiểu bên trong $A \to A$ là một mũi tên.
:::

::: solution exr:dept-pair-projections
Theo $\Sigma\mathrm{E}_1$, $\mathrm{fst}\,p : \mathrm{Nat}$. Theo $\Sigma\mathrm{E}_2$, $\mathrm{snd}\,p : (\mathrm{Vec}\,n)[n := \mathrm{fst}\,p] = \mathrm{Vec}\,(\mathrm{fst}\,p)$. Quy tắc $\mathrm{fst}\,(a, b) \to a$ cho $\mathrm{fst}\,p \to \mathrm{succ}\,\mathrm{zero}$, và phép chuyển đổi là một quan hệ tương đẳng, nên $\mathrm{Vec}\,(\mathrm{fst}\,p) \equiv \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
:::

::: solution exr:dept-corner
1. $F\,(F\,X) : *$. Phép trừu tượng hóa trên $X : *$ cho kiểu $* \to *$ theo quy tắc $(\square, \square)$, và phép trừu tượng hóa trên $F$ cho $(* \to *) \to * \to *$ theo cùng quy tắc đó. Đỉnh nhỏ nhất là $\lambda\underline{\omega}$.
2. $P\,x \to P\,x : *$ theo $(*, *)$. Phép trừu tượng hóa trên $x : A$ cho $A \to *$, theo $(*, \square)$. Miền $A \to *$ có loại $\square$, nên phép trừu tượng hóa trên $P$ cho $(A \to *) \to A \to *$ theo $(\square, \square)$. Đỉnh nhỏ nhất là $\lambda P\underline{\omega}$.
3. $\Pi Z{:}*.\,(X \to Y \to Z) \to Z : *$ theo $(\square, *)$, và hai phép trừu tượng hóa cho $* \to * \to *$ theo $(\square, \square)$. Đỉnh nhỏ nhất là $\lambda\omega$.
:::

::: solution exr:dept-elim-from-proj
Giả sử $\Gamma, z : \Sigma x{:}A.B \vdash C : s$, $\Gamma, x : A, y : B \vdash c : C[z := (x, y)]$ và $\Gamma \vdash p : \Sigma x{:}A.B$. Các phép chiếu cho $\mathrm{fst}\,p : A$ và $\mathrm{snd}\,p : B[x := \mathrm{fst}\,p]$. Phép thế cho $x$ rồi cho $y$ (@lem:dept-pts-basic) cho
$$ \Gamma \vdash c[x := \mathrm{fst}\,p, y := \mathrm{snd}\,p] : C[z := (\mathrm{fst}\,p, \mathrm{snd}\,p)]. $$
Theo quy tắc η và tính tương đẳng, $C[z := (\mathrm{fst}\,p, \mathrm{snd}\,p)] \equiv C[z := p]$. Phép thế vào tiền đề của $C$ cho $\Gamma \vdash C[z := p] : s$, nên phép chuyển đổi cho kiểu $C[z := p]$ của $\Sigma\mathrm{E}$. Trên một cặp $p = (a, b)$, hạng thức rút gọn về $c[x := a, y := b]$ theo hai quy tắc của phép chiếu, và đó là quy tắc tính toán của hàm khử.

Không có quy tắc η thì kiểu không đúng. Lấy một họ $P$ trên kiểu Σ, $C = P\,z$, và một biến $p$. Khi đó $P\,(\mathrm{fst}\,p, \mathrm{snd}\,p)$ và $P\,p$ là hai dạng chuẩn tắc khác nhau, nên chúng không chuyển đổi được theo @thm:dept-decidable.
:::

::: solution exr:dept-place
Hệ F là $\lambda 2$, với các quy tắc $(*, *)$ và $(\square, *)$. Hạng thức $\lambda X{:}*.\,\lambda x{:}X.\,x$ cần $(\square, *)$, nên nó không có kiểu trong $\lambda{\to}$. Hệ $F\omega$ là $\lambda\omega$, với $(*, *)$, $(\square, *)$ và $(\square, \square)$. Hạng thức $\lambda X{:}*.\,\lambda Y{:}*.\,\Pi Z{:}*.\,(X \to Y \to Z) \to Z$ ở phần 3 của @exr:dept-corner cần cả $(\square, *)$ lẫn $(\square, \square)$, nên nó không có kiểu trong $\lambda 2$ hay trong $\lambda\underline{\omega}$. LF là $\lambda P$, với $(*, *)$ và $(*, \square)$. Trong ngữ cảnh $A : *$, hạng thức $\lambda x{:}A.\,A$ có kiểu $A \to *$, kiểu này cần $(*, \square)$, nên nó không có kiểu trong $\lambda{\to}$. Lần chạy @alg:dept-pts trong @sec:dept-cube xác nhận trường hợp đầu và trường hợp cuối.
:::

::: solution exr:dept-conversion
Các kiểu được giữ ở dạng chuẩn tắc, nên kiểu đã cho trở thành $\mathrm{Vec}\,(\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero}))$ sau một bước β. Hạng thức không phải là một λ hay một cặp, nên phép đổi chế độ áp dụng được, và bộ kiểm tra suy ra kiểu của nó. Quy tắc cho hằng cho $\mathrm{cons} \Rightarrow \Pi n{:}\mathrm{Nat}.\,\mathrm{Nat} \to \mathrm{Vec}\,n \to \mathrm{Vec}\,(\mathrm{succ}\,n)$. Quy tắc áp dụng kiểm tra $\mathrm{succ}\,\mathrm{zero} \Leftarrow \mathrm{Nat}$ và suy ra
$$ \mathrm{cons}\,(\mathrm{succ}\,\mathrm{zero}) \Rightarrow \mathrm{Nat} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero}) \to \mathrm{Vec}\,(\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero})). $$
Hai phép áp dụng nữa kiểm tra $\mathrm{zero} \Leftarrow \mathrm{Nat}$ và $\mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil} \Leftarrow \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$, cái sau như trong @fig:dept-conversion. Hạng thức suy ra $\mathrm{Vec}\,(\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero}))$. Phép đổi chế độ ngoài cùng so sánh nó với kiểu đã cho. Theo cách viết, kiểu đã cho chứa redex còn kiểu suy ra thì không, nên đây là lần dùng quy tắc chuyển đổi với hai kiểu khác nhau. Mọi phép đổi chế độ khác đều so sánh các hạng thức bằng nhau.
:::

::: solution exr:dept-exists-snd
1. Một phép chiếu thứ hai sẽ là một hạng thức $\mathrm{snd}' : \Pi h{:}(\exists n{:}\mathrm{Nat}.\,P\,n).\,P\,(w\,h)$ với một hạng thức $w$ có kiểu $(\exists n{:}\mathrm{Nat}.\,P\,n) \to \mathrm{Nat}$. Nó phải cho một chứng minh của $P$ tại phần tử chứng của $h$, nên $w$ phải trả về phần tử chứng: $w\,\langle n, q\rangle = n$. Vậy $w$ là một phép chiếu thứ nhất. Với $P\,n := \mathrm{True}$, @prop:dept-exists cho thấy không có $w$ nào thỏa $w\,\langle n, \mathrm{trivial}\rangle = n$. Vậy kiểu của một phép chiếu thứ hai không thể lập được.
2. Thông báo nói rằng hàm đệ quy nguyên thủy `Exists.casesOn` chỉ có thể khử vào `Prop`. Nó thực thi hạn chế của `Exists` trong @sec:dept-sigma: hàm khử của nó chỉ cho các hạng thức có kiểu $C$ là một mệnh đề. Ở đây $C$ là `Nat`, không phải một mệnh đề.
3. Chứng minh là `fun ⟨n, hn⟩ => ⟨n, by omega⟩`. Phần tử chứng được dùng để xây dựng một chứng minh của một mệnh đề, điều mà hàm khử cho phép.
:::

::: solution exr:dept-leibniz
Đặt
$$ \mathrm{sym} := \lambda A{:}*.\,\lambda x{:}A.\,\lambda y{:}A.\,\lambda h{:}\mathrm{Eq}\,A\,x\,y.\ h\,(\lambda z{:}A.\,\mathrm{Eq}\,A\,z\,x)\,(\mathrm{refl}\,A\,x). $$
Trong ngữ cảnh $A : *, x : A, y : A$, kiểu $\mathrm{Eq}\,A\,x\,y$ chuyển đổi thành $\Pi P{:}A \to *.\,P\,x \to P\,y$. Tính chất $Q := \lambda z{:}A.\,\mathrm{Eq}\,A\,z\,x$ có kiểu $A \to *$. Vậy $h\,Q : Q\,x \to Q\,y$, kiểu này chuyển đổi theo β thành $\mathrm{Eq}\,A\,x\,x \to \mathrm{Eq}\,A\,y\,x$. Vì $\mathrm{refl}\,A\,x : \mathrm{Eq}\,A\,x\,x$, thân có kiểu $\mathrm{Eq}\,A\,y\,x$, và các phép trừu tượng hóa cho kiểu của bài tập. Trong Lean, cùng hạng thức đó là `fun h => h (fun z => Leibniz z x) (Leibniz.refl x)`.
:::

::: solution exr:dept-nbe-hand
Biến tự do $y$ được gửi tới giá trị trung tính $y$. Phép tính giá trị của $\lambda x\,y.\,x$ cho một bao đóng. Phép tính giá trị của đối số cho giá trị trung tính $y$, và lời gọi tính giá trị của thân $\lambda y.\,x$ với $x$ được gửi tới giá trị trung tính $y$. Giá trị là một bao đóng $c$ cho $\lambda y.\,x$, trong đó $x$ là $y$ tự do. Phép đọc ngược thấy $y$ đang được dùng, nên nó lấy tên mới $y'$ và gọi $c$ trên giá trị trung tính $y'$. Thân $x$ cho giá trị trung tính $y$, và giá trị này đọc ngược thành $y$. Kết quả là $\lambda y'.\,y$. Với tên $y$, kết quả sẽ là $\lambda y.\,y$, tức hàm đồng nhất: biến buộc sẽ bắt biến tự do (@def:ulc-substitution).
:::

::: solution exr:dept-compute
Từ thư mục `examples`, các lệnh là `go run ./F7/dept/cmd/dept -check "λn v. cons n zero v" -type "Π(n : Nat). Vec n → Vec (succ n)"` và lệnh tương tự với `-check "(one, cons zero zero nil)" -type "Σ(n : Nat). Vec n"`. Ví dụ Π in ra 17 dòng: 6 dòng kiểm tra, 7 dòng suy ra và 4 bước chuyển đổi. Các dòng đầu của nó là

```text
check λn. λv. cons n zero v ⇐ Π(n : Nat). Vec n → Vec (succ n)
  check λv. cons n zero v ⇐ Vec n → Vec (succ n)
    check cons n zero v ⇐ Vec (succ n)
      infer cons n zero v ⇒ Vec (succ n)
```

Ví dụ Σ in ra 19 dòng: 6 dòng kiểm tra, 8 dòng suy ra và 5 bước chuyển đổi. Dòng thứ năm và thứ sáu của nó là

```text
  check cons zero zero nil ⇐ Vec (succ zero)
    infer cons zero zero nil ⇒ Vec (succ zero)
```

Quy tắc cho cặp kiểm tra thành phần thứ hai với $(\mathrm{Vec}\,n)[n := \mathrm{one}] = \mathrm{Vec}\,\mathrm{one}$. Giá trị của $\mathrm{one}$ là giá trị của định nghĩa của nó, nên kiểu được in ra là $\mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$, và bước chuyển đổi cuối cùng so sánh nó với kiểu suy ra. Kiểu đã thay đổi nhờ quy tắc δ.
:::

::: solution exr:dept-sr-sigma
Chứng minh dùng ba sự kiện, với các chứng minh của @lem:dept-pts-basic. Bổ đề sinh: nếu $\Gamma \vdash (a, b) : C$, thì $\Gamma \vdash a : A'$, $\Gamma \vdash b : B'[x := a]$ và $C \equiv \Sigma x{:}A'.B'$ với $A'$ và $B'$ nào đó; nếu $\Gamma \vdash \mathrm{fst}\,p : C$, thì $\Gamma \vdash p : \Sigma x{:}A.B$ với $C \equiv A$; nếu $\Gamma \vdash \mathrm{snd}\,p : C$, thì cũng vậy với $C \equiv B[x := \mathrm{fst}\,p]$. Tính đơn ánh: $\Sigma x{:}A.B \equiv \Sigma x{:}A'.B'$ cho $A \equiv A'$ và $B \equiv B'$, vì một kết quả rút gọn chung của hai kiểu là một kiểu Σ theo @thm:dept-decidable.

Giả sử $\Gamma \vdash \mathrm{fst}\,(a, b) : C$. Bổ đề sinh cho $\Gamma \vdash (a, b) : \Sigma x{:}A.B$ với $C \equiv A$, rồi $\Gamma \vdash a : A'$ với $\Sigma x{:}A'.B' \equiv \Sigma x{:}A.B$. Tính đơn ánh cho $A' \equiv A \equiv C$. Kiểu $C$ có kiểu, vì các kiểu đều có kiểu, nên phép chuyển đổi cho $\Gamma \vdash a : C$.

Giả sử $\Gamma \vdash \mathrm{snd}\,(a, b) : C$. Như trên, $\Gamma \vdash b : B'[x := a]$ với $B' \equiv B$ và $C \equiv B[x := \mathrm{fst}\,(a, b)]$. Vì $\mathrm{fst}\,(a, b) \to a$ và $\equiv$ là một quan hệ tương đẳng, $B'[x := a] \equiv B[x := a] \equiv C$, và phép chuyển đổi cho $\Gamma \vdash b : C$. Các bước bên trong một hạng thức được xử lý như trong chứng minh của @thm:dept-subject-reduction, với $\equiv$ thay cho đẳng thức β.
:::

::: solution exr:dept-decidable-go
Giả sử $A$ và $B$ là các kiểu có kiểu với giá trị $a$ và $b$. Phép tính giá trị gửi mỗi biến tự do tới chính nó và mỗi hằng đã định nghĩa tới giá trị của định nghĩa của nó, đó là một bước δ, nên @prop:dept-nbe vẫn đúng khi thêm δ: chứng minh xử lý một bước δ như một bước β. Các hạng thức $A$ và $B$ chuẩn hóa mạnh, theo giả thiết của @rem:dept-sn-hypothesis. Vậy `Quote` trả về dạng chuẩn tắc của chúng. Tập `used` chứa mọi tên trong phạm vi, nên các tên mới không gây bắt biến, và `Alpha` so sánh các kết quả sai khác tên biến buộc. Theo phần 2 của @thm:dept-decidable, `conv` trả lời có đúng khi $A \equiv B$.

Với phần thứ hai, lấy $(\lambda x.\,y)\,\Omega$ với $\Omega = (\lambda x.\,x\,x)\,(\lambda x.\,x\,x)$. Dạng chuẩn tắc của nó là $y$, nhưng `Eval` tính đối số $\Omega$ trước, và phép tính đó không dừng. Bước thất bại là tính dừng trong chứng minh của @prop:dept-nbe: các lời gọi bao đóng tạo thành một dãy rút gọn vô hạn từ hạng thức, điều này có thể xảy ra vì hạng thức không chuẩn hóa mạnh.
:::

::: solution exr:dept-bidir-annotate
Viết $t^\dagger$ cho $t$ với các miền bị bỏ đi và các chú thích được thêm vào. Mỗi λ được áp dụng hay cặp được chiếu $u$ có kiểu $T$ trở thành $(u' : T')$, trong đó $u'$ là $u$ với cùng các thay đổi đó thực hiện bên trong nó và $T'$ là dạng chuẩn tắc của $T$. Một kiểu ở dạng chuẩn tắc không bao giờ là một λ hay một cặp, vì chúng có kiểu Π và kiểu Σ chứ không có loại. Vậy $T'$ là một loại, một kiểu Π, một kiểu Σ hoặc một hạng thức trung tính, và chứng minh của phần 2 của @thm:dept-bidirectional cho thấy nó suy ra được loại của nó.

Ta chứng minh bằng quy nạp theo $t$ rằng $\Gamma \vdash t : A$ cho $\Gamma \vdash t^\dagger \Leftarrow A'$ với mỗi $A' \equiv A$. Ta cũng chứng minh rằng nếu $t$ không phải là một λ hay một cặp, thì $t^\dagger$ suy ra một kiểu chuyển đổi được với $A$. Các trường hợp biến, λ, cặp, loại, kiểu Π và kiểu Σ là các trường hợp trong chứng minh của phần 2 của @thm:dept-bidirectional. Với một phép áp dụng $f\,u$ trong đó $f$ không phải là một λ, giả thiết quy nạp suy ra một kiểu cho $f^\dagger$, và trường hợp này diễn ra như với một hạng thức trung tính. Nếu $f$ là một λ có kiểu $T$, thì $f^\dagger = (f' : T')$. Ở đây $T'$ suy ra một loại, và giả thiết quy nạp kiểm tra $f' \Leftarrow T'$, vì $T' \equiv T$. Vậy quy tắc cho chú thích suy ra $T'$, một kiểu Π, và quy tắc áp dụng được dùng như trước. Các phép chiếu của một cặp có chú thích cũng vậy, với kiểu Σ. Phép đổi chế độ khi đó cho khẳng định đối với việc kiểm tra.
:::

::: solution exr:dept-fomega
Hệ $F\omega$ có các kind $K ::= * \mid K \to K$, các kiểu $A ::= X \mid A \to A \mid \forall X{:}K.\,A \mid \lambda X{:}K.\,A \mid A\,A$, và các hạng thức $x$, $\lambda x{:}A.\,t$, $t\,u$, $\Lambda X{:}K.\,t$ và $t\,A$. Định nghĩa $|*| = *$ và $|K \to K'| = |K| \to |K'|$ trên các kind; $|X| = X$, $|A \to B| = |A| \to |B|$, $|\forall X{:}K.\,A| = \Pi X{:}|K|.\,|A|$, $|\lambda X{:}K.\,A| = \lambda X{:}|K|.\,|A|$ và $|A\,B| = |A|\,|B|$ trên các kiểu; và $|\Lambda X{:}K.\,t| = \lambda X{:}|K|.\,|t|$, $|t\,A| = |t|\,|A|$ trên các hạng thức, cùng các trường hợp giống hệt cho biến, λ và phép áp dụng. Một ngữ cảnh của $F\omega$ được ánh xạ theo từng khai báo.

Bằng quy nạp theo các suy dẫn: $\vdash |K| : \square$, theo tiên đề và quy tắc $(\square, \square)$; $\Theta \vdash A : K$ cho $|\Theta| \vdash |A| : |K|$, với quy tắc $(\square, *)$ cho $\forall$, quy tắc $(*, *)$ cho $\to$, và $(\square, \square)$ cho $\lambda X{:}K$; và $\Theta; \Gamma \vdash t : A$ cho $|\Theta|, |\Gamma| \vdash |t| : |A|$. Ánh xạ giao hoán với phép thế, $|A[X := B]| = |A|[X := |B|]$, nên một bước β của kiểu được ánh xạ thành một bước β. Do đó quy tắc của $F\omega$ đổi một kiểu thành một kiểu bằng nó theo β được ánh xạ thành quy tắc chuyển đổi, và trường hợp $t\,B$ cho $|t|\,|B| : |A|[X := |B|] = |A[X := B]|$ theo quy tắc áp dụng.
:::

::: solution exr:dept-coquand1988
1. Giả sử $t$ đóng, chuẩn tắc và $\vdash t : \bot$. Nó không phải là một biến hay một hạng thức trung tính, vì nó đóng. Nó không phải là một loại hay một tích, vì kiểu của chúng là các loại, và $\bot$ là một dạng chuẩn tắc khác với một loại. Vậy $t = \lambda C{:}D.\,u$. Bổ đề sinh và tính đơn ánh của Π cho $D \equiv *$ và $C : * \vdash u : C$, và $D = *$ vì cả hai đều chuẩn tắc. Bây giờ $u$ chuẩn tắc. Nó không phải là một λ, vì $C$ không chuyển đổi được với một tích. Nó không phải là một loại hay một tích, vì $C$ không phải là một loại. Vậy $u$ trung tính với đầu là $C$, biến duy nhất. Vì $C : *$ không phải là một tích, $u = C$, và khi đó $C : * \vdash C : C$ đòi $* \equiv C$, điều này sai. Nếu $\vdash t : \bot$ với một $t$ nào đó, thì $t$ có dạng chuẩn tắc theo @thm:dept-coc-sn, và dạng chuẩn tắc có kiểu $\bot$ theo @thm:dept-subject-reduction. Vậy không có hạng thức đóng nào có kiểu $\bot$, và $\lambda C$ phi mâu thuẫn.
2. Như ở phần 1, một hạng thức đóng chuẩn tắc $t$ có kiểu $\Pi X{:}*.\,X \to X$ là $\lambda X{:}*.\,u$ với $X : * \vdash u : X \to X$. Một $u$ trung tính sẽ có đầu là $X$, có kiểu $*$, kiểu này không chuyển đổi được với $X \to X$. Vậy $u = \lambda x{:}X.\,v$ với $X : *, x : X \vdash v : X$. Hạng thức $v$ không phải là một λ, một loại hay một tích, nên nó trung tính với đầu là $X$ hoặc $x$. Không kiểu nào trong hai kiểu đó là một tích, nên $v$ là $X$ hoặc $x$, và chỉ $x$ có kiểu $X$. Hạng thức đóng chuẩn tắc duy nhất là $\lambda X{:}*.\,\lambda x{:}X.\,x$.
:::

::: solution exr:dept-barendregt1992
Trên các kind, $|K| = *$ với mọi kind $K$, nên một biến $P : K$ trở thành một biến kiểu $P : *$. Bằng quy nạp theo một kiểu $B$, $|B[x := t]| = |B|$ với một hạng thức $t$, vì ánh xạ xóa các hạng thức trong kiểu. Trên các hạng thức, $|t[x := u]| = |t|[x := |u|]$ bằng quy nạp theo $t$.

1. Một bước β trong một kiểu co một redex của các hạng thức bên trong một đối số của một họ, mà ánh xạ xóa đi, hoặc co một redex $(\lambda x{:}A.B)\,t \to B[x := t]$ của một họ. Trong trường hợp thứ hai, cả hai vế đều được ánh xạ thành $|B|$ theo sự kiện thứ nhất. Một bước bên trong một phần của một kiểu Π không thay đổi phần nào của $|A| \to |B|$, bằng quy nạp. Vậy một bước β giữ nguyên ảnh, và $\equiv$ cũng vậy, vì nó được sinh bởi các bước.
2. Bằng quy nạp theo suy dẫn, cùng với khẳng định rằng một kiểu $A$ cho $|\Gamma| \vdash |A| : *$. Với quy tắc trừu tượng hóa với $\Gamma, x : A \vdash b : B$, giả thiết quy nạp cho $\lambda x{:}|A|.\,|b| : |A| \to |B|$. Với quy tắc áp dụng với $f : \Pi x{:}A.B$ và $a : A$, nó cho $|f|\,|a| : |B|$, và $|B[x := a]| = |B|$. Quy tắc khởi đầu và phép làm yếu giữ các biến hạng thức cùng các kiểu đã xóa của chúng. Với quy tắc chuyển đổi, phần 1 cho $|A| = |B|$.
3. Bước $(\lambda x{:}A.\,t)\,u \to t[x := u]$ được ánh xạ thành $(\lambda x{:}|A|.\,|t|)\,|u| \to |t|[x := |u|] = |t[x := u]|$. Trong ngữ cảnh $\mathrm{Nat} : *, \mathrm{Vec} : \mathrm{Nat} \to *, \mathrm{zero} : \mathrm{Nat}$, bước $\lambda v{:}(\lambda n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n)\,\mathrm{zero}.\,v \to \lambda v{:}\mathrm{Vec}\,\mathrm{zero}.\,v$ không được ánh xạ thành bước nào: cả hai vế đều được ánh xạ thành $\lambda v{:}\mathrm{Vec}.\,v$.
:::

::: solution exr:dept-lean-sigma
```lean
def p : (n : Nat) × Fin (n + 1) := ⟨3, 2⟩
example : p.fst = 3 := rfl
example : p.snd = 2 := rfl
```

Hạng thức `p.snd` có kiểu `Fin (p.fst + 1)`, theo quy tắc $\Sigma\mathrm{E}_2$. Vậy mệnh đề thứ hai là một đẳng thức trong kiểu đó, và chữ số `2` được tinh chế thành một hạng thức của `Fin (p.fst + 1)`. Cả hai chứng minh đều là `rfl`, nên nhân kiểm tra quyết định mỗi mệnh đề bằng phép chuyển đổi. Nó mở `p` theo quy tắc δ và co phép chiếu của cặp. Khi đó `p.fst` trở thành `3`, và kiểu của `2` trở thành `Fin (3 + 1)`, kiểu này tính ra `Fin 4`.
:::
