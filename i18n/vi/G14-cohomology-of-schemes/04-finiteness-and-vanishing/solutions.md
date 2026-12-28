---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/solutions.md
source_hash: "b755842c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sfin-opening

1. Với $m = 1$ là các số mũ $2$ và $3$, với $m = 2$ là các số mũ $3$ và $7$, và với $m = 3$ thì không có số mũ nào. Công thức cho ta $m(3 - m) = 2, 2, 0$.
2. Trên $C$, các tích với $x_0, x_1, x_2, x_3$ là $s^6t^2 = x_1^2$, $s^5t^3 = x_0x_2$, $s^3t^5 = x_1x_3$ và $s^2t^6 = x_2^2$. Vậy lớp của $s^2t^2$ trong $\bigoplus_m H^1(\mathcal{I}(m))$ bị mỗi tọa độ triệt tiêu.
3. Với $d = 3$, khoảng giữa hai khối có $d - 2 - m = 1 - m$ số nguyên, nếu số này dương. Với $m \geq 1$, không có khoảng nào ở giữa. Với $m = 0$, chỉ có một khối là $\{0\}$. Vậy mọi số mũ từ $0$ đến $3m$ đều xuất hiện.
:::

::: answer chk:sfin-serre

1. Đối với $\mathcal{O}(3) \oplus \mathcal{O}(-5)$, đó là $m_0 = 3$: nhóm $H^2(\mathcal{O}(m - 5))$ bằng $0$ khi và chỉ khi $m - 5 \geq -2$, và các nhóm khác với $i > 0$ bằng $0$ với $m \geq 3$. Đối với $\kappa(x)$, mọi nhóm với $i > 0$ đều bằng $0$ với mỗi $m$. Vậy mỗi $m_0$ đều dùng được, và không có số nhỏ nhất.
2. Hạt nhân $\mathcal{K}$ của ánh xạ từ $\mathcal{O}(-q)^r$ đến $\mathcal{G}$ là mạch lạc. Ngoài ra, một môđun con của một môđun hữu hạn là hữu hạn.
3. Mỗi hạng tử có số chiều hữu hạn, và chỉ có hữu hạn hạng tử với $m \geq 0$ khác $0$. Với mọi $m \in \mathbb{Z}$, phát biểu là sai: $H^n(\mathbb{P}^n_k, \mathcal{O}(m)) \neq 0$ với mọi $m \leq -n - 1$.
:::

::: answer chk:sfin-graded

1. Các số chiều là $1, 2, 1, 1, 1$ với $m = 0, \dots, 4$ và $0$ với mọi $m$ khác. Bó này bằng $0$, vì $M$ bằng $0$ ở mọi bậc đủ lớn.
2. Không gian đích có số chiều $2$ với mỗi $m$. Với $m \geq 1$, ánh xạ là toàn ánh, vì với mỗi điểm trong hai điểm đó có một dạng bậc $m$ bằng $0$ tại điểm ấy và khác $0$ tại điểm kia. Với $m \leq 0$, số chiều của $S_m$ không quá $1$, nên ánh xạ không là toàn ánh. Lược đồ $X$ không chuẩn tắc xạ ảnh: một tích của hai dạng tuyến tính có thể thuộc iđêan mà các nhân tử của nó thì không, nên vành này không là miền nguyên.
3. Đường cong này là $\mathbb{P}^1$, nên nó là nguyên và chuẩn tắc. Theo phần thứ ba của @chk:sfin-opening, ánh xạ $S_m \to H^0(\mathcal{O}(m))$ là toàn ánh với mọi $m \geq 0$. Vậy điều kiện 2 của @prop:sfin-projectively-normal đúng.
:::

::: answer chk:sfin-ample

1. Giả thiết được dùng cho $\mathcal{I}' = \mathcal{I}_Y \cap \mathcal{I}_P$ và cho một số $m \geq 1$, riêng cho từng điểm đóng $P$.
2. Tất cả. Một lược đồ như vậy là hữu hạn trên $k$, và do đó là afin. Vậy mỗi bó tựa mạch lạc có $H^i = 0$ với $i > 0$, và điều kiện triệt tiêu đúng với mỗi $\mathcal{L}$.
3. Hai bó đó là $\mathcal{O}(ma, mb - 2)$ và $\mathcal{O}(ma - 2, mb)$. Giả sử $a \geq 0$ và $b \leq 0$. Khi đó bó thứ nhất có $h^1 = (ma + 1)(1 - mb) > 0$ với mọi $m \geq 1$. Tương tự, trường hợp $a \leq 0$ và $b \geq 0$ không thể xảy ra, do bó thứ hai. Nếu $a, b < 0$ thì $h^2$ của cả hai bó đều dương với mọi $m \geq 2$. Vậy $a, b > 0$.
:::

::: answer chk:sfin-proper

1. Bó $\mathcal{G} = \mathcal{O}_Z$ thỏa mãn (b): giá của nó là $Z$, và thớ của nó tại $\eta$ là $\kappa(\eta)$. Vậy bổ đề áp dụng được.
2. Trong một dãy khớp ngắn, các số $h^0 - h^1$ là cộng tính, theo dãy khớp dài và vì $H^2 = 0$. Vậy nếu hai trong các số đó bằng $0$ thì số thứ ba bằng $0$. Với $Z = \mathbb{P}^1_k$, bó $\mathcal{O}(-1)$ thỏa mãn (b). Với một điểm đóng $Z$, điều kiện (b) không đúng: khi đó $\mathcal{G}$ sẽ có giá $Z$, nên $h^0(\mathcal{G}) > 0$ và $h^1(\mathcal{G}) = 0$.
3. Bước dùng bổ đề Chow. Với $Z = X = \mathbb{A}^1_k$, bổ đề cho ta một lược đồ $Z'$ chỉ là tựa xạ ảnh trên $k$. Khi đó @thm:sfin-serre không nói gì về $H^i(Z', \mathcal{L}^m)$. Chẳng hạn, $Z' = \mathbb{A}^1_k$ có $H^0$ vô hạn chiều.
:::

::: answer chk:sfin-euler

1. Ta có $\chi(\mathcal{I}(m)) = \binom{m+3}{3} - (4m + 1)$. Với $m = 2$, số này là $10 - 9 = 1$. Ở đây $h^0(\mathcal{I}(2)) = 1$, và ba số còn lại bằng $0$.
2. Ta có $\chi(\mathcal{O}) = (1 - g_1)(1 - g_2)$ theo phần 3 của @prop:sfin-euler. Tích này có số chiều $2$, nên $p_a = (1 - g_1)(1 - g_2) - 1 = g_1g_2 - g_1 - g_2$.
3. Đặt $p_d = \frac{(d-1)(d-2)}{2}$. Nếu hai đường cong không cắt nhau thì $V_+(FG)$ là hợp rời của chúng, và $p_a = p_d + p_e - 1$. Nhưng $V_+(FG)$ là một đường cong phẳng bậc $d + e$, nên $p_a = p_{d+e} = p_d + p_e + de - 1$. Số này lớn hơn, vì $de \geq 1$.
:::

::: answer chk:sfin-regularity

1. Chỉ số này là $3$. Tổng trực tiếp là $m$-chính quy khi và chỉ khi cả hai hạng tử là $m$-chính quy, và $\mathcal{O}(a)$ có chỉ số chính quy $-a$.
2. Đó là $H^1(\mathcal{F}(-1))$, $H^2(\mathcal{F}(-2))$ và $H^3(\mathcal{F}(-3))$. Theo phần 1 của định lý, $H^1(\mathcal{F}(r)) = 0$ với mọi $r \geq -1$.
3. Bước này dùng $H^2(\mathcal{I}(1)) = 0$ và $H^3(\mathcal{I}(0)) = 0$, hai vị trí còn lại của đường chéo $m = 3$.
:::

## Bài tập

