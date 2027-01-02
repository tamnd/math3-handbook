---
title: Một mô hình từ dữ liệu
source: content/C24-control-theory/03-observability/07-obsv-hankel.md
source_hash: "c170b6f9"
translator: agent
reviewed_by: ""
---

Một thí nghiệm cho đáp ứng của một hệ có một đầu vào và một đầu ra đối với một cú đẩy ngắn và mạnh, được lấy mẫu thành các số $h_1, h_2, h_3, \dots$. Những dãy nào đến từ một hệ theo cách này, và số chiều nhỏ nhất của một hệ như vậy là bao nhiêu? Câu trả lời dùng các ma trận $H_{K,K}$ của @eq:obsv-factor.

## Tiêu chuẩn hạng

Cho $h_1, h_2, \dots$ là các ma trận thực cỡ $p \times m$. Với $r, s \ge 1$, **ma trận Hankel khối** $H_{r,s}$ là ma trận cỡ $rp \times sm$ có khối $h_{i + j - 1}$ tại vị trí $(i, j)$. Khối này chỉ phụ thuộc vào $i + j$. Ta cho $H^\sigma_{r,s}$ là ma trận có khối $h_{i + j}$ tại vị trí $(i, j)$; nó là $H_{r,s}$ của dãy đã dịch $h_2, h_3, \dots$. Một hệ $(A, B, C)$ có số chiều $n$ là một thể hiện của dãy nếu $h_k = C A^{k-1} B$ với mọi $k \ge 1$.

::: theorem thm:obsv-ho-kalman (Ho và Kalman) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $h_1, h_2, \dots$ là các ma trận thực cỡ $p \times m$.

