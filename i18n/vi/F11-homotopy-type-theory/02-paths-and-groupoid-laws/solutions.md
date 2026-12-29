---
title: "Lời giải"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/solutions.md
source_hash: "338c9349"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pths-opening

1. Chỉ có vòng đi một lượt quanh lỗ rồi đi ngược lại một lượt là co được. Hai vòng kia đi quanh lỗ một lượt và hai lượt, và không phép biến dạng nào trong mặt phẳng có lỗ bỏ bớt được một lượt.
2. Phép lấp có kiểu $p \bullet q = r \bullet s$. Cả hai vế đều là đường $a = d$, nên $\alpha$ là một 2-đường.
3. Không. Nếu các quy tắc cho một phần tử của $p = q$ với mọi $p$ và $q$, thì chúng sẽ chứng minh được tính duy nhất của chứng minh đồng nhất. Mô hình grupoit cho thấy chúng không chứng minh được điều đó (@thm:idty-hofmann-streicher).
:::

::: answer chk:pths-concatenation

1. Hạng thức thứ nhất và thứ ba rút gọn được. Hạng thức $p \bullet \mathrm{refl}_y$ rút gọn về $p$, và $(p \bullet \mathrm{refl}_y)^{-1}$ rút gọn về $p^{-1}$, là một hạng thức bị kẹt. Hạng thức $\mathrm{refl}_x \bullet p$ bị kẹt ngay từ đầu.
2. Nó là $\mathrm{refl}_{\mathrm{refl}_y}$. Kiểu của nó phải là $\mathrm{refl}_y \bullet \mathrm{refl}_y = \mathrm{refl}_y$, và vế trái rút gọn về $\mathrm{refl}_y$ theo quy tắc $p \bullet \mathrm{refl} \equiv p$.
3. Trước hết, $\mathrm{assoc}_{p, q, q^{-1}}^{-1}$, được chuyển bằng $\mathrm{ap}$ của $t \mapsto t \bullet p^{-1}$, cho một đường tới $(p \bullet (q \bullet q^{-1})) \bullet p^{-1}$. Tiếp theo, luật nghịch đảo $q \bullet q^{-1} = \mathrm{refl}_y$, được chuyển bằng $\mathrm{ap}$ của $t \mapsto (p \bullet t) \bullet p^{-1}$, cho một đường tới $(p \bullet \mathrm{refl}) \bullet p^{-1} \equiv p \bullet p^{-1}$. Cuối cùng, luật nghịch đảo của $p$ dẫn tới $\mathrm{refl}_x$. Các luật đã dùng là $\mathrm{assoc}$, luật nghịch đảo hai lần, và luật đơn vị bên phải, vốn đúng theo định nghĩa.
:::

::: answer chk:pths-action

1. Nó là một vòng $f(y) = f(y)$, vì $\mathrm{ap}_f(p^{-1}) : f(y) = f(x)$ và $\mathrm{ap}_f(p) : f(x) = f(y)$.
2. $\mathrm{apd}_f(p) : \mathrm{transport}^P(p, f(x)) = f(y)$, một đường trong $B$. Khi $p$ là một biến, vế trái không rút gọn về $f(x)$.
3. Đường này có kiểu $\mathrm{refl} \bullet \mathrm{ap}_g(p) = \mathrm{ap}_f(p) \bullet \mathrm{refl}$, tức là $\mathrm{refl} \bullet \mathrm{ap}_f(p) = \mathrm{ap}_f(p)$. Đó là một luật đơn vị bên trái.
:::

::: answer chk:pths-transport

1. Kết quả là $q$, theo quy tắc tính của phép vận chuyển, $\mathrm{transport}^P(\mathrm{refl}_x, u) \equiv u$. Nó khớp với phần 2 của @thm:pths-transport-paths, vì $q \bullet \mathrm{refl}_x \equiv q$.
2. Nó là $\mathrm{transport}^P(p, u) = v$, một đường trong $B$. Kiểu này không bằng $u = v$ theo định nghĩa, nhưng @exr:pths-transport-const cho một đường $c : \mathrm{transport}^P(p, u) = u$, nên hai kiểu tương đương với nhau. Các ánh xạ $t \mapsto c^{-1} \bullet t$ và $t \mapsto c \bullet t$ đi theo hai chiều, và $\mathrm{assoc}$, các luật nghịch đảo và $\mathrm{lu}$ chỉ ra rằng mỗi ánh xạ là nghịch đảo bên trái và cũng là nghịch đảo bên phải của ánh xạ kia.
3. Nó cho $\mathrm{transport}^{z \mapsto z = z}(q, q) = (q^{-1} \bullet q) \bullet q$. Nhờ luật nghịch đảo và $\mathrm{lu}$, vế phải bằng $q$.
:::

