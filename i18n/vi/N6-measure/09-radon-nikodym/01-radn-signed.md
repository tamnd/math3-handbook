---
title: Độ đo có dấu
source: content/N6-measure/09-radon-nikodym/01-radn-signed.md
source_hash: "fc504b39"
translator: agent
reviewed_by: ""
---

Cho $f(x) = \pi \cos \pi x + \frac12$ trên $X = [0, 3]$, như trong @fig:radn-opening, và đặt $\nu(A) = \int_A f \, dm$ với mỗi tập Borel $A \subseteq X$. Hàm $f$ liên tục nên khả tích, và $\nu([0, x]) = F(x) = \sin \pi x + \frac{x}{2}$. Có những giá trị dương và có những giá trị âm:
$$ \nu([0, 3]) = \tfrac32 , \qquad \nu([0, x_0]) = \sin \pi x_0 + \tfrac{x_0}{2} \approx 1.263 , \qquad \nu([x_0, 2 - x_0]) = 1 - x_0 - 2 \sin \pi x_0 \approx -1.525 , $$
trong đó $x_0 = \frac1\pi \arccos(-\frac{1}{2\pi}) \approx 0.551$ là không điểm đầu tiên của $f$. Nếu $A_1, A_2, \dots$ rời nhau và có hợp là $A$, thì $\sum_k \int |f| \mathbf{1}_{A_k} \, dm = \int_A |f| \, dm < \infty$, nên @cor:mct-series-signed cho $\nu(A) = \sum_k \nu(A_k)$. Vậy $\nu$ cộng tính đếm được như một độ đo, nhưng nó nhận cả hai dấu.

::: definition def:radn-signed (Độ đo có dấu)
Cho $(X, \mathcal{A})$ là một không gian đo được. Một **độ đo có dấu** trên $\mathcal{A}$ là một ánh xạ $\nu : \mathcal{A} \to \mathbb{R}$ với $\nu(\emptyset) = 0$ sao cho với mọi dãy các tập rời nhau $A_1, A_2, \dots \in \mathcal{A}$, chuỗi $\sum_k \nu(A_k)$ hội tụ và
$$ \nu\Big( \bigcup_{k=1}^{\infty} A_k \Big) = \sum_{k=1}^{\infty} \nu(A_k) . $$
:::

Trong chương này một độ đo có dấu chỉ nhận giá trị thực, nên nó hữu hạn. Một số sách cũng cho phép độ đo có dấu nhận một trong hai giá trị $+\infty$ và $-\infty$, nhưng không nhận cả hai. Các định lý của Hahn và Jordan vẫn đúng cho chúng, với vài thay đổi nhỏ trong chứng minh [@folland1999, Section 3.1]. Một hợp không phụ thuộc vào thứ tự của các tập, nên chuỗi ở trên hội tụ theo mọi thứ tự. Theo định lý Riemann về sắp xếp lại, khi đó nó hội tụ tuyệt đối.

::: example ex:radn-signed-kinds (Hai loại độ đo có dấu)
1. Nếu $\mu_1$ và $\mu_2$ là các độ đo hữu hạn trên $\mathcal{A}$, thì $\nu = \mu_1 - \mu_2$ là một độ đo có dấu. Chẳng hạn $\delta_0 - \delta_1$ trên $\mathcal{B}(\mathbb{R})$ gán $+1$ cho các tập chứa $0$ nhưng không chứa $1$.
2. Nếu $\mu$ là một độ đo và $f$ khả tích đối với $\mu$, thì $\nu(A) = \int_A f \, d\mu$ là một độ đo có dấu, theo lập luận ở trên. Ta viết $\nu = f \cdot \mu$, như với một mật độ $f \ge 0$ trong @prop:mct-density-measure.
:::

Hai loại này là một. @thm:radn-jordan viết mọi độ đo có dấu thành hiệu của hai độ đo hữu hạn. Nó cũng cho $\nu = (\mathbf{1}_P - \mathbf{1}_N) \cdot |\nu|$ với một phân tích Hahn $(P, N)$, nên $\nu$ có một mật độ đối với $|\nu|$. Với $\mu$ σ-hữu hạn, @thm:radn-radon-nikodym chỉ ra rằng $\nu = f \cdot \mu$ với một $f$ khả tích đúng khi $|\nu| \ll \mu$.

Một độ đo có dấu giữ các quy tắc đến từ tính cộng tính. Nếu $A \subseteq B$, thì $\nu(B \setminus A) = \nu(B) - \nu(A)$. Chứng minh của @thm:salg-continuity chỉ dùng tính cộng tính và các giá trị hữu hạn, nên nó áp dụng được cho $\nu$: nếu $A_n$ tăng tới $A$ hoặc giảm tới $A$, thì $\nu(A_n) \to \nu(A)$. Nhưng $\nu$ không đơn điệu. Trong ví dụ, $[0, x_0] \subseteq [0, 2 - x_0]$, và $\nu([0, x_0]) > 0 > \nu([0, 2 - x_0]) \approx -0.263$.

::: definition def:radn-positive-set (Tập dương, tập âm và tập không)
Cho $\nu$ là một độ đo có dấu trên $\mathcal{A}$. Một tập $P \in \mathcal{A}$ là một **tập dương** đối với $\nu$ nếu $\nu(E) \ge 0$ với mọi $E \in \mathcal{A}$ mà $E \subseteq P$. Một tập $N \in \mathcal{A}$ là một **tập âm** nếu $\nu(E) \le 0$ với mọi $E \subseteq N$ như vậy. Một tập là tập không đối với $\nu$ nếu nó vừa dương vừa âm.
:::

Điều kiện đặt trên mọi tập con đo được. Một tập có $\nu(A) > 0$ không nhất thiết là tập dương, và một tập có $\nu(A) = 0$ không nhất thiết là tập không: $\delta_0 - \delta_1$ gán $0$ cho $\{0, 1\}$. Với $\nu = f \cdot \mu$, tập $\{f \ge 0\}$ là tập dương và $\{f \le 0\}$ là tập âm, vì $\int_E f \, d\mu$ có dấu của $f$ trên $E$. Trong ví dụ, tập dương $\{f \ge 0\}$ là $[0, x_0] \cup [2 - x_0, 2 + x_0]$.

Một tập con đo được của một tập dương là tập dương. Một hợp đếm được của các tập dương $P_1, P_2, \dots$ là tập dương. Với $E \subseteq \bigcup_k P_k$, các tập $E_k = E \cap P_k \setminus (P_1 \cup \dots \cup P_{k-1})$ rời nhau và có hợp là $E$, và $E_k \subseteq P_k$, nên $\nu(E) = \sum_k \nu(E_k) \ge 0$. Điều tương tự đúng cho các tập âm.

::: check chk:radn-signed
1. Với $\nu = \delta_0 - \delta_1$ trên $\mathcal{B}(\mathbb{R})$, tìm một tập dương và một tập âm có hợp là $\mathbb{R}$.
2. Cho $\nu = f \cdot m$ với $f(x) = \pi \cos \pi x + \frac12$ trên $[0, 3]$. Tìm $\nu([2, 3])$. $[2, 3]$ có phải là một tập dương không?
3. Chứng minh rằng một độ đo có dấu thì cộng tính hữu hạn.
:::
