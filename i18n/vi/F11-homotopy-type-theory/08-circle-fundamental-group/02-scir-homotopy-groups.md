---
title: "Các nhóm đồng luân của một kiểu"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/02-scir-homotopy-groups.md
source_hash: "d2f6ccc3"
translator: agent
reviewed_by: ""
---

Một không gian vòng $\Omega(A, a)$ có phép nối đường, có $\mathrm{refl}$ và có các nghịch đảo, và Chương 2 đã chứng minh các luật nhóm, chỉ sai khác các đường. Nhưng $a = a$ không nhất thiết là một tập hợp. Vì vậy các luật này đi kèm với các đường giữa các đường, và cấu trúc đó không phải là một nhóm theo nghĩa của @ex:ntyp-groups. Phép chặt cụt tập hợp của Chương 7 bỏ đi các đường bậc cao. Kết quả là một nhóm với mỗi $n \ge 1$, và với $n \ge 2$ thì nhóm này giao hoán.

## Các nhóm

::: definition def:scir-homotopy-group (Các nhóm đồng luân) {lean="none: Lean's Eq is a Prop with proof irrelevance, so the loop types of this section have no content there"}
Cho $(A, a)$ là một kiểu có điểm gốc và $n \ge 1$. **Nhóm đồng luân của một kiểu** $A$ tại $a$ ở bậc $n$ là tập hợp
$$ \pi_n(A, a) := \bigl\lVert \Omega^n(A, a) \bigr\rVert_0 . $$
Với một kiểu có điểm gốc $B = (X, x)$, ta viết $\pi_1(B) := \lVert x = x \rVert_0$, và $\pi_1(A, a)$ là nhóm cơ bản của $A$ tại $a$. Ta gọi $\pi_n(A, a)$ là tầm thường nếu nó co rút được.
:::

Theo cách định nghĩa trong @def:pths-loops, $\Omega^{n+1}(A, a) \equiv \Omega^n(\Omega(A, a))$. Vậy không gian vòng được lấy trước, và khi $n$ là một biến, bước ngoài cùng không phải là một kiểu các vòng. Với một số hạng số $n$, cả hai vế đều tính ra cùng một kiểu. Với một biến $n$, ta cần một đường.

::: lemma lem:scir-loop-shift (Vòng ngoài cùng) {lean="none: Lean's Eq is a Prop with proof irrelevance, so the loop types of this section have no content there"}
Với mỗi $n : \mathbb{N}$ và mỗi kiểu có điểm gốc $(A, a)$, có một đường $\lambda_n(A, a) : \Omega^{n+1}(A, a) = \Omega(\Omega^n(A, a))$ trong $\mathcal{U}_\bullet$. Với mỗi số hạng số $n$, đường này là $\mathrm{refl}$.
:::

::: proof
Ta dùng quy nạp theo $n$, với động cơ là phát biểu cho mọi kiểu có điểm gốc. Với $n = 0$, cả hai vế đều là $\Omega(A, a)$ theo định nghĩa, và $\lambda_0 := \mathrm{refl}$. Ở bước quy nạp, định nghĩa cho
$$ \Omega^{n+2}(A, a) \equiv \Omega^{n+1}(\Omega(A, a)) \quad \text{và} \quad \Omega(\Omega^{n+1}(A, a)) \equiv \Omega(\Omega^n(\Omega(A, a))). $$
Giả thiết quy nạp tại kiểu có điểm gốc $\Omega(A, a)$ cho $\lambda_n(\Omega(A, a)) : \Omega^{n+1}(\Omega(A, a)) = \Omega(\Omega^n(\Omega(A, a)))$, và đường này là $\lambda_{n+1}(A, a)$. Với một số hạng số, mỗi bước là $\mathrm{refl}$.
:::

::: proposition prop:scir-groups (Các nhóm đồng luân là các nhóm) {lean="none: Lean's Eq is a Prop with proof irrelevance, so the loop types of this section have no content there"}
Cho $(A, a)$ là một kiểu có điểm gốc.