::: answer chk:pths-sigma

1. $(\mathrm{refl}_x, \mathrm{refl}_u)$. Định nghĩa cho $(\mathrm{refl}_{\mathrm{pr}_1(x, u)}, \mathrm{refl}_{\mathrm{pr}_2(x, u)})$, và các phép chiếu tính được trên cặp này.
2. Kiểu $(\mathrm{refl})_*(u) = v$, tức là $u = v$ trong $P(0_{\mathbf{2}})$ theo quy tắc của phép vận chuyển.
3. $\lambda v.\, \mathrm{transport}^{z \mapsto C}\bigl(p, f(\mathrm{transport}^P(p^{-1}, v))\bigr)$. Phép vận chuyển ở ngoài diễn ra trong một họ hằng. Nó không tính được khi $p$ là một biến, nhưng @exr:pths-transport-const cho phép bỏ nó đi, sai khác một đường.
:::

::: answer chk:pths-loops

1. $\Omega(f)(\mathrm{refl}_a) \equiv (\mathrm{refl}^{-1} \bullet \mathrm{ap}_f(\mathrm{refl}_a)) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}_b$, ở đây $b \equiv f(a)$.
2. $\mathrm{refl}_p$, theo định nghĩa của phép ghép râu bên phải.
3. Ở đây $q \equiv r \equiv s \equiv \mathrm{refl}_a$ và $\beta \equiv \mathrm{refl}_{\mathrm{refl}_a}$. Khi đó $\alpha \bullet_r \mathrm{refl}_a \equiv \alpha$ và $\mathrm{refl}_a \bullet_l \mathrm{refl} \equiv (\mathrm{refl} \bullet \mathrm{refl}) \bullet \mathrm{refl} \equiv \mathrm{refl}$, vì $\mathrm{lu}_{\mathrm{refl}} \equiv \mathrm{refl}$. Vậy $\alpha \star \mathrm{refl} \equiv \alpha \bullet \mathrm{refl} \equiv \alpha$.
:::

::: answer chk:pths-codes

1. $\mathrm{encode}(\mathrm{inl}(a_0), \mathrm{refl}) \equiv \mathrm{transport}^{\mathrm{code}}(\mathrm{refl}, c_0) \equiv c_0 \equiv \mathrm{refl}_{a_0}$, theo quy tắc tính của phép vận chuyển.
2. $\mathrm{code}(4, 2) \equiv \mathrm{code}(3, 1) \equiv \mathrm{code}(2, 0) \equiv \mathbf{0}$, dùng dòng cuối của định nghĩa hai lần rồi dùng dòng cho $\mathrm{code}(\mathrm{succ}(m), 0)$.
3. Bổ đề có một điểm gốc $a_0$ và một họ trên $A$. Với $\mathbb{N}$, điểm gốc là $m$, nên bổ đề được áp dụng một lần cho mỗi $m$, với họ $\mathrm{code}(m, -)$ và tâm $r(m)$.
:::

::: answer chk:pths-groupoid-models

1. Hai: các phần tử chuyển $2$ thành $3$ là $(2\,3)$ và $(1\,2\,3)$.
2. Một thành phần, vì tác động này bắc cầu. Nhóm con ổn định của $0$ là $\{0\}$, nên có một mũi tên từ $0$ tới $0$.
3. Mô hình đọc $x = y$ như tập các mũi tên từ $x$ tới $y$, và ở phía trên tập đó chỉ có các mũi tên đồng nhất. Vậy $\ell = \ell$ có đúng một phần tử, là mũi tên đồng nhất của $\ell$.
:::

## Bài tập

