---
title: "Mở rộng thỏa mãn ZFC"
source: content/F9-forcing/05-forcing-theorem/06-fnam-zfc.md
source_hash: "dc2f93d0"
translator: agent
reviewed_by: ""
---

Cho $\dot{c}$ là tên của tập mới $c \subseteq \omega$, và cho $\varphi(n)$ nói rằng “$n$ là số chẵn và $n \in \dot{c}$”. Tập $\{n : \varphi(n) \text{ đúng trong } M[G]\}$ có thuộc $M[G]$ không? Có, nếu trong $M$ có một tên của tập này. Ta lấy $\{(\check{n}, p) : p \Vdash \varphi(\check{n})\}$. Định lý forcing nói rằng đây là một phần tử của $M$ và tên này có đúng giá trị cần tìm. Mục này làm như vậy cho mỗi tiên đề của ZFC.

## Một tên cho mỗi tiên đề

::: theorem thm:fnam-zfc (ZFC trong mở rộng generic)
1. Cho $M$ là một mô hình bắc cầu đếm được của ZFC, cho $\mathbb{P} \in M$ là một poset forcing, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Khi đó $M[G]$ là một mô hình bắc cầu đếm được của ZFC.
2. Với mỗi danh sách hữu hạn $\Delta$ các tiên đề của ZFC, có một danh sách hữu hạn $\Lambda$ các tiên đề của ZFC sao cho ZFC chứng minh được khẳng định sau. Cho $M$ là một mô hình bắc cầu đếm được của $\Lambda$, cho $\mathbb{P} \in M$ là một poset forcing, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Khi đó mọi câu của $\Delta$ đúng trong $M[G]$.
:::

*Kế hoạch của chứng minh.* Theo @thm:fnam-extension, $M[G]$ đếm được và bắc cầu. Vậy @prop:absm-axiom-tests cho ta biết, với mỗi tiên đề, tập nào phải thuộc $M[G]$. Một tập thuộc $M[G]$ ngay khi ta đưa ra được một tên của nó trong $M$. Với phần lớn các tiên đề, tên gồm các mục có điều kiện $\mathbb{1}$, và giá trị của tên có thể quá lớn. Tiên đề tách, mà ta chứng minh sớm, sau đó cắt bớt giá trị này. @fig:fnam-comprehension cho thấy tên dùng cho tiên đề tách. Các điều kiện ở các mục của tên này được tìm bằng quan hệ cưỡng bức.

::: figure fig:fnam-comprehension {fig=f9-fnam-comprehension width=0.8}
Tên của tập con $B$ mà một công thức $\varphi$ chọn ra từ $\{\sigma_G, \rho_G, \pi_G\}$. Mỗi hàng là một tên thuộc miền xác định. Phần được tô màu của một hàng là tập các điều kiện cưỡng bức “giá trị của tên này thuộc $\tau_G$ và có tính chất $\varphi$”. Các mục của tên mới là các cặp gồm một hàng và một điều kiện trong phần được tô màu của hàng đó. Bộ lọc generic gặp phần được tô màu của hàng thứ nhất và hàng thứ ba, nên $B$ có các phần tử $\sigma_G$ và $\pi_G$.
:::

::: proof
*Ngoại diên và chính quy.* Hai tiên đề này đúng trong mọi tập bắc cầu khác rỗng.

*Cặp.* Với các tên $\sigma, \tau \in M^{\mathbb{P}}$, tên $\operatorname{up}(\sigma, \tau) = \{(\sigma, \mathbb{1}), (\tau, \mathbb{1})\}$ thuộc $M$, và giá trị của nó là $\{\sigma_G, \tau_G\}$.

