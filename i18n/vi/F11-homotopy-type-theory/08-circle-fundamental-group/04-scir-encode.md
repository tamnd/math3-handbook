---
title: "Các vòng của đường tròn"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/04-scir-encode.md
source_hash: "4a458524"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh rằng các vòng của đường tròn là các số nguyên. Chứng minh thứ nhất là phương pháp mã hóa và giải mã của @def:pths-codes với họ mã của @def:scir-cover. Mã hóa một đường là vận chuyển $\mathrm{zero}$ dọc theo nó, và giải mã một số nguyên $z$ cho lũy thừa $\mathrm{loop}^z$. Chứng minh thứ hai đọc kết quả từ @prop:scir-cover-contractible.

## Hai bổ đề

Nhiều phát biểu về đường tròn là các mệnh đề. Với chúng, giá trị tại $\mathrm{base}$ là đủ.

::: lemma lem:scir-prop-induction (Quy nạp vào các mệnh đề) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Cho $P : S^1 \to \mathcal{U}_j$ là một họ các mệnh đề và $b : P(\mathrm{base})$. Có một lát cắt $s : \prod_{x : S^1} P(x)$ với $s(\mathrm{base}) \equiv b$.
:::

::: proof
Quy nạp trên đường tròn (@def:hits-circle) cần $b$ và một đường $\mathrm{transport}^P(\mathrm{loop}, b) = b$. Cả hai vế đều là phần tử của mệnh đề $P(\mathrm{base})$, nên có một đường như vậy.
:::

Bổ đề thứ hai tính phép vận chuyển trong $\mathrm{code}$ dọc theo một lũy thừa của $\mathrm{loop}$. Nó dùng các đường $\tau$ và $\tau'$ của @eq:scir-tau và phép cộng của @eq:scir-add.

::: lemma lem:scir-transport-powers (Phép vận chuyển dọc theo các lũy thừa) {lean="none: Lean has no higher inductive types and no univalence, so this family has no counterpart there"}
Với $z, w : \mathbb{Z}$, có một đường $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^w, z) = z + w$.
:::

::: proof
Viết $T(p, z) := \mathrm{transport}^{\mathrm{code}}(p, z)$. Theo phần 1 của @prop:pths-transport-laws, $T(p \bullet q, z) = T(q, T(p, z))$. Ta dùng quy nạp theo $w$ cho mọi $z$.

- $w \equiv \mathrm{zero}$: $T(\mathrm{refl}, z) \equiv z \equiv z + \mathrm{zero}$.
- $w \equiv \mathrm{pos}(0)$: $T(\mathrm{loop}, z) = \mathrm{succ}(z)$ theo $\tau(z)$.
- $w \equiv \mathrm{pos}(n+1)$: $T(\mathrm{loop}^{\mathrm{pos}(n)} \bullet \mathrm{loop}, z) = T(\mathrm{loop}, T(\mathrm{loop}^{\mathrm{pos}(n)}, z))$. Theo giả thiết quy nạp và $\tau$, vế này bằng $\mathrm{succ}(z + \mathrm{pos}(n)) \equiv z + \mathrm{pos}(n+1)$.
- $w \equiv \mathrm{neg}(0)$: $T(\mathrm{loop}^{-1}, z) = \mathrm{pred}(z)$ theo $\tau'(z)$.
- $w \equiv \mathrm{neg}(n+1)$: cũng theo cách đó, $T(\mathrm{loop}^{\mathrm{neg}(n)} \bullet \mathrm{loop}^{-1}, z) = \mathrm{pred}(z + \mathrm{neg}(n)) \equiv z + \mathrm{neg}(n+1)$.
:::

## Chứng minh bằng mã hóa và giải mã

Kế hoạch của chứng minh có bốn bước.

1. Định nghĩa $\mathrm{decode}(x) : \mathrm{code}(x) \to (\mathrm{base} = x)$ bằng quy nạp trên đường tròn, với $z \mapsto \mathrm{loop}^z$ tại $\mathrm{base}$.
2. Kiểm tra (E1): $\mathrm{decode}(\mathrm{base}, \mathrm{zero})$ là $\mathrm{refl}$.
3. Kiểm tra (E2) tại $\mathrm{base}$ bằng @lem:scir-transport-powers, rồi mở rộng cho mọi $x$ bằng @lem:scir-prop-induction, vì $\mathrm{code}(x)$ là một tập hợp.
4. Kết luận bằng @lem:pths-encode-decode.

