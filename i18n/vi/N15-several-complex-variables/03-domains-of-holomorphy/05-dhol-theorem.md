---
title: "Định lý Cartan-Thullen"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/05-dhol-theorem.md
source_hash: "bf59aa1a"
translator: agent
reviewed_by: ""
---

Theo @cor:dhol-radius, một miền chỉnh hình giữ các bao của nó cách xa biên. Định lý của mục này nói rằng tính chất đó là đủ, và khi đó có một hàm chung dừng lại ở toàn bộ biên.

::: theorem thm:dhol-cartan-thullen (Cartan và Thullen) {lean="none: thư viện không có định lý này"}
Đối với một tập mở $\Omega \subseteq \mathbb{C}^n$, các phát biểu sau tương đương.

1. Tập $\Omega$ là một miền chỉnh hình.
2. Với mỗi tập compact $K \subset \Omega$ và mọi bộ bán kính $r$, ta có $\delta_r(\hat K_\Omega) = \delta_r(K)$.
3. Tập $\Omega$ lồi chỉnh hình.
4. Với mỗi dãy $(z_k)$ trong $\Omega$ không có dãy con nào có giới hạn trong $\Omega$, có một $f \in \mathcal{O}(\Omega)$ sao cho dãy số $f(z_k)$ không bị chặn.
5. Tập $\Omega$ là miền tồn tại của một $f \in \mathcal{O}(\Omega)$ nào đó.
:::

Đây là **định lý Cartan-Thullen**. Chứng minh có bốn bước:

- Từ (1) suy ra (2): đây là @cor:dhol-radius, tức là sự thác triển từ bao.
- Từ (2) suy ra (3): một tập bị chặn và cách xa biên có bao đóng compact trong $\Omega$.
- Từ (3) suy ra (4), và từ (3) suy ra (5): với mỗi điểm nằm ngoài một bao, có một hàm lớn tại điểm đó và nhỏ trên $K$. Một chuỗi các hàm như vậy cho ta (4), và một tích vô hạn cho ta (5).
- Từ (4) suy ra (3), và từ (5) suy ra (1): hai điều này có ngay từ các định nghĩa.

