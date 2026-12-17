---
title: Định lý Bonnet
source: content/G3-curves-and-surfaces/07-theorema-egregium/05-egr-bonnet.md
source_hash: "506e11f1"
translator: agent
reviewed_by: ""
---

Định lý cơ bản của đường cong (@thm:scv-fundamental) nói rằng độ cong và độ xoắn xác định một đường cong sai khác một phép dời hình, và mọi cặp hàm với $\kappa > 0$ đều xuất hiện. Với mặt, dữ liệu là sáu hàm $E$, $F$, $G$, $e$, $f$, $g$. Theo @sec:egr-compatibility chúng phải thỏa mãn các phương trình Gauss và Codazzi-Mainardi. Định lý Bonnet nói rằng đó là những điều kiện duy nhất, và rằng dữ liệu xác định mặt.

## Phát biểu

::: theorem thm:egr-bonnet (Định lý Bonnet)
Cho $U \subseteq \mathbb{R}^2$ là tập mở, và cho $E$, $F$, $G$, $e$, $f$, $g$ là các hàm trơn trên $U$ với $E > 0$ và $EG - F^2 > 0$. Định nghĩa các ký hiệu Christoffel bởi @eq:egr-christoffel-systems và $K = (eg - f^2)/(EG - F^2)$, và giả sử @eq:egr-gauss và @eq:egr-codazzi đúng trên $U$. Khi đó mỗi điểm của $U$ có một lân cận mở $V$ với một tham số hóa chính quy $\mathbf{x} \colon V \to \mathbb{R}^3$ mà các dạng cơ bản của nó có các hệ số $E$, $F$, $G$ và $e$, $f$, $g$. Nếu $V$ liên thông đường, hai tham số hóa như thế sai khác một phép dời hình. Vậy sáu hàm xác định mặt sai khác một phép dời hình.
:::

Ta gọi đây là **định lý Bonnet** về mặt. Hai câu cuối của nó là @thm:egr-bonnet-unique dưới đây. Ta không chứng minh phần tồn tại. Các phương trình Gauss-Weingarten là một hệ phương trình đạo hàm riêng cho hệ khung $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$, với một đạo hàm theo $u$ và một theo $v$. Một hệ như thế có nghiệm đúng khi hai đạo hàm tương thích, và đây là một định lý của Frobenius về các hệ cấp một. Điều kiện tương thích là sự bằng nhau của các đạo hàm hỗn hợp của hệ khung, và @sec:egr-compatibility cho thấy rằng nó gồm phương trình Gauss và các phương trình Codazzi-Mainardi. Khi $U$ là một đĩa, tồn tại một ánh xạ $\mathbf{x}$ trên toàn bộ $U$, nhưng nó không nhất thiết là đơn ánh. Chương 12 dùng phần tồn tại để dựng các mặt có $K = -1$.

## Tính duy nhất

Phần duy nhất chỉ cần các hệ tuyến tính của Chương 1. Một phép dời hình ở đây là một ánh xạ $T(\mathbf{p}) = Q\mathbf{p} + \mathbf{b}$ với một [[orthogonal-matrix|ma trận trực giao]] $Q$ có định thức $1$.

::: theorem thm:egr-bonnet-unique (Các dạng cơ bản xác định mặt)
Cho $U \subseteq \mathbb{R}^2$ là tập mở và [[path-connected|liên thông đường]], và cho $\mathbf{x}, \bar{\mathbf{x}} \colon U \to \mathbb{R}^3$ là các tham số hóa chính quy với các pháp tuyến bản đồ. Giả sử chúng có cùng các hệ số $E$, $F$, $G$ và $e$, $f$, $g$. Khi đó có một phép dời hình $T$ với $\bar{\mathbf{x}} = T \circ \mathbf{x}$ trên $U$.
:::

