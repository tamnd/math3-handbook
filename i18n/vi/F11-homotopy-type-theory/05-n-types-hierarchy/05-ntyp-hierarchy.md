---
title: "Thứ bậc các n-kiểu"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/05-ntyp-hierarchy.md
source_hash: "b155d312"
translator: agent
reviewed_by: ""
---

Các kiểu co rút được, các mệnh đề và các tập hợp là ba nấc đầu tiên của cùng một chiếc thang. Một kiểu ở nấc $n + 1$ khi mọi kiểu đường của nó ở nấc $n$. Mục này định nghĩa chiếc thang, so sánh cách đánh số của nó với cách đánh số của F7, và chứng minh rằng mỗi nấc đóng dưới việc lấy cái co rút, dưới kiểu $\Sigma$ và kiểu $\Pi$.

## Kiểu chỉ số

Các bậc bắt đầu từ $-2$. Ta dùng kiểu $\mathbb{N}_{-2}$ với hai hàm tạo, một hằng $-2 : \mathbb{N}_{-2}$ và một hàm liền sau $\mathrm{succ} : \mathbb{N}_{-2} \to \mathbb{N}_{-2}$. Kiểu này có các quy tắc giống như $\mathbb{N}$, với $-2$ ở chỗ của $0$. Ta viết $n + 1$ cho $\mathrm{succ}(n)$, và $-1 := -2 + 1$, $0 := -1 + 1$, $1 := 0 + 1$, rồi tương tự cho mỗi bậc tiếp theo. Quan hệ $n \ge -1$ có nghĩa là $n$ có dạng $m + 1$. Ánh xạ $\mathbb{N}_{-2} \to \mathbb{N}$ với $-2 \mapsto 0$ và $n + 1 \mapsto (\text{ảnh của } n) + 1$ là một tương đương, và nó cộng $2$ vào mỗi bậc.

::: definition def:ntyp-n-type (n-kiểu) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Với $A : \mathcal{U}_i$, ta định nghĩa $\mathrm{isTrunc}_n(A) : \mathcal{U}_i$ bằng đệ quy theo $n : \mathbb{N}_{-2}$:
$$ \mathrm{isTrunc}_{-2}(A) := \mathrm{isContr}(A), \qquad \mathrm{isTrunc}_{n+1}(A) := \prod_{x, y : A} \mathrm{isTrunc}_n(x = y). $$
Một kiểu $A$ cùng với một phần tử của $\mathrm{isTrunc}_n(A)$ là một **n-kiểu**. Phép đệ quy định nghĩa một hàm duy nhất $\mathbb{N}_{-2} \to (\mathcal{U}_i \to \mathcal{U}_i)$, và dòng thứ hai của nó dùng giá trị tại $n$ cho mọi kiểu đường của $A$ cùng một lúc.
:::

Ta kiểm tra trực tiếp ba trường hợp thấp nhất.

- Với $n = -2$, định nghĩa nói rằng $A$ co rút được.
- Với $n = -1$, định nghĩa cho kiểu $\prod_{x, y : A} \mathrm{isContr}(x = y)$. Theo @prop:ntyp-prop-characterization, từ kiểu này ta được $\mathrm{isProp}(A)$ và ngược lại. Vậy các $(-1)$-kiểu là các mệnh đề.
- Với $n = 0$, định nghĩa cho kiểu $\prod_{x, y : A} \mathrm{isTrunc}_{-1}(x = y)$, và trường hợp $n = -1$ biến mỗi nhân tử thành $\mathrm{isProp}(x = y)$ và ngược lại. Vậy các $0$-kiểu là các tập hợp.

Các kiểu $\mathrm{isTrunc}_{-1}(A)$ và $\mathrm{isProp}(A)$ không phải là cùng một kiểu, nhưng chúng là hai mệnh đề kéo theo lẫn nhau (phần 5 của @thm:ntyp-closure, và @lem:ntyp-isprop-prop), nên chúng tương đương theo @lem:ntyp-logical-equivalence. Điều này cũng đúng cho $\mathrm{isTrunc}_0(A)$ và $\mathrm{isSet}(A)$.

F7 cũng đếm chiếc thang này nhưng bắt đầu từ $0$, và gọi các nấc là các mức h (@def:idty-contractible). Một $n$-kiểu ở đây là một kiểu có mức h bằng $n + 2$ ở đó.

