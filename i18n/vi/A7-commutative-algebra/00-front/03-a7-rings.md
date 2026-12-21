---
title: "Các vành của cuốn sách này"
source: content/A7-commutative-algebra/00-front/03-a7-rings.md
source_hash: "63beee4b"
translator: agent
reviewed_by: ""
---

Các vành của trang này xuất hiện suốt cuốn sách. Mỗi chương gặp chúng trước khi phát biểu một định lý, và mỗi định lý được kiểm tra trên chúng. Trang này cho mỗi vành cùng một hình vẽ phổ của nó, số chiều của nó và các chương dùng nó. Khi một vành có ít phần tử khả nghịch, phần tử lũy linh hay phần tử lũy đẳng, trang này liệt kê chúng. @fig:a7-spectra vẽ phổ của các vành số, và @fig:a7-curves vẽ các điểm thực của các vành của đường cong và mặt. Gói Go `examples/A7/rings` kiểm tra các con số của trang này: các phần tử khả nghịch, lũy linh và lũy đẳng của $\mathbb{Z}/n$, các thớ của các vành bậc hai, các hàm Hilbert, các độ dài và các nghiệm $p$-adic.

::: figure fig:a7-spectra {fig=a7-front-spectra width=0.95}
Phổ của các vành số. Mỗi chấm là một iđêan tối đại, và nhãn $(0)$ đánh dấu điểm tổng quát của một miền nguyên. Hàng trên: $\operatorname{Spec} \mathbb{Z}$, rồi $\operatorname{Spec} \mathbb{Z}/12$ với hai điểm của nó, và ánh xạ $\operatorname{Spec} \mathbb{Z}[i] \to \operatorname{Spec} \mathbb{Z}$ với các thớ của nó trên 2, 3 và 5. Một vòng quanh một chấm đánh dấu một điểm được đếm hai lần: vành địa phương của $\mathbb{Z}/12$ tại $(2)$ là $\mathbb{Z}/4$, và $(2) = (1 + i)^2$ trong $\mathbb{Z}[i]$. Hàng dưới: $\operatorname{Spec} \mathbb{Z}[x]$ theo cách Mumford vẽ, với các thớ trên 2, 3, 5 và 7, thớ tổng quát trên $(0)$ vẽ nét đứt, và đường thẳng $V(x)$. Cuối cùng là phổ của $\mathbb{Z}_{(p)}$, $\mathbb{Z}_p$ và $k[[x]]$, mỗi phổ có một điểm đóng và một điểm tổng quát.
:::

::: figure fig:a7-curves {fig=a7-front-curves width=0.95}
Các điểm thực của sáu vành của đường cong và mặt. (a) Đường cong nút $y^2 = x^3 + x^2$, tự cắt tại gốc tọa độ. (b) Đường cong lùi $y^2 = x^3$. (c) Hai trục $xy = 0$. (d) Iđêan $(x^2, xy)$: các không điểm của nó là trục $y$, và vòng tròn đánh dấu điểm nhúng tại gốc tọa độ. (e) Nón $xz = y^2$, một nón kép có đỉnh tại gốc tọa độ. (f) Đường bậc ba xoắn $(t, t^2, t^3)$ trong không gian, với bóng của nó, parabol $y = x^2$, vẽ nét đứt trong mặt phẳng $z = 0$.
:::

## Các số nguyên $\mathbb{Z}$

Các iđêan nguyên tố của $\mathbb{Z}$ là $(0)$ và các iđêan $(p)$ với $p$ là một số nguyên tố. Các iđêan $(p)$ là các điểm đóng, và $(0)$ là điểm tổng quát: bao đóng của nó là toàn bộ phổ. Các xích iđêan nguyên tố dài nhất là $(0) \subset (p)$, nên $\dim \mathbb{Z} = 1$. Các phần tử khả nghịch là $\pm 1$, phần tử lũy linh duy nhất là 0, và các phần tử lũy đẳng duy nhất là 0 và 1. Mọi chương đều dùng $\mathbb{Z}$.

## Các vành $\mathbb{Z}/n$ và $\mathbb{Z}/12$