1. Với một kiểu có điểm gốc $B = (X, x)$, tập hợp $\pi_1(B)$ là một nhóm với tích $\lvert p \rvert_0 \cdot \lvert q \rvert_0 = \lvert p \bullet q \rvert_0$, đơn vị $\lvert \mathrm{refl}_x \rvert_0$ và nghịch đảo $\lvert p \rvert_0^{-1} = \lvert p^{-1} \rvert_0$.
2. Với $n \ge 1$, đường $\lambda_{n-1}(A, a)$ chuyển cấu trúc nhóm này từ $\pi_1(\Omega^{n-1}(A, a))$ sang $\pi_n(A, a)$. Với một số hạng số $n$, hai nhóm là một.
3. Với $n \ge 2$, nhóm $\pi_n(A, a)$ giao hoán.
4. Một ánh xạ bảo toàn điểm gốc $(f, f_0) : (A, a) \to (B, b)$ cho một đồng cấu $\pi_1(f) : \pi_1(A, a) \to \pi_1(B, b)$ với $\pi_1(f)(\lvert q \rvert_0) = \lvert \Omega(f)(q) \rvert_0$. Ánh xạ đồng nhất cho ánh xạ đồng nhất. Với một ánh xạ bảo toàn điểm gốc thứ hai $(g, g_0) : (B, b) \to (C, c)$, lấy đường $\mathrm{ap}_g(f_0) \bullet g_0$ làm đường tại điểm gốc của $g \circ f$. Khi đó $\pi_1(g \circ f) = \pi_1(g) \circ \pi_1(f)$.
5. Đặt $\Omega^0(f) := f$ và $\Omega^{m+1}(f) := \Omega^m(\Omega(f))$. Với $n \ge 1$, gọi $\pi_n(f) : \pi_n(A, a) \to \pi_n(B, b)$ là ánh xạ tương ứng với $\pi_1(\Omega^{n-1}(f))$ qua các đẳng cấu của phần 2. Nó là một đồng cấu. Ánh xạ đồng nhất cho ánh xạ đồng nhất, và một hợp thành cho hợp thành tương ứng.

Chứng minh dùng tính ngoại diên của hàm.
:::

::: proof
Phần 1. Kiểu $\pi_1(B)$ là một tập hợp theo @def:trnc-n, và $\pi_1(B) \to \pi_1(B)$ cũng vậy theo phần 4 của @thm:ntyp-closure. Đệ quy trên phép chặt cụt, đi vào tập hợp này (@def:trnc-n), định nghĩa tích của các phần tử $\lvert p \rvert_0$ và $\lvert q \rvert_0$ là $\lvert p \bullet q \rvert_0$. Tương tự, $\lvert p \rvert_0 \mapsto \lvert p^{-1} \rvert_0$ định nghĩa nghịch đảo.

Mỗi luật là một đường trong tập hợp $\pi_1(B)$, nên nó là một mệnh đề. Một mệnh đề là một tập hợp theo @prop:ntyp-cumulative. Vậy quy nạp trên phép chặt cụt (@prop:trnc-universal) đưa mỗi luật về các phần tử $\lvert p \rvert_0$, $\lvert q \rvert_0$ và $\lvert r \rvert_0$. Ở đó luật suy ra từ @thm:idty-groupoid. Với luật kết hợp, áp dụng $\lvert \cdot \rvert_0$ cho đường $(p \bullet q) \bullet r = p \bullet (q \bullet r)$. Các luật đơn vị và các luật nghịch đảo có được theo cùng cách, từ các phần 1 và 2 của @thm:idty-groupoid.

