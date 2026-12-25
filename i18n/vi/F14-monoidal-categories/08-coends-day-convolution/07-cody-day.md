---
title: Tích chập Day
source: content/F14-monoidal-categories/08-coends-day-convolution/07-cody-day.md
source_hash: "4d43ff23"
translator: agent
reviewed_by: ""
---

Hai dãy số có một tích Cauchy, với các số hạng $\sum_{i + j = n} a_i b_j$. Hai dãy tập hợp cũng có một tích như vậy. Đặt
$$ (F * G)_n = \coprod_{i + j = n} F_i \times G_j . $$ {#eq:cody-cauchy-product}
Nếu mọi $F_i$ và $G_j$ đều có một phần tử, thì các phần tử của $(F * G)_n$ là $n + 1$ cặp $(i, j)$ với $i + j = n$. Với các số, $(1, 1, 1, \ldots) * (1, 1, 1, \ldots) = (1, 2, 3, \ldots)$. Ta chỉ dùng phép cộng của $\mathbb{N}$. Một phạm trù monoidal có thể thay cho nó không?

## Định nghĩa

::: definition def:cody-day (Tích chập Day)
Cho $\mathcal{A}$ là một phạm trù monoidal nhỏ, và cho $F, G \colon \mathcal{A} \to \mathsf{Set}$ là các hàm tử. **Tích chập Day** của chúng là hàm tử
$$ (F * G)(c) = \int^{a, b} \mathcal{A}(a \otimes b, c) \times F(a) \times G(b) . $$ {#eq:cody-day}
Đơn vị là hàm tử $J = \mathcal{A}(I, -)$.
:::

Một phần tử của $(F * G)(c)$ là một lớp $[h; x, y]$ với $x \in F(a)$, $y \in G(b)$ và một cấu xạ $h \colon a \otimes b \to c$ (@fig:cody-day). Một ánh xạ thay cho đẳng thức $i + j = n$. Ta viết $x * y = [1_{a \otimes b}; x, y] \in (F * G)(a \otimes b)$. Khi đó $[h; x, y] = h (x * y)$, nên các phần tử $x * y$ sinh ra $F * G$. Quy tắc dán của đối mút trở thành
$$ (f x) * (g y) = (f \otimes g)(x * y) . $$ {#eq:cody-day-rule}

::: figure fig:cody-day {fig=f14-cody-day width=0.9}
Một phần tử của một tích chập Day, trong trường hợp các tập hữu hạn và các song ánh. Các cây $x$ và $y$ có các nhãn $a = \{1, 2, 3\}$ và $b = \{1, 2\}$. Song ánh $h$ từ hợp rời tới $c = \{p, q, r, s, t\}$ cho các nhãn mới.
:::

::: lemma lem:cody-day-maps (Các ánh xạ đi ra từ một tích chập Day)
Cho $H \colon \mathcal{A} \to \mathsf{Set}$ là một hàm tử. Quy tắc $\psi(x, y) = t(x * y)$ là một song ánh từ các phép biến đổi tự nhiên $t \colon F * G \to H$ tới các họ ánh xạ
$$ \psi_{a, b} \colon F(a) \times G(b) \to H(a \otimes b) , \quad \text{tự nhiên theo } a \text{ và } b . $$ {#eq:cody-day-maps}
:::

::: proof
Theo @eq:cody-day-rule, $\psi$ là tự nhiên. Nó xác định $t$, vì $t(h (x * y)) = h \, \psi(x, y)$. Ngược lại, cho trước $\psi$, ta định nghĩa $t$ bằng công thức này. Nó tương thích với phép dán: $h (f \otimes g) \psi(x, y) = h \, \psi(f x, g y)$. Nó là tự nhiên theo $c$, vì $k$ gửi $h (x * y)$ tới $(k h)(x * y)$.
:::

## Cấu trúc monoidal

::: theorem thm:cody-day (Day)
Cho $\mathcal{A}$ là một phạm trù monoidal nhỏ.

1. Phạm trù $[\mathcal{A}, \mathsf{Set}]$ là monoidal với tích $*$ và đơn vị $J$. Cấu trúc của nó được xác định bởi các công thức
$$ \alpha((x * y) * z) = \alpha^{-1}_{a, b, c} (x * (y * z)) , \quad \lambda(1_I * x) = \lambda_a^{-1} x , \quad \rho(x * 1_I) = \rho_a^{-1} x $$ {#eq:cody-day-structure}
với $x \in F(a)$, $y \in G(b)$ và $z \in H(c)$.
2. Nó đóng ở cả hai phía. Ta có $\operatorname{Nat}(F * G, H) \cong \operatorname{Nat}(F, [G, H])$ với $[G, H](a) = \operatorname{Nat}(G, H(a \otimes -))$, và hàm tử $F * -$ có liên hợp phải $H \mapsto \operatorname{Nat}(F, H(- \otimes b))$, là một hàm tử theo $b$.
3. Nếu $\mathcal{A}$ là phạm trù bện, thì $[\mathcal{A}, \mathsf{Set}]$ là phạm trù bện với phép bện $\sigma(x * y) = \sigma_{b, a}(y * x)$. Nếu $\mathcal{A}$ đối xứng, thì $[\mathcal{A}, \mathsf{Set}]$ cũng vậy.
4. Hàm tử $\mathsf{y} \colon \mathcal{A}^{\mathrm{op}} \to [\mathcal{A}, \mathsf{Set}]$, $a \mapsto \mathcal{A}(a, -)$, là một hàm tử monoidal. Ánh xạ cấu trúc $\mathcal{A}(a, -) * \mathcal{A}(b, -) \to \mathcal{A}(a \otimes b, -)$ của nó gửi $u * v$ tới $u \otimes v$.
:::

::: proof
*Phép kết hợp.* Dùng @lem:cody-day-maps hai lần. Với mỗi $z \in H(c)$, một ánh xạ từ $(F * G) * H$ tới $K$ cho một ánh xạ $F * G \to K(- \otimes c)$. Vậy các ánh xạ $(F * G) * H \to K$ là các họ tự nhiên $F(a) \times G(b) \times H(c) \to K((a \otimes b) \otimes c)$. Cũng như vậy, các ánh xạ $F * (G * H) \to K$ là các họ tự nhiên có giá trị trong $K(a \otimes (b \otimes c))$. Song ánh $K(\alpha_{a, b, c}^{-1})$ nối hai loại họ này, một cách tự nhiên theo $K$. Theo bổ đề Yoneda (@cor:yon-iso), hai hàm tử đẳng cấu với nhau. Với $K = F * (G * H)$, cấu xạ đồng nhất tương ứng với họ $x * (y * z)$, và do đó với $\alpha^{-1}_{a, b, c}(x * (y * z))$. Đây là công thức thứ nhất.

*Các phép đơn vị.* Theo bổ đề Yoneda cho biến $a$, một họ $\mathcal{A}(I, a) \times F(b) \to K(a \otimes b)$ tự nhiên theo $a$ và $b$ cũng là một họ tự nhiên $F(b) \to K(I \otimes b)$, cho bởi giá trị của nó tại $1_I$. Cùng với $\lambda_b$, đây là một ánh xạ $F \to K$. Vậy $J * F \cong F$, và với $K = F$ cấu xạ đồng nhất cho $1_I * x \mapsto \lambda_b^{-1} x$. Ánh xạ $\rho$ được tìm theo cùng cách đó. Các công thức cho thấy $\alpha$, $\lambda$ và $\rho$ là tự nhiên theo $F$, $G$ và $H$, vì một phép biến đổi $t * t'$ gửi $x * y$ tới $t(x) * t'(y)$.

*Ngũ giác và tam giác.* Các phép biến đổi tự nhiên giao hoán với tác động của các cấu xạ, nên ta có thể kiểm tra cả hai trên các phần tử sinh. Mỗi phần tử của $((F * G) * H) * L$ là $h (((x * y) * z) * w)$ với một cấu xạ $h$ nào đó. Hai đường đi quanh ngũ giác gửi $((x * y) * z) * w$ tới $k (x * (y * (z * w)))$. Ở đây $k$ là một trong hai hợp thành của các phép kết hợp nghịch đảo từ $a \otimes (b \otimes (c \otimes d))$ tới $((a \otimes b) \otimes c) \otimes d$. Với bước $\alpha * 1$, ta dùng @eq:cody-day-rule ở dạng $\alpha^{-1}(u) * w = (\alpha^{-1} \otimes 1)(u * w)$. Hai hợp thành bằng nhau theo ngũ giác của $\mathcal{A}$.

Với tam giác, cho $u \in J(a')$. Khi đó $x * u = (1 \otimes u)(x * 1_I)$, nên các phần tử $(x * 1_I) * y$ sinh ra $(F * J) * G$. Ánh xạ $\rho * 1$ gửi một phần tử như thế tới $(\rho_a^{-1} \otimes 1)(x * y)$. Ánh xạ $\alpha$, rồi $1 * \lambda$, cho $\alpha^{-1}_{a, I, b} (1 \otimes \lambda_b^{-1})(x * y)$. Hai kết quả bằng nhau theo tam giác của $\mathcal{A}$.

*Tính đóng.* Với mỗi $x \in F(a)$, một họ như trong @eq:cody-day-maps cho phép biến đổi $\psi(x, -) \colon G \to H(a \otimes -)$, tự nhiên theo $a$. Đây là một ánh xạ $F \to [G, H]$, và mỗi ánh xạ như thế đến từ đúng một họ. Với phía kia, cố định $y$ thay cho $x$.

*Phép bện.* Họ $(x, y) \mapsto \sigma_{b, a}(y * x) \in (G * F)(a \otimes b)$ là tự nhiên, nên nó xác định $\sigma \colon F * G \to G * F$. Ánh xạ nghịch đảo gửi $y * x$ tới $\sigma_{b, a}^{-1}(x * y)$. Với lục giác @eq:mcc-hexagon, lấy $(x * y) * z$. Hai vế là
$$ \alpha^{-1}_{a, b, c} \, \sigma_{b \otimes c, a} \, \alpha^{-1}_{b, c, a} (y * (z * x)) \quad \text{và} \quad (\sigma_{b, a} \otimes 1) \, \alpha^{-1}_{b, a, c} \, (1 \otimes \sigma_{c, a}) (y * (z * x)) . $$
Chúng bằng nhau theo lục giác kia của @def:mcc-braided, cho các vật $b, c, a$. Vậy mỗi lục giác cho $*$ suy ra từ lục giác kia trong $\mathcal{A}$. Trong trường hợp đối xứng, $\sigma \sigma (x * y) = \sigma_{b, a} \sigma_{a, b} (x * y) = x * y$.

*Yoneda.* Theo bổ đề Yoneda cho hai biến, các họ tự nhiên $\mathcal{A}(a, a') \times \mathcal{A}(b, b') \to K(a' \otimes b')$ là các phần tử của $K(a \otimes b)$, tức là các ánh xạ $\mathcal{A}(a \otimes b, -) \to K$. Vậy ánh xạ $u * v \mapsto u \otimes v$ là một đẳng cấu. Đơn vị $J$ là $\mathsf{y}(I)$. Trong $\mathcal{A}^{\mathrm{op}}$, phép kết hợp là cấu xạ $\alpha^{-1}$ của $\mathcal{A}$. Cả hai đường đi quanh hình vuông @eq:mnct-lax-assoc đều gửi $(1_a * 1_b) * 1_c$ tới $\alpha^{-1}_{a, b, c}$. Cả hai đường đi quanh các hình vuông của đơn vị đều gửi các phần tử sinh tới $\lambda^{-1}_a$ và $\rho^{-1}_a$.
:::

## Vị nhóm đối với tích chập

::: theorem thm:cody-day-monoids (Vị nhóm là hàm tử monoidal lỏng)
Cho $\mathcal{A}$ là một phạm trù monoidal nhỏ. Phạm trù các vị nhóm trong $([\mathcal{A}, \mathsf{Set}], *, J)$ đẳng cấu với phạm trù gồm các hàm tử monoidal lỏng $\mathcal{A} \to \mathsf{Set}$ và các phép biến đổi monoidal. Một vị nhóm $(M, \mu, \eta)$ tương ứng với hàm tử $M$ cùng với $\varphi(x, y) = \mu(x * y)$ và $\varphi_0 = \eta(1_I) \in M(I)$.
:::

::: proof
Theo @lem:cody-day-maps, các ánh xạ $\mu \colon M * M \to M$ là các họ tự nhiên $\varphi \colon M(a) \times M(b) \to M(a \otimes b)$. Theo bổ đề Yoneda, các ánh xạ $\eta \colon J \to M$ là các phần tử $\varphi_0$ của $M(I)$. Ta so sánh các tiên đề trên các phần tử sinh.

Trên $(x * y) * z$, hai vế của $\mu (\mu * 1) = \mu (1 * \mu) \alpha$ là $\varphi(\varphi(x, y), z)$ và $\alpha^{-1}_{a, b, c} \, \varphi(x, \varphi(y, z))$. Áp dụng $\alpha_{a, b, c}$: đây là @eq:mnct-lax-assoc. Trên $1_I * x$, hai vế của $\mu (\eta * 1) = \lambda$ là $\varphi(\varphi_0, x)$ và $\lambda_a^{-1} x$. Đây là một nửa của @eq:mnct-lax-unit, và $\rho$ cho nửa kia. Một phép biến đổi $t \colon M \to M'$ là một cấu xạ vị nhóm khi và chỉ khi $t(\varphi(x, y)) = \varphi'(t x, t y)$ và $t(\varphi_0) = \varphi'_0$. Đây là @eq:mnct-transformation.
:::

::: example ex:cody-graded (Vị nhóm, đại số và không gian phân bậc)
Cho $\mathcal{A} = \mathbb{N}$ với phép cộng và chỉ có các cấu xạ đồng nhất. Một vị nhóm đối với @eq:cody-cauchy-product là một *vị nhóm phân bậc*: các tập $M_n$ với một phép nhân kết hợp $M_i \times M_j \to M_{i + j}$ và một đơn vị trong $M_0$. Một ví dụ là tập $M_n$ gồm các từ có độ dài $n$. Khi đó các không gian $K[M_n]$ với các cơ sở $M_n$ tạo thành một đại số phân bậc (@prop:mnct-compose).

Nếu trong @eq:cody-day ta dùng các không gian vectơ, $\otimes_K$ và $\oplus$, và lấy $\mathcal{A}$ là một nhóm $G$ chỉ có các cấu xạ đồng nhất, ta được $(V * W)_c = \bigoplus_{a b = c} V_a \otimes W_b$. Đây là tích tensor của các không gian $G$-phân bậc trong @def:mnct-graded.
:::

## Loài

Cho $\mathsf{Bij}$ là phạm trù các tập hữu hạn và các song ánh, với tích là hợp rời. Một hàm tử $F \colon \mathsf{Bij} \to \mathsf{Set}$ là một *loài* (species) [@joyal1981]. Hãy hình dung $F(U)$ như một tập các cấu trúc trên $U$, chẳng hạn các cây có tập nhãn là $U$. Một song ánh đổi các nhãn. Phạm trù $\mathsf{Bij}$ không nhỏ, nhưng mỗi vật đẳng cấu với một trong các tập $\{1, \ldots, n\}$, nên các đối mút tồn tại.

::: proposition prop:cody-species (Tích của các loài)
Với các loài $F$ và $G$ và một tập hữu hạn $U$, có một song ánh tự nhiên
$$ (F * G)(U) \cong \coprod_{S \subseteq U} F(S) \times G(U \setminus S) . $$ {#eq:cody-species}
Cho $E(U) = \{\ast\}$, cho $\operatorname{Per}(U)$ là tập các hoán vị của $U$, và $\operatorname{Der}(U)$ là tập các hoán vị không có điểm bất động. Khi đó $\operatorname{Per} \cong E * \operatorname{Der}$.
:::

::: proof
Cho $h \colon A \amalg B \to U$ là một song ánh. Gửi $[h; x, y]$ tới tập con $S = h(A)$ với các cấu trúc $h|_A x$ và $h|_B y$. Với các song ánh $f$ và $g$, các bộ ba $(h (f \amalg g); x, y)$ và $(h; f x, g y)$ có cùng một ảnh, nên ánh xạ được xác định tốt. Ánh xạ ngược gửi $(S, x, y)$ tới $[\mathrm{id}; x, y]$, trong đó $\mathrm{id}$ là ánh xạ $S \amalg (U \setminus S) \to U$. Thật vậy, @eq:cody-day-rule cho $[h; x, y] = [\mathrm{id}; h|_A x, h|_B y]$.

Một hoán vị của $U$ được cho bởi tập $S$ gồm các điểm bất động của nó và một hoán vị của $U \setminus S$ không có điểm bất động. Một phép đổi nhãn tương thích với cách mô tả này.
:::

Cho $d_k$ là số hoán vị của $k$ phần tử không có điểm bất động. Với $n$ phần tử, ta đếm được $n! = \sum_{k} \binom{n}{k} d_{n - k}$. Với $d_0, \ldots, d_4 = 1, 0, 1, 2, 9$, ta được $24 = 1 \cdot 9 + 4 \cdot 2 + 6 \cdot 1 + 4 \cdot 0 + 1 \cdot 1$, ứng với năm hàng của @fig:cody-species. Tích $*$ trở thành tích của các chuỗi lũy thừa $\sum_n |F(\{1, \ldots, n\})| \, t^n / n!$.

Chương trình làm theo @eq:cody-species.

```go file=examples/F14/species/species.go region=product
// Species lists the structures of one kind on a list of labels.
type Species func(labels []int) []string

// Product is the Day convolution: a structure of f on a part of the labels
// and a structure of g on the rest.
func Product(f, g Species) Species {
    return func(labels []int) (out []string) {
        for mask := range 1 << len(labels) {
            part, rest := split(labels, mask)
            for _, x := range f(part) {
                for _, y := range g(rest) {
                    out = append(out, x+" * "+y)
                }
            }
        }
        return out
    }
}
```

::: check chk:cody-day
1. Tính $(1, 0, 2) * (0, 3, 1)$ cho các dãy kích thước, với các số không sau số hạng cuối.
2. Cho $\mathcal{A} = \mathbb{N}$. $J$ và $\mathsf{y}(n)$ là gì, và phần 4 của @thm:cody-day nói gì?
3. Đếm $(E * E)(U)$ cho một tập $U$ có $n$ phần tử. Một phần tử mô tả điều gì?
:::
