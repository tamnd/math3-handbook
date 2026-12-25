---
title: "Lời giải"
source: content/D7-extremal-combinatorics/10-flag-algebras/solutions.md
source_hash: "ce39d9df"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flga-opening
1. Có 20 tập gồm ba đỉnh. Hai tập trong số đó là hai phía của đồ thị, không có cạnh nào, và 18 tập còn lại có hai cạnh. Do đó $d_0 = \frac1{10}$, $d_2 = \frac9{10}$ và $d_1 = d_3 = 0$. Công thức cho $\frac13 \cdot \frac{18}{10} = \frac35$, và số này bằng $9/15$.
2. Theo @eq:flga-edge-density, ta có $\rho = \frac23$. Vế trái của @eq:flga-first-square là $\frac13$, còn vế phải tiến tới $\frac49$. Với $n \ge 5$, vế phải đã lớn hơn $\frac13$.
3. Với các đồ thị chính quy, vì mọi $x_v$ phải bằng nhau.
:::

::: answer chk:flga-flags
1. Có bốn cờ. Đỉnh thứ ba không kề với đỉnh gốc nào, chỉ kề với đỉnh gốc 1, chỉ kề với đỉnh gốc 2, hoặc kề với cả hai.
2. Quy tắc này nói rằng $1 = \sum_M p(M; G)$: mật độ của các cờ cùng một cỡ có tổng bằng 1.
3. Ta cần hai tập rời nhau, mỗi tập có một đỉnh không phải đỉnh gốc, trong khi $G$ chỉ có một đỉnh như vậy.
:::

::: answer chk:flga-algebra
1. Ta có $e = \frac12 \alpha_1 + \alpha_3 + \frac12 \alpha_4 + \alpha_5$, vì hệ số của $M$ là $p(e; M)$.
2. Ta có $\varphi(\bar e) = 1 - \frac13 = \frac23$, và $\varphi(\alpha_3 + \alpha_5) = \varphi(e^2) = \frac19$.
3. Ba phần tử $x_1, x_2, x_3$ của $[2]$ bằng nhau với xác suất $\frac14$, và khi đó không có cạnh nào. Nếu không, có hai phần tử bằng nhau và phần tử thứ ba khác chúng, và ta được một đường đi có hai cạnh. Do đó các giá trị là $\frac14, 0, \frac34, 0$ ứng với $0, 1, 2, 3$ cạnh.
:::

::: answer chk:flga-averaging
1. Đồ thị là một đường đi có đỉnh gốc 1 ở giữa. Đỉnh gốc 1 phải là đỉnh ở giữa, còn đỉnh gốc 2 có thể là một trong hai đầu mút. Đó là 2 trong 6 đơn ánh, nên $q_\sigma(F) = \frac13$.
2. Ta có $[\![ 1_\sigma ]\!] = 1$ và $[\![ e ]\!] = \rho$. Bây giờ dùng @eq:flga-one-square, và dùng @eq:flga-cauchy-schwarz với $f = 1_\sigma - 2e$ và $g = 1_\sigma$.
3. Chỉ có các đồ thị $K_t \cup K_t$: ba đỉnh ngẫu nhiên nằm trong cùng một clique với xác suất tiến tới $\frac14$, còn trong trường hợp ngược lại, giữa ba đỉnh có đúng một cạnh. Với $C_n$, hầu hết các mẫu không có cạnh nào, nên giới hạn là 1. Với $K_{t, 2t}$, giới hạn là $\frac1{27} + \frac8{27} = \frac13$.
:::

::: answer chk:flga-semidefinite
1. Đó là bước đi từ $Y \ge x^{\mathsf T} Q x - \dots$ đến cận dưới cho $c(G)$, trong đó ta dùng $x^{\mathsf T} Q x \ge 0$.
2. Các giá trị là $c$, $\frac13 - \frac c3$ và $\frac23 - \frac c3$. Với $c > \frac12$, giá trị thứ nhất là lớn nhất, nên $B = c$.
3. Theo @prop:flga-sharp, mật độ của $L$ trong giới hạn này bằng 0.
:::

::: answer chk:flga-pentagons
1. Các số trong hàng là $-636, -12, 0, 0, 3, 1, 1, 0$. Do đó tổng là $-1908 - 540 + 2664 + 948 + 276 = 1440$.
2. Mười đồ thị đó có mật độ dương trong giới hạn của $C_5(t)$, và cận đạt được ở giới hạn này. Do đó $v(L)$ phải bằng $B$ theo @prop:flga-sharp. Hệ số của $L$ trong $s$ bằng 625 lần hiệu giữa hai số này, nên hệ số đó bằng 0.
3. Mật độ $p(C_5; G(t))$ cần ít nhất 5 đỉnh, và ta chia cho $\binom{nt}{5}$.
:::

