---
title: "Cách chứng minh rằng một kiểu là một tập hợp"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/04-ntyp-hedberg.md
source_hash: "b72b0378"
translator: agent
reviewed_by: ""
---

@ex:ntyp-nat-codes đã chứng minh rằng $\mathbb{N}$ là một tập hợp bằng cách tính mọi kiểu đường của nó. Với phần lớn các kiểu, một phép tính như thế rất dài. Mục này đưa ra một cách ngắn hơn: tìm một quan hệ kéo theo đẳng thức và có giá trị là các mệnh đề. Từ một thủ tục quyết định đẳng thức, ta thu được một quan hệ như thế, và đó là định lý Hedberg.

## Một quan hệ kéo theo đẳng thức

::: theorem thm:ntyp-relation-set (Một quan hệ phản xạ kéo theo đẳng thức) {lean="none: every type of Lean is a set, so the first conclusion holds there for every type, and math3-lean has no tie yet"}
Cho $A$ là một kiểu và $R : A \to A \to \mathcal{U}$ là một quan hệ. Giả sử có các dữ liệu

1. $\rho : \prod_{x : A} R(x, x)$,
2. $f : \prod_{x, y : A} R(x, y) \to (x = y)$,

và có tính chất rằng mỗi $R(x, y)$ là một mệnh đề. Khi đó $A$ là một tập hợp, và mỗi $f(x, y)$ là một tương đương. Nói riêng, $R(x, y) \simeq (x = y)$ với mọi $x, y : A$.
:::

Định lý có hai loại giả thiết. Các ánh xạ $\rho$ và $f$ là dữ liệu: chứng minh dùng chúng như các hạng thức, và hai cách chọn khác nhau có thể dựng nên các hạng thức khác nhau. Giả thiết $\prod_{x, y} \mathrm{isProp}(R(x, y))$ là một tính chất: theo @lem:ntyp-isprop-prop và tính ngoại diên của hàm, bản thân nó là một mệnh đề, nên nó có nhiều nhất một chứng minh. Kết luận “$A$ là một tập hợp” cũng là một tính chất, nên nó không phụ thuộc vào cách chọn $\rho$ và $f$.

Kế hoạch: cố định $x$. Các cặp $(y, r)$ với $r : R(x, y)$ tạo thành một kiểu co rút được, vì $f$ đưa mỗi cặp như thế về tâm $(x, \rho(x))$. Khi đó định lý cơ bản biến $R(x, -)$ thành họ $x = -$.

::: proof
Cố định $x : A$ và đặt $T := \sum_{y : A} R(x, y)$. Ta chỉ ra rằng $T$ co rút được với tâm $(x, \rho(x))$. Cho $(y, r) : T$. Theo @thm:pths-sigma-paths, một đường $(x, \rho(x)) = (y, r)$ được dựng từ một đường $p : x = y$ và một đường $\mathrm{transport}^{R(x, -)}(p, \rho(x)) = r$ trong $R(x, y)$. Lấy $p := f(x, y, r)$. Đường thứ hai có được vì $R(x, y)$ là một mệnh đề. Gọi $c_{y, r}$ là đường thứ hai này. Khi đó $(y, r) \mapsto \mathrm{pair}^{=}(f(x, y, r), c_{y, r})$ là một phép co rút của $T$.

Định nghĩa $h_y : (x = y) \to R(x, y)$ bằng quy nạp đường có gốc, với $h_x(\mathrm{refl}_x) := \rho(x)$. Họ này đưa $\mathrm{refl}_x$ tới $\rho(x)$. Trong @thm:eqvt-fundamental-identity, phát biểu 2 kéo theo phát biểu 1. Áp dụng điều này với $B := R(x, -)$ và $b := \rho(x)$, ta thấy mỗi $h_y$ là một tương đương.

Vậy $x = y$ tương đương với mệnh đề $R(x, y)$, và là một mệnh đề theo nhận xét sau @lem:ntyp-logical-equivalence. Điều này đúng với mọi $x$ và $y$, nên $A$ là một tập hợp. Bây giờ $f(x, y) : R(x, y) \to (x = y)$ và $h_y : (x = y) \to R(x, y)$ là hai ánh xạ theo hai chiều giữa hai mệnh đề, nên $f(x, y)$ là một tương đương theo @lem:ntyp-logical-equivalence.
:::

