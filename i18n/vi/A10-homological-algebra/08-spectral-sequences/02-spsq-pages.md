---
title: "Các trang"
source: content/A10-homological-algebra/08-spectral-sequences/02-spsq-pages.md
source_hash: "a2c2aefe"
translator: agent
reviewed_by: ""
---

## Định nghĩa

Cho $\mathcal{A}$ là một phạm trù abel. Một họ các vật $E^{p,q}$ của $\mathcal{A}$ với $p, q \in \mathbb{Z}$ là một *vật song phân bậc*, và $p + q$ là *bậc toàn phần* của vị trí $(p, q)$.

::: definition def:spsq-spectral-sequence (Dãy phổ)
Một **dãy phổ** trong $\mathcal{A}$ bắt đầu ở $a \geq 0$ gồm các dữ liệu sau đây với mỗi số nguyên $r \geq a$:

1. một vật song phân bậc $E_r$, **trang** $r$ của dãy phổ;
2. các cấu xạ
$$ d_r\colon E_r^{p,q} \to E_r^{p+r,\,q-r+1} $$ {#eq:spsq-bidegree}
với mọi $p$ và $q$, với $d_rd_r = 0$;
3. các đẳng cấu từ đối đồng điều của $E_r$ đến $E_{r+1}$, tức là,
$$ E_{r+1}^{p,q} \cong \ker\left( d_r\colon E_r^{p,q} \to E_r^{p+r,\,q-r+1} \right) \big/ \operatorname{im}\left( d_r\colon E_r^{p-r,\,q+r-1} \to E_r^{p,q} \right) . $$ {#eq:spsq-next-page}

Một *cấu xạ* $f\colon E \to E'$ của các dãy phổ là một họ các cấu xạ $f_r\colon E_r^{p,q} \to E_r'^{p,q}$ giao hoán với các $d_r$, sao cho $f_{r+1}$ là cấu xạ mà $f_r$ cảm sinh trên đối đồng điều.
:::

::: lean def:spsq-spectral-sequence
:::

Vậy $d_r$ đi $r$ bước sang phải và $r - 1$ bước xuống dưới, và nó tăng bậc toàn phần thêm $1$. @fig:spsq-arrows cho thấy bốn trang đầu tiên. Một trang cùng vi phân của nó xác định trang tiếp theo, nhưng không xác định vi phân tiếp theo. Các vi phân là thông tin mới trên mỗi trang, và chúng là phần khó. Các đẳng cấu ở phần 3 thuộc về dữ liệu, và chúng tôi dùng chúng như các đẳng thức.

::: figure fig:spsq-arrows {fig=a10-spsq-arrows width=0.95}
Các vi phân $d_1$, $d_2$, $d_3$ và $d_4$ đi ra từ một vị trí. Các đường màu xám nối các vị trí có cùng bậc toàn phần. Mỗi mũi tên kết thúc trên đường kế tiếp.
:::

Nhiều dãy bắt đầu ở $a = 1$ hoặc $a = 2$. Với đồng điều, người ta viết các trang là $E^r_{p,q} = E_r^{-p,-q}$. Khi đó vi phân là $d^r\colon E^r_{p,q} \to E^r_{p-r,\,q+r-1}$. Nó đi sang trái và lên trên, và nó giảm bậc toàn phần đi $1$. Mỗi phát biểu dưới đây có một dạng cho đồng điều.

## Các chu trình và bờ sống lâu

Định nghĩa thay $E_r$ hết lần này đến lần khác bằng một thương con. Mọi thương con này đều có thể nhìn thấy bên trong trang đầu tiên.

::: proposition prop:spsq-cycles-boundaries (Mọi trang bên trong trang đầu tiên) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Tại mỗi vị trí $(p, q)$ có các vật con
$$ 0 = B_a \subseteq B_{a+1} \subseteq B_{a+2} \subseteq \cdots \subseteq Z_{a+2} \subseteq Z_{a+1} \subseteq Z_a = E_a^{p,q} $$ {#eq:spsq-chain}
với $E_r^{p,q} = Z_r^{p,q}/B_r^{p,q}$ với mọi $r \geq a$. Vi phân $d_r$ cảm sinh một đẳng cấu
$$ Z_r^{p,q}/Z_{r+1}^{p,q} \cong B_{r+1}^{p+r,\,q-r+1}/B_r^{p+r,\,q-r+1} . $$ {#eq:spsq-exchange}
:::

::: proof
Đặt $Z_a = E_a$ và $B_a = 0$. Giả sử $E_r = Z_r/B_r$ tại mọi vị trí. Các vật con của $Z_r/B_r$ tương ứng với các vật con của $Z_r$ chứa $B_r$. Cho $Z_{r+1}$ tương ứng với $\ker d_r$, và cho $B_{r+1}$ tương ứng với ảnh của $d_r$ đi đến vị trí này. Vì $d_rd_r = 0$, ta có $B_r \subseteq B_{r+1} \subseteq Z_{r+1} \subseteq Z_r$. Theo @eq:spsq-next-page, $E_{r+1}$ là $\ker d_r/\operatorname{im} d_r = Z_{r+1}/B_{r+1}$. Thương của $E_r^{p,q}$ theo $\ker d_r$ là $Z_r/Z_{r+1}$, và nó đẳng cấu với ảnh của $d_r$ tại đích, là $B_{r+1}/B_r$.
:::

Một phần tử của $Z_r$ *sống đến trang $r$*. Nó là một đối chu trình đối với mọi vi phân trước $d_r$. Theo @eq:spsq-exchange, mỗi mất mát đối chu trình tại một vị trí là một phần thêm vào của đối bờ tại một vị trí khác, như trong @fig:spsq-shrinking.

::: figure fig:spsq-shrinking {fig=a10-spsq-shrinking width=0.95}
Vật $E_a$ tại một vị trí. Từ phía trên, các đối chu trình $Z_r$ co lại, và từ phía dưới, các đối bờ $B_r$ lớn lên. Trang $r$ là phần nằm giữa chúng, và trang giới hạn là phần không bao giờ bị xóa.
:::

## Trang giới hạn

Giả sử tại vị trí $(p, q)$, mọi vi phân $d_r$ đi ra hoặc đi đến đều bằng $0$ từ một trang $r_0$ nào đó trở đi, trong đó $r_0$ có thể phụ thuộc vào vị trí. Khi đó $E_{r_0}^{p,q} = E_{r_0+1}^{p,q} = \cdots$, và chúng tôi gọi vật này là $E_\infty^{p,q}$. Nếu điều này đúng tại mỗi vị trí, thì các $E_\infty^{p,q}$ lập thành *trang giới hạn* $E_\infty$. Trong một phạm trù các môđun, một trang giới hạn tồn tại trong mọi trường hợp. Nó là $Z_\infty/B_\infty$ với $Z_\infty = \bigcap_r Z_r$ và $B_\infty = \bigcup_r B_r$, và nó khớp với định nghĩa thứ nhất ở những chỗ mà cả hai đều áp dụng được.

Một dãy phổ *ở góc phần tư thứ nhất* có $E_a^{p,q} = 0$ với $p < 0$ và với $q < 0$. Khi đó điều này đúng trên mọi trang.

::: proposition prop:spsq-first-quadrant (Giới hạn ở góc phần tư thứ nhất) {lean="none: phát biểu dùng sự hội tụ của một dãy phổ về một giới hạn có lọc, mà Mathlib không có"}
Trong một dãy phổ ở góc phần tư thứ nhất, $E_\infty^{p,q} = E_r^{p,q}$ với mọi $r \geq a$ sao cho $r > \max(p, q + 1)$.
:::

::: proof
Vi phân $d_r$ từ $(p, q)$ kết thúc ở hàng $q - r + 1$, và số này âm với $r > q + 1$. Vi phân đi đến $(p, q)$ bắt đầu ở cột $p - r$, và số này âm với $r > p$. Vậy cả hai bằng $0$ với mọi $r > \max(p, q + 1)$.
:::

Chẳng hạn, với $a = 2$ điều này cho $E_\infty^{1,0} = E_2^{1,0}$ và $E_\infty^{0,1} = E_3^{0,1}$. Một dãy phổ *suy biến* ở trang $s$ nếu $d_r = 0$ với mọi $r \geq s$. Khi đó $E_\infty = E_s$. Trong nhiều trường hợp, dạng của một trang buộc điều này xảy ra. Chẳng hạn, nếu mọi vị trí khác không của $E_s$ có bậc toàn phần chẵn, thì mỗi $d_r$ với $r \geq s$ bắt đầu hoặc kết thúc ở $0$.

::: example ex:spsq-pages (Các trang của phức mở đầu)
Các vòng của @sec:spsq-opening là các trang $E_0$, $E_1$, $E_2$ và $E_3$ của một dãy phổ. Trang $0$ gồm các tầng, và $d_0$ là vi phân bên trong một tầng. Các trang khác có các số chiều sau đây.

| Vị trí $(p, q)$ | $(0, 0)$ | $(0, 1)$ | $(1, 0)$ | $(2, -2)$ | $(2, -1)$ |
| --- | --- | --- | --- | --- | --- |
| Các lớp trong $E_1$ | $x_0, x_0'$ | $y_0$ | $y_1'$ | $x_2$ | $y_2$ |
| $\dim E_1$ | $2$ | $1$ | $1$ | $1$ | $1$ |
| $\dim E_2$ | $1$ | $1$ | $0$ | $1$ | $1$ |
| $\dim E_3$ | $0$ | $1$ | $0$ | $1$ | $0$ |

Ở đây $d_1\colon E_1^{0,0} \to E_1^{1,0}$ gửi $x_0'$ đến $y_1'$ và $x_0$ đến $0$. Vi phân $d_2\colon E_2^{0,0} \to E_2^{2,-1}$ gửi $x_0$ đến $y_2$. Từ trang $3$ trở đi mọi vi phân đều bằng $0$, vì chúng sẽ tăng $p$ thêm ít nhất $3$. Vậy $E_\infty = E_3$. Trong @eq:spsq-chain với $a = 1$, các đối chu trình tại $(0, 0)$ có $\dim Z_1 = 2$, $\dim Z_2 = 1$ và $Z_3 = 0$. Tại $(2, -1)$ các đối bờ có $B_1 = B_2 = 0$ và $\dim B_3 = 1$.
:::

::: check chk:spsq-pages
1. Trong một dãy ở góc phần tư thứ nhất bắt đầu ở $a = 2$, hãy liệt kê các vi phân có thể đi đến vị trí $(4, 0)$, cùng nguồn của chúng.
2. Một dãy phổ các không gian vectơ bắt đầu ở $a = 2$, và $E_2^{0,1}$ và $E_2^{2,0}$ có số chiều $1$. Mọi vị trí khác bằng $0$. Các trang giới hạn có thể có là gì?
3. Vì sao $E_{r+1} \cong E_r$ tại mọi vị trí, với các không gian vectơ hữu hạn chiều, kéo theo $d_r = 0$?
:::