::: proof
Cố định $\mathbf{q}_0 \in U$. Gọi $P$ là ma trận với các cột $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ tại $\mathbf{q}_0$, và $\bar P$ là ma trận tương tự cho $\bar{\mathbf{x}}$. Cả hai có cùng ma trận tích vô hướng
$$ P^{\mathsf T}P = \bar P^{\mathsf T}\bar P = \begin{pmatrix} E & F & 0 \\ F & G & 0 \\ 0 & 0 & 1 \end{pmatrix} , $$
và cả hai có định thức $\langle \mathbf{x}_u \times \mathbf{x}_v, \mathbf{N} \rangle = \sqrt{EG - F^2} > 0$. Đặt $Q = \bar P P^{-1}$. Khi đó $Q^{\mathsf T}Q = (P^{-1})^{\mathsf T}\bar P^{\mathsf T}\bar P P^{-1} = (P^{-1})^{\mathsf T}P^{\mathsf T}P\,P^{-1} = I$ và $\det Q = \det\bar P/\det P > 0$. Vậy $Q$ trực giao với $\det Q = 1$. Đặt $T(\mathbf{p}) = Q\mathbf{p} + \bar{\mathbf{x}}(\mathbf{q}_0) - Q\mathbf{x}(\mathbf{q}_0)$.

Bản đồ $T \circ \mathbf{x}$ có các đạo hàm $Q\mathbf{x}_u$ và $Q\mathbf{x}_v$, nên nó có cùng $E$, $F$, $G$ với $\mathbf{x}$. Vì $\det Q = 1$, $Q\mathbf{a} \times Q\mathbf{b} = Q(\mathbf{a} \times \mathbf{b})$, nên pháp tuyến bản đồ của nó là $Q\mathbf{N}$, và @eq:gmap-efg cho cùng $e$, $f$, $g$. Tại $\mathbf{q}_0$ nó có cùng giá trị và cùng hệ khung với $\bar{\mathbf{x}}$. Vậy ta có thể thay $\mathbf{x}$ bằng $T \circ \mathbf{x}$ và giả sử rằng $\mathbf{x}$ và $\bar{\mathbf{x}}$ trùng nhau tại $\mathbf{q}_0$ cùng với các hệ khung của chúng. Ta chứng minh rằng khi đó $\mathbf{x} = \bar{\mathbf{x}}$ trên $U$.

Gọi $A$ là tập các $\mathbf{q} \in U$ tại đó $\mathbf{x} = \bar{\mathbf{x}}$, $\mathbf{x}_u = \bar{\mathbf{x}}_u$, $\mathbf{x}_v = \bar{\mathbf{x}}_v$ và $\mathbf{N} = \bar{\mathbf{N}}$. Nó chứa $\mathbf{q}_0$, và nó đóng trong $U$, vì mọi ánh xạ này đều liên tục. Ta chứng minh rằng nó mở. Cho $\mathbf{q}_1 \in A$, và cho $B \subseteq U$ là một đĩa mở tâm $\mathbf{q}_1$. Với $\mathbf{q} \in B$ đặt $\mathbf{w} = \mathbf{q} - \mathbf{q}_1$ và $\mathbf{c}(s) = \mathbf{q}_1 + s\mathbf{w}$ với $s \in [0, 1]$. Gọi $\Phi(s)$ là ma trận $3 \times 3$ với các hàng $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ tại $\mathbf{c}(s)$. Theo @eq:egr-frame và @eq:gmap-weingarten,
$$ \Phi'(s) = \big( w_1 C_1(\mathbf{c}(s)) + w_2 C_2(\mathbf{c}(s)) \big)\,\Phi(s) , \quad C_1 = \begin{pmatrix} \Gamma^1_{11} & \Gamma^2_{11} & e \\ \Gamma^1_{12} & \Gamma^2_{12} & f \\ a_{11} & a_{21} & 0 \end{pmatrix} , \quad C_2 = \begin{pmatrix} \Gamma^1_{12} & \Gamma^2_{12} & f \\ \Gamma^1_{22} & \Gamma^2_{22} & g \\ a_{12} & a_{22} & 0 \end{pmatrix} . $$ {#eq:egr-frame-system}
Các phần tử của $C_1$ và $C_2$ là các hàm của sáu hệ số và các đạo hàm của chúng, theo @prop:egr-christoffel-formulas và @thm:gmap-weingarten. Vậy ma trận $\bar\Phi(s)$ của $\bar{\mathbf{x}}$ thỏa mãn cùng hệ tuyến tính, và $\bar\Phi(0) = \Phi(0)$. Mỗi cột của $\Phi$ là nghiệm của một hệ tuyến tính dạng @eq:scv-linear-system, nên $\Phi = \bar\Phi$ trên $[0, 1]$ theo @thm:scv-linear-ode. Khi đó $(\mathbf{x} - \bar{\mathbf{x}})(\mathbf{c}(s))$ có đạo hàm $w_1(\mathbf{x}_u - \bar{\mathbf{x}}_u) + w_2(\mathbf{x}_v - \bar{\mathbf{x}}_v) = \mathbf{0}$, nên nó là hằng, và nó bằng $\mathbf{0}$ tại $s = 0$. Vậy $\mathbf{q} \in A$, và $B \subseteq A$.

