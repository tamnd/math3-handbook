---
title: "Định lý cho các quan hệ dồi dào"
source: content/G9-differential-topology/11-immersions-h-principle/06-hpri-ample.md
source_hash: "267d90f0"
translator: agent
reviewed_by: ""
---

Phép tạo nếp gợn sửa đạo hàm theo một hướng. Mục này áp dụng nó cho lần lượt từng tọa độ, rồi cho lần lượt từng bản đồ. Kết quả là một định lý về mọi quan hệ để lại đủ chỗ cho các vòng.

## Quan hệ dồi dào

::: definition def:hpri-ample (Quan hệ dồi dào) {lean="none: Mathlib không có jet và không có quan hệ dồi dào; dự án Lean về phép lộn mặt cầu định nghĩa chúng ở ngoài Mathlib"}
Cho $\mathcal{R} \subseteq J^1(M, N)$. Cho $x \in M$ và $y \in N$, cho $L \colon T_xM \to T_yN$ là một ánh xạ tuyến tính, cho $H \subset T_xM$ là một siêu phẳng, và cho $v \in T_xM$ là một vectơ nằm ngoài $H$. *Lát cắt* $\mathcal{R}(L, H, v)$ là tập mọi $w \in T_yN$ sao cho ánh xạ tuyến tính $L'$ với $L'|_H = L|_H$ và $L'(v) = w$ thỏa mãn $(x, y, L') \in \mathcal{R}$.

Quan hệ $\mathcal{R}$ là một **quan hệ dồi dào** nếu với mọi dữ liệu như thế, bao lồi của mỗi thành phần của $\mathcal{R}(L, H, v)$ là toàn bộ $T_yN$. Một lát cắt rỗng không có thành phần nào, nên nó được phép.
:::