::: answer chk:flga-triangle-density
1. Ta có $t = 3$ và $w = 0$. Khi đó $g(\frac34) = \frac{2 \cdot 3 \cdot 9}{9 \cdot 16} = \frac38$. Với $t = 4$ và $w = 1$, ta được cùng kết quả.
2. Lấy một clique trên $\lfloor n / \sqrt2 \rfloor$ đỉnh trong $n$ đỉnh, và để các đỉnh còn lại cô lập. Khi đó $\rho \to \frac12$ và $\tau \to 2^{-3/2} \approx 0.354$, là một điểm của biên trên.
3. Không có giới hạn đồ thị nào có cặp mật độ này.
:::

::: answer chk:flga-hypergraphs
1. Có năm siêu đồ thị, mỗi số cạnh từ 0 đến 4 ứng với một siêu đồ thị. Một bộ ba trong một tập gồm bốn điểm là phần bù của một điểm. Do đó một siêu đồ thị 3-đều trên bốn điểm là một cách chọn một số điểm trong bốn điểm đó, và chỉ có số điểm được chọn là quan trọng.
2. Một thành viên của lớp có không quá 2 cạnh trên 4 đỉnh. Do đó cận là $\frac12$.
3. Chỉ có hàng của năm 1983, trong @thm:esst-decaen và một lần nữa trong @ex:flga-first-bounds.
:::

::: answer chk:flga-computing
1. Các đỉnh gốc được đánh số, và một phép đẳng cấu giữa các cờ biến đỉnh gốc $i$ thành đỉnh gốc $i$.
2. Phép khử trả lời là không. Phần tử đường chéo đầu tiên bằng 0, và phần tử bên cạnh nó bằng 1. Vectơ $(-3, 1)$ cho $2 \cdot (-3) + 5 = -1 < 0$.
3. Mỗi cặp được gặp bốn lần với mỗi cách chọn đỉnh gốc, vì mỗi tập trong hai tập có thể xuất hiện theo 2 thứ tự.
:::

## Bài tập

::: solution exr:flga-cycle-samples
Trong $C_5$ có 10 tập gồm ba đỉnh. Ba đỉnh liên tiếp sinh ra một đường đi, và có 5 tập như vậy. Trong 5 tập còn lại, mỗi tập có đúng một cạnh. Do đó $d_1 = d_2 = \frac12$, $d_0 = d_3 = 0$, và $\frac13(\frac12 + 1) = \frac12 = \frac5{10}$.

Trong $C_6$ có 20 tập. Sáu tập trong số đó gồm ba đỉnh liên tiếp, và hai tập không có cạnh nào. Mỗi tập trong 12 tập còn lại có một cạnh. Do đó $d_0 = \frac1{10}$, $d_1 = \frac35$, $d_2 = \frac3{10}$, $d_3 = 0$, và $\frac13 (\frac35 + \frac35) = \frac25 = \frac6{15}$.
:::

::: solution exr:flga-marked-three
1. Phép lấy phần bù đổi chỗ các cạnh và các cạnh thiếu. Do đó $\alpha_0 \leftrightarrow \alpha_5$ và $\alpha_1 \leftrightarrow \alpha_4$, vì phần bù của cạnh $rx$ gồm hai cạnh $ry, xy$. Ta cũng có $\alpha_2 \leftrightarrow \alpha_3$.
2. Hai cách đánh dấu cho cùng một cờ nếu có một phép đẳng cấu từ đồ thị vào chính nó biến đỉnh được đánh dấu này thành đỉnh kia.

| Đồ thị | Số cờ | Đồ thị | Số cờ |
|---|---|---|---|
| không có cạnh | 1 | đường đi có 3 cạnh | 2 |
| một cạnh | 2 | tam giác và một đỉnh | 2 |
| hai cạnh rời nhau | 1 | chu trình độ dài 4 | 1 |
| đường đi có 2 cạnh và một đỉnh | 3 | tam giác có thêm một cạnh | 3 |
| $K_{1,3}$ | 2 | $K_4$ bỏ đi một cạnh | 2 |
| | | $K_4$ | 1 |

Tổng bằng 20.
:::

