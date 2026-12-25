---
title: "Một tập có độ đo dương"
source: content/N11-elliptic-equations/10-krylov-safonov/04-eks-measure.md
source_hash: "c86ae499"
translator: agent
reviewed_by: ""
---

Từ đây trở đi $b = 0$ và $c = 0$. Một hằng số được gọi là *phổ dụng* nếu nó chỉ phụ thuộc vào $n$, $a_0$ và $a_1$. Ma trận $A$ đo được với các cận này, và ta không biết gì thêm về nó. Ta viết $Q_l(x_0)$ cho hình lập phương đóng có tâm $x_0$ và cạnh $l$, với các cạnh song song với các trục, và $Q_l = Q_l(0)$.

## Kế hoạch của ba mục tiếp theo

Giả sử $u \ge 0$ là một nghiệm, và $u \le 1$ tại một điểm. Bất đẳng thức Harnack nói rằng $u$ không lớn tại bất kỳ điểm nào ở gần đó. Ta đi tới bất đẳng thức này qua ba bước.

1. Trong một hình lập phương, $u$ không vượt quá $M$ trên một tập có độ đo dương (mục này).
2. Phần của hình lập phương mà trên đó $u$ lớn hơn $M^k$ giảm như một lũy thừa (@sec:eks-covering).
3. Nếu $u$ lớn tại một điểm, thì nó còn lớn hơn tại một điểm ở gần đó, rồi lại lớn hơn nữa, và nó sẽ không bị chặn (@sec:eks-harnack).

Bước thứ nhất là bước duy nhất dùng trực tiếp phương trình. Nó dùng phương trình qua @thm:eks-abp. Hai bước sau chỉ di chuyển các hình lập phương.

## Một hàm chắn

Để áp dụng nguyên lý cực đại cho $u$, ta cần một hàm để so sánh với $u$.

::: lemma lem:eks-barrier (Hàm chắn)
Có một hàm $\varphi \in C^2(\mathbb{R}^n)$ và các hằng số phổ dụng $M \ge 2$ và $C_\varphi$ sao cho

1. $\varphi \ge 2$ trên $Q_3$, và $\varphi \le M$ trên $\mathbb{R}^n$;
2. $\varphi \le 0$ bên ngoài hình cầu $B_{2 \sqrt n}$;
3. $-A : D^2 \varphi \le C_\varphi \, \mathbf{1}_{Q_1}$ với mỗi ma trận đối xứng $A$ có các giá trị riêng nằm giữa $a_0$ và $a_1$.
:::

