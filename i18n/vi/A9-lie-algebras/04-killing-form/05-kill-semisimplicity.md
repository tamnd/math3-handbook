---
title: "Tiêu chuẩn Cartan cho tính nửa đơn"
source: content/A9-lie-algebras/04-killing-form/05-kill-semisimplicity.md
source_hash: "b3e6d726"
translator: agent
reviewed_by: ""
---

Chương 3 gọi $L$ là nửa đơn khi $L \neq 0$ và $\operatorname{Rad} L = 0$.

## Các iđêan abel và căn của dạng

::: lemma lem:kill-abelian-ideal (Các iđêan abel trực giao với mọi thứ)
Cho $L$ là một đại số Lie trên một trường bất kỳ, và cho $I$ là một iđêan abel của $L$. Khi đó $I \subseteq \operatorname{rad} \kappa$.
:::

::: proof
Cho $x \in I$ và $y \in L$, và đặt $\varphi = \operatorname{ad} x \operatorname{ad} y$. Vì $I$ là một iđêan, $\varphi(L) \subseteq I$ và $\operatorname{ad} y(I) \subseteq I$. Vì $I$ là abel, $\operatorname{ad} x(I) = 0$. Vậy $\varphi^2(L) \subseteq \varphi(I) \subseteq \operatorname{ad} x(I) = 0$. Một ánh xạ lũy linh có vết $0$, nên $\kappa(x, y) = 0$.
:::

::: lean lem:kill-abelian-ideal
:::

::: lemma lem:kill-rad-solvable (Căn của dạng Killing giải được)
Cho $L$ là một đại số Lie trên $k \subseteq \mathbb{C}$. Khi đó $\operatorname{rad} \kappa$ là một iđêan giải được, nên $\operatorname{rad} \kappa \subseteq \operatorname{Rad} L$.
:::

::: proof
Đặt $S = \operatorname{rad} \kappa$. Nó là một iđêan theo @prop:kill-perp-ideal. Theo @prop:kill-ideal-restriction, $\kappa_S$ là thu hẹp của $\kappa$ lên $S$, và thu hẹp này bằng $0$. Vậy $S$ giải được theo @cor:kill-solvable-killing. Theo định nghĩa của $\operatorname{Rad} L$ nó nằm trong $\operatorname{Rad} L$.
:::

::: lean lem:kill-rad-solvable
:::

Với $\mathfrak{b}_2$ các số chiều là $2$ và $3$. Nhưng không gian này bằng $0$ khi và chỉ khi không gian kia cũng vậy, và đó là tiêu chuẩn.

## Tiêu chuẩn

::: theorem thm:kill-cartan-semisimple (Tiêu chuẩn Cartan cho tính nửa đơn)
Cho $L \neq 0$ là một đại số Lie trên $k \subseteq \mathbb{C}$. Khi đó $L$ nửa đơn khi và chỉ khi dạng Killing của nó không suy biến (@def:form-nondegenerate).
:::

::: lean thm:kill-cartan-semisimple
:::

Định lý này là **tiêu chuẩn Cartan cho tính nửa đơn**.

::: proof
Giả sử $L$ nửa đơn. Khi đó $\operatorname{rad} \kappa \subseteq \operatorname{Rad} L = 0$ theo @lem:kill-rad-solvable, nên $\kappa$ không suy biến.

Giả sử $\kappa$ không suy biến, và cho $I$ là một iđêan abel của $L$. Khi đó $I \subseteq \operatorname{rad} \kappa = 0$ theo @lem:kill-abelian-ideal. Vậy $L$ không có iđêan abel khác không, và nó nửa đơn theo @prop:nsol-no-abelian.
:::

Nửa sau của chứng minh không dùng giả thiết nào về trường: trên mọi trường, một đại số Lie $L \neq 0$ với dạng Killing không suy biến là nửa đơn. Nửa đầu không đúng trong đặc số $2$. @exr:kill-char-two chỉ ra rằng $\mathfrak{sl}_3$ trên một trường có đặc số $2$ là nửa đơn, dù dạng Killing $6\operatorname{tr}(xy)$ của nó bằng $0$ ở đó.

