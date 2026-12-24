---
title: Các nhóm de Rham
source: content/G4-manifolds/10-de-rham/01-drc-definition.md
source_hash: "51353089"
translator: agent
reviewed_by: ""
---

Trên mặt phẳng thủng, dạng góc $d\theta = (x \, dy - y \, dx)/(x^2 + y^2)$ là đóng. Nó không khớp, vì tích phân của nó quanh đường tròn đơn vị bằng $2\pi$ chứ không bằng $0$ (@eq:stk-angle-integral). Trên $\mathbb{R}^2$, mỗi $1$-dạng đóng đều khớp (@thm:poincare-lemma-forms). Vậy khoảng chênh lệch giữa dạng đóng và dạng khớp nhìn thấy lỗ thủng tại gốc tọa độ. Mục này đo khoảng cách đó bằng một không gian vectơ.

## Dạng đóng modulo dạng khớp

Cho $M$ là một đa tạp số chiều $n$. Đạo hàm ngoài $d \colon \Omega^k(M) \to \Omega^{k+1}(M)$ là tuyến tính. Hạt nhân của nó là không gian $Z^k(M)$ các $k$-dạng đóng (@def:dfm-closed), và ảnh của nó trong bậc $k$ là không gian $B^k(M)$ các $k$-dạng khớp (@def:dfm-exact). Vì $d \circ d = 0$ (@thm:dfm-dd-zero), mỗi dạng khớp đều đóng, và $B^k(M) \subseteq Z^k(M)$. Ta đặt $\Omega^{-1}(M) = 0$, nên $B^0(M) = 0$.

