---
title: Tính đúng đắn
source: content/F2-logic/04-propositional-completeness/01-psc-soundness.md
source_hash: "3d070491"
translator: agent
reviewed_by: ""
---

Mỗi quy tắc của suy diễn tự nhiên đã được chọn để khớp với các bảng chân trị. Trong mục này ta biến nhận xét đó thành một định lý, và dùng định lý để chứng minh rằng một số công thức không suy dẫn được.

## Định lý đúng đắn

Như trong Chương 3, một phép suy dẫn đọc $\neg \varphi$ là $\varphi \to \bot$ và $\varphi \leftrightarrow \psi$ là $(\varphi \to \psi) \wedge (\psi \to \varphi)$. Các dạng này có cùng giá trị dưới mỗi phép gán, vì $\max(1 - a, 0) = 1 - a$. Vậy cách đọc này không đổi giá trị nào, và ta chỉ cần xét các phép nối $\wedge$, $\vee$, $\to$ và hằng $\bot$.

::: theorem thm:psc-soundness (Tính đúng đắn)
Với mỗi tập công thức $\Gamma$ và mỗi công thức $\varphi$: nếu $\Gamma \vdash \varphi$ thì $\Gamma \models \varphi$.
:::

**Định lý đúng đắn** nói rằng các phép suy dẫn không bao giờ dẫn từ các giả thiết đúng tới một kết luận sai. Chứng minh của nó cần một khẳng định mạnh hơn, về mỗi phép suy dẫn và các giả thiết mở của nó. Các giả thiết mở của một phép suy dẫn có thể thay đổi từ một tiền đề tới kết luận, và phép quy nạp phải theo dõi chúng.

::: proof
Với một phép suy dẫn $D$ có kết luận $\varphi$ và tập giả thiết mở $A$, gọi $P(D)$ là phát biểu: mỗi phép gán chân trị $v$ thỏa các công thức của mọi cặp trong $A$ đều thỏa $\varphi$. Ta chứng minh $P(D)$ với mỗi $D$ bằng quy nạp trên phép suy dẫn (@lem:pnd-induction-derivations). Khi đó định lý suy ra: nếu $D$ suy dẫn $\varphi$ từ $\Gamma$, các công thức của $A$ nằm trong $\Gamma$, nên mỗi $v$ thỏa $\Gamma$ đều thỏa chúng, và do đó $\overline{v}(\varphi) = 1$.

Một phép suy dẫn có một nút $\varphi$ có $A = \{(\varphi, n)\}$, và $P$ đúng. Bây giờ cho $D$ kết thúc bằng một quy tắc, cho $D_1, \dots, D_k$ là các phép suy dẫn của các tiền đề của nó với các tập giả thiết mở $A_1, \dots, A_k$, và giả sử $P$ đúng với mỗi $D_i$. Cố định một phép gán $v$ thỏa các công thức của $A$. Với mỗi tiền đề mà quy tắc không rút bỏ gì, $A_i \subseteq A$, nên $v$ thỏa các công thức của $A_i$ và tiền đề đúng dưới $v$. Ta kiểm tra từng quy tắc.

1. ${\wedge}\mathrm{I}$, ${\wedge}\mathrm{E}$, ${\vee}\mathrm{I}$ và ${\to}\mathrm{E}$ không rút bỏ gì. Các tiền đề của chúng đúng dưới $v$, và các bảng chân trị cho kết luận: $\min(a, b) = 1$ khi $a = b = 1$; $a = 1$ khi $\min(a, b) = 1$; $\max(a, b) = 1$ khi $a = 1$; và $b = 1$ khi $a = 1$ và $\max(1 - a, b) = 1$.
2. ${\bot}\mathrm{E}$. Tiền đề $\bot$ của nó sẽ phải đúng dưới $v$, điều này không thể xảy ra. Vậy không $v$ nào thỏa các công thức của $A$, và $P(D)$ đúng.
3. ${\to}\mathrm{I}^n$, với kết luận $\varphi \to \psi$. Nếu $\overline{v}(\varphi) = 0$ thì $\overline{v}(\varphi \to \psi) = 1$. Nếu $\overline{v}(\varphi) = 1$ thì $v$ thỏa các công thức của $A_1$, vì $A_1 \subseteq A \cup \{(\varphi, n)\}$. Theo $P(D_1)$, $\overline{v}(\psi) = 1$, nên $\overline{v}(\varphi \to \psi) = 1$.
4. ${\vee}\mathrm{E}^{m, n}$, với các tiền đề $\varphi \vee \psi$, $\chi$ và $\chi$. Tiền đề thứ nhất không rút bỏ gì, nên $\overline{v}(\varphi \vee \psi) = 1$. Giả sử $\overline{v}(\varphi) = 1$. Khi đó $v$ thỏa các công thức của $A_2 \subseteq A \cup \{(\varphi, m)\}$, và $P(D_2)$ cho $\overline{v}(\chi) = 1$. Trường hợp $\overline{v}(\psi) = 1$ dùng $D_3$ theo cùng cách.
5. $\mathrm{RAA}^n$, với kết luận $\varphi$. Nếu $\overline{v}(\varphi) = 0$ thì $\overline{v}(\neg \varphi) = 1$, và $v$ thỏa các công thức của $A_1 \subseteq A \cup \{(\neg \varphi, n)\}$. Theo $P(D_1)$, $\overline{v}(\bot) = 1$, điều này không thể xảy ra. Vậy $\overline{v}(\varphi) = 1$.

