---
title: "Phép kẹp Dirichlet và Neumann"
source: content/N12-spectral-theory/09-min-max/04-mmax-bracketing.md
source_hash: "4f700d02"
translator: agent
reviewed_by: ""
---

Cắt một miền thành các hình hộp. Điều kiện Dirichlet trên các vết cắt làm các trị riêng tăng lên, còn các toán tử Laplace Neumann của các mảnh làm chúng giảm xuống. Các trị riêng của hình hộp được biết chính xác (@ex:qfrm-box, @prop:qfrm-neumann-box), nên cách này kẹp hàm đếm của miền giữa hai cận.

Cho $R_1, \ldots, R_m$ là các hình hộp mở rời nhau trong $\mathbb{R}^n$, và cho $W$ là phần trong của $\bar R_1 \cup \cdots \cup \bar R_m$. Khi đó $W \setminus (R_1 \cup \cdots \cup R_m)$ nằm trong hữu hạn siêu phẳng, tức là một tập có độ đo không, và $L^2(W) = L^2(R_1) \oplus \cdots \oplus L^2(R_m)$ qua phép hạn chế. Đặt
$$ N_D(\lambda) = \sum_{j=1}^m N(\lambda, -\Delta_{R_j}) , \qquad N_N(\lambda) = \sum_{j=1}^m N(\lambda, -\Delta^N_{R_j}) . $$

::: theorem thm:mmax-bracketing (Phép kẹp Dirichlet-Neumann)
1. Nếu $U \subset \mathbb{R}^n$ mở và chứa mọi $R_j$ thì $N_D(\lambda) \le N(\lambda, -\Delta_U)$.
2. Nếu $U$ mở và $U \subset W$ thì $N(\lambda, -\Delta_U) \le N_N(\lambda)$.
3. Nếu $W$ là một hình hộp $R$ thì $N_D(\lambda) \le N(\lambda, -\Delta_R) \le N(\lambda, -\Delta^N_R) \le N_N(\lambda)$.
:::

::: proof
*Phần 1.* Cho $L_j \subset Q_{R_j}$ là không gian sinh bởi các vectơ riêng của $-\Delta_{R_j}$ có trị riêng nhỏ hơn $\lambda$, nên $\dim L_j = N(\lambda, -\Delta_{R_j})$ (@thm:qfrm-dirichlet-compact). Sau khi mở rộng bằng $0$, các hàm của $L_j$ thuộc $Q_U$ với giá trị của dạng như cũ (@prop:qfrm-domain-inclusion). Các tổng $u = u_1 + \cdots + u_m$, $u_j \in L_j$, lập thành một không gian con $L \subset Q_U$ có số chiều $N_D(\lambda)$, vì các giá rời nhau. Với $u \ne 0$,
$$ q_U(u) = \sum_j q_{R_j}(u_j) < \lambda \sum_j \lVert u_j \rVert^2 = \lambda \lVert u \rVert^2 , $$
bởi vì $q_{R_j}(u_j) < \lambda \lVert u_j \rVert^2$ với $u_j \ne 0$ theo chứng minh của @lem:mmax-glazman. Bổ đề Glazman cho $N(\lambda, -\Delta_U) \ge N_D(\lambda)$.

*Phần 2.* Theo phần 2 của @cor:mmax-monotone và @eq:mmax-counting-mu, $N(\lambda, -\Delta_U) \le N(\lambda, -\Delta_W)$. Cho $L \subset Q_W$ là một không gian con với $q_W(u) < \lambda \lVert u \rVert^2$ khi $u \in L$, $u \ne 0$. Mọi $u \in Q_W \subset H^1(W)$ có hạn chế $u_j = u|_{R_j} \in H^1(R_j)$, tức là thuộc miền xác định của dạng của $-\Delta^N_{R_j}$, và vì các vết cắt có độ đo không nên
$$ q_W(u) = \int_W |\nabla u|^2 = \sum_j \int_{R_j} |\nabla u_j|^2 . $$
Cho $P_j$ là phép chiếu phổ $E((-\infty, \lambda))$ của $-\Delta^N_{R_j}$, có hạng $N(\lambda, -\Delta^N_{R_j})$. Nếu $\dim L > N_N(\lambda)$ thì ánh xạ $u \mapsto (P_1 u_1, \ldots, P_m u_m)$ trên $L$ có hạt nhân khác không, và một $u \ne 0$ trong hạt nhân ấy có $\int_{R_j} |\nabla u_j|^2 \ge \lambda \lVert u_j \rVert^2$ với mọi $j$ theo @eq:mmax-form-measure. Cộng lại thì được $q_W(u) \ge \lambda \lVert u \rVert^2$, điều này không thể xảy ra. Vậy $\dim L \le N_N(\lambda)$, và $N(\lambda, -\Delta_W) \le N_N(\lambda)$ theo bổ đề Glazman.

