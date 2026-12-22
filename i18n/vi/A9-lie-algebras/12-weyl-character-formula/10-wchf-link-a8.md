---
title: "Liên kết: đặc trưng của các nhóm"
source: content/A9-lie-algebras/12-weyl-character-formula/10-wchf-link-a8.md
source_hash: "0c614f5c"
translator: agent
reviewed_by: ""
---

Với một nhóm hữu hạn đặc trưng của một biểu diễn là một hàm trên nhóm, vết của mỗi phần tử. Các đặc trưng hình thức của chương này cũng là các hàm như vậy, với một nhóm compact thay cho một nhóm hữu hạn.

## Vết của các ma trận đường chéo {#sec:wchf-link-a8-torus link=A8}

Trong A8 đặc trưng của một biểu diễn $V$ của một nhóm hữu hạn $G$ là hàm $\chi_V(g) = \operatorname{tr}(g_V)$. Nó là một [[class-function|hàm lớp]]: nó có cùng giá trị trên các phần tử liên hợp. Các đặc trưng của các biểu diễn bất khả quy lập thành một cơ sở trực chuẩn của không gian các hàm lớp.

Thay $G$ bằng nhóm $SU(3)$ các ma trận unita $3 \times 3$ có định thức $1$. Một ma trận $x \in \mathfrak{sl}_3$ tác động lên $L(\lambda)$ như một toán tử $x_{L(\lambda)}$. Trước hết ta thấy rằng $SU(3)$ cũng tác động lên không gian này. Môđun $L(a, b)$ là một môđun con của một tích tensor của $a$ bản sao của $\mathbb{C}^3$ và $b$ bản sao của $(\mathbb{C}^3)^*$. Thật vậy, tích này chứa vectơ trọng cao nhất $e_1 \otimes \dots \otimes e_1 \otimes e_3^* \otimes \dots \otimes e_3^*$ có trọng $(a, b)$. Nhóm tác động lên tích tensor này. Mỗi $g \in SU(3)$ là $\exp(x)$ với một $x \in \mathfrak{sl}_3$ phản Hermite, vì $g$ có một cơ sở trực chuẩn gồm các vectơ riêng. Các trị riêng của nó là $e^{i\theta_1}, e^{i\theta_2}, e^{i\theta_3}$ với $\theta_1 + \theta_2 + \theta_3 \in 2\pi\mathbb{Z}$, và ta có thể thay đổi $\theta_3$ một bội của $2\pi$ để tổng là $0$. Khi đó $g$ tác động như hàm mũ của tác động của $x$, nên nó đưa $L(a, b)$ vào chính nó.