1. Có một hệ là thể hiện của dãy khi và chỉ khi các hạng của mọi $H_{r,s}$ có một cận chung.
2. Cho $\rho$ là hạng lớn nhất trong số các hạng này (không phải bán kính phổ $\rho(A)$ của @sec:obsv-external). Khi đó $\rho$ là số chiều nhỏ nhất của một hệ là thể hiện của dãy.
3. Cho $K \ge 1$ với $\operatorname{rank} H_{K,K} = \rho \ge 1$. Viết $H_{K,K} = PQ$ với một ma trận $P$ cỡ $Kp \times \rho$ và một ma trận $Q$ cỡ $\rho \times Km$, cả hai có hạng $\rho$. Đặt $P^L = (P^{\mathsf T} P)^{-1} P^{\mathsf T}$ và $Q^R = Q^{\mathsf T} (Q Q^{\mathsf T})^{-1}$. Cho $B$ là $m$ cột đầu tiên của $Q$, và cho $C$ là $p$ hàng đầu tiên của $P$. Với
$$ A = P^L H^\sigma_{K,K} Q^R $$ {#eq:obsv-ho-kalman}
hệ $(A, B, C)$ có số chiều $\rho$ là một thể hiện của dãy.
:::

Chứng minh có bốn bước.

1. Một thể hiện có số chiều $n$ cho $H_{r,s} = \mathcal{O}_r \mathcal{C}_s$, nên mỗi hạng không quá $n$.
2. Nếu các hạng bị chặn, một không gian cột cố định $\mathcal{X}$ có số chiều $\rho$ chứa các cột của mọi $H_{K,s}$.
3. Phép dịch chuyển mỗi cột khối của $H_{K,s}$ sang cột khối kế tiếp là một ánh xạ tuyến tính $\mathcal{A}$ được xác định đúng đắn trên $\mathcal{X}$.
4. Trong một cơ sở của $\mathcal{X}$, ánh xạ $\mathcal{A}$ trở thành $A$, và hàng khối đầu tiên của $\mathcal{A}^{k-1}$ áp dụng cho cột khối đầu tiên cho $h_k = C A^{k-1} B$.

::: proof
*Bước 1.* Cho $(A, B, C)$ có số chiều $n$ là một thể hiện của dãy. Khối của $\mathcal{O}_r \mathcal{C}_s$ tại vị trí $(i, j)$ là $C A^{i-1} A^{j-1} B = h_{i + j - 1}$, nên $H_{r,s} = \mathcal{O}_r \mathcal{C}_s$. Tích này có một thừa số cỡ $n \times sm$, nên hạng của nó không quá $n$. Vậy các hạng có cận $n$, và $\rho \le n$. Điều này chứng minh một chiều của phần 1, và chứng minh rằng không có thể hiện nào có số chiều nhỏ hơn $\rho$.

*Bước 2.* Cho các hạng có một cận chung, và cho $\rho$ là giá trị lớn nhất của chúng. Nếu $\rho = 0$, mọi $h_k$ bằng $0$, và hệ có số chiều $0$ là một thể hiện của dãy. Cho $\rho \ge 1$. Với $r \le r'$ và $s \le s'$, ma trận $H_{r,s}$ là góc trên bên trái của $H_{r',s'}$, nên $\operatorname{rank} H_{r,s} \le \operatorname{rank} H_{r',s'}$. Nếu $\rho$ đạt được tại $(r_0, s_0)$, thì $K = \max(r_0, s_0)$ có $\operatorname{rank} H_{K,K} = \rho$. Vậy một $K$ như trong phần 3 tồn tại. Cố định nó. Với $s \ge K$, các hạng của $H_{K,s}$ và $H_{K+1,s}$ ít nhất bằng $\operatorname{rank} H_{K,K}$ và không quá $\rho$, nên cả hai đều bằng $\rho$. Không gian cột của $H_{K,s}$ chứa không gian cột của $H_{K,K}$, và cả hai có số chiều $\rho$, nên chúng bằng nhau. Gọi không gian này là $\mathcal{X} \subseteq \mathbb{R}^{Kp}$.

Hai sự kiện suy ra với $s \ge K$. Thứ nhất, $\ker H_{K+1,s} \subseteq \ker H_{K,s}$, vì các hàng của $H_{K,s}$ là các hàng đầu tiên của $H_{K+1,s}$. Cả hai hạt nhân có số chiều $sm - \rho$, nên chúng bằng nhau. Thứ hai, các hàng của $H^\sigma_{K,s}$ là $Kp$ hàng cuối cùng của $H_{K+1,s}$. Do đó
$$ H_{K,s} v = 0 \implies H^\sigma_{K,s} v = 0 \qquad (v \in \mathbb{R}^{sm}) . $$ {#eq:obsv-shift-kernel}

*Bước 3.* Mỗi $x \in \mathcal{X}$ có dạng $x = H_{K,s} v$ với một $s \ge K$ và một $v \in \mathbb{R}^{sm}$ nào đó. Đặt $\mathcal{A} x = H^\sigma_{K,s} v$. Giá trị này không phụ thuộc vào cách chọn $s$ và $v$. Thật vậy, nếu $H_{K,s} v = H_{K,s'} v'$ với $s \le s'$, thêm các tọa độ bằng $0$ vào $v$ để được một vectơ $\tilde v \in \mathbb{R}^{s'm}$. Khi đó $H_{K,s'} \tilde v = H_{K,s} v$ và $H^\sigma_{K,s'} \tilde v = H^\sigma_{K,s} v$. Bây giờ @eq:obsv-shift-kernel áp dụng cho $\tilde v - v'$ cho $H^\sigma_{K,s} v = H^\sigma_{K,s'} v'$. Ánh xạ $\mathcal{A}$ tuyến tính. Nó biến $\mathcal{X}$ vào $\mathcal{X}$, vì $H^\sigma_{K,s}$ là ma trận gồm $s$ cột khối cuối cùng của $H_{K,s+1}$, nên $H^\sigma_{K,s} v = H_{K,s+1} (0, v)$.

Cho $c_j$ là cột khối thứ $j$ của $H_{K,s}$ với một $s \ge j$ bất kỳ, tức là ma trận cỡ $Kp \times m$ với các khối $h_j, h_{j+1}, \dots, h_{j + K - 1}$. Ta áp dụng $\mathcal{A}$ cho một ma trận theo từng cột. Cột khối thứ $j$ của $H^\sigma_{K,s}$ là $c_{j+1}$, nên $\mathcal{A} c_j = c_{j+1}$, và bằng quy nạp $c_k = \mathcal{A}^{k-1} c_1$.

*Bước 4.* Cho $H_{K,K} = PQ$ như trong phần 3. Không gian cột $\mathcal{X}$ của $PQ$ nằm trong không gian cột của $P$, và cả hai có số chiều $\rho$. Vậy chúng bằng nhau, và $\rho$ cột của $P$ tạo thành một cơ sở của $\mathcal{X}$. Các ma trận $P^{\mathsf T} P$ và $Q Q^{\mathsf T}$ khả nghịch, như trong Bước 3 của chứng minh @thm:obsv-minimal, nên $P^L P = I$ và $Q Q^R = I$. Khi đó $P = H_{K,K} Q^R$, và $\mathcal{A} P = \mathcal{A} H_{K,K} Q^R = H^\sigma_{K,K} Q^R$. Với $x = Py$ trong $\operatorname{im} P$, ta có $P P^L x = P P^L P y = x$. Các cột của $\mathcal{A} P$ nằm trong $\mathcal{X} = \operatorname{im} P$, nên
$$ \mathcal{A} P = P P^L \mathcal{A} P = P P^L H^\sigma_{K,K} Q^R = P A . $$
Ngoài ra $c_1$ là cột khối đầu tiên của $PQ$, nên $c_1 = PB$. Do đó
$$ c_k = \mathcal{A}^{k-1} P B = P A^{k-1} B . $$
Khối đầu tiên của $c_k$ là $h_k$, và $p$ hàng đầu tiên của $P$ tạo thành $C$. Vậy $h_k = C A^{k-1} B$ với mọi $k \ge 1$. Điều này chứng minh phần 3, chiều còn lại của phần 1, và cùng với Bước 1 cũng chứng minh phần 2.
:::

Cho $(A, B, C)$ là một thể hiện của dãy, cho $D$ là một ma trận thực bất kỳ cỡ $p \times m$, và đặt $G(s) = C (sI - A)^{-1} B + D$. Theo @prop:obsv-external, một hệ có ma trận hữu tỉ $G$ khi và chỉ khi nó là một thể hiện của dãy và có cùng $D$. Vậy $\rho$ là số chiều của các thể hiện cực tiểu của $G$. Theo @thm:obsv-minimal, mọi thể hiện của dãy có số chiều $\rho$ đều điều khiển được và quan sát được, và hai thể hiện bất kỳ trong số đó khác nhau bởi đúng một phép đổi tọa độ $T$.

::: example ex:obsv-fibonacci (Các số Fibonacci)
Cho $h_k = F_k$ với $F_1 = F_2 = 1$ và $F_{k+2} = F_{k+1} + F_k$. Trong mỗi $H_{r,s}$, hàng $i + 2$ là tổng của các hàng $i + 1$ và $i$, nên mỗi hạng không quá $2$. Ma trận $H_{2,2}$ có các hàng $(1, 1)$ và $(1, 2)$ và định thức $1$, nên $\rho = 2$ và $K = 2$. Lấy $P = H_{2,2}$ và $Q = I$. Khi đó $P^L = H_{2,2}^{-1}$, $Q^R = I$, $B = e_1$ và $C = \begin{bmatrix} 1 & 1 \end{bmatrix}$. Ma trận $H^\sigma_{2,2}$ có các hàng $(1, 2)$ và $(2, 3)$, nên
$$ A = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 2 & 3 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix} . $$
Kiểm tra: $CB = 1$, $CAB = 1$ và $CA^2 B = 2$. Thể hiện quen thuộc $\tilde A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$, $\tilde B = e_1$, $\tilde C = e_1^{\mathsf T}$ cũng cho $F_k$, vì $\tilde A^k$ có các hàng $(F_{k+1}, F_k)$ và $(F_k, F_{k-1})$. Chứng minh của @thm:obsv-minimal cho $T = \tilde{\mathcal{O}}^{-1} \mathcal{O}$ với các hàng $(1, 1)$ và $(0, 1)$, và quả thật $T A T^{-1} = \tilde A$, $TB = e_1$ và $C T^{-1} = e_1^{\mathsf T}$.
:::