Phần 2. Thành phần thứ nhất của $\lambda_{n-1}(A, a)$ là một đường giữa các kiểu $\Omega^n(A, a) = \Omega(\Omega^{n-1}(A, a))$. Áp dụng hàm $X \mapsto \lVert X \rVert_0$ cho đường đó. Kết quả là một đường từ $\pi_n(A, a)$ tới $\pi_1(\Omega^{n-1}(A, a))$ giữa các tập hợp. Phép vận chuyển trong họ $\mathrm{Grp}$ của @ex:ntyp-groups dọc theo nghịch đảo của đường này đưa cấu trúc nhóm của phần 1 tới $\pi_n(A, a)$. Theo quy nạp đường trên đường này, phép vận chuyển dọc theo nó khi đó là một đẳng cấu nhóm. Với một số hạng số $n$, đường này là $\mathrm{refl}$ theo @lem:scir-loop-shift.

Phần 3. Viết $n = m + 2$ và $C := \Omega^m(A, a)$. Theo phần 2, $\pi_n(A, a)$ đẳng cấu với $\pi_1(\Omega^{m+1}(A, a))$. Đường $\lambda_m(A, a) : \Omega^{m+1}(A, a) = \Omega(C)$ cho một đẳng cấu thứ hai, từ $\pi_1(\Omega^{m+1}(A, a))$ tới $\pi_1(\Omega(C))$, nhờ quy nạp đường theo $\lambda_m(A, a)$, với ánh xạ đồng nhất tại $\mathrm{refl}$. Một nhóm đẳng cấu với một nhóm giao hoán thì giao hoán. Vậy chỉ cần chỉ ra rằng $\pi_1(\Omega(C))$ giao hoán.

Các phần tử của nó đến từ $\Omega(\Omega(C)) \equiv \Omega^2(C)$. Khẳng định $g \cdot h = h \cdot g$ là một mệnh đề, nên quy nạp trên phép chặt cụt đưa nó về $g = \lvert \alpha \rvert_0$ và $h = \lvert \beta \rvert_0$. Khi đó $\lvert \alpha \rvert_0 \cdot \lvert \beta \rvert_0 = \lvert \alpha \bullet \beta \rvert_0 = \lvert \beta \bullet \alpha \rvert_0 = \lvert \beta \rvert_0 \cdot \lvert \alpha \rvert_0$ theo @thm:pths-eckmann-hilton.

Phần 4. Ánh xạ $\Omega(f)$ của @def:pths-loops đi từ $a = a$ tới $b = b$. Theo @lem:trnc-functor, nó cho một ánh xạ giữa các phép chặt cụt tập hợp với $\pi_1(f)(\lvert q \rvert_0) \equiv \lvert \Omega(f)(q) \rvert_0$. Để kiểm tra rằng ánh xạ này tôn trọng các tích, chỉ cần xét các phần tử $\lvert p \rvert_0$ và $\lvert q \rvert_0$, như trong phần 1. Phần 1 của @prop:pths-ap-laws và @thm:idty-groupoid cho
$$ \begin{aligned} \Omega(f)(p \bullet q) &= f_0^{-1} \bullet \mathrm{ap}_f(p) \bullet \mathrm{ap}_f(q) \bullet f_0 \\ &= \bigl(f_0^{-1} \bullet \mathrm{ap}_f(p) \bullet f_0\bigr) \bullet \bigl(f_0^{-1} \bullet \mathrm{ap}_f(q) \bullet f_0\bigr) . \end{aligned} $$
Dòng thứ hai là $\Omega(f)(p) \bullet \Omega(f)(q)$, vì $f_0 \bullet f_0^{-1} = \mathrm{refl}$. Với ánh xạ đồng nhất và $f_0 \equiv \mathrm{refl}$, phần 4 của @prop:pths-ap-laws cho $\Omega(\mathrm{id})(q) \equiv \mathrm{refl}^{-1} \bullet \mathrm{ap}_{\mathrm{id}}(q) \bullet \mathrm{refl} = q$.