## Ví dụ

::: example ex:kill-semisimple (Các đại số của cuốn sách)
Cho $k \subseteq \mathbb{C}$.

1. Với $n \ge 2$, $\mathfrak{sl}_n$ là nửa đơn. Theo @prop:kill-sl-n ta cần $\operatorname{tr}(xy)$ không suy biến trên $\mathfrak{sl}_n$. Cho $x$ có vết $0$ và $\operatorname{tr}(xy) = 0$ với mọi $y$ có vết $0$. Điều này cũng đúng với $y = I$, và $\mathfrak{gl}_n = \mathfrak{sl}_n + kI$. Vậy $0 = \operatorname{tr}(xE_{ji}) = x_{ij}$ với mọi $i$ và $j$, và $x = 0$.
2. Với $n \ge 3$, $\mathfrak{so}_n$ là nửa đơn. Ở đây $\operatorname{tr}(x(E_{ij} - E_{ji})) = x_{ji} - x_{ij} = -2x_{ij}$, nên chỉ có $x = 0$ trực giao với mọi thứ, và hằng số $n - 2$ khác $0$.
3. Với $n \ge 1$, $\mathfrak{sp}_{2n}$ là nửa đơn. Không gian sinh phức của $\mathfrak{sp}_{2n}$ là cùng đại số ấy trên $\mathbb{C}$. Cùng với $x$ nó chứa $y = \bar{x}^{\mathsf T}$, vì $x = Jx^{\mathsf T}J$ cho $x^{\mathsf T} = JxJ$. Vậy nếu $x$ trực giao với $\mathfrak{sp}_{2n}$, thì $0 = \operatorname{tr}(x\bar{x}^{\mathsf T}) = \sum_{i,j} |x_{ij}|^2$, và $x = 0$.
4. Các đại số $\mathfrak{b}_2$, $\mathfrak{n}_3$ và $\mathfrak{gl}_n$ có dạng Killing suy biến, theo Mục 4.1 và Mục 4.3. Vậy chúng không nửa đơn.
:::

Khi $\kappa$ suy biến, căn của nó là một iđêan giải được khác không, và đại số tuyến tính trên $k$ tìm ra nó.

::: algorithm alg:kill-radical (Căn của dạng Killing)
Đầu vào: các hằng số cấu trúc trên $\mathbb{Q}$ của một đại số Lie $L$ có số chiều $d \ge 1$. Đầu ra: một cơ sở của $\operatorname{rad} \kappa$, và câu trả lời $L$ có nửa đơn hay không.

1. tìm ma trận $K$ của $\kappa$ bằng @alg:kill-gram.
2. đưa $K$ về dạng bậc thang rút gọn theo hàng trên $\mathbb{Q}$, và đọc ra một cơ sở của không gian các cột $v$ với $Kv = 0$.
3. trả về các phần tử của $L$ có các tọa độ này. Nếu không có phần tử nào, $L$ là nửa đơn. Nếu có thì không.
:::

Các tọa độ $v$ với $Kv = 0$ là các tọa độ của căn theo @def:form-nondegenerate, và câu trả lời ở bước 3 là @thm:kill-cartan-semisimple. Với $\mathfrak{gl}_2$ hàm `Radical` của gói Go trả về một vectơ duy nhất $(1, 0, 0, 1)$, tức ma trận đơn vị. Với $\mathfrak{n}_3$ nó trả về toàn bộ không gian.

::: check chk:kill-semisimplicity
1. Cho $L$ có số chiều $3$ trên $\mathbb{C}$ với $[t, u] = u$, $[t, v] = -v$ và $[u, v] = 0$. Tìm hạng của $\kappa$. $L$ có nửa đơn không?
2. Chứng minh rằng $Z(L) = 0$ với một $L$ nửa đơn, từ dạng Killing.
3. Cho $L$ nửa đơn trên $k \subseteq \mathbb{C}$. Ánh xạ $\operatorname{ad} \colon L \to \mathfrak{gl}(L)$ có đơn ánh không?
:::