::: solution exr:sfin-not-finite
Không gian $H^0(\mathbb{A}^1_k, \mathcal{O}) = k[x]$ có số chiều vô hạn. Lược đồ $U$ là hợp của $D(x)$ và $D(y)$. Theo @thm:cech-compare, $H^1(U, \mathcal{O}_U)$ là $k[x, y, x^{-1}, y^{-1}]$ modulo tổng của $k[x, y, x^{-1}]$ và $k[x, y, y^{-1}]$. Các đơn thức $x^{-a}y^{-b}$ với $a, b \geq 1$ lập thành một cơ sở, nên số chiều là vô hạn.

Hữu hạn phần tử của $H^1(U, \mathcal{O}_U)$ chỉ chứa hữu hạn đơn thức. Vậy tất cả các phần tử đó bị một lũy thừa $x^N$ nào đó triệt tiêu, và khi đó môđun do chúng sinh ra cũng bị $x^N$ triệt tiêu. Nhưng $x^N \cdot x^{-N-1}y^{-1} = x^{-1}y^{-1} \neq 0$. Vậy môđun này không hữu hạn. Các lược đồ $\mathbb{A}^1_k$ và $U$ là tựa xạ ảnh trên $k$, nhưng chúng không đóng trong một $\mathbb{P}^n_k$ nào.
:::

::: solution exr:sfin-skyscraper
*Phần 1.* Các nhóm bậc cao bằng $0$ và $H^0 = \kappa(P)$. Vậy $\chi = [\kappa(P) : k]$.

*Phần 2.* Dãy $0 \to \mathcal{O}(-d) \to \mathcal{O} \to \mathcal{O}_Z \to 0$ cho ta $\chi(\mathcal{O}_Z) = 1 - (1 - d) = d$. Với $d = 2$, ta luôn được $2$. Dạng $x_0^2$ cho một điểm với vành $k[u]/(u^2)$, và $x_0x_1$ cho hai điểm hữu tỉ. Dạng $x_0^2 + x_1^2$ trên $\mathbb{R}$ cho một điểm với trường thặng dư $\mathbb{C}$.
:::

::: solution exr:sfin-plane-curve
Từ $0 \to \mathcal{O}(m - d) \to \mathcal{O}(m) \to \mathcal{O}_C(m) \to 0$ và $H^1(\mathcal{O}(m)) = 0$, ta được dãy khớp
$$ 0 \to H^1(\mathcal{O}_C(m)) \to H^2(\mathcal{O}(m - d)) \to H^2(\mathcal{O}(m)) \to 0 . $$
Với $m \geq -2$, nhóm cuối cùng bằng $0$. Vậy $H^1(\mathcal{O}_C(m)) = 0$ khi và chỉ khi $m - d \geq -2$. Với $m \leq -3$, các số chiều $\binom{d-m-1}{2}$ và $\binom{-m-1}{2}$ khác nhau, nên $H^1(\mathcal{O}_C(m)) \neq 0$. Vì $d - 2 \geq -1$, điều kiện trong cả hai trường hợp là $m \geq d - 2$.

Các nhóm $H^2(\mathcal{O}_C(m))$ bằng $0$. Vậy $\mathcal{O}_C$ là $m$-chính quy khi và chỉ khi $H^1(\mathcal{O}_C(m - 1)) = 0$, nghĩa là $m \geq d - 1$.
:::

::: solution exr:sfin-disjoint-lines
Ta có $\chi(\mathcal{O}_X) = r\chi(\mathcal{O}_{\mathbb{P}^1}) = r$, và $X$ có số chiều $1$. Vậy $p_a(X) = 1 - r$. Một đường cong phẳng bậc $r$ có $p_a = \frac{(r-1)(r-2)}{2}$. Hai số này bằng nhau nếu $(r - 1)(r - 2) + 2(r - 1) = r(r - 1) = 0$. Vậy chỉ có thể là $r = 1$.
:::

::: solution exr:sfin-regularity-basic
Với $0 < i < n$, mọi $H^i(\mathcal{O}(a + m - i))$ đều bằng $0$. Ngoài ra, $H^n(\mathcal{O}(a + m - n)) = 0$ khi và chỉ khi $a + m - n \geq -n$. Vậy $\operatorname{reg}\mathcal{O}(a) = -a$. Đối với $\kappa(P)$, mọi nhóm bậc cao đều bằng $0$, nên chỉ số chính quy là $-\infty$. Đối với $\mathcal{O}_L$, chỉ có $H^1(L, \mathcal{O}(m - 1))$ là có vai trò, và nhóm này bằng $0$ khi và chỉ khi $m \geq 0$. Vậy chỉ số chính quy là $0$. Bó $\mathcal{F}(a)$ là $m$-chính quy khi và chỉ khi $\mathcal{F}$ là $(m + a)$-chính quy. Vậy chỉ số chính quy của $\mathcal{F}(a)$ là $r - a$.
:::

::: solution exr:sfin-regularity-intersection
Cho $X = V_+(F, G)$. Vì $F, G$ là một dãy chính quy, ta có dãy khớp
$$ 0 \to \mathcal{O}(-a - b) \to \mathcal{O}(-a) \oplus \mathcal{O}(-b) \to \mathcal{I}_X \to 0 . $$
Các nhóm $H^1$ và $H^2$ của mọi $\mathcal{O}(t)$ đều bằng $0$. Vậy $H^1(\mathcal{I}_X(t)) = 0$ với mọi $t$, và $H^2(\mathcal{I}_X(t))$ là hạt nhân của
$$ H^3(\mathcal{O}(t - a - b)) \to H^3(\mathcal{O}(t - a)) \oplus H^3(\mathcal{O}(t - b)) , $$
còn $H^3(\mathcal{I}_X(t))$ là đối hạt nhân. Đặt $m = a + b - 1$. Với $t = m - 2$, nhóm thứ nhất là $H^3(\mathcal{O}(-3)) = 0$. Với $t = m - 3$, nhóm đích là $H^3(\mathcal{O}(b - 4)) \oplus H^3(\mathcal{O}(a - 4)) = 0$, vì $a, b \geq 1$. Vậy $\mathcal{I}_X$ là $m$-chính quy. Với $t = a + b - 4$, nhóm thứ nhất là $H^3(\mathcal{O}(-4)) \cong k$ và nhóm đích bằng $0$. Vậy $H^2(\mathcal{I}_X(a + b - 4)) \neq 0$, và $\mathcal{I}_X$ không phải là $(a + b - 2)$-chính quy.

Với $a = 1$, lược đồ $X$ là một đường cong bậc $b$ trong một mặt phẳng, và chỉ số chính quy là $b$. Iđêan $(F, G)$ của $X$ là bão hòa theo phần 1 của @thm:cpsp-intersection, và các phần tử sinh của nó có bậc $a$ và $b$. Với $a, b \geq 2$, chỉ số chính quy lớn hơn cả hai bậc này.
:::

::: solution exr:sfin-punctured-cone
*Phần 1.* Lược đồ $U$ là tách, và được phủ bởi các tập afin $D(x_0), \dots, D(x_n)$. Vành của một phần giao $D(x_J)$ là vành phân bậc $T_{x_J}$. Phần bậc $m$ của vành này là không gian các lát cắt của $\mathcal{O}_X(m)$ trên tập mà ở đó mọi $x_j$ với $j \in J$ đều khác $0$. Các ánh xạ thu hẹp giữ nguyên bậc. Vậy phức Čech của $\mathcal{O}_U$ là tổng trực tiếp của các phức Čech của các bó $\mathcal{O}_X(m)$. Bây giờ hãy dùng @thm:cech-compare cho $U$ và cho $X$.

*Phần 2.* Với $m < 0$, ta có $H^0(\mathcal{O}_C(m)) = 0$. Với $m \geq 0$, phần bậc $m$ của $H^0(U, \mathcal{O}_U)/T$ là đối hạt nhân của $S_m \to H^0(\mathcal{O}_C(m))$. Theo Mục 4.1, phần này bằng $0$ với $m \neq 1$ và có cơ sở $s^2t^2$ với $m = 1$. Vậy số chiều là $1$, và $s^2t^2$ sinh ra môđun này.

*Phần 3.* Câu trả lời là “không”. Trong các tọa độ thích hợp, $T = k[x_0]$ và $H^0(U, \mathcal{O}_U) = k[x_0, x_0^{-1}]$. Với hữu hạn phần tử, có một cận chung cho các số mũ âm.
:::

