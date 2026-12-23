---
title: "Các nhóm ma trận unita"
source: content/G17-geometric-group-theory/03-growth/07-grow-unitary.md
source_hash: "ef7df2cb"
translator: agent
reviewed_by: ""
---

Các hàm điều hòa cho một không gian hữu hạn chiều mà $G$ tác động lên. Trong mục tiếp theo, ta biến tác động này thành một tác động bằng các ma trận unita. Vậy ta hỏi những nhóm ma trận unita nào có tăng trưởng đa thức. Câu trả lời rất mạnh: chỉ có các nhóm abel ảo. Chẳng hạn, nhóm Heisenberg không đẳng cấu với một nhóm ma trận unita nào.

Trong mục này, $\|g\|$ là chuẩn toán tử của một ma trận phức có $n$ hàng, và $U(n)$ là nhóm các ma trận unita. Với $u \in U(n)$, ta có $\|ugv\| = \|g\|$ với mọi $g$ và mọi $v \in U(n)$. Lý do của câu trả lời là bất đẳng thức tiếp theo. Ở gần $1$, hoán tử gần $1$ hơn nhiều so với các nhân tử của nó.

::: lemma lem:grow-commutator (Các hoán tử gần 1)
Với $g, h \in U(n)$, ta có $\|[g, h] - 1\| \leq 2 \, \|g - 1\| \, \|h - 1\|$.
:::

::: proof
Ta có $[g, h] - 1 = (gh - hg) g^{-1}h^{-1}$ và $gh - hg = (g - 1)(h - 1) - (h - 1)(g - 1)$.
:::

