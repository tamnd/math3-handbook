---
title: "Khối lập phương λ"
source: content/F7-type-theory/07-dependent-types/04-dept-cube.md
source_hash: "2c605626"
translator: agent
reviewed_by: ""
---

Trong $\Pi n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$ một kiểu phụ thuộc vào một hạng thức. Trong $\forall X.X \to X$ một hạng thức nhận một kiểu làm đối số. Còn $\lambda X.X \to X$ là một toán tử kiểu, một hàm từ kiểu tới kiểu. Ba hướng phụ thuộc này là ba cách tạo một kiểu Π. Để phát biểu chúng bằng một bộ quy tắc duy nhất, kiểu và hạng thức dùng chung một cú pháp, và các loại phân loại các kiểu: $*$ là loại của các kiểu, và $\square$ là loại của $*$.

::: definition def:dept-pts (Hệ kiểu thuần)
Một **hệ kiểu thuần** được cho bởi một tập $\mathcal{S}$ các loại, một tập $\mathcal{A}$ các tiên đề $s_1 : s_2$ với $s_1, s_2 \in \mathcal{S}$, và một tập $\mathcal{R}$ các quy tắc $(s_1, s_2, s_3)$ với $s_1, s_2, s_3 \in \mathcal{S}$. Các hạng thức của nó là
$$ t ::= x \mid s \mid \Pi x{:}t.t \mid \lambda x{:}t.t \mid t\,t $$
với quy tắc β $(\lambda x{:}A.b)\,a \to_\beta b[x := a]$ và đẳng thức β $=_\beta$ của @def:ulc-beta-eta. Các quy tắc định kiểu của nó là
$$ \dfrac{}{\vdash s_1 : s_2}\ \mathrm{axiom}\ (s_1 : s_2 \in \mathcal{A}) \qquad \dfrac{\Gamma \vdash A : s}{\Gamma, x : A \vdash x : A}\ \mathrm{start} \qquad \dfrac{\Gamma \vdash t : C \quad \Gamma \vdash A : s}{\Gamma, x : A \vdash t : C}\ \mathrm{weakening} $$
$$ \begin{gathered} \dfrac{\Gamma \vdash A : s_1 \quad \Gamma, x : A \vdash B : s_2}{\Gamma \vdash \Pi x{:}A.B : s_3}\ \mathrm{product}\ ((s_1, s_2, s_3) \in \mathcal{R}) \\[8pt] \dfrac{\Gamma, x : A \vdash b : B \quad \Gamma \vdash \Pi x{:}A.B : s}{\Gamma \vdash \lambda x{:}A.b : \Pi x{:}A.B}\ \mathrm{abstraction} \end{gathered} $$
$$ \dfrac{\Gamma \vdash f : \Pi x{:}A.B \quad \Gamma \vdash a : A}{\Gamma \vdash f\,a : B[x := a]}\ \mathrm{application} \qquad \dfrac{\Gamma \vdash t : A \quad \Gamma \vdash B : s \quad A =_\beta B}{\Gamma \vdash t : B}\ \mathrm{conversion} $$
trong đó $s, s_1, s_2, s_3 \in \mathcal{S}$, và trong các quy tắc khởi đầu và làm yếu biến $x$ chưa được khai báo trong $\Gamma$. Một quy tắc $(s_1, s_2)$ là cách viết tắt của $(s_1, s_2, s_2)$.
:::

::: lean def:dept-pts
:::

