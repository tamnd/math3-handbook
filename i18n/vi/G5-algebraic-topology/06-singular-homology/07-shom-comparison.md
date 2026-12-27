---
title: "So sánh đơn hình và kỳ dị"
source: content/G5-algebraic-topology/06-singular-homology/07-shom-comparison.md
source_hash: "2dcd353e"
translator: agent
reviewed_by: ""
---

Bây giờ ta có hai lý thuyết đồng điều. Đồng điều đơn hình là hữu hạn và tính được, nhưng nó phụ thuộc vào một phức Delta. Đồng điều kỳ dị chỉ phụ thuộc vào không gian, nhưng các xích của nó không đếm được. Mục này ánh xạ lý thuyết thứ nhất vào lý thuyết thứ hai, phát biểu rằng ánh xạ đó là một đẳng cấu, và rút ra các hệ quả: các số Betti và đặc trưng Euler là các bất biến của không gian.

## Ánh xạ so sánh

Cho $X$ là một phức Delta với không gian $|X|$. Mỗi đơn hình $n$ chiều $x$ có ánh xạ đặc trưng $\sigma_x \colon \Delta^n \to |X|$, một đơn hình kỳ dị của $|X|$. Định nghĩa $\theta \colon C^\Delta_n(X) \to C_n(|X|)$ trên cơ sở bởi $\theta(x) = \sigma_x$.

::: lemma lem:shom-comparison-chain-map (Ánh xạ so sánh là một ánh xạ xích) {lean="none: phát biểu dùng không gian của một phức Delta, mà thư viện này chưa định nghĩa"}
Với mỗi đơn hình $n$ chiều $x$ và mỗi $i$, $\sigma_x \circ \delta_i = \sigma_{d_i x}$. Do đó $\theta$ là một ánh xạ xích, và nó cảm sinh các đồng cấu $\theta_* \colon H^\Delta_n(X) \to H_n(|X|)$.
:::

::: proof
Với $t \in \Delta^{n-1}$, quan hệ của @def:shom-delta-complex cho $\sigma_x(\delta_i t) = [x, \delta_i t] = [d_i x, t] = \sigma_{d_i x}(t)$. Do đó
$$ \partial \theta(x) = \sum_i (-1)^i \sigma_x \circ \delta_i = \sum_i (-1)^i \sigma_{d_i x} = \theta(\partial x) , $$
và @prop:shom-chain-map-homology cho $\theta_*$.
:::

::: theorem thm:shom-simplicial-singular (Đồng điều đơn hình và đồng điều kỳ dị trùng nhau) {lean="none: phát biểu dùng không gian của một phức Delta, mà thư viện này chưa định nghĩa"}
Với mỗi phức Delta $X$ và mỗi $n$, ánh xạ $\theta_* \colon H^\Delta_n(X) \to H_n(|X|)$ là một đẳng cấu.
:::

Mục 7.3 chứng minh định lý này. Chứng minh cần dãy khớp dài của một cặp và phép cắt bỏ, chúng so sánh đồng điều của $|X|$ với đồng điều của các khung của nó. Trường hợp đầu tiên của nó đã thấy được ngay bây giờ. Với $n = 0$, các đỉnh của $X$ được nối bởi một dãy cạnh có cùng lớp trong $H^\Delta_0(X)$, và các lớp này là các thành phần liên thông đường của $|X|$. Do đó $H^\Delta_0(X) \cong H_0(|X|)$ theo @thm:shom-h0. Với $n = 1$ và $X$ liên thông, @thm:shom-hurewicz và @prop:cw-presentation cho $H_1(|X|)$ từ khung $2$ chiều, và dạng chuẩn Smith cho cùng nhóm đó từ các biên đơn hình.

## Các hệ quả