Chứng minh không dùng tính ngoại diên của hàm. Nó cũng không bao giờ trực tiếp so sánh $f$ với $h$. Khi cả hai phía đã là mệnh đề, ánh xạ nào cũng là một tương đương.

## Đẳng thức quyết định được

Một kiểu $A$ có đẳng thức quyết định được nếu có một phần tử
$$ d : \prod_{x, y : A} (x = y) + \neg(x = y). $$
Đây là dữ liệu: với mỗi cặp, nó cho một đường hoặc một phép bác bỏ. Nhắc lại rằng $\neg B := B \to \mathbf{0}$ (@sec:mltt-logic).

::: theorem thm:ntyp-hedberg (Định lý Hedberg) {lean="none: every type of Lean is a set, so the conclusion holds there for every type, and math3-lean has no tie yet"}
Mỗi kiểu có đẳng thức quyết định được là một tập hợp.
:::

Kết quả này là **định lý Hedberg** [@hedberg1998]. Ta đưa ra hai chứng minh. Chứng minh thứ nhất áp dụng @thm:ntyp-relation-set và dùng tính ngoại diên của hàm. Chứng minh thứ hai không dùng tính ngoại diên của hàm, nên nó thực hiện được trong các quy tắc của Chương 1 mà không cần tiên đề nào.

::: proof
*Chứng minh thứ nhất, với tính ngoại diên của hàm.* Đặt $R(x, y) := \neg\neg(x = y)$. Khi đó $\rho(x) := \lambda n.\, n(\mathrm{refl}_x)$ cho tính phản xạ. Với $f$, cho $w : \neg\neg(x = y)$ và xét $d(x, y)$. Nếu nó là $\mathrm{inl}(p)$, đặt $f(x, y, w) := p$. Nếu nó là $\mathrm{inr}(n)$ thì $w(n) : \mathbf{0}$, và ta đặt $f(x, y, w) := \mathrm{ind}_{\mathbf{0}}(w(n))$. Mỗi $R(x, y)$ là một mệnh đề: nó là một kiểu gồm các ánh xạ tới $\mathbf{0}$, và $\neg B$ là một mệnh đề với mọi $B$ (@exr:ntyp-negation-prop). Đây là bước dùng @thm:uafe-funext, vì hai ánh xạ tới $\mathbf{0}$ chỉ bằng nhau nhờ các giá trị của chúng. Bây giờ @thm:ntyp-relation-set chỉ ra rằng $A$ là một tập hợp.

*Chứng minh thứ hai, không dùng tính ngoại diên của hàm.* Với $x, y : A$, ta định nghĩa $\kappa_{x, y} : (x = y) \to (x = y)$ theo các trường hợp của $d(x, y)$:
$$ \kappa_{x, y}(p) := \begin{cases} q & \text{trong trường hợp } \mathrm{inl}(q) \text{ của } d(x, y), \\ \mathrm{ind}_{\mathbf{0}}(n(p)) & \text{trong trường hợp } \mathrm{inr}(n) \text{ của } d(x, y). \end{cases} $$
Nói một cách hình thức, $\kappa_{x, y}(p)$ là hàm khử của tổng áp dụng cho $d(x, y)$. Thứ nhất, $\kappa_{x, y}$ là hàm hằng: $\kappa_{x, y}(p) = \kappa_{x, y}(p')$ với mọi $p, p' : x = y$. Ta chứng minh điều này nhờ quy nạp trên tổng, với mỗi phần tử đặt vào chỗ của $d(x, y)$. Trong trường hợp $\mathrm{inl}(q)$, cả hai vế đều là $q$, và $\mathrm{refl}_q$ là đường cần tìm. Trong trường hợp $\mathrm{inr}(n)$, ta có $n(p) : \mathbf{0}$, và $\mathrm{ind}_{\mathbf{0}}$ cho một phần tử của bất kỳ kiểu nào, nói riêng cho đường cần tìm.

Thứ hai, với mọi $y$ và $p : x = y$, có một đường
$$ p = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, y}(p). $$
Nhờ quy nạp đường có gốc theo $p$, chỉ cần xét $p \equiv \mathrm{refl}_x$. Khi đó mục tiêu là $\mathrm{refl}_x = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, x}(\mathrm{refl}_x)$, và luật $s^{-1} \bullet s = \mathrm{refl}$ của @thm:idty-groupoid cho đường này.