::: theorem thm:scir-loops (Các vòng của đường tròn) {lean="none: Lean has no higher inductive types; the classical theorem is tied at thm:fgrp-circle of Volume G5"}
Với mỗi $x : S^1$, ánh xạ $\mathrm{encode}(x, -) : (\mathrm{base} = x) \to \mathrm{code}(x)$, $p \mapsto \mathrm{transport}^{\mathrm{code}}(p, \mathrm{zero})$, là một tương đương. Tại $x \equiv \mathrm{base}$, nó là một tương đương
$$ \Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}, $$
với nghịch đảo đưa $z$ tới $\mathrm{loop}^z$. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$ và tính ngoại diên của hàm.
:::

::: proof
Bước 1. Đặt $R(x) := \mathrm{code}(x) \to (\mathrm{base} = x)$, và gọi $d_0 : R(\mathrm{base})$ là hàm $z \mapsto \mathrm{loop}^z$. Để quy nạp trên đường tròn, ta cần một đường $\mathrm{transport}^R(\mathrm{loop}, d_0) = d_0$. Theo @prop:pths-transport-functions và phần 2 của @thm:pths-transport-paths, $\mathrm{transport}^R(\mathrm{loop}, d_0)$ bằng hàm
$$ v \mapsto \mathrm{loop}^{\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^{-1}, v)} \bullet \mathrm{loop} . $$
Với mỗi $v : \mathbb{Z}$, áp dụng $z \mapsto \mathrm{loop}^z \bullet \mathrm{loop}$ cho $\tau'(v)$. Ta được một đường tới $\mathrm{loop}^{\mathrm{pred}(v)} \bullet \mathrm{loop}$, và phần 1 của @lem:scir-powers cho một đường từ đó tới $\mathrm{loop}^v$. Tính ngoại diên của hàm biến các đường này thành một đường giữa các hàm. Quy nạp trên đường tròn cho $\mathrm{decode} : \prod_{x : S^1} R(x)$ với $\mathrm{decode}(\mathrm{base}, z) \equiv \mathrm{loop}^z$.

Bước 2. $\mathrm{decode}(\mathrm{base}, \mathrm{zero}) \equiv \mathrm{loop}^{\mathrm{zero}} \equiv \mathrm{refl}$. Vậy (E1) đúng theo phán đoán.

Bước 3. Trước hết, mỗi $\mathrm{code}(x)$ là một tập hợp. Họ $x \mapsto \mathrm{isSet}(\mathrm{code}(x))$ là một họ các mệnh đề theo phần 5 của @thm:ntyp-closure. Thớ của nó ở phía trên $\mathrm{base}$ là $\mathrm{isSet}(\mathbb{Z})$, và $\mathbb{Z}$ có đẳng thức quyết định được, nên nó là một tập hợp theo @thm:ntyp-hedberg, như trong @sec:ntyp-hedberg. @lem:scir-prop-induction cho khẳng định với mọi $x$.

Bây giờ đặt $Q(x) := \prod_{c : \mathrm{code}(x)} \mathrm{encode}(x, \mathrm{decode}(x, c)) = c$. Mỗi kiểu đường trong tập hợp $\mathrm{code}(x)$ là một mệnh đề, nên $Q(x)$ là một mệnh đề theo phần 4 của @thm:ntyp-closure. Tại $\mathrm{base}$, khẳng định là $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^z, \mathrm{zero}) = z$ với mỗi $z$. @lem:scir-transport-powers cho một đường tới $\mathrm{zero} + z$, và $\mathrm{zero} + z = z$ theo @sec:scir-homotopy-groups. @lem:scir-prop-induction cho $Q(x)$ với mọi $x$. Đây là (E2).

Bước 4. Theo @lem:pths-encode-decode, $\mathrm{encode}(x, -)$ là một tương đương với nghịch đảo $\mathrm{decode}(x, -)$. Tại $\mathrm{base}$, nghịch đảo là $z \mapsto \mathrm{loop}^z$.

Tính đơn trị đi vào chứng minh qua $\mathrm{ua}(\mathrm{succ})$ trong $\mathrm{code}$ và qua $\tau$. Tính ngoại diên của hàm đi vào ở bước 1 và bước 3.
:::

