---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/solutions.md
source_hash: "b540e29f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cech-opening

1. Một lũy thừa $t^e$ là còn thiếu khi $m < e < 0$. Vậy không có gì còn thiếu với $m \geq -1$. Một lũy thừa thuộc cả hai tập khi $0 \leq e \leq m$, nên không có lũy thừa nào như vậy với $m \leq -1$. Với $m = -1$, cả hai khẳng định đều đúng: mỗi lũy thừa thuộc đúng một tập.
2. Một tổ hợp của các đơn thức không có số mũ âm của $y$ và không có số mũ âm của $x$ là một đa thức. Vậy các hàm thuộc cả hai là $k[x, y]$, và mọi hàm trên mặt phẳng bỏ đi gốc tọa độ là một đa thức, như trong @prop:aff-punctured.
3. Ta có $\frac{(x+y)^2}{x^2y} = \frac{1}{y} + \frac{2}{x} + \frac{y}{x^2} = \left(\frac{2}{x} + \frac{y}{x^2}\right) - \left(-\frac{1}{y}\right)$.
:::

::: answer chk:cech-complex

1. Phức có thứ tự có $4, 6, 4, 1$ số hạng, là các số tập con có $p + 1$ phần tử. Phức đầy đủ có $4^{p+1}$ số hạng: $4, 16, 64, 256$.
2. Ta có $(dc)_{iii} = c_{ii} - c_{ii} + c_{ii} = c_{ii}$, nên $c_{ii} = 0$. Khi đó $(dc)_{iji} = c_{ji} - c_{ii} + c_{ij} = c_{ji} + c_{ij}$, nên $c_{ij} = -c_{ji}$.
3. Đó là $0 \to \check{H}^1(\mathfrak{U}, \mathcal{F}) \to H^1(X, \mathcal{F}) \to H^1(U_1, \mathcal{F}) \times H^1(U_2, \mathcal{F})$, và $\check{H}^1(\mathfrak{U}, \mathcal{F})$ là đối hạt nhân của $\mathcal{F}(U_1) \times \mathcal{F}(U_2) \to \mathcal{F}(U_{12})$. Đây là phần của dãy Mayer-Vietoris quanh cấu xạ nối thứ nhất.
:::

::: answer chk:cech-affine

1. Ta cần $\frac{u}{6} + \frac{v}{10} + \frac{w}{15} = \frac{1}{30}$, tức là $5u + 3v + 2w = 1$. Một nghiệm là $u = 1$, $v = -2$, $w = 1$: $\frac{1}{6} - \frac{1}{5} + \frac{1}{15} = \frac{1}{30}$. Điều này cho thấy phần tử $\frac{1}{30}$ thuộc ảnh của ánh xạ cuối cùng của phức, ánh xạ này là toàn ánh lên $\mathbb{Z}[\frac{1}{30}]$.
2. Ở bước 1. Lớp đó trở thành $0$ trên các tập của một phủ nào đó gồm các tập mở cơ bản, và ta cần một phủ hữu hạn, vì @lem:cech-standard nói về hữu hạn phần tử.
3. Với $n = 1$, phần tử $f_1$ sinh ra $A$, nên nó khả nghịch. Dãy là $0 \to M \to M_{f_1} \to 0$, và dãy này khớp vì $M \to M_{f_1}$ là một đẳng cấu.
:::

::: answer chk:cech-covers

1. Không. Trong một lược đồ tách, mọi phần giao của các tập mở afin là afin. Vậy ba tập sẽ cho ta $H^3(X, \mathcal{F}) = 0$ theo @cor:cech-bound.
2. Ta cần $-j < m < 0$ và $j \leq 3$: $x^2y^{-1}$, $x^3y^{-1}$ và $x^3y^{-2}$.
3. Phần giao $U_1 \cap U_2$ là mặt phẳng bỏ đi gốc tọa độ, và $H^1$ của nó khác $0$. Vậy giả thiết của @lem:cech-low không đúng với $i = 2$ và $q = 1$. Thật ra $\kappa^2 : 0 \to H^2(X, \mathcal{O}_X)$ không là toàn ánh.
:::

::: answer chk:cech-criterion

1. Vì $15 = 1$ trong $\mathbb{F}_7$, ta có thể lấy $f = 15$. Khi đó $X_f = D(15) = U$. Một lựa chọn khác là $f = 15 \cdot 8 = 120$, và khi đó $X_f = D(30)$ nhỏ hơn $U$.
2. Thứ nhất, cho sự tồn tại của các điểm đóng: một xích giảm các tập đóng khác rỗng có phần giao khác rỗng. Thứ hai, cho việc chọn hữu hạn tập $X_{f_i}$ phủ $X$.
3. Bó $\mathcal{I} = \mathcal{O}_X$ là một bó iđêan, và $H^1(X, \mathcal{O}_X)$ có cơ sở $t^{-1}, t^{-2}, \dots$ theo @ex:cech-doubled.
:::

::: answer chk:cech-direct-image

1. Cấu xạ $f$ là afin, nên $R^1f_\ast\mathcal{O} = 0$. Bó $f_\ast\mathcal{O}$ ứng với $k[t]$-môđun $k[t, t^{-1}]$. Môđun này không hữu hạn sinh, nên $f_\ast\mathcal{O}$ không mạch lạc.
2. Ta cần $5 \leq 2g + 2$, nên $g \geq 2$. Với $g = 2$, ta được $h^1(C, \mathcal{O}_C) = 2$.
3. Theo công thức chiếu, $f_\ast f^\ast\mathcal{O}(1) \cong \mathcal{O}(1) \oplus \mathcal{O}(-g)$. Với $g = 1$, điều này cho ta $h^0 = 2$ và $h^1 = 0$. Với $g = 2$, nó cho ta $h^0 = 2$ và $h^1 = 1$.
:::