::: definition def:drc-de-rham-group (Nhóm de Rham) {lean="none: Mathlib không có đối đồng điều de Rham"}
Nhóm **đối đồng điều de Rham** bậc $k$ của $M$ là không gian vectơ thương
$$ H^k(M) = \frac{Z^k(M)}{B^k(M)} = \frac{\ker \big( d \colon \Omega^k(M) \to \Omega^{k+1}(M) \big)}{\operatorname{im} \big( d \colon \Omega^{k-1}(M) \to \Omega^k(M) \big)} . $$ {#eq:drc-de-rham-group}
Lớp kề $[\omega] = \omega + B^k(M)$ của một dạng đóng $\omega$ là **lớp đối đồng điều** của nó. Hai dạng đóng là đối đồng điều với nhau khi chúng có cùng lớp, tức là khi hiệu của chúng là khớp.
:::

Một số sách viết $H^k_{\mathrm{dR}}(M)$. Thương ở đây là thương của @def:quo-quotient-space trong A2. Một dạng đóng là khớp khi và chỉ khi lớp của nó bằng $0$. Với $k > n$, không có dạng bậc $k$ nào khác $0$, vì $\Lambda^k(T_p^*M) = 0$. Vậy $H^k(M) = 0$ với $k > n$, và cả với $k < 0$.

::: example ex:drc-line (Đường thẳng thực)
Trên $M = \mathbb{R}$, mỗi $1$-dạng là $g(t) \, dt$, và $d$ của nó là một $2$-dạng trên một đa tạp một chiều, nên bằng $0$. Vậy mỗi $1$-dạng đều đóng. Mỗi $1$-dạng cũng khớp: $g \, dt = df$ với $f(t) = \int_0^t g(s) \, ds$. Vậy $H^1(\mathbb{R}) = 0$. Một $0$-dạng đóng là một hàm $f$ với $f' = 0$, tức là một hằng số. Vậy $H^0(\mathbb{R}) \cong \mathbb{R}$.
:::

Cùng lập luận đó trên hợp rời của hai đường thẳng cho hai hằng số, mỗi hằng số trên một đường thẳng. Trong bậc $0$, nhóm de Rham đếm các mảnh của $M$.

::: proposition prop:drc-h0 (Bậc không) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
$H^0(M)$ là không gian các hàm hằng địa phương trên $M$. Nếu $M$ có $m$ thành phần liên thông, với $m$ hữu hạn, thì $H^0(M) \cong \mathbb{R}^m$.
:::

::: proof
Vì $B^0(M) = 0$, $H^0(M) = Z^0(M)$ là không gian các hàm trơn với $df = 0$. Trong một bản đồ, $df = 0$ nói rằng mọi đạo hàm riêng của $f$ đều bằng $0$. Khi đó, trên một quả cầu trong bản đồ, $f$ là hằng theo định lý giá trị trung bình. Vậy $f$ là hằng địa phương. Ngược lại, mỗi hàm hằng địa phương đều trơn với $df = 0$. Một hàm hằng địa phương thì là hằng trên mỗi tập liên thông. Các thành phần liên thông của $M$ là mở, vì $M$ liên thông địa phương. Vậy ánh xạ gửi $f$ đến các giá trị của nó trên $m$ thành phần liên thông là một đẳng cấu lên $\mathbb{R}^m$.
:::

@exr:drc-lean chứng minh bước chính trong Lean, cho một tập mở liên thông của $\mathbb{R}$.

## Tích của các lớp

Tích ngoài của các dạng chuyển xuống các lớp. Cho $\omega$ là một $k$-dạng đóng và $\eta$ là một $l$-dạng đóng. Khi đó $d(\omega \wedge \eta) = d\omega \wedge \eta + (-1)^k \omega \wedge d\eta = 0$. Nếu $\eta = d\sigma$ là khớp, thì $\omega \wedge \eta = (-1)^k d(\omega \wedge \sigma)$ là khớp, và điều tương tự đúng khi đổi vai trò của $\omega$ và $\eta$. Vậy
$$ [\omega] \wedge [\eta] = [\omega \wedge \eta] $$ {#eq:drc-wedge}
xác định tốt. Tổng trực tiếp $H^*(M) = \bigoplus_{k=0}^n H^k(M)$ là một vành với tích này, và $[\eta] \wedge [\omega] = (-1)^{kl} [\omega] \wedge [\eta]$. Trên mặt xuyến $T^2$ với các góc $\theta$ và $\varphi$, $[d\theta] \wedge [d\varphi] = [d\theta \wedge d\varphi]$, và @sec:drc-spheres-tori chỉ ra rằng lớp này khác $0$.

## Ánh xạ cảm sinh

Cho $F \colon M \to N$ là một ánh xạ trơn. Phép kéo lùi giao hoán với $d$ (@thm:dfm-pullback-d). Vậy $F^*$ gửi dạng đóng thành dạng đóng và dạng khớp thành dạng khớp: $F^*(d\eta) = d(F^*\eta)$.

::: definition def:drc-induced-map (Ánh xạ cảm sinh) {lean="none: định nghĩa dùng đối đồng điều de Rham, mà Mathlib không có"}
**Ánh xạ cảm sinh** của một ánh xạ trơn $F \colon M \to N$ trong bậc $k$ là ánh xạ tuyến tính
$$ F^* \colon H^k(N) \to H^k(M), \qquad F^*[\omega] = [F^*\omega] . $$ {#eq:drc-induced-map}
:::

Vì $(G \circ F)^* = F^* \circ G^*$ trên các dạng, điều tương tự đúng trên các lớp, và $\mathrm{id}^* = \mathrm{id}$. Nếu $F$ là một vi phôi, thì $F^*$ có nghịch đảo $(F^{-1})^*$. Vậy các đa tạp vi phôi với nhau có các nhóm de Rham đẳng cấu trong mỗi bậc. Ánh xạ cảm sinh cũng tương thích với tích @eq:drc-wedge, vì $F^*(\omega \wedge \eta) = F^*\omega \wedge F^*\eta$.

## Đường tròn

Chương 8 đã tìm mọi dạng đóng của đường tròn. Mỗi $1$-dạng $\eta$ trên $S^1$ đều bằng $c \, d\theta + df$, với $c = \frac{1}{2\pi} \int_{S^1} \eta$ (@prop:dfm-angle-form). Theo ngôn ngữ của mục này, đây là nhóm de Rham bậc dương đầu tiên mà ta tính.

::: proposition prop:drc-circle (Đường tròn) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Tích phân cho một đẳng cấu
$$ H^1(S^1) \to \mathbb{R}, \qquad [\eta] \mapsto \int_{S^1} \eta , $$ {#eq:drc-circle}
và $H^1(S^1)$ được sinh bởi $[d\theta]$. Ngoài ra $H^0(S^1) \cong \mathbb{R}$, và $H^k(S^1) = 0$ với $k \ge 2$.
:::

::: proof
Mỗi $1$-dạng trên $S^1$ đều đóng. Tích phân của một dạng khớp $df$ trên $S^1$ bằng $0$ (@prop:stk-exact-zero), nên ánh xạ @eq:drc-circle xác định tốt. Nó tuyến tính, và nó là toàn ánh vì $\int_{S^1} d\theta = 2\pi$. Nếu $\int_{S^1} \eta = 0$, thì $c = 0$ trong @eq:dfm-circle-forms và $\eta = df$ là khớp. Vậy ánh xạ là đơn ánh. Các bậc còn lại suy ra từ @prop:drc-h0 và từ $\dim S^1 = 1$.
:::

Chứng minh có hai phần, và lý thuyết tổng quát lặp lại chúng. Định lý Stokes chỉ ra rằng một dạng đóng có tích phân khác không thì không khớp. Một phép dựng chỉ ra rằng một dạng đóng có tích phân bằng $0$ thì khớp. Ở đây phép dựng là một nguyên hàm dọc theo đường tròn; trong trường hợp tổng quát, đó là toán tử đồng luân của @sec:drc-homotopy và dãy Mayer-Vietoris của @sec:drc-mayer-vietoris.

::: check chk:drc-definition
1. Tìm $H^0$ và $H^1$ của hợp rời của $\mathbb{R}$ và $S^1$.
2. Cho $\omega = d\theta$ và $\eta = d\theta + d(\cos\theta)$ trên $S^1$. $\omega$ và $\eta$ có đối đồng điều với nhau không? $[\omega] \wedge [\eta]$ bằng gì?
3. Cho $F \colon S^1 \to S^1$ là $F(\theta) = 3\theta$ theo góc. Tìm $F^*[d\theta]$ dưới dạng một bội của $[d\theta]$.
:::