Quy tắc chuyển đổi chính là quy tắc mà @sec:dept-pi đã ngầm thừa nhận. **Khối lập phương λ** là họ gồm tám hệ kiểu thuần với $\mathcal{S} = \{*, \square\}$, tiên đề $* : \square$, quy tắc $(*, *)$, và một tập con bất kỳ của $(\square, *)$, $(*, \square)$ và $(\square, \square)$. Quy tắc $(*, *)$ tạo ra các kiểu $A \to B$ của phép tính định kiểu đơn giản, và $(\square, *)$ tạo ra các kiểu $\Pi X{:}*.A$ của Hệ F. Quy tắc $(*, \square)$ tạo ra kind (kiểu của một kiểu) $\mathrm{Nat} \to *$ của một họ như $\mathrm{Vec}$, và $(\square, \square)$ tạo ra kind $* \to *$ của các toán tử kiểu. @fig:dept-cube vẽ tám đỉnh.

::: figure fig:dept-cube {fig=f7-dept-cube width=1.0}
Khối lập phương λ, với $\lambda{\to}$ ở góc trước, dưới, bên trái. Mỗi mũi tên thêm một quy tắc: lên trên $(\square, *)$, sang phải $(*, \square)$, ra sau $(\square, \square)$. Hệ F là $\lambda 2$, Hệ F$\omega$ (Hệ F với các toán tử kiểu) là $\lambda\omega$, các kiểu Π của @sec:dept-pi cho $\lambda P$, và $\lambda C$ có cả bốn quy tắc.
:::

@fig:dept-pts cho ba hệ dưới dạng dữ liệu. Lean không phải là một hệ kiểu thuần, nhưng các loại và các kiểu Π của nó theo cùng khuôn mẫu.

::: figure fig:dept-pts {fig=f7-dept-pts width=1.0}
Ba hệ kiểu thuần dưới dạng các bảng gồm các loại $\mathcal{S}$, các tiên đề $\mathcal{A}$ và các quy tắc $\mathcal{R}$. Phép tính định kiểu đơn giản và $\lambda C$ chỉ khác nhau ở các quy tắc. Trong Lean các loại tạo thành một tháp trên $\mathrm{Prop}$, và quy tắc $(s, \mathrm{Prop}, \mathrm{Prop})$ giữ mỗi kiểu Π vào một mệnh đề nằm trong $\mathrm{Prop}$.
:::

::: lemma lem:dept-pts-basic (Các tính chất của mọi hệ kiểu thuần) {lean="none: thư viện này chỉ có phép sinh cho kiểu Π, chưa có cho các dạng hạng khác và chưa có tính đơn ánh của Π"}
Trong mọi hệ kiểu thuần các điều sau đúng.

1. Phép thế: nếu $\Gamma, x : A, \Delta \vdash t : C$ và $\Gamma \vdash a : A$, thì $\Gamma, \Delta[x := a] \vdash t[x := a] : C[x := a]$.
2. Bổ đề sinh: nếu $\Gamma \vdash t : C$, thì các tiền đề của quy tắc tiên đề, khởi đầu, tích, trừu tượng hóa hoặc áp dụng ứng với dạng ngoài cùng của $t$ đúng với một số loại và kiểu nào đó. Kiểu $C$ bằng β với kiểu trong kết luận của quy tắc đó.
3. Kiểu được định kiểu: nếu $\Gamma \vdash t : C$, thì $C$ là một loại hoặc $\Gamma \vdash C : s$ với một loại $s$ nào đó.
4. Tính đơn ánh của Π: nếu $\Pi x{:}A.B =_\beta \Pi x{:}A'.B'$, thì $A =_\beta A'$ và $B =_\beta B'$.
:::

::: proof
Với phần 1, quy nạp theo phép suy dẫn. Mỗi quy tắc chuyển thành chính quy tắc đó sau phép thế, và quy tắc khởi đầu cho chính $x$ được thay bằng phép suy dẫn của $\Gamma \vdash a : A$, làm yếu bởi $\Delta[x := a]$.

Với phần 2, một phép suy dẫn của $\Gamma \vdash t : C$ kết thúc bằng quy tắc ứng với dạng ngoài cùng của $t$, rồi đến các bước làm yếu và chuyển đổi. Phép làm yếu chuyển vào các tiền đề, và phép chuyển đổi giữ cho $C$ bằng β.

