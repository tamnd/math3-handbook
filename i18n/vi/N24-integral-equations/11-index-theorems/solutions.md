---
title: "Lời giải"
source: content/N24-integral-equations/11-index-theorems/solutions.md
source_hash: "92bb9cef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gkrn-opening
1. Đường cong quay hai vòng quanh $-\frac34$. Các không điểm của $z^2 + \frac12 z + \frac34$ là $-0.25 \pm 0.8292i$. Tích của chúng là $\frac34$, nên $|w|^2 = \frac34 < 1$, và cả hai nằm trong đĩa.
2. Tổng các bình phương của các phần tử của nó là vô hạn, nên nó không thuộc $\ell^2$. Số $-1$ là một không điểm của $a - \frac12$ trên đường tròn, và $|w| = 1$ là chưa đủ.
3. Toán tử $T(a^*)$ là toán tử liên hợp của $T(a)$. Theo hàng đầu tiên của bảng, hạt nhân của nó có hai vectơ độc lập, và nó không có điều kiện nào.
:::

::: answer chk:gkrn-atkinson
1. Hạt nhân của $P$ là $M^\perp$, và đối chiều của ảnh là $\dim M^\perp$. Vậy $P$ là một toán tử Fredholm khi và chỉ khi $M^\perp$ hữu hạn chiều, và khi đó chỉ số là 0. Trong trường hợp này, $I - P$ có hạng hữu hạn, và $[P] = [I]$.
2. Có. Giả sử $I - BA^2$ và $I - A^2 B$ compact. Khi đó $(BA) A$ và $A (AB)$ bằng $I$ modulo các toán tử compact. Đây là điều kiện 3 của định lý với $B_1 = BA$ và $B_2 = AB$.
3. Theo chuỗi Neumann (@prop:cmap-neumann), $A + K$ khả nghịch, nên nó là một toán tử Fredholm có chỉ số 0. Toán tử $A = (A + K) - K$ sai khác nó một toán tử compact.
:::

::: answer chk:gkrn-commute
1. Ta có $T(z^{-1}) T(z) = I$ và $T(z) T(z^{-1}) = I - E_0$. Hiệu là $-E_0$. Nó có hạng 1, nên nó compact.
2. Hàm $z^2 \cdot z^{-1} = z$. Số hạng $3E_{00}$ compact và không ảnh hưởng gì.
3. Nó âm. Theo @prop:tplz-product, $T(a)^2 - T(a^2) = -H(a) H(\tilde a)$. Với $a$ thực, ma trận của $H(\tilde a)$ có các phần tử $a_{-(j+k+1)} = \overline{a_{j+k+1}}$, nên $H(\tilde a) = H(a)^*$. Do đó $\langle f, (T(a)^2 - T(a^2)) f \rangle = -\lVert H(a)^* f \rVert^2 \le 0$.
:::

::: answer chk:gkrn-gohberg-krein
1. Hàm $3z + z^{-1} = 3z \big( 1 + \frac{1}{3z^2} \big)$ có số vòng quấn 1, nên chỉ số là $-1$. Tương tự, $z + 3z^{-1} = 3z^{-1} \big( 1 + \frac{z^2}{3} \big)$ có số vòng quấn $-1$, và chỉ số là 1.
2. Ký hiệu là $2\cos\theta$, và đường cong của nó là đoạn thẳng $[-2, 2]$. Vậy $T(z + z^{-1}) - \lambda$ là một toán tử Fredholm khi và chỉ khi $\lambda \notin [-2, 2]$. Một đường cong nằm trên một đoạn thẳng không quay quanh một điểm nằm ngoài đoạn thẳng đó. Chỉ số là 0.
3. Đúng các toán tử có ký hiệu không có không điểm. Bước 2 chỉ ra rằng $a$ không có không điểm, và khi đó Bước 1 cho $B = T(\frac1a)$. Vậy với một toán tử Toeplitz có ký hiệu liên tục, một nghịch đảo ở một phía modulo các toán tử compact là đủ.
:::

::: answer chk:gkrn-spectrum
1. Phổ của $T(z + z^{-1})$ là đoạn thẳng $[-2, 2]$. Phổ của $T(2z)$ là đĩa đóng bán kính 2.
2. Phổ là đường cong với cả hai vòng được lấp đầy. Trong vòng đi theo chiều âm, số vòng quấn là $-1$, và mỗi điểm ở đó là một trị riêng. Trong vòng kia, $T(a) - \lambda$ là đơn ánh, và không có trị riêng nào. Ở ngoài đường cong, $T(a) - \lambda$ khả nghịch. Định lý không nói gì về các trị riêng *trên* đường cong. Có thể có các trị riêng như vậy: với $a(z) = z^{-1} - z^{-2}$, điểm $0 = a(1)$ nằm trên đường cong, và $T(a)1 = 0$.
3. Toán tử là một toán tử Fredholm, và hạt nhân của nó khác 0. Theo bổ đề Coburn, $\ker T(a)^* = \{0\}$, nên ảnh là cả không gian.
:::

::: answer chk:gkrn-trace
1. Ta có $T(z^{-3}) T(z^3) = I$, nên vết thứ nhất là 0. Toán tử $I - T(z^3) T(z^{-3})$ là phép chiếu lên không gian sinh bởi $1, z, z^2$, và vết của nó là 3. Chỉ số là $0 - 3 = -3$.
2. Trong @eq:gkrn-cycle. Quy tắc $\operatorname{tr} XY = \operatorname{tr} YX$ của @prop:fdet-trace dành cho hai toán tử Hilbert-Schmidt. Ta áp dụng nó cho các cặp $X, YA$ và $Y, AX$. Để làm được điều này, cả $X$ và $Y$ phải là các toán tử Hilbert-Schmidt.
3. Cả hai vết đều là 0. Các hàm $a$ và $\frac1a = \frac{1}{1 - z/2}$ đều thuộc $H^\infty$. Vậy $T(\frac1a)$ là nghịch đảo đúng của $T(a)$ theo @prop:tplz-product, và cả hai sai số bằng 0.
:::