| Chương này | $n = -2$ | $n = -1$ | $n = 0$ | $n = 1$ | $n$ |
| --- | --- | --- | --- | --- | --- |
| F7, mức h | $0$ | $1$ | $2$ | $3$ | $n + 2$ |
| Tên gọi | co rút được | mệnh đề | tập hợp | 1-kiểu | $n$-kiểu |

Từ đây trở đi, ta dùng các số của chương này.

## Tính tích lũy

::: proposition prop:ntyp-cumulative (n-kiểu là (n+1)-kiểu) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Với mỗi $n \ge -2$, mỗi $n$-kiểu là một $(n + 1)$-kiểu. Vậy các kiểu đường của một $n$-kiểu cũng là các $n$-kiểu.
:::

::: proof
Ta chứng minh $\prod_{A : \mathcal{U}} \mathrm{isTrunc}_n(A) \to \mathrm{isTrunc}_{n+1}(A)$ nhờ quy nạp theo $n$, cho mọi $A$ cùng một lúc.

Với $n = -2$, cho $A$ co rút được. Các kiểu đường của nó co rút được (@sec:eqvt-contractible), nên $A$ là một $(-1)$-kiểu.

Với bước quy nạp, cho $A$ là một $(n + 1)$-kiểu. Khi đó mỗi $x = y$ là một $n$-kiểu, nên theo giả thiết quy nạp, áp dụng cho kiểu $x = y$, nó là một $(n + 1)$-kiểu. Vậy $A$ là một $(n + 2)$-kiểu.

Với câu cuối, một $n$-kiểu $A$ là một $(n + 1)$-kiểu, nên các kiểu đường của nó là các $n$-kiểu theo định nghĩa.
:::

## Tính đóng dưới các phép tạo kiểu

::: theorem thm:ntyp-closure (Tính đóng của các bậc) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Cho $n \ge -2$.

1. Nếu $A$ là một cái co rút của một $n$-kiểu $B$ thì $A$ là một $n$-kiểu.
2. Nếu $A \simeq B$ và $B$ là một $n$-kiểu thì $A$ là một $n$-kiểu.
3. Cho $A$ là một $n$-kiểu và $B : A \to \mathcal{U}$ là một họ các $n$-kiểu. Khi đó $\sum_{x : A} B(x)$ là một $n$-kiểu.
4. Cho $A : \mathcal{U}_i$ và $B : A \to \mathcal{U}_j$ mà mỗi $B(x)$ là một $n$-kiểu. Khi đó $\prod_{x : A} B(x)$ là một $n$-kiểu. Chứng minh dùng tiên đề cho $\mathcal{U}_{\max(i, j)}$.
5. Với $A : \mathcal{U}_i$, kiểu $\mathrm{isTrunc}_n(A)$ là một mệnh đề. Chứng minh dùng tiên đề cho $\mathcal{U}_i$.
:::

Phần 3 cần mọi thớ là các $n$-kiểu, và cả kiểu đáy nữa. Phần 4 chỉ cần các giá trị: $A$ có thể là bất kỳ kiểu nào. @exr:ntyp-product-factor chỉ ra rằng, với các tích, chiều ngược lại của phần 3 cần có một phần tử.

::: proof
Mỗi phần được chứng minh nhờ quy nạp theo $n$, cho mọi kiểu cùng một lúc.

*Phần 1.* Cho $s : A \to B$, $r : B \to A$ và $H : \prod_{x : A} r(s(x)) = x$. Với $n = -2$, đây là @prop:eqvt-retract-contractible. Với bước quy nạp, cho $B$ là một $(n + 1)$-kiểu và $x, y : A$. Ta chỉ ra rằng $x = y$ là một cái co rút của $s(x) = s(y)$. Lát cắt là $\mathrm{ap}_s$. Phép rút là
$$ t(q) := \bigl(H(x)^{-1} \bullet \mathrm{ap}_r(q)\bigr) \bullet H(y), $$
một đường $x = r(s(x)) = r(s(y)) = y$. Để có đồng luân $t(\mathrm{ap}_s(p)) = p$, ta dùng quy nạp đường có gốc theo $p$. Với $p \equiv \mathrm{refl}_x$, vế trái là $(H(x)^{-1} \bullet \mathrm{refl}) \bullet H(x) \equiv H(x)^{-1} \bullet H(x)$, vì $\mathrm{ap}$ tính được trên $\mathrm{refl}$ và $q \bullet \mathrm{refl} \equiv q$. Luật $H(x)^{-1} \bullet H(x) = \mathrm{refl}_x$ của @thm:idty-groupoid kết thúc trường hợp này. Kiểu $s(x) = s(y)$ là một $n$-kiểu, nên $x = y$ là một $n$-kiểu theo giả thiết quy nạp.

