---
title: "Kiểu hữu hạn, số tự nhiên và số nguyên"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/04-mltt-data.md
source_hash: "2deafd5a"
translator: agent
reviewed_by: ""
---

Mục này đưa ra các kiểu dữ liệu mà cuốn sách dùng: kiểu rỗng, kiểu đơn vị, kiểu $\mathbf{2}$, các kiểu tổng, các kiểu hữu hạn $\mathrm{Fin}(n)$, các số tự nhiên và các số nguyên. Mỗi kiểu có các hàm tạo, một hàm khử và các quy tắc tính theo phán đoán (@def:mltt-computation-rule). Mỗi kiểu là một [[inductive-type|kiểu quy nạp]] theo nghĩa của F7 (@def:indt-recursor). Trong mỗi hàm khử dưới đây, $C$ là một họ kiểu trên kiểu đang xét.

## Kiểu rỗng, kiểu đơn vị, kiểu hai phần tử và kiểu tổng

*Kiểu rỗng* $\mathbf{0}$ không có hàm tạo nào. Hàm khử của nó cho $\mathrm{ind}_{\mathbf{0}}(C) : \Pi(x : \mathbf{0})\, C(x)$ với mỗi họ $C$. Nó không có quy tắc tính, vì không có hàm tạo nào để tính trên đó. Đọc theo lôgic, nó nói rằng từ một phần tử của $\mathbf{0}$ suy ra mọi điều.

*Kiểu đơn vị* $\mathbf{1}$ có một hàm tạo $\star : \mathbf{1}$. Từ $c : C(\star)$, hàm khử của nó cho $\mathrm{ind}_{\mathbf{1}}(C, c) : \Pi(x : \mathbf{1})\, C(x)$, với $\mathrm{ind}_{\mathbf{1}}(C, c, \star) \equiv c$.

Kiểu $\mathbf{2}$ có hai hàm tạo $0_{\mathbf{2}}, 1_{\mathbf{2}} : \mathbf{2}$. Từ $c_0 : C(0_{\mathbf{2}})$ và $c_1 : C(1_{\mathbf{2}})$, hàm khử của nó cho $\mathrm{ind}_{\mathbf{2}}(C, c_0, c_1) : \Pi(x : \mathbf{2})\, C(x)$, với

$$ \mathrm{ind}_{\mathbf{2}}(C, c_0, c_1, 0_{\mathbf{2}}) \equiv c_0, \qquad \mathrm{ind}_{\mathbf{2}}(C, c_0, c_1, 1_{\mathbf{2}}) \equiv c_1. $$

Phép đổi chỗ của @sec:mltt-opening là $\mathrm{exch} := \mathrm{ind}_{\mathbf{2}}(\lambda x.\, \mathbf{2}, 1_{\mathbf{2}}, 0_{\mathbf{2}})$, và hai dòng của nó là hai quy tắc trên. Bây giờ ta chứng minh $\Pi(x : \mathbf{2})\, \mathrm{exch}(\mathrm{exch}(x)) = x$. Lấy họ $C(x) := (\mathrm{exch}(\mathrm{exch}(x)) = x)$. Vì $\mathrm{exch}(\mathrm{exch}(0_{\mathbf{2}})) \equiv 0_{\mathbf{2}}$, quy tắc chuyển đổi cho $\mathrm{refl}_{0_{\mathbf{2}}} : C(0_{\mathbf{2}})$, và tương tự $\mathrm{refl}_{1_{\mathbf{2}}} : C(1_{\mathbf{2}})$. Vậy $\mathrm{ind}_{\mathbf{2}}(C, \mathrm{refl}_{0_{\mathbf{2}}}, \mathrm{refl}_{1_{\mathbf{2}}})$ là chứng minh cần tìm. Nó là một đường với mỗi $x$, và chỉ là một phán đoán tại hai hàm tạo.

