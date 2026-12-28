---
title: "Tính nửa liên tục"
source: content/G14-cohomology-of-schemes/08-base-change/03-cohb-semicontinuity.md
source_hash: "0a430b97"
translator: agent
reviewed_by: ""
---

## Hạng chỉ có thể giảm

Cho cơ sở là $\operatorname{Spec} A$, và cho $D$ là một ma trận với các phần tử thuộc $A$. Tại một điểm $y$, các phần tử này có giá trị trong $\kappa(y)$, và ma trận $D(y)$ gồm các giá trị đó có một hạng. Hạng này nhiều nhất là $r$ khi và chỉ khi mọi định thức con cỡ $r + 1$ triệt tiêu tại $y$. Vậy với mỗi $r$, tập các điểm $y$ có $\operatorname{rk} D(y) \leq r$ là đóng. Trên một tập đóng, hạng có thể nhỏ hơn hạng tại các điểm xung quanh, nhưng không bao giờ lớn hơn. Số chiều của đối đồng điều của một phức là một số trừ đi hai hạng. Vậy số chiều này chỉ có thể lớn hơn (@fig:cohb-ranks).

::: figure fig:cohb-ranks {fig=g14-cohb-ranks width=0.95}
Hai ánh xạ $K^0 \to K^1 \to K^2$ tại một điểm tổng quát $y$ và tại một điểm đặc biệt $y_0$. Phần sẫm của mỗi thanh là hạng của ánh xạ đi ra khỏi $K^i$ hoặc đi vào đó, và phần còn lại là $h^i$. Tại điểm đặc biệt, một hạng giảm đi $1$, và hai số $h^i$ cạnh nhau tăng thêm $1$.
:::

