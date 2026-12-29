---
title: "Các đường trong kiểu tổng và trong ℕ, tính bằng mã"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/07-pths-codes.md
source_hash: "22964df2"
translator: agent
reviewed_by: ""
---

Quy nạp đường cho phép ta sử dụng một đường, nhưng nó không cho biết có những đường nào. Một họ vào một vũ trụ có thể chỉ ra rằng một kiểu đường là rỗng, như trong @prop:mltt-true-false. Ta muốn nhiều hơn thế: một mô tả đầy đủ của kiểu đường. Cách làm là đoán trước kiểu đồng nhất, dưới dạng một họ các “mã” được định nghĩa bằng đệ quy, rồi chứng minh rằng điều đã đoán là đúng. Mục này trình bày phương pháp theo một thứ tự các bước cố định. Các Chương 7, 8 và 10 dùng cùng những bước đó cho các phép chặt cụt, đường tròn và các mặt cầu.

## Phương pháp

::: definition def:pths-codes (Mã và phương pháp mã hóa và giải mã) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $A$ là một kiểu và $a_0 : A$. Một họ mã tại $a_0$ gồm

1. một họ $\mathrm{code} : A \to \mathcal{U}$,
2. một tâm $c_0 : \mathrm{code}(a_0)$,
3. một ánh xạ $\mathrm{decode} : \prod_{x : A} \bigl(\mathrm{code}(x) \to (a_0 = x)\bigr)$.

Ánh xạ mã hóa là $\mathrm{encode}(x, p) := \mathrm{transport}^{\mathrm{code}}(p, c_0)$, với $x : A$ và $p : a_0 = x$. **Phương pháp mã hóa và giải mã** (encode-decode method) chứng minh hai điều kiện

- (E1) một đường $\mathrm{decode}(a_0, c_0) = \mathrm{refl}_{a_0}$,
- (E2) một đường $\mathrm{encode}(x, \mathrm{decode}(x, c)) = c$ với mọi $x : A$ và $c : \mathrm{code}(x)$,

rồi kết luận bằng @lem:pths-encode-decode.
:::

Ta chọn họ mã, tâm và $\mathrm{decode}$. Khi đó phép vận chuyển xác định $\mathrm{encode}$.

::: lemma lem:pths-encode-decode (Mã hóa và giải mã là nghịch đảo của nhau) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Với một họ mã tại $a_0$ thỏa mãn (E1) và (E2) và với mỗi $x : A$, ánh xạ $\mathrm{encode}(x, -) : (a_0 = x) \to \mathrm{code}(x)$ là một tương đương, trong đó $\mathrm{decode}(x, -)$ là nghịch đảo bên trái và cũng là nghịch đảo bên phải.
:::

::: proof
Thứ nhất, $\mathrm{decode}(x, \mathrm{encode}(x, p)) = p$ với mọi $x$ và $p : a_0 = x$. Theo quy nạp đường có gốc theo $p$, ta có thể lấy $x \equiv a_0$ và $p \equiv \mathrm{refl}_{a_0}$. Khi đó $\mathrm{encode}(a_0, \mathrm{refl}) \equiv c_0$ theo quy tắc của phép vận chuyển, và mục tiêu là $\mathrm{decode}(a_0, c_0) = \mathrm{refl}_{a_0}$. Đó là (E1). Thứ hai, (E2) nói rằng $\mathrm{decode}(x, -)$ là một nghịch đảo bên phải. Vậy $\mathrm{decode}(x, -)$ vừa là nghịch đảo bên trái vừa là nghịch đảo bên phải, và đó là dữ liệu của @def:idty-equivalence.
:::

Chứng minh của bổ đề chỉ dùng quy nạp đường theo $p$, nên trong mỗi lần áp dụng, phần việc thật sự nằm ở (E1) và (E2). Trong mỗi áp dụng dưới đây, ta đi theo cùng sáu bước.

