---
title: "Công thức diện tích"
source: content/N20-geometric-measure-theory/03-area-coarea/03-arco-area.md
source_hash: "8ef92d13"
translator: agent
reviewed_by: ""
---

Ta chứng minh rằng $\int_A Jf$ là diện tích của ảnh, tính cả số bội. Kế hoạch là cắt $A$ thành các mảnh mà trên đó $f$ gần như tuyến tính, và dùng @prop:arco-linear trên mỗi mảnh. Trước hết ta phải thấy rằng vế phải của công thức có nghĩa.

## Ảnh và số bội

Với $A \subset \mathbb{R}^m$ và $y \in \mathbb{R}^N$, số các điểm $x \in A$ có $f(x) = y$ là $\mathcal{H}^0(A \cap f^{-1}(y)) \in \{0, 1, \dots, \infty\}$.

::: lemma lem:arco-images (Ảnh là đo được)
Cho $1 \le m \le N$, và cho $f \colon \mathbb{R}^m \to \mathbb{R}^N$ có hằng số $L$.

1. Với mọi tập $A \subset \mathbb{R}^m$, ta có $\mathcal{H}^m(f(A)) \le L^m |A|$. Nói riêng, $f$ đưa các tập có độ đo $0$ vào các tập có độ đo $\mathcal{H}^m$ bằng $0$.
2. Nếu $A$ đo được Lebesgue thì $f(A)$ là $\mathcal{H}^m$-đo được, và hàm $y \mapsto \mathcal{H}^0(A \cap f^{-1}(y))$ cũng vậy.
:::

::: proof
Phần 1 là @prop:haus-lipschitz cùng với $\mathcal{H}^m(A) = |A|$ (@thm:hcov-lebesgue).

Với phần 2, viết $A = K_1 \cup K_2 \cup \dots \cup Z$ với các tập compact $K_j$ và $|Z| = 0$. Các tập $f(K_j)$ là compact, và $\mathcal{H}^m(f(Z)) = 0$. Vậy $f(A)$ đo được.