::: proof
*Một lũy thừa của $|x|$.* Đặt $\alpha = n \, \frac{a_1}{a_0}$. Với $x \ne 0$, ma trận Hesse của $|x|^{-\alpha}$ là $\alpha |x|^{-\alpha - 2} \big( (\alpha + 2) \frac{x \otimes x}{|x|^2} - I \big)$. Vậy
$$ A : D^2 |x|^{-\alpha} = \alpha \, |x|^{-\alpha - 2} \Big( (\alpha + 2) \frac{Ax \cdot x}{|x|^2} - \operatorname{tr} A \Big) \ge \alpha \, |x|^{-\alpha - 2} \big( (\alpha + 2) a_0 - n a_1 \big) > 0 . $$ {#eq:eks-power}
Khi số mũ lớn, số hạng thứ nhất thắng vết, vì đạo hàm cấp hai dương duy nhất lấn át $n - 1$ đạo hàm cấp hai âm.

*Sửa tại $0$.* Đặt $g(s) = s^{-\alpha/2}$ với $s \ge \frac1{16}$, và với $0 \le s < \frac1{16}$, gọi $g$ là đa thức Taylor bậc $2$ của hàm này tại $\frac1{16}$. Khi đó $g$ thuộc lớp $C^2$. Hàm $g$ giảm, vì trên $[0, \frac1{16}]$ đạo hàm $g'(s) = g'(\frac1{16}) + g''(\frac1{16}) (s - \frac1{16})$ âm. Đặt
$$ \varphi(x) = K \big( g(|x|^2) - (4n)^{-\alpha/2} \big) , \qquad K = \frac{2}{(9n/4)^{-\alpha/2} - (4n)^{-\alpha/2}} . $$ {#eq:eks-barrier}

*Ba khẳng định (@fig:eks-barrier).* Với $x \in Q_3$ ta có $|x|^2 \le \frac{9n}{4}$, nên $\varphi(x) \ge 2$. Với $|x|^2 \ge 4n$ ta có $\varphi(x) \le 0$. Đặt $M = \varphi(0)$, đó là giá trị lớn nhất. Với $|x| \ge \frac14$, khẳng định 3 suy ra từ @eq:eks-power. Hình cầu $B_{1/4}$ nằm trong $Q_1$, và ở đó $-A : D^2 \varphi \le \sqrt n \, a_1 \sup_{B_{1/4}} |D^2 \varphi| = C_\varphi$.
:::

::: figure fig:eks-barrier {fig=n11-eks-barrier width=0.85}
Hàm chắn @eq:eks-barrier trong mặt phẳng, vẽ như hàm của $|x|$ theo thang lôgarit, với $\frac{a_1}{a_0} = 1$ (đường thấp hơn tại $0$) và $\frac{a_1}{a_0} = 2$ (đường cao hơn). Với $|x| \ge \frac14$ nó là một lũy thừa trừ đi một hằng số. Nó bằng $2$ tại các đỉnh của $Q_3$, nơi $|x| = \frac{3}{\sqrt2}$, và bằng $0$ khi $|x| = 2 \sqrt2$. Các độ cao tại $0$ là $985$ và khoảng $91000$.
:::

## Ước lượng độ đo

::: lemma lem:eks-measure (Ước lượng độ đo)
Có các hằng số phổ dụng $\varepsilon_0 > 0$ và $\mu \in (0, \frac12]$ sao cho điều sau đây đúng, với $M$ lấy từ @lem:eks-barrier. Giả sử $Q_{4 \sqrt n} \subset U$, và $u \in W^{2,n}_{\mathrm{loc}}(U)$ với $u \ge 0$ trong $Q_{4 \sqrt n}$. Giả sử $-A : D^2 u \ge f$ hầu khắp nơi trong $Q_{4 \sqrt n}$ với $\lVert f_- \rVert_{L^n(Q_{4 \sqrt n})} \le \varepsilon_0$, và $\min_{Q_3} u \le 1$. Khi đó
$$ |\{ x \in Q_1 : u(x) < M \}| \ge \mu . $$ {#eq:eks-measure}
:::

Phát biểu này là **ước lượng độ đo**. Các hàm trong $W^{2,n}_{\mathrm{loc}}(U)$ liên tục theo @thm:esm-embedding, nên giá trị nhỏ nhất trên $Q_3$ được đạt tới.

::: proof
Đặt $B = B_{2 \sqrt n}$ và $w = \varphi - u$. Bao đóng của $B$ nằm trong $Q_{4 \sqrt n}$, và $w \le 0$ trên $\partial B$, vì ở đó $\varphi \le 0 \le u$. Tại một điểm của $Q_3$ mà $u \le 1$, ta có $w \ge 2 - 1 = 1$, và $Q_3 \subset B$. Hầu khắp nơi trong $B$
$$ -A : D^2 w \le C_\varphi \, \mathbf{1}_{Q_1} + f_- . $$
Ta áp dụng @thm:eks-abp cho $w$ trong $B$ với $m = 0$. Đường kính của $B$ là $4 \sqrt n$. Với $C_* = \frac{4 \sqrt n}{a_0} C_n$ và bất đẳng thức Minkowski, ta được
$$ 1 \le \max_{\bar B} w \le C_* \Big( C_\varphi \, |\{ w > 0 \} \cap Q_1|^{1/n} + \lVert f_- \rVert_{L^n(B)} \Big) . $$
Đặt $\varepsilon_0 = \frac{1}{2 C_*}$. Khi đó số hạng cuối đóng góp không quá $\frac12$. Tại những điểm mà $w > 0$, ta có $u < \varphi \le M$. Vậy $\frac12 \le C_* C_\varphi \, |\{ u < M \} \cap Q_1|^{1/n}$, và @eq:eks-measure đúng với $\mu$ là số nhỏ hơn trong hai số $\frac12$ và $(2 C_* C_\varphi)^{-n}$.
:::

Tích phân trong @eq:eks-abp chỉ lấy trên tập mà hàm dương. Chính nhờ vậy mà độ đo xuất hiện trong kết luận. Một cận với chuẩn trên toàn bộ $B$ sẽ không cho biết gì.

Vì sao ước lượng này đúng? Nếu $u$ lớn hơn $M$ hầu khắp nơi trong $Q_1$, thì hàm chắn nằm dưới $u$ ở đó, và bên ngoài $Q_1$ hàm chắn là một nghiệm dưới. Vậy $u$ sẽ nằm trên hàm chắn cho tới $Q_3$, và ở đó không thể có $u \le 1$. Nói theo ngôn ngữ xác suất: một bước ngẫu nhiên xuất phát trong $Q_3$ đi vào $Q_1$ với xác suất dương, và nó thậm chí chạm vào mỗi tập có độ đo gần như đầy đủ trong $Q_1$ với xác suất dương. Phần cuối của @sec:eks-computing nói thêm về bước ngẫu nhiên này.

::: check chk:eks-measure
1. Lấy $n = 1$. Một hàm lõm $u \ge 0$ trên $[-2, 2]$ có $u(x_0) \le 1$ tại một điểm $x_0 \in [-\frac32, \frac32]$. Chứng tỏ rằng $u \le 7$ trên $[-\frac32, \frac32]$.
2. Tính chất nào của $\varphi$ không còn đúng nếu ta lấy $\varphi = K(|x|^{-\alpha} - (4n)^{-\alpha/2})$ mà không sửa tại $0$?
3. Giả sử @eq:eks-abp chỉ đúng với chuẩn của $L^p$ với một $p > n$, và với một hằng số khác. Bổ đề có còn suy ra được không? Những con số nào thay đổi?
:::