::: solution exr:sfin-five-points
*Phần 1.* Gọi $Q_1, \dots, Q_4$ là các điểm còn lại và $\ell_{ij}$ là một dạng tuyến tính của đường thẳng qua $Q_i$ và $Q_j$. Các tích $\ell_{12}\ell_{34}$, $\ell_{13}\ell_{24}$ và $\ell_{14}\ell_{23}$ bằng $0$ tại mọi $Q_i$. Giả sử hai tích đầu tiên bằng $0$ tại $P$. Khi đó $P$ nằm trên một đường thẳng có cặp chỉ số thuộc $\{12, 34\}$ và trên một đường thẳng có cặp chỉ số thuộc $\{13, 24\}$. Hai cặp này có một chỉ số chung, gọi là $j$. Cả hai đường thẳng đều chứa $P$ và $Q_j$, nên chúng trùng nhau. Đường thẳng này chứa $P$ và ba trong các điểm $Q_i$, điều này đã bị loại trừ. Vậy một trong hai tích đầu tiên đáp ứng yêu cầu.

*Phần 2.* Như trong Mục 4.1, $h^1(\mathcal{I}(m)) = 5 - \rho_m$, trong đó $\rho_m$ là hạng của ánh xạ lấy giá trị $S_m \to H^0(\mathcal{O}_\Gamma(m)) \cong k^5$. Với $m = 2$, hạng này là $5$ theo phần 1. Với $m \geq 2$, hạng này cũng là $5$: hãy nhân tích ứng với $P$ với một lũy thừa của một tọa độ khác $0$ tại $P$. Với $m = 1$, hạng này là $3$, vì các điểm đó không cùng nằm trên một đường thẳng. Vậy các giá trị là
$$ h^1(\mathcal{I}(m)) = 5 \ (m < 0) , \quad 4 \ (m = 0) , \quad 2 \ (m = 1) , \quad 0 \ (m \geq 2) . $$
Ta có $H^2(\mathcal{I}(m)) \cong H^2(\mathcal{O}(m))$, vì $\Gamma$ có số chiều $0$. Nhóm này bằng $0$ với $m \geq -2$. Vậy $\operatorname{reg}\mathcal{I} = 3$.

*Phần 3.* Trong bốn điểm bất kỳ của tập này có hai điểm thuộc ba điểm đầu tiên. Các đường thẳng qua hai trong ba điểm đầu tiên là $x_2 = 0$, $x_1 = 0$ và $x_0 = 0$. Đường thẳng $x_2 = 0$ chứa thêm một điểm nữa là $(1 : 1 : 0)$. Hai đường thẳng còn lại không chứa thêm điểm nào. Vậy không có đường thẳng nào chứa bốn điểm trong số đó.

*Phần 4.* Các thu hẹp của các dạng bậc $2$ lên một đường thẳng lập thành một không gian có số chiều $3$. Vậy ánh xạ lấy giá trị tại bốn điểm của đường thẳng đó có hạng không quá $3$, và ánh xạ lấy giá trị tại cả năm điểm có hạng không quá $4$.
:::

::: solution exr:sfin-projections
*Phần 1.* Đặt $E = \{0, \dots, d\} \setminus \{a\}$ và $u = t/s$. Tập $E$ chứa $0, 1, d - 1, d$. Trên mảnh mà ở đó tọa độ có số mũ $0$ khác $0$, ánh xạ vành đến $k[u]$ có $u$ trong ảnh, nhờ số mũ $1$. Trên mảnh ứng với số mũ $d$, ảnh chứa $u^{-1}$, nhờ $d - 1$. Với $e \in E$ thỏa mãn $0 < e < d$, nghịch ảnh của mảnh tương ứng có vành $k[u, u^{-1}]$. Ảnh của ánh xạ vành được sinh, như một không gian vectơ, bởi các $u^j$ với $j$ thuộc tập mọi tổng của các số $e' - e$, $e' \in E$. Tập này chứa cả số dương và số âm, nên nó là một nhóm con của $\mathbb{Z}$. Nhóm con này chứa $-e$ và $1 - e$, nên nó là $\mathbb{Z}$. Do đó ánh xạ đã cho là một phép nhúng đóng.

*Phần 2.* Ta có $\mathcal{O}_C(m) \cong \mathcal{O}_{\mathbb{P}^1}(dm)$. Với $m < 0$, bó này không có lát cắt khác không nào, và với $m = 0$, nó chỉ có các hằng số, nên $h^1(\mathcal{I}_C(m)) = 0$. Với $m = 1$, chỉ thiếu đơn thức $s^{d-a}t^a$, và không thiếu gì khác. Cho $m = 2$ và $0 \leq e \leq 2d$. Nhờ phép đối xứng $e \mapsto 2d - e$, ta có thể giả sử $e \leq d$. Ta có $0 = 0 + 0$ và $1 = 0 + 1$. Với $2 \leq e \leq d$, có ít nhất hai cặp không có thứ tự trong $\{0, \dots, d\}$ có tổng $e$, và chỉ một trong các cặp đó có thể chứa $a$. Vậy mọi $e$ đều xuất hiện. Nếu các tổng của $m$ số thuộc $E$ cho ta mọi số đến $dm$ thì thêm một số nữa là $0$ hoặc $d$, ta được mọi số đến $d(m + 1)$. Vậy $h^1(\mathcal{I}_C(m)) = 0$ với mọi $m \geq 2$. Theo @prop:sfin-projectively-normal, $C$ không chuẩn tắc xạ ảnh.

*Phần 3.* Vì $h^1(\mathcal{I}_C(1)) \neq 0$, bó $\mathcal{I}_C$ không phải là $2$-chính quy. Bó này là $3$-chính quy: $H^1(\mathcal{I}_C(2)) = 0$, và $H^2(\mathcal{I}_C(1)) \cong H^1(\mathbb{P}^1, \mathcal{O}(d)) = 0$. Với $i \geq 3$, nhóm $H^i(\mathcal{I}_C(3 - i)) \cong H^i(\mathcal{O}(3 - i))$ bằng $0$, vì $3 - i \geq 3 - (d - 1) > -d$. Vậy $\operatorname{reg}\mathcal{I}_C = 3$ với mọi $d$. Đường cong $C_d$ có cùng bậc, nhưng nó là một phép chiếu vào $\mathbb{P}^3$, và chỉ số chính quy $d - 1$ của nó tăng theo $d$.
:::

::: solution exr:sfin-euler-tensor
*Phần 1.* Giá là một tập hữu hạn các điểm đóng. Vậy $\mathcal{F}$ là tổng trực tiếp của các thớ của nó tại các điểm này, xem như các bó chọc trời. Gần mỗi điểm đó, ta có $\mathcal{E} \cong \mathcal{O}^r$. Vậy $\mathcal{F} \otimes \mathcal{E} \cong \mathcal{F}^r$. Các nhóm bậc cao của $\mathcal{F}$ bằng $0$, và $\chi(\mathcal{F}^r) = r \cdot h^0(\mathcal{F})$.

*Phần 2.* Trong các tọa độ địa phương, cấu xạ này là phép nhân với một hàm. Tại điểm tổng quát, hàm đó khác $0$, vì cấu xạ khác $0$ và $X$ là nguyên. Vậy hàm đó khác $0$ trong mỗi vành địa phương, và các vành này là các miền nguyên. Do đó cấu xạ là đơn ánh, và đối hạt nhân $\mathcal{T}$ của nó bằng $0$ tại điểm tổng quát. Vậy $\mathcal{T}$ có giá hữu hạn. Dãy $0 \to \mathcal{L} \otimes \mathcal{E} \to \mathcal{M} \otimes \mathcal{E} \to \mathcal{T} \otimes \mathcal{E} \to 0$ là khớp. Vậy hiệu cần tìm là $\chi(\mathcal{T} \otimes \mathcal{E}) = r\chi(\mathcal{T}) = r(\chi(\mathcal{M}) - \chi(\mathcal{L}))$.

