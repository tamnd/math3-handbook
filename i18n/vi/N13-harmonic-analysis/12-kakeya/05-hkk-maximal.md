---
title: "Hàm cực đại Kakeya"
source: content/N13-harmonic-analysis/12-kakeya/05-hkk-maximal.md
source_hash: "92581e92"
translator: agent
reviewed_by: ""
---

## Các ống có cùng hình dạng

Khi ta cố định một số $\delta > 0$, câu hỏi trở thành định lượng. Với $e \in S^{n-1}$, $a \in \mathbb{R}^n$ và $0 < \delta < 1$ cho
$$ T_\delta^e(a) = \big\{ a + te + v : |t| \le \tfrac12 , \ v \perp e , \ |v| \le \tfrac\delta2 \big\} . $$ {#eq:hkk-tube}
Đây là ống có tâm $a$, hướng $e$, độ dài $1$ và bề rộng $\delta$. Trong mặt phẳng nó là một hình chữ nhật có diện tích $\delta$. Trong $\mathbb{R}^n$ độ đo của nó là $c_n \delta^{n-1}$. Các ống ứng với $e$ và $-e$ là như nhau.

::: definition def:hkk-maximal (Hàm cực đại Kakeya) {lean="none: Mathlib has no maximal function over tubes"}
Với $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, **hàm cực đại Kakeya** là hàm trên mặt cầu
$$ K_\delta f(e) = \sup_{a \in \mathbb{R}^n} \frac{1}{|T_\delta^e(a)|} \int_{T_\delta^e(a)} |f(x)| \, dx \qquad (e \in S^{n-1}) . $$ {#eq:hkk-maximal}
:::

Với $a$ cố định, trung bình là một hàm liên tục của $e$. Vậy $\{K_\delta f > \beta\}$ mở với mỗi $\beta$, và $K_\delta f$ là một hàm Borel. Nếu $E$ chứa một đoạn thẳng đơn vị theo mọi phương và $E_\delta$ là $\frac\delta2$-lân cận đóng của nó, thì $K_\delta 1_{E_\delta} = 1$ ở mọi nơi. Vậy từ một cận cho $K_\delta$ ta có một cận dưới của $|E_\delta|$.

Trong @exr:hkk-kakeya-l1 có hai cận dễ: $K_\delta$ bị chặn trên $L^\infty$ với chuẩn $1$, và trên $L^1$ chỉ bị chặn với một hằng số $C\delta^{-(n-1)}$.

::: example ex:hkk-disc (Một hình tròn nhỏ)
Cho $n = 2$ và cho $f$ là hàm chỉ thị của hình tròn bán kính $\frac\delta2$ quanh $0$. Với mỗi $e$ ống $T_\delta^e(0)$ chứa hình tròn này, nên $K_\delta f(e) = \frac\pi4 \delta$. Vì $\lVert f \rVert_p = (\frac\pi4 \delta^2)^{1/p}$, tỉ số $\lVert K_\delta f \rVert_{L^p(S^1)} / \lVert f \rVert_p$ có cấp $\delta^{1 - 2/p}$. Với $p < 2$ đây là một lũy thừa của $\frac1\delta$. Với $p = 2$ nó là một hằng số.
:::

Vậy $p = 2$ là số mũ đầu tiên trong mặt phẳng mà ta có thể hy vọng vào một cận tốt hơn một lũy thừa. Ở đó cận là một lũy thừa của một lôgarit.

::: theorem thm:hkk-cordoba (Córdoba) {lean="none: new; Mathlib has no maximal function over tubes"}
Có một hằng số $C$ với
$$ \lVert K_\delta f \rVert_{L^2(S^1)} \le C \Big( \log \frac1\delta \Big)^{1/2} \lVert f \rVert_{L^2(\mathbb{R}^2)} \qquad \big( f \in L^2(\mathbb{R}^2) , \ 0 < \delta \le \tfrac12 \big) . $$ {#eq:hkk-cordoba}
:::

Chứng minh xoay ngược cận này lại. Một tổng các trung bình của $f$ trên các ống là tích phân của $f$ nhân với một tổng các hàm chỉ thị của các ống. Chuẩn $L^2$ của tổng này chỉ phụ thuộc vào các diện tích $|T_j \cap T_k|$, và hai ống cắt nhau theo một góc lớn có ít phần chung (@fig:hkk-tubes).

::: figure fig:hkk-tubes {fig=n13-hkk-tubes width=0.85}
Hai ống có bề rộng $\delta = \frac16$ cắt nhau theo góc $\theta = 40^\circ$. Phần chung là một hình bình hành có diện tích $\delta^2 / \sin\theta = 0.0432$. Bên phải là nhiều ống qua cùng một điểm: ở đó phần chồng nhau lớn, nhưng chỉ ở gần điểm này.
:::

::: proof
*Hữu hạn phương.* Cho $e_1, \dots, e_N$ là một tập tối đại các hướng trong $S^1$ với $|e_j - e_k| \ge \delta$ khi $j \ne k$. Khi đó $N \le \frac C\delta$, và mỗi $e \in S^1$ có khoảng cách nhỏ hơn $\delta$ đến một $e_k$ nào đó. Với một $e$ như vậy và mỗi $a$, các điểm $a + te + v$ của $T_\delta^e(a)$ thỏa mãn $|(te + v) \cdot e_k| \le \frac12 + \frac\delta2 \le 1$. Khoảng cách của chúng đến đường thẳng $a + \mathbb{R} e_k$ không quá $\frac12 \delta + \frac\delta2 = \delta$. Vậy bốn ống theo hướng $e_k$ phủ được $T_\delta^e(a)$, và $K_\delta f(e) \le 4 K_\delta f(e_k)$. Ta lấy tích phân theo $e$:
$$ \int_{S^1} (K_\delta f)^2 \, d\sigma \le C \delta \sum_{k=1}^N K_\delta f(e_k)^2 . $$ {#eq:hkk-discrete}

*Đối ngẫu.* Theo bất đẳng thức Cauchy-Schwarz $K_\delta f(e_k) \le \delta^{-1/2} \lVert f \rVert_2 < \infty$. Với mỗi $k$ chọn một ống $T_k$ theo hướng $e_k$ sao cho trung bình $m_k$ của $|f|$ trên $T_k$ ít nhất là $\frac12 K_\delta f(e_k)$. Khi đó
$$ \sum_k m_k^2 = \sum_k \frac{m_k}{\delta} \int_{T_k} |f| \, dx \le \frac1\delta \, \lVert f \rVert_2 \, \Big\lVert \sum_k m_k 1_{T_k} \Big\rVert_2 . $$ {#eq:hkk-duality}

*Các phần chồng nhau.* Cho $\theta_{jk} \in [0, \frac\pi2]$ là góc giữa các đường thẳng có hướng $e_j$ và $e_k$. Tập $T_j \cap T_k$ nằm trong phần chung của hai dải có bề rộng $\delta$. Vậy $|T_j \cap T_k| \le \min(\delta, \delta^2 / \sin\theta_{jk})$, và $\sin\theta \ge \frac{2\theta}{\pi}$. Với $j$ cố định và mỗi số nguyên $m \ge 0$, nhiều nhất $C$ góc $\theta_{jk}$ thuộc $[m\delta, (m+1)\delta)$. Do đó
$$ \sum_k |T_j \cap T_k| \le C\delta + C \sum_{1 \le m \le \pi/(2\delta)} \frac{\delta^2}{m\delta} \le C \delta \log \frac1\delta . $$ {#eq:hkk-overlap}
Cùng với $2 m_j m_k \le m_j^2 + m_k^2$ điều này cho
$$ \Big\lVert \sum_k m_k 1_{T_k} \Big\rVert_2^2 = \sum_{j,k} m_j m_k |T_j \cap T_k| \le \sum_j m_j^2 \sum_k |T_j \cap T_k| \le C \delta \log \frac1\delta \sum_j m_j^2 . $$
Thay điều này vào @eq:hkk-duality và chia cho $(\sum m_k^2)^{1/2}$. Kết quả là $\sum_k m_k^2 \le \frac C\delta \log \frac1\delta \, \lVert f \rVert_2^2$. Cùng với @eq:hkk-discrete ta được định lý.
:::

Cấp $(\log \frac1\delta)^{1/2}$ là cấp đúng. Hình tròn không cho thấy điều này, nhưng một hàm lớn ở mọi thang đo nhỏ thì cho thấy (@exr:hkk-lower). Hằng số phải tăng, vì có các tập Besicovitch: nếu có một cận hằng số thì các diện tích $|E_\delta|$ không thể dần tới $0$.

Đối với các ống, định lý nói rằng không thể xếp chúng quá chặt. Nếu $N \ge \frac{c}{\delta}$ ống có các hướng cách nhau ít nhất $\delta$, thì hợp của chúng có diện tích ít nhất là $c / \log \frac1\delta$ (@exr:hkk-tubes). Các tam giác mỏng của một cây chứa các ống như vậy với $\delta$ cỡ $2^{-k}$. Vậy diện tích của một cây ít nhất là $\frac ck |T|$, dù ta trượt các tam giác thế nào đi nữa, và cận $\frac{2}{k+2}$ của @exr:hkk-best-ratio có cấp tốt nhất.

::: check chk:hkk-maximal
1. Vì sao $K_\delta f(e) \le \lVert f \rVert_\infty$?
2. Diện tích chung của hai ống có bề rộng $\delta$ cắt nhau theo góc vuông là bao nhiêu?
3. Cho $E \subset \mathbb{R}^2$ chứa một đoạn thẳng đơn vị theo mọi phương. Hãy suy ra $|E_\delta| \ge c / \log \frac1\delta$ từ @thm:hkk-cordoba.
4. Chứng minh dùng $n = 2$ ở đâu?
:::
