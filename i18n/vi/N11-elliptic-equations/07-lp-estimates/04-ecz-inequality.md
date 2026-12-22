---
title: "Bất đẳng thức Calderón-Zygmund"
source: content/N11-elliptic-equations/07-lp-estimates/04-ecz-inequality.md
source_hash: "d0c4cdcd"
translator: agent
reviewed_by: ""
---

## Giữa một và hai

Ta có một cận yếu cho $p = 1$ và một cận cho $p = 2$. Từ đó ta được mọi số mũ nằm giữa. Ý tưởng là cắt thêm một lần nữa: ở mỗi mức $t$, các giá trị lớn của $f$ được giao cho $p = 1$ và các giá trị nhỏ cho $p = 2$.

::: lemma lem:ecz-interpolation (Nội suy từ một cận yếu)
Cho $S$ là một ánh xạ tuyến tính từ $L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$ vào $L^2(\mathbb{R}^n)$ với
$$ \big| \{ |Sf| > t \} \big| \le \frac{C_1}{t} \lVert f \rVert_1 , \qquad \lVert Sf \rVert_2 \le C_2 \lVert f \rVert_2 \qquad \text{với mọi } f \text{ và } t > 0 . $$
Cho $1 < p < 2$. Khi đó
$$ \lVert Sf \rVert_p^p \le \Big( \frac{2 C_1 \, p}{p - 1} + \frac{4 C_2^2 \, p}{2 - p} \Big) \lVert f \rVert_p^p \qquad \text{với mọi } f \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n) . $$ {#eq:ecz-interpolation}
:::

::: proof
Với $t > 0$, viết $f = f_1 + f_2$ với $f_1 = f$ ở nơi mà $|f| > t$ và $f_1 = 0$ ở nơi khác. Cả hai phần thuộc $L^1 \cap L^2$. Ở nơi mà $|Sf| > t$, một trong hai đại lượng $|S f_1|$ và $|S f_2|$ lớn hơn $\frac t2$. Vậy
$$ \big| \{ |Sf| > t \} \big| \le \frac{2 C_1}{t} \int_{\{ |f| > t \}} |f| \, dx + \frac{4 C_2^2}{t^2} \int_{\{ |f| \le t \}} f^2 \, dx . $$
Nhân với $p t^{p-1}$ và lấy tích phân trên $t > 0$. Theo @prop:fub-layer-cake cho $|Sf|^p$ và một phép đổi biến, vế trái trở thành $\lVert Sf \rVert_p^p$. Ở vế phải, đổi thứ tự các tích phân:
$$ \lVert Sf \rVert_p^p \le 2 C_1 p \int |f| \int_0^{|f(x)|} t^{p-2} \, dt \, dx + 4 C_2^2 \, p \int f^2 \int_{|f(x)|}^\infty t^{p-3} \, dt \, dx . $$
Các tích phân bên trong là $\frac{|f|^{p-1}}{p-1}$ và $\frac{|f|^{p-2}}{2-p}$, vì $1 < p < 2$.
:::

Hai tích phân cho thấy vì sao phải loại các đầu mút. Tại $p = 1$, tích phân thứ nhất phân kỳ ở $t = 0$. Tại $p = 2$, tích phân thứ hai phân kỳ ở vô cực, dù ở đó cận vẫn đúng.

## Phía bên kia của số hai

Với $p > 2$ ta dùng đối ngẫu. Có thể chuyển toán tử $T$ từ thừa số này sang thừa số kia của một tích phân. Vậy từ một cận trong $L^{p'}$ ta được một cận trong $L^p$ với cùng hằng số. @fig:ecz-interpolation cho thấy toàn bộ con đường.

::: figure fig:ecz-interpolation {fig=n11-ecz-interpolation width=0.85}
Con đường qua các số mũ trên trục $\frac1p$. Điểm $\frac1p = \frac12$ là định lý Plancherel, còn $\frac1p = 1$ chỉ có cận yếu (vòng tròn rỗng). Nội suy cho ta khoảng mở nằm giữa hai điểm này. Phép đối xứng $\frac1p \mapsto 1 - \frac1p$ là đối ngẫu. Tại $\frac1p = 0$ không có cận nào.
:::

::: theorem thm:ecz-inequality (Bất đẳng thức Calderón-Zygmund)
Cho $1 < p < \infty$. Tồn tại một hằng số $C$ chỉ phụ thuộc vào $n$ và $p$ với
$$ \lVert Tf \rVert_p \le C \lVert f \rVert_p \qquad \text{với mọi } f \in L^p(\mathbb{R}^n) \cap L^2(\mathbb{R}^n) . $$ {#eq:ecz-operator-lp}
Vậy $T$ có một thác triển liên tục lên $L^p(\mathbb{R}^n)$. Với mọi $u \in W^{2,p}(\mathbb{R}^n)$ ta có **bất đẳng thức Calderón-Zygmund**:
$$ \lVert D^2 u \rVert_p \le C \, \lVert \Delta u \rVert_p . $$ {#eq:ecz-inequality}
:::

::: proof
*$1 < p < 2$.* Với $f \in L^1 \cap L^2$, đây là @lem:ecz-interpolation cùng với @thm:ecz-weak-bound và @prop:ecz-operator. Với $f \in L^p \cap L^2$, đặt $f_k = f$ trên $B_k$ và $f_k = 0$ ở ngoài. Khi đó $f_k \in L^1 \cap L^2$ và $f_k \to f$ trong $L^p$ và trong $L^2$. Một dãy con của $T f_k$ hội tụ về $Tf$ hầu khắp nơi, và bổ đề Fatou cho ta @eq:ecz-operator-lp.

*$p > 2$.* Cho $f \in L^p \cap L^2$. Với $g \in L^{p'} \cap L^2$,
$$ \Big| \int (Tf) \, g \, dx \Big| = \Big| \int f \, (Tg) \, dx \Big| \le \lVert f \rVert_p \, \lVert Tg \rVert_{p'} \le C \lVert f \rVert_p \, \lVert g \rVert_{p'} . $$
Vậy $g \mapsto \int (Tf) g \, dx$ thác triển thành một phiếm hàm trên $L^{p'}(\mathbb{R}^n)$ có chuẩn không vượt quá $C \lVert f \rVert_p$. Theo @thm:refl-lp-dual, phiếm hàm này được cho bởi một hàm $h \in L^p$ với $\lVert h \rVert_p \le C \lVert f \rVert_p$. Vì $\int (Tf - h) g \, dx = 0$ với mọi hàm bị chặn $g$ có giá compact, $Tf = h$ hầu khắp nơi.

*Bất đẳng thức cho $u$.* Cho $u \in C_c^\infty(\mathbb{R}^n)$. Theo @prop:ecz-operator, $\partial_{ij} u = -T_{ij}(\Delta u)$. Lấy tổng theo $i$ và $j$. Theo @prop:esb-local-approximation, các hàm này trù mật trong $W^{2,p}(\mathbb{R}^n)$, và cả hai vế của @eq:ecz-inequality liên tục trong không gian này.
:::

Do @prop:ecz-endpoint, hằng số phải tăng ra vô cực khi $p$ tiến tới mỗi đầu mút. Với $n = 2$ và $T_{12}$, người ta biết hằng số nhỏ nhất (@sec:ecz-computing).

::: example ex:ecz-disc (Một vế phải bị chặn)
Lấy $n = 2$ và $u = \zeta \, xy \log r$ với $\zeta \in C_c^\infty(B_1)$ và $\zeta = 1$ trên $B_{1/2}$. Khi đó $\Delta u$ bị chặn, nên $\Delta u \in L^p$ với mọi $p$. Hàm $u$ thuộc $H^2(\mathbb{R}^2)$, nên $\partial_{ij} u = -T_{ij}(\Delta u)$. Theo @eq:ecz-operator-lp, mọi đạo hàm cấp hai thuộc $L^p$ với $2 \le p < \infty$, và do đó với mọi $p < \infty$, vì $u$ có giá compact. Điều này phù hợp với $\partial_{12} u = \log r + O(1)$, vì
$$ \int_{B_{1/2}} |\log r|^p \, dx = 2\pi \int_{\log 2}^\infty s^p e^{-2s} \, ds < \infty . $$
Khi $p$ lớn, căn bậc $p$ của vế phải gần với $\frac{p}{2e}$, theo công thức Stirling. Vậy $\lVert \partial_{12} u \rVert_p$ tăng như một bội của $p$, và $C$ cũng phải như vậy.
:::

## Hệ số hằng

Cho $A_0$ là một ma trận đối xứng hằng thỏa mãn @eq:ewk-elliptic với các hằng số $a_0$ và $a_1$. Ta viết $A_0 : D^2 u = \sum_{i,j} (A_0)_{ij} \, \partial_{ij} u$. Một phép đổi biến tuyến tính biến biểu thức này thành Laplacian. Gọi $R$ là căn bậc hai dương của $A_0$ và đặt $v(x) = u(Rx)$. Khi đó $D^2 v(x) = R \, D^2 u(Rx) \, R$, và vết của ma trận này là $(A_0 : D^2 u)(Rx)$. Vậy @eq:ecz-inequality cho $v$ dẫn tới
$$ \lVert D^2 u \rVert_p \le C_0 \, \lVert A_0 : D^2 u \rVert_p \qquad \text{với } u \in W^{2,p}(\mathbb{R}^n) , $$ {#eq:ecz-constant}
trong đó $C_0$ chỉ phụ thuộc vào $n$, $p$, $a_0$ và $a_1$. Thừa số $\det R$ từ phép đổi biến có mặt ở cả hai vế.

Có một dạng cho nửa không gian. Đặt $\mathbb{R}^n_+ = \{ x_n > 0 \}$, và cho $u \in W^{2,p}(\mathbb{R}^n_+)$ có vết $0$.

::: lemma lem:ecz-half-space (Nửa không gian)
Cho $1 < p < \infty$. Cho $u \in W^{2,p}(\mathbb{R}^n_+)$ bằng $0$ ngoài một tập bị chặn, với vết $0$ trên $\{ x_n = 0 \}$. Khi đó
$$ \lVert D^2 u \rVert_{L^p(\mathbb{R}^n_+)} \le C_0 \, \lVert A_0 : D^2 u \rVert_{L^p(\mathbb{R}^n_+)} , $$ {#eq:ecz-half-space}
trong đó $C_0$ chỉ phụ thuộc vào $n$, $p$, $a_0$ và $a_1$.
:::

::: proof
*Laplacian.* Đặt $\tilde u(x', x_n) = u(x', x_n)$ với $x_n > 0$ và $\tilde u(x', x_n) = -u(x', -x_n)$ với $x_n < 0$. Ta chứng tỏ rằng $\tilde u \in W^{2,p}(\mathbb{R}^n)$ và $\Delta \tilde u$ là thác triển lẻ của $\Delta u$. Khi đó @eq:ecz-inequality cho $\tilde u$ dẫn tới khẳng định, và mọi chuẩn trên $\mathbb{R}^n$ bằng $2^{1/p}$ lần các chuẩn trên $\mathbb{R}^n_+$.

Nếu $w \in W^{1,p}(\mathbb{R}^n_+)$ có vết $0$, thì thác triển lẻ $\tilde w$ của nó thuộc $W^{1,p}(\mathbb{R}^n)$. Với $\varphi \in C_c^\infty(\mathbb{R}^n)$, tích phân từng phần ở cả hai phía của mặt phẳng, dùng @cor:esb-green, trên các nửa hình cầu chứa phần giá của $\varphi$ nằm trong $\mathbb{R}^n_\pm$ và trên biên của nửa không gian này. Các tích phân trên mặt phẳng chứa vết của $w$, nên chúng bằng $0$. Đạo hàm $\partial_i \tilde w$ là thác triển lẻ của $\partial_i w$ với $i < n$, và $\partial_n \tilde w$ là thác triển chẵn của $\partial_n w$. Thác triển chẵn của một hàm trong $W^{1,p}(\mathbb{R}^n_+)$ luôn thuộc $W^{1,p}(\mathbb{R}^n)$, vì hai tích phân trên mặt phẳng triệt tiêu nhau.

Áp dụng điều này với $w = u$. Với $i < n$, đạo hàm $\partial_i u$ có vết $0$: các tỉ sai phân $D_i^h u$ có vết $0$, và chúng hội tụ về $\partial_i u$ trong $W^{1,p}(\mathbb{R}^n_+)$. Vậy thác triển lẻ của nó thuộc $W^{1,p}(\mathbb{R}^n)$. Thác triển chẵn của $\partial_n u$ cũng thuộc không gian đó. Do đó $\tilde u \in W^{2,p}(\mathbb{R}^n)$. Các đạo hàm cấp hai $\partial_{ii} \tilde u$ với $i < n$ là hàm lẻ. Hàm $\partial_{nn} \tilde u$ là đạo hàm của một hàm chẵn, nên nó cũng lẻ.

*Một ma trận tổng quát.* Lấy ánh xạ tuyến tính $S$ trong chứng minh của @lem:esc-half-decay với $S A_0 S^T = I$, ánh xạ này biến nửa không gian thành chính nó. Với $v$ sao cho $u(x) = v(Sx)$, ta có $D^2 u(x) = S^T D^2 v(Sx) \, S$ và $(A_0 : D^2 u)(x) = \Delta v(Sx)$. Bây giờ áp dụng phần thứ nhất cho $v$.
:::

::: check chk:ecz-inequality
1. Cho $S$ thỏa mãn các giả thiết của @lem:ecz-interpolation với $C_1 = C_2 = 1$. Bạn được cận nào với $p = \frac32$?
2. Hãy chứng minh $\lVert \Delta u \rVert_p \le C(n) \lVert D^2 u \rVert_p$. Bạn được hằng số nào với $p = 2$?
3. Cho $\Delta u \in L^p$ với một $u \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Có suy ra $D^2 u \in L^p$ không? Hãy thử với các đa thức điều hòa.
4. Vì sao chứng minh của @lem:ecz-half-space không dùng được với một hàm $u$ có vết $1$ ở gần $0$?
:::