*Tách.* Cho $\varphi(x, \bar{y})$ là một công thức, cho $\tau, \bar{\rho}$ là các tên trong $M^{\mathbb{P}}$, và đặt $B = \{x \in \tau_G : \varphi(x, \bar{\rho}_G) \text{ đúng trong } M[G]\}$. Ta cần $B \in M[G]$. Đặt
$$ \nu = \{(\sigma, p) \in \operatorname{dom}(\tau) \times \mathbb{P} : p \Vdash \sigma \in \tau \wedge \varphi(\sigma, \bar{\rho})\} . $$ {#eq:fnam-separation}
Theo @thm:fnam-definability và tiên đề tách trong $M$, ta có $\nu \in M$, và $\nu$ là một tên. Ta chỉ ra rằng $\nu_G = B$. Một phần tử của $\nu_G$ có dạng $\sigma_G$ với $(\sigma, p) \in \nu$ và $p \in G$. Theo định nghĩa của cưỡng bức, hai phát biểu $\sigma_G \in \tau_G$ và $\varphi(\sigma_G, \bar{\rho}_G)$ đúng trong $M[G]$. Vậy $\sigma_G \in B$. Ngược lại, một phần tử của $B$ có dạng $\sigma_G$ với một $\sigma \in \operatorname{dom}(\tau)$ nào đó. Theo @thm:fnam-truth, một $p \in G$ nào đó cưỡng bức $\sigma \in \tau \wedge \varphi(\sigma, \bar{\rho})$. Vậy $(\sigma, p) \in \nu$ và $\sigma_G \in \nu_G$.

*Hợp.* Với $\tau \in M^{\mathbb{P}}$, đặt $\nu = \{(\rho, \mathbb{1}) : \rho \in \operatorname{dom}(\sigma) \text{ với ít nhất một } \sigma \in \operatorname{dom}(\tau)\}$. Nếu $y \in x \in \tau_G$, thì $x = \sigma_G$ với $\sigma \in \operatorname{dom}(\tau)$ và $y = \rho_G$ với $\rho \in \operatorname{dom}(\sigma)$. Vậy $\bigcup \tau_G \subseteq \nu_G$.

*Tập lũy thừa.* Cho $\tau \in M^{\mathbb{P}}$, và đặt $S$ là tập mọi tập con của $\operatorname{dom}(\tau) \times \mathbb{P}$ thuộc $M$. Tập $S$ thuộc $M$ theo tiên đề tập lũy thừa trong $M$, và các phần tử của nó là các tên. Đặt $\nu = S \times \{\mathbb{1}\}$. Ta khẳng định rằng $\nu_G$ chứa mọi $x \in M[G]$ với $x \subseteq \tau_G$. Cho $x = \rho_G$ với $\rho \in M^{\mathbb{P}}$, và đặt
$$ \mu = \{(\sigma, p) \in \operatorname{dom}(\tau) \times \mathbb{P} : p \Vdash \sigma \in \rho\} . $$ {#eq:fnam-power}
Khi đó $\mu \in S$, và $\mu_G \subseteq \rho_G$. Nếu $y \in x$, thì $y \in \tau_G$, nên $y = \sigma_G$ với $\sigma \in \operatorname{dom}(\tau)$. Theo @thm:fnam-truth, một $p \in G$ nào đó cưỡng bức $\sigma \in \rho$, nên $y \in \mu_G$. Do đó $x = \mu_G \in \nu_G$. Tên $\rho$ có thể ở bất cứ đâu trong $M$. Tên mới $\mu$ của cùng tập đó thuộc tập cố định $S$.

*Thay thế.* Cho $\varphi(x, y, \bar{z})$ là một công thức và cho $\tau, \bar{\rho}$ là các tên trong $M^{\mathbb{P}}$. Giả sử với mỗi $x \in \tau_G$ có đúng một $y \in M[G]$ sao cho $\varphi(x, y, \bar{\rho}_G)$ đúng trong $M[G]$. Ta làm việc trong $M$. Với $\sigma \in \operatorname{dom}(\tau)$ và $p \in \mathbb{P}$, đặt $\alpha(\sigma, p)$ là số thứ tự nhỏ nhất $\alpha$ sao cho một tên $\pi \in V_\alpha$ nào đó có $p \Vdash \varphi(\sigma, \pi, \bar{\rho})$, và đặt $\alpha(\sigma, p) = 0$ nếu không có tên nào như vậy. Theo tiên đề thay thế trong $M$, các số thứ tự này có một cận trên $\gamma$. Đặt $S$ là tập mọi tên trong $V_\gamma$, trong đó $V_\gamma$ được đọc trong $M$, và đặt $\nu = S \times \{\mathbb{1}\}$.

Bây giờ cho $x \in \tau_G$, viết $x = \sigma_G$ với $\sigma \in \operatorname{dom}(\tau)$, và cho $y = \pi_G$ là tập ứng với $x$. Một $p \in G$ nào đó cưỡng bức $\varphi(\sigma, \pi, \bar{\rho})$. Vậy có một tên $\pi' \in S$ với $p \Vdash \varphi(\sigma, \pi', \bar{\rho})$. Khi đó $\varphi(x, \pi'_G, \bar{\rho}_G)$ đúng trong $M[G]$, và $\pi'_G = y$ vì $y$ là tập duy nhất như vậy. Vậy $y \in \nu_G$.

*Vô hạn.* Ta có $\omega \in M \subseteq M[G]$.

*Chọn.* Cho $\tau \in M^{\mathbb{P}}$. Trước hết ta chỉ ra rằng $M[G]$ chứa một hàm $f$ trên một số thứ tự $\alpha$ sao cho mọi phần tử của $\tau_G$ là giá trị của $f$. Theo tiên đề chọn trong $M$, có một danh sách $\operatorname{dom}(\tau) = \{\sigma_\xi : \xi < \alpha\}$ trong $M$. Đặt
$$ \dot{f} = \{(\operatorname{op}(\check{\xi}, \sigma_\xi), \mathbb{1}) : \xi < \alpha\} . $$ {#eq:fnam-choice}
Giá trị của tên này là $f = \{(\xi, (\sigma_\xi)_G) : \xi < \alpha\}$, và mỗi phần tử của $\tau_G$ có dạng $(\sigma_\xi)_G$. Bây giờ cho $A \in M[G]$ là một tập các tập khác rỗng, và lấy một hàm $f$ như vậy cho $\bigcup A$. Với $x \in A$, đặt $h(x) = f(\xi)$ với $\xi$ nhỏ nhất thỏa mãn $f(\xi) \in x$. Khi đó $h$ là một hàm chọn, và $h \in M[G]$ theo các tiên đề mà ta đã chứng minh.

*Phần 2.* Hãy nhìn vào chứng minh cho một tiên đề $\delta$ của $\Delta$. Đó là một văn bản hữu hạn. Văn bản này dùng hữu hạn tiên đề trong $M$. Một số tiên đề phục vụ các phép đệ quy định nghĩa các tên, các giá trị và $\Vdash^*$ cho các công thức nguyên tử. Một số tiên đề khác cho các tập trù mật trong định lý forcing, đối với hữu hạn công thức xuất hiện trong chứng minh. Các tiên đề còn lại cho các tập được dựng ở trên. Đưa tất cả các tiên đề này, với mọi $\delta \in \Delta$, vào $\Lambda$. Khi đó các tên, các giá trị và $M[G]$ có nghĩa với mỗi mô hình bắc cầu $M$ của $\Lambda$, vì $\Lambda$ chứa các tiên đề cho các phép đệ quy của chúng.
:::

Chứng minh cho tiên đề tách trong $M[G]$ dùng tiên đề tách và định lý forcing trong $M$. Chứng minh cho tiên đề thay thế dùng tiên đề thay thế trong $M$, và chỉ chứng minh cho tiên đề chọn dùng tiên đề chọn trong $M$. Vậy nếu $M$ là một mô hình của ZF, thì $M[G]$ là một mô hình của ZF.

::: pitfall
Trong phần 2, danh sách $\Lambda$ dài hơn $\Delta$. Để có một trường hợp của tiên đề tách trong $M[G]$, ta dùng các trường hợp khác trong $M$, với công thức “$p \Vdash^* \varphi(\bar{\tau})$” thay cho $\varphi$. Vậy ta không chứng minh rằng “một mô hình của $\Delta$ có một mở rộng là một mô hình của $\Delta$”.
:::

Bây giờ ta có thể dùng mọi định lý của ZFC trong $M[G]$. Chẳng hạn, trong $M[G]$, tập $c$ của @ex:fnam-cohen-name có một phần bù và một hàm đặc trưng, và $c$ thuộc $\mathcal{P}(\omega)$. Ta không cần tìm tên cho các tập này.

## Các poset khác nhau, cùng một mở rộng

Một phép nhúng trù mật chuyển các bộ lọc generic từ poset này sang poset kia (@lem:fpos-dense-embedding). Khi đó các mở rộng là cùng một tập.

::: proposition prop:fnam-dense-embedding (Phép nhúng trù mật và mở rộng)
Cho $\mathbb{P}, \mathbb{Q} \in M$ là các poset forcing và cho $i: \mathbb{P} \to \mathbb{Q}$ là một phép nhúng trù mật với $i \in M$.

1. Nếu $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$ và $H = \{q \in \mathbb{Q} : i(p) \le q \text{ với ít nhất một } p \in G\}$, thì $M[G] = M[H]$.
2. Nếu $H$ là một bộ lọc generic trên $\mathbb{Q}$ đối với $M$ và $G = i^{-1}[H]$, thì $M[G] = M[H]$.

Vậy $\mathbb{P}$ và $\mathbb{Q}$ có cùng các mở rộng generic của $M$.
:::

::: proof
*Phần 1.* Theo @lem:fpos-dense-embedding, tập $H$ là một bộ lọc generic trên $\mathbb{Q}$ đối với $M$, và nếu một mô hình bắc cầu của ZF nhận $M$ làm tập con, thì mô hình đó chứa $G$ khi và chỉ khi nó chứa $H$. Tập $M[G]$ là một mô hình bắc cầu của ZF với $M \subseteq M[G]$ và $G \in M[G]$. Vậy $H \in M[G]$, và phần 4 của @thm:fnam-extension cho $M[H] \subseteq M[G]$. Theo cùng cách đó, ta có $M[G] \subseteq M[H]$.

*Phần 2.* Theo phần 3 của @lem:fpos-dense-embedding, tập $G$ là generic và $H$ là bộ lọc mà phần 1 tạo ra từ $G$.
:::

Chẳng hạn, một poset $\mathbb{P}$ và các phần tử khác không của bổ sung đầy đủ Boole của nó, được tính trong $M$, có cùng các mở rộng generic. Các dãy trong $2^{<\omega}$ và các điều kiện trong $\operatorname{Fn}(\omega, 2)$ cũng có cùng các mở rộng. Vậy ta chọn poset nào dễ làm việc nhất.

::: check chk:fnam-zfc
1. Cho biết các mục của tên $\nu$ trong @eq:fnam-separation với $\mathbb{P} = \{\mathbb{1}, a, b\}$, $\tau = \{(\emptyset, \mathbb{1}), (\check{1}, a)\}$ và công thức “$x \ne \emptyset$”.
2. Trong chứng minh cho tiên đề tập lũy thừa, vì sao ta không lấy tập mọi tên $\rho$ với $\mathbb{1} \Vdash \rho \subseteq \tau$?
3. Chứng minh cho tiên đề thay thế dùng việc $y$ là tập duy nhất có tính chất đó ở đâu?
4. Cho $M$ là một mô hình bắc cầu của ZF không có tiên đề chọn. Những bước nào của chứng minh vẫn dùng được, và kết quả là gì?
:::