::: solution exr:flga-edge-four
Cho $M$ chạy trên 11 đồ thị trên bốn đỉnh, và gọi $e(M)$ là số cạnh. Một cặp đỉnh ngẫu nhiên trong $M$ là một cạnh với xác suất $\frac{e(M)}{6}$. Do đó $K_2 = \sum_M \frac{e(M)}{6} M$. Nếu xóa một đỉnh của $C_5$, lần nào ta cũng được một đường đi có 3 cạnh. Do đó mật độ cạnh là $\frac36 = \frac12$.
:::

::: solution exr:flga-marked-edge
Ta có $e = \frac12 \alpha_1 + \alpha_3 + \frac12 \alpha_4 + \alpha_5$. Theo @ex:flga-average-table, trung bình là
$$ \tfrac12 \cdot \tfrac23 D_1 + \tfrac13 D_2 + \tfrac12 \cdot \tfrac23 D_2 + D_3 = \tfrac13 D_1 + \tfrac23 D_2 + D_3 . $$
Đây là quy tắc dây chuyền cho $\rho = K_2$, như trong @eq:flga-edge-density.
:::

::: solution exr:flga-edge-square
1. Tích này đếm ba đỉnh khác nhau, không phải đỉnh gốc và đều kề với đỉnh gốc. Các cạnh giữa ba đỉnh đó là tùy ý. Do đó $e^3$ là tổng của bốn cờ cỡ 4 mà trong đó đỉnh gốc kề với mọi đỉnh khác, mỗi cờ có hệ số 1. Các đỉnh không phải đỉnh gốc sinh ra $D_0$, $D_1$, $D_2$ hoặc $D_3$.
2. Ta có $[\![ e^2 ]\!] = \frac13 D_2 + D_3$. Với $e^3$, bốn đồ thị là $K_{1,3}$, tam giác có thêm một cạnh, $K_4$ bỏ đi một cạnh, và $K_4$. Số đỉnh kề với mọi đỉnh khác trong các đồ thị này lần lượt là 1, 1, 2 và 4. Do đó
$$ [\![ e^3 ]\!] = \tfrac14 K_{1,3} + \tfrac14 P + \tfrac12 K_4^- + K_4 , $$
trong đó $P$ là tam giác có thêm một cạnh. Trong giới hạn của $K_{t,t}$, giá trị của $e$ là $\frac12$ với mọi đỉnh gốc. Do đó hai trung bình là $\frac14$ và $\frac18$. Cách thứ hai như sau. Đồ thị $D_2$ có mật độ $\frac34$, và $\frac13 \cdot \frac34 = \frac14$. Bốn đỉnh ngẫu nhiên được chia thành 3 và 1 với xác suất $\frac{8}{16}$, nên $K_{1,3}$ có mật độ $\frac12$, và $\frac14 \cdot \frac12 = \frac18$. Các đồ thị còn lại chứa tam giác.
:::

::: solution exr:flga-many-triangles
1. Với $\sigma = 1$, bất đẳng thức @eq:flga-cauchy-schwarz với $f = e$ và $g = 1_\sigma$ cho $\rho^2 \le \varphi([\![ e^2 ]\!])$, và $[\![ e^2 ]\!] = \frac13 D_2 + D_3$. Bất đẳng thức thứ hai đúng vì $\rho = \varphi(\frac13 D_1 + \frac23 D_2 + D_3)$ và $\varphi(D_1) \ge 0$. Do đó $2\rho^2 \le \varphi(\frac23 D_2 + 2 D_3) \le \rho + \tau$.
2. Giả sử khẳng định sai. Khi đó với mỗi $i \ge 1$, có một đồ thị $G_i$ có ít nhất $i$ đỉnh, có mật độ cạnh ít nhất là $\rho_0$, và có ít hơn $\frac1i n^3$ tam giác, trong đó $n$ là số đỉnh của đồ thị này. Theo @prop:flga-limit-homomorphism, có một dãy con có giới hạn $\varphi$. Giới hạn này có $\rho \ge \rho_0 > \frac12$ và $\tau = 0$. Điều này mâu thuẫn với $\tau \ge \rho(2\rho - 1) > 0$.
:::

