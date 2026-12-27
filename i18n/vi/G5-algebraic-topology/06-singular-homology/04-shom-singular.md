---
title: "Đồng điều kỳ dị"
source: content/G5-algebraic-topology/06-singular-homology/04-shom-singular.md
source_hash: "9ecc200a"
translator: agent
reviewed_by: ""
---

Đồng điều đơn hình cần một cách cắt không gian thành các đơn hình, và không rõ hai cách cắt có cho cùng các nhóm hay không. Đồng điều kỳ dị lấy cùng một lúc mọi ánh xạ từ các đơn hình vào không gian. Nó không cần một sự lựa chọn nào, nên ngay từ đầu nó là một bất biến của không gian, và các ánh xạ liên tục tác động lên nó. Cái giá phải trả là kích thước: các nhóm xích là tự do trên các tập không đếm được, và ta không thể tính toán trực tiếp với chúng.

## Xích kỳ dị

::: definition def:shom-singular (Đồng điều kỳ dị)
Cho $X$ là một không gian. Một **đơn hình kỳ dị** $n$ chiều trong $X$ là một ánh xạ $\sigma \colon \Delta^n \to X$. Nhóm abel tự do $C_n(X)$ với các đơn hình kỳ dị $n$ chiều làm cơ sở là nhóm các **xích kỳ dị** bậc $n$. Biên của một đơn hình kỳ dị là
$$ \partial \sigma = \sum_{i=0}^{n} (-1)^i \, \sigma \circ \delta_i , $$ {#eq:shom-singular-boundary}
được mở rộng lên các xích theo tính tuyến tính, và $C_n(X) = 0$ khi $n < 0$. **Đồng điều kỳ dị** của $X$ là $H_n(X) = H_n(C(X))$.
:::

::: lean def:shom-singular
:::

Ở đây một ánh xạ là một hàm liên tục, như trong Chương 1. Đơn hình kỳ dị không cần là đơn ánh: một ánh xạ hằng $\Delta^n \to X$ là một đơn hình kỳ dị. Các tập $X_n$ gồm các đơn hình kỳ dị $n$ chiều, với $d_i \sigma = \sigma \circ \delta_i$, thỏa mãn @eq:shom-delta-identity. Thật vậy, với $i < j$, @eq:shom-face-identity cho
$$ d_i d_j \sigma = \sigma \circ \delta_j \circ \delta_i = \sigma \circ \delta_i \circ \delta_{j-1} = d_{j-1} d_i \sigma . $$
Vậy @prop:shom-dd cho $\partial \partial = 0$, và $C(X)$ là một phức xích.

Một đơn hình kỳ dị $1$ chiều là một đường đi. Ta đồng nhất $\Delta^1$ với $I = [0, 1]$ qua $(1 - s, s) \leftrightarrow s$. Khi đó $\delta_0$ gửi điểm $\Delta^0$ tới $e_1 = 1$ và $\delta_1$ gửi nó tới $e_0 = 0$. Vậy một đường đi $f$ từ $x$ tới $y$ có biên $\partial f = y - x$, trong đó ta viết một điểm thay cho đơn hình kỳ dị $0$ chiều nhận giá trị đó. Một vòng là một chu trình $1$ chiều. Một đơn hình kỳ dị $2$ chiều $\tau$ có ba cạnh $\tau \circ \delta_0$, $\tau \circ \delta_1$ và $\tau \circ \delta_2$, là các đường đi từ $\tau(e_1)$ tới $\tau(e_2)$, từ $\tau(e_0)$ tới $\tau(e_2)$ và từ $\tau(e_0)$ tới $\tau(e_1)$.

## Ánh xạ cảm sinh

Cho $f \colon X \to Y$ là một ánh xạ. Nó gửi mỗi đơn hình kỳ dị $\sigma$ trong $X$ tới đơn hình kỳ dị $f \circ \sigma$ trong $Y$. Mở rộng điều này theo tính tuyến tính thành $f_\sharp \colon C_n(X) \to C_n(Y)$.

::: lemma lem:shom-functor (Ánh xạ tác động lên đồng điều)
Ánh xạ $f_\sharp$ là một ánh xạ xích. Vậy $f$ cảm sinh các đồng cấu $f_* \colon H_n(X) \to H_n(Y)$. Với các ánh xạ $f \colon X \to Y$ và $g \colon Y \to Z$, ta có $(g \circ f)_* = g_* \circ f_*$, và $(\mathrm{id}_X)_* = \mathrm{id}$.
:::

::: proof
Với một đơn hình kỳ dị $\sigma$,
$$ \partial f_\sharp \sigma = \sum_i (-1)^i f \circ \sigma \circ \delta_i = f_\sharp \partial \sigma . $$
Vậy $f_\sharp$ là một ánh xạ xích, và @prop:shom-chain-map-homology cho $f_*$. Ngoài ra $(g \circ f)_\sharp = g_\sharp \circ f_\sharp$ và $(\mathrm{id}_X)_\sharp = \mathrm{id}$ đúng trên mỗi đơn hình, do đó đúng trên các xích, và chúng chuyển xuống đồng điều theo @prop:shom-chain-map-homology.
:::

::: lean lem:shom-functor
:::

Vậy các không gian đồng phôi có các nhóm đồng điều đẳng cấu: nếu $f$ có ánh xạ ngược $g$ thì $g_* f_* = \mathrm{id}$ và $f_* g_* = \mathrm{id}$. Trong ngôn ngữ phạm trù, $H_n$ là một hàm tử từ các không gian tới các nhóm abel, cũng như $\pi_1$ là một hàm tử từ các không gian có điểm gốc tới các nhóm (@def:fgrp-induced).

## Các thành phần liên thông đường

Ảnh của một đơn hình kỳ dị là liên thông đường, vì $\Delta^n$ lồi. Vậy nó nằm trong một thành phần liên thông đường của $X$ (@def:tcon-path-component). Điều này tách phức xích thành tổng trực tiếp.

::: lemma lem:shom-components (Đồng điều tách theo các thành phần liên thông đường) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $X_\alpha$ là các thành phần liên thông đường của $X$, và $i_\alpha \colon X_\alpha \to X$ là các phép bao hàm. Khi đó các ánh xạ $(i_\alpha)_*$ cho một đẳng cấu
$$ \bigoplus_\alpha H_n(X_\alpha) \cong H_n(X) . $$
:::

::: proof
Mỗi đơn hình kỳ dị trong $X$ nằm trong đúng một $X_\alpha$, nên $C_n(X) = \bigoplus_\alpha C_n(X_\alpha)$. Biên của một đơn hình trong $X_\alpha$ là một xích trong $X_\alpha$, nên $\partial$ bảo toàn phép tách này. Các chu trình và các biên tách theo cùng cách đó, và thương của chúng cũng vậy.
:::

::: theorem thm:shom-h0 (Đồng điều ở bậc không)
Với mỗi không gian $X$, $H_0(X)$ là nhóm abel tự do có một phần tử cơ sở cho mỗi thành phần liên thông đường của $X$. Hai điểm có cùng lớp trong $H_0(X)$ khi và chỉ khi chúng nằm trong cùng một thành phần liên thông đường.
:::

::: proof
Theo @lem:shom-components, ta có thể giả sử $X$ liên thông đường và khác rỗng. Mỗi xích $0$ chiều là một chu trình, vì $C_{-1}(X) = 0$. Định nghĩa $\varepsilon \colon C_0(X) \to \mathbb{Z}$ bởi $\varepsilon(\sum_x m_x x) = \sum_x m_x$. Nó là toàn ánh. Với một đường đi $f$, ta được $\varepsilon(\partial f) = \varepsilon(y - x) = 0$, nên $B_0(X) \subseteq \ker \varepsilon$.

Cố định một điểm $x_0$. Với mỗi điểm $x$, chọn một đường đi $\gamma_x$ từ $x_0$ tới $x$. Một xích $c = \sum_x m_x x$ trong $\ker \varepsilon$ có dạng
$$ c = \sum_x m_x x - \Big( \sum_x m_x \Big) x_0 = \sum_x m_x (x - x_0) = \partial \Big( \sum_x m_x \gamma_x \Big) . $$
Vậy $\ker \varepsilon = B_0(X)$, và $\varepsilon$ cảm sinh một đẳng cấu $H_0(X) \cong \mathbb{Z}$, gửi lớp của mỗi điểm tới $1$.
:::

::: lean thm:shom-h0
:::

Chẳng hạn, một tập ba điểm với tôpô rời rạc có ba thành phần liên thông đường, nên $H_0 \cong \mathbb{Z}^3$. Đường cong sin của nhà tôpô trong G1 liên thông nhưng có hai thành phần liên thông đường, nên $H_0 \cong \mathbb{Z}^2$. Đồng điều nhìn thấy các thành phần liên thông đường, không phải các thành phần liên thông.

## Đồng điều của một điểm

::: theorem thm:shom-point (Đồng điều của một điểm)
Với một không gian một điểm $P$, $H_0(P) \cong \mathbb{Z}$ và $H_n(P) = 0$ khi $n \ne 0$.
:::

::: proof
Ở mỗi bậc $n \ge 0$ có đúng một đơn hình kỳ dị, là ánh xạ hằng $\sigma_n$. Vậy $C_n(P) = \mathbb{Z} \sigma_n$. Mỗi mặt của $\sigma_n$ là $\sigma_{n-1}$, nên
$$ \partial \sigma_n = \sum_{i=0}^{n} (-1)^i \sigma_{n-1} = \begin{cases} \sigma_{n-1} & n \ge 2 \text{ even} , \\ 0 & n \text{ odd} . \end{cases} $$
Phức này là
$$ \cdots \xrightarrow{\ 1\ } \mathbb{Z} \xrightarrow{\ 0\ } \mathbb{Z} \xrightarrow{\ 1\ } \mathbb{Z} \xrightarrow{\ 0\ } \mathbb{Z} \to 0 , $$
với $\partial_1 = 0$, $\partial_2 = 1$, $\partial_3 = 0$, và cứ thế. Với $n$ lẻ, ta được $\ker \partial_n = \mathbb{Z}$ và $\operatorname{im} \partial_{n+1} = \mathbb{Z}$, nên $H_n = 0$. Với $n \ge 2$ chẵn, ta được $\ker \partial_n = 0$. Ở bậc $0$, $\ker \partial_0 = \mathbb{Z}$ và $\operatorname{im} \partial_1 = 0$, nên $H_0 = \mathbb{Z}$.
:::

::: lean thm:shom-point
:::

## Đồng điều rút gọn

Nhóm $\mathbb{Z}$ ở bậc $0$ của một điểm gây phiền: một không gian có đồng điều tầm thường ở mọi bậc chỉ khi nó rỗng. Đồng điều rút gọn loại bỏ nhóm này.

::: definition def:shom-reduced (Đồng điều rút gọn) {lean="none: Mathlib có đồng điều kỳ dị, nhưng không có đồng điều rút gọn"}
Cho $X$ là một không gian khác rỗng. Phức xích tăng cường $\tilde{C}(X)$ trùng với $C(X)$ ở mỗi bậc $n \ne -1$, và nó có $\tilde{C}_{-1}(X) = \mathbb{Z}$, với ánh xạ tăng cường $\varepsilon \colon C_0(X) \to \mathbb{Z}$, $\varepsilon(\sum m_x x) = \sum m_x$, làm $\partial_0$. Đồng điều của nó là **đồng điều rút gọn** $\tilde{H}_n(X)$ của $X$.
:::

Phức này là một phức xích, vì $\varepsilon \partial_1 = 0$ theo chứng minh của @thm:shom-h0. Nó chỉ khác $C(X)$ ở các bậc $0$ và $-1$. Vậy $\tilde{H}_n(X) = H_n(X)$ khi $n \ge 1$, và $\tilde{H}_0(X) = \ker \varepsilon / B_0(X)$. Ánh xạ $\varepsilon$ là toàn ánh, nên $\tilde{H}_{-1}(X) = 0$. Dãy $0 \to \tilde{H}_0(X) \to H_0(X) \to \mathbb{Z} \to 0$ là khớp, và nó chẻ ra vì $\mathbb{Z}$ là nhóm tự do: lớp của một điểm được ánh xạ tới $1$. Vậy
$$ H_0(X) \cong \tilde{H}_0(X) \oplus \mathbb{Z} . $$
Theo @thm:shom-h0, $\tilde{H}_0(X)$ là nhóm tự do có hạng nhỏ hơn số thành phần liên thông đường một đơn vị. Theo @thm:shom-point, $\tilde{H}_n(P) = 0$ với mọi $n$. Một ánh xạ $f \colon X \to Y$ thỏa mãn $\varepsilon \circ f_\sharp = \varepsilon$, nên nó cũng cảm sinh các ánh xạ trên đồng điều rút gọn.

## Tập đơn hình kỳ dị

Các tập $X_n$ gồm các đơn hình kỳ dị cùng với các ánh xạ mặt $d_i$ tạo thành một phức Delta $S(X)$. Chúng mang nhiều cấu trúc hơn thế. Ánh xạ $s_i \colon \Delta^{n+1} \to \Delta^n$ cộng các tọa độ ở các vị trí $i$ và $i + 1$ cho các ánh xạ suy biến $\sigma \mapsto \sigma \circ s_i$ từ $X_n$ tới $X_{n+1}$. Các tập cùng với các ánh xạ mặt và các ánh xạ suy biến thỏa mãn các đồng nhất thức của những ánh xạ này tạo thành một tập đơn hình, và $S(X)$ là tập đơn hình kỳ dị của $X$. F6 nghiên cứu các tập đơn hình như các hàm tử trên một phạm trù các tập hữu hạn có thứ tự.

Không gian $|S(X)|$ của phức Delta $S(X)$ có một đơn hình $n$ chiều cho mỗi ánh xạ $\Delta^n \to X$. Chính các ánh xạ $\sigma$ xác định một ánh xạ $|S(X)| \to X$, $[\sigma, t] \mapsto \sigma(t)$. Ta có thể chứng minh rằng nó cảm sinh các đẳng cấu trên mọi nhóm đồng luân, nên mỗi không gian, sai khác những ánh xạ như vậy, là không gian của một phức Delta.

Một cây cầu thứ hai giữa các không gian và các phức là thần kinh của một phủ mở. Cho $\mathcal{U}$ là một phủ mở của $X$. Thần kinh của nó là phức đơn hình trên tập $\mathcal{U}$ có các đơn hình là các họ hữu hạn khác rỗng có một điểm chung. Chẳng hạn, phủ $S^1$ bởi ba cung mở sao cho mỗi cặp cung gặp nhau nhưng cả ba không có điểm chung. Thần kinh là biên của một tam giác, tức là một đường tròn. Cho phủ là hữu hạn, và cho $X$ là paracompact, chẳng hạn một không gian mêtric. Khi mọi giao hữu hạn khác rỗng của các tập trong phủ đều co rút được, không gian của thần kinh có cùng kiểu đồng luân với $X$. Đây là định lý thần kinh, mà ta trích dẫn [@hatcher2002, Corollary 4G.3]. F6 quay lại với thần kinh của các phạm trù.

::: check chk:shom-singular
1. Cho $\sigma \colon \Delta^2 \to X$ là ánh xạ hằng với giá trị $x$. Hãy tính $\partial \sigma$.
2. $H_0$ của không gian con $\{ 0 \} \cup [1, 2] \cup \{ 1/n : n \ge 2 \}$ của $\mathbb{R}$ là gì? Hãy cho hạng của nó dưới dạng một bản số.
3. Cho $X$ là hợp của hai đường tròn rời nhau. $\tilde{H}_0(X)$ là gì?
:::