::: answer chk:gkrn-noether
1. Với $S$, ta có $a = 0$, $b = 1$, và thương là $-1$. Chỉ số là 0. Với $tI$, thương là $\frac tt = 1$, và chỉ số là 0. Với $tP_+ + P_-$, ta có $a + b = t$ và $a - b = 1$. Thương là $t^{-1}$, và chỉ số là $-1$.
2. Thương $\frac{a-b}{a+b}$ là hàm thực, liên tục và không có không điểm trên đường cong kín $\Gamma$. Vậy nó không đổi dấu, số vòng quấn của nó là 0, và chỉ số là 0.
3. Thương là $\frac{-b}{b} = -1$, nên chỉ số là 0. Một cách trực tiếp: $S^2 = I$, và phép nhân với $b$ khả nghịch. Vậy $bS$ khả nghịch với nghịch đảo $\varphi \mapsto S(b^{-1} \varphi)$.
:::

::: answer chk:gkrn-half-line
1. Với $\omega = i \, \frac{1+z}{1-z}$, ta được $\omega^2 + 1 = \frac{-4z}{(1-z)^2}$ và
$$ a(z) = \frac{(1 + z)^2}{4z} = \frac{1 + \cos\theta}{2} . $$
Hàm này bằng 0 tại $z = -1$, là điểm ứng với $\omega = 0$. Vậy $W_\sigma$ không phải là toán tử Fredholm.
2. Ký hiệu ứng với $a(z) = z^{-2}$. Chỉ số là 2. Các vectơ thuộc hạt nhân của $T(z^{-2})$ là các tổ hợp của $1$ và $z$, nên các vectơ thuộc hạt nhân của $W_\sigma$ là các tổ hợp của $\Phi 1$ và $\Phi z$.
3. Cho $u, v \in L^2(0, \infty)$. Vì $P_{>} u = u$ và $\mathcal{F}$ là unita,
$$ \langle u, W_\sigma v \rangle = \langle u, \mathcal{F}^{-1}(\sigma \mathcal{F} v) \rangle = \langle \mathcal{F}u, \sigma \mathcal{F}v \rangle = \langle \overline{\sigma} \mathcal{F}u, \mathcal{F}v \rangle = \langle W_{\overline{\sigma}} u, v \rangle . $$
:::