::: solution exr:pths-left-unit
Ta chứng minh $\mathrm{refl}_x \bullet p = p$ cho mọi $y$ và $p : x = y$. Theo quy nạp đường có gốc theo $p$, ta lấy $y \equiv x$ và $p \equiv \mathrm{refl}_x$. Khi đó mục tiêu là $\mathrm{refl}_x \bullet \mathrm{refl}_x = \mathrm{refl}_x$, và vế trái của nó rút gọn về $\mathrm{refl}_x$ theo quy tắc $q \bullet \mathrm{refl} \equiv q$. Vậy $\mathrm{refl}_{\mathrm{refl}_x}$ chứng minh trường hợp cơ sở, và đường thu được là $\mathrm{lu}_p$.

Cũng theo quy tắc đó, $p \bullet \mathrm{refl}_y \equiv p$, nên $\mathrm{refl}_x \bullet (p \bullet \mathrm{refl}_y) \equiv \mathrm{refl}_x \bullet p$ theo định nghĩa, rồi $\mathrm{lu}_p$ cho một đường tới $p$. Ngoài ra $(\mathrm{refl}_x \bullet p) \bullet \mathrm{refl}_y \equiv \mathrm{refl}_x \bullet p$ theo định nghĩa, nên $\mathrm{refl}$ là đường thứ hai. Quy tắc chỉ tác dụng lên đường thứ hai của phép nối.
:::

::: solution exr:pths-inverse-concat
Ta chứng minh phát biểu cho mọi $z$ và $q : y = z$. Theo quy nạp đường có gốc theo $q$, ta lấy $q \equiv \mathrm{refl}_y$. Vế trái là $(p \bullet \mathrm{refl})^{-1} \equiv p^{-1}$. Vế phải là $\mathrm{refl}^{-1} \bullet p^{-1} \equiv \mathrm{refl} \bullet p^{-1}$. Vậy $\mathrm{lu}_{p^{-1}}^{-1} : p^{-1} = \mathrm{refl} \bullet p^{-1}$ chứng minh trường hợp cơ sở, và $\mathrm{lu}$ là đường hiệu chỉnh. Quy nạp theo $p$ ít có ích hơn, vì $\mathrm{refl} \bullet q$ bị kẹt.
:::

::: solution exr:pths-ap-const
Theo quy nạp đường có gốc theo $p$, ta lấy $p \equiv \mathrm{refl}_x$. Khi đó $\mathrm{ap}_{c_b}(\mathrm{refl}_x) \equiv \mathrm{refl}_{c_b(x)} \equiv \mathrm{refl}_b$, và $\mathrm{refl}$ chứng minh mục tiêu. Khi $p$ là một biến, hạng thức $\mathrm{ap}_{c_b}(p)$ bị kẹt, vì $\mathrm{ap}$ được định nghĩa bằng quy nạp đường và hàm khử chỉ tính được trên $\mathrm{refl}$. Vậy đường này không phải là một đẳng thức phán đoán.
:::

::: solution exr:pths-transport-const

1. Theo quy nạp đường có gốc theo $p$, ta lấy $p \equiv \mathrm{refl}_x$. Khi đó $\mathrm{transport}^P(\mathrm{refl}, b) \equiv b$, và ta đặt $c_{\mathrm{refl}}(b) := \mathrm{refl}_b$.
2. Theo quy nạp đường có gốc theo $p$, ta lấy $p \equiv \mathrm{refl}_x$. Vế trái là $\mathrm{apd}_f(\mathrm{refl}) \equiv \mathrm{refl}_{f(x)}$. Vế phải là $c_{\mathrm{refl}}(f(x)) \bullet \mathrm{ap}_f(\mathrm{refl}) \equiv \mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$. Vậy $\mathrm{refl}$ chứng minh mục tiêu.
:::