Vậy $P(D)$ đúng trong mọi trường hợp.
:::

::: lean thm:psc-soundness
:::

Trường hợp ${\to}\mathrm{I}$ cho thấy vì sao khẳng định phải nói về các giả thiết mở chứ không chỉ về $\Gamma$. Bên trong phép suy dẫn, tiền đề $\psi$ phụ thuộc vào giả thiết thêm $\varphi$, và nó không nhất thiết đúng dưới $v$. Phép quy nạp theo dõi giả thiết từ lá xuống tới quy tắc rút bỏ nó.

## Chỉ ra rằng một công thức không suy dẫn được

Tính đúng đắn biến một câu hỏi về mọi phép suy dẫn thành một câu hỏi về một phép gán. Để chứng minh $\Gamma \nvdash \varphi$, ta không thể liệt kê các phép suy dẫn, vì có vô hạn phép suy dẫn. Nhưng nếu ta tìm được một phép gán $v$ thỏa $\Gamma$ và cho $\varphi$ giá trị $0$, thì $\Gamma \not\models \varphi$, và tính đúng đắn cho $\Gamma \nvdash \varphi$. Một $v$ như thế là một *phản mô hình*.

::: example ex:psc-converse (Chiều đảo không suy dẫn được)
$p$ có suy dẫn được từ $p \to q$ và $q$ không? Đọc bằng lời thường, đây là bước “nếu trời mưa thì đường ướt; đường ướt; vậy trời mưa”, một bước không hợp lệ. Phép gán $v(p) = 0$, $v(q) = 1$ cho $p \to q$ và $q$ giá trị $1$ và cho $p$ giá trị $0$. Vậy $p \to q, q \not\models p$, và theo tính đúng đắn $p \to q, q \nvdash p$. @fig:psc-countermodel cho thấy bảng, với phản mô hình ở hàng thứ ba.
:::

::: figure fig:psc-countermodel {fig=f2-psc-countermodel width=0.7}
Bảng của hai giả thiết $p \to q$ và $q$ và kết luận $p$. Ở các hàng mà cả hai giả thiết có giá trị $1$, kết luận phải có giá trị $1$ thì mới là một hệ quả. Hàng được đánh dấu $p = 0$, $q = 1$ phá vỡ điều này. Nó là một phản mô hình, và theo tính đúng đắn không có phép suy dẫn nào của $p$ từ $p \to q$ và $q$.
:::

Cùng phương pháp đó chứng minh rằng các quy tắc của Chương 3 không thể suy dẫn $\bot$ mà không có giả thiết nào: mỗi phép gán cho $\bot$ giá trị $0$. Một phản mô hình là một chứng chỉ ngắn cho tính không suy dẫn được, giống như một phép suy dẫn là một chứng chỉ cho tính suy dẫn được. Một chương trình tìm một phản mô hình bằng tìm kiếm. Nó hỏi $\Gamma \cup \{\neg \varphi\}$ có thỏa được không (@prop:plf-consequence-unsat), với các công cụ của Chương 2.

::: algorithm alg:psc-countermodel (Tìm một phản mô hình)
Đầu vào: một tập hữu hạn $\Gamma$ các công thức và một công thức $\varphi$. Đầu ra: một phép gán $v$ thỏa $\Gamma$ với $\overline{v}(\varphi) = 0$, hoặc câu trả lời rằng $\Gamma \models \varphi$.

