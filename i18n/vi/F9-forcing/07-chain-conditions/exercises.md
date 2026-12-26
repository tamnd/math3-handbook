---
title: "Bài tập"
source: content/F9-forcing/07-chain-conditions/exercises.md
source_hash: "4d273fb9"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $M$ là một mô hình bắc cầu đếm được của ZFC.

::: exercise exr:pcar-finite {level=1}
Cho $\mathbb{P}$ là poset gồm mọi dãy các số không và số một có độ dài không vượt quá $3$, trong đó các dãy dài hơn là mạnh hơn.

1. Phản xích lớn nhất có lực lượng là bao nhiêu? Với những bản số vô hạn $\theta$ nào thì $\mathbb{P}$ có $\theta$-cc?
2. Cho $\mathbb{Q}$ là một poset bất kỳ có $\omega$-cc. Chỉ ra rằng mỗi điều kiện có một mở rộng $q$ sao cho mọi mở rộng của $q$ đôi một tương thích.
3. Chỉ ra rằng mỗi bộ lọc generic trên $\mathbb{Q}$ đối với $M$ thuộc $M$, nếu $\mathbb{Q} \in M$ có $\omega$-cc trong $M$.
:::

::: exercise exr:pcar-closed-antichain {level=1}
Cho $\mathbb{P}$ là một poset $\sigma$-đóng không có nguyên tử. Chỉ ra rằng $\mathbb{P}$ có một phản xích có lực lượng $2^{\aleph_0}$. (Xây dựng các điều kiện $p_s$ với các dãy hữu hạn $s$ gồm các số không và số một.) Từ đó suy ra rằng mọi poset $\sigma$-đóng không có nguyên tử đều không có ccc.
:::

::: exercise exr:pcar-powers {level=1}
Cho $M[G]$ là mở rộng của @ex:pcar-aleph-three, trên một mô hình $M$ của GCH. Tìm $2^{\aleph_1}$, $2^{\aleph_2}$ và $2^{\aleph_3}$ trong $M[G]$. Những bản số vô hạn $\mu$ nào với $\mu \le \aleph_4$ thỏa mãn $2^\mu = \mu^+$ trong $M[G]$?
:::

::: exercise exr:pcar-countable-product {level=1}
Cho $\mathbb{P}, \mathbb{Q} \in M$ là các poset đếm được không có nguyên tử, và cho $G \times H$ là một bộ lọc generic trên $\mathbb{P} \times \mathbb{Q}$ đối với $M$. Chỉ ra rằng $\mathbb{P} \times \mathbb{Q}$ có ccc, và $M[G][H] = M[c]$ với một số thực Cohen $c$ nào đó trên $M$.
:::

::: exercise exr:pcar-theta-necessary {level=2}
Giả sử $2^{\aleph_0} \ge \aleph_2$. Với $x \in 2^\omega$, đặt $A_x = \{x \restriction n : n < \omega\}$. Chỉ ra rằng không có ba tập nào trong số các tập đếm được này tạo thành một hệ Δ. Vậy không thể bỏ giả thiết $|\alpha|^{<\kappa} < \theta$ trong @thm:pcar-delta-system với $\kappa = \omega_1$ và $\theta = \omega_2$.
:::

::: exercise exr:pcar-suslin-branch {level=2}
Cho $\mathbb{P} \in M$ là $\sigma$-đóng trong $M$, cho $T \in M$ là một cây có chiều cao $\omega_1$ với các tầng đếm được trong $M$, và giả sử $T$ không có nhánh đồng cuối nào trong $M$. Chỉ ra rằng $T$ không có nhánh đồng cuối nào trong $M[G]$, với $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Vậy một cây Suslin của $M$ không có thêm nhánh không đếm được nào trong $M[G]$. (Giả sử $p$ cưỡng bức rằng $\dot{b}$ là một nhánh đồng cuối. Chỉ ra rằng mỗi $q \le p$ có hai mở rộng, mỗi mở rộng cưỡng bức một đỉnh thuộc $\dot{b}$, sao cho hai đỉnh này khác nhau và nằm ở cùng một tầng. Sau đó dùng ý tưởng của @exr:pcar-closed-antichain.)
:::

::: exercise exr:pcar-sigma-stationary {level=2}
Cho $\mathbb{P}$ là $\sigma$-đóng trong $M$, và cho $S \in M$ là một tập con dừng của $\omega_1$ trong $M$. Không dùng các mô hình con sơ cấp, chỉ ra rằng $S$ là dừng trong $M[G]$. Để làm việc này, cho $p$ cưỡng bức rằng $\dot{C}$ là một tập club trong $\check{\omega}_1$. Xây dựng một dãy giảm $(p_\alpha)_{\alpha < \omega_1}$ dưới $p$ và một dãy tăng liên tục $(\gamma_\alpha)_{\alpha < \omega_1}$ các số thứ tự, sao cho $p_\alpha \Vdash \check{\gamma}_\alpha \in \dot{C}$ với mỗi số thứ tự giới hạn $\alpha > 0$.
:::