Nhờ định lý này, ta có thể đọc đồng điều kỳ dị từ một cấu trúc phức Delta bất kỳ. Từ @ex:shom-tetrahedron, @prop:shom-torus, @prop:shom-rp2 và @prop:shom-klein,
$$ H_n(S^2) \cong \mathbb{Z}, 0, \mathbb{Z} , \qquad H_n(T^2) \cong \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z} , $$
$$ H_n(\mathbb{R}P^2) \cong \mathbb{Z}, \mathbb{Z}/2, 0 , \qquad H_n(K) \cong \mathbb{Z}, \mathbb{Z} \oplus \mathbb{Z}/2, 0 $$
với $n = 0, 1, 2$, và $H_n = 0$ với $n \ge 3$. Nói riêng, $S^2$ không co rút được, vì $H_2(S^2) \ne 0$, và $S^2$, $T^2$, $\mathbb{R}P^2$ và $K$ có bốn kiểu đồng luân khác nhau. Chương 3 đã tìm ra điều này từ $\pi_1$, nhưng ở đây các nhóm là abel và đến từ các ma trận.

Thêm ba hệ quả nữa suy ra ngay. Thứ nhất, hai phức Delta có không gian đồng phôi thì có đồng điều đơn hình đẳng cấu, vì cả hai đều là đồng điều kỳ dị của không gian đó. Mặt xuyến $7$ đỉnh của @fig:shom-snf và mặt xuyến với một đỉnh cho cùng các nhóm, như chương trình đã tìm ra. Thứ hai, nếu $X$ không có đơn hình nào có số chiều lớn hơn $d$, thì $H_n(|X|) = 0$ với $n > d$, vì $C^\Delta_n(X) = 0$. Thứ ba, nếu $X$ hữu hạn, mọi nhóm $H_n(|X|)$ đều hữu hạn sinh. Định nghĩa của đồng điều kỳ dị không cho thấy điều nào trong các sự kiện này.

## Các số Betti

::: definition def:shom-betti (Số Betti)
Cho $X$ là một không gian có các nhóm đồng điều hữu hạn sinh. **Số Betti của một không gian** $X$ ở bậc $n$ là hạng $b_n(X)$ của $H_n(X)$ (@def:fab-rank). Các nhân tử bất biến của nhóm con xoắn của $H_n(X)$ là các hệ số xoắn của nó.
:::

::: lean def:shom-betti
:::

Theo @thm:fab-structure, $H_n(X) \cong \mathbb{Z}^{b_n(X)} \oplus \mathbb{Z}/d_1 \oplus \cdots \oplus \mathbb{Z}/d_k$, với các hệ số xoắn $d_1 \mid d_2 \mid \cdots \mid d_k$ lớn hơn $1$. Các số này xác định nhóm. Số Betti $b_n$ cũng là số chiều của không gian vectơ $H_n(X) \otimes \mathbb{Q}$, và @thm:shom-snf-homology cho $b_n = c_n - r_n - r_{n+1}$ với một phức hữu hạn.

::: proposition prop:shom-euler (Đặc trưng Euler) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $C$ là một phức xích với $C_n = \mathbb{Z}^{c_n}$, và $c_n = 0$ với $n < 0$ và $n > N$. Khi đó
$$ \sum_{n=0}^{N} (-1)^n c_n = \sum_{n=0}^{N} (-1)^n \operatorname{rank} H_n(C) . $$
:::

::: proof
Theo @thm:shom-snf-homology, $\operatorname{rank} H_n(C) = c_n - r_n - r_{n+1}$, với $r_0 = r_{N+1} = 0$. Trong tổng đan dấu của $r_n + r_{n+1}$, mỗi $r_n$ với $1 \le n \le N$ xuất hiện hai lần, với các dấu $(-1)^n$ và $(-1)^{n-1}$. Do đó nó triệt tiêu, và tổng của $(-1)^n (r_n + r_{n+1})$ bằng $0$.
:::