*Phần 2.* Một tương đương $(f, ((g, \eta), (h, \varepsilon)))$ từ $A$ tới $B$ có nghịch đảo trái $g$ với $\eta : g \circ f \sim \mathrm{id}_A$. Vậy $A$ là một cái co rút của $B$ nhờ $(f, g, \eta)$, và phần 1 áp dụng được.

*Phần 3.* Với $n = -2$, đây là @prop:eqvt-sigma-contractible. Với bước quy nạp, cho $A$ và mỗi $B(x)$ là các $(n + 1)$-kiểu, và cho $(x, u), (y, v)$ là hai phần tử của kiểu $\Sigma$. Theo @thm:pths-sigma-paths,
$$ \bigl((x, u) = (y, v)\bigr) \simeq \sum_{p : x = y} \bigl(\mathrm{transport}^B(p, u) = v\bigr). $$
Kiểu đáy $x = y$ là một $n$-kiểu. Mỗi thớ là một kiểu đường của $(n + 1)$-kiểu $B(y)$, nên nó là một $n$-kiểu. Theo giả thiết quy nạp, vế phải là một $n$-kiểu, và theo phần 2, vế trái cũng vậy.

*Phần 4.* Với $n = -2$, đây là @thm:uafe-weak-funext. Với bước quy nạp, cho mỗi $B(x)$ là một $(n + 1)$-kiểu và $f, g : \prod_{x : A} B(x)$. Theo @thm:uafe-funext, với tiên đề cho $\mathcal{U}_{\max(i, j)}$, ta có $(f = g) \simeq \prod_{x : A} (f(x) = g(x))$. Mỗi $f(x) = g(x)$ là một $n$-kiểu. Theo giả thiết quy nạp, tích này là một $n$-kiểu, và theo phần 2, $f = g$ cũng vậy.

*Phần 5.* Với $n = -2$, một phần tử của $\mathrm{isContr}(A)$ làm cho $\mathrm{isContr}(A)$ co rút được, theo @prop:uafe-contractible-property. Theo @prop:ntyp-prop-characterization, $\mathrm{isContr}(A)$ là một mệnh đề. Với bước quy nạp, $\mathrm{isTrunc}_{n+1}(A)$ là tích trên $x, y$ của các kiểu $\mathrm{isTrunc}_n(x = y)$, và các kiểu này là các mệnh đề theo giả thiết quy nạp. Theo phần 4 với $n = -1$, tích này là một $(-1)$-kiểu, tức là một mệnh đề. Cả hai bước đều dùng tính ngoại diên của hàm cho các kiểu của $\mathcal{U}_i$.
:::

Vậy “$A$ là một $n$-kiểu” không mang dữ liệu nào ngoài $A$, cũng như “$f$ là một tương đương” không mang dữ liệu nào ngoài $f$ (@thm:uafe-equivalence-property). Nói riêng, các kiểu $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, $\mathbb{N}$ và mọi tập hợp của @sec:ntyp-hedberg là các $n$-kiểu với mỗi $n \ge 0$, theo @prop:ntyp-cumulative, còn $\mathbf{0}$ và $\mathbf{1}$ là các $n$-kiểu với mỗi $n \ge -1$.

## Bậc của các grupoit hữu hạn

@sec:pths-groupoid-models đã vẽ các grupoit hữu hạn như hình ảnh của các kiểu: một vật là một điểm, một mũi tên từ $x$ tới $y$ là một đường, và phép hợp thành là phép nối. Trong một hình ảnh như thế, giữa các mũi tên không có đường nào ngoài các đẳng thức. Vậy kiểu đường từ $x$ tới $y$ là tập hữu hạn $G(x, y)$ các mũi tên, chỉ với các đường tầm thường. Một tập hữu hạn có một phần tử thì co rút được, một tập hữu hạn có nhiều nhất một phần tử là một mệnh đề, và mỗi tập hữu hạn là một tập hợp. Khi đó định nghĩa của $\mathrm{isTrunc}$ cho bậc của một grupoit hữu hạn $G$ từ các kiểu đường của nó.