::: exercise exr:pcar-chain-union {level=2}
Tập các số thứ tự của $M$ là một số thứ tự giới hạn đếm được. Chọn các bản số $\delta_0 < \delta_1 < \dots$ của $M$ đồng cuối trong số thứ tự này. Đặt $M_0 = M$, và đặt $M_{n + 1} = M_n[G_n]$, trong đó $G_n$ là một bộ lọc generic trên $\operatorname{Fn}(\omega, \delta_n)$ đối với $M_n$. Chỉ ra rằng không có mở rộng generic $M[H]$ nào của $M$ nhận hợp của mọi $M_n$ làm tập con.
:::

::: exercise exr:pcar-no-amalgam {level=2}
Xây dựng các số thực Cohen $c$ và $d$ trên $M$ sao cho không có mô hình bắc cầu $N$ nào của ZFC có cùng các số thứ tự như $M$ chứa cả hai. (Cho $z \subseteq \omega$ mã hóa một thứ tự tốt của $\omega$ có kiểu là số thứ tự nhỏ nhất không thuộc $M$. Cho $c$ gặp một tập trù mật trong một khối các vị trí, trong khi $d$ bằng không tại đó, rồi đổi vai trò cho nhau. Đánh dấu chỗ kết thúc của mỗi khối, và viết chữ số tiếp theo của $z$ vào đó.)
:::

::: exercise exr:pcar-cohen-knaster {level=2}
1. Một tập $C$ các điều kiện là *có tâm* nếu mỗi tập con hữu hạn của $C$ có một mở rộng chung. Chỉ ra rằng nếu một poset là hợp của đếm được tập có tâm, thì nó có tính chất Knaster.
2. Bằng cách này, chỉ ra rằng $\operatorname{Fn}(\omega, 2)$ có tính chất Knaster.
3. Cũng bằng cách này, và không dùng bổ đề hệ Δ, chỉ ra rằng $\operatorname{Fn}(2^\omega, 2)$ có tính chất Knaster. (Hữu hạn điểm khác nhau của $2^\omega$ có các lân cận đôi một rời nhau $N_s$, trong đó $N_s$ là tập các $x$ bắt đầu bằng $s$.)
:::

::: exercise exr:pcar-collapse-cohen {level=2}
Cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\omega, \omega_1)^M$ đối với $M$, và đặt $g = \bigcup G$. Mỗi số thứ tự $\alpha < \omega_1^M$ bằng $\omega \cdot \xi + k$ với $k < \omega$. Đặt $c(n) = 0$ nếu số $k$ này là chẵn với $\alpha = g(n)$, và $c(n) = 1$ nếu nó là lẻ. Chỉ ra rằng $c$ là một số thực Cohen trên $M$. Đẳng thức $M[c] = M[G]$ có đúng không?
:::

::: exercise exr:pcar-levy-homogeneous {level=2}
Cho $\kappa$ là một bản số chính quy vô hạn và $\theta > \kappa$. Chỉ ra rằng $\operatorname{Col}(\kappa, {<}\theta)$ thuần nhất yếu (@def:fpos-homogeneous). (Dịch chuyển các cột.)
:::

::: exercise exr:pcar-least-theta {level=3 source=erdostarski1943}
Cho $\mathbb{P}$ là một poset, và cho $s(\mathbb{P})$ là bản số $\theta$ nhỏ nhất sao cho không có phản xích nào có lực lượng $\theta$. Giả sử $s(\mathbb{P})$ vô hạn. Ta chỉ ra rằng nó chính quy và không đếm được. Với $p \in \mathbb{P}$, cho $s(p)$ là cùng bản số đó ứng với poset gồm mọi $q \le p$. Ta gọi $p$ là *ổn định* nếu $s(q) = s(p)$ với mọi $q \le p$.

1. Chỉ ra rằng các điều kiện ổn định là trù mật. Cho $W$ là một phản xích tối đại gồm các điều kiện ổn định.
2. Cho $s = s(\mathbb{P})$ là kỳ dị hoặc là $\omega$. Giả sử $s(p) = s$ với một $p \in W$ nào đó. Xây dựng một phản xích có lực lượng $s$ dưới $p$.
3. Giả sử $s(p) < s$ với mọi $p \in W$. Nếu $s = \omega$, hãy tìm một mâu thuẫn. Nếu $s$ kỳ dị, chỉ ra rằng cận trên nhỏ nhất của các bản số này là $s$, và lại xây dựng một phản xích có lực lượng $s$.
:::

::: exercise exr:pcar-shooting-complement {level=3}
Cho $S \in M$ sao cho $S$ và $\omega_1 \setminus S$ là dừng trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{C}_S^M$ đối với $M$.

1. Cho $X$ như trong @def:pcar-proper với $\mathbb{P} = \mathbb{C}_S$, và với $\delta_X \notin S$. Chỉ ra trực tiếp rằng $X$ không có điều kiện chủ nào.
2. Chỉ ra rằng mỗi tập dừng $S' \subseteq S$ của $M$ là dừng trong $M[G]$.
3. Từ đó suy ra rằng một tập $S' \in M$ với $S' \subseteq \omega_1$ là dừng trong $M[G]$ khi và chỉ khi $S' \cap S$ là dừng trong $M$.
:::