::: solution exr:flga-random-limit
1. Gọi $R$ là đồ thị ngẫu nhiên trên $[m]$. Với một tập cố định $S$ gồm $\ell$ đỉnh, đồ thị $R[S]$ đẳng cấu với $F$ với xác suất $\varphi_p(F)$. Do đó giá trị trung bình của $p(F; R)$ là $\varphi_p(F)$ với mọi $m \ge \ell$. Phân loại các kết quả theo lớp đẳng cấu $M$ của $R$. Khi đó $\varphi_p(F) = \sum_M p(F; M)\, \varphi_p(M)$, và $\varphi_p$ bằng 0 trên $\mathcal{K}^\emptyset$. Tương tự, giá trị trung bình của $p(F_1, F_2; R)$ là $\varphi_p(F_1 \cdot F_2)$. Với hai tập cố định rời nhau $S_1, S_2$, hai đồ thị $R[S_1]$ và $R[S_2]$ độc lập, nên giá trị trung bình này là $\varphi_p(F_1)\, \varphi_p(F_2)$. Phần tử đơn vị là đồ thị không có đỉnh nào, với giá trị 1, và mọi giá trị đều không âm.
2. Ta có $\varphi_p(D_0 + D_3) = (1-p)^3 + p^3 = 1 - 3p + 3p^2 = \frac14 + 3 (p - \frac12)^2$. Do đó chỉ có $p = \frac12$. Trong giới hạn, một cách tô màu ngẫu nhiên cũng tốt như $K_{t,t}$.
:::

::: solution exr:flga-induced-path
Theo @thm:flga-goodman, ta có $\varphi(D_1 + D_2) \le \frac34$, nên $\varphi(D_2) \le \frac34$. Trong giới hạn của $K_{t,t}$, mật độ của $D_2$ là $\frac34$. Do đó $\frac34$ là giá trị lớn nhất: trong một đồ thị lớn, không quá khoảng ba phần tư số bộ ba đỉnh sinh ra một đường đi có hai cạnh.
:::

::: solution exr:flga-rank-one
Khi không có tam giác, ta có $[\![ e^2 ]\!] = \frac13 D_2$, $[\![ e \bar e ]\!] = \frac13 (D_1 + D_2)$ và $[\![ \bar e^2 ]\!] = D_0 + \frac13 D_1$. Do đó
$$ v(D_0) = c , \qquad v(D_1) = \tfrac13 (1 + c + 2b) , \qquad v(D_2) = \tfrac13 (2 + a + 2b) . $$
Giả sử cả ba số đều không vượt quá $\frac12$. Khi đó $c \le \frac12$ và $a + 2b \le -\frac12$. Vì ma trận là nửa xác định dương, ta có $a, c \ge 0$ và $b^2 \le ac \le \frac a2$, nên $b \ge -\sqrt{a/2}$. Khi đó
$$ a + 2b \ge a - \sqrt{2a} = \Bigl( \sqrt a - \tfrac{1}{\sqrt2} \Bigr)^2 - \tfrac12 \ge -\tfrac12 . $$
Do đó mọi dấu bằng đều xảy ra: ta có $a = \frac12$, $b = -\frac12$, và $b^2 = ac$ cho $c = \frac12$. Đây là ma trận của @ex:flga-mantel-matrix. Hai hàng của ma trận này là $\frac12(1, -1)$ và vectơ đối của nó, nên hạng bằng 1.
:::

::: solution exr:flga-mix-certificates
1. Lấy mọi kiểu của cả hai chứng chỉ. Nhân các ma trận của chứng chỉ thứ nhất với $\lambda$ và các ma trận của chứng chỉ thứ hai với $1 - \lambda$. Các ma trận này vẫn là nửa xác định dương. Nếu các giá trị cũ là $v_1(L)$ và $v_2(L)$, thì giá trị mới là $v(L) = \lambda v_1(L) + (1 - \lambda) v_2(L)$, vì các hệ số của $p(T; L)$ có tổng bằng 1. Do đó $v(L) \le \lambda B_1 + (1 - \lambda) B_2$ với mọi $L$.
2. Ta có $v(L) \le B$, và dấu bằng xảy ra đúng khi $v_1(L) = B$ và $v_2(L) = B$. Do đó đây là các đồ thị $L$ có giá trị $B$ trong cả hai chứng chỉ. (Cận mới lại là $B$, vì không chứng chỉ nào có thể cho một số nhỏ hơn giá trị lớn nhất thực sự.)
:::