::: theorem thm:cohb-semicontinuity (Tính nửa liên tục) {lean="none: phát biểu dùng đối đồng điều mạch lạc của các cấu xạ riêng, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương, $f : X \to Y$ là một cấu xạ riêng và $\mathcal{F}$ là một bó mạch lạc trên $X$ phẳng trên $Y$.

1. Với mọi $i$ và $r$, tập $\{y \in Y : h^i(y, \mathcal{F}) \geq r\}$ là đóng trong $Y$. Nói cách khác, hàm $y \mapsto h^i(y, \mathcal{F})$ là nửa liên tục trên.
2. Hàm $y \mapsto \chi(X_y, \mathcal{F}_y) = \sum_i (-1)^ih^i(y, \mathcal{F})$ là hằng địa phương trên $Y$.
:::

Đây là **định lý nửa liên tục**.

::: proof
Cả hai khẳng định là địa phương trên $Y$. Vậy cho $Y = \operatorname{Spec} A$ với $A$ là Noether, và cho $K^\bullet$ là một phức như trong @thm:cohb-complex. Sau khi chuyển sang một tập mở nhỏ hơn, mọi $K^i$ đều tự do, với các hạng $k_i$ (@prop:flt-projective). Gọi $r_i(y)$ là hạng của $d^i \otimes \kappa(y)$, với $r_{-1}(y) = 0$. Theo @eq:cohb-universal,
$$ h^i(y) = k_i - r_i(y) - r_{i-1}(y) . $$ {#eq:cohb-ranks}
Vậy $h^i(y) \geq r$ khi và chỉ khi có các số nguyên $a, b \geq 0$ với $a + b = k_i - r$, $r_i(y) \leq a$ và $r_{i-1}(y) \leq b$. Với mỗi cặp trong số hữu hạn cặp $(a, b)$, đây là một điều kiện đóng. Trong tổng đan dấu của @eq:cohb-ranks, mỗi hạng $r_i(y)$ xuất hiện hai lần, với dấu ngược nhau. Vậy $\chi(X_y, \mathcal{F}_y) = \sum_i (-1)^ik_i$, và số này không phụ thuộc vào $y$.
:::

Nếu $h^i(y)$ nhảy tại một điểm thì ít nhất một trong hai số $h^{i-1}$ và $h^{i+1}$ cũng nhảy tại đó, vì một hạng $r_{i-1}$ hoặc $r_i$ giảm. Nói riêng, giả sử $h^i(y_0) = 0$. Khi đó $h^i(y) = 0$ với mọi $y$ trong một lân cận của $y_0$. Sự triệt tiêu là một điều kiện mở.

::: example ex:cohb-hankel (Hai bước nhảy có độ lớn khác nhau)
Cho $A = k[t]$, và xét các mở rộng $0 \to \mathcal{O}(-3) \to \mathcal{E} \to \mathcal{O}(1) \to 0$ trên $\mathbb{P}^1_A$. Các lớp của chúng nằm trong $H^1(\mathcal{O}(-4))$. Lấy lớp
$$ t \cdot x_0^{-3}x_1^{-1} + t \cdot x_0^{-2}x_1^{-2} + t^2 \cdot x_0^{-1}x_1^{-3} . $$
Cấu xạ nối $H^0(\mathcal{O}(1)) \to H^1(\mathcal{O}(-3))$ là phép nhân với lớp này. Ta dùng các cơ sở $x_0, x_1$ và $x_0^{-2}x_1^{-1}, x_0^{-1}x_1^{-2}$. Phép dựng của Mục 8.2 cũng dùng được như thế cho các cơ sở có nhiều phần tử. Vậy $K^\bullet$ là $A^2 \to A^2$ với ma trận
$$ D = \begin{pmatrix} t & t \\ t & t^2 \end{pmatrix} , \qquad \det D = t^2(t - 1) . $$ {#eq:cohb-hankel}

| thớ | hạng của $D$ | $h^0$ | $h^1$ | phân thớ |
| --- | --- | --- | --- | --- |
| $t \neq 0, 1$ | $2$ | $0$ | $0$ | $\mathcal{O}(-1) \oplus \mathcal{O}(-1)$ |
| $t = 1$ | $1$ | $1$ | $1$ | $\mathcal{O}(-2) \oplus \mathcal{O}$ |
| $t = 0$ | $0$ | $2$ | $2$ | $\mathcal{O}(-3) \oplus \mathcal{O}(1)$ |

Bậc $-2$ và số $h^0$ xác định phân thớ theo @thm:cpsp-splitting. Các tập $\{h^0 \geq 1\} = \{0, 1\}$ và $\{h^0 \geq 2\} = \{0\}$ là đóng, và $\chi = 0$ trên mọi thớ.
:::

Một chương trình có thể làm việc này cho mọi họ mở rộng của $\mathcal{O}(b)$ bởi $\mathcal{O}(a)$ trên $\mathbb{F}_p[t]$. Chương trình cần hạng của một ma trận tại mỗi điểm, và hạng trên $\mathbb{F}_p(t)$ cho điểm tổng quát.

```go file=examples/G14/basechange/basechange.go region=fibre
// Fibre returns h^0 and h^1 of the bundle E over the point t of F_p.
func (e Extension) Fibre(p, t int) (h0, h1 int) {
    return e.numbers(cech.Rank(p, e.At(p, t)))
}

// Generic returns h^0 and h^1 over the generic point, with the rank over F_p(t).
func (e Extension) Generic(p int) (h0, h1 int) {
    return e.numbers(rank(p, e.Matrix()))
}

// numbers returns h^0 and h^1 if the matrix has the rank r.
func (e Extension) numbers(r int) (h0, h1 int) { return e.B + 1 - r, -e.A - 1 - r }
```

## Đa thức Hilbert

Với một họ xạ ảnh, ta có thể áp dụng định lý cho mọi phép xoắn cùng một lúc.

::: corollary cor:cohb-hilbert (Đa thức Hilbert trong các họ phẳng) {lean="none: phát biểu dùng đặc trưng Euler của các bó mạch lạc trong một họ, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương, $X$ là một lược đồ con đóng của $\mathbb{P}^N_Y$, và $\mathcal{F}$ là một bó mạch lạc trên $X$ phẳng trên $Y$. Với mỗi $m \in \mathbb{Z}$, hàm $y \mapsto \chi(X_y, \mathcal{F}_y(m))$ là hằng địa phương trên $Y$. Nếu $Y$ là liên thông và $X$ là phẳng trên $Y$ thì mọi thớ $X_y \subseteq \mathbb{P}^N_{\kappa(y)}$ có cùng một đa thức Hilbert.
:::

::: proof
Bó $\mathcal{F}(m)$ đẳng cấu địa phương với $\mathcal{F}$, nên nó là phẳng trên $Y$, và thu hẹp của nó lên $X_y$ là $\mathcal{F}_y(m)$. Khẳng định thứ nhất là @thm:cohb-semicontinuity. Bây giờ cho $\mathcal{F} = \mathcal{O}_X$, cho $I$ là một iđêan thuần nhất xác định $X_y$, và đặt $S = \kappa(y)[x_0, \dots, x_N]$. Với mọi $m$ đủ lớn, các ánh xạ $S_m \to H^0(\mathcal{O}(m))$ và $I_m \to H^0(\widetilde{I}(m))$ là các đẳng cấu, và $H^1(\widetilde{I}(m)) = 0$ (@thm:sfin-gamma-star, @thm:sfin-serre). Vậy $H^0(X_y, \mathcal{O}(m)) = (S/I)_m$, và $H^i(X_y, \mathcal{O}(m)) = 0$ với $i > 0$. Do đó đa thức Hilbert của $X_y$ có giá trị $\chi(X_y, \mathcal{O}(m))$ tại mọi $m$ đủ lớn. Vì $Y$ là liên thông nên các đa thức của hai thớ có giá trị bằng nhau tại mọi $m$ đủ lớn. Vậy hai đa thức này bằng nhau.
:::

Điều này chứng minh @thm:flm-hilbert, mà G13 đã phát biểu không kèm chứng minh. Ta có thể đọc số chiều và bậc của một thớ từ đa thức Hilbert. Giống số học của một thớ được xác định bởi $\chi(\mathcal{O}_{X_y})$ và số chiều. Vậy cả ba số này không đổi trong một họ xạ ảnh phẳng trên một cơ sở liên thông.

## Số chiều hằng

Nếu $h^i(y)$ không nhảy thì ta có một kết quả mạnh hơn nhiều. Khi đó, trên một cơ sở rút gọn, các không gian $H^i(X_y, \mathcal{F}_y)$ lập thành một phân thớ vectơ.

::: theorem thm:cohb-grauert (Grauert) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao của các bó mạch lạc, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương rút gọn, $f : X \to Y$ là một cấu xạ riêng và $\mathcal{F}$ là một bó mạch lạc trên $X$ phẳng trên $Y$. Giả sử với một $i$ nào đó, hàm $y \mapsto h^i(y, \mathcal{F})$ là hằng địa phương.

1. Bó $R^if_\ast\mathcal{F}$ là tự do địa phương, và hạng của nó tại $y$ là $h^i(y, \mathcal{F})$.
2. Với mọi cấu xạ $g : Y' \to Y$, ánh xạ đổi cơ sở $g^\ast R^if_\ast\mathcal{F} \to R^if'_\ast\mathcal{F}'$ của @eq:cech-base-change là một đẳng cấu. Nói riêng, $R^if_\ast\mathcal{F} \otimes \kappa(y) \to H^i(X_y, \mathcal{F}_y)$ là một đẳng cấu với mỗi $y \in Y$.
:::

::: proof
Các khẳng định là địa phương trên $Y$ và $Y'$. Như trước, cho $Y = \operatorname{Spec} A$, với mọi $K^i$ tự do. Cho $y \in Y$. Theo nhận xét về các định thức con, ở gần $y$ mỗi hàm trong hai hàm $r_i$ và $r_{i-1}$ có giá trị ít nhất bằng giá trị tại $y$. Tổng $k_i - h^i$ của chúng là hằng ở gần $y$. Vậy cả hai hàm là hằng ở gần $y$, và ta thu nhỏ $Y$ để cả hai hàm là hằng.

*Các hạng tử trực tiếp.* Gọi $Q^{j+1}$ là đối hạt nhân của $d^j : K^j \to K^{j+1}$, với $j = i$ và $j = i - 1$. Thớ thặng dư $Q^{j+1} \otimes \kappa(y)$ có số chiều hằng $k_{j+1} - r_j$. Vì $Y$ là rút gọn nên $Q^{j+1}$ là tự do địa phương theo @thm:qcoh-constant-rank, và do đó nó là xạ ảnh. Vậy ảnh $I^{j+1}$ của $d^j$ là một hạng tử trực tiếp của $K^{j+1}$, và ảnh này cũng là xạ ảnh. Khi đó $K^j \to I^{j+1}$ chẻ ra, và hạt nhân $Z^i$ của $d^i$ là một hạng tử trực tiếp của $K^i$. Môđun $I^i \subseteq Z^i$ là một hạng tử trực tiếp của $K^i$, nên cũng là một hạng tử trực tiếp của $Z^i$. Ta được một phân tích
$$ K^i = I^i \oplus H \oplus P , \qquad Z^i = I^i \oplus H , \qquad d^i : P \cong I^{i+1} , $$ {#eq:cohb-grauert-split}
với các môđun xạ ảnh, và $H \cong H^i(K^\bullet)$.

*Phép đổi cơ sở.* Cho $A \to B$ là một đồng cấu. Các hạng tử trực tiếp vẫn là hạng tử trực tiếp sau khi lấy tích tensor với $B$. Vậy hạt nhân của $d^i \otimes B$ là $Z^i \otimes B$, và ảnh của $d^{i-1} \otimes B$ là $I^i \otimes B$. Do đó $H^i(K^\bullet \otimes B) = H \otimes B = H^i(K^\bullet) \otimes B$. Cùng với @eq:cohb-universal, điều này nói rằng ánh xạ $H^i(X, \mathcal{F}) \otimes_A B \to H^i(X_B, \mathcal{F}_B)$ là một đẳng cấu. Trên một tập mở afin $\operatorname{Spec} B$ của $Y'$, đây chính là ánh xạ đổi cơ sở, theo @thm:cech-direct-image. Với $B = \kappa(y)$, ta được hạng của $H$ tại $y$.
:::

Ở đây lược đồ $Y'$ là tùy ý. Nó có thể có các hàm lũy linh, và không nhất thiết là Noether. Nhưng $Y$ phải là rút gọn. Hãy thu hẹp họ của @ex:cohb-line-complex lên $Y = \operatorname{Spec} k[t]/(t^2)$. Lược đồ này chỉ có một điểm, nên $h^1$ là hằng. Nhưng $R^1f_\ast$ là môđun $k[t]/(t)$ trên $k[t]/(t^2)$, và môđun này không tự do.

::: example ex:cohb-cubics (Dạng vi phân trên một họ đường bậc ba)
Cho $k$ là một trường, và gọi $Y \subseteq \mathbb{A}^2_k$ là tập mở gồm mọi $(a, b)$ mà đường bậc ba
$$ y^2z = x^3 + axz^2 + bz^3 $$ {#eq:cohb-weierstrass}
là trơn. Với $\operatorname{char} k = 2$, tập này rỗng, nên ta cho $\operatorname{char} k \neq 2$. Gọi $X \subset \mathbb{P}^2_Y$ là họ các đường cong này, với $f : X \to Y$. Các mảnh $z = 1$ và $y = 1$ phủ $X$. Trong cả hai mảnh, phương trình là đơn khởi theo $x$, nên các hàm lập thành một môđun tự do trên vành các đa thức theo $a$, $b$ và tọa độ còn lại, ở gần mỗi điểm của $Y$. Do đó $f$ là phẳng, và nó là trơn theo @thm:flm-smooth. Vậy $\omega = \Omega_{X/Y}$ là một phân thớ đường trên $X$, và thu hẹp của nó lên $X_y$ là $\omega_{X_y}$ (@prop:smo-sheaf-rules). Theo @cor:smo-hypersurface, bó này là $\mathcal{O}_{X_y}$, nên $h^0(\omega_{X_y}) = 1$ với mọi $y \in Y$ (@prop:cpsp-hypersurface). Theo định lý Grauert, $f_\ast\omega$ là một phân thớ đường trên $Y$, và thớ thặng dư của nó tại $y$ là $H^0(X_y, \omega_{X_y})$.
:::

::: check chk:cohb-semicontinuity

1. Cho $h^0(y) = 3$ với $y$ tổng quát và $h^0(y_0) = 5$, đối với một họ phẳng các đường cong. Hiệu $h^1(y_0) - h^1(y)$ bằng bao nhiêu?
2. Trong chứng minh của @thm:cohb-grauert, giả thiết $Y$ là rút gọn được dùng ở đâu?
3. Cho $Y$ là rút gọn và liên thông, và cho $\mathcal{F}$ là phẳng trên $Y$ sao cho $h^i(y) = 0$ với mọi $i \neq 1$ và mọi $y$. Chỉ ra rằng $R^1f_\ast\mathcal{F}$ là tự do địa phương.
:::