Các iđêan nguyên tố của $\mathbb{Z}/n$ là các iđêan $(p)$ với $p$ là một số nguyên tố chia hết $n$, và mỗi iđêan đó là tối đại, nên $\dim \mathbb{Z}/n = 0$. Nếu $n$ có $r$ ước nguyên tố phân biệt, thì $\mathbb{Z}/n$ có $2^r$ phần tử lũy đẳng. Các phần tử lũy linh là các bội của tích các số nguyên tố này, nên có $n/\operatorname{rad}(n)$ phần tử như vậy. Ở đây $\operatorname{rad}(n)$ là tích các số nguyên tố phân biệt chia hết $n$.

$\mathbb{Z}/12$ là vành đầu tiên có phần tử lũy linh và phần tử lũy đẳng khác 0 và 1. Sáu iđêan của nó là $(d)$ với $d = 1, 2, 3, 4, 6, 12$, và hai iđêan nguyên tố của nó là $(2)$ và $(3)$. Các phần tử khả nghịch là 1, 5, 7 và 11, các phần tử lũy linh là 0 và 6, và các phần tử lũy đẳng là 0, 1, 4 và 9. Phần tử lũy đẳng 9 bằng 1 modulo 4 và bằng 0 modulo 3, và nó tách $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$. Điểm $(2)$ được đếm hai lần, vì vành địa phương $\mathbb{Z}/4$ của nó có phần tử lũy linh 2. Các Chương 1 đến 4 dùng các vành này, và Chương 3 tách mọi vành Artin theo cùng cách đó.

## Vành đa thức $\mathbb{Z}[x]$

$\mathbb{Z}[x]$ có số chiều 2, với xích $(0) \subset (p) \subset (p, x)$. Các iđêan nguyên tố của nó có ba loại. Loại thứ nhất là $(0)$. Loại thứ hai là một iđêan chính $(p)$ với $p$ nguyên tố, hoặc $(f)$ với $f$ bất khả quy có bậc dương. Loại thứ ba là một iđêan tối đại $(p, f)$, trong đó $f$ là đa thức đơn khởi và bất khả quy modulo $p$. Các iđêan nguyên tố chứa $p$ tạo thành thớ trên $p$, một bản sao của $\operatorname{Spec} \mathbb{F}_p[x]$. Các iđêan nguyên tố giao với $\mathbb{Z}$ chỉ tại 0 tạo thành thớ tổng quát, một bản sao của $\operatorname{Spec} \mathbb{Q}[x]$. Các phần tử khả nghịch là $\pm 1$. Các Chương 1, 6 và 7 dùng $\mathbb{Z}[x]$.

## Mặt phẳng $k[x, y]$, đường cong nút, đường cong lùi và hai trục

Cho $k$ là một trường đóng đại số có đặc số 0. $k[x, y]$ có số chiều 2, và các phần tử khả nghịch của nó là các hằng số khác không. Các iđêan tối đại của nó là các iđêan $(x - a, y - b)$, mỗi iđêan ứng với một điểm của mặt phẳng. Các iđêan nguyên tố khác của nó là $(0)$ và các iđêan $(f)$ với $f$ bất khả quy.

Đường cong nút là $A = k[x, y]/(y^2 - x^3 - x^2)$. Nó là một miền nguyên có số chiều 1. Tại gốc tọa độ, các hạng tử bậc thấp nhất của phương trình là $y^2 - x^2 = (y - x)(y + x)$, nên đường cong có hai tiếp tuyến tại đó. Đường cong lùi là $A = k[x, y]/(y^2 - x^3)$, một miền nguyên có số chiều 1. Ánh xạ $x \mapsto t^2$, $y \mapsto t^3$ biến nó thành vành $k[t^2, t^3]$, và bao đóng nguyên của nó là $k[t]$. Với đường cong nút và với đường cong lùi, với $\mathfrak{m} = (x, y)$, độ dài của $A/\mathfrak{m}^n$ là $2n - 1$. Chương 9 đọc ra từ đó rằng bội tại gốc tọa độ là 2. Hai trục là $A = k[x, y]/(xy)$, một vành có số chiều 1 không phải là miền nguyên. Các iđêan nguyên tố tối tiểu của nó là $(x)$ và $(y)$, và hai thành phần của nó gặp nhau tại gốc tọa độ. Độ dài của $A/\mathfrak{m}^n$ lại là $2n - 1$.