::: answer chk:gkrn-systems
1. Ma trận có dạng tam giác, và định thức của nó là $z^2 \cdot z^{-1} = z$. Chỉ số là $-1$.
2. Đường cong kín $a^{\#}$ chạy trên đoạn thẳng từ 1 đến $i$ rồi quay lại. Đoạn thẳng này không chứa 0, và đường cong không quay quanh 0. Vậy $T(a)$ là một toán tử Fredholm có chỉ số 0. Theo @thm:tplz-hartman-wintner, nó thậm chí còn khả nghịch, vì 0 không thuộc bao lồi của 1 và $i$.
3. Với $N = 1$, ta có $2N = 2$, và tổng các diện tích $m^2 \cdot C \big( \frac{7\Lambda}{m} \big)^2$ không tiến tới 0. Bản thân khẳng định cũng sai: với $a(z) = z$, đường cong $\hat u$ đi qua mọi điểm của đường tròn đơn vị.
:::

## Bài tập

::: solution exr:gkrn-cubic
Ta có $a(z) = z(z^2 - 8)$. Các không điểm là 0 và $\pm 2\sqrt2$. Trên đường tròn, $|a(z)| = |z^2 - 8| \ge 7$, nên $a$ không có không điểm ở đó, và $T(a)$ là một toán tử Fredholm theo @thm:gkrn-gohberg-krein. Theo nguyên lý acgumen, số vòng quấn của một đa thức là số không điểm của nó trong đĩa. Số này là 1, nên chỉ số là $-1$.
:::

::: solution exr:gkrn-null-vector
1. Hệ số của $T(a) f$ tại $z^j$ là $f_{j+1} - \frac12 f_j$. Vậy $f_{j+1} = \frac12 f_j$ với mọi $j \ge 0$, và $f_j = 2^{-j} f_0$. Các vectơ của hạt nhân là $f = \frac{c}{1 - z/2}$ với $c \in \mathbb{C}$. Chúng thuộc $H^2$, và hạt nhân có số chiều 1.
2. Có. Đường cong là đường tròn tâm $-\frac12$ bán kính 1, được đi một lần theo chiều âm. Nó không đi qua 0, và 0 nằm ở phía trong. Vậy chỉ số là 1. Theo @eq:gkrn-both-dimensions, đối chiều của ảnh là 0.
:::

::: solution exr:gkrn-shift-spectrum
1. Đường cong của $z$ là đường tròn đơn vị. Nó quay một vòng quanh mỗi $\lambda$ với $|\lambda| < 1$. Theo @thm:gkrn-spectrum, phổ là đĩa đơn vị đóng. Nếu $(z - \lambda) f = 0$, thì $f = 0$ hầu khắp nơi. Vậy $T(z)$ không có trị riêng. Toán tử liên hợp là $T(z^{-1})$, và $T(z^{-1}) g = \mu g$ có nghĩa là $g_{j+1} = \mu g_j$. Với $g_0 \ne 0$, nghiệm $g_j = \mu^j g_0$ thuộc $\ell^2$ khi và chỉ khi $|\mu| < 1$. Vậy các trị riêng của toán tử liên hợp là các điểm của đĩa đơn vị mở.
2. Ký hiệu $z - \lambda$ có một không điểm trên đường tròn khi và chỉ khi $|\lambda| = 1$. Vậy $T(z) - \lambda$ là một toán tử Fredholm với $|\lambda| \ne 1$. Chỉ số là $-1$ với $|\lambda| < 1$ và 0 với $|\lambda| > 1$.
:::

::: solution exr:gkrn-real-symbol
Một toán tử khả nghịch là một toán tử Fredholm. Nếu $T(a)$ là một toán tử Fredholm, thì $a$ không có không điểm theo @thm:gkrn-gohberg-krein. Nếu hàm thực liên tục $a$ không có không điểm, thì nó không đổi dấu, vì đường tròn liên thông. Khi đó đường cong nằm trên một nửa của trục thực, và $\operatorname{wind} a = 0$. Vậy $T(a)$ khả nghịch theo @thm:gkrn-spectrum. Do đó ba khẳng định tương đương với nhau.
:::

::: solution exr:gkrn-two-inverses
Đặt $K_1 = I - B_1 A$ và $K_2 = I - A B_2$.

1. Ta tính $B_1 A B_2$ theo hai cách: $B_1 (I - K_2) = B_1 A B_2 = (I - K_1) B_2$. Vậy $B_1 - B_2 = B_1 K_2 - K_1 B_2$, và toán tử này compact theo @prop:fred-ideal.
2. Ta có $I - A B_1 = (I - A B_2) - A(B_1 - B_2)$ và $I - B_2 A = (I - B_1 A) + (B_1 - B_2) A$. Mọi số hạng ở vế phải đều compact.
3. Bây giờ $K_1 = K_2 = 0$, và phần 1 cho $B_1 = B_2$. Một nghịch đảo trái và một nghịch đảo phải của cùng một toán tử thì bằng nhau, nên $A$ khả nghịch.
:::

::: solution exr:gkrn-polynomial
Viết $p = p_+ \cdot (z - w_1) \cdots (z - w_m)$, trong đó $p_+$ có mọi không điểm nằm ngoài đĩa đóng.

1. Mọi nhân tử đều thuộc $H^\infty$. Vậy theo @prop:tplz-product,
$$ T(p) = T(p_+) \, T(z - w_1) \cdots T(z - w_m) . $$
Hàm $\frac{1}{p_+}$ cũng thuộc $H^\infty$, và $T(p_+)$ khả nghịch với nghịch đảo $T(\frac{1}{p_+})$. Cho $|w| < 1$. Toán tử $T(z - w)$ là đơn ánh, vì $(z - w) f = 0$ chỉ khi $f = 0$. Ta chỉ ra rằng ảnh của nó là $\{ g \in H^2 : g(w) = 0 \}$. Mỗi hàm $(z - w) f$ bằng 0 tại $w$. Ngược lại, cho $g(w) = 0$, và đặt
$$ h_j = \sum_{l \ge 0} w^l \, g_{j + 1 + l} . $$
Khi đó $\lVert h \rVert_2 \le \sum_l |w|^l \, \lVert g \rVert_2 < \infty$. Với $j \ge 1$, hệ số của $(z - w) h$ là $h_{j-1} - w h_j = g_j$. Với $j = 0$, hệ số là $-w h_0 = -(g(w) - g_0) = g_0$. Vậy $(z - w) h = g$. Ảnh là hạt nhân của phiếm hàm $g \mapsto g(w)$, một phiếm hàm bị chặn trên $H^2$ và khác 0. Đối chiều của ảnh là 1, và chỉ số của $T(z - w)$ là $-1$. Theo @prop:fred-index-product, chỉ số của $T(p)$ là $0 - m = -m$.
2. Đúng các hàm $g$ mà $\frac gp$ giải tích trong đĩa: tại mỗi không điểm của $p$ trong đĩa, $g$ cũng có một không điểm, với bội ít nhất bằng bội của không điểm đó của $p$. Nếu $g = pf$ với $f \in H^2$, thì $\frac gp = f$ giải tích trong đĩa. Nếu $g$ có các không điểm này, ta chia lần lượt cho $z - w_1, \dots, z - w_m$. Theo phần 1, mỗi thương thuộc $H^2$ và vẫn có các không điểm còn lại. Cuối cùng ta chia cho $p_+$. Vậy có $m$ điều kiện, phù hợp với chỉ số.
:::

::: solution exr:gkrn-winding
1. Ta có $a(e^{it}) = 2e^{-it} \big( 1 + \frac12 e^{2it} \big)$. Nhân tử thứ hai nằm trong đĩa tâm 1 bán kính $\frac12$ và có số vòng quấn 0. Nhân tử thứ nhất có số vòng quấn $-1$. Vậy $\operatorname{wind} a = -1$.
2. Chỉ số là 1, và theo @eq:gkrn-both-dimensions, hạt nhân có số chiều 1. Phương trình $T(a) f = 0$ nói rằng $2f_1 = 0$ và $f_{j-1} + 2f_{j+1} = 0$ với $j \ge 1$. Vậy các hệ số lẻ bằng 0, và $f = \frac{c}{1 + z^2/2}$.
3. Bây giờ $a = 2z \big( 1 + \frac{1}{2z^2} \big)$, số vòng quấn là 1, và chỉ số là $-1$. Hạt nhân bằng 0, và có một điều kiện. Toán tử liên hợp có ký hiệu $z + 2z^{-1}$ của phần 2. Vậy $T(a) f = g$ có nghiệm khi và chỉ khi $\sum_{j \ge 0} \big( -\frac12 \big)^j g_{2j} = 0$.
:::

::: solution exr:gkrn-compact-change
1. Lấy $K = -E_0$, số đối của phép chiếu lên các hằng số. Khi đó $(I - E_0) 1 = 0$, và chỉ số của $I - E_0$ là chỉ số của $I$, tức là 0.
2. Lấy $K = -T(a) E_0$. Nó có hạng 1, và $(T(a) + K) 1 = T(a)1 - T(a)1 = 0$.
3. Cho $(T(a) + K) f = 0$. Khi đó $P(af) = -Kf$, và nói chung hàm này khác 0. Vậy $af$ còn có các hệ số với chỉ số $n \ge 0$, và $\overline{af}$ không có dạng $zu$ với $u \in H^2$. Bước đầu tiên của chứng minh không còn đúng, và bước tương ứng cho $g$ cũng vậy.
:::

::: solution exr:gkrn-essential
1. Theo @thm:gkrn-gohberg-krein, $T(a) + K - \lambda = T(a - \lambda) + K$ là một toán tử Fredholm khi và chỉ khi $\lambda \notin a(\mathbb{T})$. Vậy phổ cốt yếu là đường cong $a(\mathbb{T})$ với mỗi toán tử compact $K$.
2. Không có điểm nào. Một điểm của đường cong thuộc phổ cốt yếu của $T(a) + K$, và do đó thuộc phổ của nó. Mọi điểm $\lambda$ còn lại của $\sigma(T(a))$ đều có $\operatorname{wind}(a - \lambda) \ne 0$. Khi đó $T(a) + K - \lambda$ có chỉ số khác 0 với mỗi $K$, và nó không khả nghịch. Với $\operatorname{wind}(a - \lambda) = 1$, chỉ số là $-1$. Toán tử $T(a) - \lambda$ có hạt nhân bằng 0, nhưng ảnh của nó có đối chiều 1. Một toán tử compact $K$ có thể làm cho hạt nhân khác 0, nhưng ảnh của $T(a) + K - \lambda$ không bao giờ là cả không gian.
:::

::: solution exr:gkrn-direct-sum
Ta có $\ker A = \ker A_1 \oplus \ker A_2$ và $\operatorname{ran} A = \operatorname{ran} A_1 \oplus \operatorname{ran} A_2$. Vậy thương của $H_1 \oplus H_2$ theo $\operatorname{ran} A$ là tổng trực tiếp của các thương $H_1 / \operatorname{ran} A_1$ và $H_2 / \operatorname{ran} A_2$. Do đó số chiều của hạt nhân của $A$ là tổng số chiều của hai hạt nhân, và đối chiều của ảnh của $A$ là tổng đối chiều của hai ảnh. Một tổng của hai số chiều hữu hạn khi và chỉ khi cả hai đều hữu hạn. Nếu cả bốn số đều hữu hạn, hiệu của chúng cho $\operatorname{ind} A = \operatorname{ind} A_1 + \operatorname{ind} A_2$.
:::

::: solution exr:gkrn-trace-shift
1. Ta có $BA = I$ và $AB = I - E_{00}$. Hai vết là 0 và 1. Hiệu là $-1$, chỉ số của toán tử dịch phải.
2. Toán tử $E_{01} A$ chuyển 1 thành $z$ rồi thành 1, và chuyển mọi lũy thừa khác thành 0. Vậy $E_{01} A = E_{00}$, và $I - (B + E_{01}) A = -E_{00}$ có vết $-1$. Toán tử $A E_{01}$ chuyển $z$ thành 1 rồi thành $z$, nên $A E_{01} = E_{11}$. Do đó $I - A(B + E_{01}) = E_{00} - E_{11}$ có vết 0. Hiệu lại là $-1$.
3. Vết thứ nhất thay đổi một lượng $-\operatorname{tr} FA$ và vết thứ hai thay đổi một lượng $-\operatorname{tr} AF$. Một toán tử hạng hữu hạn là tích của hai toán tử Hilbert-Schmidt, chẳng hạn $F = F \cdot P_F$ với phép chiếu trực giao $P_F$ lên phần bù trực giao của $\ker F$. Vậy @eq:gkrn-cycle cho $\operatorname{tr} FA = \operatorname{tr} AF$. Cả hai vết thay đổi cùng một lượng.
:::

::: solution exr:gkrn-rational
1. Vì $\sigma(\infty)$ hữu hạn và khác 0, tử số và mẫu số có cùng bậc $n$. Vậy
$$ \sigma(\omega) = \sigma(\infty) \, \prod_{j=1}^n \frac{\omega - w_j}{\omega + i} \, \prod_{j=1}^n \frac{\omega + i}{\omega - p_j} $$
với các không điểm $w_j$ và các cực điểm $p_j$. Ta tìm số vòng quấn của một nhân tử $\frac{\omega - w}{\omega + i}$ với $w \notin \mathbb{R}$. Với $\omega = i \, \frac{1+z}{1-z}$, nhân tử này là
$$ \frac{\omega - w}{\omega + i} = \frac{(i + w) z + (i - w)}{2i} . $$
Đa thức này có không điểm $\frac{w - i}{w + i}$ nếu $w \ne -i$, và nó là hằng số 1 khi $w = -i$. Không điểm này nằm trong đĩa đơn vị khi và chỉ khi $\operatorname{Im} w > 0$. Vậy số vòng quấn là 1 với $\operatorname{Im} w > 0$ và 0 với $\operatorname{Im} w < 0$. Số vòng quấn của một tích là tổng các số vòng quấn. Vậy $\operatorname{wind} \sigma$ là số không điểm trừ đi số cực điểm trong nửa mặt phẳng trên. Theo @thm:gkrn-half-line, chỉ số là số đối của số này.
2. Ký hiệu thứ nhất có các không điểm $2i$ và $3i$ trong nửa mặt phẳng trên và không có cực điểm nào ở đó. Chỉ số là $-2$. Ký hiệu thứ hai có không điểm $2i$ và cực điểm $i$ ở đó, và chỉ số là $1 - 1 = 0$.
:::

::: solution exr:gkrn-scalar-plus-compact
1. Ta có $T(a - \lambda) - K = 0$. Theo @lem:gkrn-translates với $q = 1$, chuẩn $\lVert a - \lambda \rVert_2$ là giới hạn của một dãy gồm toàn số 0. Vậy $a = \lambda$ hầu khắp nơi, và $K = T(a - \lambda) = 0$.
2. Theo @exr:gkrn-essential, phổ của $T(a) + K$ chứa đường cong $a(\mathbb{T})$. Đường cong là một tập liên thông có nhiều hơn một điểm. Vậy hình chiếu của nó lên một trong hai trục là một khoảng có độ dài dương, và đường cong là tập không đếm được. Phổ của một toán tử compact gồm 0 và nhiều nhất đếm được trị riêng (@thm:fred-spectrum). Vậy $T(a) + K$ không bao giờ compact. Nó cũng không phải là một số $\lambda$ cộng với một toán tử compact $L$, vì $\sigma(\lambda + L) = \lambda + \sigma(L)$ đếm được.
:::

::: solution exr:gkrn-only-b
1. Thương $\frac{a - b}{a + b}$ là $-1$, nên chỉ số là 0. Ta có $S^2 = I$. Vậy $A\varphi = tS\varphi = f$ có nghiệm $\varphi = S(t^{-1} f)$, và $A^{-1} f = S(t^{-1} f)$.
2. Ta có $S t^k = t^k$ với $k \ge 0$ và $S t^k = -t^k$ với $k < 0$. Với $k \ge 0$, cả $A$ và $A'$ đều cho $t^{k+1}$. Với $k \le -2$, cả hai đều cho $-t^{k+1}$. Với $k = -1$, ta được $A t^{-1} = t \cdot (-t^{-1}) = -1$ và $A' t^{-1} = S1 = 1$. Vậy $A - A'$ chuyển $t^{-1}$ thành hàm hằng $-2$ và chuyển mọi lũy thừa khác thành 0. Hạng là 1. Đây là phần 2 của @prop:gkrn-semicommutator với $a(t) = t$.
:::

::: solution exr:gkrn-touching
1. Đặt $z = \tau e^{is}$ với $|s| \le \pi$. Khi đó $|g_n(z)| = \big| \frac{1 + e^{is}}{2} \big|^n = \cos^n \frac s2$. Hàm này giảm theo $|s|$. Với $|s| \ge \delta'$, nó không vượt quá $\cos^n \frac{\delta'}{2}$, và với $|s| \le \frac{\delta'}{2}$, nó ít nhất bằng $\cos^n \frac{\delta'}{4}$. Vậy
$$ \int_{|s| \ge \delta'} |f_n|^2 \, dm \le \frac{\cos^{2n}(\delta'/2)}{\frac{\delta'}{2\pi} \cos^{2n}(\delta'/4)} \longrightarrow 0 , $$
vì $\cos \frac{\delta'}{2} < \cos \frac{\delta'}{4}$. Tập $|z - \tau| \ge \delta$ là tập $|s| \ge \delta'$ với một $\delta' > 0$ nào đó (hoặc nó rỗng). Cho $g \in L^2(\mathbb{T})$. Theo bất đẳng thức Cauchy-Schwarz trên hai phần của đường tròn, và với $\lVert f_n \rVert_2 = 1$,
$$ |\langle g, f_n \rangle| \le \Big( \int_{|z - \tau| < \delta} |g|^2 \, dm \Big)^{1/2} + \lVert g \rVert_2 \, \Big( \int_{|z - \tau| \ge \delta} |f_n|^2 \, dm \Big)^{1/2} . $$
Số hạng thứ nhất nhỏ khi $\delta$ nhỏ. Với $\delta$ cố định, số hạng thứ hai tiến tới 0. Vậy $f_n$ hội tụ yếu tới 0.
2. Hàm $f_n$ là một đa thức, nên $S f_n = f_n$ và $A f_n = (a + b) f_n$. Cho $\varepsilon > 0$, và chọn $\delta$ với $|a + b| < \varepsilon$ khi $|z - \tau| < \delta$. Khi đó
$$ \lVert A f_n \rVert_2^2 \le \varepsilon^2 + \lVert a + b \rVert_\infty^2 \int_{|z - \tau| \ge \delta} |f_n|^2 \, dm , $$
và giới hạn trên không vượt quá $\varepsilon^2$. Vậy $A f_n \to 0$. Giả sử $A$ là một toán tử Fredholm. Theo @thm:gkrn-atkinson, có một toán tử bị chặn $B$ với $BA = I + L$ và $L$ compact. Khi đó $f_n = B A f_n - L f_n \to 0$ theo chuẩn, vì $f_n$ hội tụ yếu tới 0. Nhưng $\lVert f_n \rVert_2 = 1$.
3. Các hệ số của $\overline{f_n}$ có chỉ số không vượt quá 0, nên $h_n$ chỉ có các lũy thừa âm. Do đó $S h_n = -h_n$ và $A h_n = (a - b) h_n$. Hơn nữa, $|h_n| = |f_n|$ trên đường tròn. Vậy các phần 1 và 2 đúng với $h_n$, với $a - b$ thay cho $a + b$. Trong cả hai trường hợp, $A$ không phải là toán tử Fredholm. Nếu $a(\tau)^2 = b(\tau)^2$, thì một trong hai trường hợp xảy ra.
:::