1. $C \gets$ các mệnh đề tuyển của phép biến đổi Tseitin của mỗi công thức của $\Gamma$ và của $\neg \varphi$, với các biến mới khác nhau giữa các công thức
2. chạy DPLL trên $C$; nếu nó báo rằng $C$ không thỏa được, trả về “$\Gamma \models \varphi$”
3. ngược lại, trả về các giá trị của phép gán thỏa trên các biến của $\Gamma$ và $\varphi$
:::

Phép biến đổi Tseitin giữ tính thỏa được (@prop:bool-tseitin), và các mệnh đề tuyển của các công thức khác nhau chỉ có chung các biến của các công thức. Vậy $C$ thỏa được đúng khi $\Gamma \cup \{\neg \varphi\}$ thỏa được. Gói examples/F2/sat thực hiện thuật toán với các hàm `Tseitin` và `DPLL` của Chương 2:

```go file=examples/F2/sat/countermodel.go region=countermodel
var vs Vars
var c CNF
for _, g := range gamma {
    c = append(c, Tseitin(g, &vs)...)
}
c = append(c, Tseitin(formula.Neg(phi), &vs)...)
v, ok := DPLL(c, len(vs.Names), &Stats{})
if !ok {
    return nil, false // Γ ∪ {¬φ} is unsatisfiable, so Γ ⊨ φ
}
a := formula.Assignment{}
for k, name := range vs.Names {
    if name[0] != '_' { // skip the new variables of the Tseitin transformation
        a[name] = v[k+1]
    }
}
return a, true
```

Các kiểm thử của gói chạy `Countermodel` trên các hằng đúng của F1, Chương 1, nơi nó không tìm thấy phản mô hình nào, và trên các cặp ngẫu nhiên $\Gamma$, $\varphi$, nơi nó khớp với bảng chân trị. Khi nó trả về “$\Gamma \models \varphi$”, @sec:psc-completeness chỉ ra rằng có một phép suy dẫn. Chương trình không dựng phép suy dẫn đó.

## Một bảng ba giá trị

Chương 3 khẳng định rằng mỗi phép suy dẫn của luật Peirce đều dùng RAA (@prop:pnd-peirce), và rằng $p \vee \neg p$ không có phép suy dẫn trực giác nào. Tính đúng đắn với các giá trị $0$ và $1$ không thể chỉ ra điều này, vì các công thức này là hằng đúng. Ta thay đổi các giá trị. Lấy ba giá trị $0 < \tfrac{1}{2} < 1$, và định nghĩa các hàm trên chúng:
$$ a \wedge b = \min(a, b), \qquad a \vee b = \max(a, b), \qquad a \to b = \begin{cases} 1 & \text{nếu } a \leq b, \\ b & \text{nếu } a > b, \end{cases} \qquad \bot = 0. $$
Trên $0$ và $1$ đây là các bảng chân trị của Chương 1. Với $\neg a = a \to 0$ ta được $\neg 0 = 1$ và $\neg \tfrac{1}{2} = \neg 1 = 0$. Một phép gán ba giá trị $w$ cho mỗi biến một trong ba giá trị, và nó mở rộng lên mọi công thức nhờ các hàm này, như trong @thm:plf-valuation-extension. Ta viết $\overline{w}(\varphi)$ cho giá trị của $\varphi$.

::: proposition prop:psc-peirce-not-intuitionistic (Ba giá trị và logic trực giác)
Cho $D$ là một phép suy dẫn trực giác có kết luận $\varphi$ và tập giả thiết mở $A$. Với mỗi phép gán ba giá trị $w$, $\overline{w}(\varphi) \geq \min \{\overline{w}(\chi) : (\chi, n) \in A\}$, trong đó cực tiểu của tập rỗng là $1$. Nói riêng, nếu $\vdash_{\mathrm{i}} \varphi$ thì $\overline{w}(\varphi) = 1$ với mỗi $w$. Vậy không công thức nào trong
$$ p \vee \neg p, \qquad \neg \neg p \to p, \qquad ((p \to q) \to p) \to p $$
suy dẫn được mà không dùng RAA.
:::

::: proof
Hai sự kiện về ba giá trị là xương sống của chứng minh. Thứ nhất, với mọi $a$, $b$, $c$: $\min(c, a) \leq b$ khi và chỉ khi $c \leq (a \to b)$. Nếu $a \leq b$, cả hai vế đều đúng. Nếu $a > b$, vế phải nói $c \leq b$, và $\min(c, a) \leq b$ đúng khi và chỉ khi $c \leq b$, vì $a > b$. Thứ hai, $\min(c, \max(a, b)) = \max(\min(c, a), \min(c, b))$, như với mọi số.