Cho $T \subseteq SU(3)$ là nhóm các ma trận đường chéo $t = \operatorname{diag}(t_1, t_2, t_3)$ với $\lvert t_i\rvert = 1$ và $t_1t_2t_3 = 1$. Nếu $t = \exp(h)$ với $h \in H$, thì $t$ tác động lên một vectơ có trọng $\mu$ như $e^{\mu(h)}$. Với $\mu = \sum c_i\varepsilon_i$, trong đó các $c_i$ là số nguyên, đây là $t_1^{c_1}t_2^{c_2}t_3^{c_3}$. Vậy
$$ \chi_{L(\lambda)}(t) = \sum_{\mu} m_\lambda(\mu)\, t_1^{c_1}t_2^{c_2}t_3^{c_3} , $$ {#eq:wchf-torus}
và đây là đặc trưng hình thức với $e^{\varepsilon_i}$ được thay bằng $t_i$. Mọi phần tử của $SU(3)$ liên hợp với một phần tử của $T$. Vậy đặc trưng hình thức xác định hàm $\chi_{L(\lambda)}$ trên toàn nhóm.

::: example ex:wchf-torus-values (Các giá trị của đặc trưng của $L(1, 1)$)
Theo @prop:wchf-tensor-sl3, $\chi_{L(1, 1)}(t) = \lvert t_1 + t_2 + t_3\rvert^2 - 1$. Tại ba bội của ma trận đơn vị giá trị là $8$. Tại $\operatorname{diag}(1, -1, -1)$ nó là $0$. Tại $\operatorname{diag}(1, \zeta, \zeta^2)$ với $\zeta = e^{2\pi i/3}$ nó là $-1$, giá trị nhỏ nhất. Thứ tự của ba phần tử đường chéo không quan trọng. @fig:wchf-torus cho thấy hàm này trên $T$.
:::

::: figure fig:wchf-torus {fig=a9-wchf-torus width=0.8}
Đặc trưng của $L(1, 1)$ trên các ma trận đường chéo $\operatorname{diag}(e^{iu}, e^{iv}, e^{-i(u + v)})$ của $SU(3)$, với $u$ và $v$ từ $-\pi$ đến $\pi$. Các chấm lớn nghĩa là các giá trị lớn. Ba điểm được đánh dấu có giá trị $8$ là các bội của ma trận đơn vị. Tại sáu điểm có giá trị $-1$ các trị riêng là ba căn bậc ba của $1$. Giá trị $0$ được đánh dấu tại $\operatorname{diag}(1, -1, -1)$.
:::

## Tính trực giao {#sec:wchf-link-a8-orthogonality link=A8}

Với các nhóm hữu hạn người ta lấy trung bình trên mọi phần tử của nhóm. Trên một nhóm compact cũng có một giá trị trung bình: tích phân theo độ đo xác suất duy nhất bất biến dưới các phép tịnh tiến. Công thức tích phân Weyl đưa nó về các ma trận đường chéo. Ta phát biểu công thức này mà không chứng minh.

Cho $K$ là một nhóm Lie compact liên thông với một hình xuyến tối đại $T$, tức là một nhóm con đóng giao hoán liên thông tối đại. Cho $W$ là nhóm Weyl của $(K, T)$, và cho $f$ là một hàm lớp liên tục trên $K$. Khi đó, với các độ đo xác suất bất biến ở cả hai vế [@etingof2022, Proposition 44.21],
$$ \int_K f(k)\,dk = \frac1{\lvert W\rvert}\int_T f(t)\prod_{\alpha \in \Phi} (1 - e^\alpha(t))\,dt . $$ {#eq:wchf-integration}
Ở đây $\Phi$ là tập các nghiệm, tức là các trọng khác không của $T$ trên đại số Lie phức của $K$. Số $e^\alpha(t)$ là vô hướng mà $t$ nhân vào các vectơ có trọng $\alpha$.

Với $K = SU(3)$ nhóm $T$ là nhóm ở trên, và $\lvert W\rvert = 6$. Tích trên $\Phi$ là $\lvert D(t)\rvert^2$, vì các thừa số của $\alpha$ và $-\alpha$ là liên hợp phức của nhau. Cho $\lambda, \mu \in \Lambda^+$. Theo công thức đặc trưng $\chi_{L(\lambda)}(t)D(t) = A_{\lambda + \rho}(t)$. Vậy
$$ \int_K \chi_{L(\lambda)}\overline{\chi_{L(\mu)}}\,dk = \frac16\int_T A_{\lambda + \rho}(t)\,\overline{A_{\mu + \rho}(t)}\,dt . $$
Các hàm $e^\nu(t)$ với $\nu \in \Lambda$ là trực chuẩn trên $T$. Nếu $\lambda \neq \mu$, hai tổng đan dấu không có trọng chung nào, và tích phân là $0$. Nếu $\lambda = \mu$, nó là $\tfrac16 \cdot 6 = 1$. Vậy các đặc trưng bất khả quy là trực chuẩn, như với các nhóm hữu hạn.

Weyl đã đi theo hướng ngược lại. Ông dùng công thức tích phân và tính trực giao để tìm các đặc trưng [@weyl1925]. Tập G12 về các nhóm Lie xét các nhóm compact.

::: check chk:wchf-link-a8
1. Tìm $\chi_{L(2, 0)}$ tại $\operatorname{diag}(1, -1, -1)$.
2. Với $SU(2)$ hãy viết $\chi_{V(m)}$ tại $\operatorname{diag}(e^{iu}, e^{-iu})$ thành một thương của hai sin.
:::