::: exercise exr:pcar-sigma-size {level=3}
Giả sử CH đúng. Cho $\mathbb{P}$ là một poset $\sigma$-đóng không có nguyên tử có lực lượng $\aleph_1$. Chỉ ra rằng $\operatorname{RO}(\mathbb{P})$ đẳng cấu với $\operatorname{RO}(\operatorname{Fn}(\omega_1, 2, \omega_1))$. (Cho $\mathbb{T}$ là tập mọi hàm từ $\beta$ vào $\omega_1$, trong đó $\beta < \omega_1$ là $0$ hoặc là một số thứ tự kế tiếp, và các hàm dài hơn là mạnh hơn. Xây dựng một phép nhúng trù mật $i: \mathbb{T} \to \mathbb{P}$. Viết $\mathbb{P} = \{p_\alpha : \alpha < \omega_1\}$, và làm sao để mỗi $i(s)$ với $\operatorname{dom}(s) = \alpha + 1$ nằm dưới $p_\alpha$ hoặc không tương thích với nó.) Ta cần CH ở đâu?
:::

::: exercise exr:pcar-not-proper {level=4 source=fengjech1998}
Bài tập này đưa ra một poset không phá hủy tập con dừng nào của $\omega_1$ và không thích đáng. Cho $T$ và $T'$ là các tập con dừng rời nhau của $\{\delta < \omega_2 : \operatorname{cf} \delta = \omega\}$; các tập như vậy tồn tại theo [@jech2003, Chapter 8]. Cho $\mathbb{P}$ là tập mọi tập đóng đếm được $c \subseteq T$ có phần tử lớn nhất, cùng với $\emptyset$, được sắp thứ tự theo mở rộng cuối.

1. Chỉ ra rằng $\{c : \max c > \beta\}$ trù mật với mỗi $\beta < \omega_2$.
2. Cho $\theta$ lớn. Chỉ ra rằng có một $N \preccurlyeq H(\theta)$ có lực lượng $\aleph_1$ với $T, \mathbb{P} \in N$, $\omega_1 \subseteq N$ và $\delta = N \cap \omega_2 \in T'$. Lấy một $X \preccurlyeq N$ đếm được với $T, \mathbb{P} \in X$ và $\sup(X \cap \omega_2) = \delta$. Chỉ ra rằng $X$ không có điều kiện chủ nào.
3. Cho $S \subseteq \omega_1$ là một tập dừng, và cho $p$ cưỡng bức rằng $\dot{C}$ là một tập club trong $\check{\omega}_1$. Lấy $N$ như trong phần 2, nhưng với $\delta \in T$ và với $p$ và đủ thông tin về $\dot{C}$ thuộc $N$. Viết $N$ thành hợp của một xích tăng liên tục các tập đếm được $X_\xi \preccurlyeq N$ với $\xi < \omega_1$ và $\sup(X_0 \cap \omega_2) = \delta$. Tìm một $\xi \in S$ với $X_\xi \cap \omega_1 = \xi$, và xây dựng một điều kiện chủ của $X_\xi$ này.
4. Từ đó suy ra rằng $\mathbb{P}$ bảo toàn $\omega_1$ và mọi tập con dừng của $\omega_1$, và rằng nó không thích đáng.
:::

::: exercise exr:pcar-seven {level=2 compute=true}
Cho $\mathcal{F}$ là họ gồm cả 35 tập con có ba phần tử của $\{0, \dots, 6\}$. Với mỗi lực lượng có thể có của lõi, tìm hệ Δ lớn nhất trong $\mathcal{F}$, trước hết bằng tay rồi bằng một chương trình. @alg:pcar-delta có tìm được hệ lớn nhất không?
:::

::: exercise exr:pcar-lean {level=2 lean=true}
Với $\theta = \omega_1$ và một số thứ tự đếm được $\alpha$, tập $U$ trong chứng minh của @thm:pcar-cc là hợp của đếm được tập đếm được. Chứng minh trong Lean với Mathlib rằng một tập $U \subseteq \omega_1$ như vậy có một chặn trên trong $\omega_1$. Mathlib viết `Ordinal.omega 1` cho số thứ tự $\omega_1$.
:::

## Cùng trao đổi

- Hai người bạn không đồng ý với nhau. Một người nói: “Sau phép sụp, $\omega_2^M$ là $\omega_1$ thật.” Người kia nói rằng $\omega_1^M$ chưa bao giờ là một số thứ tự không đếm được, vì $M$ đếm được. Bạn sẽ nói gì với họ?
- *Dạy lại.* Dùng hai hàng của @fig:pcar-spectrum để giải thích vì sao các điều kiện xích bảo vệ các bản số lớn, còn tính đóng bảo vệ các bản số nhỏ.
- Vì sao một điều kiện xích là một phát biểu về cặp gồm một mô hình và một poset, chứ không chỉ về poset?
- Dự án: chọn ba poset gồm các hàm bộ phận, và với mỗi poset, vẽ hàng các bản số của $M$, khoảng trống, và các tên trong $M[G]$, trước hết khi có GCH và sau đó với $2^{\aleph_0} = \aleph_5$.