Với $i \in \mathbb{N}$, gọi $\mathcal{Q}_i$ là họ các hình lập phương nhị phân nửa mở của $\mathbb{R}^m$ có cạnh $2^{-i}$. Hàm
$$ N_i(y) = \sum_{Q \in \mathcal{Q}_i} 1_{f(A \cap Q)}(y) $$ {#eq:arco-counting}
đo được theo điều ta vừa chứng minh. Nó là số các hình lập phương của $\mathcal{Q}_i$ chứa một điểm của $A$ nằm trên $y$. Nếu ta chia một hình lập phương, số này không nhỏ đi. Nếu có $q$ điểm khác nhau của $A$ nằm trên $y$, thì với $i$ lớn chúng nằm trong các hình lập phương khác nhau, nên $N_i(y) \ge q$. Do đó $N_i(y)$ tăng tới $\mathcal{H}^0(A \cap f^{-1}(y))$, và vì vậy hàm này đo được.
:::

## Định lý

::: theorem thm:arco-area (Công thức diện tích)
Cho $1 \le m \le N$, cho $f \colon \mathbb{R}^m \to \mathbb{R}^N$ Lipschitz, và cho $A \subset \mathbb{R}^m$ đo được Lebesgue. Khi đó
$$ \int_A Jf(x) \, dx = \int_{\mathbb{R}^N} \mathcal{H}^0 \big( A \cap f^{-1}(y) \big) \, d\mathcal{H}^m(y) . $$ {#eq:arco-area}
Cả hai vế có thể vô hạn, và khi đó chúng cùng vô hạn.
:::

Đây là **công thức diện tích**. Nếu $f$ là đơn ánh trên $A$ thì vế phải là $\mathcal{H}^m(f(A))$.

::: proof
Gọi vế phải là $\mu(A)$. Nếu $A$ là hợp rời của các tập đo được $A_1, A_2, \dots$ thì các số điểm cộng lại với nhau, và $\mu(A) = \sum_j \mu(A_j)$ theo định lý hội tụ đơn điệu. Vế trái có cùng tính chất. Nếu $|A| = 0$ thì cả hai vế bằng $0$: hàm dưới dấu tích phân ở bên phải triệt tiêu ở ngoài $f(A)$, một tập có độ đo $0$ theo @lem:arco-images. Vậy ta có thể bỏ đi tập có độ đo không mà ở đó $f$ không khả vi. Phần còn lại của $A$ là hợp của một tập mà trên đó $Df$ là đơn ánh và một tập mà trên đó nó không là đơn ánh. Ta xét lần lượt hai tập này.

*Bước 1: $Df(x)$ là đơn ánh với mọi $x \in A$.* Cho $t > 1$. Ta lấy các tập Borel $E_i$ và các ma trận $T_i$ của @lem:lipf-linearization và đặt $A_i = A \cap E_i$ (@fig:arco-pieces). Ánh xạ $f$ là đơn ánh trên $E_i$, nên $\mu(A_i) = \mathcal{H}^m(f(A_i))$. Theo @eq:lipf-linearization, ánh xạ $f \circ T_i^{-1}$ trên tập $T_i(A_i)$ có hằng số $t$, và ánh xạ ngược của nó cũng vậy. Với @prop:haus-lipschitz và $\mathcal{H}^m(T_i(A_i)) = \det T_i \, |A_i|$, ta được
$$ t^{-m} \det T_i \, |A_i| \le \mu(A_i) \le t^m \det T_i \, |A_i| . $$ {#eq:arco-piece-image}
Bây giờ cho $x \in A_i$ và $M = Df(x) \, T_i^{-1}$. Theo @eq:lipf-linearization-derivative, $\frac1t |w| \le |Mw| \le t|w|$ với mọi $w$. Vậy các trị riêng của $M^{\mathsf T} M$ nằm giữa $t^{-2}$ và $t^2$, và $t^{-m} \le J_M \le t^m$. Vì $J_M = Jf(x) / \det T_i$, lấy tích phân trên $A_i$ ta được
$$ t^{-m} \det T_i \, |A_i| \le \int_{A_i} Jf \, dx \le t^m \det T_i \, |A_i| . $$ {#eq:arco-piece-integral}
Do đó $t^{-2m} \int_{A_i} Jf \le \mu(A_i) \le t^{2m} \int_{A_i} Jf$. Lấy tổng theo $i$, ta được cùng bất đẳng thức cho $A$. Các số $\int_A Jf$ và $\mu(A)$ không phụ thuộc vào $t$. Cho $t \to 1$, ta thấy chúng bằng nhau.

*Bước 2: $Df(x)$ không là đơn ánh với bất kỳ $x \in A$ nào.* Khi đó $Jf = 0$ trên $A$, và ta phải chứng minh $\mu(A) = 0$. Chỉ cần chứng minh $\mathcal{H}^m(f(A)) = 0$, và ta có thể giả sử $|A| < \infty$. Với $0 < \varepsilon \le 1$, đặt
$$ F(x) = (f(x), \varepsilon x) \in \mathbb{R}^N \times \mathbb{R}^m . $$ {#eq:arco-epsilon-map}
Ánh xạ này Lipschitz và là đơn ánh, và $DF(x)$ là đơn ánh với $x \in A$. Ta có $DF^{\mathsf T} DF = Df^{\mathsf T} Df + \varepsilon^2 I$. Trị riêng nhỏ nhất của ma trận này là $\varepsilon^2$, vì $Df(x)$ có hạt nhân không tầm thường. Các trị riêng khác không quá $L^2 + \varepsilon^2$, trong đó $L$ là một hằng số của $f$. Vậy $JF \le \varepsilon \, (L^2 + 1)^{(m-1)/2}$ trên $A$, và Bước 1 cho $F$ cho ta
$$ \mathcal{H}^m(F(A)) = \int_A JF \, dx \le \varepsilon \, (L^2 + 1)^{(m-1)/2} |A| . $$
Phép chiếu $(y, z) \mapsto y$ có hằng số $1$ và đưa $F(A)$ lên $f(A)$. Vậy $\mathcal{H}^m(f(A))$ có cùng cận trên đó. Cho $\varepsilon \to 0$, ta được độ đo này bằng $0$.
:::

::: figure fig:arco-pieces {fig=n20-arco-pieces width=0.95}
(a) Hình chữ nhật $1 \le r \le 2$, $0 \le \theta \le \frac\pi2$ chia thành $24$ mảnh. (b) Ảnh của chúng qua $f(r, \theta) = (r \cos \theta, r \sin \theta)$. Ảnh của mỗi mảnh ở gần ảnh của mảnh đó qua một ánh xạ tuyến tính (nét đứt). Trong ví dụ này, diện tích của mỗi hình chữ nhật nét đứt bằng đúng diện tích của mảnh tương ứng của hình vành khăn.
:::

Bước 2 nói rằng tập các điểm tới hạn có ảnh nhỏ: *nếu $f \colon \mathbb{R}^m \to \mathbb{R}^N$ Lipschitz và $m \le N$, thì ảnh của $\{Jf = 0\}$ có độ đo $\mathcal{H}^m$ bằng $0$*. Với $m = N$, đây là định lý Sard cho các ánh xạ chỉ Lipschitz.

## Ánh xạ trên các tập mở

Cho $U \subset \mathbb{R}^m$ mở, và cho $f \colon U \to \mathbb{R}^N$ Lipschitz trên mỗi tập con compact của $U$. Khi đó @eq:arco-area đúng với mọi tập đo được $A \subset U$. Thật vậy, $U$ là hợp của một số đếm được các hình cầu mở $B_j$ có bao đóng nằm trong $U$. Theo @thm:lipf-kirszbraun, có các ánh xạ Lipschitz $f_j$ trên $\mathbb{R}^m$ với $f_j = f$ trên $B_j$, và do đó $Jf_j = Jf$ trên $B_j$. Hãy cắt $A$ thành các tập đo được rời nhau $A_j \subset B_j$, dùng định lý cho $f_j$ và $A_j$, rồi cộng lại. Các kết quả khác của mục này và của @sec:arco-coarea đúng cho các ánh xạ như vậy theo cùng cách đó, với một điều cần chú ý. Jacobi của $f$ trên $U$ có thể không bị chặn. Vì vậy, với một hàm $g$ nhận cả hai dấu, ta phải biết rằng $g \, Jf$ khả tích. Chỉ riêng việc $g$ khả tích thì chưa đủ. Ước lượng trong phần 1 của @lem:arco-images cần một hằng số $L$ chung trên toàn bộ $A$. Từ đây ta dùng các điều này mà không nhắc lại. Mọi ánh xạ lớp $C^1$ trên một tập mở đều thuộc loại này.

## Đổi biến

::: corollary cor:arco-change (Đổi biến)
Cho $1 \le m \le N$, và cho $f \colon \mathbb{R}^m \to \mathbb{R}^N$ Lipschitz. Với mọi hàm đo được Lebesgue $g \colon \mathbb{R}^m \to [0, \infty]$, ta có
$$ \int_{\mathbb{R}^m} g(x) \, Jf(x) \, dx = \int_{\mathbb{R}^N} \Big( \sum_{x \in f^{-1}(y)} g(x) \Big) d\mathcal{H}^m(y) . $$ {#eq:arco-change}
Nếu $g$ nhận giá trị thực, đo được và $g \, Jf$ khả tích, thì tổng hội tụ tuyệt đối với $\mathcal{H}^m$-hầu hết mọi $y$, và công thức đúng. Giả sử $f$ là đơn ánh trên tập đo được $A$. Khi đó, với mọi hàm $h \colon \mathbb{R}^N \to [0, \infty]$ sao cho $h \circ f$ đo được trên $A$, chẳng hạn với mọi hàm Borel, ta có
$$ \int_A h(f(x)) \, Jf(x) \, dx = \int_{f(A)} h \, d\mathcal{H}^m . $$ {#eq:arco-change-injective}
:::

::: proof
Viết $g = \sum_j c_j 1_{A_j}$ với $c_j > 0$ và các tập đo được $A_j$. Điều này làm được với mọi hàm đo được $g \ge 0$, vì $g$ là giới hạn của một dãy tăng các hàm đơn giản. Nhân @eq:arco-area cho $A_j$ với $c_j$ rồi cộng lại. Ở bên phải, tổng theo $j$ của $c_j \, \mathcal{H}^0(A_j \cap f^{-1}(y))$ là tổng của $g(x)$ trên các điểm $x \in f^{-1}(y)$. Đây là @eq:arco-change.

Với một hàm thực $g$, dùng kết quả này cho phần dương $g^+$ và phần âm $g^-$. Cả hai tích phân đều hữu hạn. Vậy cả hai tổng đều hữu hạn với hầu hết mọi $y$, và ta có thể lấy hiệu. Với công thức cuối, lấy $g = 1_A \cdot (h \circ f)$. Trên $y \in f(A)$, tổng chỉ có một số hạng $h(y)$, và trên các điểm khác tổng bằng $0$.
:::

Với $m = N$ và một vi phôi $f$, đây là @thm:cvar-change-of-variables. Bây giờ $f$ không cần trơn hay là đơn ánh, và các điểm mà tại đó $\det Df = 0$ không gây trở ngại gì.

::: example ex:arco-square-map (Một ánh xạ đếm hai lần)
Cho $f(z) = z^2$ trên hình tròn đơn vị $D$ và cho $h \ge 0$ là một hàm Borel trên $D$. Mỗi $y \in D$, $y \ne 0$, có hai điểm $\pm z$ nằm trên nó (@fig:arco-multiplicity). Vậy @eq:arco-change với $g = h \circ f$ cho
$$ \int_D h(z^2) \, 4 |z|^2 \, dz = 2 \int_D h(y) \, dy . $$
Với $h(y) = |y|^{-1}$, vế trái là $4 \, |D| = 4\pi$. Vậy $\int_D |y|^{-1} dy = 2\pi$, như tọa độ cực xác nhận.
:::

::: figure fig:arco-multiplicity {fig=n20-arco-multiplicity width=0.95}
Ánh xạ $z \mapsto z^2$ trên hình tròn đơn vị. (a) Hai hình quạt đối nhau và các điểm $z$ và $-z$. (b) Cả hai hình quạt có cùng ảnh, một hình quạt có góc gấp đôi, và cả hai điểm nằm trên điểm $z^2$. Số điểm nằm trên $y$ là $2$ với mọi $y \ne 0$ trong hình tròn.
:::

::: check chk:arco-area
1. Vì sao nói chung $N_i$ trong @eq:arco-counting nhỏ hơn số điểm nằm trên $y$?
2. Cho $f \colon \mathbb{R} \to \mathbb{R}$ Lipschitz và là hằng trên $[0, 1]$. Công thức diện tích nói gì với $A = [0, 1]$? Số $\mathcal{H}^0(A \cap f^{-1}(y))$ lớn đến đâu?
3. Ở chỗ nào chứng minh dùng việc $f$ khả vi hầu khắp nơi?
:::