Chứng minh thứ hai không cần $\mathrm{decode}$. Nó dùng định lý cơ bản về kiểu đồng nhất.

::: proof
Chứng minh thứ hai. Áp dụng @thm:eqvt-fundamental-identity cho kiểu $S^1$, điểm $\mathrm{base}$, họ $\mathrm{code}$ và phần tử $\mathrm{zero} : \mathrm{code}(\mathrm{base})$. Phát biểu thứ hai của định lý, rằng $\sum_{x : S^1} \mathrm{code}(x)$ co rút được, là @prop:scir-cover-contractible. Vậy phát biểu thứ nhất đúng: mỗi họ ánh xạ $(\mathrm{base} = x) \to \mathrm{code}(x)$ đưa $\mathrm{refl}$ tới $\mathrm{zero}$ là một họ các tương đương. Các ánh xạ $\mathrm{encode}(x, -)$ là một họ như vậy, vì $\mathrm{transport}^{\mathrm{code}}(\mathrm{refl}, \mathrm{zero}) \equiv \mathrm{zero}$.

Tại $\mathrm{base}$, ánh xạ $z \mapsto \mathrm{loop}^z$ là một nghịch đảo phải của $\mathrm{encode}(\mathrm{base}, -)$ theo @lem:scir-transport-powers và $\mathrm{zero} + z = z$. Một nghịch đảo phải của một tương đương là nghịch đảo của nó.
:::

Hai chứng minh dùng chung họ mã và phép vận chuyển của nó. Chứng minh thứ nhất kiểm tra trực tiếp các đường nằm trên $\mathrm{loop}$. Chứng minh thứ hai chuyển công việc này vào bổ đề làm phẳng và vào các đường $c(z)$ của đường thẳng $L$.

::: example ex:scir-encode-steps (Mã hóa một vòng)
Cho $p := (\mathrm{loop} \bullet \mathrm{loop}) \bullet \mathrm{loop}^{-1}$. Phần 1 của @prop:pths-transport-laws tách phép vận chuyển thành ba bước:
$$ \begin{aligned} \mathrm{encode}(\mathrm{base}, p) &= T\bigl(\mathrm{loop}^{-1}, T(\mathrm{loop}, T(\mathrm{loop}, \mathrm{zero}))\bigr) \\ &= T\bigl(\mathrm{loop}^{-1}, T(\mathrm{loop}, \mathrm{pos}(0))\bigr) = T\bigl(\mathrm{loop}^{-1}, \mathrm{pos}(1)\bigr) = \mathrm{pos}(0) . \end{aligned} $$
Ở đây $T(q, z) := \mathrm{transport}^{\mathrm{code}}(q, z)$. Bước đầu tiên tách phép vận chuyển. Hai bước tiếp theo là $\tau(\mathrm{zero})$ và $\tau(\mathrm{pos}(0))$, và bước cuối cùng là $\tau'(\mathrm{pos}(1))$ với $\mathrm{pred}(\mathrm{pos}(1)) \equiv \mathrm{pos}(0)$. Vậy $p$ được mã hóa thành $1$, và theo @thm:scir-loops, $p = \mathrm{loop}^{\mathrm{pos}(0)} \equiv \mathrm{loop}$. @fig:scir-encode cho thấy đường nâng của $p$ lên các tầng của cầu thang.
:::

::: figure fig:scir-encode {fig=f11-scir-encode width=0.85}
Đường nâng của vòng $\mathrm{loop} \bullet \mathrm{loop} \bullet \mathrm{loop}^{-1}$ lên phủ phổ dụng. Thớ ở phía trên $\mathrm{base}$ là cột các số nguyên. Mỗi lượt đi tiến quanh đường tròn đưa điểm lên một tầng, và lượt đi lùi đưa nó xuống. Đường nâng bắt đầu ở $0$ và dừng ở $1$, nên vòng được mã hóa thành $1$.
:::

## Các nhóm của đường tròn

::: corollary cor:scir-circle-groups (Các nhóm đồng luân của đường tròn) {lean="none: Lean has no higher inductive types; the classical theorem is tied at thm:fgrp-circle of Volume G5"}