Lát cắt chỉ phụ thuộc vào $L|_H$. Việc chọn $v$ không quan trọng. Một vectơ khác nằm ngoài $H$ là $v' = av + z$ với $a \neq 0$ và $z \in H$, và $L'(v') = a L'(v) + L(z)$. Vậy lát cắt với $v'$ là ảnh của lát cắt với $v$ qua song ánh affine $w \mapsto aw + L(z)$. Ánh xạ này biến các thành phần thành các thành phần và biến các bao lồi thành các bao lồi.

::: example ex:hpri-slices (Ba lát cắt)
@fig:hpri-ample cho thấy ba lát cắt.

- Các phép dìm của một đường cong vào mặt phẳng, $m = 1$ và $n = 2$. Ở đây $H = \{0\}$, và lát cắt là $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. Nó liên thông, và bao lồi của nó là cả mặt phẳng.
- Các phép dìm của một mặt vào không gian, $m = 2$ và $n = 3$. Nếu $L$ đơn ánh trên đường thẳng $H$ thì lát cắt là phần bù của đường thẳng $L(H)$ trong $\mathbb{R}^3$. Nó liên thông, và bao lồi của nó là $\mathbb{R}^3$.
- Các phép dìm của một mặt vào mặt phẳng, $m = n = 2$. Lát cắt là phần bù của một đường thẳng trong $\mathbb{R}^2$. Nó có hai thành phần, và mỗi thành phần là một nửa mặt phẳng và là bao lồi của chính nó. Vậy quan hệ này không dồi dào.

Với các hàm trên đường tròn có $f' \neq 0$, lát cắt là $\mathbb{R} \setminus \{0\}$, có hai thành phần là hai nửa đường thẳng. Quan hệ này cũng không dồi dào.
:::

::: figure fig:hpri-ample {fig=g9-hpri-ample width=1.0}
Ba lát cắt của quan hệ của các phép dìm. (a) Với một đường cong vào mặt phẳng, lát cắt là mặt phẳng bỏ đi một điểm: dồi dào. (b) Với một mặt vào không gian, lát cắt là không gian bỏ đi một đường thẳng: dồi dào. (c) Với một mặt vào mặt phẳng, lát cắt là mặt phẳng bỏ đi một đường thẳng. Hai nửa mặt phẳng đều lồi, nên quan hệ không dồi dào.
:::

## Định lý

::: theorem thm:hpri-ample (Nguyên lý h cho các quan hệ mở và dồi dào) {lean="none: Mathlib không có định lý này; dự án Lean về phép lộn mặt cầu chứng minh nó ở ngoài Mathlib"}
Cho $P$, $M$ và $N$ là các đa tạp không có biên, compact hoặc không, trong đó $N$ là một đa tạp con của một $\mathbb{R}^K$ nào đó và là một tập con đóng. Giả sử $\mathcal{R} \subseteq J^1(M, N)$ là mở và dồi dào. Cho $F_p = (f_p, A_p)$, $p \in P$, là một họ các nghiệm hình thức của $\mathcal{R}$ trơn theo $(p, x)$. Cho $C \subseteq P \times M$ là một tập đóng, và giả sử $F_p$ là holonomic tại $x$ với mọi $(p, x)$ trong một lân cận của $C$. Cho $\delta \colon P \times M \to (0, \infty)$ là một hàm liên tục.

Khi đó có các nghiệm hình thức $F_{p,t} = (f_{p,t}, A_{p,t})$ của $\mathcal{R}$ với $p \in P$ và $0 \leq t \leq 1$, trơn theo $(p, x, t)$, sao cho

1. ta có $F_{p,0} = F_p$, và $F_{p,1}$ là holonomic với mỗi $p$;
2. ta có $F_{p,t} = F_p$ tại $x$ với mọi $t$ và mọi $(p, x)$ trong một lân cận của $C$;
3. ta có $|f_{p,t}(x) - f_p(x)| < \delta(p, x)$ với mọi $(p, x, t)$.
:::

Vậy một quan hệ mở và dồi dào thỏa mãn nguyên lý h trong mọi dạng của @def:hpri-h-principle. Cách giải một quan hệ như thế này là phương pháp **tích phân lồi** của Gromov [@gromov1973]. Với một nghiệm hình thức duy nhất, hãy lấy $P$ là một điểm. Chứng minh có một bước địa phương và một bước toàn cục. Ta viết $q = (p, x)$ cho các điểm của $Q = P \times M$, và xem họ này như một ánh xạ $f \colon Q \to N$ cùng với các ánh xạ tuyến tính $A_q \colon T_xM \to T_{f(q)}N$. Không có điều kiện nào đặt lên các đạo hàm theo hướng của $P$.

::: proposition prop:hpri-local (Bước địa phương) {lean="none: Mathlib không có mệnh đề này; dự án Lean về phép lộn mặt cầu có một phát biểu địa phương thuộc loại này ở ngoài Mathlib"}
Trong tình huống của @thm:hpri-ample, cho $U \subseteq Q$ là một tập mở có một bản đồ là tích của một bản đồ của $P$ và một bản đồ của $M$. Giả sử $f(U)$ nằm trong miền xác định của một bản đồ của $N$. Cho $K \subset U$ là một tập compact và $\varepsilon > 0$. Khi đó có một đồng luân $F^t = (f^t, A^t)$, $0 \leq t \leq 1$, gồm các họ nghiệm hình thức với $F^0 = F$ sao cho

1. cặp $F^1$ là holonomic tại mọi điểm ở gần $C \cup K$;
2. ta có $F^t = F$ ở gần $C$ và ở ngoài một tập con compact của $U$, với mọi $t$;
3. ta có $|f^t - f| < \varepsilon$.
:::

::: proof
*Kế hoạch.* Trong các bản đồ, ta xử lý lần lượt từng hướng $1, \dots, m$. Trong mỗi bước, ta lấy các vòng bắt đầu từ đạo hàm cũ $A_j$ và có trung bình $\partial_jf$, rồi tạo nếp gợn. Đồng luân của các ánh xạ tuyến tính chạy dọc theo các vòng.

*Trong các bản đồ.* Bây giờ $U$ là một tập con mở của $\mathbb{R}^d \times \mathbb{R}^m$ với các điểm $q = (p, x)$, còn $f$ và các cột $A_1, \dots, A_m$ của $A$ là các ánh xạ trơn từ $U$ đến $\mathbb{R}^n$. Các jet $(q, f(q), A(q))$ nằm trong một tập mở, và ta vẫn gọi tập này là $\mathcal{R}$. Tính holonomic có nghĩa là $A_i = \partial_i f$ với $i = 1, \dots, m$. Chọn các tập compact
$$ K = K_m \subset \operatorname{int} K_{m-1} \subset \dots \subset \operatorname{int} K_0 \subset K_0 \subset U . $$
Ta dựng các đồng luân từ $F = F^{(0)}$ đến $F^{(1)}$, từ $F^{(1)}$ đến $F^{(2)}$ và cứ như thế cho đến $F^{(m)}$. Chúng là hằng ở gần $C$ và ở ngoài $K_0$, và
$$ A^{(j)}_i = \partial_i f^{(j)} \quad \text{ở gần } K_j \text{ với } i = 1, \dots, j . $$ {#eq:hpri-induction}
Với $j = m$, đây là khẳng định thứ nhất ở gần $K$. Ở gần $C$ không có gì thay đổi, nên ở đó $F^{(m)}$ cũng là holonomic.

*Bước $j$.* Cho trước $F^{(j-1)}$, và viết nó là $(f, A)$. Với $q \in U$, gọi $\Omega_q$ là tập các vectơ $w$ sao cho ma trận $A(q)$, sau khi thay cột $A_j(q)$ bằng $w$, cho một jet trong $\mathcal{R}$. Đây là một lát cắt của $\mathcal{R}$, trong đó $H$ sinh bởi các hướng $i \neq j$. Tập $\Omega = \{(q, w) : w \in \Omega_q\}$ là mở, và $b(q) = A_j(q) \in \Omega_q$. Vì $\mathcal{R}$ dồi dào, thành phần của $b(q)$ trong $\Omega_q$ có bao lồi là $\mathbb{R}^n$. Vậy bao lồi này chứa $g(q) = \partial_j f(q)$, và ở gần $C$ ta có $g = b$. Theo @lem:hpri-loop, có các vòng $\gamma_q$ trong $\Omega_q$, trơn theo $(q, s)$, với
$$ \gamma_q(0) = A_j(q), \qquad \overline{\gamma_q} = \partial_j f(q), \qquad \gamma_q \text{ là hằng với } q \text{ ở gần } C . $$
Chọn các hàm trơn $\chi_1, \chi \colon U \to [0, 1]$ có giá compact nằm trong $\operatorname{int} K_{j-1}$ sao cho $\chi_1 = 1$ ở gần $K_j$ và $\chi = 1$ ở gần giá của $\chi_1$. Cho $f_N$ là kết quả của phép tạo nếp gợn @eq:hpri-corrugation với $\chi$. Với $0 \leq t \leq 1$, đặt
$$ \begin{aligned} f^t &= f + t (f_N - f) , \\ A_j^t &= \gamma_q(t \chi_1 N x_j) + t \chi_1 \bigl( \partial_j f_N - \gamma_q(N x_j) \bigr) , \\ A_i^t &= A_i + t \chi_1 (\partial_i f_N - \partial_i f) \quad \text{với } i < j , \qquad A_i^t = A_i \quad \text{với } i > j . \end{aligned} $$ {#eq:hpri-step}

*Hai đầu.* Tại $t = 0$, ta có $A_j^0 = \gamma_q(0) = A_j$, nên ta bắt đầu tại $(f, A)$. Tại $t = 1$ và ở gần $K_j$, nơi $\chi_1 = 1$, ta được $A_j^1 = \partial_j f_N$. Với $i < j$, ta có $A_i = \partial_i f$ ở gần $K_{j-1}$ theo @eq:hpri-induction cho $j - 1$, nên $A_i^1 = \partial_i f_N$ ở gần $K_j$. Đây là @eq:hpri-induction cho $j$. Ở nơi $\chi = 0$ thì cũng có $\chi_1 = 0$, và không có gì thay đổi. Với $q$ ở gần $C$, vòng là hằng, nên $\Gamma(q, u) = 0$, $f_N = f$ và $A_j^t = A_j + t\chi_1(\partial_j f - A_j) = A_j$. Vậy ở gần $C$ không có gì thay đổi.

*Các jet luôn nằm trong $\mathcal{R}$.* Trên giá của $\chi_1$, ta có $\chi = 1$. Vậy khi áp dụng @prop:hpri-corrugation cho giá compact của $\chi$, ta được một hằng số $c$ với
$$ |f_N - f| \leq \frac{c}{N}, \qquad \chi_1 |\partial_i f_N - \partial_i f| \leq \frac{c}{N} \ (i < j), \qquad \chi_1 |\partial_j f_N - \gamma_q(N x_j)| \leq \frac{c}{N} . $$
Vậy jet $(q, f^t, A^t)$ gần tùy ý với jet $\bigl(q, f(q), A(q) \text{ có cột } \gamma_q(t\chi_1 N x_j) \text{ thay cho } A_j \bigr)$. Tập mọi jet $(q, f(q), A(q)$ có cột $\gamma_q(s)$ thay cho $A_j)$ với $q \in \operatorname{supp} \chi$ và $s \in [0, 1]$ là compact, và nó nằm trong tập mở $\mathcal{R}$. Vậy với $N$ lớn, các jet $(q, f^t, A^t)$ nằm trong $\mathcal{R}$ với mọi $q$ và $t$. Với $N$ lớn, ta cũng có $|f^t - f| < \varepsilon/m$.

Cuối cùng, ta nối $m$ đồng luân này thành một đồng luân trơn bằng hàm bậc thang trơn $h$ của @eq:pou-step.
:::

Hai hàm cắt giải quyết khó khăn đã nêu trong mục trước. Trong miền mà $\chi_1$ nằm giữa $0$ và $1$, cột mới không phải là một hỗn hợp của $A_j$ và $\gamma_q(Nx_j)$. Nó là một điểm của vòng tại một thời điểm sớm hơn, nên nó vẫn nằm trong $\Omega_q$, sai khác $O(1/N)$. Trong miền này, cặp không phải là holonomic, và cũng không cần là holonomic.

::: proof (Chứng minh định lý)
*Kế hoạch.* Ta phủ $Q$ bằng các bản đồ nhỏ và áp dụng bước địa phương trong từng bản đồ. Một bước sau không được rời khỏi bản đồ của $N$ ứng với nó, và không được phá hỏng những gì các bước trước đã làm.

*Phủ.* Mỗi điểm của $Q$ có một lân cận mở có bao đóng compact, nằm trong một bản đồ tích và được $f$ đưa vào miền xác định của một bản đồ của $N$. Như trong Bước 2 của chứng minh của @lem:hpri-loop, một phân hoạch đơn vị cho một phủ hữu hạn địa phương của $Q$ gồm đếm được tập mở $U_1, U_2, \dots$ như thế, và cho các tập đóng $K_i \subset U_i$ vẫn phủ $Q$. Các tập $K_i$ là compact. Gọi $V_i$ là miền xác định của bản đồ của $N$ với $f(\overline{U_i}) \subset V_i$. Vì $f(\overline{U_i})$ compact, có một $\varepsilon_i > 0$ sao cho mỗi ánh xạ $\tilde{f} \colon Q \to N$ với $|\tilde{f} - f| < \varepsilon_i$ trên $\overline{U_i}$ thỏa mãn $\tilde{f}(\overline{U_i}) \subset V_i$. Ta cũng lấy $\varepsilon_i \leq \delta$ trên $\overline{U_i}$. Mỗi điểm của $Q$ có một lân cận chỉ gặp hữu hạn tập $\overline{U_i}$. Vậy @lem:trnv-small-function cho một hàm liên tục $\eta > 0$ trên $Q$ với $\eta \leq \varepsilon_i$ trên $\overline{U_i}$ với mọi $i$.

*Các giai đoạn.* Đặt $F^{(0)} = F$. Giả sử $F^{(i-1)}$ là một họ các nghiệm hình thức holonomic ở gần $C_i = C \cup K_1 \cup \dots \cup K_{i-1}$, với $|f^{(i-1)} - f| < (1 - 2^{1-i}) \eta$ nếu $i > 1$. Khi đó $f^{(i-1)}$ đưa $U_i$ vào $V_i$. Áp dụng @prop:hpri-local cho $F^{(i-1)}$, tập mở $U_i$, tập compact $K_i$, tập đóng $C_i$ và số $\varepsilon = 2^{-i} \min_{\overline{U_i}} \eta$. Kết quả $F^{(i)}$ là holonomic ở gần $C_i \cup K_i$, và $|f^{(i)} - f| < (1 - 2^{-i})\eta$. Đồng luân này là hằng ở gần $C_i$ và ở ngoài một tập con compact của $U_i$.

*Giới hạn.* Hãy chạy đồng luân của giai đoạn $i$ khi $t$ nằm trong khoảng $[1 - 2^{1-i}, 1 - 2^{-i}]$, dùng hàm bậc thang trơn $h$ để đồng luân là hằng ở gần hai đầu. Một điểm của $Q$ có một lân cận chỉ gặp hữu hạn tập $U_i$. Ở đó chỉ có hữu hạn giai đoạn làm thay đổi điều gì, nên họ $F_{p,t}$ là hằng khi $t$ ở gần $1$. Họ này mở rộng được đến $t = 1$ và trơn theo $(p, x, t)$. Nếu $q \in K_i$ thì $F^{(i)}$ là holonomic ở gần $q$, và các giai đoạn sau không thay đổi nó ở gần $q$. Vậy $F_{p,1}$ là holonomic ở mọi nơi. Ở gần $C$, mọi giai đoạn đều là hằng. Nói chính xác hơn, ở gần một điểm của $C$ chỉ có hữu hạn giai đoạn tác động, và mỗi giai đoạn đó là hằng ở gần điểm này. Khoảng cách nhỏ hơn $\eta \leq \delta$.
:::

Nếu $P \times M$ compact thì hữu hạn giai đoạn là đủ. Định lý không nói gì về các đa tạp có biên, và ta không cần chúng.

::: pitfall pit:hpri-order (Thứ tự của các lựa chọn)
Trong bước $j$, số $N$ được chọn sau các vòng, và các vòng được chọn sau bước $j - 1$. Các đạo hàm theo các hướng $i < j$ thay đổi một chút trong mỗi bước sau. Vậy $A_i$ phải đi theo chúng, như trong @eq:hpri-step. Nếu quên điều này thì cặp chỉ là holonomic theo hướng cuối cùng.
:::

::: check chk:hpri-ample
1. Cho $\mathcal{R}$ là quan hệ $\partial_1 f \neq 0$ cho các ánh xạ $f \colon \mathbb{R}^2 \to \mathbb{R}^2$. Nó có dồi dào không?
2. Quan hệ của các ánh xạ rút ngắn $\mathbb{R} \to \mathbb{R}^2$ có dồi dào không?
3. Trong chứng minh của @prop:hpri-local, tại sao $A_j^t$ được định nghĩa với $\gamma_q(t \chi_1 N x_j)$ mà không phải với $\gamma_q(tNx_j)$?
:::
