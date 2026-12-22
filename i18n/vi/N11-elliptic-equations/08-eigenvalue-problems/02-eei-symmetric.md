---
title: "Các toán tử đối xứng"
source: content/N11-elliptic-equations/08-eigenvalue-problems/02-eei-symmetric.md
source_hash: "604651d8"
translator: agent
reviewed_by: ""
---

## Áp dụng định lý phổ

Cho $U \subset \mathbb{R}^n$ bị chặn, mở và khác rỗng. Giả sử $A$ *đối xứng* và thỏa mãn @eq:ewk-elliptic, $c$ bị chặn và đo được, và $\rho$ đo được với $0 < \rho_0 \le \rho \le \rho_1$. Ta viết
$$ a(u, v) = \int_U \big( A \nabla u \cdot \nabla v + c \, u v \big) \, dx , \qquad \langle u, v \rangle_\rho = \int_U \rho \, u v \, dx . $$ {#eq:eei-forms}
Một số $\lambda$ là một *trị riêng* nếu có một hàm $u \ne 0$ trong $H_0^1(U)$ sao cho
$$ a(u, v) = \lambda \, \langle u, v \rangle_\rho \qquad \text{với mọi } v \in H_0^1(U) . $$ {#eq:eei-weak}
Hàm $u$ này là một hàm riêng. Nó là một nghiệm yếu của $-\operatorname{div}(A \nabla u) + cu = \lambda \rho u$. Số hạng $cu$ không làm khó thêm điều gì, và ta cần nó trong @sec:eei-stable.

::: theorem thm:eei-spectrum (Các hàm riêng của một toán tử đối xứng)
Cho $U$, $A$, $c$ và $\rho$ như ở trên.

1. Các trị riêng lập thành một dãy $\lambda_1 \le \lambda_2 \le \cdots$ với $\lambda_k \to \infty$, trong đó mỗi trị riêng xuất hiện số lần bằng số chiều hữu hạn của không gian riêng của nó. Có các hàm riêng $\varphi_k$ ứng với $\lambda_k$ sao cho $\langle \varphi_j, \varphi_k \rangle_\rho = 0$ với $j \ne k$ và $\langle \varphi_k, \varphi_k \rangle_\rho = 1$. Chúng đầy đủ trong $L^2(U)$.
2. Cho $u = \sum_k c_k \varphi_k \in L^2(U)$. Khi đó $u \in H_0^1(U)$ khi và chỉ khi $\sum_k |\lambda_k| c_k^2 < \infty$. Trong trường hợp này $a(u, u) = \sum_k \lambda_k c_k^2$, và chuỗi hội tụ trong $H^1(U)$.
3. Với mỗi $k \ge 1$
$$ \lambda_k = \min_{\dim E = k} \ \max_{u \in E, \, u \ne 0} \frac{a(u, u)}{\langle u, u \rangle_\rho} , $$ {#eq:eei-minmax}
trong đó $E$ chạy trên các không gian con có số chiều $k$ của $H_0^1(U)$. Giá trị nhỏ nhất đạt được tại không gian sinh bởi $\varphi_1, \dots, \varphi_k$.
:::

::: proof
*Dịch chuyển.* Đặt $K = \frac{1}{\rho_0} \sup c_-$. Nếu ta thay $c$ bằng $c + K \rho \ge 0$ thì $a(u, u)$ tăng thêm $K \langle u, u \rangle_\rho$. Các hàm riêng giữ nguyên, và mỗi trị riêng tăng thêm $K$. Mọi khẳng định đúng cho bài toán mới khi và chỉ khi chúng đúng cho bài toán cũ. Với phần 2, chú ý rằng $\sum_k c_k^2 < \infty$. Vậy có thể giả sử $c \ge 0$.

*Toán tử.* Theo @prop:psv-poincare, dạng $a$ là một tích vô hướng trên $H_0^1(U)$, và chuẩn của nó tương đương với chuẩn của $H^1(U)$. Với $u \in L^2(U)$, gọi $Gu \in H_0^1(U)$ là nghiệm yếu của $a(Gu, v) = \langle u, v \rangle_\rho$ với mọi $v \in H_0^1(U)$ (@thm:ewk-existence). $G$ bị chặn từ $L^2(U)$ vào $H_0^1(U)$. Gọi $T$ là hạn chế của $G$ lên không gian Hilbert $H = H_0^1(U)$ với tích vô hướng $a$. $T$ compact, vì $H_0^1(U) \to L^2(U)$ compact (@thm:esm-rellich-kondrachov). Nó tự liên hợp, vì $a(Tu, v) = \langle u, v \rangle_\rho$ đối xứng theo $u$ và $v$. Với $u \ne 0$ ta có $a(Tu, u) = \langle u, u \rangle_\rho > 0$, nên mọi trị riêng của $T$ đều dương và $\ker T = \{0\}$.

*Phần 1.* $H$ tách được, vì là một không gian con của tích $n + 1$ bản sao của $L^2(U)$. Theo @cor:cst-eigenbasis, $H$ có một hệ trực chuẩn đầy đủ $w_1, w_2, \dots$ gồm các vectơ riêng của $T$, với các trị riêng $\tau_1 \ge \tau_2 \ge \cdots > 0$. Hệ này vô hạn, vì $H$ có số chiều vô hạn, và $\tau_k \to 0$. Theo định nghĩa, $T w = \tau w$ có nghĩa là $\langle w, v \rangle_\rho = \tau \, a(w, v)$ với mọi $v$. Vậy $w$ là một hàm riêng ứng với $\lambda = \frac1\tau$, và ta nhận được mọi hàm riêng theo cách này. Đặt $\lambda_k = \frac{1}{\tau_k}$ và $\varphi_k = \sqrt{\lambda_k} \, w_k$. Khi đó
$$ \langle \varphi_j, \varphi_k \rangle_\rho = \sqrt{\lambda_j \lambda_k} \, \tau_j \, a(w_j, w_k) , $$
bằng $1$ với $j = k$ và bằng $0$ trong các trường hợp còn lại. Không gian sinh bởi các $\varphi_k$ trù mật trong $H_0^1(U)$, và không gian này trù mật trong $L^2(U)$. Chuẩn của $\langle \cdot, \cdot \rangle_\rho$ tương đương với chuẩn của $L^2(U)$. Vậy các $\varphi_k$ đầy đủ.

*Phần 2.* Cho $u \in H_0^1(U)$. Khi đó $u = \sum_k d_k w_k$ trong $H$ với $d_k = a(u, w_k)$, và $a(u, u) = \sum_k d_k^2$. Chuỗi cũng hội tụ trong $L^2(U)$, nên $c_k \sqrt{\lambda_k} = d_k$. Từ đó $\sum_k \lambda_k c_k^2 = a(u, u)$. Ngược lại, nếu $\sum_k \lambda_k c_k^2 < \infty$ thì $\sum_k \sqrt{\lambda_k} \, c_k w_k$ hội tụ trong $H$. Giới hạn của chuỗi này thuộc $H_0^1(U)$, và nó bằng $u$, vì chuỗi hội tụ tới $u$ trong $L^2(U)$.

*Phần 3.* Thương Rayleigh của $T$ trong $H$ là $\langle u, u \rangle_\rho / a(u, u)$. Theo @thm:cst-min-max, $\tau_k$ là giá trị lớn nhất theo $E$ của giá trị nhỏ nhất của thương này trên $E$, và giá trị đó đạt được tại không gian sinh bởi $w_1, \dots, w_k$. Lấy nghịch đảo.
:::

Chứng minh này giống hệt chứng minh của @thm:psv-eigenfunctions. Không chỗ nào trong đó dùng đến việc $A$ trơn, hay $\partial U$ trơn.

## Những âm nào trầm xuống

Công thức @eq:eei-minmax so sánh hai bài toán mà không cần giải bài toán nào.

::: corollary cor:eei-monotone (So sánh các trị riêng)
1. Giả sử $A \xi \cdot \xi \le \tilde A \xi \cdot \xi$ với mọi $\xi$ và $c \le \tilde c$ hầu khắp nơi, với cùng $\rho$ và $U$. Khi đó $\lambda_k \le \tilde \lambda_k$ với mọi $k$.
2. Giả sử $c \ge 0$ và $\rho \le \tilde \rho$, với cùng $A$, $c$ và $U$. Khi đó $\lambda_k \ge \tilde \lambda_k$ với mọi $k$.
3. Giả sử $\tilde U \subseteq U$ mở và khác rỗng, với cùng $A$, $c$ và $\rho$. Khi đó $\lambda_k(U) \le \lambda_k(\tilde U)$ với mọi $k$.
:::

::: proof
Trong các phần 1 và 2, thương trong @eq:eei-minmax thay đổi theo cùng một chiều với mỗi $u$, nên các giá trị lớn nhất trên $E$ và giá trị nhỏ nhất của chúng cũng vậy. Trong phần 2 ta dùng $a(u, u) \ge 0$. Trong phần 3, một hàm của $H_0^1(\tilde U)$, được thác triển bằng $0$, thuộc $H_0^1(U)$ với cùng các tích phân. Vậy $U$ có nhiều không gian $E$ hơn, và giá trị nhỏ nhất trên các không gian đó không lớn hơn.
:::

Những cái trống cứng hơn hoặc nhỏ hơn có âm cao hơn, và những cái trống nặng hơn có âm trầm hơn. Câu trả lời đúng cho mỗi âm, không chỉ cho âm thứ nhất. Với $c = 0$, gọi $\lambda_k^0$ là các trị riêng của $-\Delta$ trong $U$. Hệ quả này và $a_0 |\xi|^2 \le A \xi \cdot \xi \le a_1 |\xi|^2$ cho ta
$$ \frac{a_0}{\rho_1} \, \lambda_k^0 \le \lambda_k \le \frac{a_1}{\rho_0} \, \lambda_k^0 . $$ {#eq:eei-two-sided}
Nếu $\partial U$ là một tập có độ đo không, thì luật Weyl (@thm:psv-weyl) cho thấy $\lambda_k$ nằm giữa hai bội dương của $k^{2/n}$. Tương tự, nếu hai toán tử trên cùng một $U$ với cùng một $\rho$ thỏa mãn $(1 - \varepsilon) A \xi \cdot \xi \le \tilde A \xi \cdot \xi \le (1 + \varepsilon) A \xi \cdot \xi$ và $c = \tilde c = 0$, thì mọi trị riêng của chúng chỉ sai khác nhau một thừa số $1 \pm \varepsilon$. Vậy các trị riêng ổn định, ngay cả khi các hệ số không trơn.

::: example ex:eei-stiff (Một nửa trở nên cứng hơn)
Lấy $U = (0, 1)$, $\rho = 1$, và lấy $A = 1$ trên nửa trái, $A = \kappa$ trên nửa phải. @fig:eei-monotone cho thấy ba trị riêng đầu tiên. Theo phần 1, chúng tăng theo $\kappa$. Với $\kappa = 1$, chúng là $9.870$, $39.48$ và $88.83$. Khi $\kappa \to \infty$, nửa phải trở thành một thanh cứng được giữ cố định tại $x = 1$. Đối với nửa trái, đầu mút $x = \frac12$ coi như được giữ cố định, và $\lambda_k \to 4 k^2 \pi^2$, các trị riêng của $(0, \frac12)$. Theo phần 3, các số này là cận trên với mọi $\kappa$.
:::

::: figure fig:eei-monotone {fig=n11-eei-monotone width=0.85}
Ba trị riêng đầu tiên của $-(A u')' = \lambda u$ trên $(0, 1)$ với $A = 1$ trên $(0, \frac12)$ và $A = \kappa$ trên $(\frac12, 1)$, theo $\kappa$, trên các thang lôgarit. Các đường nét đứt là các giới hạn $4 \pi^2$, $16 \pi^2$ và $36 \pi^2$ khi $\kappa \to \infty$.
:::

## Dữ liệu trơn

N9 chứng minh rằng các hàm riêng của $-\Delta$ trơn bên trong $U$, và để lại phần biên cho cuốn này.

::: proposition prop:eei-regularity (Các hàm riêng trơn)
Cho $u$ là một hàm riêng như trong @eq:eei-weak.

1. Nếu $A$, $c$ và $\rho$ thuộc lớp $C^\infty$ trong $U$ thì $u \in C^\infty(U)$, sau khi sửa trên một tập có độ đo không.
2. Nếu thêm nữa $\partial U$ thuộc lớp $C^\infty$ và $A$, $c$, $\rho$ thuộc $C^\infty(\bar U)$, thì $u \in C^\infty(\bar U)$, và $u = 0$ trên $\partial U$.
:::

::: proof
Hàm $u \in H_0^1(U)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) + (c - \lambda \rho) u = 0$. Vế phải $0$ là trơn. Vậy phần 1 là @thm:edq-interior-smooth, và phần 2 là @cor:edq-smooth. Giá trị biên bằng $0$ theo @thm:esb-trace-kernel.
:::

Mẹo ở đây là chuyển $\lambda \rho u$ sang vế trái. Các định lý của Chương 4 không đòi hỏi gì về dấu của hệ số cuối cùng. Nếu $A$ có bước nhảy thì $\nabla u$ cũng có thể có bước nhảy, và Chương 9 cho thấy điều gì còn lại: các hàm riêng liên tục Hölder với mọi $A$ bị chặn.

Trị riêng $\lambda_1$ có đơn không? Với $-\Delta$ trong một tập liên thông thì có, theo @prop:psv-first. Trong một tập liên thông, điều này cũng đúng cho mọi toán tử của mục này (@exr:eei-simple).

::: check chk:eei-symmetric
1. Chứng minh của @thm:eei-spectrum dùng tính đối xứng của $A$ ở đâu?
2. Cho $U$ là một đĩa, $A = I$ và $c = 0$. Ta thay $\rho = 1$ trong một lỗ nhỏ bằng $\rho = 100$. Hãy cho các cận của $\lambda_1$ mới, đúng với mọi lỗ.
3. Vì sao phần 2 của @cor:eei-monotone cần $c \ge 0$? Hãy cho một ví dụ với các hàm hằng $c$ và $\rho$.
4. Hình vuông $(0, 1)^2$ không có biên trơn. Các hàm riêng của nó có trơn trên bao đóng không?
:::