*Kiểu tổng* $A + B$ của hai kiểu có các hàm tạo $\mathrm{inl} : A \to A + B$ và $\mathrm{inr} : B \to A + B$. Từ $f : \Pi(a : A)\, C(\mathrm{inl}(a))$ và $g : \Pi(b : B)\, C(\mathrm{inr}(b))$, hàm khử của nó cho $\mathrm{ind}_{+}(C, f, g) : \Pi(x : A + B)\, C(x)$, với

$$ \mathrm{ind}_{+}(C, f, g, \mathrm{inl}(a)) \equiv f(a), \qquad \mathrm{ind}_{+}(C, f, g, \mathrm{inr}(b)) \equiv g(b). $$

## Các kiểu hữu hạn

Ta dựng các kiểu hữu hạn từ $\mathbf{0}$, $\mathbf{1}$ và các kiểu tổng, mỗi lần thêm một phần tử mới.

::: definition def:mltt-finite-types (Các kiểu hữu hạn) {lean="none: a definition of the type theory of the volume, which is not Lean"}
Kiểu hữu hạn $\mathrm{Fin}(n)$ với $n = 0, 1, 2, \dots$ được định nghĩa bằng đệ quy theo $n$:

$$ \mathrm{Fin}(0) := \mathbf{0}, \qquad \mathrm{Fin}(n + 1) := \mathrm{Fin}(n) + \mathbf{1}. $$

Các phần tử của $\mathrm{Fin}(n)$ có tên là $0, 1, \dots, n - 1$. Trong $\mathrm{Fin}(n + 1)$, phần tử mới $\mathrm{inr}(\star)$ có tên là $n$, và $\mathrm{inl}(k)$ mang tên của $k : \mathrm{Fin}(n)$.
:::

Chẳng hạn, $\mathrm{Fin}(1) = \mathbf{0} + \mathbf{1}$ có một phần tử duy nhất $0 = \mathrm{inr}(\star)$. Ba phần tử của $\mathrm{Fin}(3) = ((\mathbf{0} + \mathbf{1}) + \mathbf{1}) + \mathbf{1}$ là

$$ 0 = \mathrm{inl}(\mathrm{inl}(\mathrm{inr}(\star))), \qquad 1 = \mathrm{inl}(\mathrm{inr}(\star)), \qquad 2 = \mathrm{inr}(\star). $$

Trong $\mathrm{Fin}(n)$, một phần tử có $j$ chữ $\mathrm{inl}$ đứng trước $\mathrm{inr}(\star)$ có tên là $n - 1 - j$. Ở đây phép đệ quy chạy trên một số hạng số mà ta viết ra, ở bên ngoài lý thuyết: với mỗi $n$, định nghĩa cho một kiểu đóng. @sec:mltt-universes biến $\mathrm{Fin}$ thành một hàm $\mathbb{N} \to \mathcal{U}_0$ bên trong lý thuyết, nhờ hàm khử của $\mathbb{N}$ vào một vũ trụ. Một hàm đi ra từ $\mathrm{Fin}(n)$ được cho bởi $n$ giá trị của nó, nhờ các hàm khử của $+$ và $\mathbf{1}$, còn $\mathrm{Fin}(0)$ có hàm rỗng lấy từ $\mathrm{ind}_{\mathbf{0}}$.

## Các số tự nhiên

Kiểu $\mathbb{N}$ có các hàm tạo $0 : \mathbb{N}$ và $\mathrm{succ} : \mathbb{N} \to \mathbb{N}$. Hàm khử của nó là phép quy nạp. Từ $c : C(0)$ và $s : \Pi(n : \mathbb{N})\, (C(n) \to C(\mathrm{succ}(n)))$, nó cho $\mathrm{ind}_{\mathbb{N}}(C, c, s) : \Pi(n : \mathbb{N})\, C(n)$, với các quy tắc tính