1. Định nghĩa $\mathrm{code}$ bằng đệ quy theo $x$, với đích là một vũ trụ (@sec:mltt-universes).
2. Chọn $c_0$.
3. Định nghĩa $\mathrm{decode}$ bằng quy nạp theo $x$, và trong mỗi trường hợp thì quy nạp theo $c$ khi $c$ nằm trong một kiểu quy nạp.
4. Chứng minh (E1). Thường thì nó đúng nhờ $\mathrm{refl}$.
5. Chứng minh (E2) bằng quy nạp theo $x$ và theo $c$. Ở đây các luật của phép vận chuyển (@prop:pths-transport-laws) cho phép tính $\mathrm{encode}$.
6. Đọc ra kiểu đồng nhất từ @lem:pths-encode-decode.

## Các đường trong một kiểu tổng

::: theorem thm:pths-coproduct (Các đường trong một kiểu tổng) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $A, B : \mathcal{U}$ và $a_0 : A$. Với $a : A$ và $b : B$,
$$\bigl(\mathrm{inl}(a_0) = \mathrm{inl}(a)\bigr) \simeq (a_0 = a), \qquad \bigl(\mathrm{inl}(a_0) = \mathrm{inr}(b)\bigr) \simeq \mathbf{0}.$$
Tương tự, với $b_0 : B$ ta có $(\mathrm{inr}(b_0) = \mathrm{inr}(b)) \simeq (b_0 = b)$ và $(\mathrm{inr}(b_0) = \mathrm{inl}(a)) \simeq \mathbf{0}$.
:::

::: proof
Ta đi theo sáu bước, với $A + B$ thay cho $A$ và $\mathrm{inl}(a_0)$ làm điểm gốc.

1. Định nghĩa $\mathrm{code} : A + B \to \mathcal{U}$ bằng đệ quy theo kiểu tổng (@sec:mltt-data): $\mathrm{code}(\mathrm{inl}(a)) := (a_0 = a)$ và $\mathrm{code}(\mathrm{inr}(b)) := \mathbf{0}$. Cả hai giá trị nằm trong $\mathcal{U}$, vì $A : \mathcal{U}$.
2. Tâm là $c_0 := \mathrm{refl}_{a_0} : \mathrm{code}(\mathrm{inl}(a_0))$.
3. Định nghĩa $\mathrm{decode}$ bằng quy nạp theo $x : A + B$. Khi $x \equiv \mathrm{inl}(a)$ và $c : a_0 = a$, đặt $\mathrm{decode}(\mathrm{inl}(a), c) := \mathrm{ap}_{\mathrm{inl}}(c)$. Khi $x \equiv \mathrm{inr}(b)$, ta có $c : \mathbf{0}$, và hàm khử của $\mathbf{0}$ cho một phần tử của kiểu bất kỳ.
4. (E1) đúng nhờ $\mathrm{refl}$: $\mathrm{decode}(\mathrm{inl}(a_0), \mathrm{refl}_{a_0}) \equiv \mathrm{ap}_{\mathrm{inl}}(\mathrm{refl}) \equiv \mathrm{refl}$.
5. Với (E2), ta dùng quy nạp theo $x$. Khi $x \equiv \mathrm{inl}(a)$ và $c : a_0 = a$, quy nạp đường có gốc theo $c$ cho phép ta lấy $c \equiv \mathrm{refl}_{a_0}$. Khi đó $\mathrm{encode}(\mathrm{inl}(a_0), \mathrm{decode}(\mathrm{inl}(a_0), \mathrm{refl})) \equiv \mathrm{encode}(\mathrm{inl}(a_0), \mathrm{refl}) \equiv \mathrm{refl}$, nên $\mathrm{refl}$ chứng minh trường hợp này. Khi $x \equiv \mathrm{inr}(b)$, mã $c$ nằm trong $\mathbf{0}$, và hàm khử của $\mathbf{0}$ chứng minh mục tiêu.
6. @lem:pths-encode-decode cho $(\mathrm{inl}(a_0) = x) \simeq \mathrm{code}(x)$, và hai trường hợp của $x$ là hai khẳng định cần chứng minh.

Các phát biểu cho $\mathrm{inr}(b_0)$ suy ra bằng cùng những bước đó, với vai trò của $\mathrm{inl}$ và $\mathrm{inr}$ đổi cho nhau.
:::