::: answer chk:cech-flat-base-change

1. Vì $\mathbb{Q}$ phẳng trên $\mathbb{Z}$, $H^i(X_{\mathbb{Q}}, \mathcal{F}_{\mathbb{Q}}) = \mathbb{Q} \otimes H^i(X, \mathcal{F})$. Lớp $\alpha$ được gửi đến $1 \otimes \alpha = \frac{1}{6} \otimes 6\alpha = 0$.
2. Đồng cấu thứ nhất là phẳng và không phẳng trung thành, vì $\mathbb{Z}/2 \otimes \mathbb{Q} = 0$. Đồng cấu thứ hai là phẳng trung thành. Nó là phẳng, và nếu $N[\frac{1}{2}] = 0$ và $N[\frac{1}{3}] = 0$ thì mỗi $x \in N$ bị một $2^m$ nào đó và một $3^m$ nào đó triệt tiêu, nên $x = 0$.
3. Vế trái là $H^1(X, \mathcal{O}_X)/x$. Môđun này bằng $0$, vì $x^{-a}y^{-b} = x \cdot x^{-a-1}y^{-b}$. Vế phải bằng $0$, vì $X_0$ là afin. Vậy ánh xạ là một đẳng cấu với $i = 1$.
:::

::: answer chk:cech-products

1. Một cách địa phương, bó $\mathcal{L}$ có một phần tử sinh $e$, và $\tau(ae \otimes be) = be \otimes ae = ae \otimes be$. Vậy $\tau$ là ánh xạ đồng nhất của $\mathcal{L}^{\otimes 2}$. Với $p = q = 1$, ta được $\alpha \cup \alpha = -\alpha \cup \alpha$, nên $2(\alpha \cup \alpha) = 0$, và $2$ khả nghịch.
2. Với $\mathcal{O}(2, -4)$, các số là $0, 3 \cdot 3 = 9, 0$. Với $\mathcal{O}(-3, -3)$, chúng là $0, 0, 2 \cdot 2 = 4$. Với $\mathcal{O}(-1, 7)$, cả ba số bằng $0$.
3. Ta dùng công thức Künneth hai lần. Các thừa số chỉ có đối đồng điều ở các bậc $1$, $1$ và $0$, với các số chiều $1$, $1$ và $2$. Vậy chỉ $H^2$ khác $0$, và số chiều của nó là $2$.
:::

## Bài tập

::: solution exr:cech-one-set
Phức có thứ tự có một dãy tăng, nên nó là $\mathcal{G}(X)$ ở bậc $0$, và $\check{H}^0 = \mathcal{G}(X)$ là nhóm duy nhất có thể khác không.

Phức đầy đủ có một dãy $(1, \dots, 1)$ ở mỗi bậc, nên mọi số hạng của nó là $\mathcal{G}(X)$. Vi phân từ bậc $p$ đến bậc $p + 1$ là phép nhân với $\sum_{k=0}^{p+1} (-1)^k$. Tổng này bằng $0$ khi $p$ chẵn và bằng $1$ khi $p$ lẻ. Vậy phức là
$$ \mathcal{G}(X) \xrightarrow{0} \mathcal{G}(X) \xrightarrow{1} \mathcal{G}(X) \xrightarrow{0} \mathcal{G}(X) \xrightarrow{1} \cdots , $$
và một lần nữa chỉ còn lại $H^0 = \mathcal{G}(X)$, như @prop:cech-alternating khẳng định.
:::

::: solution exr:cech-degree-zero

1. Một đối chu trình bậc $0$ là một họ $(c_i)$ có $c_j - c_i = 0$ trên $U_i \cap U_j$ với $i < j$. Theo điều kiện của bó, các họ như vậy là các họ $c_i = s|_{U_i}$ với đúng một $s \in \Gamma(X, \mathcal{F})$.
2. Hai tập của phủ không giao nhau. Vi phân là $\mathbb{Z}^2 \to \mathcal{G}(\varnothing)$, $(c_1, c_2) \mapsto c_2 - c_1$. Với $\mathcal{G}(\varnothing) = 0$, ta được $\check{H}^0 = \mathbb{Z}^2$, mặc dù $\mathcal{G}(X) = \mathbb{Z}$. Với $\mathcal{G}(\varnothing) = \mathbb{Z}$, ta được $\check{H}^0 = \mathbb{Z}$, gồm các cặp $(c, c)$, và $\check{H}^1 = 0$. Bó hóa của cả hai tiền bó có $\Gamma = \mathbb{Z}^2$.
:::

::: solution exr:cech-minus-four
Các đơn thức còn thiếu $x^{-a}y^{-b}$ với $a, b \geq 1$ và $a + b = 4$ là $e_1 = x^{-1}y^{-3}$, $e_2 = x^{-2}y^{-2}$ và $e_3 = x^{-3}y^{-1}$. Ta có
$$ \frac{(x+y)^2}{x^3y^3} = \frac{1}{xy^3} + \frac{2}{x^2y^2} + \frac{1}{x^3y} = e_1 + 2e_2 + e_3 . $$
Cơ sở đối với $\mathcal{O}(-3)$ là $f_1 = x^{-1}y^{-2}$, $f_2 = x^{-2}y^{-1}$. Một tích mà đơn thức thu được không phải là đơn thức còn thiếu thì bằng $0$. Vậy $xe_1 = 0$, $ye_1 = f_1$, $xe_2 = f_1$, $ye_2 = f_2$, $xe_3 = f_2$ và $ye_3 = 0$. Ma trận của $x + y$ là
$$ \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix} , $$
nó có hạng $2$, và hạt nhân có cơ sở $e_1 - e_2 + e_3$.
:::

