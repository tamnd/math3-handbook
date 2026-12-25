---
title: "Toán tử và nghiệm yếu"
source: content/N11-elliptic-equations/03-weak-solutions/02-ewk-definition.md
source_hash: "b7b20cdd"
translator: agent
reviewed_by: ""
---

## Toán tử ở dạng divergence

::: definition def:ewk-elliptic (Toán tử eliptic đều ở dạng divergence)
Cho $A \colon U \to \mathbb{R}^{n \times n}$, $b \colon U \to \mathbb{R}^n$ và $c \colon U \to \mathbb{R}$ đo được và bị chặn. Toán tử
$$ Lu = -\operatorname{div}(A \nabla u) + b \cdot \nabla u + c u $$ {#eq:ewk-operator}
có **dạng divergence** với các hệ số $A$, $b$, $c$. Nó là **eliptic đều** nếu có các hằng số $0 < a_0 \le a_1$ sao cho với hầu hết mọi $x \in U$ và mọi $\xi \in \mathbb{R}^n$
$$ A(x) \xi \cdot \xi \ge a_0 |\xi|^2 , \qquad |A(x) \xi| \le a_1 |\xi| . $$ {#eq:ewk-elliptic}
:::

Ma trận $A$ không nhất thiết đối xứng. Với $A = I$, $b = 0$, $c = 0$, ta được $L = -\Delta$. Các toán tử $L$ trong chương này là eliptic đều và có dạng divergence, và $a_0$, $a_1$ là các cận của $A$.

Trong một dầm gỗ, nhiệt truyền dọc theo thớ dễ hơn truyền ngang thớ. Khi đó $A(x)$ là một ma trận đối xứng, và các vectơ riêng của nó là các hướng dọc thớ và ngang thớ. Với $A$ đối xứng, điều kiện @eq:ewk-elliptic nói rằng mọi trị riêng nằm trong $[a_0, a_1]$. Về mặt hình học, tập $\{ \xi : A(x) \xi \cdot \xi = 1 \}$ là một elip hoặc một ellipsoid nằm giữa hai mặt cầu không phụ thuộc vào $x$ (@fig:ewk-ellipse).

::: figure fig:ewk-ellipse {fig=n11-ewk-ellipse width=0.95}
Các elip $A(x) \xi \cdot \xi = 1$ tại một số điểm $x$, với một ma trận đối xứng $A$ có các trị riêng nằm giữa $a_0 = 1$ và $a_1 = 4$. Mỗi elip nằm giữa hai đường tròn nét đứt có bán kính $a_1^{-1/2} = \frac12$ và $a_0^{-1/2} = 1$. (a) $A$ thay đổi chậm. (b) $A$ nhận hai giá trị, như trong một vật liệu composite.
:::

Với các hàm thử, tích phân của $Lu \cdot v$ trở thành dạng song tuyến tính
$$ a(u, v) = \int_U \big( A \nabla u \cdot \nabla v + (b \cdot \nabla u) \, v + c \, u v \big) \, dx , \qquad u, v \in H^1(U) . $$ {#eq:ewk-form}
Dạng này bị chặn: theo bất đẳng thức Cauchy-Schwarz
$$ |a(u, v)| \le M \, \lVert u \rVert_{H^1(U)} \lVert v \rVert_{H^1(U)} , \qquad M = a_1 + \lVert b \rVert_{L^\infty(U)} + \lVert c \rVert_{L^\infty(U)} . $$ {#eq:ewk-bounded}

::: definition def:ewk-weak-solution (Nghiệm yếu)
Cho $\ell$ là một phiếm hàm tuyến tính bị chặn trên $H_0^1(U)$, chẳng hạn $\ell(v) = \int_U f v \, dx$ với $f \in L^2(U)$. Một hàm $u \in H^1(U)$ là một **nghiệm yếu** của $Lu = \ell$ trong $U$ nếu
$$ a(u, v) = \ell(v) \qquad \text{với mọi } v \in H_0^1(U) . $$ {#eq:ewk-weak}
Nếu $u$ cũng thuộc $H_0^1(U)$, nó là một nghiệm yếu của *bài toán Dirichlet* $Lu = \ell$ trong $U$, $u = 0$ trên $\partial U$.
:::

Chỉ cần thử với $v \in C_c^\infty(U)$ là đủ, vì cả hai vế đều liên tục theo $v$. Khi $\ell(v) = \int_U fv \, dx$, ta viết $Lu = f$.

::: proposition prop:ewk-classical (Nghiệm cổ điển là nghiệm yếu)
Cho $A$ thuộc lớp $C^1$, và cho $f \in L^2(U)$ liên tục. Nếu $u \in H^1(U)$ thuộc lớp $C^2$ và thỏa mãn $Lu = f$ tại mỗi điểm của $U$, thì $u$ là một nghiệm yếu của $Lu = f$.
:::

::: proof
Cho $v \in C_c^\infty(U)$. Trường $v A \nabla u$, được thác triển bằng $0$, thuộc lớp $C^1$ và có giá compact, nên tích phân của divergence của nó bằng $0$. Nghĩa là $\int_U A \nabla u \cdot \nabla v \, dx = -\int_U \operatorname{div}(A \nabla u) \, v \, dx$. Cộng thêm các số hạng chứa $b$ và $c$.
:::

Chiều ngược lại với $u$ thuộc lớp $C^2$ là @exr:ewk-classical. Vậy khái niệm mới không thay đổi gì đối với các hàm trơn.

## Điều gì xảy ra trên một mặt

Phương trình yếu biết điều gì phải xảy ra trên một mặt mà tại đó $A$ có bước nhảy.

::: proposition prop:ewk-transmission (Điều kiện trên một mặt phân cách)
Cho $U_1$ và $U_2$ là các miền Lipschitz rời nhau trong $U$ sao cho $\Gamma = U \setminus (U_1 \cup U_2)$ có độ đo $0$. Cho $A = A_i$ trên $U_i$ với $A_i$ thuộc lớp $C^1$ trên $\bar U_i$. Cho $u = u_i$ trên $U_i$ với $u_i$ thuộc lớp $C^2$ trên $\bar U_i$, và cho $f \in L^2(U)$. Khi đó $u$ thuộc $H^1(U)$ và là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = f$ trong $U$ khi và chỉ khi ba điều kiện sau đúng.

1. $-\operatorname{div}(A_i \nabla u_i) = f$ hầu khắp nơi trong $U_i$, với $i = 1, 2$.
2. $u_1 = u_2$ trên $\Gamma$.
3. $A_1 \nabla u_1 \cdot \nu = A_2 \nabla u_2 \cdot \nu$ hầu khắp nơi trên $\Gamma$, trong đó $\nu$ là pháp tuyến hướng ra ngoài của $U_1$.
:::

::: proof
Gần một điểm của $\Gamma$, một trong hai miền, chẳng hạn $U_1$, nằm phía trên một đồ thị Lipschitz. Tập mở nằm dưới đồ thị đó thuộc $U_2$, sai khác một tập có độ đo không. Một miền Lipschitz nằm về một phía của biên của nó, nên ở đó $U_2$ bằng tập mở này. Do đó $\Gamma = U \cap \partial U_1 = U \cap \partial U_2$, và pháp tuyến hướng ra ngoài của $U_2$ trên $\Gamma$ là $-\nu$.

*Hàm.* Cho $\varphi \in C_c^\infty(U)$. Theo @eq:esb-divergence trong $U_1$ và trong $U_2$
$$ \int_U u \, \partial_j \varphi \, dx = -\sum_i \int_{U_i} \varphi \, \partial_j u_i \, dx + \int_\Gamma (u_1 - u_2) \, \varphi \, \nu_j \, dS . $$
Nếu điều kiện 2 đúng, thì hàm bằng $\partial_j u_i$ trên $U_i$ là đạo hàm yếu $\partial_j u$. Hàm này bị chặn, nên $u \in H^1(U)$. Ngược lại, cho $u \in H^1(U)$. Các hàm thử trong $U_i$ cho thấy $\partial_j u = \partial_j u_i$ ở đó. Vậy tích phân trên $\Gamma$ bằng $0$ với mọi $\varphi$ và $j$. Do đó $(u_1 - u_2) \nu = 0$ hầu khắp nơi trên $\Gamma$, và $u_1 = u_2$ trên $\Gamma$ nhờ tính liên tục.

*Phương trình.* Tương tự,
$$ \int_U A \nabla u \cdot \nabla \varphi \, dx = -\sum_i \int_{U_i} \operatorname{div}(A_i \nabla u_i) \, \varphi \, dx + \int_\Gamma (A_1 \nabla u_1 - A_2 \nabla u_2) \cdot \nu \, \varphi \, dS . $$ {#eq:ewk-jump}
Nếu các điều kiện 1 và 3 đúng, vế phải là $\int_U f \varphi \, dx$. Ngược lại, cho $u$ là một nghiệm yếu. Các hàm thử trong $U_i$ cho điều kiện 1. Khi đó tích phân trên $\Gamma$ bằng $0$ với mọi $\varphi \in C_c^\infty(U)$, và điều này cho điều kiện 3.
:::

Các điều kiện 2 và 3 tạo thành **điều kiện truyền qua**: hàm và thông lượng qua mặt là liên tục. Gradient thì không liên tục.

::: example ex:ewk-angles (Một định luật khúc xạ)
Cho $A = k_1 I$ ở một phía và $A = k_2 I$ ở phía kia. Theo điều kiện 2, các thành phần của $\nabla u_1$ và $\nabla u_2$ dọc theo $\Gamma$ bằng nhau. Gọi độ dài của chúng là $t$. Theo điều kiện 3, các thành phần dọc theo $\nu$ là $\frac{q}{k_1}$ và $\frac{q}{k_2}$ với cùng một $q$. Vậy các góc $\theta_i$ giữa thông lượng và pháp tuyến thỏa mãn
$$ \frac{\tan \theta_1}{\tan \theta_2} = \frac{k_1 t / q}{k_2 t / q} = \frac{k_1}{k_2} . $$ {#eq:ewk-angles}
Trong vật dẫn nhiệt tốt hơn, thông lượng tạo với pháp tuyến góc lớn hơn. @fig:ewk-interface minh họa điều này với một đĩa trong một trường đều.
:::

::: figure fig:ewk-interface {fig=n11-ewk-interface width=0.85}
Các đường thông lượng nhiệt gần một đĩa có độ dẫn nhiệt khác với độ dẫn nhiệt $1$ của phần mặt phẳng xung quanh. (a) Trong đĩa, độ dẫn nhiệt là $4$. Các đường đi vào đĩa. (b) Trong đĩa, độ dẫn nhiệt là $\frac14$. Các đường tránh đĩa. Trong cả hai trường hợp, thông lượng trong đĩa là hằng số, và các đường gãy theo @eq:ewk-angles.
:::

::: pitfall pit:ewk-nondivergence (Đừng khai triển divergence)
Với $A$ trơn, ta có thể viết $\operatorname{div}(A \nabla u) = \sum a_{ij} \, \partial_{ij} u + \sum (\partial_i a_{ij}) \, \partial_j u$. Với một $A$ có bước nhảy, vế phải không có nghĩa: số hạng thứ nhất là một bước nhảy nhân với một khối lượng điểm khi $n = 1$, và là một bước nhảy nhân với một độ đo trên mặt phân cách khi $n \ge 2$. Các phương trình $-\operatorname{div}(A \nabla u) = f$ và $-\sum a_{ij} \, \partial_{ij} u = f$ là hai bài toán khác nhau. Lý thuyết của chương này dành cho phương trình thứ nhất. Các Chương 5 đến 8 xét phương trình thứ hai, phần lớn với các hệ số tốt hơn, và Chương 10 xét nó với các hệ số chỉ đo được.
:::

::: check chk:ewk-definition
1. Hãy tìm các hằng số tốt nhất $a_0$ và $a_1$ với $A = \begin{pmatrix} 1 & -3 \\ 3 & 1 \end{pmatrix}$.
2. $Lu = -(|x| \, u')'$ có eliptic đều trên $(-1, 1)$ không?
3. Cho $b = 0$ và $c = 0$. Một hàm hằng có là nghiệm yếu của $Lu = 0$ trong $U$ không? Nó có là nghiệm của bài toán Dirichlet với một $U$ bị chặn không?
4. Trong chứng minh của @prop:ewk-transmission, lập luận cần điều kiện $\varphi = 0$ gần $\partial U$ ở chỗ nào?
:::
