---
title: "Bất đẳng thức Caccioppoli"
source: content/N11-elliptic-equations/04-l2-regularity/03-edq-caccioppoli.md
source_hash: "a7b7ef44"
translator: agent
reviewed_by: ""
---

## Năng lượng bị chặn bởi độ lớn

Hàm $\frac1k \sin(k x_1)$ có độ lớn không vượt quá $\frac1k$, còn gradient của nó có độ lớn $1$. Nói chung, không cận nào của $u$ cho một cận của $\nabla u$. Với các nghiệm của một phương trình eliptic thì có một cận như vậy, nếu ta chấp nhận một hình cầu nhỏ hơn.

::: proposition prop:edq-caccioppoli (Bất đẳng thức Caccioppoli)
Cho $A$ thỏa mãn @eq:ewk-elliptic trên hình cầu $B_R = B_R(x_0)$, cho $f \in L^2(B_R)$, và cho $u \in H^1(B_R)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = f$ trong $B_R$. Khi đó với $0 < \rho < R$ và mỗi hằng số $m \in \mathbb{R}$
$$ \int_{B_\rho} |\nabla u|^2 \, dx \le \frac{C}{(R - \rho)^2} \int_{B_R} |u - m|^2 \, dx + (R - \rho)^2 \int_{B_R} f^2 \, dx , \qquad C = \frac{16 a_1^2 + 1}{a_0^2} . $$ {#eq:edq-caccioppoli}
Nếu $f = 0$, tích phân thứ nhất ở vế phải có thể chỉ lấy trên $B_R \setminus B_\rho$.
:::

::: proof
Cho $\zeta \in C_c^\infty(B_R)$ là một *hàm cắt*: $\zeta = 1$ trên $B_\rho$, $0 \le \zeta \le 1$, và $|\nabla \zeta| \le \frac{2}{R - \rho}$ (@fig:edq-cutoff). Đặt $w = u - m$ và lấy $v = \zeta^2 w \in H_0^1(B_R)$ làm hàm thử trong phương trình. Vì $\nabla v = \zeta^2 \nabla u + 2 \zeta w \nabla \zeta$,
$$ \int \zeta^2 A \nabla u \cdot \nabla u \, dx = -2 \int \zeta w \, A \nabla u \cdot \nabla \zeta \, dx + \int f \zeta^2 w \, dx . $$ {#eq:edq-tested}
Vế trái ít nhất là $a_0 \int \zeta^2 |\nabla u|^2 \, dx$. Trong số hạng thứ nhất ở vế phải ta dùng $2st \le \frac{a_0}{2} s^2 + \frac{2}{a_0} t^2$ với $s = \zeta |\nabla u|$ và $t = a_1 |w| \, |\nabla \zeta|$. Phần có $s^2$ chuyển sang vế trái. Nhân với $\frac{2}{a_0}$, ta được
$$ \int \zeta^2 |\nabla u|^2 \, dx \le \frac{4 a_1^2}{a_0^2} \int w^2 |\nabla \zeta|^2 \, dx + \frac{2}{a_0} \int |f| \, \zeta^2 |w| \, dx . $$
Gradient của $\zeta$ bằng $0$ ngoài $B_R \setminus B_\rho$, và $|\nabla \zeta|^2 \le \frac{4}{(R - \rho)^2}$. Với số hạng cuối, dùng $\frac{2}{a_0} |f| |w| \le (R - \rho)^2 f^2 + \frac{w^2}{a_0^2 (R - \rho)^2}$.
:::

Đây là **bất đẳng thức Caccioppoli**. Nó ngược với bất đẳng thức Poincaré: ở đó gradient chặn hàm, ở đây hàm chặn gradient. Nó không đòi hỏi $A$ có tính trơn nào, và Chương 9 dựa vào nó để xây dựng định lý De Giorgi.

::: figure fig:edq-cutoff {fig=n11-edq-cutoff width=0.95}
Hàm cắt giữa hai hình cầu. (a) $\zeta = 1$ trong $B_\rho$, $\zeta = 0$ ngoài $B_R$, và vành tô bóng là nơi duy nhất mà $\nabla \zeta \ne 0$. (b) Một mặt cắt qua tâm. Một hàm trơn giảm từ $1$ xuống $0$ trên bề rộng $R - \rho$, và độ dốc của nó không vượt quá $\frac{2}{R - \rho}$.
:::

::: example ex:edq-harmonic-waves (Sóng nhanh phải tăng)
Với $k > 0$, hàm $u = e^{k x_2} \sin(k x_1)$ điều hòa trong $\mathbb{R}^2$. Nó dao động nhanh tùy ý. Bất đẳng thức áp dụng cho $B_r$ và $B_{2r}$ cho ta
$$ \int_{B_r} |\nabla u|^2 \, dx \le \frac{17}{r^2} \int_{B_{2r}} u^2 \, dx , $$
và ở đây $|\nabla u|^2 = k^2 e^{2k x_2}$. Với $k$ lớn, vế trái chứa thừa số $k^2$ mà vế phải không có. Không có mâu thuẫn, vì $u$ tăng $e^{kr}$ lần giữa đỉnh của hình cầu nhỏ và đỉnh của hình cầu lớn. Một hàm điều hòa không thể vừa dao động nhanh vừa giữ nguyên độ lớn.
:::

::: example ex:edq-compactness (Giới hạn của các nghiệm)
Cho $u_j$ là các nghiệm yếu của $-\operatorname{div}(A \nabla u_j) = 0$ trong $U$ với $\lVert u_j \rVert \le 1$, và cho $\bar B_{2r} \subset U$. Theo @eq:edq-caccioppoli, các hàm $u_j$ bị chặn trong $H^1(B_r)$. Vậy theo @thm:esm-rellich-kondrachov và @thm:wtop-reflexive-ball, một dãy con hội tụ trong $L^2(B_r)$, và hội tụ yếu trong $H^1(B_r)$. Giới hạn lại là một nghiệm yếu trong $B_r$. Với các hàm điều hòa, đây là tính compact mà N9 thu được từ tính chất giá trị trung bình.
:::

::: pitfall pit:edq-same-ball (Cùng một hình cầu ở cả hai vế)
Thừa số $(R - \rho)^{-2}$ là cần thiết. Trên đĩa đơn vị, các hàm điều hòa $u_k = r^k \cos k\theta$ thỏa mãn $\int u_k^2 \, dx = \frac{\pi}{2k + 2}$ và $\int |\nabla u_k|^2 \, dx = \pi k$. Thương $2k(k + 1)$ không bị chặn. Ở gần biên, độ lớn của $u$ không kiểm soát năng lượng, trừ khi $u$ thỏa mãn một điều kiện biên.
:::

::: check chk:edq-caccioppoli
1. Vì sao $v = \zeta^2 (u - m)$ là một hàm thử được phép, và vì sao $v = u - m$ không được phép?
2. Hằng số $m$ nào làm cho vế phải của @eq:edq-caccioppoli nhỏ nhất?
3. Hãy kiểm tra tích phân của $|\nabla u_k|^2$ trong phần cảnh báo bằng tích phân từng phần.
:::
