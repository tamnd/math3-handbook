---
title: "Bài toán mở rộng"
source: content/A10-homological-algebra/08-spectral-sequences/06-spsq-extension.md
source_hash: "425cb24a"
translator: agent
reviewed_by: ""
---

## Một trang và hai nhóm

Một trang giới hạn cho các tầng của $H^n$. Nó không nói các tầng được ghép lại với nhau như thế nào. Tìm $H^n$ từ các tầng của nó là **bài toán mở rộng**.

::: example ex:spsq-extension (Một trang và hai nhóm)
Cho $A$ là một nhóm abel với một nhóm con $F^1A$, và cho $C$ là phức có $A$ ở bậc $1$ và $0$ ở mọi bậc khác. Đặt $F^0C = C$, cho $F^1C$ là phức có $F^1A$ ở bậc $1$, và $F^2C = 0$. Khi đó $E_1^{0,1} = A/F^1A$ và $E_1^{1,0} = F^1A$, và mọi vi phân bằng $0$. Giới hạn là $H^1 = A$.

Với $A = \mathbb{Z}/4$ có $F^1A = \{0, 2\}$, và với $A = \mathbb{Z}/2 \oplus \mathbb{Z}/2$ có $F^1A = 0 \oplus \mathbb{Z}/2$, các trang giống nhau. Tất cả đều có $\mathbb{Z}/2$ tại $(0, 1)$ và tại $(1, 0)$, và các vi phân bằng $0$. Các giới hạn thì khác nhau, như @fig:spsq-extension cho thấy.
:::

::: figure fig:spsq-extension {fig=a10-spsq-extension width=0.95}
Một trang giới hạn và hai nhóm. Trong cả hai nhóm, các chấm đặc lập thành nhóm con $F^1$. Các mũi tên có màu cho thấy phải cộng một phần tử ở ngoài $F^1$ bao nhiêu lần để đến $0$: bốn lần trong $\mathbb{Z}/4$, và hai lần trong $\mathbb{Z}/2 \oplus \mathbb{Z}/2$.
:::

Đôi khi các tầng là đủ.

::: proposition prop:spsq-no-extension (Khi các tầng là đủ) {lean="none: phát biểu dùng sự hội tụ của một dãy phổ về một giới hạn có lọc, mà Mathlib không có"}
Cho $E_2^{p,q} \Rightarrow H^{p+q}$ là một dãy phổ các môđun trên một vành $R$, và cố định $n$.

1. Nếu một tầng $E_\infty^{p,n-p}$ khác không và mọi tầng khác bằng $0$, thì $H^n$ đẳng cấu với tầng đó.
2. Nếu các tầng là hữu hạn, thì $\lvert H^n \rvert$ là tích của các cấp của chúng.
3. Nếu mọi tầng là môđun xạ ảnh, hoặc nếu chúng hữu hạn và các cấp của chúng đôi một nguyên tố cùng nhau, thì $H^n$ đẳng cấu với tổng trực tiếp của chúng.
:::

::: proof
Ở phần 1, bộ lọc có một bước, từ $0$ đến $H^n$. Phần 2 là $\lvert F^pH^n \rvert = \lvert F^{p+1}H^n \rvert \cdot \lvert E_\infty^{p,n-p} \rvert$, áp dụng cho mỗi bước. Với phần 3, hãy xem $0 \to F^{p+1}H^n \to F^pH^n \to E_\infty^{p,n-p} \to 0$. Nếu thương là xạ ảnh, dãy chẻ ra. Bây giờ cho cấp $u$ của nhóm con và cấp $v$ của thương nguyên tố cùng nhau, với $1 = au + bv$. Phép nhân với $bv$ trên $F^pH^n$ là $R$-tuyến tính. Nó ánh xạ vào $F^{p+1}H^n$, vì $v$ triệt tiêu thương. Trên $F^{p+1}H^n$ nó là ánh xạ đồng nhất, vì $bv = 1 - au$. Vậy dãy chẻ ra. Bằng quy nạp từ $p$ lớn đi xuống, $F^pH^n$ là tổng trực tiếp của các tầng của nó.
:::

Vậy trên một trường, các số chiều của trang giới hạn xác định $H^n$ sai khác một đẳng cấu. Theo cách này, nhiều cấu trúc hơn có thể giải quyết một trường hợp. Nếu các nhóm trong @ex:spsq-extension là các môđun trên $\mathbb{Z}/2$, thì $\mathbb{Z}/4$ là không thể.

## Các tích

Nhiều giới hạn là các vành, chẳng hạn đối đồng điều của một nhóm với tích cup. Một vành phân bậc $H$ có một *bộ lọc nhân tính* nếu $F^pH^m \cdot F^{p'}H^n \subseteq F^{p+p'}H^{m+n}$. Khi đó tích của $H$ cảm sinh một tích của các tầng của nó.