Tập $A$ mở, đóng trong $U$ và khác rỗng. Vậy hàm bằng $1$ trên $A$ và bằng $0$ trên $U \setminus A$ liên tục trên $U$, vì cả hai tập đều mở. Theo @prop:path-connected-ivt nó không thể nhận hai giá trị $0$ và $1$ mà không nhận các giá trị ở giữa. Vậy nó bằng $1$ tại mọi điểm, và $A = U$.
:::

Chứng minh này là chứng minh của @thm:scv-fundamental, với các phương trình Gauss-Weingarten thay cho các phương trình Frenet. Điểm mới là hệ khung phụ thuộc vào hai biến, và ta theo dõi nó dọc theo các đoạn thẳng. Hệ khung Frenet trực chuẩn ở đó trở thành một hệ khung với ma trận tích vô hướng cố định ở đây.

## Dùng định lý

::: example ex:egr-bonnet-plane (Các mặt có các dạng cơ bản của mặt phẳng)
Cho $\bar{\mathbf{x}} \colon U \to \mathbb{R}^3$ là một bản đồ trên một tập $U$ liên thông đường với $E = G = 1$, $F = 0$ và $e = f = g = 0$. Bản đồ $(u, v, 0)$ của mặt phẳng có cùng sáu hàm. Vậy $\bar{\mathbf{x}}(u, v) = Q(u, v, 0) + \mathbf{b}$ với một phép dời hình, và ảnh của $\bar{\mathbf{x}}$ là một tập mở của một mặt phẳng.
:::

::: example ex:egr-bonnet-sphere (Các mặt có các dạng cơ bản của một mặt cầu)
Bản đồ $\mathbf{x}(\theta, \varphi) = r(\cos\varphi\cos\theta, \cos\varphi\sin\theta, \sin\varphi)$ của mặt cầu có $E = r^2\cos^2\varphi$, $F = 0$, $G = r^2$, và với pháp tuyến bản đồ thì $e = -r\cos^2\varphi$, $f = 0$, $g = -r$. Vậy $e = -E/r$, $f = -F/r$, $g = -G/r$. Một bản đồ trên một tập liên thông đường với sáu hàm này là một mảnh của một mặt cầu bán kính $r$, được dời bởi một phép dời hình.
:::

Dữ liệu của một mặt thường không được cho bởi sáu hàm. Định lý quan trọng vì những gì nó nói về các phương trình. Mỗi nghiệm của chúng là một mặt, nên các câu hỏi về các mặt có độ cong cho trước trở thành các câu hỏi về các phương trình này. Một mặt có $K = -1$ có tọa độ trong đó $E = G = 1$, $F = \cos\theta$, $e = g = 0$ và $f = \sin\theta$ với một góc $\theta(u, v)$. Khi đó phương trình Gauss trở thành phương trình duy nhất $\theta_{uv} = \sin\theta$. Chương 12 cho thấy điều này, và nó dùng @thm:egr-bonnet để biến mỗi nghiệm $\theta$ trở lại thành một mặt.

::: check chk:egr-bonnet
1. Hai bản đồ trên cùng một tập $U$ liên thông đường có cùng $E$, $F$, $G$ nhưng $e$, $f$, $g$ ngược dấu. Chúng liên hệ với nhau thế nào?
2. Vì sao chứng minh của @thm:egr-bonnet-unique không dùng được nếu $U$ là hợp của hai đĩa rời nhau?
:::