::: solution exr:pths-product
Ta chứng minh khẳng định cho mọi $w, w' : A \times B$, với hai nhân tử là $\mathrm{pr}_1(w) = \mathrm{pr}_1(w')$ và $\mathrm{pr}_2(w) = \mathrm{pr}_2(w')$. Với các cặp, các phép chiếu tính được và cho đúng các kiểu của bài tập.

1. Ánh xạ $E(e) := (\mathrm{ap}_{\mathrm{pr}_1}(e), \mathrm{ap}_{\mathrm{pr}_2}(e))$.
2. Ánh xạ $D$. Nhờ hàm khử của $\Sigma$ áp dụng cho $w$, $w'$ và đối số, ta có thể lấy $w \equiv (a, b)$, $w' \equiv (a', b')$ và cặp $(s, t)$ với $s : a = a'$ và $t : b = b'$. Theo quy nạp đường có gốc theo $s$ rồi theo $t$, ta lấy $s \equiv \mathrm{refl}_a$ và $t \equiv \mathrm{refl}_b$. Ta đặt $D(\mathrm{refl}_a, \mathrm{refl}_b) := \mathrm{refl}_{(a, b)}$.
3. $D(E(e)) = e$. Theo quy nạp đường có gốc theo $e$, ta lấy $e \equiv \mathrm{refl}_w$. Nhờ hàm khử của $\Sigma$ áp dụng cho $w$, ta lấy $w \equiv (a, b)$. Khi đó $E(\mathrm{refl}) \equiv (\mathrm{refl}_a, \mathrm{refl}_b)$, và $D$ của cặp này là $\mathrm{refl}_{(a, b)}$. Vậy $\mathrm{refl}$ chứng minh phần này.
4. $E(D(s, t)) = (s, t)$. Với các phép quy về như ở bước 2, $D(\mathrm{refl}, \mathrm{refl}) \equiv \mathrm{refl}$ và $E(\mathrm{refl}) \equiv (\mathrm{refl}, \mathrm{refl})$. Vậy $\mathrm{refl}$ chứng minh phần này.

Do đó $D$ vừa là nghịch đảo bên trái vừa là nghịch đảo bên phải của $E$, với các họ đường của bước 3 và bước 4. Đó là dữ liệu của @def:idty-equivalence.
:::

::: solution exr:pths-transport-fixed-end
Bằng quy nạp: ta chứng minh khẳng định cho mọi $y$ và $p : x = y$, và lấy $p \equiv \mathrm{refl}_x$. Vế trái là $u$. Vế phải là $\mathrm{refl}^{-1} \bullet u \equiv \mathrm{refl} \bullet u$. Vậy $\mathrm{lu}_u^{-1}$ chứng minh khẳng định.

Từ phần 1: lấy $g := c_b$, ánh xạ hằng với giá trị $b$. Họ $z \mapsto f(z) = c_b(z)$ là $z \mapsto f(z) = b$, vì $c_b(z) \equiv b$ ở bên trong dấu $\lambda$. Phần 1 cho một đường từ kết quả vận chuyển tới $(\mathrm{ap}_f(p)^{-1} \bullet u) \bullet \mathrm{ap}_{c_b}(p)$. Gọi $\kappa : \mathrm{ap}_{c_b}(p) = \mathrm{refl}_b$ là đường của @exr:pths-ap-const. Ánh xạ $t \mapsto (\mathrm{ap}_f(p)^{-1} \bullet u) \bullet t$ chuyển $\kappa$ thành một đường tới $(\mathrm{ap}_f(p)^{-1} \bullet u) \bullet \mathrm{refl} \equiv \mathrm{ap}_f(p)^{-1} \bullet u$. Hợp thành của hai đường này là đường cần tìm.
:::

::: solution exr:pths-transport-function-value
Bằng quy nạp: lấy $p \equiv \mathrm{refl}_x$. Khi đó $F \equiv f$ và $p_*(u) \equiv u$, nên cả hai vế đều là $f(u)$, và $\mathrm{refl}$ chứng minh khẳng định.

Từ mệnh đề: gọi $h$ là đường $F = \lambda v.\, p_*(f((p^{-1})_*(v)))$ của mệnh đề đó. Ánh xạ $k \mapsto k(p_*(u))$ chuyển $h$ thành một đường $F(p_*(u)) = p_*(f((p^{-1})_*(p_*(u))))$, theo quy tắc $\beta$. Phần 2 của @prop:pths-transport-laws cho $(p^{-1})_*(p_*(u)) = u$, và ánh xạ $t \mapsto p_*(f(t))$ chuyển đường này thành một đường tới $p_*(f(u))$. Hợp thành của hai đường này là đường cần tìm.
:::

::: solution exr:pths-over-concat
Gọi $\tau : (p \bullet q)_*(u) = q_*(p_*(u))$ là đường của phần 1 trong @prop:pths-transport-laws. Khi đó
$$\bigl(\tau \bullet \mathrm{ap}_{q_*}(\alpha)\bigr) \bullet \beta : (p \bullet q)_*(u) = w,$$
vì $\mathrm{ap}_{q_*}(\alpha) : q_*(p_*(u)) = q_*(v)$ và $\beta : q_*(v) = w$. Khi $p \equiv q \equiv \mathrm{refl}_x$, chứng minh của phần 1 cho $\tau \equiv \mathrm{refl}$, và $q_* \equiv \lambda t.\, t \equiv \mathrm{id}$. Vậy phần tử này là $(\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\alpha)) \bullet \beta$, một đường $u = w$. Nó bằng $\alpha \bullet \beta$ nhờ $\mathrm{lu}$ và @prop:pths-ap-laws phần 4.
:::

