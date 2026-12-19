---
title: Biểu diễn Riesz
source: content/A2-advanced-linear-algebra/08-complex-inner-products/03-cip-riesz.md
source_hash: "6eb7b80b"
translator: agent
reviewed_by: ""
---

Cố định một vectơ $u$ của một không gian tích trong phức $V$. Ánh xạ $v \mapsto \langle u, v \rangle$ tuyến tính, vì tích trong tuyến tính theo vị trí thứ hai. Vậy nó là một phiếm hàm tuyến tính trên $V$, một phần tử của không gian đối ngẫu $V^*$ của Chương 3 (@def:dual-space). Mục này chứng minh rằng mọi phiếm hàm tuyến tính trên một không gian hữu hạn chiều đều có dạng này, với đúng một $u$. Vậy một phiếm hàm trở thành một vectơ, và mục sau dùng điều này để định nghĩa toán tử liên hợp.

## Định lý

::: theorem thm:cip-riesz (Biểu diễn Riesz)
Cho $V$ là một không gian tích trong phức hữu hạn chiều và cho $\varphi$ là một phiếm hàm tuyến tính trên $V$. Có đúng một vectơ $u$ trong $V$ sao cho
$$ \varphi(v) = \langle u, v \rangle \quad \text{với mọi } v \text{ trong } V . $$
Nếu $e_1, \dots, e_n$ là một cơ sở trực chuẩn của $V$ thì $u = \overline{\varphi(e_1)}\,e_1 + \dots + \overline{\varphi(e_n)}\,e_n$.
:::

::: proof
Sự tồn tại. Đặt $u = \sum_k \overline{\varphi(e_k)}\,e_k$. Viết $v = \sum_k \langle e_k, v \rangle e_k$ theo @eq:cip-coordinates. Vì $\varphi$ tuyến tính, $\varphi(v) = \sum_k \langle e_k, v \rangle\,\varphi(e_k)$. Vị trí thứ nhất tuyến tính liên hợp theo @eq:cip-first-slot, nên
$$ \langle u, v \rangle = \sum_{k=1}^{n} \overline{\overline{\varphi(e_k)}}\,\langle e_k, v \rangle = \sum_{k=1}^{n} \varphi(e_k)\,\langle e_k, v \rangle = \varphi(v) . $$
Tính duy nhất. Cho $\langle u, v \rangle = \langle u', v \rangle$ với mọi $v$. Khi đó $\langle u - u', v \rangle = 0$ với mọi $v$. Với $v = u - u'$ điều này cho $\lVert u - u' \rVert^2 = 0$, nên $u = u'$.
:::

::: lean thm:cip-riesz
:::

Ta gọi $u$ là **vectơ Riesz** của $\varphi$. Các liên hợp trong công thức của $u$ đến từ vị trí thứ nhất. Chẳng hạn, phiếm hàm $\varphi(z) = z_1 + iz_2$ trên $\mathbb{C}^2$ có vectơ Riesz $u = (1, -i)$, vì $\langle u, z \rangle = \overline{1}\,z_1 + \overline{(-i)}\,z_2 = z_1 + iz_2$.

Phần duy nhất là một công cụ mà ta dùng thường xuyên: hai vectơ bằng nhau khi chúng có cùng tích trong với mọi vectơ.

## Hình ảnh

@fig:cip-riesz cho thấy một ví dụ thực. Trên $\mathbb{R}^2$ phiếm hàm $\varphi(x, y) = 2x + y$ có vectơ Riesz $u = (2, 1)$. Các tập mà trên đó $\varphi$ không đổi là các đường thẳng, và vectơ Riesz vuông góc với tất cả các đường thẳng đó. Theo Cauchy-Schwarz, độ dài của nó là giá trị lớn nhất của $|\varphi|$ trên các vectơ đơn vị.

::: figure fig:cip-riesz {fig=a2-cip-riesz width=0.8}
Phiếm hàm $\varphi(x, y) = 2x + y$ trên $\mathbb{R}^2$. Các đường mảnh là các tập mà trên đó $\varphi$ nhận giá trị được ghi ở đầu mỗi đường. Vectơ Riesz $u = (2, 1)$ (tô màu) vuông góc với các đường đó. Vectơ $v = (1, 1.5)$ có $\varphi(v) = 3.5$, và $\varphi(v)$ bằng $\lVert u \rVert$ nhân với độ dài hình chiếu của $v$ lên đường thẳng của $u$.
:::

Hình ảnh cho một công thức của $u$ không cần cơ sở. Cho $\varphi \neq 0$. Hạt nhân của nó có số chiều $n - 1$ theo định lý hạng và số khuyết, nên phần bù trực giao của hạt nhân là một đường thẳng. Cho $w \neq 0$ là một vectơ trên đường thẳng đó. Khi đó
$$ u = \frac{\overline{\varphi(w)}}{\lVert w \rVert^2}\,w . $$ {#eq:cip-riesz-kernel}
Cả hai vế của $\varphi(v) = \langle u, v \rangle$ bằng 0 trên $\ker\varphi$, và chúng bằng nhau tại $v = w$. Mọi vectơ là tổng của một vectơ của $\ker\varphi$ và một bội của $w$, nên chúng bằng nhau ở mọi nơi.

::: check chk:cip-riesz-c3
Tìm vectơ Riesz của phiếm hàm $\varphi(z) = 2z_1 - iz_3$ trên $\mathbb{C}^3$.
:::

## Ánh xạ từ phiếm hàm tới vectơ

Viết $u_\varphi$ cho vectơ Riesz của $\varphi$. Khi đó $u_{\varphi + \psi} = u_\varphi + u_\psi$, nhưng $u_{c\varphi} = \overline{c}\,u_\varphi$. Ánh xạ $\varphi \mapsto u_\varphi$ là một song ánh tuyến tính liên hợp từ $V^*$ tới $V$. Trên $\mathbb{R}$ nó là một đẳng cấu, đó là lý do A1 có thể xem một vectơ hàng như một cột được đặt nằm ngang.

## Ví dụ

::: example ex:cip-riesz-poly (Giá trị tại 0)
Cho $V$ là không gian các đa thức $p(x) = a + bx$ với hệ số phức, với $\langle p, q \rangle = \int_0^1 \overline{p(x)}\,q(x)\,dx$. Phiếm hàm $\varphi(p) = p(0)$ tuyến tính. Vectơ Riesz $u$ của nó phải thỏa $\langle u, 1 \rangle = \varphi(1) = 1$ và $\langle u, x \rangle = \varphi(x) = 0$. Thử một $u = a + bx$ thực. Hai điều kiện là $a + \tfrac{b}{2} = 1$ và $\tfrac{a}{2} + \tfrac{b}{3} = 0$, với nghiệm $a = 4$, $b = -6$. Vậy
$$ p(0) = \int_0^1 (4 - 6x)\,p(x)\,dx $$
với mọi $p$ trong $V$. Với $p = 1 + x$ tích phân bằng $4 - 1 - 2 = 1 = p(0)$.
:::

Trong N2 cùng ý tưởng này cho gradient. Đạo hàm của một hàm $f : \mathbb{R}^n \to \mathbb{R}$ tại một điểm là một phiếm hàm tuyến tính $h \mapsto Df(p)h$, và gradient $\nabla f(p)$ là vectơ Riesz của nó đối với tích vô hướng. Vậy gradient vuông góc với các tập mức của $f$, như trong @fig:cip-riesz.

Trong số chiều vô hạn, định lý đúng cho các phiếm hàm liên tục trên một không gian đầy đủ, tức một không gian Hilbert.
