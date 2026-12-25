---
title: Lời giải
source: content/F14-monoidal-categories/08-coends-day-convolution/solutions.md
source_hash: "c4d1a549"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cody-opening
1. Bốn. Bây giờ $(x g, y) \sim (x, y)$, nên một lớp là một quỹ đạo của $X$ cùng với một phần tử của $Y$, và có $2 \cdot 2$ lớp như thế.
2. Ta có $(x, h) \sim (x h, 1)$, nên mỗi lớp chứa một cặp như cặp thứ hai này. Ánh xạ $(x, h) \mapsto x h$ là hằng trên các lớp, nên $(x, 1) \sim (x', 1)$ cho $x = x'$.
3. Không phần tử nào. Kết quả là hợp rời của các tập $W(c) \times F(c)$.
:::

::: answer chk:cody-ends
1. Tích và đối tích của các vật $T(c, c)$. Không có điều kiện nào.
2. Hàm tử $T$ là một tập $S$ với một tác động trái và một tác động phải của $G$ giao hoán với nhau. Hai ánh xạ $S \to \prod_{g \in G} S$ là $s \mapsto (g s)_g$ và $s \mapsto (s g)_g$. Mút là tập gồm mọi $s$ sao cho $g s = s g$ với mọi $g$.
3. Ở câu nói rằng một cấu xạ đi tới $S(b, b')$ được xác định bởi các hợp thành của nó với các $w_a^{b, b'}$. Nhờ đó ta thấy $u$ là một nêm.
:::

::: answer chk:cody-co-yoneda
1. Không có cấu xạ $1 \to 0$, nên các cặp là $(1, p)$, $(1, q)$ và $(1, r)$, và không có gì được đồng nhất. Đối mút là $F(0)$.
2. Cặp $(1_a, h s)$.
3. Theo quy tắc 1, tập đó là $\int_x \mathsf{Set}(\mathcal{C}(x, a), S)$. Theo quy tắc 4 cho hàm tử hằng trên $\mathcal{C}^{\mathrm{op}}$ với giá trị $S$, đây là $S$. Vậy các ánh xạ từ đối mút tới $S$ cũng là các ánh xạ từ một điểm tới $S$, và theo quy tắc 6 đối mút là một điểm.
:::

::: answer chk:cody-tensor
1. Với $w \in W(1)$ và $x \in F(0)$, đồng nhất $(w f, x)$ trong tập thứ nhất với $(w, f x)$ trong tập thứ hai.
2. $\operatorname{tr}(g f) = 3 + 8 = 11$. Ma trận $f g$ có các hàng $(3, 4)$ và $(6, 8)$, và vết của nó là $3 + 8 = 11$.
3. Ở bước đi từ các ma trận đơn vị cơ sở tới mọi $h$, và trong $v_K(\delta_{ij}) = \delta_{ij} z$.
:::

::: answer chk:cody-profunctors
1. Một tiền bó $P$ trên $\mathcal{C}$, và một hàm tử $Q \colon \mathcal{C} \to \mathsf{Set}$. Hợp thành là tập $P \otimes_{\mathcal{C}} Q$, sai khác thứ tự của các nhân tử.
2. Một tập với một tác động trái của $G$ và một tác động phải của $H$ giao hoán với nhau.
3. Một. Cho $g \colon u \to v$, $q \in Q(x, u)$ và $p \in P(v, 1)$. Khi đó $g q \otimes p = q \otimes p g$, nên đường đi qua $u$ và đường đi qua $v$ cho cùng một phần tử.
:::

::: answer chk:cody-karoubi
1. Điều kiện là $d \circ 1_A \circ d = 1_A$, và vế trái là $d$.
2. Ta có $r e = r s r = r$ và $e s = s$, nên $r \colon (A, e) \to (B, 1)$ và $s \colon (B, 1) \to (A, e)$ là các cấu xạ. Các hợp thành của chúng là $s r = e$ và $r s = 1$, là các cấu xạ đồng nhất của hai vật.
3. Nó là $\mathsf{B}G$, sai khác một đẳng cấu, vì trong một nhóm $e^2 = e$ cho $e = 1$.
:::

::: answer chk:cody-day
1. $(0, 3, 1, 6, 2)$.
2. $J$ có một phần tử, ở bậc $0$, và $\mathsf{y}(n)$ có một phần tử, ở bậc $n$. Phần 4 nói rằng $\mathsf{y}(m) * \mathsf{y}(n) \cong \mathsf{y}(m + n)$. Với các chuỗi lũy thừa, đây là $t^m t^n = t^{m + n}$.
3. $2^n$. Một phần tử là một tập con $S$ của $U$.
:::

::: answer chk:cody-universal
1. $3^4 = 81$, các từ có độ dài $4$.
2. Ở khẳng định rằng các ánh xạ $j_x \otimes j_y$ là các ánh xạ cấu trúc của một đối mút. Điều này cho $\widehat\varphi$ và phép kiểm tra trên các phần tử sinh trong các tiên đề. Giả thiết này được dùng lần nữa cho $L(V) \otimes L(W)$.
3. Hai vế $L(V) \otimes L(W)$ và $L(V * W)$ đều bảo toàn các đối giới hạn theo $V$ và theo $W$, và mỗi tiền bó là một đối giới hạn của các tiền bó biểu diễn được. Với các tiền bó biểu diễn được, ánh xạ cấu trúc là một đẳng cấu theo giả thiết, nên ánh xạ cấu trúc cũng là một đẳng cấu cho mọi cặp tiền bó. Đơn vị là $\mathsf{y}(I)$.
:::

## Bài tập

::: solution exr:cody-constant
Với $f \colon c \to c'$, ánh xạ $T(f, c)$ là một cấu xạ đồng nhất và $T(c', f) = D(f)$. Vậy điều kiện đối nêm là $v_c = v_{c'} \circ D(f)$, và một đối nêm là một đối nón dưới $D$. Điều kiện nêm là $D(f) \circ w_c = w_{c'}$, và một nêm là một nón trên $D$. Đối nón phổ dụng là đối giới hạn, và nón phổ dụng là giới hạn.
:::