Trong chứng minh ta dùng một *phép vét cạn bằng các bao*. Cho $\Omega$ lồi chỉnh hình, cho $K_1', K_2', \ldots$ là các tập compact ở @eq:hsev-exhaustion, và gọi $K_m$ là bao của $K_m'$ trong $\Omega$. Theo @prop:dhol-hull ta có
$$ K_1 \subseteq K_2 \subseteq \cdots , \qquad \bigcup_m K_m = \Omega , \qquad \text{bao của } K_m \text{ trong } \Omega \text{ là } K_m , $$ {#eq:dhol-exhaustion}
mọi $K_m$ đều compact, và mỗi tập con compact của $\Omega$ là tập con của một $K_m$ nào đó. Cho $z \in \Omega \setminus K_m$. Khi đó có một hàm trong $\mathcal{O}(\Omega)$ có môđun tại $z$ lớn hơn môđun trên $K_m$. Chia hàm này cho giá trị của nó tại $z$ rồi lấy một lũy thừa đủ cao. Vậy với mỗi $\varepsilon > 0$ có
$$ h \in \mathcal{O}(\Omega) \quad \text{với} \quad h(z) = 1 \quad \text{và} \quad \lvert h \rvert \le \varepsilon \text{ trên } K_m . $$ {#eq:dhol-peak}

::: proof
**Từ (2) suy ra (3).** Với $\Omega = \mathbb{C}^n$, mỗi bao đều đóng và bị chặn theo @prop:dhol-hull, nên compact. Cho $\Omega \ne \mathbb{C}^n$, cho $K \subset \Omega$ là tập compact khác rỗng, và cố định một $r$. Khi đó $t = \delta_r(K)$ dương và hữu hạn. Gọi $L$ là tập mọi điểm của bao lồi đóng của $K$ mà khoảng cách đến $\mathbb{C}^n \setminus \Omega$ theo chuẩn $\lVert \cdot \rVert_r$ ít nhất bằng $t$. Tập này đóng và bị chặn, và là tập con của $\Omega$. Theo (2) và phần 2 của @prop:dhol-hull, $\hat K_\Omega \subseteq L$. Theo phần 3 của cùng mệnh đề đó, $\hat K_\Omega$ compact.

**Từ (3) suy ra (4).** Lấy các tập $K_m$ ở @eq:dhol-exhaustion. Mỗi $K_m$ chỉ chứa $z_k$ với hữu hạn chỉ số $k$, vì nếu trái lại thì một dãy con sẽ có giới hạn trong $K_m$. Ta chuyển sang một dãy con của $(z_k)$ và bỏ đi một số tập $K_m$. Sau đó ta có thể giả sử $z_k \in K_{k+1} \setminus K_k$ với mọi $k \ge 1$. Lần lượt chọn các hàm $f_1, f_2, \ldots$. Khi đã chọn $f_1, \ldots, f_{k-1}$, đặt
$$ c_k = k + 1 + \sum_{i < k} \lvert f_i(z_k) \rvert , $$
và đặt $f_k = c_k h$, trong đó $h$ lấy từ @eq:dhol-peak ứng với điểm $z_k$ và $\varepsilon = \frac{1}{2^k c_k}$. Khi đó $f_k(z_k) = c_k$ và $\lvert f_k \rvert \le 2^{-k}$ trên $K_k$. Chuỗi $f = \sum_k f_k$ hội tụ đều trên mỗi $K_m$, vì $\lvert f_k \rvert \le 2^{-k}$ trên $K_m$ với $k \ge m$. Vậy $f \in \mathcal{O}(\Omega)$ theo @thm:hsev-weierstrass. Với $i > k$ ta có $z_k \in K_{k+1} \subseteq K_i$. Suy ra
$$ \lvert f(z_k) \rvert \ge c_k - \sum_{i < k} \lvert f_i(z_k) \rvert - \sum_{i > k} 2^{-i} \ge k . $$

**Từ (4) suy ra (3).** Cho $K \subset \Omega$ là tập compact và giả sử $\hat K_\Omega$ không compact. Khi đó bao này chứa một dãy $(z_k)$ không có dãy con nào có giới hạn trong $\hat K_\Omega$. Bao này là một tập đóng trong $\Omega$, nên không có dãy con nào có giới hạn trong $\Omega$. Theo (4), có một $f \in \mathcal{O}(\Omega)$ không bị chặn trên bao. Nhưng $\lvert f \rvert \le \max_K \lvert f \rvert$ trên bao, mâu thuẫn.

**Từ (5) suy ra (1).** Điều này đã có trong @def:dhol-domain.

**Từ (3) suy ra (5), cách chọn các điểm.** Với $\Omega = \emptyset$ và $\Omega = \mathbb{C}^n$, hàm nào cũng dùng được. Cho $\Omega$ là một tập khác hai tập này. Dùng bộ bán kính $r = (1, \ldots, 1)$ và viết $\delta = \delta_r$ và $\lVert z \rVert = \max_j \lvert z_j \rvert$. Với $a \in \Omega$, gọi $D_a = P(a, \delta(a) r)$ là đa đĩa lớn nhất có dạng này, có tâm $a$ và là tập con của $\Omega$. Bao đóng của $D_a$ chứa một điểm không thuộc $\Omega$. Vậy $D_a$ không là tập con của tập con compact nào của $\Omega$, và nói riêng không là tập con của $K_j$ nào.

Các điểm của $\Omega$ có phần thực và phần ảo hữu tỉ lập thành một tập đếm được. Cho $a_1, a_2, \ldots$ là một dãy chứa mỗi điểm này vô hạn lần. Với mỗi $j$, chọn một điểm $z_j \in D_{a_j} \setminus K_j$.

**Các hàm.** Theo @eq:dhol-peak có $h_j \in \mathcal{O}(\Omega)$ với $h_j(z_j) = 1$ và $\lvert h_j \rvert \le 2^{-j}$ trên $K_j$. Gọi $\Omega_j$ là thành phần liên thông của $\Omega$ chứa $z_j$. Đổi $h_j$ thành 0 trên mọi thành phần khác. Hàm vẫn chỉnh hình, và hai tính chất trên vẫn đúng. Nếu bây giờ $h_j = 1$ trên toàn bộ $\Omega_j$ thì $K_j$ không cắt $\Omega_j$, và ta thay $h_j$ trên $\Omega_j$ bằng $e^{\zeta_1 - b_1}$, trong đó $\zeta_1$ là tọa độ thứ nhất và $b_1$ là giá trị của tọa độ này tại $z_j$. Vậy ta có thể giả sử $h_j$ không là hằng số 1 trên bất kỳ thành phần nào của $\Omega$. Đặt
$$ f = \prod_{j \ge 1} (1 - h_j)^j . $$ {#eq:dhol-product}

**Tích hội tụ.** Viết tích này thành một tích các thừa số đơn, trong đó $1 - h_j$ được lặp lại $j$ lần. Trên $K_m$, các thừa số với $j \ge m$ thỏa mãn $\sum_{j \ge m} j \lvert h_j \rvert \le \sum_j j 2^{-j} < \infty$. Vậy tích hội tụ tại mỗi điểm theo @thm:ent-product-convergence. Theo @eq:ent-product-bound, các tích riêng phần bị chặn trên $K_m$, và tích của các thừa số sau $N$ thừa số đầu tiên dần tới 1 đều trên $K_m$ khi $N \to \infty$. Vậy các tích riêng phần hội tụ đều tới $f$ trên $K_m$, và $f \in \mathcal{O}(\Omega)$ theo @thm:hsev-weierstrass.

**Hàm $f$ không đồng nhất bằng 0 trên bất kỳ thành phần nào.** Cho $\Omega'$ là một thành phần của $\Omega$, và cho $B \subset \Omega'$ là một hình cầu đóng. Hình cầu này là tập con của một $K_m$ nào đó. Trên $B$, các thừa số với $j \ge m$ thỏa mãn $\lvert h_j \rvert \le \frac12$, nên không thừa số nào trong số đó bằng 0. Theo @thm:ent-product-convergence, tích của chúng không có không điểm trên $B$. Mỗi thừa số trong hữu hạn thừa số $1 - h_j$ với $j < m$ không đồng nhất bằng 0 trên $\Omega'$. Theo @thm:hsev-identity, tập không điểm của thừa số này không có điểm trong, và đó là một tập đóng. Một hợp hữu hạn của các tập đóng không có điểm trong thì không có điểm trong. Vậy có một điểm của $B$ mà tại đó không thừa số nào bằng 0, và tại điểm đó $f \ne 0$.

**Hàm $f$ có nhiều không điểm.** Tích @eq:dhol-product bỏ đi thừa số $(1 - h_j)^j$ hội tụ theo cùng cách tới một hàm $g_j \in \mathcal{O}(\Omega)$, và $f = (1 - h_j)^j g_j$. Vì $1 - h_j$ bằng 0 tại $z_j$, quy tắc đạo hàm của tích cho ta
$$ \partial^\nu f(z_j) = 0 \qquad \text{với mọi } \nu \text{ có } \lvert \nu \rvert < j . $$ {#eq:dhol-zeros}

**Mâu thuẫn.** Giả sử $\Omega$ không là miền tồn tại của $f$. Khi đó có $V$, $W$ và $g \in \mathcal{O}(V)$ với $g = f$ trên $W$ như trong @def:dhol-domain. Lấy $C$ và $p$ từ @lem:dhol-boundary, sao cho $g = f$ trên $C$, $p \in V \cap \partial C$ và $p \notin \Omega$. Chọn $\varepsilon > 0$ sao cho $V$ chứa mọi $z$ có $\lVert z - p \rVert \le 2\varepsilon$. Tập mở $C$ đến gần $p$ tùy ý, nên chứa một điểm $a$ có phần thực và phần ảo hữu tỉ và $\lVert a - p \rVert < \varepsilon$. Vì $p \notin \Omega$ nên $\delta(a) < \varepsilon$. Vậy $\lVert z - p \rVert < 2\varepsilon$ với $z \in D_a$, và $D_a \subseteq V \cap \Omega$. Đa đĩa $D_a$ liên thông và chứa $a \in C$. Vậy $D_a \subseteq C$.

Có vô hạn $j$ với $a_j = a$. Với các $j$ này, $z_j \in D_a \subseteq C$. Một dãy con của các điểm này có giới hạn $z^*$ với $\lVert z^* - p \rVert \le 2\varepsilon$, nên $z^* \in V$. Cho $\nu$ là một đa chỉ số. Với những $j$ nói trên có $j > \lvert \nu \rvert$, ta có $\partial^\nu g(z_j) = \partial^\nu f(z_j) = 0$ theo @eq:dhol-zeros. Vì $\partial^\nu g$ liên tục trên $V$ nên cũng có $\partial^\nu g(z^*) = 0$. Đẳng thức này đúng với mọi $\nu$, nên $g = 0$ trên $V$ theo @thm:hsev-identity. Khi đó $f = 0$ trên $C$, và theo cùng định lý đó $f = 0$ trên một thành phần của $\Omega$. Trường hợp này đã bị loại trừ.
:::

## Cách dùng định lý

Định lý so sánh hai điều kiện: một điều kiện ở biên, phát biểu qua các tập $V$ và $W$, và một điều kiện về các tập compact ở bên trong. Điều kiện thứ hai dễ kiểm tra hơn theo cả hai hướng.

*Để chỉ ra rằng $\Omega$ là một miền chỉnh hình*, ta lấy một tập compact $K$ và tìm một tập con compact của $\Omega$ chứa $\hat K_\Omega$. Chỉ cần một số hàm là đủ để làm việc này, vì mỗi hàm đều làm bao nhỏ đi. Trong phát biểu (2), một cách chọn $r$ cũng đủ: chứng minh từ (2) suy ra (3) chỉ dùng một $r$, và chỉ dùng bất đẳng thức $\delta_r(\hat K_\Omega) \ge \delta_r(K)$.

*Để chỉ ra rằng $\Omega$ không là miền chỉnh hình*, ta tìm một tập compact có bao không compact. Trong @ex:dhol-circle, một đường tròn là đủ.

Định lý cũng trả lời các câu hỏi của Mục 3.1. Hình cầu $B_n$ lồi, và bao lồi đóng của một tập compact $K \subset B_n$ là tập con của một hình cầu nhỏ hơn. Vậy $B_n$ lồi chỉnh hình, và trên hình cầu này có một hàm dừng lại ở mỗi điểm của mặt cầu. Loại tập thứ ba, trong đó mỗi hàm đều thác triển được nhưng không phải mọi hàm qua cùng một chỗ, là không tồn tại. Nếu không có hàm nào dừng lại ở toàn bộ biên thì (5) sai, nên (1) sai, và có $V$ và $W$ dùng được cho mọi hàm.

::: remark rem:dhol-boundary (Điều còn thiếu)
Bao được định nghĩa qua mọi hàm trong $\mathcal{O}(\Omega)$. Vì thế, chỉ từ hình dạng của biên, định lý không cho ta biết $\Omega$ có là miền chỉnh hình hay không. Đó là bài toán Levi. Chương 4 tìm một điều kiện hình học suy ra từ (3), và Chương 6 chứng minh rằng điều kiện này là đủ.
:::

::: check chk:dhol-theorem
1. Với $\Omega = \Delta$ và $z_k = 1 - \frac1k$, nêu một hàm như trong phát biểu (4).
2. Vì sao dãy $a_1, a_2, \ldots$ chứa mỗi điểm hữu tỉ vô hạn lần, chứ không chỉ một lần?
3. Cho $K \subset \Omega$ là tập compact và giả sử $f \in \mathcal{O}(\Omega)$ không bị chặn trên $\hat K_\Omega$. Có thể xảy ra trường hợp này không?
:::
