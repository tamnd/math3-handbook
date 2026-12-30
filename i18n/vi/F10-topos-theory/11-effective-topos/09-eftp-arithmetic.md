---
title: "Số học trong topos hiện thực hóa"
source: content/F10-topos-theory/11-effective-topos/09-eftp-arithmetic.md
source_hash: "5b817b91"
translator: agent
reviewed_by: ""
---

Topos $\mathsf{RT}(\mathbb{A})$ có một vật số tự nhiên, và số học của nó là tính hiện thực hóa được của Kleene. Ở đây ta chứng minh điều này và dùng nó: các ánh xạ $N \to N$ là các hàm mà một chương trình tính được, và luật bài trung không đúng cho một vị từ trên $U$. Như trước, $\mathbb{A}$ là một đại số tổ hợp tử bộ phận không tầm thường.

Ta thường dùng dạng sau của phần 5 của @prop:eftp-programs, chứng minh bằng quy nạp theo $n$. Với mỗi $n$, cho $\Theta(n)$ là một tập con của $\mathbb{A}$. Nếu $a \in \Theta(0)$, và $f \, \overline{n} \, b \in \Theta(n + 1)$ với mọi $n$ và mọi $b \in \Theta(n)$, thì $\mathsf{r} \, a \, f \, \overline{n} \in \Theta(n)$ với mọi $n$.

::: proposition prop:eftp-numbers (Các số tự nhiên) {lean="none: chương này không có liên kết với Lean"}
Trong $\mathsf{RT}(\mathbb{A})$, vật $I N$ cùng điểm $0$ và ánh xạ $\operatorname{succ}$, cả hai đều là ảnh của các ánh xạ giữa các assembly, là một vật số tự nhiên theo nghĩa của @def:etop-nno.
:::

::: proof
Ta viết $N$ thay cho $I N$. Hàm $n \mapsto n + 1$ có phần tử theo dõi $\operatorname{succ}$, và điểm $0$ có phần tử theo dõi $\mathsf{k} \, \overline{0}$. Cho $(X, \delta)$ là một vật, và cho $P : 1 \to X$ và $F : X \to X$ là các quan hệ hàm. Viết $P(x)$ thay cho $P(\ast, x)$. Định nghĩa các vị từ $H_n$ trên $X$ bởi $H_0 = P$ và $H_{n+1}(x) = \exists x' \, (H_n(x') \wedge F(x', x))$, và đặt $H(n, x) = \{ \mathsf{p} \, \overline{n} \, a : a \in H_n(x) \}$.

*$H$ là một quan hệ hàm $N \to X$.* Mỗi luật đòi hỏi một phần tử, cùng một phần tử cho mọi $n$, nhận $\overline{n}$ và một phần tử hiện thực hóa liên quan đến $H_n$. Ta có phần tử đó từ dạng quy nạp ở trên: các luật của $P$ cho $\Theta(0)$, và các luật của $F$ cho bước quy nạp. Chẳng hạn, với tính đơn trị, cho $\Theta(n)$ là tập các $c$ sao cho $c \, a \, a' \in \delta(x, x')$ với mọi $a \in H_n(x)$ và mọi $a' \in H_n(x')$. Tính đơn trị của $P$ cho một phần tử $a_0$ của $\Theta(0)$. Với bước quy nạp, từ $H_n(y) \wedge F(y, x)$ và $H_n(y') \wedge F(y', x')$, một phần tử $b \in \Theta(n)$ cho $\delta(y, y')$. Tính ngoại diên của $F$ cho $F(y, x')$, và tính đơn trị của $F$ cho $\delta(x, x')$. Các bước này có tính đều theo $n$, nên chúng định nghĩa một $f$ sao cho $f \, \overline{n} \, b \in \Theta(n+1)$. Một phần tử hiện thực hóa của $H(n, x) \wedge H(n, x')$ là $w = \mathsf{p} \, (\mathsf{p} \, \overline{n} \, a) \, (\mathsf{p} \, \overline{n} \, a')$. Vậy $\lambda^* w . \, \mathsf{r} \, a_0 \, f \, (\mathsf{p}_0 (\mathsf{p}_0 w)) \, (\mathsf{p}_1 (\mathsf{p}_0 w)) \, (\mathsf{p}_1 (\mathsf{p}_1 w))$ hiện thực hóa tính đơn trị của $H$. Tính ngặt, tính ngoại diên và tính toàn phần được chứng minh theo cùng cách; với tính toàn phần, $\Theta(n) = \bigcup_x H_n(x)$.

