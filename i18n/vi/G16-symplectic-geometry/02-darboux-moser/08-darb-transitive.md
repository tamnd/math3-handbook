---
title: "Dời các điểm"
source: content/G16-symplectic-geometry/02-darboux-moser/08-darb-transitive.md
source_hash: "16f41968"
translator: agent
reviewed_by: ""
---

Định lý Darboux nói rằng hai điểm bất kỳ của các đa tạp symplectic có cùng số chiều có các lân cận trông như nhau. Bây giờ cả hai điểm nằm trong một đa tạp liên thông $M$. Ta chứng tỏ rằng có một vi phôi symplectic của $M$ dời điểm này tới điểm kia, và có thể dựng nó từ các dòng Hamilton.

Nếu $H$ là một hàm trên $M$ có giá compact, thì $X_H$ bằng $0$ ngoài một tập compact. Vậy dòng $\varphi_H^t$ của nó tồn tại với mọi thời gian, và mỗi $\varphi_H^t$ là một vi phôi symplectic (@thm:dfm-hamiltonian-flow). Cho $\mathcal{G}(M)$ là tập mọi tích hữu hạn của các ánh xạ $\varphi_H^1$ với các hàm $H$ có giá compact. Nó là một nhóm, vì nghịch đảo của $\varphi_H^1$ là $\varphi_{-H}^1$. Chương 3 nghiên cứu các ánh xạ như thế.

::: theorem thm:darb-transitive (Dời hữu hạn điểm) {lean="none: Mathlib has no symplectic manifolds and no Hamiltonian flows on manifolds"}
Cho $(M, \omega)$ là một đa tạp symplectic liên thông có số chiều $2n \ge 2$. Cho $x_1, \dots, x_k$ là $k$ điểm khác nhau của $M$, và cho $y_1, \dots, y_k$ cũng là $k$ điểm khác nhau của $M$. Khi đó có một $\varphi \in \mathcal{G}(M)$ với $\varphi(x_i) = y_i$ với $i = 1, \dots, k$.
:::

::: proof
*Một bước dời ngắn.* Cho $x \in M$, và lấy một bản đồ Darboux biến một lân cận của $x$ thành một hình cầu $B^{2n}(r)$ và đưa $x$ đến $0$. Ta khẳng định rằng $\mathcal{G}(M)$ dời $x$ tới mỗi điểm của lân cận này. Cho $u \in B^{2n}(r)$. Hàm tuyến tính $\ell(z) = \omega_0(u, z)$ thỏa mãn $\omega_0(u, \cdot) = d\ell$, nên trường Hamilton của nó là trường hằng $u$. Cho $\chi$ là một hàm trơn có giá compact trong $B^{2n}(r)$, bằng $1$ trên một lân cận của hình cầu đóng bán kính $|u|$ (@prop:pou-cutoff). Hàm $\chi\ell$, được mở rộng bằng $0$, là một hàm $H$ trên $M$ có giá compact. Trên đoạn thẳng từ $0$ đến $u$, trường của nó là $u$. Vậy đường cong $tu$, $0 \le t \le 1$, là một đường cong của dòng, và $\varphi_H^1$ đưa $x$ đến điểm có tọa độ $u$.

*Một điểm.* Gọi hai điểm là tương đương khi một phần tử của $\mathcal{G}(M)$ đưa điểm này đến điểm kia. Đây là một quan hệ tương đương, vì $\mathcal{G}(M)$ là một nhóm. Theo bước thứ nhất, các lớp là mở. Phần bù của một lớp là hợp của các lớp, nên nó cũng mở. Vì $M$ liên thông, chỉ có một lớp.

*Bỏ đi các điểm.* Cho $Y \subset M$ là một tập hữu hạn. Ta chứng tỏ rằng $M \setminus Y$ liên thông. Chỉ cần bỏ đi một điểm $y$. Giả sử $M \setminus \{ y \}$ là hợp của hai tập mở rời nhau $A$ và $A'$. Cho $V$ là một lân cận của $y$ và là một hình cầu trong một bản đồ. Vì số chiều ít nhất là $2$, $V \setminus \{ y \}$ liên thông, nên nó nằm trong một trong hai tập, giả sử là $A$. Khi đó $A \cup V$ và $A'$ mở và rời nhau, và hợp của chúng là $M$. Vậy $A'$ rỗng.