::: solution exr:cech-punctured-module
Ta có $x \cdot x^{-a}y^{-b} = x^{-(a-1)}y^{-b}$ với $a \geq 2$, và $x \cdot x^{-1}y^{-b} = 0$, vì $y^{-b}$ là một hàm trên $D(y)$. Với $y$ cũng như vậy.

Một phần tử của $N$ là một tổ hợp hữu hạn các phần tử cơ sở $x^{-a}y^{-b}$ với $a, b \leq m$, trong đó $m$ là một số nào đó. Mỗi đơn thức bậc $2m$ theo $x$ và $y$ có một số mũ $\geq m$, nên nó triệt tiêu phần tử đó. Do đó $(x, y)^{2m}$ triệt tiêu phần tử đó. Nếu $N$ có hữu hạn phần tử sinh thì một lũy thừa $(x, y)^{2m}$ sẽ triệt tiêu toàn bộ $N$. Nhưng $x^{2m}$ không triệt tiêu $x^{-2m-1}y^{-1}$.

Giả sử $n = \sum c_{ab}x^{-a}y^{-b}$ có $xn = 0$. Các phần tử $x \cdot x^{-a}y^{-b}$ với $a \geq 2$ là các phần tử cơ sở khác nhau, nên $c_{ab} = 0$ với $a \geq 2$. Tương tự, $yn = 0$ cho ta $c_{ab} = 0$ với $b \geq 2$. Vậy $n = c_{11}\frac{1}{xy}$.
:::

::: solution exr:cech-two-sets
Cả năm lược đồ đều là tách. Vậy một phủ gồm hai tập mở afin cho ta $H^i = 0$ với $i \geq 2$ và với các bó tựa mạch lạc, theo @cor:cech-bound.

Đường thẳng $\mathbb{P}^1$ có hai tập chuẩn, $\mathbb{A}^2 \setminus \{0\} = D(x) \cup D(y)$, và đường cong bậc ba là hợp của các phần có $z \neq 0$ và $y \neq 0$ của nó, theo @ex:cech-plane-curve. Với ba lược đồ này, câu trả lời là “có”.

Với $\mathbb{A}^3 \setminus \{0\}$, câu trả lời là “không”, vì $H^2(\mathcal{O}) \neq 0$ theo @ex:cech-three-pieces. Với $\mathbb{P}^1 \times \mathbb{P}^1$, câu trả lời là “không”, vì $h^2(\mathcal{O}(-2, -2)) = 1$ theo @ex:cech-quadric.
:::

::: solution exr:cech-three-sets
Gọi phủ thứ nhất là $\mathfrak{V}$, và đặt $\mathfrak{U} = (V_1, V_2)$. Khi đó $\mathfrak{U}$ là một phép làm mịn của $\mathfrak{V}$ theo $\lambda(1) = 1$ và $\lambda(2) = 2$. Ánh xạ $\lambda^\ast$ bỏ đi các thành phần có chỉ số $3$, và $\kappa_{\mathfrak{U}}\lambda^\ast = \kappa_{\mathfrak{V}}$ theo @prop:cech-map. Cả hai phủ là afin và $\mathbb{P}^1_k$ là tách, nên cả hai ánh xạ $\kappa$ là đẳng cấu theo @thm:cech-compare. Do đó $\lambda^\ast$ là một đẳng cấu trên $\check{H}^p$. Ta không suy ra được điều này từ @prop:cech-refinement: tập $V_3$ không chứa trong $V_1$ và cũng không chứa trong $V_2$, nên $\mathfrak{V}$ không phải là một phép làm mịn của $\mathfrak{U}$.

Hai phân thức có các mẫu số $y(x + y)$ và $x(x + y)$ cộng lại bằng $c_{12}$:
$$ \frac{1}{xy} = \frac{x + y}{xy(x + y)} = \frac{1}{y(x + y)} + \frac{1}{x(x + y)} . $$
Lấy $c_{12} = \frac{1}{xy}$, $c_{13} = \frac{1}{x(x + y)}$ và $c_{23} = -\frac{1}{y(x + y)}$. Mỗi $c_{ij}$ là một lát cắt trên $V_i \cap V_j$, và $c_{23} - c_{13} + c_{12} = 0$ theo đồng nhất thức đó.
:::

::: solution exr:cech-own-cover
Theo @exr:cech-one-set, $\check{H}^1(\mathfrak{V}, \mathcal{O}_X) = 0$. Nhưng $H^1(X, \mathcal{O}_X)$ có cơ sở $x^{-a}y^{-b}$ với $a, b \geq 1$. Giả thiết về các phần giao đã không đúng ngay với một tập duy nhất của phủ: $X$ không afin.

Với $\mathfrak{W}$, ta có $X \cap D(x) = D(x)$, và phức có thứ tự là $\mathcal{O}(X) \times \mathcal{O}(D(x)) \to \mathcal{O}(D(x))$, $(c_1, c_2) \mapsto c_2 - c_1$. Ánh xạ này là toàn ánh, nên $\check{H}^1(\mathfrak{W}, \mathcal{O}_X) = 0$. Ta cũng thấy điều này từ @prop:cech-refinement, vì mỗi phủ trong hai phủ $\mathfrak{V}$ và $\mathfrak{W}$ là một phép làm mịn của phủ kia.
:::

::: solution exr:cech-punctured-space
Lấy phủ gồm các tập $U_i = D(x_i)$. Mọi phần giao là afin, nên @thm:cech-compare áp dụng được. Như trong @ex:cech-three-pieces, phức là tổng trực tiếp của các phức nhỏ, mỗi $(a_1, \dots, a_n) \in \mathbb{Z}^n$ ứng với một phức nhỏ. Gọi $N$ là tập các vị trí có số mũ âm. Phức nhỏ có một bản sao của $k$ với mỗi tập khác rỗng $T = \{i_0, \dots, i_p\}$ có $N \subseteq T$.