::: example ex:grow-rotations (Hai phép quay)
Một phép quay $g$ của $\mathbb{R}^3$ với góc $\alpha \in [0, \pi]$ là một ma trận unita có các trị riêng $1, e^{\pm i\alpha}$. Vậy $\|g - 1\| = 2 \sin \frac{\alpha}{2}$. Cho $h$ là một phép quay góc $\beta$ quanh một trục vuông góc với trục của $g$. Khi đó $[g, h]$ là một phép quay với một góc $\gamma$ thỏa mãn
$$ \sin \frac{\gamma}{4} = \sin \frac{\alpha}{2} \, \sin \frac{\beta}{2} . $$ {#eq:grow-rotation-angle}
Điều này suy ra từ tích của các quaternion đơn vị, và chương trình của @fig:grow-commutator kiểm tra nó bằng các ma trận. Với $\alpha = \beta = 30°$, công thức cho $\gamma = 15.4°$, còn với $\alpha = \beta = 3°$ thì $\gamma = 0.157°$ (@fig:grow-commutator).
:::

::: figure fig:grow-commutator {fig=g17-grow-commutator width=1.0}
Hoán tử của hai phép quay với cùng một góc $\alpha$ quanh hai trục vuông góc. (a) Góc $\gamma$ của $[g, h]$ theo @eq:grow-rotation-angle. Đường nét đứt là $\gamma = \alpha$. Dưới $62.6°$, hoán tử gần $1$ hơn $g$ và $h$. (b) Một điểm trên mặt cầu di chuyển theo $h^{-1}$, $g^{-1}$, $h$ và $g$, mỗi lần quay $30°$ quanh một trục. Điểm cuối ở gần điểm đầu.
:::

::: theorem thm:grow-unitary (Các nhóm unita có tăng trưởng đa thức)
Cho $\Gamma$ là một nhóm con hữu hạn sinh của $U(n)$ có tăng trưởng đa thức. Khi đó $\Gamma$ là abel ảo.
:::

*Kế hoạch.* Các phần tử gần $1$ sinh ra một nhóm con chỉ số hữu hạn. Nếu nhóm con này có một phần tử trong tâm không phải là ma trận vô hướng, thì các không gian riêng của phần tử đó làm cho các ma trận nhỏ hơn. Nếu không, ta lấy hoán tử hết lần này đến lần khác. Điều này cho một dãy $h_1, h_2, \dots$ dần tới $1$ rất nhanh. Khi đó các tích của các phần tử của dãy là quá nhiều đối với tăng trưởng đa thức.

::: proof
Ta dùng quy nạp theo $n$. Nhóm $U(1)$ là abel. Cho $n \geq 2$, và giả sử định lý đúng với các ma trận nhỏ hơn. Giả sử hàm tăng trưởng của $\Gamma$ không quá $Ck^d$ với một số nguyên $d \geq 1$. Đặt
$$ q = 2^{d+1} - 1 , \qquad 0 < \epsilon \leq \frac{1}{16q} , \qquad \epsilon < 2 \sin \frac{\pi}{n} . $$

*Bước 1: các phần tử gần $1$.* Cho $\Gamma_\epsilon$ là nhóm con của $\Gamma$ sinh bởi mọi $g \in \Gamma$ với $\|g - 1\| \leq \epsilon$. Nhóm $U(n)$ là compact, nên nó là hợp của hữu hạn tập có đường kính không quá $\epsilon$. Nếu $g$ và $g'$ nằm trong cùng một tập, thì $\|g^{-1}g' - 1\| = \|g' - g\| \leq \epsilon$, nên $g' \in g\Gamma_\epsilon$. Do đó $\Gamma_\epsilon$ có chỉ số hữu hạn trong $\Gamma$. Vậy nó hữu hạn sinh. Mỗi phần tử của một tập phần tử sinh hữu hạn là một tích của hữu hạn phần tử của $\Gamma$ cách $1$ không quá $\epsilon$. Vậy $\Gamma_\epsilon$ có một tập phần tử sinh hữu hạn đối xứng $S'$ với $\|s - 1\| \leq \epsilon$ với mọi $s \in S'$. Theo @prop:grow-invariant, hàm tăng trưởng của $\Gamma_\epsilon$ đối với $S'$ không quá $C'k^d$ với một $C'$ nào đó. Ta chứng tỏ rằng $\Gamma_\epsilon$ là abel ảo.

*Bước 2: một phần tử trong tâm không phải là ma trận vô hướng.* Giả sử tâm của $\Gamma_\epsilon$ chứa một $z$ như vậy. Khi đó $\mathbb{C}^n$ là tổng trực giao của các không gian riêng $E_1, \dots, E_k$ của $z$ với $k \geq 2$. Mỗi phần tử của $\Gamma_\epsilon$ giao hoán với $z$, nên nó đưa mỗi $E_i$ vào chính nó. Ảnh của $\Gamma_\epsilon$ trong $U(E_i)$ là một nhóm thương của $\Gamma_\epsilon$, nên nó có tăng trưởng đa thức. Theo quy nạp, ảnh này có một nhóm con abel chỉ số hữu hạn. Giao của các nghịch ảnh của $k$ nhóm con này có chỉ số hữu hạn trong $\Gamma_\epsilon$. Một hoán tử của hai phần tử của giao đó là $1$ trên mỗi $E_i$, nên nó là $1$. Vậy giao đó là một nhóm con abel.

*Bước 3: một dãy hoán tử.* Bây giờ giả sử mỗi phần tử trong tâm của $\Gamma_\epsilon$ là một ma trận vô hướng. Nếu mọi $s \in S'$ là ma trận vô hướng, thì $\Gamma_\epsilon$ là abel. Ngược lại, cho $h_1 \in S'$ không phải là ma trận vô hướng. Nếu $h_k \in \Gamma_\epsilon$ không phải là ma trận vô hướng, thì nó không nằm trong tâm, nên có $s \in S'$ với $h_{k+1} = [s, h_k] \neq 1$. Theo @lem:grow-commutator, ta có
$$ 0 < \|h_{k+1} - 1\| \leq 2\epsilon \, \|h_k - 1\| . $$ {#eq:grow-shrinking}
Giả sử $h_{k+1}$ là một ma trận vô hướng $\zeta$. Nó là một hoán tử, nên định thức của nó là $\zeta^n = 1$. Vì $\zeta \neq 1$, ta được $\|h_{k+1} - 1\| = |\zeta - 1| \geq 2 \sin \frac{\pi}{n} > \epsilon$. Nhưng @eq:grow-shrinking nói rằng số này nhỏ hơn $\epsilon$. Vậy $h_{k+1}$ không phải là ma trận vô hướng, và dãy này kéo dài mãi. Các độ dài thỏa mãn $|h_1| = 1$ và $|h_{k+1}| \leq 2|h_k| + 2$, nên $|h_k| \leq 3 \cdot 2^{k-1}$.

*Bước 4: nhiều tích.* Cho $m \geq 1$. Ta khẳng định rằng $(q + 1)^m$ tích
$$ h_1^{i_1} h_2^{i_2} \cdots h_m^{i_m} , \qquad 0 \leq i_1, \dots, i_m \leq q , $$
là khác nhau. Giả sử hai trong số đó bằng nhau. Cho $j$ là chỉ số đầu tiên mà tại đó các số mũ khác nhau, và cho $e > 0$ là hiệu của các số mũ tại đó. Giản ước các nhân tử bằng nhau ở bên trái. Khi đó $h_j^e$ là một tích của các lũy thừa của $h_{j+1}, \dots, h_m$ và các nghịch đảo của chúng, với không quá $2q$ nhân tử $h_k^{\pm 1}$ cho mỗi $k > j$. Đặt $\delta = \|h_j - 1\| \leq \epsilon$. Với các ma trận unita, ta có $\|gh - 1\| \leq \|g - 1\| + \|h - 1\|$. Vậy theo @eq:grow-shrinking, ta có
$$ \|h_j^e - 1\| \leq 2q \sum_{k > j} \|h_k - 1\| \leq 2q \delta \cdot \frac{2\epsilon}{1 - 2\epsilon} \leq 2q\delta \cdot \frac{1}{8q} \cdot \frac87 = \frac27 \, \delta . $$
Mặt khác, $h_j^e - 1 = (h_j - 1) \big( e + \sum_{i=0}^{e-1} (h_j^i - 1) \big)$ và $\|h_j^i - 1\| \leq i\delta$. Vì $e \leq q$, điều này cho
$$ \|h_j^e - 1\| \geq e\delta - \delta \cdot \frac{e(e-1)}{2} \, \delta \geq e\delta \Big( 1 - \frac{q\epsilon}{2} \Big) \geq \frac{31}{32} \, \delta . $$
Vì $\delta > 0$, đây là một mâu thuẫn.

*Bước 5: đếm.* Mỗi tích đó có độ dài không quá $q \sum_{k=1}^{m} 3 \cdot 2^{k-1} \leq 3q \cdot 2^m$. Vậy ta có
$$ 2^{(d+1)m} = (q + 1)^m \leq C' (3q \cdot 2^m)^d , $$
và $2^m \leq C'(3q)^d$ với mọi $m$. Điều này sai với $m$ đủ lớn. Vậy trường hợp trong Bước 3 với một $h_1$ nào đó không thể xảy ra.
:::

Số $\epsilon$ phụ thuộc vào $n$ và $d$, nhưng không phụ thuộc vào $C$. Điều này quan trọng, vì $S'$ và $C'$ được chọn sau $\epsilon$.

::: check chk:grow-unitary
1. Tính góc $\gamma$ của @eq:grow-rotation-angle với $\alpha = \beta = 90°$ và với $\alpha = \beta = 180°$.
2. Các ma trận của $H(\mathbb{Z})$ không phải là unita. Vì sao không có nhóm con nào của bất kỳ $U(n)$ nào đẳng cấu với $H(\mathbb{Z})$?
3. Chứng minh chọn $q$ nào và những $\epsilon$ nào khi $n = 2$ và $d = 1$?
:::