*Phép quy nạp.* Với $k = 1$, định lý đã được chứng minh. Với $k > 1$, chọn một $\varphi' \in \mathcal{G}(M)$ với $\varphi'(x_i) = y_i$ với $i < k$. Cho $x' = \varphi'(x_k)$. Điểm này khác với $y_1, \dots, y_{k-1}$. Đa tạp $M' = M \setminus \{ y_1, \dots, y_{k-1} \}$ là liên thông và symplectic, và nó chứa $x'$ và $y_k$. Theo trường hợp một điểm, có một $\varphi'' \in \mathcal{G}(M')$ với $\varphi''(x') = y_k$. Các hàm xác định $\varphi''$ có giá compact trong $M'$. Được mở rộng bằng $0$, chúng là các hàm trên $M$, và các dòng của chúng giữ cố định $y_1, \dots, y_{k-1}$. Vậy $\varphi = \varphi'' \circ \varphi'$ có các giá trị mà ta muốn.
:::

@fig:darb-chain cho thấy chứng minh: nhóm dời một điểm qua một chuỗi hữu hạn các bản đồ. Số các ánh xạ là hữu hạn, nhưng nó phụ thuộc vào các điểm và vào kích thước của các bản đồ. Ở đây không có gì kiểm soát năng lượng mà chuyển động cần. Chương 11 đo năng lượng này.

::: figure fig:darb-chain {fig=g16-darb-chain width=0.9}
Một chuỗi các bản đồ Darboux từ $x$ đến $y$. Trong mỗi bản đồ, một dòng Hamilton có giá compact dời điểm dọc theo một đoạn thẳng. Tích của các ánh xạ đưa $x$ đến $y$. Nó giữ cố định điểm $y_1$, nằm ngoài các giá.
:::

Định lý đúng cho các mặt cũng như trong các số chiều cao hơn. Chứng minh của nó chỉ dùng số chiều khi nó bỏ đi các điểm. Một đường tròn bỏ đi hai điểm thì không liên thông.

::: example ex:darb-two-points (Hai điểm của mặt cầu)
Trên $(S^2, \sigma)$, các phép quay quanh trục là dòng của độ cao $h$, sai khác dấu của thời gian. Một phép quay quanh một trục thích hợp dời một điểm bất kỳ tới một điểm bất kỳ khác, nhưng nó giữ nguyên các khoảng cách. Vậy các phép quay không thể dời một cặp điểm gần nhau tới một cặp điểm cách nhau một khoảng lớn. Theo @thm:darb-transitive, một ánh xạ bảo toàn diện tích có thể làm điều này, với $k$ điểm cùng lúc và với $k$ bất kỳ. Vậy không hàm nào của hữu hạn điểm được mọi vi phôi symplectic giữ nguyên, trừ phép thử xem chúng có bằng nhau hay không.
:::

Vậy cái gì có thể là một bất biến? Không phải một điểm, không phải một tập hữu hạn điểm, không phải một lân cận có thể nhỏ tùy ý. Các ứng viên tiếp theo là các tập có kích thước cho trước, chẳng hạn một hình cầu có bán kính cho trước, và các đa tạp con. Các quỹ đạo của một hệ Hamilton là một ứng viên khác. Đó là các chủ đề của phần còn lại của cuốn sách.

::: check chk:darb-transitive
1. Hàm $H$ nào trên $\mathbb{R}^2$ có trường hằng $u = (a, b)$ trong các tọa độ $(q, p)$?
2. Cho $M$ có hai thành phần liên thông, giữa chúng có một vi phôi symplectic. Có thể dời một điểm của thành phần thứ nhất tới một điểm của thành phần thứ hai bởi $\mathcal{G}(M)$, hay bởi $\operatorname{Symp}(M, \omega)$ không?
3. Tìm một hàm có giá compact mà dòng của nó dời $0$ tới $(3, 0)$ trong $\mathbb{R}^2$, bên trong hình cầu bán kính $4$.
:::
