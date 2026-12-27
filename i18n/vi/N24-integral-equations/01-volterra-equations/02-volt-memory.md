---
title: "Phương trình có nhớ"
source: content/N24-integral-equations/01-volterra-equations/02-volt-memory.md
source_hash: "d0d5fab9"
translator: agent
reviewed_by: ""
---

Cố định $T > 0$, và đặt $\Delta = \{(t, s) : 0 \le s \le t \le T\}$.

::: definition def:volt-equation (Phương trình Volterra) {lean="none: Mathlib không có tên cho các phương trình này"}
Cho $k$ là một hàm trên $\Delta$. Toán tử $K$ với *nhân Volterra* $k$ là
$$ (Ku)(t) = \int_0^t k(t, s) \, u(s) \, ds , \qquad 0 \le t \le T . $$ {#eq:volt-operator}
Cho $g$ và $f$ là các hàm trên $[0, T]$. Phương trình $u = g + Ku$ với hàm ẩn $u$ là một *phương trình Volterra loại hai*. Phương trình $Ku = f$ là một **phương trình Volterra loại một**.
:::

Nếu ta đặt $k(t, s) = 0$ với $s > t$, thì $K$ là một toán tử tích phân như trong N7. Hãy hình dung $t$ là thời gian. Giá trị $u(t)$ phụ thuộc vào quá khứ và không phụ thuộc vào tương lai, như @fig:volt-triangle cho thấy. Một ma trận có các phần tử bằng 0 trên đường chéo và phía trên đường chéo cũng tương tự: một lũy thừa nào đó của nó bằng 0.

::: figure fig:volt-triangle {fig=n24-volt-triangle width=0.5}
Tam giác $\Delta$. Tích phân cho $u(t_0)$ lấy trên đoạn thẳng đậm. Vậy $u(t_0)$ chỉ phụ thuộc vào $k$ trong tam giác tô đậm.
:::

Sau đây là ba nguồn của các phương trình như vậy.

*Một quần thể.* Gọi $B(t)$ là tốc độ sinh tại thời điểm $t$. Gọi $m(x)$ là tích của tốc độ sinh con của một người ở tuổi $x$ và xác suất sống đến tuổi này. Khi đó $B(t) = g(t) + \int_0^t m(t - s) B(s) \, ds$, trong đó $g$ đến từ các cha mẹ đã có mặt lúc đầu. Trong ví dụ mở đầu, mỗi bóng đèn có đúng một con, sinh ra vào lúc bóng đèn ấy hỏng.

*Một vật liệu có trí nhớ.* Một thanh nhựa có biến dạng $\varepsilon(t)$ chịu ứng suất $\sigma(t) = E \varepsilon(t) - \int_0^t \rho(t - s) \varepsilon(s) \, ds$, vì một biến dạng cũ ảnh hưởng ngày càng ít đến ứng suất. Nếu biết ứng suất, đây là một phương trình loại hai đối với $\varepsilon$, với nhân $\rho(t - s)/E$.

*Một phương trình vi phân có các giá trị ban đầu.*

::: proposition prop:volt-from-ode (Từ một bài toán giá trị ban đầu) {lean="none: Mathlib chỉ có dạng tích phân cho phương trình cấp một"}
Cho $p, q, f \in C[0, T]$ và $u_0, u_1 \in \mathbb{C}$. Xét bài toán
$$ u'' + p u' + q u = f \ \text{ trên } [0, T] , \qquad u(0) = u_0 , \quad u'(0) = u_1 . $$ {#eq:volt-ivp}

1. Nếu $u \in C^2[0, T]$ là nghiệm của @eq:volt-ivp, thì $v = u''$ là nghiệm của phương trình $v = g + Kv$ với
$$ k(t, s) = -p(t) - q(t) (t - s) , \qquad g(t) = f(t) - u_1 p(t) - (u_0 + u_1 t) q(t) . $$ {#eq:volt-ode-kernel}
Ngược lại, nếu $v \in C[0, T]$ là nghiệm của phương trình này, thì
$$ u(t) = u_0 + u_1 t + \int_0^t (t - s) v(s) \, ds $$ {#eq:volt-two-integrals}
thuộc $C^2[0, T]$ và là nghiệm của @eq:volt-ivp, và $u'' = v$.
2. Cho $p = 0$. Khi đó $u \in C^2[0, T]$ là nghiệm của @eq:volt-ivp khi và chỉ khi $u \in C[0, T]$ và
$$ u(t) = u_0 + u_1 t + \int_0^t (t - s) f(s) \, ds - \int_0^t (t - s) q(s) u(s) \, ds . $$ {#eq:volt-ode-direct}
:::

::: proof
Cho $v \in C[0, T]$, và đặt $w(t) = \int_0^t (t - s) v(s) \, ds = t \int_0^t v - \int_0^t s v(s) \, ds$. Quy tắc đạo hàm của tích cho $w'(t) = \int_0^t v$ và $w'' = v$, ngoài ra $w(0) = w'(0) = 0$. Vậy hàm $u$ trong @eq:volt-two-integrals có $u'' = v$, $u(0) = u_0$ và $u'(0) = u_1$. Một hàm trong $C^2[0, T]$ được xác định bởi $u''$, $u(0)$ và $u'(0)$. Vậy @eq:volt-two-integrals đúng với mỗi $u \in C^2[0, T]$ có các giá trị ban đầu này và $v = u''$.

*Phần 1.* Giả sử $u$ và $v$ liên hệ với nhau bởi @eq:volt-two-integrals. Khi đó $u'(t) = u_1 + \int_0^t v(s) \, ds$, và
$$ f - p u' - q u = f - u_1 p - (u_0 + u_1 t) q - \int_0^t \big( p(t) + q(t)(t - s) \big) v(s) \, ds = g + Kv . $$
Phương trình vi phân nói rằng $v$ bằng vế trái. Vậy phương trình vi phân đúng khi và chỉ khi $v = g + Kv$.

*Phần 2.* Nếu $u \in C^2[0, T]$ là nghiệm của bài toán, hãy đặt $v = f - qu$ trong @eq:volt-two-integrals. Ta được @eq:volt-ode-direct. Ngược lại, giả sử $u \in C[0, T]$ thỏa mãn @eq:volt-ode-direct. Khi đó @eq:volt-two-integrals đúng với hàm liên tục $v = f - qu$. Vậy $u \in C^2[0, T]$, các giá trị ban đầu đúng, và $u'' = f - qu$.
:::

Bây giờ các giá trị ban đầu là một phần của phương trình, nằm bên trong $g$.

::: example ex:volt-airy (Một phương trình kiểu Airy)
Xét $u'' = t u$ với $u(0) = 1$ và $u'(0) = 0$. Ở đây $q(t) = -t$ và $f = 0$, nên @eq:volt-ode-direct là
$$ u(t) = 1 + \int_0^t (t - s) \, s \, u(s) \, ds . $$ {#eq:volt-airy}
Bắt đầu với 1 và thay mỗi kết quả vào vế phải một lần nữa. Vì $\int_0^t (t - s) s^{m + 1} \, ds = \frac{t^{m+3}}{(m + 2)(m + 3)}$, các bước đầu tiên cho
$$ 1 + \frac{t^3}{2 \cdot 3} + \frac{t^6}{(2 \cdot 3)(5 \cdot 6)} + \frac{t^9}{(2 \cdot 3)(5 \cdot 6)(8 \cdot 9)} + \cdots . $$
Tại $t = 1$, bốn số hạng cho $1.1722994$, và giá trị đúng là $1.1722999701 \ldots$. @sec:volt-resolvent chứng minh rằng phương pháp này luôn hội tụ.
:::

## Loại một thì khác

Với $k = 1$, phương trình $Ku = f$ có nghĩa là $\int_0^t u(s) \, ds = f(t)$. Vậy $u = f'$, và không có nghiệm nào trừ khi $f(0) = 0$ và $f$ liên tục tuyệt đối. Còn phương trình loại hai có nghiệm với mỗi $g$ liên tục, như ta sẽ thấy.

Hai loại phương trình cũng phản ứng khác nhau với sai số. Đặt $f_n(t) = \frac{1}{\sqrt n} \sin nt$. Các dữ kiện này tiến đều tới 0, còn các nghiệm $f_n'(t) = \sqrt n \cos nt$ của $\int_0^t u = f_n$ tăng không bị chặn. Với loại hai, @sec:volt-comparison chặn sai số của $u$ bởi một hằng số nhân với sai số của $g$.

::: check chk:volt-memory
1. Viết bài toán $u' = pu + f$, $u(0) = u_0$, thành một phương trình Volterra loại hai.
2. Trong @prop:volt-from-ode, tìm $k$ và $g$ cho $u'' + u' = 1$ với $u(0) = u'(0) = 0$. Sau đó kiểm tra rằng $v = e^{-t}$ là nghiệm của $v = g + Kv$.
3. Cho $k$ liên tục trên $\Delta$ và $u$ liên tục. Số $(Ku)(0)$ bằng bao nhiêu? Điều đó nói gì về dữ kiện $f$ của một phương trình loại một?
:::
