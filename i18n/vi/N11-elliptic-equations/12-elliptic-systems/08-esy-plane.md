---
title: "Hai chiều, và các ánh xạ vào mặt cầu"
source: content/N11-elliptic-equations/12-elliptic-systems/08-esy-plane.md
source_hash: "0701ed9d"
translator: agent
reviewed_by: ""
---

## Trong mặt phẳng không có tập kỳ dị

::: corollary cor:esy-plane (Hệ trong mặt phẳng)
Lấy $n = 2$, và cho $U \subset \mathbb{R}^2$ là một tập mở.

1. Cho $A$ đo được trên $U$, thỏa mãn điều kiện Legendre, với các hằng số $a_0$, $a_1$, và cho $u \in H^1(U; \mathbb{R}^N)$ là một nghiệm yếu của $\operatorname{div}(A \nabla u) = 0$. Khi đó $u$ liên tục Hölder trên các tập con compact của $U$ với số mũ $1 - \frac2p$, trong đó $p > 2$ là số trong @lem:esy-meyers. Số này chỉ phụ thuộc vào $N$, $a_0$ và $a_1$.
2. Trong @thm:esy-partial, tập kỳ dị rỗng khi $n = 2$.
:::

::: proof
*Phần 1.* Theo @lem:esy-meyers, $\nabla u \in L^p$ trên hình cầu $B_{R/2}(x_0)$ nếu $B_R(x_0) \subset U$. Bây giờ dùng @thm:esm-embedding với $p > n = 2$.

*Phần 2.* Với $n = 2$ ta có $E(x, r) = \int_{B_r(x)} |\nabla u|^2 \, dy$, và đại lượng này tiến tới $0$ khi $r \to 0$ tại mỗi điểm.
:::

Vậy trong mặt phẳng, sự ghép các phương trình không gây hại. Trong phần 1, các hệ số có thể là bất kỳ, nên chúng cũng có thể là $A(x, u(x))$ với một hàm $A(x, z)$ chỉ bị chặn. Khi số chiều lớn hơn, phần được thêm từ @lem:ecz-gehring quá nhỏ để đạt tới $p > n$.

## Ánh xạ vào mặt cầu

Con nhím còn xuất hiện ở một nơi khác. Trong một tinh thể lỏng, tại mỗi điểm $x$ của vật, các phân tử mảnh nằm dọc theo một hướng $u(x)$. Trong mô hình đơn giản nhất, năng lượng là $\int_U |\nabla u|^2 \, dx$, như với các hàm điều hòa. Nhưng các giá trị bị buộc phải nằm trên mặt cầu đơn vị: $|u(x)| = 1$.