1. *Trường hợp $N = \{1, \dots, n\}$.* Chỉ có $T = N$ xuất hiện. Đối đồng điều là $k$ ở bậc $n - 1$.
2. *Trường hợp $N$ không phải là toàn bộ tập đó.* Chọn $j \notin N$. Ta dùng các đối xích thay phiên và $(hc)_{i_0 \dots i_{p-1}} = c_{j i_0 \dots i_{p-1}}$ với $p \geq 1$. Điều này có nghĩa, vì $N \subseteq T \cup \{j\}$ khi và chỉ khi $N \subseteq T$. Phép tính @eq:cech-homotopy cho ta $hd + dh = 1$ ở các bậc $p \geq 1$. Vậy chỉ bậc $0$ có thể có đối đồng điều. Ở đó, một đối chu trình là một họ các hằng số bằng nhau $c_i$ khi $N = \varnothing$. Khi $N \neq \varnothing$, ta có $c_j = 0$, và $0 = (dc)_{ji} = c_i - c_j$ cho ta $c = 0$.

Vậy $H^0$ có cơ sở gồm các đơn thức không có số mũ âm, $H^{n-1}$ có cơ sở gồm các đơn thức chỉ có số mũ âm, và mọi nhóm khác bằng $0$.

Có $n$ tập $D(x_i)$, và chúng phủ $X$. Lược đồ $X$ là tách. Nếu $r < n$ tập mở afin phủ được nó thì $H^{n-1}(X, \mathcal{O}_X) = 0$ theo @cor:cech-bound. Vậy $n$ là số nhỏ nhất.
:::

::: solution exr:cech-complements

1. Cho $X = \mathbb{P}^2_k \setminus V_+(F)$ và $F = \sum a_m m$ với $a_m \in k$, lấy trên các đơn thức $m$ bậc $d$. Các hàm $m/F$ trên $X$ thỏa mãn $\sum a_m \cdot (m/F) = 1$, nên chúng sinh ra iđêan $\Gamma(X, \mathcal{O}_X)$. Tập mà trên đó $m/F$ khả nghịch là $X \cap D_+(m)$. Vì $d \geq 1$, một trong các biến là ước của $m$, chẳng hạn $x$. Vậy tập này là phần của tập afin $D_+(x)$ mà trên đó hàm $mF/x^{2d}$ khả nghịch, và nó là afin. Theo @thm:schm-affine-criterion, $X$ là afin.
2. Cho $X$ là phần bù của điểm đó. Các tập afin $D_+(y)$ và $D_+(z)$ phủ $X$, và $X$ là tách. Vậy $H^1(X, \mathcal{O}_X)$ là đối hạt nhân của phức Čech. Các hàm trên $D_+(yz)$ là các tổ hợp của những đơn thức bậc $0$ có số mũ của $x$ không âm. Trên $D_+(y)$, số mũ của $z$ cũng không âm, và trên $D_+(z)$, số mũ của $y$ cũng không âm. Trong $\frac{x^2}{yz}$, cả hai số mũ đều âm. Vậy lớp của nó khác $0$, và $X$ không afin theo @thm:cech-affine.
:::

::: solution exr:cech-closed

1. Cho $i : Z \to X$ là phép bao hàm và $\mathcal{G}$ là tựa mạch lạc trên $Z$. Khi đó $i_\ast\mathcal{G}$ là tựa mạch lạc (@thm:qcoh-direct-image). Theo @eq:shfc-closed và @thm:cech-affine, $H^1(Z, \mathcal{G}) \cong H^1(X, i_\ast\mathcal{G}) = 0$. Không gian $Z$ là đóng trong một không gian tựa compact, nên nó là tựa compact. Theo @thm:cech-serre-criterion, $Z$ là afin.
2. Các tập $D(h) \subseteq V_j$ với $h \in \Gamma(V_j, \mathcal{O}_X)$ là một cơ sở của $X$. Tập $f^{-1}(D(h))$ là một tập mở cơ bản của lược đồ afin $f^{-1}(V_j)$, nên nó là afin. Do đó $R^if_\ast\mathcal{G} = 0$ với $i > 0$ và với $\mathcal{G}$ tựa mạch lạc trên $Z$, theo lập luận của @cor:cech-affine-morphism. Vậy $H^1(Z, \mathcal{G}) \cong H^1(X, f_\ast\mathcal{G})$ theo @cor:shfc-leray. Chỉ cần hữu hạn tập $V_j$ là đủ phủ $X$. Vậy $Z$ là tựa compact, $f$ là tựa compact và tựa tách, $f_\ast\mathcal{G}$ là tựa mạch lạc, và $H^1(X, f_\ast\mathcal{G}) = 0$. Theo tiêu chuẩn đó, $Z$ là afin.
:::

::: solution exr:cech-quadric-cup
Theo @thm:cech-kunneth, $H^1(Q, \mathcal{O}(-2, 0)) = H^1(\mathcal{O}(-2)) \otimes H^0(\mathcal{O})$ có phần tử sinh $\alpha = \mathrm{pr}_1^\ast a$, trong đó $a$ là lớp của $\frac{1}{x_0x_1}$. Tương tự, $\beta = \mathrm{pr}_2^\ast b$, trong đó $b$ là lớp của $\frac{1}{y_0y_1}$, sinh ra $H^1(Q, \mathcal{O}(0, -2))$. Với $n = 2$, công thức Künneth có một số hạng $H^1(\mathcal{O}(-2)) \otimes H^1(\mathcal{O}(-2))$, và $a \otimes b$ được gửi đến $\alpha \cup \beta$. Vậy tích khác $0$, và $H^2(Q, \mathcal{O}(-2, -2))$ có số chiều $1$.