::: solution exr:cody-end-hom
Theo @prop:kan-end-nat, mút là tập các phép biến đổi tự nhiên $F \to G$. Đây là các cặp ánh xạ $u \colon \{p, q, r\} \to \{1, 2, 3\}$ và $v \colon \{s, t\} \to \{m, n\}$ với $f u(x) = v(f x)$. Trước hết chọn $v(s)$. Có $2^2$ cách chọn $u(p), u(q)$ khi $v(s) = m$, và một cách khi $v(s) = n$. Với $u(r)$ có $2$ cách chọn khi $v(t) = m$ và một cách khi giá trị này là $n$. Tất cả có $(4 + 1)(2 + 1) = 15$ phần tử.
:::

::: solution exr:cody-cauchy-product
1. $(1, 3, 3, 4, 6, 3)$. Kiểm tra lại: tổng là $20 = 4 \cdot 5$.
2. Cặp $(0, 3)$ cho $1 \cdot 3$ phần tử, $(1, 2)$ không cho phần tử nào, và $(2, 1)$ cho $1 \cdot 1$. Tất cả có $4$ phần tử.
:::

::: solution exr:cody-idempotents
Trong bốn ánh xạ, phép đổi chỗ không phải là lũy đẳng. Ánh xạ đồng nhất và hai ánh xạ hằng $k_1$ và $k_2$ là lũy đẳng. Vậy bao có các vật $(\ast, 1)$, $(\ast, k_1)$ và $(\ast, k_2)$. Từ $k_i k_j = k_i$ ta thấy $k_2 \colon (\ast, k_1) \to (\ast, k_2)$ và $k_1$ theo chiều ngược lại là nghịch đảo của nhau. Bao tương đương với phạm trù gồm các tập $\{1, 2\}$ và $\{1\}$ với mọi ánh xạ, vì $k_1$ chẻ ra qua một điểm.
:::

::: solution exr:cody-ring-tensor
Một đối nêm từ $T$ tới một nhóm abel $Z$ là một đồng cấu $v \colon M \otimes_{\mathbb{Z}} N \to Z$ sao cho $v(m r \otimes n) = v(m \otimes r n)$ với mọi $r$. Đây cũng là một ánh xạ cân bằng $M \times N \to Z$ (@def:tnsm-balanced-map). Theo @thm:tnsm-universal, đó cũng là một đồng cấu $M \otimes_R N \to Z$. Vậy $M \otimes_R N$ với ánh xạ thương có tính chất phổ dụng của đối mút.
:::