Để tìm phương trình, lấy $\varphi \in C_c^\infty(U; \mathbb{R}^N)$ và so sánh $u$ với $u_t = \frac{u + t\varphi}{|u + t\varphi|}$. Nếu đạo hàm của năng lượng tại $t = 0$ bằng $0$ với mọi $\varphi$, thì $u$ là một *ánh xạ điều hòa yếu* vào mặt cầu, và
$$ \int_U \nabla u : \nabla \varphi \, dx = \int_U |\nabla u|^2 \, u \cdot \varphi \, dx , \qquad \text{viết gọn} \quad -\Delta u = |\nabla u|^2 \, u , \quad |u| = 1 . $$ {#eq:esy-harmonic-map}
Trong @exr:esy-harmonic-map, ta rút ra phương trình này và chứng tỏ rằng $\frac{x}{|x|}$ là một nghiệm của nó trên hình cầu trong $\mathbb{R}^3$.

Vế phải có bậc hai theo $\nabla u$, và với $u \in H^1$ nó chỉ thuộc $L^1$. Vậy @thm:esy-partial không áp dụng được ở đây. Thật ra không có định lý nào như thế cho mọi nghiệm yếu: Rivière tìm được các ánh xạ điều hòa yếu từ hình cầu trong $\mathbb{R}^3$ vào mặt cầu mà gián đoạn tại mọi điểm [@riviere1995]. Muốn có một định lý, chỉ dùng phương trình thôi thì chưa đủ. Định lý tiếp theo dành cho các ánh xạ có năng lượng nhỏ nhất.

::: remark rem:esy-schoen-uhlenbeck (Định lý Schoen-Uhlenbeck)
Giả sử $u \in H^1(U; \mathbb{R}^N)$ với $|u| = 1$ làm cho năng lượng nhỏ nhất: $\int_U |\nabla u|^2 \, dx \le \int_U |\nabla v|^2 \, dx$ với mọi $v \in H^1(U; \mathbb{R}^N)$ mà $|v| = 1$ và $v = u$ ở ngoài một tập con compact của $U$. Khi đó $u$ trơn ở ngoài một tập đóng $S$ có [[hausdorff-dimension|số chiều Hausdorff]] không vượt quá $n - 3$. Với $n = 3$, các điểm của $S$ là cô lập, và với $n = 2$, tập này rỗng. Schoen và Uhlenbeck chứng minh điều này năm 1982, cho mọi đa tạp đích compact [@schoenuhlenbeck1982].
:::

Bước đầu tiên giống như trong @lem:esy-small-energy: năng lượng chuẩn hóa nhỏ kéo theo tính chính quy. Việc giảm thêm được một chiều đến từ một công thức cho các ánh xạ có năng lượng nhỏ nhất. Với $E(x, r)$ từ @eq:esy-scaled-energy, hàm $r \mapsto E(x, r)$ *tăng*. Vậy mật độ có giới hạn tại mọi điểm, và nếu phóng to $u$ ở gần một điểm kỳ dị, ta được một ánh xạ không đổi dọc theo các tia. Có thể nghiên cứu những ánh xạ như vậy với số chiều ít hơn một, và đó là con đường dẫn tới số $3$.

Đây là số tốt nhất có thể. Brezis, Coron và Lieb chứng minh rằng $\frac{x}{|x|}$ có năng lượng nhỏ nhất trong mọi ánh xạ từ hình cầu trong $\mathbb{R}^3$ vào mặt cầu đơn vị với giá trị biên $x$ [@breziscoronlieb1986]. Lin tìm ra một chứng minh ngắn [@lin1987]. Một tinh thể buộc phải hướng ra ngoài ở thành bình thì không thể tránh được điểm kỳ dị, và trạng thái tốn ít năng lượng nhất của nó là con nhím. Với $n > 3$, ánh xạ $\frac{(x_1, x_2, x_3)}{|(x_1, x_2, x_3)|}$ kỳ dị trên một tập có số chiều $n - 3$. @fig:esy-dimensions so sánh hai định lý.

::: figure fig:esy-dimensions {fig=n11-esy-dimensions width=0.8}
Cận của số chiều của tập kỳ dị, với $n = 2, \dots, 7$. Các vòng tròn rỗng ở $n - 2$: với các hệ như trong @thm:esy-partial, độ đo $\mathcal{H}^{n-2}(S)$ bằng $0$. Các chấm đặc ở $n - 3$: với các ánh xạ vào mặt cầu có năng lượng nhỏ nhất, số chiều không vượt quá $n - 3$, và có những ví dụ đạt tới số này. Với $n = 2$, cả hai trường hợp đều không có điểm kỳ dị.
:::

::: check chk:esy-plane
1. Hệ của De Giorgi có số mũ nào khi $n = 2$? So sánh với phần 1 của @cor:esy-plane.
2. Đặt $u = (\cos v, \sin v)$ với một hàm thực $v$. Chứng tỏ rằng @eq:esy-harmonic-map cho $u$ có nghĩa là $\Delta v = 0$.
3. Với trường của De Giorgi, $E(0, r)$ có tăng không? Điều này có mâu thuẫn với công thức cho các ánh xạ điều hòa không?
:::