::: solution exr:flga-four-cycles
1. Chọn các đỉnh gốc ngẫu nhiên $u, v$ trong một đồ thị trên bốn đỉnh, và gọi $x, y$ là hai đỉnh còn lại. Trong $[\![ N^2 ]\!] + [\![ N'^2 ]\!]$, hệ số của đồ thị là xác suất để cả $x$ và $y$ đều kề với cả $u$ và $v$. Khi đó $u, x, v, y$ là một chu trình độ dài bốn, còn các cặp $uv$ và $xy$ có thể là cạnh hoặc không. Trong $C_4$, các đỉnh gốc phải là một trong 2 cặp đỉnh đối nhau, trong số 6 cặp. Trong $K_4^-$, các đỉnh gốc là cặp không có cạnh hoặc cặp đối diện với nó, nên cũng là 2 trong 6 cặp. Trong $K_4$, mọi cặp đều tốt. Các đồ thị khác trên bốn đỉnh không có chu trình độ dài bốn.
2. Gọi $\sigma, \sigma'$ là hai kiểu và $\varphi$ là giới hạn. Đặt $x = \varphi([\![ N ]\!])$, $x' = \varphi([\![ N' ]\!])$, $y = \varphi([\![ N^2 ]\!])$, $y' = \varphi([\![ N'^2 ]\!])$. Trung bình của các phần tử đơn vị là $1 - \rho$ và $\rho$. Do đó @eq:flga-cauchy-schwarz với $g = 1$ cho $x^2 \le (1 - \rho) y$ và $x'^2 \le \rho y'$. Khi đó theo @thm:cauchy-schwarz, ta có
$$ (x + x')^2 \le \bigl( \sqrt{1 - \rho} \sqrt{y} + \sqrt{\rho} \sqrt{y'} \bigr)^2 \le y + y' . $$
Ngoài ra, tổng $x + x'$ là xác suất để một đỉnh ngẫu nhiên kề với hai đỉnh ngẫu nhiên khác, nên $x + x' = \varphi(\frac13 D_2 + D_3) \ge \rho^2$ theo @exr:flga-many-triangles. Do đó $y + y' \ge \rho^4$.
:::

::: solution exr:flga-ten-of-fourteen
Hai đỉnh trong cùng một phần của một đồ thị thổi phồng có cùng các đỉnh kề. Giả sử bốn đỉnh của một đồ thị thổi phồng của ngũ giác sinh ra hai cạnh rời nhau $ab$ và $cd$, và không có cạnh nào khác. Không có hai đỉnh nào trong bốn đỉnh này có cùng các đỉnh kề trong bốn đỉnh đó, nên bốn đỉnh nằm trong bốn phần khác nhau. Nhưng bốn phần bất kỳ của ngũ giác sinh ra một đường đi có ba cạnh. Do đó điều này không thể xảy ra. Bây giờ, đồ thị $L_4$ chứa hai cạnh $01$ và $23$, còn đồ thị $L_7$ chứa hai cạnh $01$ và $34$, và giữa hai cạnh này không có cạnh nào. Đồ thị $L_{11}$ là đường đi $4, 2, 0, 1, 3$, và đồ thị này chứa hai cạnh $42$ và $13$ theo cách như vậy.

Đồ thị $L_6$ gồm đường đi $2, 0, 1, 3$ và đỉnh 4 không có đỉnh kề nào. Bốn đỉnh của đường đi có các tập đỉnh kề khác nhau, nên chúng nằm trong bốn phần khác nhau. Đỉnh 4 nằm trong một trong các phần này, hoặc trong phần thứ năm. Trong trường hợp thứ nhất, đỉnh 4 có cùng các đỉnh kề với một đỉnh của đường đi. Trong trường hợp thứ hai, đỉnh 4 kề với cả hai đầu mút của đường đi. Cả hai trường hợp đều sai.

Với mười đồ thị còn lại, bảng sau cho biết phần trong $\{0, \dots, 4\}$ của mỗi đỉnh trong các đỉnh $0, 1, 2, 3, 4$. Hai phần $i$ và $i + 1$ được nối với nhau, trong đó các số được tính modulo 5.

| Đồ thị | Các phần | Đồ thị | Các phần |
|---|---|---|---|
| $L_1$ | 0, 0, 0, 0, 0 | $L_9$ | 0, 1, 4, 4, 2 |
| $L_2$ | 0, 1, 3, 3, 3 | $L_{10}$ | 0, 1, 1, 0, 3 |
| $L_3$ | 0, 1, 1, 3, 3 | $L_{12}$ | 0, 1, 1, 4, 2 |
| $L_5$ | 0, 1, 1, 1, 3 | $L_{13}$ | 0, 1, 4, 2, 3 |
| $L_8$ | 0, 1, 1, 1, 1 | $L_{14}$ | 0, 1, 1, 1, 0 |
:::

::: solution exr:flga-blowup-trick
1. Cho $G$ là một đồ thị không chứa $K_r$, có $n$ đỉnh và có $c$ đồ thị con cảm sinh đẳng cấu với $T$. Đồ thị thổi phồng $G(t)$ không chứa $K_r$, vì các đỉnh của một clique nằm trong các phần khác nhau, và các phần này đến từ một clique của $G$. Đồ thị $G(t)$ có ít nhất $c\, t^h$ bản sao cảm sinh của $T$. Do đó với $nt \ge h$, ta có
$$ p(T; G(t)) \ge \frac{c\, t^h}{\binom{nt}{h}} \ge \frac{h!\, c}{n^h} . $$
Một dãy con có giới hạn $\varphi$, và $\varphi(T) \le B$ cho $c \le B n^h / h!$. Với $T = K_2$, $r = 3$ và $B = \frac12$, kết quả này là $c \le \frac{n^2}{4}$, tức là định lý Mantel ở dạng chính xác.
2. Kết luận khi đó sẽ nói rằng mọi đồ thị không chứa $C_5$ có không quá $\frac{n^2}{4}$ cạnh. Nhưng $K_4$ chỉ có bốn đỉnh, nên $K_4$ không chứa $C_5$, và đồ thị này có $6 > 4$ cạnh. Bước không còn đúng là phép thổi phồng: đồ thị $K_4(2)$ chứa một ngũ giác. Chẳng hạn, lấy hai đỉnh từ một phần, lấy một đỉnh từ mỗi phần còn lại, và đi một vòng qua năm đỉnh này sao cho hai đỉnh cùng phần không đứng cạnh nhau.
:::

::: solution exr:flga-goodman-small
Gọi $d(v)$ là các bậc theo màu thứ nhất. Theo chứng minh của @thm:flga-goodman, số tam giác đơn sắc là $\binom n3 - \frac12 \sum_v d(v)(n - 1 - d(v))$.

1. Với $n = 2k$, tích $d(2k - 1 - d)$ của hai số nguyên không vượt quá $k(k-1)$. Do đó số tam giác đơn sắc ít nhất là
$$ \binom{2k}{3} - k \cdot k (k-1) = k(k-1) \Bigl( \frac{4k - 2}{3} - k \Bigr) = \frac{k(k-1)(k-2)}{3} = 2 \binom k3 . $$
Tô các cạnh giữa hai tập gồm $k$ đỉnh bằng màu thứ nhất, và tô mọi cạnh còn lại bằng màu thứ hai. Khi đó các tam giác đơn sắc là các tam giác nằm trong một trong hai tập, và có $2 \binom k3$ tam giác như vậy.
2. Với $n = 7$, ta có $d(6 - d) \le 9$, và dấu bằng chỉ xảy ra khi $d = 3$. Không thể có cả bảy bậc đều bằng 3, vì tổng các bậc là số chẵn. Do đó $\sum_v d(v)(6 - d(v)) \le 6 \cdot 9 + 8 = 62$, và số tam giác đơn sắc ít nhất là $35 - 31 = 4$. Để dấu bằng xảy ra, ta cần sáu đỉnh bậc 3 và một đỉnh bậc 2 hoặc 4 theo màu thứ nhất. Lấy $K_{3,3}$, xóa một cạnh $ab$, và thêm một đỉnh mới có các đỉnh kề là $a$ và $b$. Đồ thị này có các bậc là $3, 3, 3, 3, 3, 3, 2$.
:::

::: solution exr:flga-two-thirds
1. Theo @exr:flga-many-triangles, ta có $\tau \ge \frac23 (\frac43 - 1) = \frac29$. Trong giới hạn của $K_{t,t,t}$, mật độ cạnh là $\frac23$, và ba đỉnh ngẫu nhiên nằm trong ba phần khác nhau với xác suất $\frac{3!}{27} = \frac29$.
2. Xét như một hàm của $w$, đường cong là $\frac{(t-1)(t - 2w)(t+w)^2}{t^2(t+1)^2}$. Đạo hàm của $(t - 2w)(t+w)^2$ là
$$ -2(t+w)^2 + 2(t - 2w)(t+w) = -6w(t+w) . $$
Từ $w^2 = t(t - \rho(t+1))$, ta được $\frac{dw}{d\rho} = -\frac{t(t+1)}{2w}$ với $w > 0$. Tích của hai đạo hàm là
$$ g'(\rho) = \frac{t-1}{t^2(t+1)^2} \cdot 6w(t+w) \cdot \frac{t(t+1)}{2w} = \frac{3(t-1)(t+w)}{t(t+1)} . $$
Khi $\rho$ tăng, số $w$ giảm, và do đó $g'$ không tăng. Vậy $g$ lõm trên khoảng này.
3. Ở bên trái, ta có $t = 2$ và $w \to 0$, và hệ số góc tiến tới $\frac{3 \cdot 2}{6} = 1$. Ở bên phải, ta có $t = 3$ và $w \to 1$, và hệ số góc tiến tới $\frac{3 \cdot 2 \cdot 4}{12} = 2$. Parabol $\rho(2\rho - 1)$ có hệ số góc $4\rho - 1 = \frac53$. Vì $1 < \frac53 < 2$, đường cong nằm phía trên parabol ở cả hai phía gần điểm chung. Tại điểm chung này, đường cong có một điểm góc.
:::

::: solution exr:flga-no-finite-graph
Ta có $\varphi(G) = p(G; G) = 1$. Các giá trị của $\varphi$ trên các đồ thị có $n$ đỉnh có tổng bằng 1 và đều không âm. Do đó $\varphi(F) = 0$ với mọi đồ thị $F$ có $n$ đỉnh không đẳng cấu với $G$.

Theo @thm:ramsey-finite, có một số $m \ge n$ sao cho mọi đồ thị trên $m$ đỉnh đều chứa $n$ đỉnh sinh ra một đồ thị đầy đủ $K$ hoặc một đồ thị $E$ không có cạnh nào. Do đó $p(K; M) + p(E; M) > 0$ với mọi $M \in \mathcal{F}^\emptyset_m$. Các giá trị $\varphi(M)$ có tổng bằng 1, nên có một giá trị $\varphi(M)$ dương. Theo quy tắc dây chuyền, ta có $\varphi(K) + \varphi(E) \ge \varphi(M) \bigl( p(K; M) + p(E; M) \bigr) > 0$. Do đó $K$ hoặc $E$ đẳng cấu với $G$.

Với $\varphi_{1/2}$, mọi đồ thị đều có giá trị dương. Do đó $\varphi_{1/2}(G) < 1$ với mọi $G$ có $n \ge 2$ đỉnh, và không có đồ thị $G$ nào như vậy có cùng các mật độ.
:::

::: solution exr:flga-complete-four
1. Với một đỉnh gốc nằm trong một phần, một đỉnh ngẫu nhiên kề với đỉnh gốc đó với xác suất $\frac23$. Do đó $e$ và $\bar e$ có các giá trị $\frac23$ và $\frac13$. Hai đỉnh gốc kề nhau nằm trong hai phần, và đỉnh thứ ba nằm trong phần của đỉnh gốc 1, trong phần của đỉnh gốc 2, hoặc trong phần thứ ba. Do đó mỗi cờ $N_2, N_1, N_{12}$ có giá trị $\frac13$, và cờ $N_\emptyset$ có giá trị 0. Theo @prop:flga-sharp, tổ hợp $a e + b \bar e$ phải có giá trị 0, nên $2a + b = 0$, và tổ hợp này là một bội của $e - 2 \bar e$. Tương tự, tổ hợp $N_1 + N_2 - 2N_{12}$ có thể có mặt.
2. Các số trong bảng là các trung bình $s_1 = [\![ (e - 2\bar e)^2 ]\!]$ và $s_2 = [\![ (N_1 + N_2 - 2N_{12})^2 ]\!]$. Với $s_1$, lấy giá trị trung bình theo một đỉnh gốc và hai trong các đỉnh còn lại. Với $s_2$, lấy giá trị trung bình theo các cặp đỉnh gốc có thứ tự, trong đó các cặp không kề nhau cho giá trị 0.

| $L$ | $\rho$ | $s_1$ | $s_2$ | $v(L)$ |
|---|---|---|---|---|
| không có cạnh | 0 | 4 | 0 | $\frac23$ |
| một cạnh | $\frac16$ | 2 | 0 | $\frac12$ |
| đường đi có 2 cạnh và một đỉnh | $\frac13$ | $\frac34$ | 0 | $\frac{11}{24}$ |
| hai cạnh rời nhau | $\frac13$ | 0 | 0 | $\frac13$ |
| $K_{1,3}$ | $\frac12$ | $\frac14$ | $\frac12$ | $\frac23$ |
| tam giác và một đỉnh | $\frac12$ | $\frac14$ | 0 | $\frac{13}{24}$ |
| đường đi có 3 cạnh | $\frac12$ | $-\frac12$ | $\frac16$ | $\frac{11}{24}$ |
| tam giác có thêm một cạnh | $\frac23$ | $-\frac14$ | $-\frac12$ | $\frac12$ |
| $C_4$ | $\frac23$ | $-1$ | $\frac23$ | $\frac23$ |
| $K_4$ bỏ đi một cạnh | $\frac56$ | 0 | $-\frac23$ | $\frac23$ |

3. Các đồ thị xuất hiện trong $K_{t,t,t}$ là đồ thị không có cạnh, $K_{1,3}$, $C_4$ và $K_4$ bỏ đi một cạnh. Đặt $v = \rho + c_1 s_1 + c_2 s_2$. Đồ thị không có cạnh cho $4 c_1 = \frac23$, nên $c_1 = \frac16$. Hàng cuối cùng cho $\frac56 - \frac23 c_2 = \frac23$, nên $c_2 = \frac14$. Với các số này, $K_{1,3}$ cho $\frac12 + \frac1{24} + \frac18 = \frac23$, và $C_4$ cho $\frac23 - \frac16 + \frac16 = \frac23$. Các giá trị khác trong bảng nhỏ hơn. Do đó $\rho \le \frac23$ trong mọi giới hạn của các đồ thị không chứa $K_4$.
4. Dùng @exr:flga-blowup-trick với $r = 4$, $T = K_2$ và $B = \frac23$. Cận là $\frac23 \cdot \frac{n^2}{2} = \frac{n^2}{3}$.
5. Bài báo gốc định nghĩa cờ cho các cấu trúc có một danh sách hữu hạn bất kỳ các quan hệ, trong đó lớp các cấu trúc đóng với phép lấy cấu trúc con. Hãy tìm quy tắc dây chuyền và tích. Cách diễn đạt tổng quát hơn, nhưng các chứng minh đếm các tập ngẫu nhiên như trong chương này.
:::

::: solution exr:flga-list-fourteen
Có $5^5 = 3125$ từ $x_1 \dots x_5$ gồm các phần. Với mỗi từ, nối $i$ và $j$ nếu $x_i - x_j \equiv \pm 1 \pmod 5$, tìm lớp đẳng cấu, rồi đếm. Hàm `Limit` của gói `flags` làm việc này. Các mật độ, nhân với 625, là như sau.

| $L_1$ | $L_2$ | $L_3$ | $L_4$ | $L_5$ | $L_6$ | $L_7$ | $L_8$ | $L_9$ | $L_{10}$ | $L_{11}$ | $L_{12}$ | $L_{13}$ | $L_{14}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 31 | 20 | 60 | 0 | 40 | 0 | 0 | 80 | 120 | 30 | 0 | 120 | 24 | 100 |

Tổng bằng 625.
:::

::: solution exr:flga-lean
Với một tam giác có các màu $x, y, z \in \{0, 1\}$, số $xyz + (1-x)(1-y)(1-z)$ bằng 1 nếu cả ba màu bằng nhau, và bằng 0 nếu không. Gọi $T$ là tổng theo 20 tam giác, và gọi $d_v$ là tổng các màu tại đỉnh $v$. Khai triển và dùng $x^2 = x$, ta được $2T - 4 = \sum_v (d_v - 2)(d_v - 3)$. Mỗi số hạng ở vế phải đều không âm. Trong Lean, các số $x_{ij}$ với $i < j$ là các màu.

```lean
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic

theorem deg_ineq (d : ℤ) : 0 ≤ (d - 2) * (d - 3) := by
  rcases le_or_gt d 2 with h | h
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

theorem goodman_six (x : Fin 6 → Fin 6 → ℤ)
    (col : ∀ i j, x i j = 0 ∨ x i j = 1) :
    2 ≤ ∑ i, ∑ j, ∑ k, if i < j ∧ j < k then
      x i j * x j k * x i k
        + (1 - x i j) * (1 - x j k) * (1 - x i k) else 0 := by
  have sq : ∀ i j, x i j * x i j = x i j := by
    intro i j
    rcases col i j with h | h <;> simp [h]
  have h0 := deg_ineq (x 0 1 + x 0 2 + x 0 3 + x 0 4 + x 0 5)
  have h1 := deg_ineq (x 0 1 + x 1 2 + x 1 3 + x 1 4 + x 1 5)
  have h2 := deg_ineq (x 0 2 + x 1 2 + x 2 3 + x 2 4 + x 2 5)
  have h3 := deg_ineq (x 0 3 + x 1 3 + x 2 3 + x 3 4 + x 3 5)
  have h4 := deg_ineq (x 0 4 + x 1 4 + x 2 4 + x 3 4 + x 4 5)
  have h5 := deg_ineq (x 0 5 + x 1 5 + x 2 5 + x 3 5 + x 4 5)
  simp only [Fin.sum_univ_six, Fin.isValue, Fin.reduceLT, and_true,
    and_false, ite_true, ite_false, add_zero, zero_add]
  linarith [sq 0 1, sq 0 2, sq 0 3, sq 0 4, sq 0 5, sq 1 2, sq 1 3,
    sq 1 4, sq 1 5, sq 2 3, sq 2 4, sq 2 5, sq 3 4, sq 3 5, sq 4 5]
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
