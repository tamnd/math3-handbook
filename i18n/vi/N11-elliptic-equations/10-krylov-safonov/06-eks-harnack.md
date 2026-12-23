---
title: "Định lý Krylov và Safonov"
source: content/N11-elliptic-equations/10-krylov-safonov/06-eks-harnack.md
source_hash: "ef2beb56"
translator: agent
reviewed_by: ""
---

## Bất đẳng thức Harnack

Cho tới nay $u$ là một nghiệm trên. Nếu $u$ là một nghiệm, thì ước lượng về sự giảm đúng với $u$ và cũng đúng với mỗi hàm $K - u$ không âm. Hai ước lượng này cùng nhau cho một cận tại mọi điểm.

::: theorem thm:eks-harnack (Bất đẳng thức Harnack của Krylov và Safonov)
Có một hằng số phổ dụng $C$ với tính chất sau. Giả sử $B_{2R}(x_0) \subset U$, và $u \in W^{2,n}_{\mathrm{loc}}(U)$ với $u \ge 0$ trong $B_{2R}(x_0)$ và $-A : D^2 u = f$ hầu khắp nơi trong $B_{2R}(x_0)$, trong đó $f \in L^n(B_{2R}(x_0))$. Khi đó
$$ \sup_{B_R(x_0)} u \le C \Big( \inf_{B_R(x_0)} u + R \, \lVert f \rVert_{L^n(B_{2R}(x_0))} \Big) . $$ {#eq:eks-harnack}
:::

Định lý này và @thm:eks-holder hợp thành **định lý Krylov-Safonov**. Với các hàm điều hòa, một bất đẳng thức như vậy suy ra từ công thức giá trị trung bình, và với các hệ số trơn thì nó suy ra từ các ước lượng của Chương 6. Điều mới là $C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$.

::: proof
*Một hình lập phương chuẩn hóa.* Ta khẳng định: có một hằng số phổ dụng $M_0$ sao cho $\max_{Q_{1/2}} u \le M_0$ nếu $Q_{4 \sqrt n} \subset U$, $u \ge 0$ và $-A : D^2 u = f$ trong $Q_{4 \sqrt n}$, $\min_{Q_3} u \le 1$ và $\lVert f \rVert_{L^n(Q_{4 \sqrt n})} \le \varepsilon_0$. Với các điều kiện này, @eq:eks-decay-one nói rằng $|\{ u > s \} \cap Q_1| \le 2 s^{-\varepsilon}$ với mọi $s > 0$.

*Một giá trị lớn sinh ra một giá trị lớn hơn.* Lấy $\nu > 1$ đủ gần $1$ để $(2(\nu - 1))^\varepsilon \le \frac16$. Giả sử $u(z) = h$ với một $z \in Q_{3/4}$ và một số $h$ lớn. Gọi $r$ là số thỏa mãn
$$ r^n = 6 \, \Big( \frac h2 \Big)^{-\varepsilon} . $$ {#eq:eks-radius}
Nếu $h \ge M_0$ và $M_0$ đủ lớn, thì $r \le \frac14$ và $(\nu - 1) h \ge 1$. Ta chứng tỏ rằng
$$ \max_{Q_{4 \sqrt n \, r}(z)} u > \nu h . $$ {#eq:eks-growth}
Tạm giả sử điều này sai. Ta có $Q_r(z) \subset Q_1$ và $Q_{4 \sqrt n \, r}(z) \subset Q_{4 \sqrt n}$, vì $\frac38 + \frac{\sqrt n}{2} \le 2 \sqrt n$. Theo @eq:eks-decay-one
$$ \big| \{ u > \tfrac h2 \} \cap Q_r(z) \big| \le 2 \, \Big( \frac h2 \Big)^{-\varepsilon} = \frac{r^n}{3} . $$ {#eq:eks-large-part}
Bây giờ ta nhìn $u$ từ phía trên. Hàm
$$ v(y) = \frac{\nu h - u(z + ry)}{(\nu - 1) h} $$
không âm trên $Q_{4 \sqrt n}$, và $v(0) = 1$. Vế phải của $v$ có chuẩn $\frac{r}{(\nu - 1) h} \lVert f \rVert_{L^n(Q_{4 \sqrt n \, r}(z))} \le \varepsilon_0$, như trong @eq:eks-rescaled-norm. Vậy @eq:eks-decay-one đúng với $v$. Nếu $u(z + ry) \le \frac h2$, thì $v(y) \ge \frac{\nu - 1/2}{\nu - 1} > \frac{1}{2(\nu - 1)}$. Vậy
$$ \big| \{ u \le \tfrac h2 \} \cap Q_r(z) \big| \le r^n \cdot 2 \, \big( 2 (\nu - 1) \big)^\varepsilon \le \frac{r^n}{3} . $$ {#eq:eks-small-part}
Hai tập này phủ $Q_r(z)$, hình lập phương có độ đo $r^n$. Điều này vô lý, và @eq:eks-growth đúng.

*Lặp lại.* Tạm giả sử $u(z_0) = h_0 > M_0$ với một $z_0 \in Q_{1/2}$. Chừng nào $z_j \in Q_{3/4}$, @eq:eks-growth cho một điểm $z_{j+1}$ với
$$ h_{j+1} = u(z_{j+1}) > \nu h_j , \qquad |z_{j+1} - z_j|_\infty \le 2 \sqrt n \, r_j , \qquad r_j^n \le 6 \, \Big( \frac{\nu^j M_0}{2} \Big)^{-\varepsilon} . $$
Các số $r_j$ không vượt quá các số hạng của một cấp số nhân có công bội $\nu^{-\varepsilon/n}$ phổ dụng. Vậy nếu $M_0$ đủ lớn, thì $2 \sqrt n \sum_j r_j \le \frac18$. Khi đó mọi $z_j$ đều thuộc $Q_{3/4}$, và $u(z_j) \to \infty$. Nhưng $u$ liên tục trên tập compact $Q_{3/4}$. Vậy không có $z_0$ như thế, và khẳng định được chứng minh.

*Một hình lập phương có kích thước bất kỳ.* Giả sử $Q_{4 \sqrt n \, r}(x) \subset U$ và $u \ge 0$ ở đó. Đặt $N = \min_{Q_{3r}(x)} u + r \lVert f \rVert_{L^n(Q_{4 \sqrt n \, r}(x))}$. Nếu $N > 0$, áp dụng khẳng định cho $\frac{1}{N'} u(x + ry)$ với $N' = (1 + \frac{1}{\varepsilon_0}) N$, ta được
$$ \max_{Q_{r/2}(x)} u \le C_H \, \Big( \min_{Q_{3r}(x)} u + r \, \lVert f \rVert_{L^n(Q_{4 \sqrt n \, r}(x))} \Big) . $$ {#eq:eks-harnack-cube}
Với $N = 0$, dùng các số $N > 0$ nhỏ, như trong chứng minh trước.

*Từ hình lập phương đến hình cầu.* Đặt $r = \frac{R}{4n}$ và lấy $x \in B_R(x_0)$. Các điểm của $Q_{4 \sqrt n \, r}(x)$ có khoảng cách đến $x$ không vượt quá $2 \sqrt n \, r \cdot \sqrt n = \frac R2$, nên hình lập phương này nằm trong $B_{2R}(x_0)$. Với $y \in B_R(x_0)$, chia đoạn thẳng từ $x$ đến $y$ thành $8n$ phần bằng nhau bởi các điểm $x = z_0, z_1, \dots, z_{8n} = y$. Mỗi phần có độ dài không vượt quá $\frac{2R}{8n} = r$, nên $z_{i+1} \in Q_{3r}(z_i)$, và theo @eq:eks-harnack-cube ta có $u(z_i) \le C_H (u(z_{i+1}) + r F)$ với $F = \lVert f \rVert_{L^n(B_{2R}(x_0))}$. Sau $8n$ bước
$$ u(x) \le C_H^{8n} \, u(y) + 8n \, C_H^{8n} \, r F , $$
trong đó ta đã lấy $C_H \ge 1$. Đó là @eq:eks-harnack.
:::

Bước đi từ $h$ đến $\nu h$ là một cuộc đấu giữa hai ước lượng. Tập mà trên đó $u$ lớn có độ đo nhỏ, vì $u$ không vượt quá $1$ tại một điểm nào đó. Tập mà trên đó $u$ không lớn cũng có độ đo nhỏ, vì $u$ bằng $h$ tại $z$ và không vượt quá $\nu h$ ở xung quanh. Một hình lập phương không thể là hợp của hai tập mà mỗi tập chỉ chiếm không quá một phần ba của nó.

## Tính liên tục Hölder

::: theorem thm:eks-holder (Ước lượng Hölder của Krylov và Safonov)
Có các hằng số phổ dụng $\gamma \in (0, 1)$ và $C$ với tính chất sau. Giả sử $B_{2R}(x_0) \subset U$, và $u \in W^{2,n}_{\mathrm{loc}}(U)$ với $-A : D^2 u = f$ hầu khắp nơi trong $B_{2R}(x_0)$ và $f \in L^n(B_{2R}(x_0))$. Khi đó với mọi $x, y \in B_R(x_0)$
$$ |u(x) - u(y)| \le C \, \Big( \frac{|x - y|}{R} \Big)^\gamma \Big( \sup_{B_{2R}(x_0)} |u| + R \, \lVert f \rVert_{L^n(B_{2R}(x_0))} \Big) . $$ {#eq:eks-holder}
:::

::: proof
Giả sử $\sup_{B_{2R}(x_0)} |u| < \infty$, và đặt $F = \lVert f \rVert_{L^n(B_{2R}(x_0))}$. Với $x \in B_R(x_0)$ và $0 < s \le R$, gọi $\omega(s)$ là [[oscillation|dao độ]] $\sup u - \inf u$ của $u$ trên $B_s(x)$, một tập con của $B_{2R}(x_0)$.

*Hai tỉ lệ.* Lấy $0 < s \le \frac R2$, và gọi $m$ và $M$ là cận dưới đúng và cận trên đúng của $u$ trên $B_{2s}(x)$. Các hàm $u - m$ và $M - u$ không âm ở đó, và chúng là nghiệm của phương trình với vế phải $f$ và $-f$. Với $C$ lấy từ @thm:eks-harnack
$$ \sup_{B_s(x)} u - m \le C \big( \inf_{B_s(x)} u - m + sF \big) , \qquad M - \inf_{B_s(x)} u \le C \big( M - \sup_{B_s(x)} u + sF \big) . $$
Tổng của hai bất đẳng thức này là $\omega(s) + \omega(2s) \le C (\omega(2s) - \omega(s)) + 2CsF$. Vậy
$$ \omega(s) \le \theta \, \omega(2s) + 2sF , \qquad \theta = \max \Big( \frac{C-1}{C+1} , \frac34 \Big) < 1 . $$ {#eq:eks-osc}

*Mọi tỉ lệ.* Đi từ $s = 2^{-1} R$ xuống tới $s = 2^{-k} R$, ta được
$$ \omega(2^{-k} R) \le \theta^k \, \omega(R) + 2RF \sum_{j=1}^k \theta^{k-j} 2^{-j} \le \theta^k \big( \omega(R) + 4RF \big) , $$ {#eq:eks-osc-all}
vì $\frac{1}{2 \theta} \le \frac23$ và các lũy thừa của $\frac23$ có tổng bằng $2$.

*Hai điểm.* Đặt $\gamma = \log_2 \frac1\theta$, nên $0 < \gamma < 1$. Nếu $0 < |x - y| < R$, lấy $k \ge 0$ sao cho $2^{-k-1} R \le |x - y| < 2^{-k} R$. Khi đó
$$ |u(x) - u(y)| \le \omega(2^{-k} R) \le 2^{-k \gamma} \big( \omega(R) + 4RF \big) \le \Big( \frac{2 |x - y|}{R} \Big)^\gamma \big( 2 \sup_{B_{2R}(x_0)} |u| + 4RF \big) . $$
Nếu $|x - y| \ge R$, thì vế trái không vượt quá $2 \sup |u|$, và không có gì phải chứng minh.
:::

Ý tưởng là mỗi lần bán kính giảm một nửa thì một phần cố định của dao độ mất đi. Nếu $\frac{a_1}{a_0}$ lớn, thì $C$ lớn, $\theta$ gần $1$, và $\gamma$ nhỏ.

Chương 9 có hai phát biểu tương tự cho dạng divergence, @thm:edg-harnack và @thm:edg-holder. Các chứng minh có cùng cấu trúc ở phần cuối và không có gì chung ở phần đầu. Ở đó, năng lượng cho một bất đẳng thức về các tập mức $\{ u > k \}$ trong $L^2$. Ở đây, tập tiếp xúc cho một bất đẳng thức trong $L^n$. Không định lý nào suy ra từ định lý kia, vì nói chung một toán tử có hệ số đo được ở dạng này không viết được ở dạng kia.

::: example ex:eks-power-holder (Hàm trong phần mở đầu)
Lấy $A$ và $\gamma$ như trong @prop:eks-nonuniqueness. Hàm $|x|^\gamma$ không thuộc $W^{2,n}(B_1)$, nên @thm:eks-holder không áp dụng được cho nó. Nhưng nó là giới hạn của $u_\delta = (|x|^2 + \delta^2)^{\gamma/2}$, và các hàm này trơn. Công thức của @ex:eks-decay đúng với $-\gamma$, $1 + b$ và $1$ thay cho $q$, $a_0$ và $a_1$. Vì $(2 - \gamma)(1 + b) = n + b$, ta được
$$ A : D^2 u_\delta = \gamma \, (n + b) \, \delta^2 \, (|x|^2 + \delta^2)^{\frac\gamma2 - 2} . $$ {#eq:eks-power-delta}
Khi $\delta \to 0$, biểu thức này tiến tới $0$ tại mỗi $x \ne 0$. Chuẩn của nó trong $L^n(B_1)$ bằng $\delta^{\gamma - 1}$ nhân với một số có giới hạn dương, và chuẩn này tiến tới $\infty$. Vậy tính duy nhất của @cor:eks-uniqueness và ví dụ này không mâu thuẫn với nhau: nhìn theo chuẩn $L^n$, hàm $u_\delta$ còn xa mới là một nghiệm với vế phải $0$.
:::

Ước lượng này cũng có ích với các hệ số trơn. Nếu $A_k \to A$ hầu khắp nơi với các cận chung $a_0$ và $a_1$, thì các nghiệm $u_k$ có một môđun liên tục chung ở bên trong $U$. Vì thế một dãy con hội tụ đều trên các tập compact. Với một ma trận $A$ thô, ta có thể lấy một giới hạn như vậy làm nghiệm suy rộng. Giới hạn này có thể phụ thuộc vào dãy con: Nadirashvili tìm được một ma trận $A$ đo được và bị chặn với hai giới hạn khác nhau [@nadirashvili1997].

::: check chk:eks-harnack
1. Vì sao chứng minh của @eq:eks-growth cần $u$ là nghiệm, chứ không chỉ là nghiệm trên?
2. Giả sử @thm:eks-harnack đúng với $C = 9$ cho một lớp ma trận nào đó. Chứng minh của @thm:eks-holder cho số mũ $\gamma$ nào?
3. Giả sử $u \ge 0$ thỏa mãn $A : D^2 u = 0$ trong $\mathbb{R}^n$ và $u(0) = 0$. Chứng tỏ rằng $u = 0$.
:::