*Các phương trình.* $H \circ 0 \dashv\vdash P$ và $H \circ \operatorname{succ} \dashv\vdash F \circ H$ đúng theo định nghĩa của $H_{n+1}$; các phần tử hiện thực hóa thêm vào hoặc bỏ đi nhãn $\overline{n}$.

*Tính duy nhất.* Giả sử $K : N \to X$ thỏa mãn cả hai phương trình, và cho $\Theta(n)$ là tập các $c$ sao cho $c \, a \in H_n(x)$ với mọi $x$ và mọi $a \in K(n, x)$. $K \circ 0 \dashv\vdash P$ cho một phần tử của $\Theta(0)$. $K \circ \operatorname{succ} \dashv\vdash F \circ K$ biến một phần tử hiện thực hóa của $K(n + 1, x)$, cùng với $\overline{n} \in E_N(n)$, thành một phần tử hiện thực hóa của $\exists x' \, (K(n, x') \wedge F(x', x))$, và khi đó $b \in \Theta(n)$ cho một phần tử hiện thực hóa của $H_{n+1}(x)$. Vậy dạng quy nạp cho $K \vdash H$, và $K \dashv\vdash H$ theo @lem:eftp-category.
:::

::: theorem thm:eftp-functions (Các ánh xạ từ các số đến các số) {lean="none: chương này không có liên kết với Lean"}
Các ánh xạ $N \to N$ trong $\mathsf{RT}(\mathbb{A})$ là các hàm $f : \mathbb{N} \to \mathbb{N}$ sao cho có một $t \in \mathbb{A}$ thỏa mãn $t \, \overline{n} = \overline{f(n)}$ với mọi $n$.

1. Trong $\mathsf{Eff}$, đó là các hàm tính được toàn phần.
2. Trong $\mathsf{RT}(\mathcal{P}(\mathbb{N}))$, với mô hình đồ thị, đó là mọi hàm $\mathbb{N} \to \mathbb{N}$.
:::

::: proof
Khẳng định đầu tiên là tính đầy đủ và trung thành trong @prop:eftp-assemblies-embed. Trong $\mathcal{K}_1$, hạng thức số $\overline{n}$ là một số mà một chương trình tính được từ $n$. Một chương trình tìm ra $n$ từ $\overline{n}$ bằng cách tìm kiếm lần lượt qua $\overline{0}, \overline{1}, \dots$, và phép tìm kiếm này dừng trên các hạng thức số. Vậy nếu $f$ tính được, thì $n \mapsto \overline{f(n)}$ cũng tính được trên các hạng thức số, và sự kiện 1 của @sec:eftp-algebras cho $t$. Ngược lại, $f(n)$ tìm được từ $t \, \overline{n}$ nhờ sự kiện 2 và phép tìm kiếm.

Trong mô hình đồ thị, cho $\gamma$ là hàm $n \mapsto n + 1$. Theo @thm:eftp-graph-model và bằng quy nạp theo $n$, phần tử $c = \lambda^* x . \, \mathsf{r} \, \{0\} \, (\lambda^* m \, b . \, \Gamma_\gamma \, b) \, x$ thỏa mãn $c \, \overline{n} = \{ n \}$. Đặt $e = \{ \operatorname{cp}(2^j, m) : j \in \mathbb{N}, \ m \in \overline{j} \}$. Như trong định lý đó, $e \cdot \{ j \} = \overline{j}$. Vậy $t = \lambda^* x . \, e \, (\Gamma_f \, (c \, x))$ thỏa mãn $t \, \overline{n} = e \cdot \{ f(n) \} = \overline{f(n)}$.
:::

Vậy hai topos hiện thực hóa có thể có các ánh xạ $N \to N$ khác nhau. Trong $\mathsf{Eff}$ ta có thể chứng minh nhiều hơn: dạng nội tại của luận đề Church đúng, và mỗi ánh xạ $N^N \to N$ đều liên tục [@hyland1982; @vanoosten2008]. Ta không chứng minh các kết quả này.

## Các quy tắc của Kleene trở lại

Cho $\phi$ là một công thức số học có các công thức nguyên tử là các quan hệ $R \subseteq \mathbb{N}^k$. Diễn giải $R$ là vật con của $N^k$ với vị từ bằng $E(\vec{n})$ tại những $\vec{n}$ mà $R(\vec{n})$ đúng và bằng $\varnothing$ tại những điểm còn lại. Với một câu $\phi$ có các tham số lấy từ $\mathbb{N}$, định nghĩa $\rho(\phi) \subseteq \mathbb{A}$ bằng các quy tắc của Kleene: $\rho(R(\vec{n}))$ là $\mathbb{A}$ nếu $R(\vec{n})$ đúng và là $\varnothing$ trong trường hợp ngược lại, các phép nối là các phép nối của @sec:eftp-tripos, và
$$ \rho(\exists m \, \phi(m)) = \{ \mathsf{p} \, \overline{m} \, b : b \in \rho(\phi(m)) \} , \qquad \rho(\forall m \, \phi(m)) = \{ c : c \, \overline{m} \in \rho(\phi(m)) \text{ với mọi } m \} . $$

::: proposition prop:eftp-arithmetic (Số học là tính hiện thực hóa được) {lean="none: chương này không có liên kết với Lean"}
Với mỗi công thức số học $\phi(\vec{x})$, nghĩa của công thức đó trong $N^k$ là vật con có vị từ $\vec{n} \mapsto E(\vec{n}) \wedge \rho(\phi(\vec{n}))$. Một câu $\phi$ là hằng đúng trong $\mathsf{RT}(\mathbb{A})$ khi và chỉ khi $\rho(\phi) \ne \varnothing$.
:::

::: proof
Bằng quy nạp theo $\phi$, dùng @lem:eftp-logic cho mỗi mục. Với các công thức nguyên tử, khẳng định đúng nhờ cách chọn nghĩa của chúng. Với $\wedge$ và $\vee$, hai vị từ trùng nhau, chỉ sai khác vị trí của phần tử hiện thực hóa của $E(\vec{n})$. Với $\Rightarrow$, topos cho $E \wedge ((E \wedge \rho\phi) \Rightarrow (E \wedge \rho\psi))$; phần tử hiện thực hóa của $E(\vec{n})$ có sẵn cho phép chuyển qua lại giữa vị từ này và $E \wedge (\rho\phi \Rightarrow \rho\psi)$. Với $\exists m$, $\exists_\pi$ cho hợp trên mọi $m$ của các tập $E(\vec{n}, m) \wedge \rho(\phi(\vec{n}, m))$, và các phần tử của hợp này mang $\overline{m}$, đúng như quy tắc của Kleene đòi hỏi. Với $\forall m$, một phần tử hiện thực hóa của $E(m) \Rightarrow \dots$ nhận $\overline{m}$, phần tử hiện thực hóa duy nhất của $E(m)$, đúng như quy tắc của Kleene đòi hỏi. Với một câu, $E = \mathbb{A}$ trên $1$, và $\rho(\phi) \dashv\vdash \mathbb{A}$ khi và chỉ khi $\rho(\phi)$ có một phần tử $b$, vì khi đó $\mathsf{k} \, b$ hiện thực hóa $\mathbb{A} \vdash \rho(\phi)$.
:::

::: example ex:eftp-parity (Chẵn hoặc lẻ)
Câu $\forall n \, \exists m \, (n = 2m \vee n = 2m + 1)$ là hằng đúng. Một phần tử hiện thực hóa của nó là
$$ \mathsf{r} \, (\mathsf{p} \, \overline{0} \, (\mathsf{p} \, \mathsf{tt} \, \mathsf{k})) \, \bigl( \lambda^* x \, y . \, \mathsf{p}_0 (\mathsf{p}_1 y) \, (\mathsf{p} \, (\mathsf{p}_0 y) \, (\mathsf{p} \, \mathsf{ff} \, \mathsf{k})) \, (\mathsf{p} \, (\operatorname{succ} (\mathsf{p}_0 y)) \, (\mathsf{p} \, \mathsf{tt} \, \mathsf{k})) \bigr) . $$
Trên $\overline{n}$, nó trả về $\mathsf{p} \, \overline{m} \, (\mathsf{p} \, \mathsf{tt} \, \mathsf{k})$ nếu $n = 2m$ và $\mathsf{p} \, \overline{m} \, (\mathsf{p} \, \mathsf{ff} \, \mathsf{k})$ nếu $n = 2m + 1$; ở đây $\mathsf{k}$ hiện thực hóa đẳng thức đúng. Bước quy nạp đọc nhãn của câu trả lời cho $n$. Cả hai nhánh đều có giá trị, nên không cần phép phân trường hợp. Phép thử `TestParity` chạy phần tử này với $n < 8$, và @fig:eftp-opening cho thấy bảng kết quả.
:::

## Một phần tử quyết định không tồn tại

::: proposition prop:eftp-no-decider (Luật bài trung không đúng) {lean="none: chương này không có liên kết với Lean"}
Cho $D$ là vật con của $U$ với vị từ $D(a) = \{ a \}$ nếu $a \, a = \mathsf{ff}$ và $D(a) = \varnothing$ trong trường hợp ngược lại. Khi đó $\neg \forall a \, (D(a) \vee \neg D(a))$ là hằng đúng trong $\mathsf{RT}(\mathbb{A})$. Vậy $\mathsf{RT}(\mathbb{A})$ không phải là một topos Boole. Tuy vậy $D(a) \vee \neg D(a)$ là hằng đúng với mỗi điểm riêng lẻ $a$ của $U$.
:::

::: proof
Không có phần tử $d$ nào sao cho $d \, a \in \{ \mathsf{tt}, \mathsf{ff} \}$ với mọi $a$ và $d \, a = \mathsf{tt}$ khi và chỉ khi $a \, a = \mathsf{ff}$. Tại $a = d$, điều này sẽ cho $d \, d = \mathsf{tt}$ khi và chỉ khi $d \, d = \mathsf{ff}$, trái với $\mathsf{tt} \ne \mathsf{ff}$.

Theo @lem:eftp-logic, một phần tử hiện thực hóa của $\forall a \, (D(a) \vee \neg D(a))$ cho một phần tử $c$ sao cho $c \, b \, a$ hiện thực hóa $D(a) \vee \neg D(a)$ trong $U$, với mọi $b$ và $a$, vì $E_U(a) = \{ a \}$. Phần thứ nhất của nó là $\mathsf{tt}$ khi $D(a) \ne \varnothing$ và là $\mathsf{ff}$ khi $D(a) = \varnothing$. Vậy $d = \lambda^* a . \, \mathsf{p}_0 (c \, \mathsf{k} \, a)$ sẽ là một phần tử quyết định như vậy. Như vậy câu đó không có phần tử hiện thực hóa nào, và phủ định của nó nhận mọi phần tử làm phần tử hiện thực hóa. Với một điểm $a$, một trong hai vị từ $D(a)$ và $\neg D(a)$ khác rỗng, và một phần tử hiện thực hóa của vị từ đó cùng với nhãn của nó hiện thực hóa phép tuyển.
:::

@fig:eftp-no-decider cho thấy lập luận trên một bảng giá trị. Hàm `Refutes` nêu lý do khiến một phần tử cho trước không phải là một phần tử quyết định.

::: figure fig:eftp-no-decider {fig=f10-eftp-no-decider width=0.8}
Một bảng mẫu các giá trị $a \, b$, và hàng mà một phần tử quyết định $d$ phải có. Tại mỗi cột $b$, giá trị của hàng phải là $\mathsf{tt}$ khi và chỉ khi ô đường chéo $b \, b$ là $\mathsf{ff}$. Tại ô $(d, d)$ không có giá trị nào phù hợp, kể cả trường hợp không có giá trị.
:::

```go file=examples/F10/realizers/programs.go region=diagonal
// SelfApply returns d d. If d decided the predicate "a a = ff", then d d
// would be tt exactly when d d is ff; Refutes shows that this fails at d.
func SelfApply(d *Term) (*Term, bool) { return App(d, d) }

// Refutes reports why d is not a decider: d d has no value, or d d is
// neither tt nor ff, or d d is tt (then d d = ff is false), or d d is ff
// (then d d = ff is true but d d is not tt).
func Refutes(d *Term) string {
    v, ok := SelfApply(d)
    tt, _ := Normal(True)
    ff, _ := Normal(False)
    switch {
    case !ok:
        return "d d has no value"
    case Equal(v, tt):
        return "d d = tt, but d d = ff is false"
    case Equal(v, ff):
        return "d d = ff, but d d is not tt"
    }
    return "d d is neither tt nor ff"
}
```

Câu $\forall a \, \neg\neg (D(a) \vee \neg D(a))$ là hằng đúng, như trong mọi topos. Vậy điều không thỏa mãn là tính đều, như @sec:eftp-opening đã nói: mỗi trường hợp riêng đều đúng, nhưng không chương trình nào quyết định được tất cả các trường hợp.

::: check chk:eftp-arithmetic
Hãy tìm các phần tử hiện thực hóa của $\forall n \, \exists m \, (m = n + 1)$ và của $\forall n \, (n = 0 \vee \exists m \, (n = m + 1))$.
:::