Phần 4, các hợp thành. Ta chỉ ra $\Omega(g \circ f) = \Omega(g) \circ \Omega(f)$ dưới dạng các ánh xạ bảo toàn điểm gốc. Theo quy nạp đường có gốc theo $f_0$ với $b$ tự do, cho mọi $g$ và $g_0$, rồi theo $g_0$ với $c$ tự do, ta có thể lấy cả hai đường là $\mathrm{refl}$. Khi đó đường của $g \circ f$ cũng là $\mathrm{refl}$. Với $q : a = x$ và $x$ tự do, có một đường
$$ \mathrm{refl}^{-1} \bullet \mathrm{ap}_g(\mathrm{refl}^{-1} \bullet \mathrm{ap}_f(q)) = \mathrm{refl}^{-1} \bullet \mathrm{ap}_{g \circ f}(q), $$
nhờ quy nạp đường theo $q$, và đường này là $\mathrm{refl}$ khi $q \equiv \mathrm{refl}$. Đẳng thức $p \bullet \mathrm{refl} \equiv p$ là một phán đoán. Vậy với $x \equiv a$, đây là một đồng luân giữa hai ánh xạ trên các vòng. Tại điểm gốc, đồng luân này là $\mathrm{refl}$, và đường tại điểm gốc của cả hai ánh xạ đều là $\mathrm{refl}$. Khi đó tính ngoại diên của hàm cho một đường giữa các ánh xạ bảo toàn điểm gốc. Với một vòng $q$, ta được $\pi_1(g \circ f)(\lvert q \rvert_0) = \lvert \Omega(g)(\Omega(f)(q)) \rvert_0 = \pi_1(g)(\pi_1(f)(\lvert q \rvert_0))$, và quy nạp trên phép chặt cụt cho khẳng định.

Phần 5. Tương tự, $\Omega(\mathrm{id}) = \mathrm{id}$ dưới dạng các ánh xạ bảo toàn điểm gốc. Theo quy nạp theo $m$, cho mọi kiểu có điểm gốc và mọi ánh xạ bảo toàn điểm gốc, $\Omega^m$ đưa ánh xạ đồng nhất tới ánh xạ đồng nhất và đưa một hợp thành tới hợp thành tương ứng. Ở bước quy nạp,
$$ \Omega^{m+1}(g \circ f) \equiv \Omega^m(\Omega(g \circ f)) = \Omega^m(\Omega(g) \circ \Omega(f)) = \Omega^{m+1}(g) \circ \Omega^{m+1}(f) . $$
Theo phần 4, ánh xạ $\pi_1(\Omega^{n-1}(f))$ là một đồng cấu, và phép dựng này tôn trọng ánh xạ đồng nhất và các hợp thành. Ánh xạ $\pi_n(f)$ là ánh xạ này đặt giữa hai đẳng cấu nhóm cố định, nên nó có cùng các tính chất đó.
:::

Với $n = 1$, phần 5 cho lại ánh xạ của phần 4, vì $\lambda_0 \equiv \mathrm{refl}$.

::: pitfall pit:scir-truncate (Vì sao cần phép chặt cụt)
Kiểu các vòng $a = a$ có phép nối đường và các nghịch đảo, nhưng nó không phải là một nhóm theo nghĩa của @ex:ntyp-groups, trừ khi nó là một tập hợp. Lấy vũ trụ $\mathcal{U}_0$ với điểm $S^1$. Theo tính đơn trị, kiểu các vòng $S^1 = S^1$ của nó tương đương với $S^1 \simeq S^1$, và @exr:scir-auto chỉ ra rằng kiểu này là $S^1 + S^1$. Nó không phải là một tập hợp, vì $\mathrm{loop} \neq \mathrm{refl}$ theo @prop:hits-loop-nontrivial. Vậy phép chặt cụt không phải là một chi tiết nhỏ. Nó quên đường nào chứng minh một luật, và chỉ giữ lại việc luật đó đúng.
:::

## Khi các nhóm tầm thường