Với phần 3, quy nạp theo phép suy dẫn. Trong trường hợp áp dụng, với $C = B[x := a]$, giả thiết quy nạp cho $\Gamma \vdash \Pi x{:}A.B : s$, bổ đề sinh cho $\Gamma, x : A \vdash B : s_2$, và phép thế cho $\Gamma \vdash B[x := a] : s_2$.

Với phần 4, định lý Church-Rosser (@thm:ulc-church-rosser) đúng với cùng chứng minh, vì $\Pi$ chỉ là thêm một phép buộc biến. Một phép rút gọn của $\Pi x{:}A.B$ nằm bên trong $A$ và $B$, nên kết quả rút gọn chung là $\Pi x{:}A_2.B_2$ với $A \twoheadrightarrow_\beta A_2$, $A' \twoheadrightarrow_\beta A_2$, $B \twoheadrightarrow_\beta B_2$ và $B' \twoheadrightarrow_\beta B_2$.
:::

::: theorem thm:dept-subject-reduction (Tính bảo toàn kiểu qua rút gọn) {lean="none: chứng minh cần tính đơn ánh của kiểu Pi, điều này cần tính hợp lưu của phép rút gọn beta, và chứng minh dài"}
Trong mọi hệ kiểu thuần, nếu $\Gamma \vdash t : C$ và $t \to_\beta t'$, thì $\Gamma \vdash t' : C$.
:::

::: proof
Bằng quy nạp theo phép suy dẫn, ta chứng minh thêm rằng một bước $\Gamma \to_\beta \Gamma'$ trong ngữ cảnh cho $\Gamma' \vdash t : C$. Khi redex nằm trong một tiền đề hoặc trong $\Gamma$, ta áp dụng giả thiết quy nạp và cùng quy tắc đó, và một bước chuyển đổi khôi phục kiểu của kết luận nếu nó đã thay đổi.

Trường hợp còn lại là quy tắc áp dụng khi $t = (\lambda x{:}A.b)\,a$ là redex và $t' = b[x := a]$. Các tiền đề là $\lambda x{:}A.b : \Pi x{:}A'.B'$ và $a : A'$, với $C = B'[x := a]$. Bổ đề sinh cho $\Gamma, x : A \vdash b : B$ và $\Gamma \vdash \Pi x{:}A.B : s$ với $\Pi x{:}A.B =_\beta \Pi x{:}A'.B'$. Theo tính đơn ánh của Π, $A =_\beta A'$ và $B =_\beta B'$. Bổ đề sinh cho $\Gamma \vdash A : s_1$, nên phép chuyển đổi cho $\Gamma \vdash a : A$, và phép thế cho $\Gamma \vdash b[x := a] : B[x := a]$. Các phần 3, 2 và 1 áp dụng cho $\Pi x{:}A'.B'$ cho $\Gamma \vdash C : s_2$, và $B[x := a] =_\beta C$, nên phép chuyển đổi cho $\Gamma \vdash b[x := a] : C$.
:::

::: theorem thm:dept-cube (Khối lập phương λ) {lean="none: thư viện này chỉ có kiểu của ba hạng trong các hệ có quy tắc, chưa có khẳng định rằng tám hệ khác nhau"}
1. Nếu hai hệ của khối lập phương có các tập quy tắc $\mathcal{R} \subseteq \mathcal{R}'$, thì mỗi phán đoán suy dẫn được với $\mathcal{R}$ cũng suy dẫn được với $\mathcal{R}'$. Vậy mỗi mũi tên của @fig:dept-cube là một phép bao hàm.
2. Trong ngữ cảnh $A : *$, hạng thức $\lambda B{:}*.\,\lambda x{:}B.x$ có kiểu đúng trong các hệ có $(\square, *)$, hạng thức $\lambda x{:}A.A$ đúng trong các hệ có $(*, \square)$, và hạng thức $\lambda B{:}*.\,B \to B$ đúng trong các hệ có $(\square, \square)$. Vậy tám hệ định kiểu cho tám tập hạng thức khác nhau.
:::

