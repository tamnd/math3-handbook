---
title: "Định lý của M. Riesz"
source: content/N13-harmonic-analysis/03-hilbert-transform/02-hht-riesz.md
source_hash: "ab457eb8"
translator: agent
reviewed_by: ""
---

Với $f \in L^2$, biến đổi $\frac12 (f + iHf)^{\wedge}$ là $\hat f$ trên $(0, \infty)$ và là $0$ trên $(-\infty, 0)$. Vậy $F = f + iHf$ chỉ có các tần số dương. Khi đó bình phương $F^2$ cũng chỉ có các tần số dương, vì biến đổi của một tích là một tích chập. Trên các hàm như vậy $H$ là phép nhân với $-i$. Với $f$ thực, ta so sánh phần thực và phần ảo của $H(F^2) = -iF^2$ và được một đẳng thức cho $(Hf)^2$.

## Một đẳng thức cho bình phương

::: lemma lem:hht-square (Bình phương của một biến đổi Hilbert) {lean="none: Mathlib has no Hilbert transform"}
Cho $f \in L^2(\mathbb{R}) \cap L^\infty(\mathbb{R})$. Khi đó $f \, Hf \in L^2(\mathbb{R})$, nên $H(f \, Hf)$ được xác định, và
$$ (Hf)^2 = f^2 + 2 H(f \, Hf) \qquad \text{hầu khắp nơi.} $$ {#eq:hht-square}
Nói riêng, $(Hf)^2 \in L^2(\mathbb{R})$ và $Hf \in L^4(\mathbb{R})$.
:::

@exr:hht-square yêu cầu chứng minh bằng ký hiệu, và chứng minh đó cũng dùng được cho $f$ phức. Tích $f \, Hf$ thuộc $L^2$ vì $f$ bị chặn và $Hf \in L^2$. @fig:hht-square cho thấy ba hàm này với một hàm tam giác.

Với $f = \frac{1}{1 + x^2}$ ta có $(Hf)^2 - f^2 = \frac{x^2 - 1}{(1 + x^2)^2}$. Vậy bổ đề cho một cặp mới: biến đổi của $\frac{x}{(1 + x^2)^2}$ là $\frac{x^2 - 1}{2 (1 + x^2)^2}$.

::: figure fig:hht-square {fig=n13-hht-square width=0.95}
Trái: hàm tam giác $f(x) = \max(0, 1 - |x|)$ và $Hf$. Phải: hàm $f \, Hf$ và biến đổi $H(f \, Hf)$ của nó. Các chấm là các giá trị của $\frac12 ((Hf)^2 - f^2)$, tính từ hình bên trái. Chúng nằm trên đường cong của $H(f \, Hf)$.
:::

Đẳng thức này biến một cận trên $L^p$ thành một cận trên $L^{2p}$. Giả sử $\lVert Hg \rVert_p \le c \lVert g \rVert_p$. Chuẩn của $(Hf)^2$ trong $L^p$ là $\lVert Hf \rVert_{2p}^2$, và $\lVert f \, Hf \rVert_p \le \lVert f \rVert_{2p} \lVert Hf \rVert_{2p}$ theo bất đẳng thức Hölder. Vậy với $X = \lVert Hf \rVert_{2p} / \lVert f \rVert_{2p}$ ta có
$$ X^2 \le 1 + 2cX , \qquad \text{tức là} \qquad X \le c + \sqrt{c^2 + 1} . $$ {#eq:hht-doubling}
Ta bắt đầu tại $p = 2$ với $c = 1 = \cot \frac\pi4$. Nếu $c = \cot \gamma$ với $0 < \gamma < \frac\pi2$, thì $c + \sqrt{c^2 + 1} = \frac{\cos\gamma + 1}{\sin\gamma} = \cot \frac\gamma2$. Vậy mỗi bước chia đôi góc.

## Cận

::: theorem thm:hht-riesz (M. Riesz) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Cho $1 < p < \infty$. Có một hằng số $C$ sao cho $\lVert Hf \rVert_p \le C \lVert f \rVert_p$ với mọi $f \in L^2(\mathbb{R}) \cap L^p(\mathbb{R})$. Gọi $N_p$ là hằng số nhỏ nhất như vậy.

1. Ta có $N_p \le \cot \frac{\pi}{2p}$ với $p = 2, 4, 8, \dots$, ta có $N_{p'} = N_p$, và $N_p \le \frac4\pi \max(p, p')$ với mọi $p$.
2. Toán tử $H$ có đúng một mở rộng từ $L^2 \cap L^p$ thành một toán tử bị chặn trên $L^p(\mathbb{R})$. Ta vẫn gọi nó là $H$. Nó có chuẩn $N_p$, và các mở rộng cho hai số mũ trùng nhau trên các hàm thuộc cả hai không gian.
3. Ta có $H^2 = -I$ trên $L^p(\mathbb{R})$, và @eq:hht-transpose đúng với $f \in L^p(\mathbb{R})$ và $g \in L^{p'}(\mathbb{R})$.
:::

Đây là **định lý M. Riesz**.

::: proof
*Bước 1: các lũy thừa của $2$.* Đặt $c_p = \cot \frac{\pi}{2p}$. Ta chứng minh bằng quy nạp với $p = 2, 4, 8, \dots$ rằng $\lVert Hf \rVert_p \le c_p \lVert f \rVert_p$ với mọi $f \in L^2 \cap L^\infty$. Với $p = 2$ điều này đúng với $c_2 = 1$. Giả sử nó đúng với $p$, và cho $f \in L^2 \cap L^\infty$ với $f \ne 0$. Khi đó $f \in L^p$, nên $Hf \in L^p$. Hàm $f \, Hf$ thuộc $L^2$ và thuộc $L^p$. Để áp dụng cận cho nó ta cần các hàm bị chặn, nên đặt $h_k = f \, Hf \, 1_{\{|Hf| \le k\}}$. Khi đó $h_k \to f \, Hf$ trong $L^2$ và trong $L^p$, và $H h_k \to H(f \, Hf)$ trong $L^2$. Một dãy con hội tụ hầu khắp nơi, và bổ đề Fatou cho $\lVert H(f \, Hf) \rVert_p \le c_p \lVert f \, Hf \rVert_p < \infty$. Theo @eq:hht-square, $(Hf)^2$ thuộc $L^p$, nên $\lVert Hf \rVert_{2p}$ hữu hạn. Do đó @eq:hht-doubling đúng với $c = c_p$, và $X \le \cot \frac{\pi}{4p} = c_{2p}$.

*Bước 2: $p \ge 2$.* Cho $2^k \le p \le 2^{k+1}$ với $k \ge 1$. Bước 1 cho các cận tại cả hai đầu mút trên $S(\mathbb{R})$. Theo @thm:hip-riesz-thorin và @rem:hip-extension, cận đúng tại $p$ trên $S(\mathbb{R})$, với một hằng số không quá hằng số lớn hơn, $c_{2^{k+1}}$. Vì $\cot t \le \frac1t$ trên $(0, \frac\pi2)$, ta có $c_{2^{k+1}} \le \frac{2}{\pi} 2^{k+1} \le \frac4\pi p$. Với $f \in L^2 \cap L^p$ có các $s_n \in S(\mathbb{R})$ hội tụ về $f$ trong $L^2$ và trong $L^p$. Khi đó $H s_n \to Hf$ trong $L^2$, và bổ đề Fatou trên một dãy con cho cận với $f$. Nếu $p$ là một lũy thừa của $2$ thì không cần phép nội suy. Bước 1 cho cận trên $S(\mathbb{R})$ với hằng số $c_p$, và cùng phép lấy giới hạn đó cho cận với $f$. Vậy $N_p \le c_p$.

*Bước 3: $1 < p < 2$.* Cho $f \in L^2 \cap L^p$ và $g \in S(\mathbb{R})$. Theo @eq:hht-transpose và bất đẳng thức Hölder,
$$ \Big| \int (Hf) \, g \, dx \Big| = \Big| \int f \, (Hg) \, dx \Big| \le N_{p'} \lVert f \rVert_p \lVert g \rVert_{p'} , $$
nên $\lVert Hf \rVert_p \le N_{p'} \lVert f \rVert_p$ theo @lem:hip-converse. Do đó $N_p \le N_{p'}$, và @exr:hht-dual-norm cho dấu bằng.

*Bước 4: mở rộng.* Không gian $L^2 \cap L^p$ trù mật trong $L^p$ và $L^p$ đầy đủ, nên @thm:cmpl-extension cho mở rộng. Nếu $f \in L^p \cap L^r$, thì các hàm $s_n$ của Bước 2 hội tụ về $f$ theo cả hai chuẩn. Vậy một dãy con của $H s_n$ hội tụ hầu khắp nơi về cả hai mở rộng, nên chúng trùng nhau. Cả hai vế của $H^2 f = -f$ liên tục trên $L^p$ và trùng nhau trên không gian con trù mật $S(\mathbb{R})$, vì $Hs \in L^2 \cap L^p$ với $s \in S(\mathbb{R})$. @exr:hht-transpose là khẳng định cuối.
:::

::: example ex:hht-constants (Các hằng số)
Với $p = 2, 4, 8, 16$ các cận $\cot \frac{\pi}{2p}$ là $1$, $2.4142$, $5.0273$ và $10.1532$. Bước đi từ $1$ tới $2.4142$ là $1 + \sqrt2$. Các cận tăng như $\frac2\pi p$. Vậy chúng không bị chặn khi $p \to \infty$, phù hợp với khối. Hàm $f = \frac{1}{1 + x^2}$ còn xa cận này: $\int f^4 = \frac{5\pi}{16}$ và $\int (Hf)^4 = \frac{\pi}{16}$, nên $\lVert Hf \rVert_4 = 5^{-1/4} \lVert f \rVert_4 = 0.6687 \, \lVert f \rVert_4$.
:::

::: remark rem:hht-best-constant (Các hằng số tốt nhất)
Pichorides đã chứng minh rằng $N_p = \cot \frac{\pi}{2p}$ với mọi $p \ge 2$ và $N_p = \tan \frac{\pi}{2p}$ với $1 < p \le 2$ [@pichorides1972]. Ta phát biểu điều này mà không chứng minh đầy đủ. @exr:hht-best-constants cho thấy rằng không thể có hằng số nào nhỏ hơn. Vậy các cận của phần 1 với $p = 2, 4, 8, \dots$ là các chuẩn chính xác. @fig:hht-constants cho thấy $N_p$ theo $\frac1p$.
:::

::: figure fig:hht-constants {fig=n13-hht-constants width=0.75}
Chuẩn của $H$ trên $L^p$ theo $\frac1p$. Các điểm với $p = 2, 4, 8$ đến từ đẳng thức cho bình phương, và các điểm với $p = \frac43, \frac87$ đến từ tính đối ngẫu. Đường cong là hằng số tốt nhất của Pichorides. Nó đối xứng qua $\frac1p = \frac12$ và tiến tới $\infty$ ở cả hai đầu.
:::

Độ lớn $\frac{4}{\pi} p$ của cận khi $p$ lớn cho một mệnh đề tại $p = \infty$.

::: corollary cor:hht-exponential (Tính khả tích mũ) {lean="none: Mathlib has no Hilbert transform"}
Cho $f$ bị chặn, và bằng $0$ ở ngoài một tập $E$ có độ đo hữu hạn. Nếu $0 \le c \lVert f \rVert_\infty < \frac{\pi}{4e}$, thì $e^{c |Hf|}$ khả tích trên mỗi tập bị chặn.
:::

::: proof
Đặt $a = \lVert f \rVert_\infty$ và cho $B$ là một tập bị chặn. Với $k \ge 2$ ta có $\int |Hf|^k \, dx \le \big( \frac{4k}{\pi} \big)^k a^k |E|$. Ta khai triển hàm mũ và dùng $k^k \le e^k k!$:
$$ \int_B e^{c|Hf|} \, dx \le |B| + c \int_B |Hf| \, dx + |E| \sum_{k \ge 2} \Big( \frac{4e \, c a}{\pi} \Big)^k . $$
Số hạng thứ hai hữu hạn vì $Hf \in L^2$, và chuỗi hội tụ.
:::

Với khối ta có $e^{\pi |H1_{[0,1]}|} = \frac{|x|}{|x - 1|}$ gần $1$, và hàm này không khả tích. Vậy không có mệnh đề như thế cho mọi $c$. @sec:hht-stein-weiss cho thấy rằng với các hàm chỉ thị, mỗi $c < \pi$ đều được phép.

::: check chk:hht-riesz
1. Cận tại $p = 4$ là $1 + \sqrt 2$. Ta được cận nào tại $p = \frac43$ và tại $p = 8$?
2. Vì sao @eq:hht-doubling cần biết trước rằng $\lVert Hf \rVert_{2p}$ hữu hạn?
3. Cho $f \in L^p(\mathbb{R})$ với $1 < p < \infty$. Chứng minh rằng $\lVert f \rVert_p \le N_p \lVert Hf \rVert_p$.
:::