1. Đường tròn $S^1$ là một $1$-kiểu.
2. Phép cộng của @eq:scir-add làm cho $\mathbb{Z}$ thành một nhóm với đơn vị $\mathrm{zero}$. Ánh xạ $\lvert p \rvert_0 \mapsto \mathrm{encode}(\mathrm{base}, p)$ là một đẳng cấu nhóm $\pi_1(S^1, \mathrm{base}) \cong \mathbb{Z}$, và nó đưa $\lvert \mathrm{loop} \rvert_0$ tới $1 := \mathrm{pos}(0)$.
3. Với mỗi $k \ge 2$, nhóm $\pi_k(S^1, \mathrm{base})$ tầm thường.

Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$ và tính ngoại diên của hàm.
:::

::: proof
Phần 1. Theo @lem:ntyp-loops-level ở bậc $0$, chỉ cần chỉ ra rằng $x = x$ là một tập hợp với mỗi $x : S^1$. Đây là một họ các mệnh đề theo phần 5 của @thm:ntyp-closure. Tại $\mathrm{base}$, kiểu $\mathrm{base} = \mathrm{base}$ tương đương với tập hợp $\mathbb{Z}$ theo @thm:scir-loops, nên nó là một tập hợp theo phần 2 của @thm:ntyp-closure. @lem:scir-prop-induction cho khẳng định với mỗi $x$.

Phần 2. Kiểu $\mathrm{base} = \mathrm{base}$ là một tập hợp, nên $\lvert \cdot \rvert_0$ là một tương đương từ nó tới $\pi_1(S^1, \mathrm{base})$ theo @cor:trnc-of-ntype. Lấy hợp thành của nghịch đảo của nó với $\mathrm{encode}(\mathrm{base}, -)$. Ta được một tương đương $E : \pi_1(S^1, \mathrm{base}) \simeq \mathbb{Z}$ với nghịch đảo $D(z) := \lvert \mathrm{loop}^z \rvert_0$. Theo phần 2 của @lem:scir-powers và phần 1 của @prop:scir-groups,
$$ D(z + w) = \lvert \mathrm{loop}^z \bullet \mathrm{loop}^w \rvert_0 = D(z) \cdot D(w), \qquad D(\mathrm{zero}) \equiv \lvert \mathrm{refl} \rvert_0 . $$
Vậy $D$ là một song ánh đưa $+$ tới tích của nhóm $\pi_1(S^1, \mathrm{base})$. Mỗi luật nhóm của $+$ suy ra từ luật đó trong $\pi_1(S^1, \mathrm{base})$. Chẳng hạn, $D((z + w) + u)$ và $D(z + (w + u))$ đều bằng $D(z) \cdot D(w) \cdot D(u)$, và $D$ là đơn ánh. Nghịch đảo của $z$ là $E(D(z)^{-1})$. Vậy $(\mathbb{Z}, +, \mathrm{zero})$ là một nhóm, và $D$ và $E$ là các đẳng cấu nghịch đảo của nhau. Cuối cùng, $E(\lvert \mathrm{loop} \rvert_0) = \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, \mathrm{zero}) = \mathrm{succ}(\mathrm{zero}) \equiv \mathrm{pos}(0)$ theo $\tau$.

Phần 3. Khẳng định suy ra từ phần 1 và từ phần 1 của @prop:scir-vanishing với $n = 1$.
:::

Ta không chứng minh các luật nhóm của $+$ bằng số học trên $\mathbb{Z}$. Chúng đến từ các luật grupoit của các đường, qua song ánh $D$. Quy nạp theo $z$ cùng với phần 3 của @lem:scir-powers cho $\mathrm{loop}^z \bullet \mathrm{loop}^w = \mathrm{loop}^w \bullet \mathrm{loop}^z$. Qua $D$, điều này cho thấy $\pi_1(S^1, \mathrm{base})$ và $(\mathbb{Z}, +)$ giao hoán.

::: check chk:scir-encode

1. Vì sao ở đây (E1) đúng theo phán đoán, còn (E2) thì cần một chứng minh?
2. Trong bước 3 của chứng minh, vì sao chỉ cần kiểm tra $Q(\mathrm{base})$?
3. Dùng @thm:scir-loops để quyết định xem $\mathrm{loop} \bullet \mathrm{loop}^{-1} \bullet \mathrm{loop}$ có bằng $\mathrm{loop}$ không.
:::