Hai sự kiện làm cho nhiều nhóm đồng luân tầm thường. Một kiểu không có đường nào ở trên một bậc thì không có nhóm đồng luân nào ở trên bậc đó. Một kiểu liên thông tới một bậc thì không có nhóm đồng luân nào cho tới bậc đó.

::: proposition prop:scir-vanishing (Các kiểu chặt cụt và các kiểu liên thông) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so these levels have no counterpart there"}
Cho $(A, a)$ là một kiểu có điểm gốc và $k \ge 1$.

1. Nếu $A$ là một $n$-kiểu và $k > n$ thì $\pi_k(A, a)$ tầm thường.
2. Nếu $A$ là $n$-liên thông và $k \le n$ thì $\pi_k(A, a)$ tầm thường.

Phần 2 dùng các tiên đề đơn trị cho vũ trụ của $A$ và cho vũ trụ tiếp theo.
:::

::: proof
Trước hết ta chỉ ra rằng $\Omega^m(C, c)$ co rút được với mỗi $m : \mathbb{N}$ nếu $C$ co rút được. Ta dùng quy nạp theo $m$ cho mọi kiểu có điểm gốc co rút được. Với $m = 0$, không có gì phải chứng minh. Một kiểu co rút được là một $(-2)$-kiểu, nên nó là một $(-1)$-kiểu theo @prop:ntyp-cumulative. Theo @def:ntyp-n-type, các kiểu đường của nó là các $(-2)$-kiểu, nên $\Omega(C, c)$ co rút được. Khi đó $\Omega^{m+1}(C, c) \equiv \Omega^m(\Omega(C, c))$ co rút được theo giả thiết quy nạp.

Phần 1. Ta chỉ ra bằng quy nạp theo $k$, cho mọi kiểu có điểm gốc, rằng $\Omega^k(A, a)$ co rút được nếu $A$ là một $(k-1)$-kiểu. Với $k = 0$, $A$ là một mệnh đề có phần tử $a$, nên nó co rút được theo @prop:ntyp-prop-characterization. Ở bước quy nạp, cho $A$ là một $k$-kiểu. Theo @def:ntyp-n-type, kiểu các vòng $a = a$ của nó là một $(k-1)$-kiểu. Vậy $\Omega^{k+1}(A, a) \equiv \Omega^k(\Omega(A, a))$ co rút được theo giả thiết quy nạp.

Bây giờ cho $A$ là một $n$-kiểu và $k > n$. Khi đó $A$ là một $(k-1)$-kiểu theo @prop:ntyp-cumulative, nên $\Omega^k(A, a)$ co rút được. Một kiểu co rút được là một tập hợp, nên $\lvert \cdot \rvert_0$ là một tương đương $\Omega^k(A, a) \simeq \pi_k(A, a)$ theo @cor:trnc-of-ntype. Phần 2 của @thm:ntyp-closure cho thấy $\pi_k(A, a)$ co rút được.

Phần 2. Theo @cor:trnc-homotopy-groups, $\pi_k(A, a) \simeq \pi_k(\lVert A \rVert_n, \lvert a \rvert_n)$. Kiểu $\lVert A \rVert_n$ co rút được, nên $\Omega^k(\lVert A \rVert_n, \lvert a \rvert_n)$ co rút được theo bước đầu tiên. Khi đó phép chặt cụt tập hợp của nó co rút được, như ở cuối phần 1. Vậy $\pi_k(A, a)$ co rút được theo phần 2 của @thm:ntyp-closure.
:::

::: example ex:scir-small-groups (Các giá trị đầu tiên)
Kiểu $\mathbf{1}$ co rút được, nên mọi nhóm đồng luân của nó đều tầm thường theo phần 1 tại $n = -2$. Kiểu $\mathbb{Z}$ là một tập hợp, nên $\pi_k(\mathbb{Z}, z)$ tầm thường với mỗi $k \ge 1$ theo phần 1 tại $n = 0$. Đường tròn là $0$-liên thông theo @ex:trnc-circle-truncations, nên phần 2 không nói gì về $\pi_1(S^1, \mathrm{base})$: cận $k \le 0$ loại trừ $k = 1$. Ta tính nhóm này trong @sec:scir-encode.
:::

