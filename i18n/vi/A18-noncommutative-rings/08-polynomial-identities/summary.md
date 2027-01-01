---
title: "Tóm tắt"
source: content/A18-noncommutative-rings/08-polynomial-identities/summary.md
source_hash: "0327da2e"
translator: agent
reviewed_by: ""
---

- Các ma trận $2 \times 2$ trên một vành giao hoán thỏa @eq:plyi-wagner, vì bình phương của một ma trận có vết $0$ là một ma trận vô hướng (@sec:plyi-opening).
- Một đồng nhất thức đa thức của một $k$-đại số $A$ là một đa thức khác không $f \in k\langle X \rangle$ mà mọi giá trị của nó trên $A$ đều bằng $0$; một PI-đại số là một đại số có một $f$ như vậy (@def:plyi-identity). Nếu $A \neq 0$ thỏa một đồng nhất thức bậc $d$, thì $A$ thỏa một đồng nhất thức đa tuyến tính có bậc không lớn hơn $d$, trong đó $x_1 \cdots x_m$ có hệ số $1$ (@prop:plyi-linearization).
- Một đồng nhất thức đa tuyến tính của một đại số $A$ có đơn vị chuyển sang $A \otimes_k C$ với mọi $k$-đại số giao hoán $C$ (@prop:plyi-extension). Các đồng nhất thức chuyển sang đại số con, đại số thương và tích. Một đại số có chiều nhỏ hơn $m$ thỏa đồng nhất thức chuẩn $s_m$ (@prop:plyi-standard).
- Đại số tự do $k\langle x, y \rangle$ không thỏa đồng nhất thức nào, và trong đặc số $0$, đại số Weyl $A_1(k)$ cũng vậy (@prop:plyi-no-identity).
- Cầu thang các ma trận đơn vị cơ sở cho thấy $M_n(k)$ không thỏa đồng nhất thức nào có bậc nhỏ hơn $2n$ (@prop:plyi-staircase). Vậy một đại số có một đồng nhất thức bậc $d$ không chứa bản sao nào của $M_m(k)$ với $2m > d$, kể cả trong một đại số thương của một đại số con (@cor:plyi-staircase-bound).
- Vết của $\operatorname{adj}(xI - b)$ là $\chi'(x)$ (@lem:plyi-trace-adjugate). Trên một $\mathbb{Q}$-đại số giao hoán, một ma trận $b$ sao cho $\operatorname{Tr}(b^j) = 0$ với $1 \leq j \leq n$ thì có $b^n = 0$ (@lem:plyi-nilpotent-trace).
- Amitsur và Levitzki: $M_n(C)$ thỏa $s_{2n}$ với mọi vành giao hoán $C$ (@thm:plyi-amitsur-levitzki). Chứng minh đặt $a = \sum_i a_i e_i$ trong một đại số ngoài; ở đó $a^{2n} = s_{2n}(a_1, \dots, a_{2n}) \, e_1 \cdots e_{2n}$ (@eq:plyi-rosset).
- Một PI-đại số nguyên thủy trái là $M_m(D)$ với $2m \leq d$, và $D$ thỏa cùng các đồng nhất thức (@lem:plyi-primitive-bound). Vành chia $D$ có một trường con $K$ chứa tâm $F$ với $C_D(K) = K$. Khi đó $D \otimes_F K \cong M_r(K)$, và $\dim_F D = r^2$ với $2r \leq d$ (@lem:plyi-maximal-subfield, @lem:plyi-split).
- Kaplansky: một PI-đại số nguyên thủy trái $A$ trên một trường là vành đơn, tâm $F$ của $A$ là một trường, và $\dim_F A = n^2$ với $2n \leq d$ (@thm:plyi-kaplansky). Khi đó $A$ thỏa $s_{2n}$ (@cor:plyi-kaplansky-standard).
- Các từ trên một bảng chữ cái hữu hạn mang thứ tự bậc-từ điển (@lem:plyi-deglex). Một từ $m$-phân tách được chứa $m$ từ con có tích lớn hơn tích theo mọi thứ tự khác (@def:plyi-divisible).
- Mọi tập vô hạn các từ đóng với việc lấy từ con đều chứa các từ con của một từ hồi quy đều (@lem:plyi-recurrent). Một từ hồi quy đều với $P(n) \leq n$ là tuần hoàn (@lem:plyi-periodic).
- Shirshov: một PI-đại số hữu hạn sinh có đơn vị, trong đó các giá trị $w(y)$ của mọi từ có độ dài nhỏ hơn $d$ đều đại số, thì có chiều hữu hạn (@thm:plyi-shirshov).
- Trong một PI-đại số, một iđêan trái nil khác không cho một iđêan trái lũy linh khác không và một iđêan lũy linh khác không (@lem:plyi-nil). Trong một PI-đại số có đơn vị, mọi iđêan một phía nil đều nằm trong $\operatorname{Nil}_*(A)$ (@prop:plyi-semiprime).
- Bài toán Kurosh có câu trả lời khẳng định cho các PI-đại số: một PI-đại số hữu hạn sinh mà mọi phần tử đều đại số thì có chiều hữu hạn, và một PI-đại số hữu hạn sinh và nil thì lũy linh (@prop:plyi-kurosh). Golod đã dựng những đại số nil hữu hạn sinh có chiều vô hạn (@thm:plyi-golod, chỉ phát biểu).
- Các đồng nhất thức của $A$ tạo thành một T-iđêan $\operatorname{Id}(A)$. Kemer đã chứng minh rằng trong đặc số $0$, mỗi T-iđêan có một cơ sở hữu hạn; điều này sai trong đặc số dương. Trong đặc số $0$, các đối chiều $c_n(A)$ của một PI-đại số tăng không nhanh hơn một hàm mũ, và $\sqrt[n]{c_n(A)}$ có giới hạn là một số nguyên (@sec:plyi-next, chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $k\langle X \rangle$ | đại số tự do trên tập đếm được các biến $X = \{x_1, x_2, \dots\}$ | @sec:plyi-identities |
| $s_m$ | đa thức chuẩn $\sum_{\sigma \in S_m} \operatorname{sgn}(\sigma) \, x_{\sigma(1)} \cdots x_{\sigma(m)}$ | @sec:plyi-identities |
| $E_{ij}$ | ma trận đơn vị cơ sở có phần tử $1$ ở vị trí $(i, j)$ và $0$ ở các vị trí khác | @sec:plyi-lower-bound |
| $\operatorname{Tr}(b)$ | vết của một ma trận vuông $b$ | @sec:plyi-amitsur-levitzki |
| $\chi(x)$ | đa thức đặc trưng $\det(xI - b)$ của $b \in M_n(R)$ | @sec:plyi-amitsur-levitzki |
| $\operatorname{adj}(c)$ | ma trận phụ hợp của một ma trận vuông $c$ | @sec:plyi-amitsur-levitzki |
| $\omega[i, j)$ | từ con $\omega_i \cdots \omega_{j-1}$ của một từ vô hạn $\omega$ | @sec:plyi-shirshov |
| $P(n)$ | số các từ con khác nhau độ dài $n$ của một từ vô hạn | @sec:plyi-shirshov |
| $L(u)$ | một độ dài sao cho mỗi từ con có độ dài đó đều chứa từ con $u$ | @sec:plyi-shirshov |
| $w(y)$ | giá trị $y_{i_1} \cdots y_{i_l}$ của từ $w = x_{i_1} \cdots x_{i_l}$ | @sec:plyi-shirshov |
| $f^{\mathrm{op}}$ | đa thức $f$ với mỗi từ được đọc ngược | @sec:plyi-nil |
| $N^1$ | đại số $k \oplus N$, nhận được khi ghép thêm một phần tử đơn vị vào một đại số $N$ | @sec:plyi-kurosh |
| $\operatorname{Id}(A)$ | T-iđêan của mọi đồng nhất thức của $A$, cùng với $0$ | @sec:plyi-next |
| $P_n$ | không gian các đa thức đa tuyến tính bậc $n$ theo $x_1, \dots, x_n$ | @sec:plyi-next |
| $c_n(A)$ | đối chiều $\dim P_n / (P_n \cap \operatorname{Id}(A))$ | @sec:plyi-next |