*Phần 3.* Câu trả lời là “không”. Cho $P$ là một điểm hữu tỉ, và đặt $\mathcal{F} = \kappa(P)$ và $\mathcal{E} = \mathcal{O}^r \oplus \kappa(P)$. Khi đó $\mathcal{F} \otimes \mathcal{E} = \kappa(P)^{r+1}$ có $\chi = r + 1$.
:::

::: solution exr:sfin-global-functions
*Phần 1.* Theo @cor:sfin-functions, $B$ có số chiều hữu hạn trên $k$, và $B \neq 0$. Vậy $B$ là một tích của hữu hạn vành địa phương. Một vành địa phương chỉ có các phần tử lũy đẳng $0$ và $1$, còn một tích của hai hay nhiều vành khác không thì có những phần tử lũy đẳng khác. Các phần tử lũy đẳng của $B$ tương ứng với các tập con vừa mở vừa đóng của $X$: một tập $W$ cho ta hàm bằng $1$ trên $W$ và bằng $0$ bên ngoài $W$. Vậy $B$ là địa phương khi và chỉ khi $X$ là liên thông.

*Phần 2.* Đặt $r = [B : k]$. Theo @thm:cech-flat-base-change, $H^0(X_{\bar{k}}, \mathcal{O}) \cong B \otimes_k \bar{k}$. Vành này là $\bar{k}^r$, vì $B$ là tách được trên $k$. Gọi $Y_1, \dots, Y_q$ là các thành phần liên thông của $X_{\bar{k}}$. Khi đó $\bar{k}^r$ là tích của $q$ vành $H^0(Y_j, \mathcal{O})$. Mỗi vành này là địa phương theo phần 1. Một tích của $r$ trường là một tích của $q$ vành địa phương chỉ khi $q = r$.

*Phần 3.* Đối với $\mathbb{P}^1_{\mathbb{C}}$, ta được $B = \mathbb{C}$. Trên $\mathbb{C}$, lược đồ này trở thành hợp rời của hai bản sao của $\mathbb{P}^1_{\mathbb{C}}$. Đường cong $X$ là một đường cong phẳng, nên $B = \mathbb{R}$ theo @prop:cpsp-hypersurface. Đường cong này là nguyên, vì $x_0^2 + x_1^2$ là bất khả quy trên $\mathbb{R}$. Trên $\mathbb{C}$, nó là hợp của hai đường thẳng $x_0 = \pm ix_1$. Hai đường thẳng này cắt nhau tại $(0 : 0 : 1)$, nên $X_{\mathbb{C}}$ là liên thông nhưng không bất khả quy. Hàm $x_0/x_1$ trên $X$ có bình phương là $-1$, nhưng nó không xác định tại điểm này.
:::

::: solution exr:sfin-monomial-curves
*Phần 1.* Gọi $N_0$ là tập mọi tổng của các số lấy từ $\{a, b, d\}$, và gọi $N_1$ là tập tương tự đối với $\{d - b, d - a, d\}$, trong đó cả hai tập đều chứa $0$. Các mảnh $x_0 \neq 0$ và $x_3 \neq 0$ phủ $C$. Trên phần giao của chúng, vành được sinh, như một không gian vectơ, bởi mọi $u^e$ với $e \in \mathbb{Z}$, vì $a, b, d$ không có ước chung lớn hơn $1$. Trên mảnh thứ nhất, $x_0^m$ sinh ra $\mathcal{O}_C(m)$, và trên mảnh thứ hai là $x_3^m$. Vậy $s^{md-e}t^e$ là một lát cắt trên mảnh thứ nhất khi và chỉ khi $e \in N_0$, và trên mảnh thứ hai khi và chỉ khi $md - e \in N_1$. Theo phức Čech, $h^0(\mathcal{O}_C(m))$ là số các $e$ thỏa mãn cả hai điều kiện, và $h^1(\mathcal{O}_C(m))$ là số các $e$ không thỏa mãn điều kiện nào trong hai điều kiện đó.

*Phần 2.* Hạng của $S_m \to H^0(\mathcal{O}_C(m))$ là số các tổng của $m$ số lấy từ $\{0, a, b, d\}$. Vậy $h^1(\mathcal{I}_C(m))$ là hiệu của hai phép đếm. Với $m = 0$, chỉ có $e = 0$ thỏa mãn cả hai điều kiện, nên $p_a = h^1(\mathcal{O}_C)$. Đó là số các số nguyên dương không thuộc $N_0$, cộng với số các số nguyên dương không thuộc $N_1$. Phép đổi chỗ $s$ và $t$ thay $(a, b)$ bằng $(d - b, d - a)$. Chương trình `examples/G14/regularity` cho ta bảng sau đây, với một đường cong từ mỗi cặp như vậy. Với $m \leq 0$ và $m \geq 4$, mọi $h^1(\mathcal{I}_C(m))$ đều bằng $0$.

| các số mũ | $p_a$ | $h^1(\mathcal{I}_C(m))$ với $m = 1, 2, 3$ | $h^1(\mathcal{O}_C(1))$ | $\operatorname{reg}\mathcal{I}_C$ |
| --- | --- | --- | --- | --- |
| $0, 1, 2, 5$ | $2$ | $0, 0, 0$ | $0$ | $3$ |
| $0, 1, 3, 5$ | $2$ | $0, 0, 0$ | $0$ | $3$ |
| $0, 1, 4, 5$ | $0$ | $2, 2, 0$ | $0$ | $4$ |
| $0, 2, 3, 5$ | $2$ | $0, 0, 0$ | $0$ | $3$ |
| $0, 1, 2, 6$ | $4$ | $0, 0, 0$ | $1$ | $4$ |
| $0, 1, 3, 6$ | $4$ | $0, 0, 0$ | $1$ | $4$ |
| $0, 1, 4, 6$ | $2$ | $1, 1, 0$ | $0$ | $4$ |
| $0, 1, 5, 6$ | $0$ | $3, 4, 3$ | $0$ | $5$ |
| $0, 2, 3, 6$ | $4$ | $0, 0, 0$ | $1$ | $4$ |

Ta kiểm tra một hàng bằng tay. Với $0, 1, 4, 6$, mọi $e \geq 0$ đều thuộc $N_0$, và $N_1 = \{0, 2, 4, 5, 6, \dots\}$. Với $m = 2$, các lát cắt ứng với các số $e \leq 12$ sao cho $12 - e \in N_1$, tất cả là $11$ số. Các tổng của hai số mũ là $0, 1, 2, 4, 5, 6, 7, 8, 10, 12$. Vậy còn thiếu một lớp, ứng với $e = 3$.

*Phần 3.* Sáu đường cong trong bảng có $p_a = 2$ và $d = 5$, hoặc $p_a = 4$ và $d = 6$, không có khoảng hở. Đối với chúng, $H^2(\mathcal{I}_C(m - 2)) \cong H^1(\mathcal{O}_C(m - 2))$ là nhóm quyết định. Với $d = 5$, nhóm này khác $0$ khi $m = 2$, và với $d = 6$, nhóm này khác $0$ khi $m = 3$. Đối với ba đường cong còn lại, khoảng hở cuối cùng trong $H^1(\mathcal{I}_C(m))$ quyết định. Nếu $m$ là bậc cuối cùng có khoảng hở thì chỉ số chính quy là $m + 2$.
:::

::: solution exr:sfin-ample-descends
*Phần 1.* Giả sử $\mathcal{L}$ không dồi dào. Theo @cor:sfin-ample-reduced, $\mathcal{L}|_{X_{\mathrm{red}}}$ không dồi dào. Vậy trong các tập con đóng $W$ của $X$ mà $\mathcal{L}|_W$ không dồi dào, với cấu trúc rút gọn trên $W$, có một tập tối tiểu. Ta thay $X$ bằng $W$ và thay $X'$ bằng $X' \times_X W$. Lược đồ mới này là một lược đồ con đóng của $X'$, nên kéo lùi của $\mathcal{L}$ lên nó là dồi dào (@lem:lbd-ample-rules), và nó là hữu hạn và toàn ánh trên $W$. Bây giờ cho $Z$ là một lược đồ con đóng của $X$ có tập nền nhỏ hơn. Khi đó $\mathcal{L}|_{Z_{\mathrm{red}}}$ là dồi dào, và $\mathcal{L}|_Z$ là dồi dào theo @cor:sfin-ample-reduced. Theo cùng hệ quả đó, $X$ chỉ có một thành phần, nên $X$ là nguyên.