Đường cong nút được dùng trong các Chương 9, 11 và 13, và đường cong lùi trong các Chương 5, 6, 9, 11 và 13. Hai trục được dùng trong các Chương 1, 2, 4, 9 và 12.

## Nón $xz = y^2$

Nón là $A = k[x, y, z]/(xz - y^2)$, một miền nguyên có số chiều 2. Ánh xạ $x \mapsto s^2$, $y \mapsto st$, $z \mapsto t^2$ biến nó thành vành $k[s^2, st, t^2]$. Các dạng bậc $n$ trong $A$ có cơ sở $s^{2n}, s^{2n - 1}t, \dots, t^{2n}$, nên hàm Hilbert là $2n + 1$. Iđêan nguyên tố $(x, y)$ là iđêan của một đường thẳng trên nón. Nó có độ cao 1, và nó không phải là iđêan chính. Tại đỉnh, $\mathfrak{m}/\mathfrak{m}^2$ có số chiều 3, lớn hơn số chiều 2 của nón, nên đỉnh là điểm kỳ dị. Gradient $(z, -2y, x)$ của $xz - y^2$ chỉ triệt tiêu tại đỉnh, nên mọi điểm khác đều trơn. Các Chương 4, 9 và 11 dùng nón.

## Đường bậc ba xoắn

Đường bậc ba xoắn là đường cong $(t, t^2, t^3)$ trong không gian. Iđêan của nó trong $k[x, y, z]$ là $(y - x^2, z - x^3)$, và vành của nó là $k[t]$, có số chiều 1. Bao đóng của nó trong không gian xạ ảnh là tập các điểm $(w : x : y : z) = (s^3 : s^2t : st^2 : t^3)$, và đường cong trong không gian là phần ứng với $w = 1$. Iđêan thuần nhất của bao đóng này trong $k[w, x, y, z]$ được sinh bởi các định thức con cấp $2 \times 2$ của
$$\begin{pmatrix} w & x & y \\ x & y & z \end{pmatrix},$$
tức là $wy - x^2$, $wz - xy$ và $xz - y^2$. Vành thương là $k[s^3, s^2t, st^2, t^3]$, và các dạng bậc $n$ của nó là các dạng bậc $3n$ theo $s$ và $t$. Vậy hàm Hilbert của nó là $3n + 1$. Iđêan thuần nhất có độ cao 2, và Chương 7 chứng minh rằng không có hai phần tử nào của nó sinh ra nó. Các Chương 7, 9, 11 và 13 dùng đường bậc ba xoắn.

## Vành $k[x, y]/(x^2, xy)$

Cho $A = k[x, y]/(x^2, xy)$. Căn lũy linh của nó là $(x)$, và ở đây $(x)$ là đường thẳng $kx$, vì $x^2 = xy = 0$. Vậy $\operatorname{Spec} A$ là trục $y$, và $\dim A = 1$. Iđêan có phân tích nguyên sơ $(x^2, xy) = (x) \cap (x^2, y)$. Iđêan nguyên tố $(x)$ là tối tiểu và $(x, y)$ là nhúng, nên gốc tọa độ là một điểm nhúng trên trục $y$. Các phần tử khả nghịch là $c + \lambda x$ với $c \neq 0$, các phần tử lũy linh là $\lambda x$, và các phần tử lũy đẳng là 0 và 1. Hàm Hilbert là $1, 2, 1, 1, 1, \dots$: ở bậc 1 có các dạng $x$ và $y$, và ở mỗi bậc cao hơn chỉ có $y^n$. Các Chương 1, 2, 3, 4 và 9 dùng vành này.

## Các số nguyên Gauss $\mathbb{Z}[i]$

