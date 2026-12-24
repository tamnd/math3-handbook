---
title: "Hai dãy khớp"
source: content/G13-schemes/10-smooth-morphisms/03-smo-sequences.md
source_hash: "8ffbf4b1"
translator: agent
reviewed_by: ""
---

## Các dãy

Một dãy các vành $A \to B \to C$ cho ba môđun các vi phân. Chúng liên hệ với nhau như thế nào? Dãy thứ nhất dưới đây là quy tắc đạo hàm của hàm hợp. Dãy thứ hai mô tả một lược đồ con đóng.

::: theorem thm:smo-sequences (Hai dãy khớp) {lean="none: thư viện này chỉ có dãy khớp thứ nhất"}
Cho $A \to B \to C$ là các đồng cấu vành.

1. Dãy các $C$-môđun
$$ C \otimes_B \Omega_{B/A} \xrightarrow{\ \alpha\ } \Omega_{C/A} \to \Omega_{C/B} \to 0, \qquad \alpha(c \otimes db) = c\,db , $$ {#eq:smo-first}
là khớp. Ánh xạ $\alpha$ là đơn ánh với ảnh là hạng tử trực tiếp khi và chỉ khi, với mỗi $C$-môđun $M$, mỗi $A$-phép suy dẫn $B \to M$ mở rộng được thành $A$-phép suy dẫn $C \to M$.
2. Cho $C = B/J$. Khi đó $\Omega_{C/B} = 0$, và dãy các $C$-môđun
$$ J/J^2 \xrightarrow{\ \beta\ } C \otimes_B \Omega_{B/A} \xrightarrow{\ \alpha\ } \Omega_{C/A} \to 0, \qquad \beta(b) = 1 \otimes db , $$ {#eq:smo-second}
là khớp. Ánh xạ $\beta$ là đơn ánh với ảnh là hạng tử trực tiếp khi và chỉ khi có một đồng cấu $A$-đại số $s : C \to B/J^2$ mà hợp thành với $B/J^2 \to C$ là ánh xạ đồng nhất.
:::

::: proof
*Phần 1.* Các phần tử sinh và các quan hệ của $\Omega_{C/B}$ là của $\Omega_{C/A}$, cùng với các quan hệ $db = 0$ với $b \in B$. Vậy $\Omega_{C/B}$ là thương của $\Omega_{C/A}$ theo môđun con sinh bởi các $db$, và đây là ảnh của $\alpha$.

Một ánh xạ tuyến tính $C \otimes_B \Omega_{B/A} \to M$ là một $A$-phép suy dẫn $B \to M$, và một ánh xạ tuyến tính $\Omega_{C/A} \to M$ là một $A$-phép suy dẫn $C \to M$. Phép hợp thành với $\alpha$ là phép thu hẹp của phép suy dẫn. Giả sử $\alpha$ có một ánh xạ tuyến tính $\rho$ với $\rho\alpha = 1$. Khi đó mỗi ánh xạ tuyến tính $u$ trên $C \otimes_B \Omega_{B/A}$ là $(u\rho)\alpha$, nên mỗi phép suy dẫn mở rộng được. Ngược lại, cho $M = C \otimes_B \Omega_{B/A}$ và mở rộng phép suy dẫn $b \mapsto 1 \otimes db$. Mở rộng này là một ánh xạ tuyến tính $\rho$ trên $\Omega_{C/A}$ với $\rho\alpha = 1$.

*Phần 2, tính khớp.* Ta có $\Omega_{C/B} = 0$ vì $d\bar{b} = 0$ với mọi $b \in B$. Với $b, b' \in J$, phần tử $1 \otimes d(bb') = \bar{b} \otimes db' + \bar{b}' \otimes db$ bằng $0$. Với $c \in B$ và $b \in J$, ta có $1 \otimes d(cb) = \bar{c} \otimes db$. Vậy $\beta$ được định nghĩa tốt và tuyến tính, và $\alpha\beta = 0$. Gọi $Q$ là đối hạt nhân của $\beta$. Phép suy dẫn $B \to Q$, $b \mapsto 1 \otimes db$, bằng $0$ trên $J$, nên nó cho một phép suy dẫn $C \to Q$ và một ánh xạ tuyến tính $\Omega_{C/A} \to Q$. Ánh xạ này là nghịch đảo của $Q \to \Omega_{C/A}$, vì cả hai không làm thay đổi các lớp của các $db$.

*Phần 2, tính chẻ ra.* Cho trước $s$. Đặt $D(b) = b - s(\bar{b}) \in J/J^2$ với $b \in B$. Trong vành $B/J^2$, ta có
$$ D(bb') = bb' - s(\bar{b})s(\bar{b}') = b\,D(b') + s(\bar{b}')\,D(b) = \bar{b}\,D(b') + \bar{b}'D(b) . $$
Vậy $D$ là một $A$-phép suy dẫn $B \to J/J^2$, và $D(b) = b$ với mọi $b \in J$. Nó cho một ánh xạ tuyến tính $\rho$ trên $C \otimes_B \Omega_{B/A}$ với $\rho\beta = 1$. Ngược lại, cho $\rho\beta = 1$, và đặt $D(b) = \rho(1 \otimes db)$. Ánh xạ $b \mapsto b - D(b)$ từ $B$ đến $B/J^2$ là một đồng cấu của các $A$-đại số, vì các tích $D(b)D(b')$ bằng $0$. Nó bằng $0$ trên $J$, nên nó cho $s$.
:::

::: example ex:smo-not-injective (Các ánh xạ bên trái có thể có hạt nhân)
*Dãy thứ nhất.* Cho $k$ là một trường bất kỳ và $B = k[t^2, t^3] \subset C = k[t]$. Với $x = t^2$ và $y = t^3$, vành $B$ là đường cong có điểm lùi $y^2 = x^3$. Theo @ex:smo-node-cusp, môđun $C \otimes_B \Omega_{B/k}$ có các phần tử sinh $dx$, $dy$ và một quan hệ duy nhất $t^3(2\,dy - 3t\,dx) = 0$. Phần tử $\omega = 3t\,dx - 2\,dy$ không phải là một bội của quan hệ này, vì $t^3$ không khả nghịch. Vậy $\omega \neq 0$. Nhưng $\alpha(\omega) = 3t \cdot 2t\,dt - 2 \cdot 3t^2dt = 0$ trong $\Omega_{C/k}$.

*Dãy thứ hai.* Cho $C = k[x]/(x^2)$ và $J = (x^2) \subset B = k[x]$. Khi đó $J/J^2$ là tự do trên $C$ với cơ sở $x^2$, và $\beta(x^2) = 2x\,dx$. Vậy lớp của $x^3$ khác $0$, nhưng $\beta(x^3) = 2x^2dx = 0$.
:::

Hạt nhân thuộc loại thứ nhất có thể thấy ngay trên chính đường cong có điểm lùi. Trong $\Omega_{B/k}$, xét
$$ \omega = 3y\,dx - 2x\,dy, \qquad y\,\omega = 3x^3dx - x(2y\,dy) = 3x^3dx - 3x^3dx = 0 . $$ {#eq:smo-torsion}
Tuy vậy, $\omega \neq 0$. Nếu không, $(3y, -2x) = c\,(-3x^2, 2y)$ với một $c \in B$ nào đó. Trong $k(t)$, điều này cho $c = -1/t$, từ thành phần thứ hai nếu $2 \neq 0$ trong $k$ và từ thành phần thứ nhất nếu $2 = 0$. Nhưng $-1/t \notin B$. Vậy $\Omega_{B/k}$ có một phần tử xoắn, mặc dù $B$ là một miền nguyên. Ánh xạ đến $k(t) \otimes \Omega_{B/k}$ làm triệt tiêu phần tử ấy.

## Địa phương hóa và đổi cơ sở

::: proposition prop:smo-base-change (Địa phương hóa và đổi cơ sở) {lean="none: thư viện này có đổi cơ sở trong phần 3, nhưng chưa có các địa phương hóa trong phần 1 và 2"}
Cho $A \to B$ là một đồng cấu vành.

1. Cho $T$ là một tập con nhân của $B$. Khi đó $T^{-1}\Omega_{B/A} \to \Omega_{T^{-1}B/A}$ là một đẳng cấu.
2. Cho $A \to A_1$ là một địa phương hóa của $A$ mà $A \to B$ phân tích qua. Khi đó $\Omega_{B/A} = \Omega_{B/A_1}$.
3. Cho $A \to A'$ là một đồng cấu bất kỳ và $B' = A' \otimes_A B$. Khi đó $A' \otimes_A \Omega_{B/A} \to \Omega_{B'/A'}$, $a' \otimes db \mapsto a'\,d(1 \otimes b)$, là một đẳng cấu.
:::

::: proof
1. Đặt $C = T^{-1}B$, cho $M$ là một $C$-môđun và $D : B \to M$ là một $A$-phép suy dẫn. Đồng cấu $B \to C \oplus M$, $b \mapsto (b, D(b))$, gửi mỗi $t \in T$ đến một phần tử khả nghịch, vì $(t, m)$ có nghịch đảo $(t^{-1}, -t^{-2}m)$. Vậy nó mở rộng lên $C$ theo đúng một cách, và $D$ mở rộng theo đúng một cách thành một phép suy dẫn của $C$. Theo @thm:smo-sequences, $\alpha$ là đơn ánh. Đối hạt nhân $\Omega_{C/B}$ của nó là $0$, vì trong đó $0 = d(t \cdot t^{-1}) = t\,d(t^{-1})$.
2. Cho $a \in A$ trở thành khả nghịch trong $A_1$. Khi đó $0 = d(a \cdot a^{-1}) = a\,d(a^{-1})$ trong $\Omega_{B/A}$. Vậy $d$ đã bằng $0$ trên ảnh của $A_1$.
3. Một cách trình bày của $B$ trên $A$ là một cách trình bày của $B'$ trên $A'$, với cùng ma trận Jacobi. Áp dụng @prop:smo-jacobian.
:::

Phần 3 nói rằng ta có thể tính các thớ của $\Omega$ trên các thớ của cấu xạ. Với $\mathbb{Z}[i]$ và $A' = \mathbb{F}_p$, ta được $\Omega = 0$ với $p$ lẻ. Với $p = 2$, ta được $\mathbb{F}_2[x]/(x^2 + 1)$, một môđun tự do hạng $1$ trên chính nó.

::: check chk:smo-sequences
1. Tính dãy @eq:smo-first cho $\mathbb{Z} \to \mathbb{Z}[x] \to \mathbb{Z}[x, y]$. Nó có chẻ ra không?
2. Tính @eq:smo-second với $A = k$, $B = k[x]$ và $J = (x)$. Hãy cho một ánh xạ $s$.
3. Cho $p$ là một số nguyên tố. Chứng tỏ rằng $\mathbb{Z}/p^2 \to \mathbb{F}_p$ không có lát cắt $s$ nào. Ánh xạ $\beta$ là gì với $A = B = \mathbb{Z}$ và $J = (p)$?
4. Cho $B = k[x]/(x^n)$ với $n \ge 1$. Với những đặc số nào của $k$ thì $\Omega_{B/k}$ là tự do hạng $1$ trên $B$?
:::