::: definition def:spsq-multiplicative (Dãy phổ có tích) {lean="none: Mathlib không có các dãy phổ có tích"}
Một **dãy phổ nhân tính** là một dãy phổ các môđun trên một vành giao hoán với các tích song tuyến tính kết hợp
$$ E_r^{p,q} \times E_r^{p',q'} \to E_r^{p+p',\,q+q'} $$
trên mỗi trang, sao cho
$$ d_r(xy) = d_r(x)\,y + (-1)^{p+q}\,x\,d_r(y) \quad \text{với } x \in E_r^{p,q} , $$ {#eq:spsq-leibniz}
và sao cho tích trên $E_{r+1}$ là tích mà tích trên $E_r$ cảm sinh. Nó *hội tụ* đến một vành phân bậc $H$ với một bộ lọc nhân tính nếu các đẳng cấu @eq:spsq-convergence tương thích với các tích của các tầng.
:::

Theo @eq:spsq-leibniz, tích của hai đối chu trình là một đối chu trình, và tích của một đối chu trình với một đối bờ là một đối bờ. Vậy $E_{r+1}$ thừa hưởng một tích. Với một tập các phần tử sinh của vành $E_r$, quy tắc này cho $d_r$ trên toàn bộ $E_r$.

::: example ex:spsq-leibniz (Một giá trị và mọi vi phân)
Cho $K$ là một trường có đặc số $0$. Một dãy phổ nhân tính ở góc phần tư thứ nhất có
$$ E_2 = K[u] \otimes_K (K \oplus Kz) , \qquad z^2 = 0 , \quad uz = zu , $$
với $u$ tại vị trí $(0, 2)$ và $z$ tại $(3, 0)$. Giới hạn của nó là $K$ ở bậc $0$. Trang này có cơ sở $u^m$ tại $(0, 2m)$ và $u^mz$ tại $(3, 2m)$. Chỉ hai cột khác không, và khoảng cách giữa chúng là $3$. Vậy chỉ $d_3$ có thể khác không, và $d_3u = cz$ với một $c \in K$ nào đó.

Vị trí $(3, 0)$ phải trở thành $0$, nên $c \neq 0$. Ta thay $z$ bằng $cz$ và được $d_3u = z$. Bậc toàn phần của $u$ là chẵn, nên @eq:spsq-leibniz cho, bằng quy nạp,
$$ d_3(u^m) = m\,u^{m-1}z , \qquad d_3(u^mz) = m\,u^{m-1}z^2 = 0 . $$ {#eq:spsq-power-rule}
Trong đặc số $0$ đây là một đẳng cấu từ $Ku^m$ đến $Ku^{m-1}z$ với mọi $m \geq 1$. Vậy $E_4 = K$ tại $(0, 0)$, đúng như giới hạn. Một giá trị của vi phân xác định mọi giá trị khác.

Trong đặc số $\ell > 0$, cũng trang này với $d_3u = z$ có $d_3(u^\ell) = 0$, và các lớp $u^{\ell m}$ và $u^{\ell m - 1}z$ với $m \geq 1$ sống sót. Vậy giới hạn của nó lớn hơn.
:::

Quy tắc @eq:spsq-power-rule là đạo hàm của một lũy thừa, như trong phức đầu tiên của Chương 1. Trang này là một phức có lọc. Lấy vành $K[u] \oplus K[u]z$ với $du = z$, và cho $F^p$ gồm các phần tử của các cột $p$ trở lên.

Tích của trang giới hạn không phải là tích đầy đủ của giới hạn. Nếu một tích $xy$ trong $H$ nằm ở một bước nhỏ hơn của bộ lọc so với dự kiến, thì ảnh của nó trong tầng bằng $0$.

::: example ex:spsq-two-rings (Một trang và hai vành)
Cho $H = K[t]/(t^4)$ với $t$ ở bậc $2$, và đặt $F^0H = H$, $F^1H = F^2H = (t^2)$ và $F^3H = 0$. Bộ lọc này là nhân tính, vì $t^4 = 0$. Các tầng có cơ sở $1$, $t$, $t^2$, $t^3$ tại các vị trí $(0, 0)$, $(0, 2)$, $(2, 2)$, $(2, 4)$. Bình phương của lớp của $t$ nằm trong tầng tại $(0, 4)$, và tầng này bằng $0$.

Cho $H' = K[x, y]/(x^2, y^2)$ với $x$ ở bậc $2$ và $y$ ở bậc $4$. Đặt $F^1H' = F^2H' = (y)$ và $F^3H' = 0$. Các tầng có cơ sở $1$, $x$, $y$, $xy$ tại cùng các vị trí đó. Trong cả hai trường hợp, trang giới hạn là vành $K[x, y]/(x^2, y^2)$. Nhưng mọi phần tử bậc $2$ trong $H'$ có bình phương bằng $0$, còn trong $H$ ta có $t^2 \neq 0$.
:::

Vậy một hệ thức $x^2 = 0$ trên trang giới hạn chỉ nói rằng $x^2$ nằm ở một bước sau của bộ lọc. Ta phải tìm các tích mà trang này che giấu bằng một cách khác.

::: check chk:spsq-extension
1. Trên một trang giới hạn, đường chéo của $H^2$ có $\mathbb{Z}/2$ tại $(0, 2)$, $\mathbb{Z}/3$ tại $(1, 1)$ và $\mathbb{Z}$ tại $(2, 0)$. Những nhóm $H^2$ nào là có thể?
2. Cũng câu hỏi đó với $\mathbb{Z}$ tại $(0, 2)$ và $\mathbb{Z}/2$ tại $(2, 0)$, và $0$ tại $(1, 1)$.
3. Trong một dãy phổ nhân tính, cho $x$ có bậc toàn phần lẻ. Tìm $d_r(x^2)$ nếu $x$ giao hoán với $d_rx$.
:::