Ta sắp thứ tự các cặp theo $(0,0) < (0,1) < (1,0) < (1,1)$. Trên bộ ba $(i_0, j_0) < (i_1, j_1) < (i_2, j_2)$, tích có giá trị $a_{i_0i_1}b_{j_1j_2}$, với $a_{ii} = 0$ và $b_{jj} = 0$.

| bộ ba | $a_{i_0i_1}$ | $b_{j_1j_2}$ | tích |
| --- | --- | --- | --- |
| $(0,0), (0,1), (1,0)$ | $a_{00} = 0$ | $b_{10}$ | $0$ |
| $(0,0), (0,1), (1,1)$ | $a_{00} = 0$ | $b_{11} = 0$ | $0$ |
| $(0,0), (1,0), (1,1)$ | $a_{01}$ | $b_{01}$ | $\frac{1}{x_0x_1y_0y_1}$ |
| $(0,1), (1,0), (1,1)$ | $a_{01}$ | $b_{01}$ | $\frac{1}{x_0x_1y_0y_1}$ |

Cuối cùng, $\alpha \cup \alpha = \mathrm{pr}_1^\ast(a \cup a)$ theo @prop:cech-cup, và $a \cup a$ thuộc $H^2(\mathbb{P}^1_k, \mathcal{O}(-4)) = 0$. Vậy $\alpha \cup \alpha = 0$.
:::

::: solution exr:cech-projection-fails
Bó $\kappa(0)$ bằng $0$ ở ngoài gốc tọa độ. Vậy $j^\ast\kappa(0) = 0$, và vế phải bằng $0$ với mọi $i$.

Với $i = 0$, vế trái là $j_\ast\mathcal{O} \otimes \kappa(0) = \mathcal{O} \otimes \kappa(0) = \kappa(0) \neq 0$. Vậy $\pi^0$ không là đơn ánh.

Với $i = 1$, gọi $N$ là môđun của $R^1j_\ast\mathcal{O}$. Vế trái ứng với $N/(x, y)N$. Mỗi phần tử cơ sở là $x^{-a}y^{-b} = x \cdot x^{-a-1}y^{-b}$, nên $N = xN$ và vế trái bằng $0$. Ánh xạ $\pi^1 : 0 \to 0$ là một đẳng cấu. Với $i \geq 2$, cả hai vế cũng bằng $0$, vì hai tập afin phủ mặt phẳng bỏ đi gốc tọa độ.
:::

::: solution exr:cech-curves
Các lát cắt của $f^\ast\mathcal{O}(m)$ trên phần giao là $x^m$ nhân với các tổ hợp của $t^e$ và $wt^e$ với $e \in \mathbb{Z}$. Trên mảnh thứ nhất, ta có $e \geq 0$ cho cả hai loại. Trên mảnh thứ hai, ta có $e \leq m$ cho $t^e$ và $e \leq m - g - 1$ cho $wt^e$, như trong @ex:cech-double-cover. Ma trận có một hàng cho mỗi đơn thức trên một mảnh, và hàng đó có một phần tử $1$ ở cột của đơn thức đó. (Dấu của $c_1 - c_0$ không làm thay đổi hạng.) Nếu hạng của ma trận là $r$ thì $h^0$ là số hàng trừ $r$, và $h^1$ là số cột trừ $r$.

Hữu hạn đơn thức là đủ. Với $|e| > |m| + g + 1$, đơn thức xuất hiện trên đúng một trong hai mảnh. Vậy nó thêm một hàng, một cột và thêm một vào hạng, và nó không làm thay đổi $h^0$ và $h^1$.

```go file=examples/G14/cech/cech.go region=double
bound := max(m, -m) + g + 2 // the monomials t^e and w t^e with |e| <= bound
size := 2 * (2*bound + 1)
unit := func(e, w int) []int {
    row := make([]int, size)
    row[2*(e+bound)+w] = 1
    return row
}
var rows [][]int
for e := 0; e <= bound; e++ { // functions on the first piece
    rows = append(rows, unit(e, 0), unit(e, 1))
}
for n := 0; m-n >= -bound; n++ { // t^m u^n on the second piece
    rows = append(rows, unit(m-n, 0))
}
for n := 0; m-g-1-n >= -bound; n++ { // t^m v u^n on the second piece
    rows = append(rows, unit(m-g-1-n, 1))
}
count := len(rows)
rank := Rank(p, rows)
return count - rank, size - rank
```

Đa thức $q$ không xuất hiện trong ma trận. Nó chỉ có mặt khi ta nhân hai hàm có $w$, vì $w^2 = q$. Vậy các số chỉ phụ thuộc vào $g$ và $m$. Với $m = 0$, mọi $h^0$ bằng $1$, và

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- |
| $g = h^1$ | 1 | 1 | 2 | 2 | 3 | 3 |

Với $n = 5$, tức là $g = 2$, chương trình cho ta

| $m$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0$ | 0 | 0 | 0 | 1 | 2 | 3 | 5 | 7 | 9 |
| $h^1$ | 7 | 5 | 3 | 2 | 1 | 0 | 0 | 0 | 0 |

Điều này phù hợp với $f_\ast f^\ast\mathcal{O}(m) \cong \mathcal{O}(m) \oplus \mathcal{O}(m - 3)$. Trong mọi cột, $h^0 - h^1 = 2m - 1$.
:::

::: solution exr:cech-chevalley
*Phần 1.* Với một lược đồ con đóng $Z$ của $Y$, cấu xạ $X \times_Y Z \to Z$ là hữu hạn và toàn ánh, và $X \times_Y Z$ là một lược đồ con đóng của $X$, nên nó là afin. Nếu $Y$ không afin thì trong các tập đóng mang một lược đồ con đóng không afin có một tập cực tiểu, vì $Y$ là Noether. Ta thay $Y$ bởi lược đồ con này. Khi đó mọi lược đồ con đóng có tập nền nhỏ hơn đều là afin. Theo @cor:cech-reduced, ta có thể thay $Y$ bởi $Y_{\mathrm{red}}$.