Theo @thm:pths-coproduct, $\mathrm{inl}(a) \ne \mathrm{inr}(b)$, và $\mathrm{ap}_{\mathrm{inl}}$ là một tương đương $(a_0 = a) \simeq (\mathrm{inl}(a_0) = \mathrm{inl}(a))$: nó chính là $\mathrm{decode}$, và $\mathrm{encode}$ là nghịch đảo bên trái và cũng là nghịch đảo bên phải của nó, với hai đường trong chứng minh của @lem:pths-encode-decode.

## Các đường trong kiểu các số tự nhiên

Với $\mathbb{N}$, điểm gốc thay đổi, nên ta định nghĩa mã cho mọi cặp cùng một lúc.

::: proposition prop:pths-nat-codes (Mã cho các số tự nhiên) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Định nghĩa $\mathrm{code} : \mathbb{N} \to \mathbb{N} \to \mathcal{U}$ bằng đệ quy theo cả hai đối số:
$$\mathrm{code}(0, 0) := \mathbf{1}, \quad \mathrm{code}(\mathrm{succ}(m), 0) := \mathbf{0}, \quad \mathrm{code}(0, \mathrm{succ}(n)) := \mathbf{0},$$
và $\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(n)) := \mathrm{code}(m, n)$. Khi đó $(m = n) \simeq \mathrm{code}(m, n)$ với mọi $m, n : \mathbb{N}$. Nói riêng, $(\mathrm{succ}(m) = \mathrm{succ}(n)) \simeq (m = n)$ và $(0 = \mathrm{succ}(n)) \simeq \mathbf{0}$.
:::

::: proof
Cố định $m$. Ta áp dụng phương pháp tại $a_0 := m$ với họ $\mathrm{code}(m, -)$, và viết $\mathrm{encode}_m(n, p) := \mathrm{transport}^{\mathrm{code}(m, -)}(p, r(m))$.

1. Họ mã là $\mathrm{code}(m, -)$, đã định nghĩa ở trên.
2. Tâm $r(m) : \mathrm{code}(m, m)$ được định nghĩa bằng quy nạp theo $m$: $r(0) := \star$ và $r(\mathrm{succ}(m)) := r(m)$. Dòng thứ hai đúng kiểu, vì $\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(m)) \equiv \mathrm{code}(m, m)$.
3. Định nghĩa $\mathrm{decode}(m, n, c) : m = n$ bằng quy nạp theo $m$ rồi theo $n$. Đặt $\mathrm{decode}(0, 0, c) := \mathrm{refl}_0$. Trong hai trường hợp hỗn hợp, $c : \mathbf{0}$, và hàm khử của $\mathbf{0}$ cho một giá trị. Đặt $\mathrm{decode}(\mathrm{succ}(m), \mathrm{succ}(n), c) := \mathrm{ap}_{\mathrm{succ}}(\mathrm{decode}(m, n, c))$.
4. (E1) là một đường $\mathrm{decode}(m, m, r(m)) = \mathrm{refl}_m$, dựng bằng quy nạp theo $m$. Với $0$, cả hai vế đều là $\mathrm{refl}_0$. Với $\mathrm{succ}(m)$, vế trái là $\mathrm{ap}_{\mathrm{succ}}(\mathrm{decode}(m, m, r(m)))$. Giả thiết quy nạp là một đường $h : \mathrm{decode}(m, m, r(m)) = \mathrm{refl}_m$, và $\mathrm{ap}$ của $\mathrm{ap}_{\mathrm{succ}}$ áp dụng cho $h$ kết thúc tại $\mathrm{ap}_{\mathrm{succ}}(\mathrm{refl}_m) \equiv \mathrm{refl}_{\mathrm{succ}(m)}$.
5. (E2) là một đường $\mathrm{encode}_m(n, \mathrm{decode}(m, n, c)) = c$ với mọi $n$ và $c$. Ta chứng minh nó bằng quy nạp theo $m$, với động cơ là phát biểu cho mọi $n$ và $c$, và trong mỗi trường hợp thì quy nạp theo $n$. Với $(0, 0)$, ta có $c : \mathbf{1}$, và nhờ quy nạp trên $\mathbf{1}$ ta lấy $c \equiv \star$. Vế trái là $\mathrm{encode}_0(0, \mathrm{refl}_0) \equiv r(0) \equiv \star$. Trong các trường hợp hỗn hợp, $c : \mathbf{0}$, và hàm khử của $\mathbf{0}$ chứng minh mục tiêu. Với $(\mathrm{succ}(m), \mathrm{succ}(n))$, viết $q := \mathrm{decode}(m, n, c) : m = n$. Khi đó
$$\begin{aligned} \mathrm{encode}_{\mathrm{succ}(m)}(\mathrm{succ}(n), \mathrm{ap}_{\mathrm{succ}}(q)) &\equiv \mathrm{transport}^{\mathrm{code}(\mathrm{succ}(m), -)}(\mathrm{ap}_{\mathrm{succ}}(q), r(m)) \\ &= \mathrm{transport}^{\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(-))}(q, r(m)) \\ &\equiv \mathrm{transport}^{\mathrm{code}(m, -)}(q, r(m)) \equiv \mathrm{encode}_m(n, q). \end{aligned}$$
Bước giữa là phần 3 của @prop:pths-transport-laws với $f := \mathrm{succ}$. Bước tiếp theo đúng vì hai họ trùng nhau theo dòng cuối của định nghĩa $\mathrm{code}$, ở bên trong dấu $\lambda$. Theo giả thiết quy nạp đối với $m$, ta có $\mathrm{encode}_m(n, q) = c$.
6. @lem:pths-encode-decode cho $(m = n) \simeq \mathrm{code}(m, n)$. Với các trường hợp riêng, $\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(n)) \equiv \mathrm{code}(m, n)$ và $\mathrm{code}(0, \mathrm{succ}(n)) \equiv \mathbf{0}$. Với trường hợp riêng thứ nhất, đi từ $\mathrm{succ}(m) = \mathrm{succ}(n)$ tới $\mathrm{code}(m, n)$ bằng $\mathrm{encode}$, rồi tới $m = n$ bằng $\mathrm{decode}$. Ánh xạ theo chiều ngược lại là $\mathrm{encode}$ của $m = n$, tiếp theo là $\mathrm{decode}$ của $\mathrm{succ}(m) = \mathrm{succ}(n)$. Trong cả hai hợp thành, mỗi cặp gồm một $\mathrm{encode}$ và một $\mathrm{decode}$ triệt tiêu nhau sai khác một đường, nên hai ánh xạ là nghịch đảo của nhau.
:::

