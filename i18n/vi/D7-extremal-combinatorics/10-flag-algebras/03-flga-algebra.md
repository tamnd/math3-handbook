---
title: "Đại số và giới hạn"
source: content/D7-extremal-combinatorics/10-flag-algebras/03-flga-algebra.md
source_hash: "8989cb23"
translator: agent
reviewed_by: ""
---

## Tổ hợp tuyến tính modulo quy tắc dây chuyền

Nếu một cờ $F$ đại diện cho mật độ của nó trong một đồ thị rất lớn, thì quy tắc dây chuyền nói rằng $F$ và $\sum_M p(F; M)\, M$ đại diện cho cùng một số. Vì vậy ta quy ước rằng hai biểu thức này bằng nhau.

::: definition def:flga-algebra (Đại số cờ)
Cho $\sigma$ là một kiểu cỡ $k$. Gọi $\mathbb{R}\mathcal{F}^\sigma$ là không gian vectơ thực có cơ sở là tập mọi cờ kiểu $\sigma$ với mọi cỡ, sai khác đẳng cấu. Các phần tử của không gian này là các tổ hợp tuyến tính hữu hạn của các cờ. Gọi $\mathcal{K}^\sigma$ là không gian con sinh bởi mọi phần tử
$$ F - \sum_{M \in \mathcal{F}^\sigma_m} p(F; M)\, M , \qquad F \in \mathcal{F}^\sigma_\ell , \quad k \le \ell \le m . $$ {#eq:flga-relations}
Ta định nghĩa **đại số cờ** của $\sigma$ là không gian thương $\mathcal{A}^\sigma = \mathbb{R}\mathcal{F}^\sigma / \mathcal{K}^\sigma$ với tích song tuyến tính được cho trên các cờ $F_1, F_2$ có cỡ $\ell_1, \ell_2$ bởi
$$ F_1 \cdot F_2 = \sum_{M \in \mathcal{F}^\sigma_m} p(F_1, F_2; M)\, M , \qquad m \ge \ell_1 + \ell_2 - k . $$ {#eq:flga-product}
:::

Ta viết một cờ và lớp của cờ đó trong $\mathcal{A}^\sigma$ bằng cùng một chữ cái. Tích có vẻ phụ thuộc vào $m$ và vào các phần tử đại diện, nên ở đây có điều cần chứng minh.

::: proposition prop:flga-well-defined (Tích được định nghĩa đúng đắn)
Tích trong @def:flga-algebra không phụ thuộc vào $m$ và không phụ thuộc vào các phần tử đại diện. Với tích này, $\mathcal{A}^\sigma$ là một đại số giao hoán và kết hợp, và cờ $1_\sigma$ là phần tử đơn vị của đại số đó.
:::

::: proof
*Cỡ $m$.* Giả sử $\ell_1 + \ell_2 - k \le m \le m'$. Ta thay mỗi $M \in \mathcal{F}^\sigma_m$ trong @eq:flga-product bằng $\sum_{M'} p(M; M')\, M'$ với $M' \in \mathcal{F}^\sigma_{m'}$. Phép thay này cộng vào tổng một phần tử của $\mathcal{K}^\sigma$. Hệ số của $M'$ trở thành $\sum_M p(F_1, F_2; M)\, p(M; M')$, và theo @eq:flga-chain-pairs, hệ số này bằng $p(F_1, F_2; M')$. Do đó các tổng với $m$ và với $m'$ bằng nhau trong $\mathcal{A}^\sigma$.

*Các phần tử đại diện.* Tích là song tuyến tính trên $\mathbb{R}\mathcal{F}^\sigma$ và đối xứng. Do đó chỉ cần chứng minh rằng một phần tử dạng @eq:flga-relations với $F = F_1$ và $m = m_1$, nhân với một cờ $F_2$, cho 0 trong $\mathcal{A}^\sigma$. Lấy $m \ge m_1 + \ell_2 - k$. Với mọi $M \in \mathcal{F}^\sigma_m$, ta cần có
$$ p(F_1, F_2; M) = \sum_{N \in \mathcal{F}^\sigma_{m_1}} p(F_1; N)\, p(N, F_2; M) . $$
Chọn một cặp ngẫu nhiên $(T, S_2)$ gồm hai tập rời nhau các đỉnh không phải đỉnh gốc của $M$, có $m_1 - k$ và $\ell_2 - k$ phần tử, rồi chọn một tập ngẫu nhiên $S_1 \subseteq T$ có $\ell_1 - k$ phần tử. Cặp $(S_1, S_2)$ là một cặp ngẫu nhiên gồm hai tập rời nhau. Vế phải phân loại các cách chọn theo cờ $N$ mà $T$ sinh ra cùng với các đỉnh gốc, còn vế trái thì không.

*Các tính chất của một đại số.* Tích có tính giao hoán, vì $p(F_1, F_2; M) = p(F_2, F_1; M)$. Với tính kết hợp, gọi $p(F_1, F_2, F_3; M)$ là xác suất để ba tập ngẫu nhiên rời nhau gồm các đỉnh không phải đỉnh gốc cho ba cờ đó. Giả sử $M$ có cỡ $m \ge \ell_1 + \ell_2 + \ell_3 - 2k$. Như ở bước trước, tích $(F_1 \cdot F_2) \cdot F_3$ có hệ số
$$ \sum_{N} p(F_1, F_2; N)\, p(N, F_3; M) = p(F_1, F_2, F_3; M) $$
tại $M$, trong đó $N$ chạy trên $\mathcal{F}^\sigma_{\ell_1 + \ell_2 - k}$. Vế phải không phụ thuộc vào thứ tự của ba cờ.

*Phần tử đơn vị.* Tập ứng với $1_\sigma$ là tập rỗng, nên $p(1_\sigma, F; M) = p(F; M)$. Do đó $1_\sigma \cdot F = \sum_M p(F; M)\, M = F$ trong $\mathcal{A}^\sigma$.
:::

Với $F = 1_\sigma$, hệ thức @eq:flga-relations cho ta

$$ 1_\sigma = \sum_{M \in \mathcal{F}^\sigma_m} M \qquad \text{với mọi } m \ge k . $$ {#eq:flga-unit-sum}

Do đó mật độ của mọi cờ cùng một cỡ có tổng bằng 1. Trong lớp mọi đồ thị và với $\sigma = 1$, ta được $e + \bar e = 1_\sigma$. @ex:flga-products cho các tích

$$ e^2 = \alpha_3 + \alpha_5 , \qquad e \bar e = \tfrac12 (\alpha_1 + \alpha_4) , \qquad \bar e^2 = \alpha_0 + \alpha_2 . $$ {#eq:flga-edge-products}

Để kiểm tra, biểu thức $e^2 + 2 e \bar e + \bar e^2$ là tổng của cả sáu cờ cỡ 3, và tổng này bằng $1_\sigma = (e + \bar e)^2$. @fig:flga-product cho thấy một tích lớn hơn.

::: figure fig:flga-product {fig=d7-flga-product width=1}
Tích $\alpha_1 \cdot \alpha_2$ trong lớp các đồ thị không chứa tam giác. Hai cờ chỉ có chung đỉnh gốc, là hình vuông. Trong $\alpha_1$, đỉnh gốc có một đỉnh kề, còn trong $\alpha_2$, cạnh không đi qua đỉnh gốc. Tích là một tổng theo năm cờ cỡ 5. Ba cờ trong số đó có hệ số $\frac16$, và hai cờ có hệ số $\frac13$.
:::

::: example ex:flga-five-terms (Năm số hạng trong hình)
Gọi cạnh của $\alpha_2$ là $xy$, và gọi $z, w$ là các đỉnh khác của $\alpha_1$, với cạnh $rz$. Trong một đồ thị không chứa tam giác, đỉnh $z$ kề với không quá một trong hai đỉnh $x$ và $y$, và đỉnh $w$ cũng vậy. Nếu không phân biệt $x$ với $y$, ta có năm trường hợp: không có cạnh mới; $zx$; $wx$; $zx$ và $wx$; $zx$ và $wy$. Đây là năm cờ $M$ cỡ 5 với $p(\alpha_1, \alpha_2; M) > 0$.

Có $\binom42 = 6$ cách chọn tập $S_2$ cho $\alpha_2$, và $S_1$ là phần còn lại. Tập $S_2$ phải là một cạnh giữa hai đỉnh không kề với $r$. Trong các trường hợp $wx$ và $zx, wx$, cả hai cạnh $xy$ và $xw$ đều có thể được chọn, và mỗi lần phần còn lại đều là $\alpha_1$. Do đó hệ số là $\frac26$. Trong trường hợp $zx, wy$, cạnh $yw$ có thể được chọn cho $\alpha_2$, nhưng phần còn lại là $\{z, x\}$, và tập này sinh ra $\alpha_4$. Do đó hệ số này là $\frac16$, như trong hai trường hợp đầu.
:::

## Giới hạn đồ thị

::: definition def:flga-homomorphism (Đồng cấu dương)
Một **đồng cấu dương** là một ánh xạ tuyến tính $\varphi \colon \mathcal{A}^\sigma \to \mathbb{R}$ thỏa mãn $\varphi(fg) = \varphi(f)\varphi(g)$ với mọi $f, g$, thỏa mãn $\varphi(1_\sigma) = 1$, và thỏa mãn $\varphi(F) \ge 0$ với mọi cờ $F$ kiểu $\sigma$.
:::

Theo @eq:flga-unit-sum, các giá trị $\varphi(M)$ với $M \in \mathcal{F}^\sigma_m$ có tổng bằng 1. Do đó $0 \le \varphi(F) \le 1$ với mọi cờ. Ta có thể xem $\varphi$ như một đồ thị vô hạn lý tưởng, trong đó cờ $F$ có mật độ $\varphi(F)$.

::: proposition prop:flga-limit-homomorphism (Giới hạn là đồng cấu dương)
Cho $G_1, G_2, \dots$ là một dãy các cờ kiểu $\sigma$ có cỡ tiến tới vô cùng.

1. Tồn tại một dãy con dọc theo đó $p(F; G_i)$ hội tụ với mọi cờ $F$ kiểu $\sigma$.
2. Nếu $p(F; G_i)$ hội tụ với mọi cờ $F$ kiểu $\sigma$, thì $\varphi(F) = \lim_{i \to \infty} p(F; G_i)$ xác định một đồng cấu dương $\varphi \colon \mathcal{A}^\sigma \to \mathbb{R}$.
:::

::: proof
*Phần 1.* Với mỗi cỡ, có hữu hạn cờ kiểu $\sigma$, nên mọi cờ tạo thành một danh sách đếm được $F_1, F_2, \dots$. Mọi mật độ đều thuộc $[0, 1]$. Do đó có một dãy con của $(G_i)$ dọc theo đó mật độ của $F_1$ hội tụ. Dãy con này lại có một dãy con dọc theo đó mật độ của $F_2$ cũng hội tụ, và ta tiếp tục theo cách đó. Bây giờ lấy số hạng đầu tiên của dãy con thứ nhất, rồi một số hạng ở sau đó của dãy con thứ hai, rồi một số hạng ở sau nữa của dãy con thứ ba, và cứ thế. Kể từ số hạng thứ $j$ trở đi, dãy đường chéo này là một dãy con của dãy con thứ $j$. Do đó mật độ của mỗi $F_j$ hội tụ dọc theo dãy đường chéo.

*Phần 2.* Các số $\varphi(F)$ mở rộng thành một ánh xạ tuyến tính trên $\mathbb{R}\mathcal{F}^\sigma$. Lấy một trong các phần tử trong @eq:flga-relations. Theo @lem:flga-chain, ta có $p(F; G_i) = \sum_M p(F; M)\, p(M; G_i)$ ngay khi $G_i$ có ít nhất $m$ đỉnh. Tổng này hữu hạn, nên ta có thể chuyển qua giới hạn, và ánh xạ $\varphi$ bằng 0 trên phần tử này. Do đó $\varphi$ bằng 0 trên $\mathcal{K}^\sigma$, và $\varphi$ cho một ánh xạ tuyến tính trên $\mathcal{A}^\sigma$.

Cho $F_1, F_2$ là các cờ có cỡ $\ell_1, \ell_2$, gọi $k$ là cỡ của $\sigma$, và đặt $m = \ell_1 + \ell_2 - k$. Theo @lem:flga-product, hai số $p(F_1; G_i)\, p(F_2; G_i)$ và $p(F_1, F_2; G_i)$ có cùng giới hạn. Giới hạn thứ nhất là $\varphi(F_1) \varphi(F_2)$. Theo @eq:flga-chain-pairs, giới hạn thứ hai là $\sum_M p(F_1, F_2; M)\, \varphi(M) = \varphi(F_1 \cdot F_2)$. Vì cả hai vế đều song tuyến tính, đẳng thức $\varphi(fg) = \varphi(f)\varphi(g)$ đúng với mọi $f, g$. Cuối cùng, ta có $p(1_\sigma; G_i) = 1$ với mọi $i$, và mọi mật độ đều lớn hơn hoặc bằng 0.
:::

Ta gọi $\varphi$ là *giới hạn* của dãy. Điều ngược lại cũng đúng: mọi đồng cấu dương $\mathcal{A}^\sigma \to \mathbb{R}$ đều là giới hạn của một dãy các cờ kiểu $\sigma$ [@razborov2007]. Kết quả này được phát biểu mà không chứng minh, và ta không dùng đến kết quả này.

::: example ex:flga-blowup-limit (Giới hạn của đồ thị thổi phồng)
Cho $H$ là một đồ thị không chứa tam giác trên $[h]$, và gọi $G_t = H(t)$ là đồ thị thổi phồng với các phần có $t$ đỉnh (@def:esst-blowup). Chọn $\ell$ đỉnh ngẫu nhiên của $G_t$. Khi $t \to \infty$, phân phối đồng thời của các phần chứa các đỉnh này tiến tới phân phối của các phần tử ngẫu nhiên độc lập, phân phối đều $x_1, \dots, x_\ell$ của $[h]$, vì $\ell$ đỉnh ngẫu nhiên độc lập, phân phối đều thì đôi một khác nhau với xác suất tiến tới 1. Do đó mọi mật độ đều hội tụ, và $\varphi(F)$ là xác suất để đồ thị với $i \sim j$ khi $x_i x_j \in E(H)$ đẳng cấu với $F$.

Lấy $H$ là ngũ giác $C_5$, và lấy $F = C_5$. Mẫu là một ngũ giác chỉ khi năm phần tử đó đôi một khác nhau. (Hai đỉnh trong cùng một phần có cùng các đỉnh kề, còn trong một ngũ giác thì không có hai đỉnh nào như vậy.) Do đó
$$ \varphi(C_5) = \frac{5!}{5^5} = \frac{24}{625} = 0.0384 . $$ {#eq:flga-pentagon-density}
:::

Với một kiểu có $k \ge 1$ đỉnh, cần cẩn thận hơn. Một đồ thị $G_i$ có thể không chứa bản sao nào của $\sigma$, và khi đó không có cờ kiểu $\sigma$ nào có đồ thị là $G_i$. Vì vậy ta không bao giờ bắt đầu với một giới hạn trên $\mathcal{A}^\sigma$. Ta bắt đầu với một giới hạn $\varphi$ trên $\mathcal{A}^\emptyset$, và với mọi dãy đồ thị, giới hạn này tồn tại trên một dãy con. Mục tiếp theo đưa các phần tử của $\mathcal{A}^\sigma$ xuống $\mathcal{A}^\emptyset$, và các đỉnh gốc ngẫu nhiên không sinh ra $\sigma$ sẽ được tính là 0.

::: check chk:flga-algebra
1. Viết $e$ thành một tổ hợp của các cờ $\alpha_0, \dots, \alpha_5$ trong lớp mọi đồ thị.
2. Cho $\varphi$ là một đồng cấu dương trên $\mathcal{A}^1$ với $\varphi(e) = \frac13$. Các giá trị $\varphi(\bar e)$ và $\varphi(\alpha_3 + \alpha_5)$ bằng bao nhiêu?
3. Trong @ex:flga-blowup-limit, lấy $H = K_2$. Tìm $\varphi(F)$ cho bốn đồ thị trên ba đỉnh.
:::