Cho $Y$ là rút gọn và có nhiều hơn một thành phần bất khả quy. Gọi $Y_1$ là một trong các thành phần đó và $Y_2$ là hợp của các thành phần còn lại, với các bó iđêan rút gọn $\mathcal{I}_1$ và $\mathcal{I}_2$. Vì $Y$ là rút gọn, $\mathcal{I}_1\mathcal{I}_2 \subseteq \mathcal{I}_1 \cap \mathcal{I}_2 = 0$. Cho $\mathcal{F}$ là tựa mạch lạc trên $Y$. Trong dãy
$$ 0 \to \mathcal{I}_1\mathcal{F} \to \mathcal{F} \to \mathcal{F}/\mathcal{I}_1\mathcal{F} \to 0 $$
iđêan $\mathcal{I}_2$ triệt tiêu bó đầu, và $\mathcal{I}_1$ triệt tiêu bó cuối. Vậy chúng là các ảnh trực tiếp của các bó tựa mạch lạc trên $Y_2$ và $Y_1$, và hai lược đồ này là afin. Theo @eq:shfc-closed và @thm:cech-affine, cả hai bó có $H^1 = 0$. Vậy $H^1(Y, \mathcal{F}) = 0$, và $Y$ là afin theo @thm:cech-serre-criterion.

*Phần 2.* Bây giờ $Y$ là nguyên với điểm tổng quát $\eta$. Có một $x \in X$ nằm trên $\eta$. Gọi $X' \subseteq X$ là bao đóng của $x$ với cấu trúc rút gọn. Nó là nguyên và afin, và $X' \to Y$ là hữu hạn. Ảnh của nó là đóng và chứa $\eta$, nên ảnh đó là $Y$. Ta thay $X$ bởi $X'$, nên $X = \operatorname{Spec} B$ với một miền nguyên $B$. Thớ trên $\eta$ là phổ của một $K(Y)$-đại số hữu hạn là miền nguyên, nên nó là trường $K(X)$, và $K(X)$ là hữu hạn trên $K(Y)$. Không gian con trên $K(Y)$ sinh bởi $B$ trong $K(X)$ là một vành nằm giữa $K(Y)$ và $K(X)$, nên nó là một trường. Nó chứa $B$, nên nó là $K(X)$. Do đó có $b_1, \dots, b_r \in B$ tạo thành một cơ sở của $K(X)$ trên $K(Y)$, và $r \geq 1$. Đặt
$$ u : \mathcal{O}_Y^r \to f_\ast\mathcal{O}_X , \qquad (a_1, \dots, a_r) \mapsto \sum a_ib_i . $$
Đây là một đẳng cấu tại $\eta$. Nó là đơn ánh, vì các $b_i$ độc lập trên $K(Y)$.

*Phần 3.* Đặt $\mathcal{A} = f_\ast\mathcal{O}_X$, một bó mạch lạc, vì $f$ là hữu hạn. Bó $\mathcal{H} = \mathcal{H}om(\mathcal{A}, \mathcal{F})$ là mạch lạc. Nó là một môđun trên $\mathcal{A}$ theo $(a\varphi)(b) = \varphi(ab)$. Vì $f$ là afin, $\mathcal{H} = f_\ast\mathcal{G}$ với một bó tựa mạch lạc $\mathcal{G}$ trên $X$. Theo @cor:cech-affine-morphism, $H^i(Y, \mathcal{H}) \cong H^i(X, \mathcal{G}) = 0$ với $i > 0$.

Phép hợp thành với $u$ là một cấu xạ $u^\ast : \mathcal{H} \to \mathcal{H}om(\mathcal{O}_Y^r, \mathcal{F}) = \mathcal{F}^r$. Gọi $\mathcal{K}$ là hạt nhân, $\mathcal{M}$ là ảnh và $\mathcal{Q}$ là đối hạt nhân của nó. Các bó $\mathcal{K}$ và $\mathcal{Q}$ là mạch lạc, và các thớ của chúng tại $\eta$ bằng $0$. Vậy mỗi bó bị triệt tiêu bởi một bó iđêan có lược đồ con đóng không chứa $\eta$. Lược đồ con này là afin theo phần 1, và như trước, $H^i(Y, \mathcal{K}) = H^i(Y, \mathcal{Q}) = 0$ với $i > 0$. Hai dãy
$$ 0 \to \mathcal{K} \to \mathcal{H} \to \mathcal{M} \to 0 , \qquad 0 \to \mathcal{M} \to \mathcal{F}^r \to \mathcal{Q} \to 0 $$
trước hết cho ta $H^1(Y, \mathcal{M}) = 0$, nhóm này nằm giữa $H^1(Y, \mathcal{H})$ và $H^2(Y, \mathcal{K})$. Sau đó chúng cho ta $H^1(Y, \mathcal{F}^r) = 0$, nhóm này nằm giữa $H^1(Y, \mathcal{M})$ và $H^1(Y, \mathcal{Q})$. Vậy $H^1(Y, \mathcal{F})^r = 0$ và $H^1(Y, \mathcal{F}) = 0$ với mọi bó mạch lạc, nói riêng với mọi bó iđêan mạch lạc. Theo @thm:cech-serre-criterion, $Y$ là afin.
:::

::: solution exr:cech-codimension-two
Gọi $K$ là trường các thương của $A$. Các ánh xạ thu hẹp của $\mathcal{O}_U$ là đơn ánh, và $A \subseteq \Gamma(U, \mathcal{O}_U) \subseteq K$. Mỗi iđêan nguyên tố $\mathfrak{p}$ có độ cao $1$ là một điểm của $U$, nên $\Gamma(U, \mathcal{O}_U) \subseteq A_{\mathfrak{p}}$. Theo @eq:lbd-intersection, phần giao của các vành này là $A$. Vậy $\Gamma(U, \mathcal{O}_U) = A$.