$\mathbb{Z}[i]$ là một miền iđêan chính có số chiều 1, và các phần tử khả nghịch của nó là $\pm 1$ và $\pm i$. Thớ của $\operatorname{Spec} \mathbb{Z}[i] \to \operatorname{Spec} \mathbb{Z}$ trên $p$ đến từ các nghiệm của $x^2 + 1$ modulo $p$. Trên 2 có một điểm $(1 + i)$, và $(2) = (1 + i)^2$. Trên một số nguyên tố $p \equiv 3 \pmod 4$ có một điểm $(p)$. Trên một số nguyên tố $p \equiv 1 \pmod 4$ có hai điểm, như $(2 + i)$ và $(2 - i)$ trên 5. Các Chương 2, 5 và 10 dùng $\mathbb{Z}[i]$.

## Vành $\mathbb{Z}[\sqrt{-5}]$

$\mathbb{Z}[\sqrt{-5}]$ là một miền Dedekind có số chiều 1, và các phần tử khả nghịch của nó là $\pm 1$. Chuẩn $a^2 + 5b^2$ không nhận giá trị 2 hay 3, nên $2$, $3$ và $1 \pm \sqrt{-5}$ bất khả quy, và $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ có hai cách phân tích. Các iđêan phân tích theo một cách duy nhất: $(2) = (2, 1 + \sqrt{-5})^2$ và $(3) = (3, 1 + \sqrt{-5})(3, 1 - \sqrt{-5})$. Trên 5 có một điểm $(\sqrt{-5})$, và trên 7 có hai điểm. Iđêan $(2, 1 + \sqrt{-5})$ không phải là iđêan chính, và nhóm lớp là $\mathbb{Z}/2$. Các Chương 2, 5 và 10 dùng vành này.

## Vành $\mathbb{Z}[(1 + \sqrt{-3})/2]$

Cho $\omega = (1 + \sqrt{-3})/2$, một nghiệm của $x^2 - x + 1$. Vành $\mathbb{Z}[\omega]$ là bao đóng nguyên của $\mathbb{Z}$ trong $\mathbb{Q}(\sqrt{-3})$, và nó lớn hơn $\mathbb{Z}[\sqrt{-3}]$. Nó là một miền iđêan chính có số chiều 1. Các phần tử khả nghịch của nó là sáu lũy thừa của $\omega$, tức các căn bậc sáu của đơn vị. Số nguyên tố 2 vẫn nguyên tố, $(3) = (\sqrt{-3})^2$, và $7 = (2 + \omega)(3 - \omega)$ tách thành hai điểm. Chương 5 mở đầu với vành này.

## Các vành địa phương $\mathbb{Z}_{(p)}$, $\mathbb{Z}_p$ và $k[[x]]$

$\mathbb{Z}_{(p)}$ là vành các phân số $a/b$ với $p \nmid b$. Nó là một vành định giá rời rạc có số chiều 1, với hai iđêan nguyên tố, $(0)$ và $(p)$. Các phần tử khả nghịch của nó là các phân số $a/b$ với $p \nmid a$ và $p \nmid b$. Các Chương 2, 10 và 11 dùng nó.

Vành $\mathbb{Z}_p$ các số nguyên $p$-adic là phép bổ sung đầy đủ của $\mathbb{Z}_{(p)}$. Nó cũng là một vành định giá rời rạc với hai iđêan nguyên tố $(0)$ và $(p)$, và các phần tử khả nghịch của nó là các số nguyên $p$-adic không chia hết cho $p$. Modulo $5$, $5^2$, $5^3$, $5^4$, $5^5$ và $5^6$, phương trình $x^2 = -1$ có các nghiệm 2, 7, 57, 182, 2057 và 14557, và mỗi nghiệm nâng nghiệm trước nó. Phương pháp Hensel của Mục 8.8 tiếp tục xích này, nên $-1$ là một bình phương trong $\mathbb{Z}_5$. Chương 8 dùng $\mathbb{Z}_p$.

Vành $k[[x]]$ các chuỗi lũy thừa trên một trường là một vành định giá rời rạc với hai iđêan nguyên tố $(0)$ và $(x)$. Một chuỗi là khả nghịch đúng khi hạng tử hằng của nó khác 0. Chẳng hạn, $1/(1 - x - x^2) = 1 + x + 2x^2 + 3x^3 + 5x^4 + 8x^5 + \cdots$ có các số Fibonacci làm hệ số. Các Chương 8, 10 và 11 dùng $k[[x]]$.
