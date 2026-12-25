---
title: "Sự hội tụ"
source: content/A10-homological-algebra/08-spectral-sequences/04-spsq-convergence.md
source_hash: "75aa9115"
translator: agent
reviewed_by: ""
---

## Trang giới hạn là một trang của cái gì

Một *bộ lọc* giảm của một vật $H$ của $\mathcal{A}$ là một chuỗi các vật con $\cdots \supseteq F^pH \supseteq F^{p+1}H \supseteq \cdots$. Nó là *hữu hạn* nếu $F^sH = H$ và $F^tH = 0$ với các số $s \leq t$ nào đó. Các thương $F^pH/F^{p+1}H$ là các *tầng* của nó. Đối đồng điều của một phức có lọc $C$ có một bộ lọc như vậy: $F^pH^n(C)$ là ảnh của $H^n(F^pC)$.

::: definition def:spsq-convergence (Sự hội tụ) {lean="none: Mathlib không có sự hội tụ của một dãy phổ về một giới hạn có lọc"}
Cho $H^n$, với $n \in \mathbb{Z}$, là các vật với bộ lọc hữu hạn. Một dãy phổ $E$ **hội tụ** đến $H$ nếu trang giới hạn của nó tồn tại và có các đẳng cấu
$$ E_\infty^{p,q} \cong F^pH^{p+q} / F^{p+1}H^{p+q} $$ {#eq:spsq-convergence}
với mọi $p$ và $q$. Chúng tôi viết $E_a^{p,q} \Rightarrow H^{p+q}$, trong đó $E_a$ là trang đầu tiên hoặc một trang khác mà chúng tôi muốn nêu tên.
:::

Vậy đường chéo $p + q = n$ của trang giới hạn có các tầng của $H^n$. Vật con của $H^n$ ở đầu dưới bên phải, và thương ở đầu trên bên trái. @fig:spsq-filtration cho thấy điều này. Với phức của @sec:spsq-opening, mỗi đường chéo $n = 0$ và $n = 1$ có một lớp. Lớp $x_2$ tại $(2, -2)$ nói rằng $F^2H^0 = H^0$, và $y_0$ tại $(0, 1)$ nói rằng $F^1H^1 = 0$.

::: figure fig:spsq-filtration {fig=a10-spsq-filtration width=0.95}
Một đường chéo của một trang giới hạn ở góc phần tư thứ nhất. Vật tại $(3, 0)$ là vật con $F^3H^3$ của $H^3$, và mỗi bước lên phía trên bên trái thêm một tầng. Vật tại $(0, 3)$ là thương $H^3/F^1H^3$.
:::

Các đẳng cấu @eq:spsq-convergence thuộc về dữ liệu. Theo định nghĩa, các vật $H^n$ bất kỳ với bộ lọc hữu hạn là một giới hạn, nếu các tầng của chúng đẳng cấu với các $E_\infty^{p,n-p}$. Những giới hạn có ích đi kèm với một cách xây dựng. Chương 9 chứng minh rằng dãy phổ của một phức có lọc hội tụ đến đối đồng điều của phức đó, nếu bộ lọc là hữu hạn ở mỗi bậc.

Ở góc phần tư thứ nhất, $E_\infty^{p,n-p} = 0$ với $p < 0$ và với $p > n$. Vậy $F^pH^n$ không thay đổi ở dưới $p = 0$ hay ở trên $p = n + 1$, và
$$ H^n = F^0H^n \supseteq F^1H^n \supseteq \cdots \supseteq F^nH^n \supseteq F^{n+1}H^n = 0 . $$ {#eq:spsq-first-quadrant-filtration}
Vậy $H^n = 0$ với $n < 0$, và $H^0 = E_\infty^{0,0}$.

## Các cạnh

Cột $p = 0$ và hàng $q = 0$ là biên của góc phần tư thứ nhất. Từ trang $2$ trở đi, không vi phân khác không nào đi đến cột này, và không vi phân khác không nào đi ra từ hàng này. Vậy $E_\infty^{0,n}$ là một vật con của $E_2^{0,n}$, và $E_\infty^{n,0}$ là một thương của $E_2^{n,0}$.

::: proposition prop:spsq-edge (Các cấu xạ cạnh) {lean="none: phát biểu dùng sự hội tụ của một dãy phổ về một giới hạn có lọc, mà Mathlib không có"}
Cho $E_2^{p,q} \Rightarrow H^{p+q}$ ở góc phần tư thứ nhất. Có các cấu xạ
$$ E_2^{n,0} \to H^n \to E_2^{0,n} . $$ {#eq:spsq-edge}
Cấu xạ thứ nhất có ảnh $F^nH^n$ và hạt nhân $B_\infty^{n,0}$. Cấu xạ thứ hai có hạt nhân $F^1H^n$ và ảnh $Z_\infty^{0,n}$. Ở đây $Z_\infty$ và $B_\infty$ thuộc về dãy bắt đầu bằng trang $E_2$.
:::

Đây là các **cấu xạ cạnh**. Cấu xạ thứ nhất là hợp thành của toàn cấu $E_2^{n,0} \to E_\infty^{n,0}$ với $E_\infty^{n,0} \cong F^nH^n \subseteq H^n$. @exr:spsq-edge yêu cầu phần còn lại. Trong các ứng dụng, các cạnh thường là những ánh xạ đã biết, chẳng hạn một ánh xạ hạn chế hay một ánh xạ nâng trong đối đồng điều của nhóm. Khi đó dãy phổ đo xem chúng còn cách đẳng cấu bao xa. Trong @fig:spsq-edges, các vi phân cho thấy những lớp nào của các cạnh bị mất.

::: figure fig:spsq-edges {fig=a10-spsq-edges width=0.95}
Hai cạnh với $n = 3$. Hai vi phân đi đến $(3, 0)$, nên $E_\infty^{3,0}$ là một thương của $E_2^{3,0}$ và ánh xạ vào $H^3$. Ba vi phân đi ra từ $(0, 3)$, nên $E_\infty^{0,3}$ là một vật con của $E_2^{0,3}$, và $H^3$ ánh xạ lên nó.
:::

Nếu $E_2^{p,q} = 0$ với mọi $q > 0$, thì mỗi $H^n$ có một tầng, và $E_2^{n,0} \to H^n$ là một đẳng cấu. Điều tương tự đúng với $H^n \to E_2^{0,n}$ nếu cột $p = 0$ là cột duy nhất.

## Định lý so sánh

Cho $E$ hội tụ đến $H$ và $E'$ đến $H'$. Một cấu xạ $f\colon E \to E'$ và các cấu xạ $h^n\colon H^n \to H'^n$ là *tương thích* nếu $h^n$ ánh xạ $F^pH^n$ vào $F^pH'^n$ với mọi $p$, và các cấu xạ của các tầng là những cấu xạ mà $f$ cảm sinh trên các trang giới hạn.

::: theorem thm:spsq-mapping (So sánh các dãy phổ) {lean="none: phát biểu dùng sự hội tụ của một dãy phổ về một giới hạn có lọc, mà Mathlib không có"}
Cho $f$ và $h$ tương thích, trong đó $E$ và $E'$ hội tụ đến $H$ và $H'$.

1. Nếu $f_\infty$ là đơn cấu (toàn cấu) tại mọi vị trí có bậc toàn phần $n$, thì $h^n$ là đơn cấu (toàn cấu).
2. Nếu $f_r\colon E_r \to E_r'$ là một đẳng cấu tại mọi vị trí với một $r$ nào đó, thì mọi $h^n$ là đẳng cấu.
:::

::: proof
Với phần 1, xét các biểu đồ
$$ \begin{array}{ccccccccc} 0 & \to & F^{p+1}H^n & \to & F^pH^n & \to & E_\infty^{p,n-p} & \to & 0 \\ & & \downarrow & & \downarrow & & \downarrow & & \\ 0 & \to & F^{p+1}H'^n & \to & F^pH'^n & \to & E_\infty'^{p,n-p} & \to & 0 \end{array} $$ {#eq:spsq-comparison}
với mọi $p$. Với $p$ lớn, các vật ở bên trái bằng $0$. Nếu cấu xạ bên trái và cấu xạ bên phải là đơn cấu, thì cấu xạ ở giữa cũng vậy, theo bổ đề con rắn (@thm:chcx-snake), và điều tương tự đúng với toàn cấu. Bằng quy nạp, $F^pH^n \to F^pH'^n$ là đơn cấu (toàn cấu) với mọi $p$, từ $p$ lớn xuống đến một chỉ số với $F^pH^n = H^n$ và $F^pH'^n = H'^n$.

Với phần 2, một cấu xạ phức là đẳng cấu ở mỗi bậc thì là một đẳng cấu trên đối đồng điều. Vậy $f_{r+1}$ là một đẳng cấu, và bằng quy nạp mọi $f_s$ với $s \geq r$ cũng vậy. Theo ký hiệu của @prop:spsq-cycles-boundaries, với $a = r$, cấu xạ $f_r$ đồng nhất các $Z_s$ và các $B_s$ của hai dãy. Vậy $f_\infty$ là một đẳng cấu, và phần 1 áp dụng được.
:::

Định lý cần các cấu xạ $h^n$. Hai dãy phổ có các trang đẳng cấu có thể có các giới hạn khác nhau, như @sec:spsq-extension cho thấy. Mệnh đề đảo của phần 2 là sai: $h$ có thể là một đẳng cấu khi không $f_r$ nào là đẳng cấu (@exr:spsq-limit-iso).

::: check chk:spsq-convergence
1. Cho $E_2^{p,q} \Rightarrow H^{p+q}$ ở góc phần tư thứ nhất, với các không gian vectơ hữu hạn chiều. Chỉ ra rằng $\dim H^n \leq \sum_{p+q=n} \dim E_2^{p,q}$. Khi nào có đẳng thức với mọi $n$?
2. Những vật nào của $E_2$ xác định $H^1$ sai khác một mở rộng?
3. Một dãy ở góc phần tư thứ nhất có $H^n = 0$ với mọi $n > 0$. Bạn biết gì về $E_\infty$?
:::