Bây giờ cho $p, p' : x = y$. Khi đó
$$ p = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, y}(p) = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, y}(p') = p', $$
trong đó bước thứ hai có được từ tính hằng của $\kappa_{x, y}$, ghép râu nhờ $\mathrm{ap}$ của $s \mapsto \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet s$. Vậy $x = y$ là một mệnh đề, và $A$ là một tập hợp.
:::

Chứng minh thứ hai chỉ dùng việc mỗi kiểu đường có một ánh xạ hằng tới chính nó. @fig:ntyp-hedberg cho thấy vì sao như thế là đủ. Mỗi đường có được bằng cách nối một đường cố định với giá trị của $\kappa$ tại đường đó, và giá trị ấy không phụ thuộc vào đường đã cho. Lập luận này cũng dùng được cho một điểm $a$ thay cho mọi $x$ (@exr:ntyp-local-hedberg). Với quan hệ $\neg\neg(x = y)$, chứng minh thứ nhất cho một phát biểu mạnh hơn: nếu mỗi $\neg\neg(x = y)$ cho $x = y$ thì $A$ là một tập hợp (@exr:ntyp-stable-set).

::: figure fig:ntyp-hedberg {fig=f11-ntyp-hedberg width=0.8}
Chứng minh thứ hai của @thm:ntyp-hedberg. Các đường $p$ và $p'$ từ $x$ tới $y$ đi tới cùng một đường $\kappa(p) = \kappa(p')$, vì $\kappa$ là hàm hằng. Mỗi đường có được bằng cách nối vòng cố định $\kappa(\mathrm{refl}_x)^{-1}$ với giá trị của $\kappa$ tại đường đó. Vậy mọi đường từ $x$ tới $y$ đều bằng nhau, và mọi vòng tại $x$ co về $\mathrm{refl}_x$.
:::

## Ví dụ

Đẳng thức quyết định được truyền qua các phép tạo kiểu.

::: lemma lem:ntyp-decidable-closure (Đẳng thức quyết định được và các phép tạo kiểu) {lean="none: Lean has these facts as instances of a decision type, and math3-lean has no tie yet"}
Các kiểu $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$ và $\mathbb{N}$ có đẳng thức quyết định được. Nếu $A$ và $B$ có đẳng thức quyết định được thì $A + B$ và $A \times B$ cũng vậy. Nếu $A$ có đẳng thức quyết định được và mỗi $B(x)$ có đẳng thức quyết định được thì $\sum_{x : A} B(x)$ cũng vậy.
:::

::: proof
Với $\mathbf{0}$, không có gì phải quyết định. Với $\mathbf{1}$, mỗi kiểu đường có một phần tử. Với $\mathbf{2}$, ta dùng quy nạp trên $\mathbf{2}$ cho cả hai phần tử. Khi hai hàm tạo giống nhau, lấy $\mathrm{inl}(\mathrm{refl})$. Khi hai hàm tạo khác nhau, lấy $\mathrm{inr}$ của ánh xạ tới $\mathbf{0}$ trong @prop:mltt-true-false, sau khi đảo ngược đường nếu cần. Với $A + B$, ta dùng @thm:pths-coproduct: hai phần tử có cùng hàm tạo được đưa về số hạng tương ứng, còn hai phần tử có hàm tạo khác nhau cho $\mathbf{0}$. Với $\mathbb{N}$, @ex:ntyp-nat-hedberg dưới đây cho cách quyết định.

Tích là một kiểu $\Sigma$ với các thớ không đổi, nên ta xét $\Sigma$. Cho $(x, u)$ và $(y, v)$. Ta quyết định $x = y$. Nếu $n : \neg(x = y)$ thì $\lambda e.\, n(\mathrm{ap}_{\mathrm{pr}_1}(e))$ bác bỏ $(x, u) = (y, v)$. Nếu $p : x = y$, ta quyết định $\mathrm{transport}^B(p, u) = v$ trong $B(y)$. Một đường $q$ cho $\mathrm{pair}^{=}(p, q)$ theo @thm:pths-sigma-paths. Một phép bác bỏ $m$ cho một phép bác bỏ của $(x, u) = (y, v)$, như sau. Cho $e : (x, u) = (y, v)$, và cho $\mathrm{split}(e) = (p', q')$ với $q' : \mathrm{transport}^B(p', u) = v$. Kiểu $A$ là một tập hợp theo @thm:ntyp-hedberg, nên có một đường $\theta : p' = p$. Phép vận chuyển $q'$ dọc theo $\theta$, trong họ $s \mapsto (\mathrm{transport}^B(s, u) = v)$, cho một đường $\mathrm{transport}^B(p, u) = v$, và $m$ áp dụng cho đường này là một phần tử của $\mathbf{0}$.
:::