Gọi $\eta$ là điểm tổng quát của $X$ và $x' \in X'$ là một điểm nằm trên $\eta$. Gọi $X''$ là bao đóng của $x'$ với cấu trúc rút gọn. Ảnh của $X''$ trong $X$ là đóng và chứa $\eta$, nên ảnh đó là $X$. Ta thay $X'$ bằng lược đồ nguyên $X''$.

*Phần 2.* Đặt $\mathcal{M} = f_\ast\mathcal{O}_{X'}$. Bó này là mạch lạc, và $\mathcal{M}_\eta = K(X')$, như trong @exr:cech-chevalley. Vậy $\mathcal{M}_\eta$ và $\mathcal{I}^{\oplus r}_\eta = K(X)^r$ là các không gian vectơ đẳng cấu trên $K(X)$. Một đẳng cấu giữa chúng là thớ của một đẳng cấu $\varphi_V : \mathcal{M}|_V \to \mathcal{I}^{\oplus r}|_V$ trên một tập mở $V \ni \eta$ nào đó. Đồ thị của $\varphi_V$ là một môđun con mạch lạc của $(\mathcal{M} \oplus \mathcal{I}^{\oplus r})|_V$. Theo @prop:qcoh-extend-coherent, đồ thị này thác triển thành một bó mạch lạc $\mathcal{H} \subseteq \mathcal{M} \oplus \mathcal{I}^{\oplus r}$.

Hạt nhân của phép chiếu $\mathcal{H} \to \mathcal{M}$ là một môđun con của $\mathcal{I}^{\oplus r} \subseteq \mathcal{O}_X^r$, và thớ của nó tại $\eta$ bằng $0$. Vì $X$ là nguyên, hạt nhân này bằng $0$. Vậy $\mathcal{H}$ đẳng cấu với một bó mạch lạc $\mathcal{M}_1 \subseteq \mathcal{M}$ có $\mathcal{M}_1|_V = \mathcal{M}|_V$, và phép chiếu còn lại cho ta một cấu xạ $\psi : \mathcal{M}_1 \to \mathcal{I}^{\oplus r}$ với $\psi|_V = \varphi_V$. Gọi $\mathcal{J}$ là bó iđêan của $X \setminus V$. Giá của $\mathcal{M}/\mathcal{M}_1$ là tập con của $X \setminus V$, nên thương này bị $\mathcal{J}^N$ triệt tiêu với một $N$ nào đó. Do đó $\mathcal{J}^N\mathcal{M} \subseteq \mathcal{M}_1$. Bây giờ $\mathcal{J}^N\mathcal{M}$ là một iđêan của bó vành $f_\ast\mathcal{O}_{X'}$. Vậy nó là $f_\ast\mathcal{G}$, trong đó $\mathcal{G} = \mathcal{J}^N\mathcal{O}_{X'}$ là một bó iđêan trên $X'$. Gọi $\varphi$ là thu hẹp của $\psi$ lên $f_\ast\mathcal{G}$. Tại $\eta$, cấu xạ này là $\varphi_V$, vì $\mathcal{J}_\eta = \mathcal{O}_{X, \eta}$.

*Phần 3.* Gọi $\mathcal{K}$, $\mathcal{B}$ và $\mathcal{Q}$ là hạt nhân, ảnh và đối hạt nhân của $\varphi$. Các bó mạch lạc $\mathcal{K}$ và $\mathcal{Q}$ bằng $0$ tại $\eta$. Vậy mỗi bó này là ảnh trực tiếp của một bó mạch lạc trên một lược đồ con đóng $Z$ có tập nền khác $X$. Theo phần 1, $\mathcal{L}|_Z$ là dồi dào. Như trong chứng minh của @cor:sfin-ample-reduced, ta được $H^i(X, \mathcal{K} \otimes \mathcal{L}^m) = H^i(X, \mathcal{Q} \otimes \mathcal{L}^m) = 0$ với $i > 0$ và mọi $m$ đủ lớn. Theo @prop:cech-projection và @cor:cech-affine-morphism, ta có
$$ H^i(X, f_\ast\mathcal{G} \otimes \mathcal{L}^m) \cong H^i(X', \mathcal{G} \otimes f^\ast\mathcal{L}^m) , $$
và nhóm này bằng $0$ với $i > 0$ và $m$ đủ lớn, theo @thm:sfin-ample. Dãy $0 \to \mathcal{K} \to f_\ast\mathcal{G} \to \mathcal{B} \to 0$ cho thấy $H^1(X, \mathcal{B} \otimes \mathcal{L}^m) = 0$, vì nhóm này đứng giữa $H^1$ của bó thứ hai và $H^2$ của bó thứ nhất. Khi đó dãy $0 \to \mathcal{B} \to \mathcal{I}^{\oplus r} \to \mathcal{Q} \to 0$ cho thấy $H^1(X, \mathcal{I}^{\oplus r} \otimes \mathcal{L}^m) = 0$. Vì $r \geq 1$, ta cũng có $H^1(X, \mathcal{I} \otimes \mathcal{L}^m) = 0$ với mọi $m$ đủ lớn. Với $\mathcal{I} = 0$, điều này là hiển nhiên. Vậy $\mathcal{L}$ là dồi dào theo phần 3 của @thm:sfin-ample. Điều này trái với cách chọn $X$, và do đó bó $\mathcal{L}$ ban đầu là dồi dào.
:::

::: solution exr:sfin-quasi-coherent
*Phần 1.* Trên một tập mở afin, $\mathcal{F}$ được cho bởi một tổng trực tiếp các môđun, nên $\mathcal{F}$ là tựa mạch lạc. Phức Čech của $\mathcal{F}(m)$ đối với phủ chuẩn là tổng trực tiếp của các phức của các $\mathcal{O}(m - a)$. Vậy $H^n(\mathcal{F}(m)) = \bigoplus_{a \geq 0}H^n(\mathcal{O}(m - a))$. Các hạng tử với $a \geq m + n + 1$ khác $0$. Chứng minh của @thm:sfin-serre dùng một ánh xạ toàn ánh từ một tổng hữu hạn $\mathcal{O}(-q)^r$ lên bó đang xét. Ở đây không có ánh xạ nào như vậy. Nếu có, thớ của $\mathcal{F}$ tại điểm tổng quát của $\mathbb{P}^n_k$ sẽ có số chiều hữu hạn trên trường hàm của $\mathbb{P}^n_k$. Nhưng mỗi hạng tử $\mathcal{O}(-a)$ có thớ với số chiều $1$ tại điểm đó, nên thớ của $\mathcal{F}$ có số chiều vô hạn.

*Phần 2.* Gọi $\eta$ là điểm tổng quát và cho $V$ là một tập mở afin khác rỗng. Có hữu hạn lát cắt $s_1, \dots, s_r \in \mathcal{F}(V)$ sinh ra không gian vectơ $\mathcal{F}_\eta$. Theo @prop:qcoh-extend-coherent, có một bó mạch lạc $\mathcal{E} \subseteq \mathcal{F}$ sao cho $\mathcal{E}|_V$ là môđun con sinh bởi $s_1, \dots, s_r$. Đặt $\mathcal{T} = \mathcal{F}/\mathcal{E}$, khi đó $\mathcal{T}_\eta = 0$. Theo @thm:sfin-serre, $H^1(\mathcal{E}(m)) = 0$ với mọi $m$ đủ lớn. Chỉ cần chỉ ra rằng $H^1(\mathcal{T}(m)) = 0$ với mọi $m$.

Một lớp trong $H^1(\mathcal{T}(m))$ được cho bởi một lát cắt $c$ của $\mathcal{T}(m)$ trên $U_0 \cap U_1$. Theo @prop:qcoh-extend-coherent, có một bó mạch lạc $\mathcal{T}' \subseteq \mathcal{T}(m)$ có thu hẹp lên $U_0 \cap U_1$ là môđun con sinh bởi $c$. Thớ của $\mathcal{T}'$ tại $\eta$ bằng $0$, nên $\mathcal{T}'$ có giá hữu hạn và $H^1(\mathcal{T}') = 0$. Vậy $c$ là một hiệu của các lát cắt của $\mathcal{T}'$ trên $U_1$ và $U_0$, và lớp của nó bằng $0$.