::: solution exr:gkrn-triangular
Với $0 \le s \le 1$, gọi $a_s$ là ký hiệu có các phần tử trên đường chéo của $a$, và có các phần tử ở phía trên đường chéo bằng $s$ lần các phần tử tương ứng của $a$. Khi đó $\det a_s = a_{11} \cdots a_{NN}$ không có không điểm. Theo quy tắc Cramer, $c_s = a_s^{-1}$ là một ký hiệu ma trận liên tục. Các phần tử của $T(c_s) T(a_s) - I$ và của $T(a_s) T(c_s) - I$ là các tổng hữu hạn của các toán tử $T(f) T(g) - T(fg)$ với $f$ và $g$ liên tục. Chúng compact theo @prop:gkrn-semicommutator. Vậy $T(a_s)$ là một toán tử Fredholm theo @thm:gkrn-atkinson.

Đường này liên tục theo chuẩn, vì $T(a_s) - T(a_{s'})$ là $s - s'$ nhân với một toán tử bị chặn cố định. Theo phần 3 của @cor:gkrn-calkin, chỉ số của $T(a) = T(a_1)$ là chỉ số của $T(a_0)$. Ký hiệu $a_0$ có dạng chéo, và $T(a_0)$ là tổng trực tiếp của các toán tử $T(a_{jj})$. Theo @exr:gkrn-direct-sum và @thm:gkrn-gohberg-krein, chỉ số của nó là $-\sum_j \operatorname{wind} a_{jj}$.
:::

::: solution exr:gkrn-finite-section
Đặt $R = T(c)$ với $c = \frac1a$ và $B = R^{-1}$.

1. Hàm $c$ liên tục và không có không điểm, và $\operatorname{wind} c = -\operatorname{wind} a = 0$. Vậy $R$ khả nghịch theo @thm:gkrn-spectrum. Theo @eq:gkrn-two-errors, $R \, T(a) = I - H(c) H(\tilde a)$. Nhân bên trái với $B$: ta được $T(a) = B + K$ với $K = -B H(c) H(\tilde a)$, và $K$ compact.
2. Ta có $Q_n = T(z)^n T(z^{-1})^n$. Theo @prop:tplz-product, $T(z^{-1})^n \, T(c) \, T(z)^n = T(z^{-n} c z^n) = R$. Vậy
$$ Q_n R Q_n = T(z)^n \big( T(z^{-1})^n R \, T(z)^n \big) T(z^{-1})^n = T(z)^n \, R \, T(z^{-1})^n . $$
Vì $T(z^{-1})^n T(z)^n = I$, tích của toán tử này với $T(z)^n B \, T(z^{-1})^n$ theo cả hai thứ tự là $T(z)^n T(z^{-1})^n = Q_n$. Vậy $T(z)^n B \, T(z^{-1})^n$ là nghịch đảo trên ảnh của $Q_n$. Các toán tử dịch có chuẩn 1, nên chuẩn của nghịch đảo này không vượt quá $\lVert B \rVert$.
3. Đặt $w = -(Q_n R Q_n)^{-1} Q_n R y$, với nghịch đảo trên ảnh của $Q_n$, và đặt $x = R(y + w)$. Khi đó $Q_n x = Q_n R y + Q_n R Q_n w = 0$, nên $x$ thuộc ảnh của $P_n$. Hơn nữa, $Bx = y + w$, và $P_n B P_n x = P_n (y + w) = y$. Vậy $P_n B P_n$ ánh xạ ảnh của $P_n$ lên chính nó. Không gian này hữu hạn chiều, nên toán tử khả nghịch ở đó, và $D_n y = x$. Theo phần 2, $\lVert w \rVert \le \lVert B \rVert \, \lVert R \rVert \, \lVert y \rVert$. Vậy
$$ \lVert D_n y \rVert = \lVert x \rVert \le \lVert R \rVert \, \big( 1 + \lVert B \rVert \, \lVert R \rVert \big) \, \lVert y \rVert = M_1 \lVert y \rVert , \qquad M_1 = \lVert R \rVert + \lVert R \rVert^2 \lVert B \rVert . $$
4. Cho $f \in H^2$ và $g = Rf$, nên $f = Bg$. Vì $D_n P_n B P_n g = P_n g$,
$$ \lVert D_n P_n f - P_n g \rVert = \lVert D_n P_n B (g - P_n g) \rVert \le M_1 \lVert B \rVert \, \lVert g - P_n g \rVert \longrightarrow 0 , $$
và $P_n g \to g$. Vậy $D_n P_n f \to Rf$. Các toán tử $D_n P_n - R$ có chuẩn không vượt quá $M_1 + \lVert R \rVert$, và chúng tiến tới 0 tại mỗi điểm. Vậy chúng tiến đều tới 0 trên mỗi tập compact. Ảnh của hình cầu đơn vị qua $K$ nằm trong một tập compact. Điều này cho $\lVert (D_n P_n - R) K \rVert \to 0$.
5. Toán tử $I + RK = R(B + K) = R \, T(a)$ khả nghịch, vì $T(a)$ khả nghịch theo @thm:gkrn-spectrum. Gọi $E$ là nghịch đảo của nó, và đặt $G_n = I + D_n P_n K$. Theo phần 4, có một $n_0$ với $\lVert G_n - (I + RK) \rVert \le \frac{1}{2 \lVert E \rVert}$ khi $n \ge n_0$. Chuỗi Neumann chỉ ra rằng $G_n$ khả nghịch với $\lVert G_n^{-1} \rVert \le 2 \lVert E \rVert$. Cho $n \ge n_0$, cho $x$ thuộc ảnh của $P_n$, và đặt $y = T_n(a) x = P_n B P_n x + P_n K x$. Khi đó $D_n y = x + D_n P_n K x = G_n x$. Vậy
$$ \lVert x \rVert \le 2 \lVert E \rVert \, \lVert D_n y \rVert \le 2 \lVert E \rVert \, M_1 \, \lVert T_n(a) x \rVert . $$
Do đó $T_n(a)$ là đơn ánh. Một ma trận vuông là đơn ánh thì khả nghịch, và $\lVert T_n(a)^{-1} \rVert \le M = 2 \lVert E \rVert M_1$.
6. Đặt $f = T(a)^{-1} g$. Với $n \ge n_0$,
$$ T_n(a)^{-1} P_n g - P_n f = T_n(a)^{-1} P_n \big( T(a) f - T(a) P_n f \big) , $$
và chuẩn không vượt quá $M \, \lVert T(a) \rVert \, \lVert f - P_n f \rVert \to 0$. Vì $P_n f \to f$, ta được điều phải chứng minh.
:::

::: solution exr:gkrn-counts
Ta lấy $a(z) = z^2 + \frac{3}{2z}$. Các không điểm của $a - \lambda$ là các không điểm của đa thức $z^3 - \lambda z + \frac32$.

1. Đường cong có một phần giữa quanh 0, được đi theo chiều âm, và ba vòng được đi theo chiều dương. Với $n = 120$ cột và $\varepsilon = 10^{-3}$, chương trình tìm được:

| $\lambda$ | số vòng của đường cong | số chiều hạt nhân của $T(a) - \lambda$ | số chiều hạt nhân của toán tử liên hợp | môđun của các không điểm |
| --- | --- | --- | --- | --- |
| $0$ | $-1$ | 1 | 0 | $1.145$ ba lần |
| $2$ | $1$ | 0 | 1 | $0.940$ hai lần và $1.698$ |
| $1 + i$ | $0$ | 0 | 0 | $0.768$, $1.329$ và $1.469$ |

2. Hàm $a - \lambda$ có một lũy thừa của $z$ ở mẫu số. Vậy số vòng quấn là số không điểm trong đĩa trừ đi 1. Ta được $0 - 1$, $2 - 1$ và $1 - 1$, như trong bảng. Với $\lambda = 0$, vectơ của hạt nhân là $\frac{1}{1 + 2z^3/3}$.
3. Câu trả lời có thể thay đổi. Với $n = 60$ cột, kết quả đếm cho toán tử liên hợp tại $\lambda = 2$ là 0. Vectơ của hạt nhân ở đó giảm như $0.940^j$. Sau khi cắt tại 60, sai số có cấp $0.940^{60} \approx 0.024$, và số này lớn hơn $\varepsilon$. Với $n = 120$, ta có $0.940^{120} \approx 6 \cdot 10^{-4}$, và kết quả đếm là đúng. Vậy các không điểm ở gần đường tròn đòi hỏi nhiều cột.
4. Điểm $\lambda = \frac52 = a(1)$ nằm trên đường cong. Chương trình cho các số sau đối với `Nullity` của $T(a) - \frac52$:

| | $n = 60$ | $n = 120$ | $n = 240$ |
| --- | --- | --- | --- |
| $\varepsilon = 0.1$ | 2 | 5 | 11 |
| $\varepsilon = 0.03$ | 1 | 2 | 4 |
| $\varepsilon = 0.01$ | 0 | 0 | 1 |

Kết quả đếm tăng theo $n$, và nó nhỏ đi khi $\varepsilon$ nhỏ đi. Nó không bao giờ ổn định. Lý do là $a - \lambda$ nhỏ ở gần $z = 1$. Vậy các hàm tập trung ở gần điểm này có ảnh nhỏ, và khi $n$ tăng, càng ngày càng có nhiều chỗ cho chúng. Ảnh của toán tử không đóng. Các con số không nói gì về hạt nhân.
:::

::: solution exr:gkrn-lean-shift
Kiểu `H` là không gian $\ell^2(\mathbb{N})$ của Mathlib. Sai số $I - VW$ chuyển $f$ thành $f_0 e_0$. Định lý `error_rank` nói rằng ảnh của nó có số chiều 1. Quan hệ `≈` có nghĩa là hiệu của hai ánh xạ tuyến tính có ảnh hữu hạn chiều. Vậy `left_error` và `right_error` nói rằng $W$ là một nghịch đảo của $V$ modulo các toán tử hạng hữu hạn, và điều này cho tính chất Fredholm. Để tìm chỉ số, ta không tính ảnh của $V$. Ánh xạ $W$ là toàn ánh, và hạt nhân của nó có số chiều 1, nên chỉ số của nó là 1. Chỉ số của $WV = I$ là 0, và chỉ số của một tích là tổng các chỉ số.

```lean
import Mathlib.Analysis.Normed.Lp.lpSpace
import Mathlib.Analysis.Normed.Operator.Fredholm.Basic

noncomputable section

open scoped LinearMap.FiniteRangeSetoid

/-- The space of square summable sequences. -/
abbrev H := lp (fun _ : ℕ => ℂ) 2

/-- The exponent of the norm is positive. -/
theorem exponent_pos : 0 < (2 : ENNReal).toReal := by norm_num

/-- The right shift of a sequence. -/
def up (f : ℕ → ℂ) : ℕ → ℂ
  | 0 => 0
  | n + 1 => f n

/-- The right shift does not change the sum of the squares. -/
theorem sum_up (f : H) :
    HasSum (fun n => ‖up f n‖ ^ (2 : ENNReal).toReal) (‖f‖ ^ (2 : ENNReal).toReal) := by
  rw [← hasSum_nat_add_iff' 1]
  simpa [up] using lp.hasSum_norm exponent_pos f

/-- The squares of the left shift have a finite sum. -/
theorem sum_down (f : H) : Summable fun n => ‖f (n + 1)‖ ^ (2 : ENNReal).toReal :=
  (summable_nat_add_iff 1).2 (lp.hasSum_norm exponent_pos f).summable

/-- The right shift. -/
def V : H →L[ℂ] H :=
  LinearMap.mkContinuous
    { toFun := fun f => ⟨up f, memℓp_gen (sum_up f).summable⟩
      map_add' := fun f g => by ext n; cases n; exacts [(add_zero _).symm, rfl]
      map_smul' := fun c f => by ext n; cases n <;> simp [up] } 1 fun f => by
    refine lp.norm_le_of_tsum_le exponent_pos (by positivity) ?_
    rw [one_mul]
    exact (sum_up f).tsum_eq.le

/-- The left shift. -/
def W : H →L[ℂ] H :=
  LinearMap.mkContinuous
    { toFun := fun f => ⟨fun n => f (n + 1), memℓp_gen (sum_down f)⟩
      map_add' := fun f g => by ext n; rfl
      map_smul' := fun c f => by ext n; simp } 1 fun f => by
    refine lp.norm_le_of_tsum_le exponent_pos (by positivity) ?_
    rw [one_mul, lp.norm_rpow_eq_tsum exponent_pos f,
      (lp.hasSum_norm exponent_pos f).summable.tsum_eq_zero_add]
    exact le_add_of_nonneg_left (by positivity)

@[simp] theorem V_zero (f : H) : V f 0 = 0 := rfl
@[simp] theorem V_succ (f : H) (n : ℕ) : V f (n + 1) = f n := rfl
@[simp] theorem W_apply (f : H) (n : ℕ) : W f n = f (n + 1) := rfl

/-- The left shift is a left inverse of the right shift. -/
theorem W_comp_V : W ∘L V = .id ℂ H := by
  ext f n; simp

/-- The first unit vector. -/
def e : H := lp.single 2 0 1

/-- The error `I - V W` keeps only the first entry. -/
theorem error_apply (f : H) : (.id ℂ H - V ∘L W) f = f 0 • e := by
  ext n; cases n <;> simp [e, lp.single_apply]

/-- The range of the error is spanned by the first unit vector. -/
theorem error_range : (ContinuousLinearMap.id ℂ H - V ∘L W).range = Submodule.span ℂ {e} := by
  ext g
  rw [Submodule.mem_span_singleton]
  constructor
  · rintro ⟨f, rfl⟩
    exact ⟨f 0, (error_apply f).symm⟩
  · rintro ⟨c, rfl⟩
    exact ⟨c • e, by
      have := error_apply (c • e)
      simpa [e, lp.single_apply] using this⟩

/-- The error has rank 1. -/
theorem error_rank : Module.finrank ℂ (ContinuousLinearMap.id ℂ H - V ∘L W).range = 1 := by
  rw [error_range]
  refine finrank_span_singleton fun h => ?_
  have := congrArg (fun f : H => f 0) h
  simp [e] at this

/-- The first error has finite rank. -/
theorem left_error : (W : H →ₗ[ℂ] H) ∘ₗ (V : H →ₗ[ℂ] H) ≈ .id := by
  have h : (W : H →ₗ[ℂ] H) ∘ₗ (V : H →ₗ[ℂ] H) = .id :=
    congrArg ContinuousLinearMap.toLinearMap W_comp_V
  rw [h]

/-- The second error has finite rank. -/
theorem right_error : (V : H →ₗ[ℂ] H) ∘ₗ (W : H →ₗ[ℂ] H) ≈ .id := by
  refine Setoid.symm ?_
  rw [LinearMap.FiniteRangeSetoid.equiv_iff_hasFiniteRange]
  have h : (ContinuousLinearMap.id ℂ H - V ∘L W).range.FG := by
    rw [error_range]
    exact Submodule.fg_span_singleton e
  exact h

/-- The right shift is a Fredholm operator. -/
theorem V_isFredholm : V.IsFredholm :=
  ContinuousLinearMap.isFredholm_iff_exists_isQuasiInverse.2 ⟨W, left_error, right_error⟩

/-- The left shift is a Fredholm operator. -/
theorem W_isFredholm : W.IsFredholm :=
  .of_isQuasiInverse ⟨right_error, left_error⟩

/-- The null space of the left shift is the range of the error. -/
theorem W_ker : W.ker = Submodule.span ℂ {e} := by
  rw [← error_range]
  ext f
  constructor
  · intro h
    refine ⟨f, ?_⟩
    have h : W f = 0 := h
    simp [h]
  · rintro ⟨g, rfl⟩
    show W (g - V (W g)) = 0
    ext n; simp

/-- The left shift is onto. -/
theorem W_surjective : Function.Surjective W := fun f =>
  ⟨V f, congrArg (fun A : H →L[ℂ] H => A f) W_comp_V⟩

/-- The left shift has the index 1. -/
theorem W_index : W.index = 1 := by
  have h : W.index = Module.finrank ℂ W.ker :=
    LinearMap.index_of_surjective (f := (W : H →ₗ[ℂ] H)) W_surjective
  rw [h, W_ker, ← error_range, error_rank]
  rfl

/-- The right shift has the index -1. -/
theorem V_index : V.index = -1 := by
  have h := W_isFredholm.index_comp V_isFredholm
  have h0 : (ContinuousLinearMap.id ℂ H).index = 0 :=
    LinearMap.index_of_bijective (f := (.id : H →ₗ[ℂ] H)) Function.bijective_id
  rw [W_comp_V, W_index, h0] at h
  linarith
```
:::