::: proof
Phần 1 đúng vì một phép suy dẫn với $\mathcal{R}$ chỉ dùng các quy tắc của $\mathcal{R}'$. Với phần 2 ta xét hạng thức đầu tiên; hai hạng thức còn lại tương tự. Với $(\square, *)$ hạng thức có kiểu $\Pi B{:}*.\,B \to B$, vì $(*, *)$ cho $B \to B : *$ trong ngữ cảnh $A : *, B : *$.

Ngược lại, giả sử $A : * \vdash \lambda B{:}*.\,\lambda x{:}B.x : C$. Bổ đề sinh cho một kiểu $D$ của $\lambda x{:}B.x$ trong $\Gamma = A : *, B : *$ với $A : * \vdash \Pi B{:}*.D : s$, rồi $A : * \vdash * : s_1$, $\Gamma \vdash D : s_2$ và một quy tắc $(s_1, s_2, s_3)$. Bổ đề sinh cho $*$ cho $s_1 =_\beta \square$, nên $s_1 = \square$, vì các hạng thức chuẩn tắc khác nhau thì không bằng β. Bổ đề sinh cho λ bên trong cho $D =_\beta B \to B$, và theo Church-Rosser và tính bảo toàn kiểu qua rút gọn, $\Gamma \vdash B \to B : s_2$. Cả hai phần của $B \to B$ đều có loại $*$, và quy tắc duy nhất của khối lập phương bắt đầu bằng $(*, *)$ là $(*, *, *)$, nên $s_2 = *$. Vậy quy tắc $(\square, *)$ thuộc hệ.
:::

::: algorithm alg:dept-pts (Suy luận kiểu cho một hệ kiểu thuần)
Đầu vào: các loại, tiên đề và quy tắc của một hệ, một ngữ cảnh, và một hạng thức $t$. Đầu ra: một kiểu của $t$, hoặc quy tắc đầu tiên thất bại.

1. Nếu $t$ là một loại $s$, trả về $s'$ với $s : s' \in \mathcal{A}$, hoặc thất bại với “no axiom”.
2. Nếu $t$ là một biến, trả về kiểu của nó trong ngữ cảnh.
3. Nếu $t = \Pi x{:}A.B$, suy ra loại $s_1$ của $A$ và, sau khi thêm $x : A$, loại $s_2$ của $B$, mỗi loại sai khác phép chuẩn hóa. Trả về $s_3$ nếu $(s_1, s_2, s_3) \in \mathcal{R}$, hoặc thất bại với “no rule”.
4. Nếu $t = \lambda x{:}A.b$, thêm $x : A$, suy ra kiểu $B$ của $b$, kiểm tra bằng bước 3 rằng $\Pi x{:}A.B$ có một loại, và trả về $\Pi x{:}A.B$.
5. Nếu $t = f\,a$, chuẩn hóa kiểu của $f$ thành $\Pi x{:}A.B$, suy ra kiểu $A'$ của $a$, so sánh các dạng chuẩn tắc của $A$ và $A'$, và trả về $B[x := a]$.
:::

::: lean alg:dept-pts
:::

Các bước đi theo bổ đề sinh, và phép chuẩn hóa dùng phương pháp của @sec:dept-checking. Bước 3 trong `pts.go` như sau:

```go file=examples/F7/dept/pts.go region=dept-pts
case *Pi:
    s1, err := r.sortOf(env, t.A)
    if err != nil {
        return nil, err
    }
    env2, done := r.bind(env, t.X, Eval(env, t.A))
    defer done()
    s2, err := r.sortOf(env2, t.B)
    if err != nil {
        return nil, err
    }
    if s3, ok := r.spec.Rules[[2]string{s1, s2}]; ok {
        return &VSort{s3}, nil
    }
    return nil, fmt.Errorf("no rule (%s, %s)", s1, s2)
```