*Phần 3.* Cho $L \subset \mathbb{P}^2_k$ là một đường thẳng và $\mathcal{F} = \bigoplus_{a \geq 0}\mathcal{O}_L(-a)$. Thớ tại điểm tổng quát của $\mathbb{P}^2_k$ bằng $0$. Theo phần 1 đối với $L \cong \mathbb{P}^1_k$, ta có $H^1(\mathcal{F}(m)) \neq 0$ với mọi $m$.
:::

::: solution exr:sfin-general-line
*Phần 1.* Với mỗi $t$, dãy $0 \to \mathcal{F}(t - 1) \to \mathcal{F}(t) \to \mathcal{F}|_H(t) \to 0$ là khớp. Với $i > 0$, nhóm $H^i(\mathcal{F}|_H(m - i))$ đứng giữa $H^i(\mathcal{F}(m - i))$ và $H^{i+1}(\mathcal{F}(m - (i + 1)))$. Cả hai nhóm này đều bằng $0$. Vậy $\mathcal{F}|_H$ là $m$-chính quy.

Trên mỗi mảnh $x_j \neq 0$, bó $\mathcal{F}$ được cho bởi một môđun hữu hạn trên một vành Noether. Môđun này có hữu hạn iđêan nguyên tố liên kết (@prop:pdec-ass-finite), và một phần tử không thuộc iđêan nào trong số đó thì không là ước của không trên môđun này. Vậy có hữu hạn điểm của $\mathbb{P}^n_k$ sao cho mỗi $h$ khác $0$ tại các điểm này đều dùng được. Các dạng tuyến tính bằng $0$ tại một điểm cho trước lập thành một không gian con thực sự của $S_1$. Trên một trường vô hạn, $S_1$ không phải là hợp của hữu hạn không gian con thực sự.

*Phần 2.* Nhóm $H^1(\mathcal{I}(-1))$ là đối hạt nhân của $0 = S_{-1} \to H^0(\mathcal{O}_\Gamma(-1))$, nên số chiều của nó là $r \geq 1$. Do đó $\mathcal{I}$ không phải là $0$-chính quy. Với $P \in \Gamma$, hãy chọn cho mỗi điểm khác của $\Gamma$ một dạng tuyến tính bằng $0$ tại điểm ấy và khác $0$ tại $P$. Tích của $r - 1$ dạng này cho thấy $S_{r-1} \to H^0(\mathcal{O}_\Gamma(r - 1))$ là toàn ánh. Vậy $H^1(\mathcal{I}(r - 1)) = 0$. Ngoài ra, $H^2(\mathcal{I}(r - 2)) \cong H^2(\mathcal{O}(r - 2)) = 0$. Vậy $\mathcal{I}$ là $r$-chính quy. Nếu $L$ không cắt $\Gamma$ thì $\mathcal{I} = \mathcal{O}$ gần $L$ và $\mathcal{I}|_L = \mathcal{O}_L$. Bó này có chỉ số chính quy $0$ theo @exr:sfin-regularity-basic.

*Phần 3.* Các vành địa phương của $\mathbb{P}^2_k$ là các miền nguyên, và $\mathcal{I} \subseteq \mathcal{O}$. Vậy phép nhân với một dạng khác không là đơn ánh trên $\mathcal{I}$, và phần 1 áp dụng được cho mỗi đường thẳng. Đặt $m = \operatorname{reg}\mathcal{I}$. Bó $\mathcal{I}|_L$ là $m$-chính quy. Ảnh của nó trong $\mathcal{O}_L$ là bó iđêan của $c$ điểm của $\Gamma \cap L$, tức là $\mathcal{O}_L(-c)$. Trên $L$, mọi nhóm $H^2$ đều bằng $0$, nên $H^1(\mathcal{I}|_L(m - 1)) \to H^1(\mathcal{O}_L(m - 1 - c))$ là toàn ánh. Do đó nhóm cuối cùng bằng $0$, và $m \geq c$. Nếu mọi điểm nằm trên một đường thẳng thì $c = r$, và $\operatorname{reg}\mathcal{I} = r$ theo phần 2.
:::