Nếu $U$ là afin thì phép bao hàm $U \to \operatorname{Spec} A$ sẽ ứng với đồng cấu vành $A \to \Gamma(U, \mathcal{O}_U)$, và đồng cấu này là một đẳng cấu. Vậy $U = \operatorname{Spec} A$, và $Z$ sẽ rỗng.

Với ví dụ, ta gửi $x \mapsto s^2$, $y \mapsto t^2$ và $z \mapsto st$. Cơ sở $x^iy^j$, $x^iy^jz$ của $A$ được gửi đến các đơn thức khác nhau $s^{2i}t^{2j}$, $s^{2i+1}t^{2j+1}$. Vậy $A$ là vành các đa thức trong $k[s, t]$ chỉ có các đơn thức $s^at^b$ có bậc $a + b$ chẵn. Vành này là chuẩn tắc. Thật vậy, cho $h \in \operatorname{Frac} A$ là nguyên trên $A$. Khi đó $h \in k[s, t]$, vì vành này là chuẩn tắc. Viết $h = h_0 + h_1$ với các phần có bậc chẵn và bậc lẻ, và $bh = c$ với $b, c \in A$ và $b \neq 0$. Phần có bậc lẻ của $bh$ là $bh_1 = 0$, nên $h = h_0 \in A$. Vành $k[s, t]$ là nguyên trên $A$, nên $\dim A = 2$, và gốc tọa độ là một iđêan cực đại có độ cao $2$.

Các tập $D(x)$ và $D(y)$ phủ $U$, vì $z^2 = xy$. Các hàm trên $D(xy)$ là các tổ hợp của $s^at^b$ với $a + b$ chẵn. Trên $D(x)$, ta có $b \geq 0$, và trên $D(y)$, ta có $a \geq 0$. Vậy $\frac{1}{z} = s^{-1}t^{-1}$ không phải là hiệu của các hàm trên $D(x)$ và $D(y)$, và lớp của nó trong $H^1(U, \mathcal{O}_U)$ khác $0$.
:::

::: solution exr:cech-affine-factor

1. Cấu xạ $p$ là một phép đổi cơ sở của $\operatorname{Spec} B \to \operatorname{Spec} k$, nên nó là afin, và ta có thể dùng @cor:cech-affine-morphism. Với $\mathcal{F} = \mathcal{G} \boxtimes \widetilde{N}$, ta có $p_\ast\mathcal{F} = \mathcal{G} \otimes_k N$ theo @eq:cech-box. Một cơ sở của $N$ trên $k$ làm cho bó này thành một tổng trực tiếp các bản sao của $\mathcal{G}$. Vậy $H^i(X \times_k \operatorname{Spec} B, \mathcal{G} \boxtimes \widetilde{N}) \cong H^i(X, \mathcal{G}) \otimes_k N$ theo phần 2 của @prop:cech-localize. Đây là công thức Künneth cho một thừa số afin.
2. Hàm $x^2 - sy^2$ là một lát cắt của $\mathcal{O}(2) \boxtimes \mathcal{O}$, và tích là một lược đồ nguyên. Vậy
$$ 0 \to \mathcal{O}(-2) \boxtimes \mathcal{O} \xrightarrow{\ x^2 - sy^2\ } \mathcal{O} \to \mathcal{O}_D \to 0 $$
là khớp. Theo phần 1, $H^1$ của bó thứ nhất là $k[s] \cdot \frac{1}{xy}$, còn $H^0$ của nó bằng $0$, và $H^1$ của bó thứ hai bằng $0$. Ta được $0 \to k[s] \to \Gamma(D, \mathcal{O}_D) \xrightarrow{\delta} k[s] \cdot \frac{1}{xy} \to 0$. Vậy $\Gamma(D, \mathcal{O}_D)$ là tự do hạng $2$ trên $k[s]$.

Một cách trực tiếp: với $y = 0$, phương trình cho ta $x = 0$, và điều này không thể xảy ra trên $\mathbb{P}^1$. Vậy $D$ chứa trong phần có $y \neq 0$, và với $u = x/y$, nó là $\operatorname{Spec} k[s, u]/(u^2 - s) = \operatorname{Spec} k[u]$. Cơ sở trên $k[s] = k[u^2]$ là $1, u$. Hàm $u$ nâng lên thành $\frac{x}{y}$ trên phần có $y \neq 0$ và thành $\frac{sy}{x}$ trên phần có $x \neq 0$. Hiệu là $\frac{x}{y} - \frac{sy}{x} = \frac{x^2 - sy^2}{xy}$. Vậy $\delta(u) = \pm\frac{1}{xy}$, là phần tử sinh.
:::

::: solution exr:cech-two-planes
Ví dụ này đã được biết. Các bước và chứng minh ở đây do ta tự viết.

1. Ta có $U_1 \cap U_2 = U$ và $U_1 \cup U_2 = \mathbb{A}^4_k \setminus (P_1 \cap P_2) = \mathbb{A}^4_k \setminus \{0\}$. Các tập $D(x)$ và $D(y)$ phủ $U_1$, và $D(z)$ và $D(w)$ phủ $U_2$. Vậy $H^i(U_1, \mathcal{O}) = H^i(U_2, \mathcal{O}) = 0$ với $i \geq 2$ theo @cor:cech-bound.
2. Trong dãy Mayer-Vietoris
$$ H^2(U_1, \mathcal{O}) \oplus H^2(U_2, \mathcal{O}) \to H^2(U, \mathcal{O}) \to H^3(\mathbb{A}^4_k \setminus \{0\}, \mathcal{O}) \to H^3(U_1, \mathcal{O}) \oplus H^3(U_2, \mathcal{O}) $$
hai đầu bằng $0$. Nhóm thứ ba khác $0$ theo @exr:cech-punctured-space với $n = 4$. Nó có cơ sở $x^{-a}y^{-b}z^{-c}w^{-d}$ với mọi số mũ của các mẫu số ít nhất là $1$.

