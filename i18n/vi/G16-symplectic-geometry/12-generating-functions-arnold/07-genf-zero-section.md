---
title: "Lát cắt không"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/07-genf-zero-section.md
source_hash: "825c6c6b"
translator: agent
reviewed_by: ""
---

Chính phương pháp này cũng dùng được cho một câu hỏi về các đa tạp con Lagrange. Cho $O$ là lát cắt không của $T^*T^n = T^n \times \mathbb{R}^n$, và dời nó bằng một dòng Hamilton. $\varphi(O)$ và $O$ phải có bao nhiêu điểm chung? Bây giờ chỉ $x$ là tuần hoàn trong không gian phủ $\mathbb{R}^{2n}$.

## Các đầu mút tự do

Cho $\varphi = \varphi_H$ với $H$ có giá compact trong $T^*T^n$. Khi đó dòng nâng $\tilde\varphi_t$ giao hoán với các phép dịch của $x$ theo các vectơ nguyên, và nó là ánh xạ đồng nhất với $|y|$ lớn. Vậy chứng minh của @lem:genf-small-steps vẫn dùng được, và với $N$ lớn ta có $\tilde\varphi_1 = \Phi_{N - 1} \circ \dots \circ \Phi_0$. Mỗi $\Phi_j$ thỏa mãn $\lVert d\Phi_j - 1 \rVert \le \frac13$. Theo @eq:genf-v-integral hàm $V_j(x', y)$ của nó tuần hoàn theo $x'$ và bằng không với $|y|$ lớn.

Một điểm của $\varphi(O) \cap O$ thuộc về một đường $z_0, z_1, \dots, z_N$ với $z_{j + 1} = \Phi_j(z_j)$, $y_0 = 0$ và $y_N = 0$. Đường này không đóng, nhưng các đầu mút của nó được phép di chuyển trên $O$. Vậy ta lấy các biến $x_1, \dots, x_N$ và $y_1, \dots, y_{N - 1}$, đặt $y_0 = 0$, và định nghĩa
$$ \mathcal{A}_0 = -V_0(x_1, 0) + \sum_{j = 1}^{N - 1}\Bigl( \langle y_j, x_{j + 1} - x_j \rangle - V_j(x_{j + 1}, y_j) \Bigr) . $$ {#eq:genf-free-action}
Điểm $x_0$ không xuất hiện, vì nó sẽ đứng trong tích với $y_0 = 0$.

::: theorem thm:genf-zero-section (Các ảnh của lát cắt không) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $\varphi \in \operatorname{Ham}(T^*T^n)$. Khi đó $\varphi(O)$ và $O$ có ít nhất $n + 1$ điểm chung. Nếu chúng hoành với nhau tại mỗi điểm chung, thì chúng có ít nhất $2^n$ điểm chung.
:::

::: proof
*Các điểm tới hạn.* Các đạo hàm theo $y_j$ với $1 \le j \le N - 1$ và theo $x_{j + 1}$ với $0 \le j \le N - 2$ là các đạo hàm trong @eq:genf-gradient, với $y_0 = 0$. Đạo hàm theo $x_N$ là $y_{N - 1} - \partial_xV_{N - 1}(x_N, y_{N - 1})$. Tại một điểm tới hạn, cho $x_0 = x_1 - \partial_yV_0(x_1, 0)$ và $z_0 = (x_0, 0)$. Khi đó các phương trình nói rằng $z_{j + 1} = \Phi_j(z_j)$ với $j < N - 1$, và $\Phi_{N - 1}(z_{N - 1}) = (x_N, 0)$. Vậy $z_N = (x_N, 0)$ là một điểm của $O$ nằm phía trên $\varphi(O)$. Ngược lại, một điểm $(x_N, 0)$ nằm phía trên $\varphi(O) \cap O$ xác định $z_0 = \tilde\varphi_1^{-1}(z_N)$ và toàn bộ đường. Một phép dịch chung của mọi $x_j$ theo một vectơ của $\mathbb{Z}^n$ không làm thay đổi $\mathcal{A}_0$. Vậy các điểm tới hạn, xét theo modulo các phép dịch này, tương ứng một đối một với các điểm của $\varphi(O) \cap O$.

*Dạng ở vô cực.* Dùng $x_N \in T^n$ và $\zeta_j = x_{j + 1} - x_j$, $y_j$ với $1 \le j \le N - 1$ làm các tọa độ. Khi đó $\mathcal{A}_0$ là một hàm trên $T^n \times \mathbb{R}^{2n(N - 1)}$. Nó là $\sum_j\langle y_j, \zeta_j \rangle$ cộng với một hàm bị chặn có các đạo hàm bị chặn. Dạng toàn phương này không có hạt nhân và có chỉ số $n(N - 1)$. Với $N = 1$ hàm này là $-V_0(x_1, 0)$ trên $T^n$. Theo @thm:genf-cuplength với $m = n$ có ít nhất $n + 1$ điểm tới hạn.

*Các điểm giao hoành.* Chứng minh của @lem:genf-hessian áp dụng được cho mỗi bước. Vậy hạt nhân của ma trận Hesse của $\mathcal{A}_0$ gồm các danh sách với $\delta z_{j + 1} = d\Phi_j\,\delta z_j$, $\delta y_0 = 0$ và $\delta y_N = 0$. Một danh sách như vậy được xác định bởi $\delta z_N$, và $\delta z_N$ chạy qua $T(\varphi(O)) \cap T(O)$ tại điểm chung. Cả hai không gian có số chiều $n$ trong một không gian có số chiều $2n$. Vậy điểm tới hạn là không suy biến khi và chỉ khi điểm chung là giao hoành. Theo phần 2 của @prop:genf-morse-inequality có ít nhất $2^n$ điểm.
:::

@fig:genf-zero-section cho thấy trường hợp $n = 1$, một đường tròn trong hình trụ. Ở đây lý do là diện tích. Tích phân của $y\,dx$ trên $\varphi(O)$ bằng $0$ như với $O$, nên $\varphi(O)$ không thể nằm về một phía của $O$.

::: figure fig:genf-zero-section {fig=g16-genf-zero-section width=0.95}
Các ảnh của lát cắt không $O$ của $T^*S^1$, đường nằm ngang, dưới một dòng Hamilton. Cạnh trái của mỗi hình được dán với cạnh phải. (a) Sau một thời gian ngắn, ảnh là đồ thị của một hàm có tích phân bằng không. (b) Sau một thời gian dài hơn, nó không phải là một đồ thị. Các chấm là các điểm chung với $O$.
:::

## Các phân thớ đối tiếp xúc khác

::: theorem thm:genf-cotangent (Các ảnh của lát cắt không trong $T^*Q$) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $Q$ là một đa tạp đóng liên thông và $\varphi \in \operatorname{Ham}(T^*Q)$. Khi đó $\varphi(Q)$ gặp lát cắt không $Q$ tại ít nhất $\operatorname{cl}(Q; \mathbb{F}_2) + 1$ điểm.
:::

Ta phát biểu định lý này mà không chứng minh. Hofer chứng minh nó bằng các đường trong một không gian vô hạn chiều [@hofer1985]. Laudenbach và Sikorav tìm ra một chứng minh với các đường gãy trong một không gian hữu hạn chiều [@laudenbachsikorav1985]. Với $Q = T^n$ nó là phần thứ nhất của @thm:genf-zero-section. Phần này là của Chaperon, người đã đưa ra một chứng minh với các đường gãy trong [@chaperon1984].

Đây là lý do thứ hai khiến $\varphi(Q)$ gặp $Q$. Lý do thứ nhất là số tự giao (@thm:lagr-self-intersection), cần có $\chi(Q) \ne 0$. Với xuyến thì $\chi(T^n) = 0$, và số này không cho điều gì. Thật vậy, đồ thị của $dx_1$ không gặp $O$, và ta đi đến nó bằng phép đẳng luân symplectic $(x, y) \mapsto (x, y + te_1)$. Vậy điều kiện Hamilton là cần thiết (@exr:genf-closed-form).

::: check chk:genf-zero-section
1. Viết $\mathcal{A}_0$ với $n = 1$, $N = 2$ và $V_0 = V_1 = V$. Nó có những biến nào?
2. Chứng tỏ rằng $(x, y) \mapsto (x, y + 1)$ trên $T^*S^1$ không thuộc $\operatorname{Ham}(T^*S^1)$.
3. Cho $\varphi$ là dòng tại thời điểm $1$ của một hàm $S(x)$ trên $T^n$, được cắt về không với $|y|$ lớn. Những điểm nào thuộc $\varphi(O) \cap O$?
:::