::: solution exr:sfin-class-group
*Phần 1.* Gọi $G'$ là nhóm con sinh bởi các lớp $[\mathcal{O}_Z]$, và gọi $\mathcal{C}$ là lớp mọi $\mathcal{F}$ có $[\mathcal{F}] \in G'$. Từ dãy khớp gồm ba bó không, ta được $[0] = 0$. Nếu hai trong ba lớp ở đẳng thức $[\mathcal{F}] = [\mathcal{F}'] + [\mathcal{F}'']$ thuộc $G'$ thì lớp thứ ba cũng thuộc $G'$. Vậy $\mathcal{C}$ thỏa mãn (a) của @lem:sfin-devissage, và (b) đúng với $\mathcal{G} = \mathcal{O}_Z$. Vậy $\mathcal{C}$ chứa mọi bó mạch lạc.

*Phần 2.* Phép lấy thớ tại điểm tổng quát $\eta$ là một hàm tử khớp, và số chiều của các không gian vectơ là cộng tính. Vậy $\dim\mathcal{F}_\eta$ xác định một đồng cấu, và $[\mathcal{O}_X]$ được gửi đến $1$. Với $Z \neq X$, thớ của $\mathcal{O}_Z$ tại $\eta$ bằng $0$. Theo phần 1, mỗi phần tử có dạng $a[\mathcal{O}_X] + \sum a_Z[\mathcal{O}_Z]$ với $Z \neq X$ trong tổng. Ảnh của phần tử này là $a$. Vậy phần tử này thuộc hạt nhân khi và chỉ khi $a = 0$.

*Phần 3.* Các lược đồ con đóng nguyên khác $\operatorname{Spec}\mathbb{Z}$ là các $\operatorname{Spec}\mathbb{F}_p$. Dãy $0 \to \mathbb{Z} \xrightarrow{p} \mathbb{Z} \to \mathbb{F}_p \to 0$ cho ta $[\mathbb{F}_p] = [\mathbb{Z}] - [\mathbb{Z}] = 0$. Vậy hạt nhân của hạng bằng $0$.

*Phần 4.* Bó iđêan của $Q$ là $\mathcal{O}(-1)$, và $\kappa(Q) \otimes \mathcal{O}(j) \cong \kappa(Q)$. Vậy $[\mathcal{O}(j)] - [\mathcal{O}(j - 1)] = [\kappa(Q)]$ với mọi $j \in \mathbb{Z}$, và $[\mathcal{O}(m)] = [\mathcal{O}] + m[\kappa(Q)]$. Một điểm đóng $P$ là $V_+(F)$ với một dạng $F$ có bậc $e$ nào đó. Vậy $[\kappa(P)] = [\mathcal{O}] - [\mathcal{O}(-e)] = e[\kappa(Q)]$. Theo phần 1, các lớp $[\mathcal{O}]$ và $[\kappa(Q)]$ sinh ra nhóm này. Đồng cấu (hạng, $\chi$) gửi chúng đến $(1, 1)$ và $(0, 1)$, hai phần tử lập thành một cơ sở của $\mathbb{Z}^2$. Vậy đồng cấu này là một đẳng cấu.
:::

::: solution exr:sfin-low-degree
Bài tập này do ta tự đặt ra. Cho $h$ là một dạng tuyến tính của $H$, và gọi $\mathcal{I}_\Gamma$ là bó iđêan của $\Gamma$ trong $H \cong \mathbb{P}^2_k$. Dạng $h$ không là ước của không trên $\mathcal{O}_C$, vì $C$ là nguyên và không nằm trong $H$. Vậy
$$ 0 \to \mathcal{I}(m - 1) \xrightarrow{h} \mathcal{I}(m) \to \mathcal{I}_\Gamma(m) \to 0 $$
là khớp với mọi $m$.

*Các điểm.* Ta có $h^1(\mathcal{I}_\Gamma(0)) = d - 1$ và $h^1(\mathcal{I}_\Gamma(1)) = d - 3$, vì các điểm này không cùng nằm trên một đường thẳng. Với $m \geq 2$, ta có $h^1(\mathcal{I}_\Gamma(m)) = 0$. Với $d = 5$, đây là @exr:sfin-five-points. Với $d = 4$ và $P \in \Gamma$, một đường thẳng qua hai trong các điểm còn lại, cùng với một đường thẳng qua điểm thứ ba và không qua $P$, cho ta một đường conic tránh $P$. Với $d = 3$, hãy lấy đường thẳng qua hai điểm còn lại và một đường thẳng bất kỳ không chứa $P$. Ngoài ra, $H^2(\mathcal{I}_\Gamma(m)) \cong H^2(\mathcal{O}_H(m)) = 0$ với $m \geq -2$. Vậy $\mathcal{I}_\Gamma$ là $3$-chính quy.

*Phần 1.* Với $i = 3$, nhóm $H^3(\mathcal{I}(d - 4)) \cong H^3(\mathcal{O}(d - 4))$ bằng $0$. Với $i = 2$, ánh xạ $H^2(\mathcal{I}(t)) \to H^2(\mathcal{I}(t + 1))$ là đơn ánh nếu $H^1(\mathcal{I}_\Gamma(t + 1)) = 0$. Điều kiện này đúng với mọi $t \geq 1$, và khi $d = 3$ thì cũng đúng với $t = 0$. Vậy nó đúng với mọi $t \geq d - 3$. Với $t$ đủ lớn, các nhóm này bằng $0$, nên $H^2(\mathcal{I}(d - 3)) = 0$. Chỉ còn lại nhóm ứng với $i = 1$, và số chiều của nó là $a_{d-2}$.

Theo @cor:sfin-functions, $H^0(\mathcal{O}_C) = k$, nên $a_0 = 0$. Dãy trên cho ta $a_1 \leq a_0 + h^1(\mathcal{I}_\Gamma(1)) = d - 3$. Với $m \geq 2$, dãy này cho thấy $H^1(\mathcal{I}(m - 1)) \to H^1(\mathcal{I}(m))$ là toàn ánh. Vậy $a_{m-1} \geq a_m$. Nếu hai số này bằng nhau thì ánh xạ đó cũng là đơn ánh, và $H^0(\mathcal{I}(m)) \to H^0(\mathcal{I}_\Gamma(m))$ là toàn ánh.

*Phần 2.* Với $d = 3$, ta có $a_1 = 0$. Cho $d = 4$. Khi đó $a_1 \leq 1$. Giả sử $a_2 = 1$, khi đó $a_1 = 1$, và $H^0(\mathcal{I}(2)) \to H^0(\mathcal{I}_\Gamma(2))$ là toàn ánh. Gọi $\ell_{ij}$ là các dạng tuyến tính của các đường thẳng qua hai điểm của $\Gamma$, và đặt $q_1 = \ell_{12}\ell_{34}$, $q_2 = \ell_{13}\ell_{24}$. Không có ba điểm nào trong các điểm này nằm trên một đường thẳng, nên bốn đường thẳng đó khác nhau, và $q_1, q_2$ không có nhân tử chung. Lược đồ $V_+(q_1, q_2)$ có độ dài $4$ và chứa $\Gamma$, nên nó là $\Gamma$. Điều này cho ta dãy khớp $0 \to \mathcal{O}_H(-4) \to \mathcal{O}_H(-2)^2 \to \mathcal{I}_\Gamma \to 0$. Các nhóm $H^1(\mathcal{O}_H(m - 4))$ bằng $0$. Vậy với mỗi $m \geq 2$, không gian $H^0(\mathcal{I}_\Gamma(m))$ được sinh bởi các tích của $q_1$ và $q_2$ với các dạng bậc $m - 2$. Mọi tích này đều nâng được lên $H^0(\mathcal{I}(m))$. Vậy mọi ánh xạ $H^1(\mathcal{I}(m - 1)) \to H^1(\mathcal{I}(m))$ với $m \geq 2$ đều là các đẳng cấu, và $a_m = 1$ với mọi $m \geq 1$. Điều này trái với @thm:sfin-serre. Vậy $a_2 = 0$.

*Phần 3, giao đầy đủ.* Cho $d = 5$, khi đó $a_1 \leq 2$. Cho $m \geq 3$ và $a_{m-1} = a_m$. Khi đó $H^0(\mathcal{I}(m)) \to H^0(\mathcal{I}_\Gamma(m))$ là toàn ánh. Vì $\mathcal{I}_\Gamma$ là $3$-chính quy, phần 2 của @thm:sfin-mumford chỉ ra rằng các lát cắt của $\mathcal{I}_\Gamma(q)$ với $q \geq m$ là các tổng của các tích của các lát cắt của $\mathcal{I}_\Gamma(m)$ với các dạng. Như trước, mọi ánh xạ từ bậc $m - 1$ trở đi đều là các đẳng cấu, và $a_{m-1} = 0$. Vậy với $m \geq 3$, hoặc $a_{m-1} = 0$ hoặc $a_m < a_{m-1}$. Bây giờ cho $a_3 \neq 0$. Khi đó $a_1 = a_2 = 2$ và $a_3 = 1$.

Từ $a_1 = a_2$ suy ra ánh xạ $H^0(\mathcal{I}(2)) \to H^0(\mathcal{I}_\Gamma(2))$ là toàn ánh. Hạt nhân $H^0(\mathcal{I}(1))$ của nó bằng $0$, vì $C$ không nằm trong một mặt phẳng nào. Không gian đích có số chiều $6 - 5 = 1$. Vậy có đúng một mặt bậc hai $Q$ chứa $C$, sai khác một nhân tử. Thu hẹp $D = Q|_H$ của nó khác $0$, vì nếu trái lại thì $Q$ là một tích của các dạng tuyến tính và $C$ nằm trong một mặt phẳng. Nếu $D$ là một tích của hai dạng tuyến tính thì ba trong năm điểm nằm trên một đường thẳng. Vậy $D$ là bất khả quy, và $Q$ cũng là bất khả quy. Trong dãy ứng với $m = 3$, ta có $h^1(\mathcal{I}_\Gamma(3)) = 0$ và $h^0(\mathcal{I}_\Gamma(3)) = 10 - 5 = 5$. Vậy
$$ h^0(\mathcal{I}(3)) = h^0(\mathcal{I}(2)) + h^0(\mathcal{I}_\Gamma(3)) - a_2 + a_3 = 1 + 5 - 2 + 1 = 5 . $$
Các tích của $Q$ với các dạng tuyến tính lập thành một không gian có số chiều $4$. Vậy có một mặt bậc ba $F \supset C$ không phải là bội của $Q$, và $X = V_+(Q, F)$ là một giao đầy đủ kiểu $(2, 3)$ chứa $C$.

*Lược đồ $X \cap H$ là hữu hạn và có độ dài $6$.* Lược đồ này là $V_+(D, F|_H)$ trong $H$, và $D$ là bất khả quy. Vậy ta cần chứng minh rằng $F|_H$ không phải là bội của $D$. Giả sử $F|_H = D\ell$. Ta nâng $\ell$ lên một dạng tuyến tính trên $\mathbb{P}^3$. Khi đó $F - Q\ell = hq$ với một dạng bậc hai $q$. Đường cong $C$ là nguyên và không nằm trong $H$, nên $q$ bằng $0$ trên $C$, và $q$ là một bội của $Q$. Khi đó $F$ là một bội của $Q$, mâu thuẫn. Độ dài là $2 \cdot 3 = 6$.

*Bó iđêan của $C$ trong $X$.* Gọi $\mathcal{J}$ là hạt nhân của $\mathcal{O}_X \to \mathcal{O}_C$. Theo @thm:cpsp-intersection, $H^0(\mathcal{O}_X(m)) = 0$ với $m < 0$. Một bó khác không có giá hữu hạn thì có $H^0 \neq 0$ sau mỗi phép xoắn. Vậy $\mathcal{O}_X$ không có bó con khác không nào có giá hữu hạn, và $\mathcal{J}$ cũng vậy. Hạt nhân của $h : \mathcal{O}_X(-1) \to \mathcal{O}_X$ có giá trong tập hữu hạn $X \cap H$, nên nó bằng $0$. Vậy $h$ là đơn ánh trên $\mathcal{O}_X$, trên $\mathcal{J}$ và trên $\mathcal{O}_C$, và $\mathcal{J}/h\mathcal{J}$ là hạt nhân của $\mathcal{O}_{X \cap H} \to \mathcal{O}_\Gamma$. Độ dài của nó là $6 - 5 = 1$.

*Giá là một đường thẳng.* Vậy $\mathcal{J} \neq 0$, và giá của nó chứa một đường cong nguyên $Z$. Gọi $\mathcal{J}_Z$ là thương của $\mathcal{J}|_Z$ theo bó con gồm các lát cắt xoắn. Thương này khác $0$, và $h$ là đơn ánh trên đó, vì $X \cap H$ là hữu hạn. Đường cong $Z$ cắt $H$. Theo bổ đề Nakayama, $\mathcal{J}_Z/h\mathcal{J}_Z \neq 0$. Bó này là một thương của $\mathcal{J}/h\mathcal{J}$, nên hai bó này bằng nhau. Gọi $\mathcal{N}$ là hạt nhân của $\mathcal{J} \to \mathcal{J}_Z$. Vì $h$ là đơn ánh trên $\mathcal{J}_Z$, dãy các thương theo $h$ là khớp, và $\mathcal{N}/h\mathcal{N} = 0$. Vậy giá của $\mathcal{N}$ không cắt $H$. Khi đó giá này là hữu hạn, và $\mathcal{N} = 0$. Vậy $\mathcal{J} = \mathcal{J}_Z$ là một $\mathcal{O}_Z$-môđun không xoắn, và thớ của nó tại mỗi điểm của $Z \cap H$ khác $0$. Do đó $Z \cap H$ là một điểm $P$. Theo bổ đề Nakayama, một phần tử sinh ra $\mathcal{J}_P$, nên $\mathcal{J}_P \cong \mathcal{O}_{Z,P}$, và $\mathcal{O}_{Z,P}/h$ có độ dài $1$. Vậy $Z \cap H$ có độ dài $1$.

Với mỗi mặt phẳng $\Pi$ không chứa $Z$, độ dài của $Z \cap \Pi$ là $\chi(\mathcal{O}_Z(m)) - \chi(\mathcal{O}_Z(m - 1))$. Vậy độ dài này là cùng một số với mọi mặt phẳng như thế, và số đó là $1$. Lấy hai điểm đóng của $Z$. Mỗi mặt phẳng qua cả hai điểm đó đều chứa $Z$. Vậy $Z$ là đường thẳng $L$ qua hai điểm này. Trên $L \cong \mathbb{P}^1_k$, bó không xoắn $\mathcal{J}$ là tự do địa phương, có hạng $1$. Vậy $\mathcal{J} \cong \mathcal{O}_L(-c)$ với một $c$ nào đó, theo @thm:cpsp-splitting.

*Số $c$.* Theo @exr:sfin-regularity-intersection, bó iđêan $\mathcal{I}_X$ của $X$ trong $\mathbb{P}^3$ là $4$-chính quy. Vậy $H^1(\mathcal{I}_X(3)) = 0$, và phần 1 của @thm:sfin-mumford cho ta $H^2(\mathcal{I}_X(3)) = 0$. Khi đó dãy $0 \to \mathcal{I}_X \to \mathcal{I} \to \mathcal{J} \to 0$ cho ta
$$ a_3 = h^1(\mathcal{J}(3)) = h^1(\mathbb{P}^1, \mathcal{O}(3 - c)) . $$
Từ $a_3 = 1$, ta được $3 - c = -2$ và $c = 5$. Đường thẳng $L$ nằm trong $X$. Vậy ảnh của $\mathcal{J} \to \mathcal{O}_L$ là bó iđêan của $C \cap L$ trong $L$. Ảnh này khác $0$, vì $C$ không phải là một đường thẳng. Vậy $\mathcal{J}$ đẳng cấu với ảnh đó, và $C \cap L$ có độ dài $c = 5$.

*Mâu thuẫn.* Cho $\Pi$ là một mặt phẳng chứa $L$. Cũng như đối với $Z$, độ dài của $C \cap \Pi$ là độ dài của $C \cap H$, và bằng $5$. Lược đồ $C \cap \Pi$ chứa $C \cap L$, mà lược đồ này cũng có độ dài $5$. Vậy $C \cap \Pi = C \cap L$. Mỗi điểm đóng của $C$ nằm trong một mặt phẳng chứa $L$. Vậy mỗi điểm đó nằm trên $L$, và $C = L$ nằm trong một mặt phẳng. Đây là một mâu thuẫn, và $a_3 = 0$.

*Phần 4.* Theo @ex:sfin-regularities, đường cong $C_d$ có $\operatorname{reg}\mathcal{I}_d = d - 1$. Đường cong này là nguyên, và nó không nằm trong một mặt phẳng nào. Một định lý của Gruson, Lazarsfeld và Peskine cho ta cận $d - 1$ trong $\mathbb{P}^3$ với mọi $d$ và không cần giả thiết nào về $H$. Ta không chứng minh định lý đó ở đây. Phần mở đầu của [@giaimo2006] phát biểu định lý này cho các đường cong nguyên trong $\mathbb{P}^n$ không nằm trong một siêu phẳng nào, với cận $d + 2 - n$.
:::

::: solution exr:sfin-lean
Ta chứng minh bằng quy nạp theo $n$. Với $n = 0$, ánh xạ $d_0$ là đơn ánh, nên ảnh của nó có số chiều bằng số chiều của $V_0$. Trong bước quy nạp, số chiều của $V_{n+1}$ là tổng các số chiều của ảnh và của hạt nhân của $d_{n+1}$. Hạt nhân này là ảnh của $d_n$, và số chiều của nó triệt tiêu với tổng trước đó.

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Exact.Basic
import Mathlib.Algebra.BigOperators.Intervals

open Module

variable {K : Type*} [Field K] (V : ℕ → Type*) [∀ i, AddCommGroup (V i)]
  [∀ i, Module K (V i)] [∀ i, FiniteDimensional K (V i)]

theorem alternating_partial_sum (d : ∀ i, V i →ₗ[K] V (i + 1))
    (h0 : Function.Injective (d 0)) (hd : ∀ i, Function.Exact (d i) (d (i + 1))) (n : ℕ) :
    ∑ i ∈ Finset.range (n + 1), (-1 : ℤ) ^ i * finrank K (V i) =
      (-1) ^ n * finrank K (LinearMap.range (d n)) := by
  induction n with
  | zero => simp [LinearMap.finrank_range_of_inj h0]
  | succ n ih =>
    have hker : LinearMap.ker (d (n + 1)) = LinearMap.range (d n) :=
      LinearMap.exact_iff.mp (hd n)
    have hdim := LinearMap.finrank_range_add_finrank_ker (d (n + 1))
    rw [hker] at hdim
    rw [Finset.sum_range_succ, ih, ← hdim]
    push_cast
    ring

theorem alternating_sum_eq_zero (d : ∀ i, V i →ₗ[K] V (i + 1))
    (h0 : Function.Injective (d 0)) (hd : ∀ i, Function.Exact (d i) (d (i + 1))) (n : ℕ)
    (hn : Subsingleton (V (n + 1))) :
    ∑ i ∈ Finset.range (n + 1), (-1 : ℤ) ^ i * finrank K (V i) = 0 := by
  rw [alternating_partial_sum V d h0 hd n, finrank_zero_of_subsingleton]
  simp
```

Đối với đối đồng điều của một dãy khớp các bó, đây là tính cộng tính của $\chi$.
:::