::: solution exr:cody-loops-group
1. Ở đây $T(x', x) = F(x) \times \mathcal{C}(x', x)$. Với $f \in G$ và $(s, l) \in X \times G$, đối mút đồng nhất $T(f, x)(s, l) = (s, l f)$ với $T(x', f)(s, l) = (f s, f l)$. Đặt $k = l f$. Khi đó $(s, k) \sim (f s, f k f^{-1})$, và ngoài ra không có sự đồng nhất nào khác.
2. Nó là tập các lớp liên hợp của $G$. Với $S_3$ có $3$ lớp.
3. Nhóm này giao hoán, nên $G$ chỉ tác động trên nhân tử thứ nhất. Có $2$ quỹ đạo trên $X$, và do đó có $2 \cdot 2 = 4$ phần tử.
:::

::: solution exr:cody-matrices
Một profunctor từ $A$ tới $B$ là một họ các tập $P(b, a)$ không kèm điều kiện nào, tức là một ma trận có các hàng ứng với $B$ và các cột ứng với $A$. Hợp thành có các phần tử $\coprod_b Q(c, b) \times P(b, a)$, là tích ma trận với các đối tích và các tích của các tập hợp.

Giả sử $P$ có một liên hợp phải. Hợp thành $P$ với profunctor $\mathsf{1} \to A$ của một phần tử $a$; profunctor này có một liên hợp phải theo @prop:cody-representable. Các liên hợp trái hợp thành được, như với các hàm tử, nên cột $P(-, a)$ là một profunctor từ $\mathsf{1}$ tới $B$ có liên hợp phải. Trong $B$ chỉ có các cấu xạ đồng nhất là lũy đẳng, nên theo @prop:cody-cauchy cột này là $B(-, b)$ với một $b$ nào đó. Vậy trong mỗi cột có đúng một vị trí là tập có một phần tử, và mọi vị trí khác là rỗng: $P \cong F_*$ với một ánh xạ $F$. Ngược lại, mỗi $F_*$ có một liên hợp phải.
:::

::: solution exr:cody-projective
Môđun $R^n$ là tổng trực tiếp của $e(R^n)$ và $(1 - e)(R^n)$. Vậy $e(R^n)$ là xạ ảnh và hữu hạn sinh.

Một cấu xạ $f \colon (R^m, d) \to (R^n, e)$ có $f = e f$, nên nó thu hẹp thành một ánh xạ $d(R^m) \to e(R^n)$. Đây là một hàm tử. Nó trung thành, vì $f = f d$ được xác định bởi các giá trị của nó trên $d(R^m)$. Nó đầy đủ: với $h \colon d(R^m) \to e(R^n)$, ánh xạ $f(x) = h(d x)$ thỏa mãn $e f d = f$ và thu hẹp thành $h$. Theo @thm:proj-equivalent, một môđun xạ ảnh hữu hạn sinh là một hạng tử trực tiếp của một $R^n$ nào đó, nên nó là ảnh của một lũy đẳng. Bây giờ dùng @thm:eqv-criterion.
:::

::: solution exr:cody-double-dual
Theo @prop:kan-end-nat và song ánh với $U = V^*$, các phép biến đổi tự nhiên là
$$ \int_V \operatorname{Hom}_K(V, \operatorname{Hom}_K(V^*, K)) \cong \int_V \operatorname{Hom}_K(V^*, V^*) . $$
Phạm trù các không gian là một phạm trù lớn, nhưng chứng minh của @prop:kan-end-nat vẫn dùng được, vì các phép biến đổi tự nhiên tạo thành một tập, như ta sẽ chứng minh ngay sau đây. Vế phải gồm các phép biến đổi tự nhiên có các thành phần tuyến tính từ hàm tử $\operatorname{Hom}_K(-, K)$ tới chính nó. Theo bổ đề Yoneda, mỗi phép biến đổi tự nhiên của hàm tử này là $g \mapsto t \circ g$ với một ánh xạ tuyến tính $t \colon K \to K$, tức là một vô hướng $t$, và các thành phần này là tuyến tính. Vậy tập đó là $K$. Với $t = 1$ ta có ánh xạ đồng nhất của $V^*$. Nó tương ứng với $v \mapsto (g \mapsto g(v))$, ánh xạ của @thm:fnt-double-dual. Mọi phép khác đều là bội của nó.
:::

::: solution exr:cody-unit
$$ \begin{aligned} (J * F)(c) &= \int^{a, b} \mathcal{A}(a \otimes b, c) \times \mathcal{A}(I, a) \times F(b) \cong \int^b \Bigl( \int^a \mathcal{A}(a \otimes b, c) \times \mathcal{A}(I, a) \Bigr) \times F(b) \\ &\cong \int^b \mathcal{A}(I \otimes b, c) \times F(b) \cong \int^b \mathcal{A}(b, c) \times F(b) \cong F(c) . \end{aligned} $$
Các bước là quy tắc 2 cùng với quy tắc 3, quy tắc 4 ở dạng @eq:cody-co-yoneda-presheaf cho tiền bó $a \mapsto \mathcal{A}(a \otimes b, c)$, quy tắc 5 cho đẳng cấu $\lambda_b$, và quy tắc 4. Với $c = I \otimes b$, phần tử $1_I * x$ là lớp của $(1_{I \otimes b}, 1_I, x)$. Nó được gửi tới $(1_{I \otimes b}, x)$, rồi tới $(\lambda_b^{-1}, x)$, và sau đó tới $\lambda_b^{-1} x$.
:::

::: solution exr:cody-compute
Hàm `Coend` của gói `species` làm việc này bằng một danh sách lưu một nút cha cho mỗi cặp. Ví dụ thứ nhất có $3$ lớp và ví dụ có một mũi tên có $2$ lớp. Quy tắc trở thành $(g^{-1} x, y) \sim (x, g y)$, nên $(x, y) \sim (g x, g y)$, và các lớp là các quỹ đạo của $S_4$ trên các cặp tập con. Có $3$ quỹ đạo, một quỹ đạo cho mỗi kích thước $2$, $1$, $0$ của giao.
:::

::: solution exr:cody-lean
```lean
import Mathlib.CategoryTheory.Types.Basic
open CategoryTheory

example {C : Type*} [Category C] (F : C ⥤ Type*) (a : C) {Z : Type*}
    (v : ∀ x, (x ⟶ a) → F.obj x → Z)
    (hv : ∀ x y (g : x ⟶ y) (h : y ⟶ a) (s : F.obj x),
      v x (g ≫ h) s = v y h (F.map g s)) :
    ∃! u : F.obj a → Z, ∀ x (h : x ⟶ a) (s : F.obj x),
      u (F.map h s) = v x h s := by
  refine ⟨v a (𝟙 a), fun x h s => ?_, fun u hu => funext fun s => ?_⟩
  · simpa using (hv x a h (𝟙 a) s).symm
  · simpa using hu a (𝟙 a) s
```

Phần thứ nhất của hàm tạo ẩn danh là $u = v_{a, 1}$. Phần thứ hai và phần thứ ba là sự tồn tại và tính duy nhất trong chứng minh của @thm:cody-co-yoneda.
:::

::: solution exr:cody-rooted-trees
1. Cho $r$ là gốc của một cây có gốc trên $U$. Bỏ $r$ và các cạnh của nó. Phần còn lại tách thành các phần liên thông, và trong mỗi phần, đỉnh đã được nối với $r$ là gốc. Ta được một rừng trên $U \setminus \{r\}$. Ngược lại, nối một điểm mới $r$ với mọi gốc của một rừng. Hai bước này là nghịch đảo của nhau và tương thích với phép đổi nhãn. Theo @eq:cody-species, một cặp gồm $\{r\}$ và một rừng trên $U \setminus \{r\}$ là một phần tử của $(X * E(T))(U)$.
2. Phần 1 cho $t_n = n f_{n - 1}$. Với $n \ge 1$, xét khối của một rừng chứa điểm $n$. Nếu nó có $k$ điểm, thì có $\binom{n - 1}{k - 1}$ cách chọn nó. Vậy
$$ f_n = \sum_{k = 1}^{n} \binom{n - 1}{k - 1} \, t_k \, f_{n - k} , \qquad f_0 = 1 . $$
Điều này cho $t_1 = 1$ và $f_1 = 1$. Khi đó $t_2 = 2$ và $f_2 = 1 + 2 = 3$. Tiếp theo $t_3 = 9$ và $f_3 = 3 + 2 \cdot 2 \cdot 1 + 9 = 16$. Cuối cùng, $t_4 = 4 \cdot 16 = 64$.
:::

::: solution exr:cody-morita
Đặt $P = \Phi(R)$. Với $r \in R$, phép nhân trái $l_r \colon R \to R$ là một ánh xạ giữa các môđun phải, và $r p = \Phi(l_r)(p)$ làm cho $P$ thành một song môđun. Với $m \in M$, cho $h_m \colon R \to M$, $r \mapsto m r$. Ánh xạ
$$ \theta_M \colon M \otimes_R P \to \Phi(M) , \qquad m \otimes p \mapsto \Phi(h_m)(p) , $$
được xác định tốt, vì $h_{m r} = h_m \circ l_r$, và nó là tự nhiên theo $M$. Đây là dạng cộng tính của phần mở rộng trong @prop:cody-tensor-hom. Nó là một đẳng cấu với $M = R$. Cả hai vế đều bảo toàn các tổng trực tiếp và các đối hạch; $\Phi$ có tính chất này vì nó là một tương đương. Mỗi $M$ là đối hạch của một ánh xạ giữa các môđun tự do, nên $\theta_M$ là một đẳng cấu với mỗi $M$. Cũng như vậy, $\Psi \cong - \otimes_S Q$ với $Q = \Psi(S)$.

Bây giờ $M \cong \Psi(\Phi(M)) \cong M \otimes_R (P \otimes_S Q)$, tự nhiên theo $M$. Với $M = R$, đây là một đẳng cấu $R \cong P \otimes_S Q$ của các môđun phải. Nó là tự nhiên đối với các ánh xạ $l_r$, nên nó là một đẳng cấu song môđun. Đẳng cấu kia được tìm từ $\Phi \circ \Psi$.
:::

::: solution exr:cody-graded-hom
1. Một ánh xạ $V * W \to Z$ là một họ các ánh xạ $V_a \otimes W_b \to Z_{a b}$, với mọi $a$ và $b$. Vậy
$$ \operatorname{Hom}(V * W, Z) = \prod_{a, b} \operatorname{Hom}(V_a \otimes W_b, Z_{a b}) \cong \prod_a \operatorname{Hom} \Bigl( V_a, \prod_b \operatorname{Hom}(W_b, Z_{a b}) \Bigr) . $$
Do đó $[W, Z]_a = \prod_b \operatorname{Hom}(W_b, Z_{a b})$. Với phía kia, cố định $V$. Liên hợp phải của $V * -$ có phần $\prod_a \operatorname{Hom}(V_a, Z_{a b})$ ở bậc $b$.
2. Với một nhóm hữu hạn, tích là một tổng trực tiếp. Khi số chiều hữu hạn, $\operatorname{Hom}(W_b, Z_{a b}) \cong Z_{a b} \otimes W_b^*$ (@thm:hadj-dual-tensor). Đặt $c = a b$ và $d = b^{-1}$. Khi đó $c d = a$ và $W_b^* = (W^{\vee})_d$, nên tổng theo $b$ là $(Z * W^{\vee})_a$.
:::

::: hint exr:cody-monoidal-adjunction
Phép liên hợp là @prop:cody-tensor-hom, và $\widehat{F}$ là monoidal mạnh. Theo @thm:mnct-adjoint, liên hợp phải của một hàm tử monoidal mạnh là monoidal lỏng, và đơn vị và đối đơn vị là monoidal. Để tìm ánh xạ cấu trúc, theo dõi $u * v$ với $u \colon F(a) \to Z$ và $v \colon F(b) \to Z'$ qua định nghĩa ở đó. Kết quả là
$$ N(Z) * N(Z') \to N(Z \otimes Z') , \qquad u * v \mapsto (u \otimes v) \circ \varphi_{a, b}^{-1} , $$
và đơn vị $J \to N(I)$ gửi $1_I$ tới $\varphi_0^{-1}$. Bạn cũng có thể kiểm tra các tiên đề cho các công thức này trên các phần tử sinh, như trong @thm:cody-day.
:::