Định lý đòi hỏi $\operatorname{rank} H_{K,K} = \rho$, tức là hạng lớn nhất. Một lượng dữ liệu hữu hạn không bao giờ cho thấy được rằng $\rho$ đã đạt được, và một $K$ quá nhỏ cho một mô hình sai.

::: example ex:obsv-hankel-short (Một ma trận quá nhỏ)
Cho $h_3 = 1$ và $h_k = 0$ với $k \ne 3$. Ma trận $H_{2,2}$ có các hàng $(0, 0)$ và $(0, 1)$, có hạng $1$. Các thừa số $P = e_2$ và $Q = \begin{bmatrix} 0 & 1 \end{bmatrix}$ cho $B = 0$ và $C = 0$, một mô hình với $h_3 = 0$. Nhưng $H_{3,3}$ có các số $1$ trên đường chéo phụ của nó và có hạng $3$, và không có $H_{r,s}$ nào có hạng lớn hơn. Với $K = 3$ và các thừa số $P = H_{3,3}$, $Q = I$, cách xây dựng cho phép dịch với $A e_1 = e_2$, $A e_2 = e_3$, $A e_3 = 0$, với $B = e_1$ và $C = e_3^{\mathsf T}$. Đây là một thể hiện của $1/s^3$ có số chiều $3$.
:::