Lệnh `dept -cube` chạy ba hạng thức thử của @thm:dept-cube, cùng với hàm đồng nhất thông thường $\lambda x{:}A.x$ cho $(*, *)$, trên tám đỉnh. Ở đây `λω_` là ký hiệu cho $\lambda\underline{\omega}$:

```text
rule  (*,*) (□,*) (*,□) (□,□)
λ→    yes   no    no    no
λ2    yes   yes   no    no
λω_   yes   no    no    yes
λω    yes   yes   no    yes
λP    yes   no    yes   no
λP2   yes   yes   yes   no
λPω_  yes   no    yes   yes
λC    yes   yes   yes   yes
```

Trong $\lambda{\to}$ hàm đồng nhất đa hình thất bại ở bước 3 với `no rule (□, *)`.

::: proposition prop:dept-system-f (Hệ F là λ2) {lean="none: phép dịch cần một dãy chỉ số chung cho các biến kiểu và biến hạng thức của System F, và chứng minh dài"}
Dịch các kiểu và hạng thức của Hệ F (@def:sysf-typing) bằng $\forall X.A \mapsto \Pi X{:}*.A$, $A \to B \mapsto \Pi y{:}A.B$ với $y$ mới, $\Lambda X.M \mapsto \lambda X{:}*.M$ và $M\,[A] \mapsto M\,A$, và viết $M'$ cho bản dịch của $M$. Nếu $\Gamma \vdash M : A$ trong Hệ F, thì $\Theta \vdash M' : A'$ trong $\lambda 2$ với mỗi ngữ cảnh $\Theta$ liệt kê $\Gamma'$ và một khai báo $X : *$ cho mỗi biến kiểu tự do trong $\Gamma$, $M$ hoặc $A$, mỗi khai báo đứng trước lần dùng đầu tiên của nó.
:::

::: proof
Trước hết, nếu các biến kiểu tự do của $A$ được khai báo trong $\Theta$, thì $\Theta \vdash A' : *$, bằng quy nạp theo $A$: một biến nhờ khởi đầu và làm yếu, một mũi tên nhờ $(*, *)$, và $\forall X.A$ nhờ $(\square, *)$.

Giờ ta quy nạp theo phép suy dẫn, với mọi $\Theta$ như vậy. Các quy tắc var, ${\to}\mathrm{I}$ và ${\to}\mathrm{E}$ chuyển thành khởi đầu cùng làm yếu, trừu tượng hóa và áp dụng. Với ${\forall}\mathrm{I}$, giả sử $\Gamma \vdash M : A$ với $X \notin \operatorname{FTV}(\Gamma)$. Khi đó $\Theta, X : *$ là một ngữ cảnh có dạng cần thiết, vì không kiểu nào của $\Gamma'$ dùng $X$. Giả thiết quy nạp cho $\Theta, X : * \vdash M' : A'$, và quy tắc trừu tượng hóa cho $\Theta \vdash \lambda X{:}*.M' : \Pi X{:}*.A'$. Với ${\forall}\mathrm{E}$, khẳng định đầu tiên cho $\Theta \vdash B' : *$, quy tắc áp dụng cho $\Theta \vdash M'\,B' : A'[X := B']$, và $A'[X := B']$ là bản dịch của $A[X := B]$.
:::

Chiều ngược lại cũng đúng [@barendregt1992].

::: check chk:dept-cube
1. Kiểu $\mathrm{Nat} \to *$ cần quy tắc nào, và những đỉnh nào có quy tắc đó?
2. Trong ngữ cảnh $A : *$, ở những đỉnh nào thì $\lambda F{:}* \to *.\,F\,A$ có kiểu?
3. Vì sao tiên đề $* : \square$ không cho $\square$ một kiểu?
:::