Với một phức Delta hữu hạn $X$, số $\chi(X) = \sum_n (-1)^n c_n$, với $c_n$ là số đơn hình $n$ chiều, là đặc trưng Euler. Theo @prop:shom-euler và @thm:shom-simplicial-singular,
$$ \chi(X) = \sum_n (-1)^n b_n(|X|) , $$ {#eq:shom-euler}
và số này chỉ phụ thuộc vào không gian $|X|$. Đây là lý do của phép đếm Euler trong @sec:shom-examples. Mỗi phép tam giác phân của mặt cầu có $V - E + F = b_0 - b_1 + b_2 = 1 - 0 + 1 = 2$. Mỗi phép tam giác phân của mặt xuyến có $V - E + F = 1 - 2 + 1 = 0$. Điều tương tự đúng với mỗi phức CW hữu hạn có $c_n$ ô $n$ chiều, và Chương 8 chứng minh điều đó bằng đồng điều ô. Với một từ của một đa giác, @eq:shom-euler giải thích số $\chi(w)$ của Chương 5.

## Các mặt

Đặc trưng Euler cho $b_2$ của mỗi mặt đóng. Đặt một đỉnh mới ở tâm của đa giác của $M_g$, đa giác có $4 g$ cạnh, và nối nó với các góc. Việc này cắt đa giác thành $4 g$ tam giác, và khi đặt tâm ở cuối trong mỗi tam giác, ta được một phức Delta. Nó có $2$ đỉnh, $2 g + 4 g$ cạnh và $4 g$ tam giác, nên $\chi = 2 - 2 g$. Với $b_0 = 1$ và $b_1 = 2 g$ từ @cor:shom-h1-examples, @eq:shom-euler cho $b_2(M_g) = 1$. Tương tự, đa giác của $N_h$ cho $\chi = 2 - 3 h + 2 h = 2 - h$, và với $b_1(N_h) = h - 1$ ta được $b_2(N_h) = 0$. Vì $H_2$ của một phức $2$ chiều là nhóm các chu trình $2$ chiều, một nhóm con của một nhóm tự do, nên nó không có xoắn.

| Không gian | $b_0$ | $b_1$ | $b_2$ | Xoắn của $H_1$ | $\chi$ |
| --- | --- | --- | --- | --- | --- |
| điểm | $1$ | $0$ | $0$ | không có | $1$ |
| $S^1$ | $1$ | $1$ | $0$ | không có | $0$ |
| $S^2$ | $1$ | $0$ | $1$ | không có | $2$ |
| $T^2$ | $1$ | $2$ | $1$ | không có | $0$ |
| $M_g$ | $1$ | $2 g$ | $1$ | không có | $2 - 2 g$ |
| $\mathbb{R}P^2$ | $1$ | $0$ | $0$ | $\mathbb{Z}/2$ | $1$ |
| $K$ | $1$ | $1$ | $0$ | $\mathbb{Z}/2$ | $0$ |
| $N_h$ | $1$ | $h - 1$ | $0$ | $\mathbb{Z}/2$ | $2 - h$ |

Các mặt định hướng được có $b_2 = 1$ và không có xoắn. Các mặt còn lại có $b_2 = 0$ và xoắn $\mathbb{Z}/2$. Mặt xuyến và chai Klein có cùng đặc trưng Euler nhưng khác nhau cả ở $b_1$ lẫn ở xoắn. Poincaré đã dùng đúng các số này, các số Betti và các hệ số xoắn, làm các bất biến của một không gian. Về sau Noether nhận ra rằng chúng là các bất biến của một đối tượng duy nhất, nhóm $H_n$, và sự chuyển từ các số sang các nhóm chính là sự thay đổi cách nhìn của chương này.

Các số Betti trên một trường khác với các số Betti trên $\mathbb{Z}$ khi có xoắn. Trên $\mathbb{Z}/2$, mặt phẳng xạ ảnh có các ma trận biên của @prop:shom-rp2 rút gọn theo modulo $2$, và hạng của $\partial_2$ giảm từ $2$ xuống $1$. Do đó nó có các số Betti $1, 1, 1$ theo modulo $2$, với tổng đan dấu bằng $1$, cùng một $\chi$. Chương 9 làm điều này chính xác bằng đồng điều với hệ số.

::: check chk:shom-comparison
1. Một đồ thị hữu hạn có $V$ đỉnh, $E$ cạnh và $k$ thành phần thì có các số Betti nào?
2. Một phức Delta có $c = (1, 3, 2)$ và $b_1 = 1$. Hỏi $b_2$ bằng bao nhiêu?
3. Hãy chứng tỏ từ bảng rằng không có hai không gian nào trong $S^2$, $T^2$, $\mathbb{R}P^2$ và $K$ có cùng đồng điều.
:::