Viết $m(A)$ cho cực tiểu của các giá trị của các công thức của $A$. Ta chứng minh $\overline{w}(\varphi) \geq m(A)$ bằng quy nạp trên $D$, như trong chứng minh của @thm:psc-soundness. Một phép suy dẫn có một nút là hiển nhiên. Với ${\wedge}\mathrm{I}$, ${\wedge}\mathrm{E}$ và ${\vee}\mathrm{I}$ khẳng định suy ra từ các tính chất của $\min$ và $\max$. Với ${\to}\mathrm{E}$, sự kiện thứ nhất với $c = (a \to b)$ cho $\min(a \to b, a) \leq b$. Với ${\bot}\mathrm{E}$, $m(A) \leq \overline{w}(\bot) = 0$, nên $m(A) = 0$. Với ${\to}\mathrm{I}^n$ có kết luận $\varphi \to \psi$: $A_1 \subseteq A \cup \{(\varphi, n)\}$, nên $\min(m(A), \overline{w}(\varphi)) \leq m(A_1) \leq \overline{w}(\psi)$, và sự kiện thứ nhất cho $m(A) \leq \overline{w}(\varphi \to \psi)$. Với ${\vee}\mathrm{E}$, đặt $m = m(A)$. Khi đó $m \leq \max(\overline{w}(\varphi), \overline{w}(\psi))$, và $\min(m, \overline{w}(\varphi)) \leq \overline{w}(\chi)$ và $\min(m, \overline{w}(\psi)) \leq \overline{w}(\chi)$ theo hai tiền đề còn lại. Sự kiện thứ hai cho $m = \min(m, \max(\overline{w}(\varphi), \overline{w}(\psi))) \leq \overline{w}(\chi)$.

Bây giờ đặt $w(p) = \tfrac{1}{2}$ và $w(q) = 0$. Khi đó $\overline{w}(p \vee \neg p) = \max(\tfrac{1}{2}, 0) = \tfrac{1}{2}$ và $\overline{w}(\neg \neg p \to p) = (1 \to \tfrac{1}{2}) = \tfrac{1}{2}$. Với luật Peirce, $p \to q = 0$, nên $(p \to q) \to p = 1$, và cả công thức có giá trị $1 \to \tfrac{1}{2} = \tfrac{1}{2}$. Không công thức nào trong ba công thức có giá trị $1$.
:::

::: lean prop:psc-peirce-not-intuitionistic
:::

Quy tắc RAA là chỗ chứng minh đổ vỡ, và nó phải đổ vỡ, vì RAA suy dẫn được cả ba công thức. Trong phép suy dẫn của $\neg \neg p \to p$, RAA suy dẫn $p$ từ một phép suy dẫn của $\bot$ từ $\neg \neg p$ và $\neg p$. Dưới $w(p) = \tfrac{1}{2}$ giả thiết $\neg p$ có giá trị $0$, nên khẳng định cho tiền đề chỉ nói $0 \geq 0$. Nhưng kết luận $p$ có một giả thiết mở duy nhất $\neg \neg p$, với giá trị $1$, và $p$ có giá trị $\tfrac{1}{2}$. @fig:psc-three-valued cho các phép tính. Ba giá trị tạo thành một đại số Heyting nhỏ, và chứng minh vẫn đúng với mỗi đại số Heyting thay cho ba giá trị này. Các mô hình Kripke làm cùng việc đó cho mọi công thức mà logic trực giác không suy dẫn được [@vandalen2013].

::: figure fig:psc-three-valued {fig=f2-psc-three-valued width=0.95}
Trái: bảng của $a \to b$ trên các giá trị $0$, $\tfrac{1}{2}$ và $1$. Bốn ô ở góc là bảng cổ điển. Phải: các giá trị của ba công thức của @prop:psc-peirce-not-intuitionistic dưới $w(p) = \tfrac{1}{2}$, $w(q) = 0$, tính từ trong ra ngoài. Mỗi công thức kết thúc với giá trị $\tfrac{1}{2}$, không phải $1$.
:::

::: check chk:psc-soundness
1. Tìm một phản mô hình chỉ ra $p \vee q \nvdash p \wedge q$.
2. Trong chứng minh của @thm:psc-soundness, trường hợp nào dùng việc $\bot$ sai dưới mỗi phép gán?
3. Tính giá trị của $\neg \neg (p \vee \neg p)$ dưới $w(p) = \tfrac{1}{2}$. Kết quả có khớp với $\vdash_{\mathrm{i}} \neg \neg (p \vee \neg p)$ của Chương 3 không?
:::
