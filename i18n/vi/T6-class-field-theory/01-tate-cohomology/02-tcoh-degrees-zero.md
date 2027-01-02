---
title: "Các nhóm ở bậc 0 và -1"
source: content/T6-class-field-theory/01-tate-cohomology/02-tcoh-degrees-zero.md
source_hash: "9b2557a8"
translator: agent
reviewed_by: ""
---

Hạt nhân và đối hạt nhân của ánh xạ chuẩn là hai nhóm Tate đầu tiên. Ở đây ta định nghĩa chúng bằng công thức, và Mục 3 cho một định nghĩa ở mọi bậc phù hợp với các công thức này.

::: definition def:tcoh-tate-low (Các nhóm Tate ở bậc 0 và -1) {lean="none: Mathlib dựng các nhóm này bên trong tateCohomology từ phức tateComplex, với ánh xạ Rep.tateNorm giữa các bậc -1 và 0; ở đây ta dùng các thương"}
Cho $G$ là một nhóm hữu hạn và $M$ là một $G$-môđun. Các *nhóm Tate* bậc $0$ và $-1$ là
$$ \widehat{H}^0(G, M) = M^G/N_GM , \qquad \widehat{H}^{-1}(G, M) = \ker(N_G)/I_GM , $$ {#eq:tcoh-tate-low}
trong đó $\ker(N_G) = \{ m \in M : N_Gm = 0 \}$. Chúng là đối hạt nhân và hạt nhân của ánh xạ chuẩn $M_G \to M^G$ trong @eq:tcoh-norm-map.
:::

Một đồng cấu $f\colon M \to M'$ của các $G$-môđun giao hoán với $N_G$, và nó ánh xạ $M^G$ vào $M'^G$ và $I_GM$ vào $I_GM'$. Vậy nó cảm sinh các ánh xạ $f_*$ trên $\widehat{H}^0$ và $\widehat{H}^{-1}$, và cả hai nhóm là các hàm tử của $M$. Vì $N_G$ tác động như $\lvert G \rvert$ trên $M^G$, nhóm $\widehat{H}^0(G, M)$ bị $\lvert G \rvert$ triệt tiêu. Điều này cũng đúng với $\widehat{H}^{-1}$: nếu $N_Gm = 0$, thì $\lvert G \rvert m = \sum_g (m - gm)$ nằm trong $I_GM$.

::: example ex:tcoh-low-examples (Ba môđun)
1. Cho $M = \mathbb{Z}$ với tác động tầm thường. Khi đó $N_G$ là phép nhân với $n = \lvert G \rvert$. Nó là đơn ánh, và $I_G\mathbb{Z} = 0$. Vậy $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/n$ và $\widehat{H}^{-1}(G, \mathbb{Z}) = 0$.
2. Cho $M = \mathbb{Z}[G]$ với $G$ tác động bằng phép nhân bên trái. Một phần tử $x = \sum_g a_g g$ được $G$ cố định khi và chỉ khi mọi $a_g$ bằng nhau, nên $M^G = \mathbb{Z}N_G = N_GM$ và $\widehat{H}^0 = 0$. Ngoài ra $N_Gx = \varepsilon(x)N_G$, nên $\ker(N_G) = I_G = I_GM$ và $\widehat{H}^{-1} = 0$.
3. Cho $G = \{1, \tau\}$ tác động lên $M = \mathbb{C}^\times$ bằng phép liên hợp phức. Ta viết nhóm $M$ theo lối nhân, nên $N_Gz = z\bar z$ và $I_GM$ là tập các thương $\tau(z)/z = \bar z/z$. Khi đó $\widehat{H}^0 = \mathbb{R}^\times/\mathbb{R}_{>0}$ có cấp $2$. Hạt nhân của chuẩn là đường tròn đơn vị. Mỗi $w$ trên đường tròn là $\bar z/z$ với $z$ là một căn bậc hai của $\bar w$, vì khi đó $\lvert z \rvert = 1$ và $\bar z/z = \bar z^2 = w$. Vậy $\widehat{H}^{-1} = 0$.
:::

Trong ví dụ thứ ba $H^1(G, \mathbb{C}^\times) = 0$ theo Định lý 90 của Hilbert (@thm:grco-hilbert-90). Mục 6 tìm mọi nhóm Tate của môđun này.

::: pitfall pit:tcoh-low-not-old (Một nhóm mới ở bậc 0)
Nhóm $\widehat{H}^0(G, M)$ là một thương của $H^0(G, M) = M^G$, và $\widehat{H}^{-1}(G, M)$ là một nhóm con của $H_0(G, M) = M_G$. Chúng không phải là các nhóm cũ. Với $M = \mathbb{Z}$, cả hai nhóm cũ đều là $\mathbb{Z}$, còn các nhóm mới là $\mathbb{Z}/n$ và $0$. Chỉ các bậc $q \geq 1$ và $q \leq -2$ giữ các nhóm cũ (@prop:tcoh-agree).
:::

## Dãy khớp ở giữa

Cho
$$ 0 \to A \xrightarrow{\ \alpha\ } B \xrightarrow{\ \beta\ } C \to 0 $$ {#eq:tcoh-ses}
là một dãy khớp các $G$-môđun. Ta cần hai đồng cấu nối của A10, và ta viết chúng ra bằng đối xích và xích. Dãy đối đồng điều có $\delta\colon C^G \to H^1(G, A)$. Với $c \in C^G$, chọn $b \in B$ với $\beta(b) = c$. Khi đó $\beta(gb - b) = gc - c = 0$, nên $gb - b = \alpha(a_g)$ với một $a_g \in A$ duy nhất, và $\delta(c)$ là lớp của đồng cấu chéo $g \mapsto a_g$ (@lem:grco-crossed).

Dãy đồng điều có $\partial\colon H_1(G, C) \to A_G$. Ta tính $H_1$ bằng giải thức bar (@thm:grco-bar). Theo @eq:grco-resolution, một $1$-xích là một tổng hữu hạn $\sum_g [g] \otimes c_g$, và bờ của $[g] \otimes c$ là $g^{-1}c - c$, vì $[g]$ có bờ $g[\,] - [\,]$ và $g[\,] \otimes c = [\,] \otimes g^{-1}c$. Vậy một $1$-chu trình có $\sum_g (g^{-1}c_g - c_g) = 0$. Chọn $b_g \in B$ với $\beta(b_g) = c_g$. Khi đó $\sum_g (g^{-1}b_g - b_g) = \alpha(a)$ với một $a \in A$ duy nhất, và $\partial$ ánh xạ lớp của chu trình đến lớp của $a$ trong $A_G$. Đây là quy tắc thường dùng cho một đồng cấu nối: nâng lên, áp dụng vi phân, rồi kéo về.

::: proposition prop:tcoh-norm-sequence (Dãy chuẩn) {lean="none: Mathlib có dãy khớp dài của tateCohomology với TateCohomology.δ, nhưng không có dãy này với các thương của def:tcoh-tate-low"}
Cho @eq:tcoh-ses là khớp. Khi đó dãy
$$ \begin{aligned} & H_1(G, C) \xrightarrow{\ \partial\ } \widehat{H}^{-1}(G, A) \xrightarrow{\alpha_*} \widehat{H}^{-1}(G, B) \xrightarrow{\beta_*} \widehat{H}^{-1}(G, C) \xrightarrow{\ \delta\ } \\ & \qquad \widehat{H}^{0}(G, A) \xrightarrow{\alpha_*} \widehat{H}^{0}(G, B) \xrightarrow{\beta_*} \widehat{H}^{0}(G, C) \xrightarrow{\ \delta\ } H^1(G, A) \end{aligned} $$ {#eq:tcoh-norm-sequence}
là khớp. Ở đây $\partial$ và ánh xạ $\delta$ cuối cùng được cảm sinh bởi các đồng cấu nối của đồng điều và đối đồng điều. Ánh xạ $\delta$ ở giữa gửi lớp của $c$ với $N_Gc = 0$ đến lớp của $a \in A^G$ với $\alpha(a) = N_Gb$, trong đó $b \in B$ là một phần tử bất kỳ với $\beta(b) = c$.
:::

::: proof
Kế hoạch là áp dụng bổ đề con rắn cho ba ánh xạ chuẩn, rồi kiểm tra bằng tay hai đầu, nơi các đồng cấu nối cũ đi vào. Để cho thấy mọi bước, ta cũng kiểm tra tính khớp ở giữa bằng các phần tử.

*Biểu đồ.* Các hàng
$$ A_G \xrightarrow{\alpha} B_G \xrightarrow{\beta} C_G \to 0 , \qquad 0 \to A^G \xrightarrow{\alpha} B^G \xrightarrow{\beta} C^G $$
là khớp, theo hai dãy khớp dài của A10. Các ánh xạ chuẩn $N_A$, $N_B$ và $N_C$ của @eq:tcoh-norm-map đi từ hàng thứ nhất đến hàng thứ hai, và chúng giao hoán với $\alpha$ và $\beta$. Các hạt nhân của chúng là các nhóm $\widehat{H}^{-1}$, và các đối hạt nhân của chúng là các nhóm $\widehat{H}^0$. Bổ đề con rắn (@thm:chcx-snake) cho một dãy khớp từ $\ker N_A$ đến $\operatorname{coker} N_C$, và đồng cấu nối của nó là ánh xạ $\delta$ ở giữa trong phát biểu.

*Ánh xạ $\delta$ được định nghĩa tốt.* Cho $c \in C$ với $N_Gc = 0$, và cho $\beta(b) = c$. Khi đó $\beta(N_Gb) = N_Gc = 0$, nên $N_Gb = \alpha(a)$ với một $a \in A$ duy nhất. Vì $\alpha(ga) = gN_Gb = N_Gb = \alpha(a)$ và $\alpha$ là đơn ánh, ta có $a \in A^G$. Một phần tử nâng khác của $c$ là $b + \alpha(a')$, và nó đổi $a$ thành $a + N_Ga'$. Nếu ta thay $c$ bởi $c + (gc' - c')$, ta có thể nâng nó lên $b + (gb' - b')$ với $\beta(b') = c'$, và $N_G$ triệt tiêu $gb' - b'$. Vậy lớp của $a$ trong $A^G/N_GA$ chỉ phụ thuộc vào lớp của $c$ trong $\ker(N_C)/I_GC$.

*Đầu bên trái.* Trước hết, $\partial$ ánh xạ vào $\widehat{H}^{-1}(G, A)$. Với các ký hiệu ở trên, $\alpha(N_Ga) = \sum_g (N_Gg^{-1}b_g - N_Gb_g) = 0$, vì $N_Gg^{-1} = N_G$. Vì $\alpha$ là đơn ánh, $N_Ga = 0$. Bây giờ cho $x \in \widehat{H}^{-1}(G, A)$ với $\alpha_*x = 0$. Khi đó $x$ nằm trong hạt nhân của $A_G \to B_G$, và hạt nhân này là ảnh của $\partial$ theo dãy đồng điều. Ngược lại, $\alpha_*\partial = 0$ đã đúng trong $B_G$. Vậy dãy khớp tại $\widehat{H}^{-1}(G, A)$.

*Tính khớp tại $\widehat{H}^{-1}(G, B)$.* Ta có $\beta\alpha = 0$. Cho $b \in \ker(N_B)$ với $\beta(b) \in I_GC$, chẳng hạn $\beta(b) = \sum_i (g_ic_i - c_i)$. Nâng mỗi $c_i$ lên $b_i$, và đặt $b' = b - \sum_i (g_ib_i - b_i)$. Khi đó $\beta(b') = 0$, nên $b' = \alpha(a)$. Ngoài ra $\alpha(N_Ga) = N_Gb' = N_Gb = 0$, nên $a \in \ker(N_A)$, và lớp của $b$ là ảnh qua $\alpha_*$ của lớp của $a$.

*Tính khớp tại $\widehat{H}^{-1}(G, C)$.* Nếu $b \in \ker(N_B)$, thì $b$ là một phần tử nâng của $\beta(b)$ với $N_Gb = 0 = \alpha(0)$, nên $\delta\beta_* = 0$. Ngược lại, cho $\delta$ của lớp của $c$ bằng $0$. Khi đó $N_Gb = \alpha(a)$ với $a = N_Ga''$ cho một $a'' \in A$ nào đó. Phần tử $b' = b - \alpha(a'')$ là một phần tử nâng khác của $c$, và $N_Gb' = \alpha(a) - \alpha(N_Ga'') = 0$. Vậy lớp của $c$ là ảnh qua $\beta_*$ của lớp của $b'$.

*Tính khớp tại $\widehat{H}^0(G, A)$.* Nếu $\alpha(a) = N_Gb$, thì $\alpha(a) \in N_GB$, nên $\alpha_*\delta = 0$. Ngược lại, cho $a \in A^G$ với $\alpha(a) = N_Gb$ cho một $b \in B$ nào đó. Khi đó $c = \beta(b)$ có $N_Gc = \beta(\alpha(a)) = 0$, và theo định nghĩa $\delta$ ánh xạ lớp của $c$ đến lớp của $a$.

*Tính khớp tại $\widehat{H}^0(G, B)$.* Ta có $\beta\alpha = 0$. Cho $b \in B^G$ với $\beta(b) = N_Gc$. Chọn $b''$ với $\beta(b'') = c$. Khi đó $b - N_Gb''$ nằm trong $B^G$ và trong $\ker \beta$, nên nó là $\alpha(a)$ với $a \in A^G$. Vậy lớp của $b$ là ảnh qua $\alpha_*$ của lớp của $a$.

*Đầu bên phải.* Đồng cấu nối $\delta\colon C^G \to H^1(G, A)$ triệt tiêu $N_GC$. Thật vậy, nếu $c = N_Gc'$ và $\beta(b') = c'$, thì $b = N_Gb'$ là một phần tử nâng của $c$ với $gb - b = 0$ với mọi $g$, nên đồng cấu chéo bằng $0$. Vậy $\delta$ cảm sinh một ánh xạ trên $\widehat{H}^0(G, C)$. Hạt nhân của nó là ảnh của $B^G$, theo tính khớp của dãy đối đồng điều tại $C^G$. Ảnh này cũng là ảnh của $\beta_*$, nên dãy khớp tại $\widehat{H}^0(G, C)$.
:::

Mệnh đề này là phần của dãy dài mà hai dãy cũ không thể cho. Cùng với hai dãy cũ, nó tạo thành một dãy đi tiếp sang bên trái với các nhóm đồng điều và sang bên phải với các nhóm đối đồng điều. Mục 3 làm cho dãy này khớp tại mọi vị trí.

::: example ex:tcoh-norm-sequence-c2 (Trở lại môđun dấu)
Với dãy @eq:tcoh-opening-sequence, các nhóm của @eq:tcoh-norm-sequence là $0$, $0$, $\mathbb{Z}/2$, $\mathbb{Z}/2$, $0$, $0$ ở các vị trí từ $\widehat{H}^{-1}(G, A)$ đến $\widehat{H}^0(G, C)$. Vậy $\delta$ phải là một đẳng cấu. Ta kiểm tra điều này bằng công thức: lớp của $1 \in \mathbb{Z}^-$ được nâng lên $b = 1 \in \mathbb{Z}[G]$, và $N_Gb = 1 + \tau$ là ảnh của $a = 1 \in \mathbb{Z}$. Vậy $\delta$ ánh xạ phần tử sinh đến phần tử sinh của $\mathbb{Z}/2$.
:::

::: check chk:tcoh-degrees-zero
1. Cho $G$ là nhóm cyclic cấp $4$ với phần tử sinh $\sigma$, và cho $\sigma$ tác động lên $M = \mathbb{Z}/5$ như phép nhân với $2$. Tìm $\widehat{H}^0(G, M)$ và $\widehat{H}^{-1}(G, M)$.
2. Chỉ ra rằng $\widehat{H}^{-1}(G, \mathbb{Z}^-) = \mathbb{Z}/2$ với $G$ cấp $2$, trực tiếp từ @eq:tcoh-tate-low.
3. Áp dụng @prop:tcoh-norm-sequence cho $0 \to \mathbb{Z} \xrightarrow{\,2\,} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ với tác động tầm thường của một nhóm cấp $2$. Những ánh xạ nào là đẳng cấu?
:::