::: solution exr:pths-loop-product
Lấy $a' := a$ và $b' := b$ trong @exr:pths-product. Ánh xạ $E$ ở đó là một tương đương $((a, b) = (a, b)) \simeq (a = a) \times (b = b)$. Khi đó $E(\mathrm{refl}_{(a, b)}) \equiv (\mathrm{ap}_{\mathrm{pr}_1}(\mathrm{refl}), \mathrm{ap}_{\mathrm{pr}_2}(\mathrm{refl})) \equiv (\mathrm{refl}_a, \mathrm{refl}_b)$. Với các vòng $e$ và $e'$, phần 1 của @prop:pths-ap-laws cho một đường $\mathrm{ap}_{\mathrm{pr}_i}(e \bullet e') = \mathrm{ap}_{\mathrm{pr}_i}(e) \bullet \mathrm{ap}_{\mathrm{pr}_i}(e')$ với $i = 1, 2$. Ánh xạ $D$ của @exr:pths-product, áp dụng cho tích $(a = a) \times (b = b)$, biến hai đường này thành một đường giữa hai cặp.
:::

::: solution exr:pths-list-codes

1. Họ mã là $\mathrm{code}$, được định nghĩa bằng đệ quy theo danh sách thứ nhất rồi theo danh sách thứ hai.
2. Tâm $r(l) : \mathrm{code}(l, l)$ được định nghĩa bằng đệ quy theo $l$: $r(\mathrm{nil}) := \star$ và $r(\mathrm{cons}(a, l)) := (\mathrm{refl}_a, r(l))$.
3. Định nghĩa $\mathrm{decode}(l, l', c) : l = l'$ bằng quy nạp theo $l$ rồi theo $l'$. Với hai danh sách rỗng, lấy $\mathrm{refl}_{\mathrm{nil}}$. Trong các trường hợp hỗn hợp, $c : \mathbf{0}$. Với $\mathrm{cons}(a, l)$ và $\mathrm{cons}(a', l')$, viết $c \equiv (e, d)$ nhờ hàm khử của $\Sigma$, và lấy $e \equiv \mathrm{refl}_a$ nhờ quy nạp đường có gốc. Sau đó đặt $\mathrm{decode} := \mathrm{ap}_{\mathrm{cons}(a, -)}(\mathrm{decode}(l, l', d))$.
4. (E1) là $\mathrm{decode}(l, l, r(l)) = \mathrm{refl}_l$, được chứng minh bằng quy nạp theo $l$. Với $\mathrm{nil}$, nó là $\mathrm{refl}$. Với $\mathrm{cons}(a, l)$, vế trái là $\mathrm{ap}_{\mathrm{cons}(a, -)}(\mathrm{decode}(l, l, r(l)))$, và $\mathrm{ap}$ của $\mathrm{ap}_{\mathrm{cons}(a, -)}$ áp dụng cho giả thiết quy nạp kết thúc tại $\mathrm{refl}$.
5. (E2) là $\mathrm{encode}_l(l', \mathrm{decode}(l, l', c)) = c$, được chứng minh bằng quy nạp theo $l$ cho mọi $l'$ và $c$, rồi theo $l'$. Với hai danh sách rỗng, lấy $c \equiv \star$, và cả hai vế đều là $\star$. Các trường hợp hỗn hợp dùng hàm khử của $\mathbf{0}$. Với hai danh sách $\mathrm{cons}(a, l)$ và $\mathrm{cons}(a, l')$ cùng $c \equiv (\mathrm{refl}_a, d)$, viết $q := \mathrm{decode}(l, l', d)$. Phần 3 của @prop:pths-transport-laws với $f := \mathrm{cons}(a, -)$ biến vế trái thành một phép vận chuyển dọc theo $q$ trong họ $z \mapsto (a = a) \times \mathrm{code}(l, z)$. Một phép vận chuyển trong $z \mapsto C \times Q(z)$ chuyển $(c', w)$ thành $(c', q_*(w))$, sai khác một đường, và điều này được chứng minh bằng quy nạp theo $q$. Vậy vế trái bằng $(\mathrm{refl}_a, \mathrm{encode}_l(l', q))$, và giả thiết quy nạp cho $(\mathrm{refl}_a, d)$.
6. @lem:pths-encode-decode cho $(l = l') \simeq \mathrm{code}(l, l')$. Vì $\mathrm{code}(\mathrm{nil}, \mathrm{cons}(a, l)) \equiv \mathbf{0}$, một đường $\mathrm{nil} = \mathrm{cons}(a, l)$ cho một phần tử của $\mathbf{0}$.
:::

::: solution exr:pths-omega2-map

1. $\Omega(f)(q) \equiv (\mathrm{refl}^{-1} \bullet \mathrm{ap}_f(q)) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet \mathrm{ap}_f(q)$, và $\mathrm{lu}_{\mathrm{ap}_f(q)}$ là đường cần tìm.
2. Ta chứng minh khẳng định cho mọi $b$ và $f_0 : f(a) = b$. Theo quy nạp đường có gốc theo $f_0$, ta lấy $b \equiv f(a)$ và $f_0 \equiv \mathrm{refl}$. Khi đó vế trái là $\mathrm{refl} \bullet \mathrm{ap}_f(q \bullet q')$. Nó bằng $\mathrm{ap}_f(q \bullet q')$ nhờ $\mathrm{lu}$, rồi bằng $\mathrm{ap}_f(q) \bullet \mathrm{ap}_f(q')$ nhờ @prop:pths-ap-laws phần 1, rồi bằng $(\mathrm{refl} \bullet \mathrm{ap}_f(q)) \bullet (\mathrm{refl} \bullet \mathrm{ap}_f(q'))$ nhờ $\mathrm{lu}^{-1}$ trong mỗi nhân tử, và đó là vế phải.
3. Ánh xạ bảo toàn điểm gốc $\Omega(f)$ có thành phần thứ hai là $\varphi : f_0^{-1} \bullet f_0 = \mathrm{refl}_b$. Vậy $\Omega^2(f)(\alpha) := (\varphi^{-1} \bullet \mathrm{ap}_{\Omega(f)}(\alpha)) \bullet \varphi$ với $\alpha : \mathrm{refl}_a = \mathrm{refl}_a$. Phần 2 đúng cho mọi ánh xạ bảo toàn điểm gốc, nên nó đúng cho ánh xạ bảo toàn điểm gốc $(\Omega(f), \varphi) : \Omega(A, a) \to \Omega(B, b)$. Với ánh xạ này, nó nói rằng $\Omega(\Omega(f))(\alpha \bullet \alpha') = \Omega(\Omega(f))(\alpha) \bullet \Omega(\Omega(f))(\alpha')$, và đó là khẳng định cần chứng minh.
:::

::: solution exr:pths-interchange
Kế hoạch: bốn lần quy nạp theo các 2-đường đưa khẳng định về một phát biểu về $\mathrm{refl}_p \star \mathrm{refl}_r$. Ta phát biểu nó cho mọi đường $p$ và $r$ có đầu mút tự do, và hai lần quy nạp nữa làm cho nó tính được.

Theo quy nạp đường có gốc theo $\alpha'$, ta lấy $q' \equiv q$ và $\alpha' \equiv \mathrm{refl}_q$, và theo $\beta'$, ta lấy $s' \equiv s$ và $\beta' \equiv \mathrm{refl}_s$. Theo quy nạp đường có gốc theo $\alpha$, ta lấy $q \equiv p$ và $\alpha \equiv \mathrm{refl}_p$, và theo $\beta$, ta lấy $s \equiv r$ và $\beta \equiv \mathrm{refl}_r$. Vì $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$, mục tiêu là $\omega = \omega \bullet \omega$ với $\omega := \mathrm{refl}_p \star \mathrm{refl}_r$, tức là
$$\omega \equiv (\mathrm{refl}_p \bullet_r r) \bullet (p \bullet_l \mathrm{refl}_r).$$
Hạng thức $\omega$ bị kẹt khi $p$ và $r$ là các biến. Vì vậy ta chứng minh mục tiêu cho mọi $b$, $c$, $p : a = b$ và $r : b = c$. Đó là dạng tổng quát. Theo quy nạp đường có gốc theo $r$, ta lấy $r \equiv \mathrm{refl}_b$, và khi đó $\mathrm{refl}_p \bullet_r \mathrm{refl}_b \equiv \mathrm{refl}_p$. Theo quy nạp đường có gốc theo $p$, ta lấy $p \equiv \mathrm{refl}_a$, và khi đó $\mathrm{refl}_a \bullet_l \mathrm{refl}_{\mathrm{refl}_a} \equiv (\mathrm{lu}_{\mathrm{refl}} \bullet \mathrm{refl}) \bullet \mathrm{lu}_{\mathrm{refl}}^{-1} \equiv \mathrm{refl}$. Vậy $\omega \equiv \mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$, cả hai vế của mục tiêu đều là $\mathrm{refl}$, và $\mathrm{refl}$ chứng minh mục tiêu.

Thứ tự của các lần quy nạp có ý nghĩa: $\alpha'$ đứng trước $\alpha$, vì kiểu của $\alpha'$ nhắc tới $q$, và $r$ đứng trước $p$, vì kiểu của $r$ nhắc tới $b$.
:::

::: solution exr:pths-centralizers
Nhóm vòng tại $x$ là $\{g : g x g^{-1} = x\} = \{g : g x = x g\}$, tức là tâm hóa tử $C_G(x)$, theo @prop:pths-action-groupoid phần 3. Các thành phần là các quỹ đạo, ở đây là các lớp liên hợp. Với $S_3$, các nhóm vòng là $S_3$ tại $e$, $\{e, (1\,2)\}$ tại $(1\,2)$ và tương tự tại các chuyển vị khác, và $\{e, (1\,2\,3), (1\,3\,2)\}$ tại cả hai chu trình độ dài 3, với $6$, $2$ và $3$ phần tử. Phần 4 với $X = G$ cho tổng $|G| / |G| = 1$. Với $S_4$, các tâm hóa tử có cấp $24 / 1 = 24$, $24 / 6 = 4$, $24 / 3 = 8$, $24 / 8 = 3$ và $24 / 6 = 4$. Tổng là $\frac{1}{24} + \frac{1}{4} + \frac{1}{8} + \frac{1}{3} + \frac{1}{4} = \frac{1 + 6 + 3 + 8 + 6}{24} = 1$. Phép kiểm thử TestMassFormula kiểm tra cũng tổng này cho $S_n$ với $n \le 4$.
:::

::: solution exr:pths-interchange-count
Theo @prop:pths-eckmann-hilton-sets, mỗi cặp có $e = e'$ và $\ast = \circ$, và phép toán đó có tính giao hoán và tính kết hợp. Ngược lại, một phép toán giao hoán, kết hợp và có đơn vị thì thỏa mãn $(ab)(cd) = (ac)(bd)$, nên nó cho một cặp $(\ast, \ast)$. Vậy số cặp là số cấu trúc vị nhóm giao hoán trên tập đó.

Với $n = 1$ có một cấu trúc. Với $n = 2$, chọn đơn vị $e$ theo hai cách, và gọi phần tử kia là $a$. Khi đó chỉ có $a a$ còn tự do, với giá trị $e$ hoặc $a$. Cả hai lựa chọn đều có tính kết hợp và giao hoán: lựa chọn thứ nhất là nhóm cấp 2, lựa chọn thứ hai là $\{1, 0\}$ với phép nhân. Vậy số cặp là $2 \cdot 2 = 4$.

Chương trình chạy qua mọi phép toán có đơn vị, tất cả là $n \cdot n^{(n-1)^2}$ phép toán, và kiểm tra luật hoán đổi trên mọi cặp.

```go file=examples/F11/groupoids/groupoids.go region=interchange
// Interchange reports whether (a ∘ b) ∗ (c ∘ d) = (a ∗ c) ∘ (b ∗ d) for all a, b, c, d, with ∗ = star and
// ∘ = circ. The units of the two operations may differ.
func Interchange(star, circ Op) bool {
    n := len(star)
    for a := 0; a < n; a++ {
        for b := 0; b < n; b++ {
            for c := 0; c < n; c++ {
                for d := 0; d < n; d++ {
                    if star[circ[a][b]][circ[c][d]] != circ[star[a][c]][star[b][d]] {
                        return false
                    }
                }
            }
        }
    }
    return true
}

// InterchangePairs returns all pairs (star, circ) of operations with units on {0, ..., n-1} that satisfy the
// interchange law.
func InterchangePairs(n int) [][2]Op {
    ops := UnitalOps(n)
    var out [][2]Op
    for _, star := range ops {
        for _, circ := range ops {
            if Interchange(star, circ) {
                out = append(out, [2]Op{star, circ})
            }
        }
    }
    return out
}
```

Nó tìm thấy $1$, $4$ và $27$ cặp với $n = 1, 2, 3$, trong số $1$, $16$ và $243^2$ cặp phép toán có đơn vị. Phép kiểm thử của nó kiểm tra rằng trong mỗi cặp, các đơn vị trùng nhau, các phép toán trùng nhau, và phép toán đó có tính giao hoán và tính kết hợp. Với $n = 3$, đơn vị có thể là phần tử bất kỳ trong ba phần tử, và một hoán vị của tập đưa lựa chọn này thành lựa chọn khác, nên mỗi đơn vị có $27 / 3 = 9$ cấu trúc.
:::

::: solution exr:pths-pentagon-one
Gọi $\iota : \mathrm{ap}_{\mathrm{id}}(e) = e$ là đường của @prop:pths-ap-laws phần 4, và đặt $\mu := \mathrm{lu}_{\mathrm{ap}_{\mathrm{id}}(e)} : \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(e) = \mathrm{ap}_{\mathrm{id}}(e)$. Khi đó $\iota^{-1} \bullet \mu^{-1} : e = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(e)$ chứng minh mục tiêu. Cùng với các phép tính trong chứng minh của @prop:pths-pentagon, điều này cho luật ngũ giác với $s \equiv \mathrm{refl}$, và do đó với mọi $s$ nhờ phép quy nạp theo $s$.

Quy nạp đường có gốc (@thm:mltt-based-induction) chứng minh các phát biểu có dạng $\prod_{z : A} \prod_{s : y = z} C(z, s)$. Luật ngũ giác cho một $s$ cố định không có dạng này, vì đầu cuối $z$ của $s$ đã cố định. Vì vậy ta phát biểu luật ngũ giác cho mọi $z$ và $s$, với $p$, $q$ và $r$ cố định. Động cơ này đúng kiểu, vì các kiểu của $p$, $q$ và $r$ không nhắc tới $z$.
:::

::: solution exr:pths-lean-eckmann-hilton
`EckmannHilton.mul_comm` nhận hai giả thiết về đơn vị và luật hoán đổi, và cho `Std.Commutative m₂`. Trường `comm` của nó là phát biểu cho mọi `a` và `b`.

```lean
import Mathlib.GroupTheory.EckmannHilton

example {X : Type} (m₁ m₂ : X → X → X) (e₁ e₂ : X)
    (h₁ : EckmannHilton.IsUnital m₁ e₁) (h₂ : EckmannHilton.IsUnital m₂ e₂)
    (distrib : ∀ a b c d, m₁ (m₂ a b) (m₂ c d) = m₂ (m₁ a c) (m₁ b d)) :
    ∀ a b, m₂ a b = m₂ b a := by
  intro a b
  exact (EckmannHilton.mul_comm h₁ h₂ distrib).comm a b
```

Mỗi đơn vị chỉ cần `IsUnital` cho phép toán của chính nó: $e_1$ là một đơn vị bên trái và bên phải của $m_1$, và $e_2$ là một đơn vị bên trái và bên phải của $m_2$. Không giả thiết nào liên hệ hai đơn vị với nhau. Đẳng thức $e_1 = e_2$ là một hệ quả, `EckmannHilton.one`, và nó ứng với bước đầu trong chứng minh của @prop:pths-eckmann-hilton-sets. Mệnh đề đó đòi hỏi một tập hợp, còn Lean không cần giả thiết như vậy: đẳng thức của nó là một mệnh đề có tính không phân biệt chứng minh, nên trong Lean mọi kiểu đều xử sự như một tập hợp.
:::