::: example ex:ntyp-nat-hedberg (Các số tự nhiên tạo thành một tập hợp, theo Hedberg)
Ta quyết định $m = n$ nhờ quy nạp theo $m$ và $n$. Với $(0, 0)$, lấy $\mathrm{inl}(\mathrm{refl}_0)$. Với $(0, \mathrm{succ}(n))$ và $(\mathrm{succ}(m), 0)$, lấy $\mathrm{inr}$ của ánh xạ tới $\mathbf{0}$ mà @prop:pths-nat-codes cho. Với $(\mathrm{succ}(m), \mathrm{succ}(n))$, dùng quyết định cho $(m, n)$. Một đường $p : m = n$ cho $\mathrm{inl}(\mathrm{ap}_{\mathrm{succ}}(p))$. Một phép bác bỏ $k : \neg(m = n)$ cho $\mathrm{inr}(\lambda q.\, k(g(q)))$, trong đó $g : (\mathrm{succ}(m) = \mathrm{succ}(n)) \to (m = n)$ lấy từ @prop:pths-nat-codes. Theo @thm:ntyp-hedberg, với chứng minh thứ hai, $\mathbb{N}$ là một tập hợp. So với @ex:ntyp-nat-codes, ta không hề cần biết rằng $m = n$ tương đương với $\mathrm{code}(m, n)$: ánh xạ $g$ và các ánh xạ tới $\mathbf{0}$ là đủ.
:::

Nhiều kiểu trong các chương trình là các tập hợp theo bổ đề này.

1. Kiểu số nguyên $\mathbb{Z}$ của @def:mltt-integers, với các hàm tạo $\mathrm{zero}$, $\mathrm{pos}$ và $\mathrm{neg}$, tương đương với $\mathbf{1} + (\mathbb{N} + \mathbb{N})$. Các ánh xạ đưa $\mathrm{zero}$ tới $\mathrm{inl}(\star)$, $\mathrm{pos}(n)$ tới $\mathrm{inr}(\mathrm{inl}(n))$ và $\mathrm{neg}(n)$ tới $\mathrm{inr}(\mathrm{inr}(n))$, và ngược lại; cả hai hợp thành đều được tính thành ánh xạ đồng nhất trên các hàm tạo. Một kiểu tương đương với một kiểu có đẳng thức quyết định được thì cũng có đẳng thức quyết định được (theo @thm:eqvt-ap-equivalence), nên $\mathbb{Z}$ là một tập hợp.
2. Các kiểu hữu hạn $\mathrm{Fin}(n)$ của @def:mltt-finite-types là các tập hợp, nhờ quy nạp theo $n$, vì $\mathrm{Fin}(0) := \mathbf{0}$ và $\mathrm{Fin}(n + 1) := \mathrm{Fin}(n) + \mathbf{1}$.
3. Danh sách. Định nghĩa $\mathrm{Vec}(A, 0) := \mathbf{1}$ và $\mathrm{Vec}(A, n + 1) := A \times \mathrm{Vec}(A, n)$ bằng đệ quy với giá trị trong vũ trụ, và $\mathrm{List}(A) := \sum_{n : \mathbb{N}} \mathrm{Vec}(A, n)$. Nếu $A$ có đẳng thức quyết định được thì mỗi $\mathrm{Vec}(A, n)$ cũng vậy, nhờ quy nạp theo $n$, và $\mathrm{List}(A)$ cũng vậy, theo trường hợp của $\Sigma$. Vậy các danh sách trên $\mathbb{N}$, trên $\mathbb{Z}$ và trên $\mathrm{Fin}(n)$ tạo thành các tập hợp.

::: check chk:ntyp-hedberg

1. Trong @thm:ntyp-relation-set, lấy $R(x, y) := (x = y)$ với $\rho(x) := \mathrm{refl}_x$ và với ánh xạ đồng nhất làm $f$. Giả thiết nào có thể không đúng?
2. Chứng minh thứ hai của @thm:ntyp-hedberg dùng quyết định $d$ ở đâu, và dùng quy nạp đường có gốc ở đâu?
3. Vì sao trường hợp bác bỏ của bước $\Sigma$ trong @lem:ntyp-decidable-closure cần $A$ là một tập hợp?
:::