- $G$ là một $1$-kiểu, vì mỗi $G(x, y)$ là một tập hợp.
- $G$ là một $0$-kiểu khi mỗi $G(x, y)$ có nhiều nhất một phần tử. Vì $G(x, y)$ hoặc rỗng, hoặc có song ánh với nhóm vòng tại $x$, điều này đúng khi mọi nhóm vòng đều tầm thường.
- $G$ là một $(-1)$-kiểu khi mỗi $G(x, y)$ có đúng một phần tử: mọi nhóm vòng đều tầm thường, và mọi vật nằm trong cùng một thành phần. Grupoit rỗng thỏa mãn điều này.
- $G$ là một $(-2)$-kiểu khi ngoài ra nó có một vật.

Bậc của $G$ là số $n$ nhỏ nhất áp dụng được. @fig:ntyp-groupoids vẽ mỗi bậc một grupoit.

::: figure fig:ntyp-groupoids {fig=f11-ntyp-groupoids width=0.85}
Bốn grupoit hữu hạn và các bậc của chúng. Một vật chỉ với mũi tên đồng nhất có bậc $-2$. Grupoit rỗng có bậc $-1$. Ba vật trong hai thành phần, với một mũi tên $h$ và nghịch đảo của nó giữa hai vật của thành phần thứ nhất và với các vòng tầm thường, có bậc $0$. Một vật với nhóm vòng $\mathbb{Z}/2$ có bậc $1$.
:::

::: example ex:ntyp-groupoid-product (Bậc của tích hai grupoit)
Cho $G$ và $H$ là hai grupoit hữu hạn. Tích $G \times H$ có các vật là các cặp vật và có các mũi tên là các cặp mũi tên. Các thành phần của nó là các cặp thành phần, và nhóm vòng của nó tại $(x, y)$ là tích của nhóm vòng tại $x$ và nhóm vòng tại $y$. Nếu cả $G$ và $H$ đều có một vật thì bậc của $G \times H$ là bậc lớn hơn trong hai bậc. Thật vậy, tích của hai nhóm là tầm thường khi và chỉ khi cả hai nhóm đều tầm thường, và tích của hai tập thành phần khác rỗng có một phần tử khi và chỉ khi cả hai tập đều có một phần tử. Nếu một trong hai grupoit rỗng thì $G \times H$ cũng rỗng, và bậc của nó là $-1$, dù bậc của nhân tử kia là bao nhiêu. Chẳng hạn, tích của grupoit bậc $1$ trong @fig:ntyp-groupoids với grupoit rỗng có bậc $-1$. Phần 3 của @thm:ntyp-closure chỉ nói rằng bậc của một tích không vượt quá bậc lớn hơn trong hai bậc. Ví dụ này cho thấy nó có thể nhỏ hơn.
:::

Chương trình trong `examples/F11/levels` tính các bậc này và kiểm tra quy tắc cho tích trên các grupoit ngẫu nhiên (@exr:ntyp-groupoid-levels). Một mô hình hữu hạn chỉ minh họa các ví dụ và không chứng minh định lý nào.

```go file=examples/F11/levels/levels.go region=level
// Level returns the level of the groupoid: -2 if it has one component and
// all loop groups are trivial, -1 if it has no object, 0 if all loop groups
// are trivial and there are at least two components, and 1 otherwise.
func (g Groupoid) Level() int {
    if len(g) == 0 {
        return -1
    }
    for _, c := range g {
        if len(c.Group) > 1 {
            return 1
        }
    }
    if len(g) == 1 {
        return -2
    }
    return 0
}
```

::: check chk:ntyp-hierarchy

1. Một $1$-kiểu có mức h nào của F7, và một kiểu có mức h bằng $1$ ứng với $n$ nào?
2. Trong chứng minh phần 1 của @thm:ntyp-closure, vì sao $t(\mathrm{refl}_{s(x)})$ và $\mathrm{refl}_x$ chỉ bằng nhau nhờ một đường, chứ không bằng nhau theo phán đoán?
3. Vì sao phần 4 của @thm:ntyp-closure không cần giả thiết nào về kiểu $A$?
:::