## Các lũy thừa của một vòng

Cho $p : a = a$ là một vòng. Các lũy thừa $p^z$ của nó với $z : \mathbb{Z}$ được định nghĩa bằng hàm khử của $\mathbb{Z}$, với đệ quy trên $\mathbb{N}$ bên trong $\mathrm{pos}$ và $\mathrm{neg}$:
$$ \begin{aligned} p^{\mathrm{zero}} &:= \mathrm{refl}_a, & p^{\mathrm{pos}(0)} &:= p, & p^{\mathrm{pos}(n+1)} &:= p^{\mathrm{pos}(n)} \bullet p, \\ & & p^{\mathrm{neg}(0)} &:= p^{-1}, & p^{\mathrm{neg}(n+1)} &:= p^{\mathrm{neg}(n)} \bullet p^{-1} . \end{aligned} $$ {#eq:scir-powers}
Ở đây $n + 1$ là $\mathrm{succ}(n)$ trong $\mathbb{N}$. Ta cũng dùng phép cộng của @exr:mltt-int-add, định nghĩa bằng đệ quy theo đối số thứ hai:
$$ \begin{aligned} z + \mathrm{zero} &:= z, & z + \mathrm{pos}(0) &:= \mathrm{succ}(z), & z + \mathrm{pos}(n+1) &:= \mathrm{succ}(z + \mathrm{pos}(n)), \\ & & z + \mathrm{neg}(0) &:= \mathrm{pred}(z), & z + \mathrm{neg}(n+1) &:= \mathrm{pred}(z + \mathrm{neg}(n)) . \end{aligned} $$ {#eq:scir-add}
Quy nạp theo $w$ cho một đường $\mathrm{zero} + w = w$. Các trường hợp $\mathrm{zero}$, $\mathrm{pos}(0)$ và $\mathrm{neg}(0)$ đúng theo quy tắc tính. Trong trường hợp $\mathrm{pos}(n+1)$, áp dụng $\mathrm{succ}$ cho giả thiết quy nạp $\mathrm{zero} + \mathrm{pos}(n) = \mathrm{pos}(n)$, và dùng $\mathrm{succ}(\mathrm{pos}(n)) \equiv \mathrm{pos}(n+1)$. Trường hợp $\mathrm{neg}(n+1)$ cũng như vậy với $\mathrm{pred}$.

::: lemma lem:scir-powers (Các luật của lũy thừa) {lean="none: Lean's Eq is a Prop with proof irrelevance, so the loop types of this section have no content there"}
Cho $p : a = a$, $z, w : \mathbb{Z}$ và $f : A \to B$. Có các đường

1. $p^{\mathrm{succ}(z)} = p^z \bullet p$ và $p^{\mathrm{pred}(z)} = p^z \bullet p^{-1}$, do đó $p^{\mathrm{pred}(z)} \bullet p = p^z$;
2. $p^{z + w} = p^z \bullet p^w$;
3. $p \bullet p^w = p^w \bullet p$;
4. $\mathrm{ap}_f(p^w) = \mathrm{ap}_f(p)^w$.
:::

::: proof
Phần 1. Với mỗi đường, ta tách $z$ thành bốn trường hợp. Với $p^{\mathrm{succ}(z)} = p^z \bullet p$:

- $z \equiv \mathrm{zero}$: vế trái là $p$ và vế phải là $\mathrm{refl} \bullet p$, bằng $p$ theo @thm:idty-groupoid;
- $z \equiv \mathrm{pos}(n)$: cả hai vế đều là $p^{\mathrm{pos}(n)} \bullet p$ theo quy tắc tính;
- $z \equiv \mathrm{neg}(0)$: vế trái là $\mathrm{refl}$ và vế phải là $p^{-1} \bullet p = \mathrm{refl}$;
- $z \equiv \mathrm{neg}(n+1)$: vế trái là $p^{\mathrm{neg}(n)}$ và vế phải là $(p^{\mathrm{neg}(n)} \bullet p^{-1}) \bullet p$, bằng $p^{\mathrm{neg}(n)}$ theo các luật grupoit.

Đường thứ hai có các trường hợp đối xứng $\mathrm{zero}$, $\mathrm{pos}(0)$, $\mathrm{pos}(n+1)$ và $\mathrm{neg}(n)$, với cùng các chứng minh đó. Để có đường thứ ba, nối đường thứ hai với $p$ ở bên phải và dùng $p^{-1} \bullet p = \mathrm{refl}$.

Phần 2. Cố định $z$ và dùng quy nạp theo $w$. Với $w \equiv \mathrm{zero}$, cả hai vế đều là $p^z$, vì $q \bullet \mathrm{refl} \equiv q$. Với $\mathrm{pos}(0)$ và $\mathrm{neg}(0)$, khẳng định là phần 1. Với $\mathrm{pos}(n+1)$, phần 1 và giả thiết quy nạp cho
$$ p^{\mathrm{succ}(z + \mathrm{pos}(n))} = p^{z + \mathrm{pos}(n)} \bullet p = (p^z \bullet p^{\mathrm{pos}(n)}) \bullet p = p^z \bullet p^{\mathrm{pos}(n+1)} . $$
Trường hợp $\mathrm{neg}(n+1)$ cũng như vậy, với $\mathrm{pred}$ và $p^{-1}$.

Phần 3. Ta dùng quy nạp theo $w$. Các trường hợp $\mathrm{zero}$, $\mathrm{pos}(0)$ và $\mathrm{neg}(0)$ suy ra từ các luật đơn vị và các luật nghịch đảo. Với $\mathrm{pos}(n+1)$, ta được $p \bullet (p^{\mathrm{pos}(n)} \bullet p) = (p \bullet p^{\mathrm{pos}(n)}) \bullet p = (p^{\mathrm{pos}(n)} \bullet p) \bullet p$ theo giả thiết quy nạp. Với $\mathrm{neg}(n+1)$, giả thiết quy nạp và các luật grupoit cho
$$ p \bullet (p^{\mathrm{neg}(n)} \bullet p^{-1}) = (p^{\mathrm{neg}(n)} \bullet p) \bullet p^{-1} = p^{\mathrm{neg}(n)} = (p^{\mathrm{neg}(n)} \bullet p^{-1}) \bullet p . $$

Phần 4. Ta dùng quy nạp theo $w$. Với $\mathrm{zero}$ và $\mathrm{pos}(0)$, hai vế trùng nhau theo quy tắc tính. Với $\mathrm{neg}(0)$, dùng phần 2 của @prop:pths-ap-laws. Với $\mathrm{pos}(n+1)$ và $\mathrm{neg}(n+1)$, dùng phần 1 của @prop:pths-ap-laws, rồi giả thiết quy nạp, và với trường hợp thứ hai dùng thêm phần 2.
:::

Phần 2 nói rằng $z \mapsto p^z$ đưa $+$ tới $\bullet$. Ở đây ta không cần các luật nhóm của $+$ trên $\mathbb{Z}$. Với các vòng của đường tròn, ta sẽ có chúng mà không tốn thêm công trong @sec:scir-encode.

::: check chk:scir-homotopy-groups

1. Vì sao $\pi_1(A, a)$ là một tập hợp ngay cả khi $a = a$ không phải là một tập hợp?
2. Cho $A$ là một $1$-kiểu. Những nhóm đồng luân nào của nó có thể không tầm thường?
3. Tính $p^{\mathrm{neg}(1)}$ từ @eq:scir-powers, và đưa ra một đường từ nó tới $(p \bullet p)^{-1}$.
:::