::: example ex:pths-two-three (Mã cho thấy 2 khác 3)
Mã của cặp $(2, 3)$ được tính trong ba bước: $\mathrm{code}(2, 3) \equiv \mathrm{code}(1, 2) \equiv \mathrm{code}(0, 1) \equiv \mathbf{0}$. Vậy $\mathrm{encode}_2(3, -)$ là một hàm $(2 = 3) \to \mathbf{0}$. Một trình kiểm tra kiểu chấp nhận kiểu này vì đích của nó rút gọn được. Với cặp $(3, 3)$, mã rút gọn về $\mathbf{1}$, nên $3 = 3$ tương đương với $\mathbf{1}$, và mọi đường $3 = 3$ đều bằng $\mathrm{refl}_3$. Với $p : 3 = 3$, ta có $p = \mathrm{decode}(3, 3, \mathrm{encode}_3(3, p))$, mã $\mathrm{encode}_3(3, p)$ là $\star$ sai khác một đường, và $\mathrm{decode}(3, 3, \star) = \mathrm{refl}_3$ theo (E1).
:::

Điều tương tự đúng với mọi $n$, vì $\mathrm{code}(n, n) \simeq \mathbf{1}$, được chứng minh bằng quy nạp theo $n$. Chương 5 chứng minh điều đó cho mọi kiểu có đẳng thức quyết định được.

::: check chk:pths-codes

1. Trong chứng minh của @thm:pths-coproduct, hãy tính $\mathrm{encode}(\mathrm{inl}(a_0), \mathrm{refl}_{\mathrm{inl}(a_0)})$, và nêu tên quy tắc bạn dùng.
2. Tính $\mathrm{code}(4, 2)$ theo từng bước.
3. Vì sao phương pháp cho $\mathbb{N}$ cố định $m$ trước khi dùng @lem:pths-encode-decode?
:::