Dữ liệu đo được chứa nhiễu đo, và khi đó $H_{K,K}$ thường có hạng đầy đủ. Một cách chọn $P$ và $Q$ trong thực hành dùng phân tích giá trị kỳ dị $H_{K,K} = U \Sigma V^{\mathsf T}$ của @thm:svd. Người ta giữ $\rho$ giá trị kỳ dị lớn nhất, tại chỗ danh sách có một khoảng cách lớn, và đặt $P = U_\rho \Sigma_\rho^{1/2}$ và $Q = \Sigma_\rho^{1/2} V_\rho^{\mathsf T}$, với $\rho$ cột đầu tiên của $U$ và $V$. Với dữ liệu chính xác có hạng $\rho$, đây là một phân tích thành tích như trong phần 3. Với dữ liệu có nhiễu đo, ta không chứng minh cận nào cho sai số của mô hình. @fig:obsv-hankel cho thấy khoảng cách đó với dữ liệu của một hệ có số chiều $3$.

::: figure fig:obsv-hankel {fig=c24-obsv-hankel width=0.6}
Các giá trị kỳ dị của $H_{10,10}$ với dữ liệu $h_k = 2 (0.8)^{k-1} - (0.5)^{k-1} + 0.5 (-0.6)^{k-1}$, trên thang lôgarit. Chấm rỗng: dữ liệu chính xác, với ba giá trị kỳ dị khác $0$. Chấm đặc: cùng dữ liệu đó cộng với $10^{-3}$ nhân các số có phân phối chuẩn tắc từ bộ sinh `numpy.random.default_rng` với hạt giống $1$. Ba giá trị đầu tiên gần như không thay đổi, và bảy giá trị còn lại nằm gần $10^{-3}$.
:::

::: check chk:obsv-hankel
1. Tìm $\rho$ và một thể hiện cho $h_k = 3 \cdot 2^{k-1}$.
2. Tìm $\rho$ và một thể hiện cho $h_1 = 1$ và $h_k = 0$ với $k \ge 2$.
3. Vì sao hạng của $H_{r,s}$ không thể giảm khi $r$ hoặc $s$ tăng?
:::