$$ \mathrm{ind}_{\mathbb{N}}(C, c, s, 0) \equiv c, \qquad \mathrm{ind}_{\mathbb{N}}(C, c, s, \mathrm{succ}(n)) \equiv s(n, \mathrm{ind}_{\mathbb{N}}(C, c, s, n)). $$ {#eq:mltt-nat-rules}

Ta viết $1 := \mathrm{succ}(0)$, $2 := \mathrm{succ}(1)$, và cứ thế tiếp tục. Khi $C$ không phụ thuộc vào $n$, hàm khử là phép đệ quy. *Phép cộng* là đệ quy theo đối số thứ hai:

$$ m + 0 := m, \qquad m + \mathrm{succ}(n) := \mathrm{succ}(m + n). $$

Nghĩa là $m + n := \mathrm{ind}_{\mathbb{N}}(\lambda k.\, \mathbb{N},\ m,\ \lambda k\, r.\, \mathrm{succ}(r),\ n)$, và hai dòng trên là hai quy tắc @eq:mltt-nat-rules.

::: example ex:mltt-two-plus-two (Hai cộng hai)
Bộ kiểm tra xác nhận $2 + 2 \equiv 4$ bằng cách tính. Mỗi bước mở một số hạng số hoặc áp dụng một trong hai dòng của phép cộng:

$$ \begin{aligned} 2 + 2 &\equiv 2 + \mathrm{succ}(1) \equiv \mathrm{succ}(2 + 1) \equiv \mathrm{succ}(2 + \mathrm{succ}(0)) \\ &\equiv \mathrm{succ}(\mathrm{succ}(2 + 0)) \equiv \mathrm{succ}(\mathrm{succ}(2)) \equiv 4. \end{aligned} $$

Các bước theo thứ tự là: số hạng số $2$, dòng thứ hai của phép cộng, số hạng số $1$, lại dòng thứ hai, dòng thứ nhất, và các số hạng số $3$ và $4$. Vậy $\mathrm{refl}_4 : 2 + 2 = 4$ theo quy tắc chuyển đổi.
:::

Phép tính này cũng chạy khi số hạng bên trái là một biến, nhưng không chạy khi số hạng bên phải là một biến. Với một biến $n : \mathbb{N}$, ta có $n + 0 \equiv n$ theo dòng thứ nhất. Hạng thức $0 + n$ thì không tính tiếp được: hàm khử còn chờ $n$ là một hàm tạo. Cả $0 + n$ và $n$ đều là dạng chuẩn tắc, và chúng khác nhau, nên bộ kiểm tra từ chối $0 + n \equiv n$. F7 đã thấy điều tương tự trong nhân kiểm tra của Lean (@prop:cic-nat-add). Thay vào đó, ta chứng minh một đường.

::: example ex:mltt-zero-plus (Một đường, không phải một phán đoán)
Ta dựng $\Pi(n : \mathbb{N})\, (0 + n = n)$ bằng quy nạp với $C(n) := (0 + n = n)$. Với $0$, ta có $0 + 0 \equiv 0$, nên $\mathrm{refl}_0 : C(0)$. Với bước quy nạp, cho $p : 0 + n = n$. Khi đó $0 + \mathrm{succ}(n) \equiv \mathrm{succ}(0 + n)$ theo dòng thứ hai. Hàm $\mathrm{succ}$ tác động lên các đường (@prop:idty-ap), và nó đưa $p$ tới một đường $\mathrm{succ}(0 + n) = \mathrm{succ}(n)$, tức một phần tử của $C(\mathrm{succ}(n))$.
:::

Một hàm được định nghĩa bằng đệ quy là duy nhất, sai khác một đường tại mỗi điểm. Chứng minh dưới đây là khuôn mẫu cho mọi phát biểu như vậy trong cuốn sách.

::: proposition prop:mltt-nat-unique (Tính duy nhất của hàm khử của các số tự nhiên) {lean="none: a statement about paths of the type theory of the volume; Lean's Eq has the same proof"}
Cho $C$ là một họ trên $\mathbb{N}$, với $c : C(0)$ và $s : \Pi(n : \mathbb{N})\, (C(n) \to C(\mathrm{succ}(n)))$. Cho $f, g : \Pi(n : \mathbb{N})\, C(n)$ kèm theo các đường

$$ f(0) = c, \quad g(0) = c, \quad f(\mathrm{succ}(n)) = s(n, f(n)), \quad g(\mathrm{succ}(n)) = s(n, g(n)) $$

với mỗi $n : \mathbb{N}$. Khi đó có một phần tử của $\Pi(n : \mathbb{N})\, (f(n) = g(n))$.
:::

::: proof
Ta dùng quy nạp theo $n$ với họ $D(n) := (f(n) = g(n))$. Ký hiệu $\alpha$, $\beta$ là hai đường tại $0$, và $\varphi(n)$, $\gamma(n)$ là hai đường tại $\mathrm{succ}(n)$.

Tại $0$, hợp thành $\alpha : f(0) = c$ với nghịch đảo của $\beta : g(0) = c$. Ta được $f(0) = g(0)$, nhờ tính đối xứng và tính bắc cầu của các đường (@prop:idty-symm, @prop:idty-trans).

Với bước quy nạp, cho $h : f(n) = g(n)$. Hàm $s(n, -) : C(n) \to C(\mathrm{succ}(n))$ tác động lên các đường (@prop:idty-ap), nên từ $h$ ta được một đường $s(n, f(n)) = s(n, g(n))$. Hợp thành ba đường: $\varphi(n)$ từ $f(\mathrm{succ}(n))$ tới $s(n, f(n))$, rồi đường vừa có tới $s(n, g(n))$, rồi nghịch đảo của $\gamma(n)$ tới $g(\mathrm{succ}(n))$. Kết quả là một phần tử của $D(\mathrm{succ}(n))$. Bây giờ hàm khử của $\mathbb{N}$ cho $\Pi(n : \mathbb{N})\, D(n)$.
:::

Bản thân hàm khử thỏa mãn các giả thiết với các đường $\mathrm{refl}$, theo @eq:mltt-nat-rules. Vì vậy mỗi $f$ thỏa mãn các giả thiết đều trùng với $\mathrm{ind}_{\mathbb{N}}(C, c, s)$ tại mỗi điểm. F7 phát biểu cùng sự kiện này với đẳng thức của Lean và kết luận $f = g$ như các hàm (@prop:indt-induction). Bước cuối đó cần tính ngoại diên của hàm, mà cuốn sách này chứng minh ở Chương 4 từ tính đơn trị.

## Các số nguyên

::: definition def:mltt-integers (Các số nguyên) {lean="none: the integers of Lean have two constructors, not the three of the volume"}
Kiểu $\mathbb{Z}$ của các số nguyên có ba hàm tạo,

$$ \mathrm{zero} : \mathbb{Z}, \qquad \mathrm{pos} : \mathbb{N} \to \mathbb{Z}, \qquad \mathrm{neg} : \mathbb{N} \to \mathbb{Z}. $$

Ta đọc $\mathrm{pos}(n)$ là số nguyên $n + 1$ và $\mathrm{neg}(n)$ là $-(n + 1)$. Từ $c : C(\mathrm{zero})$, $p : \Pi(n : \mathbb{N})\, C(\mathrm{pos}(n))$ và $q : \Pi(n : \mathbb{N})\, C(\mathrm{neg}(n))$, hàm khử cho $\mathrm{ind}_{\mathbb{Z}}(C, c, p, q) : \Pi(z : \mathbb{Z})\, C(z)$. Nó được tính thành $c$ trên $\mathrm{zero}$, thành $p(n)$ trên $\mathrm{pos}(n)$ và thành $q(n)$ trên $\mathrm{neg}(n)$.
:::

Mỗi số nguyên có đúng một dạng viết bằng hàm tạo, nên không cần kiểu thương nào và không cần chứng minh rằng hai dạng viết trùng nhau. @fig:mltt-integers cho thấy ba hàm tạo trên một đường thẳng. *Hàm liền sau* và *hàm liền trước* được định nghĩa theo trường hợp, trong đó bên trong $\mathrm{pos}$ và $\mathrm{neg}$ ta lại tách trường hợp lần thứ hai theo $n$:

$$ \begin{aligned} \mathrm{succ}(\mathrm{zero}) &:= \mathrm{pos}(0), & \mathrm{pred}(\mathrm{zero}) &:= \mathrm{neg}(0), \\ \mathrm{succ}(\mathrm{pos}(n)) &:= \mathrm{pos}(\mathrm{succ}(n)), & \mathrm{pred}(\mathrm{neg}(n)) &:= \mathrm{neg}(\mathrm{succ}(n)), \\ \mathrm{succ}(\mathrm{neg}(0)) &:= \mathrm{zero}, & \mathrm{pred}(\mathrm{pos}(0)) &:= \mathrm{zero}, \\ \mathrm{succ}(\mathrm{neg}(\mathrm{succ}(n))) &:= \mathrm{neg}(n), & \mathrm{pred}(\mathrm{pos}(\mathrm{succ}(n))) &:= \mathrm{pos}(n). \end{aligned} $$ {#eq:mltt-int-succ}

::: figure fig:mltt-integers {fig=f11-mltt-integers width=1.0}
Các số nguyên từ $-4$ tới $4$ cùng với hàm tạo của chúng. Điểm giữa là $\mathrm{zero}$, các điểm $\mathrm{pos}(n)$ đứng tại $n + 1$ ở bên phải, và các điểm $\mathrm{neg}(n)$ đứng tại $-(n + 1)$ ở bên trái. Các cung phía trên đường thẳng là hàm liền sau. Cung từ $\mathrm{neg}(0)$ tới $\mathrm{zero}$ và cung từ $\mathrm{zero}$ tới $\mathrm{pos}(0)$ đổi hàm tạo. Mọi cung khác giữ nguyên hàm tạo, và ở bên trái chúng làm đối số $n$ giảm đi.
:::

Cùng một tên $\mathrm{succ}$ chỉ hàm tạo của $\mathbb{N}$ và hàm trên $\mathbb{Z}$, và kiểu của đối số cho biết đang nói về hàm nào.

::: proposition prop:mltt-int-successor (Hàm liền sau và hàm liền trước là nghịch đảo của nhau) {lean="none: a statement about paths of the type theory of the volume, with the integers of def:mltt-integers"}
Với mỗi $z : \mathbb{Z}$, có các đường $\mathrm{succ}(\mathrm{pred}(z)) = z$ và $\mathrm{pred}(\mathrm{succ}(z)) = z$.
:::

::: proof
Ta chứng minh phát biểu thứ nhất bằng hàm khử của $\mathbb{Z}$ với họ $C(z) := (\mathrm{succ}(\mathrm{pred}(z)) = z)$. Bên trong trường hợp $\mathrm{pos}(n)$, ta tách $n$ thành $0$ và $\mathrm{succ}(m)$ bằng hàm khử của $\mathbb{N}$, mà không dùng giả thiết quy nạp. Trong mỗi trường hợp trong số bốn trường hợp, cả hai vế được tính thành cùng một hạng thức viết bằng hàm tạo theo @eq:mltt-int-succ, và $\mathrm{refl}$ là đường cần tìm:

1. $\mathrm{succ}(\mathrm{pred}(\mathrm{zero})) \equiv \mathrm{succ}(\mathrm{neg}(0)) \equiv \mathrm{zero}$;
2. $\mathrm{succ}(\mathrm{pred}(\mathrm{pos}(0))) \equiv \mathrm{succ}(\mathrm{zero}) \equiv \mathrm{pos}(0)$;
3. $\mathrm{succ}(\mathrm{pred}(\mathrm{pos}(\mathrm{succ}(m)))) \equiv \mathrm{succ}(\mathrm{pos}(m)) \equiv \mathrm{pos}(\mathrm{succ}(m))$;
4. $\mathrm{succ}(\mathrm{pred}(\mathrm{neg}(n))) \equiv \mathrm{succ}(\mathrm{neg}(\mathrm{succ}(n))) \equiv \mathrm{neg}(n)$.

Phát biểu thứ hai có cùng chứng minh, trong đó ta tách $n$ ở trường hợp $\mathrm{neg}(n)$:

1. $\mathrm{pred}(\mathrm{succ}(\mathrm{zero})) \equiv \mathrm{pred}(\mathrm{pos}(0)) \equiv \mathrm{zero}$;
2. $\mathrm{pred}(\mathrm{succ}(\mathrm{pos}(n))) \equiv \mathrm{pred}(\mathrm{pos}(\mathrm{succ}(n))) \equiv \mathrm{pos}(n)$;
3. $\mathrm{pred}(\mathrm{succ}(\mathrm{neg}(0))) \equiv \mathrm{pred}(\mathrm{zero}) \equiv \mathrm{neg}(0)$;
4. $\mathrm{pred}(\mathrm{succ}(\mathrm{neg}(\mathrm{succ}(m)))) \equiv \mathrm{pred}(\mathrm{neg}(m)) \equiv \mathrm{neg}(\mathrm{succ}(m))$.
:::

Mỗi trường hợp là $\mathrm{refl}$, nhưng với một biến $z$ thì kết quả chứng minh được không phải là một phán đoán. Hạng thức $\mathrm{succ}(\mathrm{pred}(z))$ còn chờ $z$ là một hàm tạo, giống như $0 + n$ trước đây. Chương 3 dùng mệnh đề này để biến $\mathrm{succ}$ thành một tương đương của $\mathbb{Z}$. Trong Chương 8, phủ phổ dụng của đường tròn đưa vòng của đường tròn tới tương đương này.

## Các cặp được sắp thứ tự

Các kiểu Σ cho phép một kiểu mang theo chứng minh của một tính chất của các phần tử của nó. Định nghĩa thứ tự trên $\mathbb{N}$ bởi $(m \le n) := \Sigma(k : \mathbb{N})\, (m + k = n)$. Một chứng minh của $m \le n$ là một hiệu $k$ cùng với một đường. Kiểu của các *cặp được sắp thứ tự* là

$$ S := \sum_{m : \mathbb{N}} \sum_{n : \mathbb{N}} (m \le n). $$

Ta viết $(m, n, k, p)$ cho phần tử $(m, (n, (k, p)))$. Một cặp được sắp thứ tự được cho bởi số thứ nhất của nó và một hiệu, nên ta chờ đợi rằng $S$ khớp với $\mathbb{N} \times \mathbb{N}$. Định nghĩa

$$ F((m, k)) := (m, m + k, k, \mathrm{refl}_{m + k}), \qquad G((m, n, k, p)) := (m, k), $$

mỗi hàm nhờ các hàm khử của các kiểu Σ. Trên mỗi cặp, $G(F((m, k))) \equiv (m, k)$ chỉ nhờ phép tính. Vì vậy với một biến $w : \mathbb{N} \times \mathbb{N}$, hàm khử của Σ với trường hợp $\lambda m\, k.\, \mathrm{refl}_{(m, k)}$ cho $G(F(w)) = w$. Hợp thành kia đưa $(m, n, k, p)$ tới $(m, m + k, k, \mathrm{refl}_{m + k})$. Để có một đường trở về $(m, n, k, p)$, ta phải thay $n$ bằng $m + k$ và thay $p$ bằng $\mathrm{refl}_{m + k}$, cả hai cùng một lúc. Hàm khử của Σ chỉ tách một bộ thành các phần của nó, nên nó không làm được điều này. @sec:mltt-identity hoàn tất ví dụ bằng quy nạp đường có gốc theo $p$.

::: check chk:mltt-data

1. Hãy tính $1 + 3$ từng bước, và nêu tên quy tắc của mỗi bước.
2. Hãy viết phần tử $1$ của $\mathrm{Fin}(4)$ như một hạng thức dựng từ $\mathrm{inl}$, $\mathrm{inr}$ và $\star$.
3. Hãy tính $\mathrm{pred}(\mathrm{pred}(\mathrm{pos}(0)))$ và đọc kết quả như một số nguyên.
4. Hãy định nghĩa $\mathrm{double} : \mathbb{N} \to \mathbb{N}$ bằng đệ quy, và cho biết $\mathrm{double}(n) \equiv n + n$ có đúng với một biến $n$ hay không.
:::