*Phần 3.* Bất đẳng thức thứ nhất là phần 1 với $U = R$. Toán tử Laplace Neumann của $R$ có dạng $\int_R |\nabla u|^2$ trên $H^1(R) \supset Q_R$, nên $-\Delta^N_R \le -\Delta_R$ theo nghĩa của dạng, và từ đó có bất đẳng thức thứ hai. Bất đẳng thức thứ ba là lập luận của phần 2 với $H^1(R)$ thay cho $Q_W$.
:::

Theo nghĩa của dạng, định lý nói rằng $\bigoplus_j (-\Delta^N_{R_j}) \le -\Delta^N_R \le -\Delta_R \le \bigoplus_j (-\Delta_{R_j})$: đây là **phép kẹp Dirichlet-Neumann** (@fig:mmax-bracketing). Phần 1 và phần 2 áp dụng được cho mọi tập mở bị chặn $U$, với các hình lập phương của một lưới cạnh $h$ nằm trong $U$ và các hình lập phương cắt $U$, và chúng dẫn tới định luật Weyl (@exr:mmax-weyl-box).

::: figure fig:mmax-bracketing {fig=n12-mmax-bracketing width=0.95}
Hình vuông đơn vị được cắt thành bốn hình vuông cạnh $\frac12$. (a) Điều kiện Dirichlet trên các vết cắt và trên biên (nét đậm) thu nhỏ miền xác định của dạng và làm các trị riêng tăng lên. (b) Không đặt điều kiện nào trên các vết cắt và trên biên (nét đứt) thì chúng giảm xuống. Toán tử Laplace Dirichlet của hình vuông nằm ở giữa.
:::

::: example ex:mmax-four-squares (Hình vuông đơn vị cắt thành bốn mảnh)
Cho $R = (0, 1)^2$ được cắt thành bốn hình vuông cạnh $\frac12$. Theo @ex:qfrm-box và @prop:qfrm-neumann-box, hình vuông có các trị riêng Dirichlet $\pi^2 (j^2 + k^2)$ với $j, k \ge 1$ và các trị riêng Neumann cũng theo công thức ấy với $j, k \ge 0$. Một mảnh có các trị riêng như vậy với $4\pi^2$ thay cho $\pi^2$. Cho $\lambda = 100$, nên $\lambda / \pi^2 \approx 10.13$ và $\lambda / (4\pi^2) \approx 2.53$:

- mỗi mảnh có một trị riêng Dirichlet nhỏ hơn $100$, từ $(1, 1)$, nên $N_D = 4$;
- hình vuông có sáu, từ $(1, 1)$, $(1, 2)$, $(2, 1)$, $(2, 2)$, $(1, 3)$, $(3, 1)$;
- toán tử Laplace Neumann của hình vuông có mười ba, gồm sáu cặp ấy và $(0, 0)$, $(1, 0)$, $(0, 1)$, $(2, 0)$, $(0, 2)$, $(3, 0)$, $(0, 3)$;
- mỗi mảnh có bốn trị riêng Neumann nhỏ hơn $100$, từ $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$, nên $N_N = 16$.

Vậy $4 \le 6 \le 13 \le 16$, đúng như phần 3. Trị riêng thứ nhất của một mảnh, $8\pi^2$, là trị riêng thứ tư của hình vuông, nên $N_D(\lambda) = N(\lambda, -\Delta_R) = 4$ với $\lambda$ lớn hơn $8\pi^2$ một chút (@fig:mmax-counting).
:::

::: figure fig:mmax-counting {fig=n12-mmax-counting width=0.95}
Các hàm đếm của @ex:mmax-four-squares với $\lambda \in [0, 400]$: $N_D$ (thấp nhất), $N$ của toán tử Laplace Dirichlet của hình vuông, và $N_N$ (cao nhất), cùng với số hạng Weyl $\lambda / (4\pi)$ (nét đứt). (a) Bốn mảnh cạnh $\frac12$. (b) Mười sáu mảnh cạnh $\frac14$, ở đó các cận yếu hơn trong khoảng $\lambda$ này; khi $\lambda$ lớn, cả hai cận tiến gần tới $\lambda / (4\pi)$ (@exr:mmax-weyl-box).
:::

::: check chk:mmax-bracketing
1. Tìm $N_D(\lambda)$ và $N_N(\lambda)$ cho $(0, 2)$ được cắt thành $(0, 1)$ và $(1, 2)$, và kiểm tra phần 3 tại $\lambda = 50$.
2. Vì sao không thể dùng phần 3 để có một cận dưới cho trị riêng Dirichlet thứ nhất của hình vuông từ các mảnh Neumann?
:::
