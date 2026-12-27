---
title: "Định lý Oka"
source: content/N15-several-complex-variables/09-coherent-sheaves/03-ochr-oka.md
source_hash: "24309d51"
translator: agent
reviewed_by: ""
---

Vành các mầm tại mỗi điểm là vành Noether. Định lý sau đây là dạng của kết quả này cho các lân cận.

::: theorem thm:ochr-oka (Định lý mạch lạc Oka) {lean="none: dựa trên def:ochr-coherent"}
Cho $X$ là một đa tạp phức, và cho $f_1, \dots, f_q \in \mathcal{O}(X)^p$ là các vectơ gồm các hàm chỉnh hình. Khi đó bó các quan hệ $\mathcal{R}(f_1, \dots, f_q) \subseteq \mathcal{O}_X^q$ có kiểu hữu hạn. Nói riêng, các bó $\mathcal{O}_X$ và $\mathcal{O}_X^p$ là mạch lạc.
:::

Đây là **định lý mạch lạc Oka**. Trường hợp $p = 1$, tức là trường hợp các hàm, chính là khẳng định rằng $\mathcal{O}_X$ mạch lạc. Chứng minh cần đến trường hợp các vectơ, ngay cả khi ta chỉ muốn có trường hợp các hàm.

Ta bắt đầu với hai hàm hai biến, theo đúng cách mà chứng minh xử lý mọi trường hợp.

::: example ex:ochr-oka (Các quan hệ của hai đa thức theo w)
Cho $W_1 = w^2 - z^2$ và $W_2 = w^2 - zw$ trên $\mathbb{C}^2$. Cả hai đều là đa thức Weierstrass theo $w$ có bậc $k = 2$. Có một quan hệ luôn tồn tại, đó là quan hệ tầm thường $T = (W_2, -W_1)$.

*Các quan hệ có bậc nhỏ hơn 2.* Cho $a_1 = \alpha + \beta w$ và $a_2 = \gamma + \varepsilon w$, trong đó $\alpha, \beta, \gamma, \varepsilon$ là các hàm của $z$. Trong $a_1W_1 + a_2W_2 = 0$, ta so sánh các hệ số của $w^3, w^2, w, 1$:

$$ \beta + \varepsilon = 0 , \quad \alpha + \gamma - z\varepsilon = 0 , \quad -z^2\beta - z\gamma = 0 , \quad -z^2\alpha = 0 . $$ {#eq:ochr-example-system}

Đây là một hệ gồm $2k = 4$ phương trình tuyến tính có các hệ số là các hàm *một* biến. Phương trình cuối cùng cho $\alpha = 0$. Khi đó $\varepsilon = -\beta$ và $\gamma = -z\beta$, và phương trình thứ ba đúng. Vậy các nghiệm là các bội của $B = (w, -z - w)$.

*Mọi quan hệ.* Chứng minh dưới đây cho thấy $T$ và $B$ sinh ra các quan hệ tại mỗi điểm. Ở đây, ta còn có $T = (w - z) \cdot B$, vì $W_1 = (w - z)(w + z)$ và $W_2 = (w - z)w$. Vậy chỉ cần $B$ là đủ.
:::

Kế hoạch của chứng minh có bốn bước.

1. Ta dùng quy nạp theo $n$. Một quan hệ giữa các vectơ được tìm lần lượt theo từng hàng, nên với cùng một $n$, trường hợp $p = 1$ cho trường hợp mọi $p$.
2. Với $p = 1$, ta biến các hàm thành các đa thức Weierstrass $W_1, \dots, W_q$ theo $z_n$ trên một đa đĩa chung.
3. Tại một điểm $c$ của đa đĩa, phép chia cho thấy mỗi quan hệ là một tổ hợp của các quan hệ tầm thường và của một quan hệ có các thành phần là các đa thức theo $z_n$ có bậc nhỏ.
4. Các quan hệ có bậc nhỏ là các nghiệm của một hệ phương trình tuyến tính trên các hàm $n - 1$ biến. Đây chính là định lý cho các vectơ và cho $n - 1$.

::: proof
Khẳng định có tính địa phương, nên ta lấy $X$ là một lân cận mở của $0$ trong $\mathbb{C}^n$. Ta tìm hữu hạn quan hệ ở gần $0$ sinh ra $\mathcal{R}(f_1, \dots, f_q)$ trên một lân cận của $0$. Gọi $C(n, p)$ là khẳng định này cho mọi $q$ và mọi $f_1, \dots, f_q$. Với $n = 0$, không gian là một điểm và $\mathcal{O} = \mathbb{C}$. Các quan hệ tạo thành một không gian con của $\mathbb{C}^q$, và không gian con này có một cơ sở hữu hạn. Bây giờ cho $n \ge 1$, và giả sử $C(n - 1, p)$ đúng với mọi $p$.

*Bước 1. Các hàng.* Cho $p \ge 2$, và giả sử $C(n, 1)$ và $C(n, p - 1)$ đúng. Ta viết $f_i = (f'_i, h_i)$, trong đó $h_i$ là thành phần cuối cùng và $f'_i$ có $p - 1$ thành phần. Theo $C(n, 1)$, có các quan hệ $g_1, \dots, g_s$ của $h_1, \dots, h_q$ sinh ra $\mathcal{R}(h_1, \dots, h_q)$ ở gần $0$. Đặt $g_l = (g_{l1}, \dots, g_{lq})$. Một quan hệ $a$ của các $f_i$ tại một điểm $x$ là một quan hệ của các $h_i$, nên $a = \sum_l b_lg_l$ với các mầm $b_l$. Ngược lại, một tổng như vậy là một quan hệ của các $f_i$ khi và chỉ khi

$$ 0 = \sum_i \sum_l b_l g_{li} f'_i = \sum_l b_l F_l , \qquad F_l = \sum_i g_{li}f'_i \in \mathcal{O}^{p - 1} . $$ {#eq:ochr-rows}

Theo $C(n, p - 1)$, hữu hạn vectơ $b^{(1)}, \dots, b^{(t)}$ sinh ra $\mathcal{R}(F_1, \dots, F_s)$ ở gần $0$. Khi đó các quan hệ $\sum_l b^{(j)}_l g_l$ với $j = 1, \dots, t$ sinh ra $\mathcal{R}(f_1, \dots, f_q)$ ở gần $0$. Vậy chỉ còn phải chứng minh $C(n, 1)$.

*Bước 2. Đa đĩa.* Cho $f_1, \dots, f_q$ là các hàm ở gần $0$. Nếu mầm của $f_i$ tại $0$ bằng $0$, thì $f_i = 0$ ở gần $0$. Khi đó $e_i$ là một quan hệ, và các thành phần còn lại của một quan hệ tạo thành một quan hệ của các hàm còn lại. Vậy ta có thể bỏ đi các hàm như thế, và ta giả sử rằng không hàm $f_i$ nào có mầm bằng $0$ tại $0$. Nếu không còn hàm nào, thì không có gì phải chứng minh.

Một phép đổi tọa độ tuyến tính biến các quan hệ thành các quan hệ. Vậy theo @lem:wprp-regular, ta có thể giả sử mọi $f_i$ đều chính quy theo $z_n$. Theo @lem:wprp-good, có một đa đĩa $P = P' \times D$ tốt đối với mọi $f_i$, với $P' \subseteq \mathbb{C}^{n - 1}$. Theo @thm:wprp-preparation, $f_i = u_iW_i$ trên $P$, trong đó $u_i$ không có không điểm và $W_i$ là một đa thức Weierstrass có các hệ số thuộc $\mathcal{O}(P')$. Ánh xạ $(a_i) \mapsto (u_ia_i)$ là một đẳng cấu từ các quan hệ của các $f_i$ đến các quan hệ của các $W_i$ trên $P$. Vậy ta có thể giả sử $f_i = W_i$. Ta đánh số sao cho $W_q$ có bậc lớn nhất, và gọi $k$ là bậc này. Các *quan hệ tầm thường* là

$$ T_i = W_qe_i - W_ie_q \qquad (i = 1, \dots, q - 1) . $$ {#eq:ochr-trivial}

*Bước 3. Phép chia tại một điểm.* Cho $c = (c', c_n) \in P$, và cho $a = (a_1, \dots, a_q)$ là một quan hệ của các $W_i$ tại $c$. Ta viết $R = \mathcal{O}_{n - 1, c'}$. Gọi $k'$ là cấp của không điểm của $W_q(c', \cdot)$ tại $c_n$, với $k' = 0$ nếu $c_n$ không phải là không điểm. Theo @thm:wprp-preparation tại điểm $c$, ta có $W_q = W'W''$, trong đó $W'$ là một đa thức Weierstrass bậc $k'$ theo $z_n - c_n$ trên $R$, và $W''$ là một phần tử khả nghịch của $\mathcal{O}_{n, c}$. Theo @cor:wprp-polynomial-quotient, $W''$ là một đa thức theo $z_n$ trên $R$. Vì $W_q$ và $W'$ là các đa thức monic, $W''$ là đa thức monic bậc $k - k'$.

Với $i < q$, ta chia cho $W'$ (@thm:wprp-division): $a_i = q_iW' + r_i$, trong đó $r_i \in R[z_n]$ có bậc nhỏ hơn $k'$. Vì $W''$ khả nghịch tại $c$, ta lập được

$$ b = a - \sum_{i < q} \frac{q_i}{W''} \, T_i . $$ {#eq:ochr-reduced}

Đây cũng là một quan hệ. Với $i < q$, thành phần thứ $i$ của quan hệ này là $a_i - q_iW_q/W'' = a_i - q_iW' = r_i$. Vậy $b = (r_1, \dots, r_{q - 1}, b_q)$, và

$$ b_qW'' \cdot W' = b_qW_q = -\sum_{i < q} r_iW_i . $$ {#eq:ochr-last}

Vế phải là một đa thức theo $z_n$ có bậc nhiều nhất là $(k' - 1) + k$, và bằng $0$ với $k' = 0$. Theo @cor:wprp-polynomial-quotient, thương $b_qW''$ của phép chia cho $W'$ là một đa thức trong $R[z_n]$, và có bậc nhiều nhất là $k - 1$. Với $i < q$, bậc của $W''r_i$ nhiều nhất là $(k - k') + (k' - 1) = k - 1$. Do đó mọi thành phần của quan hệ $W''b$ là các đa thức theo $z_n$ trên $R$ có bậc nhiều nhất là $k - 1$. Vì $W''$ khả nghịch, ta có

$$ a = \sum_{i < q} \frac{q_i}{W''} \, T_i + \frac{1}{W''} \cdot W''b . $$ {#eq:ochr-decomposition}

@fig:ochr-degree cho thấy các bậc.

*Bước 4. Các quan hệ có bậc nhỏ.* Viết $W_i = \sum_{l = 0}^{k} w_{il}z_n^l$ với $w_{il} \in \mathcal{O}(P')$. Một vectơ có các thành phần $\sum_{j = 0}^{k - 1} x_{ij}z_n^j$ với $x_{ij} \in R$ là một quan hệ của các $W_i$ khi và chỉ khi

$$ \sum_{i = 1}^{q} \; \sum_{j + l = m} w_{il}x_{ij} = 0 \qquad \text{với } m = 0, 1, \dots, 2k - 1 . $$ {#eq:ochr-linear}

Vậy $(x_{ij})$ là một quan hệ giữa $kq$ vectơ trong $\mathcal{O}(P')^{2k}$. Các hệ số $w_{il}$ không phụ thuộc vào $c$. Theo $C(n - 1, 2k)$, hữu hạn quan hệ sinh ra mọi quan hệ này tại mỗi điểm $c'$ của một lân cận mở $Q'$ của $0$ trong $P'$. Chúng cho các quan hệ $B_1, \dots, B_t$ của các $W_i$ trên $Q' \times D$, có các thành phần thuộc $\mathcal{O}(Q')[z_n]$. Tại mỗi $c \in Q' \times D$, quan hệ $W''b$ là một tổ hợp của $B_1, \dots, B_t$. Theo @eq:ochr-decomposition, các quan hệ $T_1, \dots, T_{q - 1}, B_1, \dots, B_t$ sinh ra $\mathcal{R}(W_1, \dots, W_q)$ trên $Q' \times D$. Đây là $C(n, 1)$, và phép quy nạp hoàn tất.

*Tính mạch lạc.* Bó $\mathcal{O}_X^p$ được sinh bởi $e_1, \dots, e_p$. Hữu hạn lát cắt của bó này trên một tập mở $U$ là các vectơ trong $\mathcal{O}(U)^p$. Ta áp dụng kết quả trên cho đa tạp $U$.
:::

::: figure fig:ochr-degree {fig=n15-ochr-degree width=1.0 panels=2}
Bước 3 với $k = 5$ và $k' = 2$. Bên trái: các không điểm của $W_q(c', \cdot)$ trong đĩa $D$. Hai không điểm nằm tại $c_n$ và thuộc về $W'$, ba không điểm còn lại thuộc về $W''$. Bên phải: các cận cho các bậc theo $z_n$.
:::

Sự phân tích $W_q = W'W''$ phụ thuộc vào điểm $c$, và các thương $q_i$ cũng vậy. Các phần tử sinh thì không phụ thuộc vào $c$. Đó là lý do vì sao một danh sách chung dùng được cho mọi điểm.

Trong @ex:ochr-oka, ta lấy $c = (1, 1)$. Quan hệ tầm thường ứng với $W_q = W_2 = w(w - z)$. Ở gần $c$, nhân tử $W' = w - z$ là đa thức Weierstrass, và $W'' = w$ là một phần tử khả nghịch. Vậy $k' = 1$ và $k - k' = 1$.

::: check chk:ochr-oka
1. Trong @ex:ochr-oka, lấy điểm $c = (1, 0)$. Tìm $W'$ và $W''$ đối với $W_q = W_2$. Quan hệ $W''b$ nào ứng với $a = B$?
2. Bước 3 dùng việc $W_q$ có bậc lớn nhất ở chỗ nào?
:::