3. Nếu $P_1 \cup P_2 = V(f, g)$ thì $U = D(f) \cup D(g)$, và $D(f) \cap D(g) = D(fg)$. Vậy $H^2(U, \mathcal{O}) = 0$ theo @cor:cech-bound, mâu thuẫn với phần 2. Ba hàm là $xz$, $yw$ và $xw + yz$. Chúng bằng $0$ trên cả hai mặt phẳng. Ngược lại, giả sử cả ba hàm bằng $0$ tại một điểm. Nếu $x = 0$ thì $yz = yw = 0$, nên $y = 0$ hoặc $z = w = 0$. Nếu $x \neq 0$ thì $z = 0$, và $xw = 0$ cho ta $w = 0$.

Vậy $P_1 \cup P_2$ là một tập đóng có đối chiều $2$ mà cần ba phương trình, kể cả khi ta chỉ quan tâm đến tập các không điểm.
:::

::: solution exr:cech-lean
```lean
import Mathlib.RingTheory.Localization.Away.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

variable {A F G FG : Type*} [CommRing A] [CommRing F] [CommRing G] [CommRing FG]
  [Algebra A F] [Algebra A G] [Algebra A FG] [Algebra F FG] [Algebra G FG]
  [IsScalarTower A F FG] [IsScalarTower A G FG]
  (f g : A) [IsLocalization.Away f F] [IsLocalization.Away g G]

include f g in
/-- The first map of the standard complex is injective. -/
theorem standard_injective (h : IsCoprime f g) (a : A)
    (hf : algebraMap A F a = 0) (hg : algebraMap A G a = 0) : a = 0 := by
  obtain ⟨n, hn⟩ := IsLocalization.Away.exists_of_eq (S := F) f
    (hf.trans (map_zero _).symm)
  obtain ⟨m, hm⟩ := IsLocalization.Away.exists_of_eq (S := G) g
    (hg.trans (map_zero _).symm)
  obtain ⟨u, v, huv⟩ := h.pow (m := n) (n := m)
  linear_combination (-a) * huv + u * hn + v * hm

/-- Two fractions that agree on the overlap come from one element of `A`. -/
theorem standard_exact [IsLocalization.Away (f * g) FG] (h : IsCoprime f g)
    (x : F) (y : G) (hxy : algebraMap F FG x = algebraMap G FG y) :
    ∃ a : A, algebraMap A F a = x ∧ algebraMap A G a = y := by
  obtain ⟨n, a, ha⟩ := IsLocalization.Away.surj f x
  obtain ⟨m, b, hb⟩ := IsLocalization.Away.surj g y
  -- the numerators agree after multiplication by a power of `f * g`
  have key : algebraMap A FG (a * g ^ m) = algebraMap A FG (b * f ^ n) := by
    have h1 := congrArg (algebraMap F FG) ha
    have h2 := congrArg (algebraMap G FG) hb
    simp only [map_mul, map_pow, ← IsScalarTower.algebraMap_apply] at h1 h2 ⊢
    rw [← h1, ← h2, hxy]
    ring
  obtain ⟨N, hN⟩ := IsLocalization.Away.exists_of_eq (f * g) key
  obtain ⟨u, v, huv⟩ := h.pow (m := n + N) (n := m + N)
  refine ⟨u * (a * f ^ N) + v * (b * g ^ N), ?_, ?_⟩
  · have hu : IsUnit (algebraMap A F f ^ (n + N)) :=
      (IsLocalization.Away.algebraMap_isUnit f).pow _
    refine hu.mul_right_cancel ?_
    have e : (u * (a * f ^ N) + v * (b * g ^ N)) * f ^ (n + N) = a * f ^ N := by
      linear_combination (a * f ^ N) * huv - v * hN
    rw [← map_pow, ← map_mul, e, map_mul, ← ha, map_pow, map_pow]
    ring
  · have hu : IsUnit (algebraMap A G g ^ (m + N)) :=
      (IsLocalization.Away.algebraMap_isUnit g).pow _
    refine hu.mul_right_cancel ?_
    have e : (u * (a * f ^ N) + v * (b * g ^ N)) * g ^ (m + N) = b * g ^ N := by
      linear_combination (b * g ^ N) * huv + u * hN
    rw [← map_pow, ← map_mul, e, map_mul, ← hb, map_pow, map_pow]
    ring
```

Trên giấy: viết $xf^n = a$ trong $F$ và $yg^m = b$ trong $G$ với $a, b \in A$. Trong $FG$, các phần tử $ag^m$ và $bf^n$ bằng nhau, nên $(fg)^N(ag^m - bf^n) = 0$ trong $A$ với một $N$ nào đó. Đặt $a' = af^N$ và $b' = bg^N$. Khi đó $a'g^{m+N} = b'f^{n+N}$. Các lũy thừa $f^{n+N}$ và $g^{m+N}$ cũng sinh ra $A$, nên $uf^{n+N} + vg^{m+N} = 1$ với $u, v$ nào đó. Lấy $c = ua' + vb'$. Khi đó $cf^{n+N} = a'(uf^{n+N} + vg^{m+N}) = a'$, nên $c = x$ trong $F$, và tương tự, $c = y$ trong $G$. Định lý thứ nhất dùng cùng ý tưởng đó với $af^n = 0$ và $ag^m = 0$. Trong chương trình, `IsLocalization.Away.surj` cho ta các tử số, `IsLocalization.Away.exists_of_eq` cho ta số mũ $N$, và `linear_combination` kiểm tra hai đồng nhất thức.
:::
