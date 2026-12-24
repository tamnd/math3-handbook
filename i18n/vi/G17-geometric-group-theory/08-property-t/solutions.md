---
title: "Lời giải"
source: content/G17-geometric-group-theory/08-property-t/solutions.md
source_hash: "cfeaaad7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kazh-opening
1. Số lớn nhất là $\|\pi(3)f_n - f_n\|^2 = \frac6n$. Nó nhỏ hơn $\frac{1}{100}$ khi và chỉ khi $n > 600$.
2. Nó dịch chuyển $v$ một khoảng $|i - 1||v| = \sqrt2\,|v|$. Các bội của $4$ giữ cố định $v$.
3. Trung bình cộng $\bar v$ là một tổng hữu hạn. Với một nhóm vô hạn, nói chung không có trung bình cộng trên mọi phần tử.
:::

::: answer chk:kazh-pairs
1. Trong một biểu diễn không có vectơ bất động $\neq 0$, phần tử $1$ tác động như $-1$. Vậy nó dịch chuyển $v$ một khoảng $2\|v\|$, và các cặp là những cặp có $\varepsilon \leq 2$. Đây là số $\sqrt{2m/(m - 1)}$ với $m = 2$.
2. Không vectơ $v$ nào bị dịch chuyển một khoảng lớn hơn $2\|v\|$. Vậy với $\varepsilon > 2$, mỗi vectơ $\neq 0$ là $(S, \varepsilon)$-bất biến, và mỗi biểu diễn trên một không gian $\neq 0$ sẽ có một vectơ bất động $\neq 0$. Nhưng trong $\ell^2(G)$ với tác động bằng các phép tịnh tiến, phần bù trực giao của không gian các vectơ bất động là một biểu diễn không có vectơ như vậy. Phần bù này khác $0$, vì $\delta_1$ không bất động khi $G \neq 1$.
3. Theo @lem:kazh-near với $\varepsilon = 1$ và $\delta = \frac{1}{10}$, ta có $\|v - Pv\| \leq \frac{1}{10}$. Vậy $\|Pv\|^2 = 1 - \|v - Pv\|^2 \geq \frac{99}{100}$, và $\|Pv\| \geq 0.994$.
:::

::: answer chk:kazh-first
1. Chỉ có hữu hạn số nguyên tố chia hết các mẫu số của các phần tử của hữu hạn ma trận và các nghịch đảo của chúng. Cũng các số nguyên tố đó là đủ cho mọi tích, nên ma trận $e_{12}(\frac1p)$ với một số nguyên tố $p$ khác không phải là một tích của chúng. Theo @thm:kazh-generated, nhóm này không có tính chất (T).
2. Đó là $\mathbb{Z}/2 \times \mathbb{Z}/3$, có $6$ phần tử.
3. Nó hữu hạn. Là một nhóm con hữu hạn sinh của một nhóm có tăng trưởng đa thức, nó có tăng trưởng đa thức, nên nó là amenable. Nó cũng có tính chất (T), vì nó là một thương của $G$.
:::

::: answer chk:kazh-affine
1. Ta có $b(k) = kw$. Điểm $x$ là bất động nếu $x + kw = x$ với mọi $k$, nên có một điểm bất động khi và chỉ khi $w = 0$. Khi đó mọi điểm đều bất động.
2. Tâm là trung điểm, và tại đó $r = 1 = \varrho$. Tại $a$, ta có $r(a) = 2$, và $r(b) = 2$. Bất đẳng thức nói rằng $4 \leq 8 + 8 - 4 = 12$.
3. Ta có $\|u(x) - u(y)\|^2 = 2 - 2e^{-\ln 2} = 1$, nên khoảng cách là $1$. Khi $\|x - y\| \to \infty$, tích trong $e^{-\|x - y\|^2/2}$ là số dương và tiến đến $0$.
:::

::: answer chk:kazh-zuk
1. Số $1 - (-1) = 2$ không thuộc $S$, nên đồ thị có hai đỉnh và không có cạnh nào. Nó không liên thông.
2. Từ $2(2 - \frac{1}{\lambda_1}) = 1$, ta được $\lambda_1 = \frac23$.
3. Các cạnh là $\{ a^{-1}, a \}$, $\{ a^{-1}, b \}$ và $\{ b^{-1}, a \}$. Vậy đồ thị là đường đi $b, a^{-1}, a, b^{-1}$ với $\lambda_1 = \frac12$. Quan hệ này nói rằng $b = a^{-2}$, nên nhóm là $\mathbb{Z}$. Đây là trường hợp thứ hai của @ex:kazh-zuk-first.
:::

::: answer chk:kazh-sl3
1. Nếu $\mathbb{Z}^2$ giữ cố định $v$, thì $\mu_v$ có khối lượng $\|v\|^2$ tại điểm $0$ và không có gì ở nơi khác. Với vectơ riêng, khối lượng nằm tại $\theta_0$.
2. Khi đó chỉ có $\mu(lE_+) = \mu_{\pi(u)v}(E_+)$ được so sánh với $\mu(E_+)$, và không có ảnh thứ hai nào rời với nó. Không thể có chứng minh nào: các ma trận $u^k$ và $\mathbb{Z}^2$ tạo thành một nhóm giải được vô hạn $G$. Theo chứng minh của @thm:kazh-amenable, $\ell^2(G)$ có các vectơ hầu bất biến. Được mở rộng bằng $0$, chúng cũng hầu bất biến đối với cùng các phần tử ấy trong $\ell^2(\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z}))$. Nhưng $\mathbb{Z}^2$ vô hạn và không giữ cố định hàm $\neq 0$ nào ở đó.
3. Ma trận này là $ul$. Nó đưa $E_+$ vào $W_+$, vì $l$ và $u$ biến $W_+$ vào chính nó.
:::

::: answer chk:kazh-expanders
1. Bất đẳng thức $\cos\frac{2\pi}{n} > 0.99$ có nghĩa là $\frac{2\pi}{n} < 0.14154$, nên $n \geq 45$.
2. Có ít nhất $\frac42 \cdot 0.1 \cdot 500 = 100$ cạnh.
3. Nhóm $\mathbb{Z}$ không có cặp Kazhdan nào. Trong các hàm trên $\mathbb{Z}/n$ có tổng $0$, không có vectơ bất động $\neq 0$ nào, nhưng không có $\varepsilon > 0$ nào dùng được cho mọi $n$.
:::

::: answer chk:kazh-computer
1. Ta có $\Delta = 1 - s$ và $\Delta^2 = 1 - 2s + s^2 = 2\Delta$. Vậy $\Delta^2 - \varepsilon\Delta = (2 - \varepsilon)\Delta = \frac{2 - \varepsilon}{2}\Delta^*\Delta$. Đây là một tổng các bình phương với $\varepsilon \leq 2$. Với $\varepsilon > 2$, nó âm trong biểu diễn với $s \mapsto -1$.
2. Trong biểu diễn mà mỗi $g$ tác động như $1$, phần tử $b + R\Delta$ là tổng của các $b_g$. Nếu tổng này âm, $b + R\Delta$ không phải là một tổng các bình phương. Nó không bao giờ dương, vì nó bằng trừ tổng các bình phương của các tổng hệ số của các $\xi_i$. Vậy nó chỉ bằng $0$ nếu mỗi $\xi_i$ có tổng các hệ số bằng $0$.
3. Ta có $R \leq 10^{-6} \cdot 4^2 \cdot 10^4 = 0.16$.
:::

## Bài tập

::: solution exr:kazh-integers
Cho $M \geq 1$ lớn hơn mọi $|k|$ với $k \in S$. Vì $|e^{ix} - 1| \leq |x|$, mỗi $k \in S$ dịch chuyển $1$ một khoảng không quá $M|\theta|$. Lấy $\theta = \min(1, \frac{\varepsilon}{2M})$. Khi đó $M|\theta| < \varepsilon$, nên $v = 1$ là $(S, \varepsilon)$-bất biến. Vì $0 < \theta < 2\pi$, ta có $e^{i\theta} \neq 1$, và $1 \in \mathbb{Z}$ chỉ giữ cố định $0$. Vậy không cặp $(S, \varepsilon)$ nào là một cặp Kazhdan của $\mathbb{Z}$.
:::

::: solution exr:kazh-free
*Một thương.* Ánh xạ $F_2 \to \mathbb{Z}$ với $a \mapsto 1$ và $b \mapsto 0$ là toàn ánh. Theo @cor:kazh-abelian, $F_2$ không có tính chất (T).

*Một cây.* Nhóm $F_2$ tác động từ bên trái lên đồ thị Cayley của nó, và đồ thị này là một cây. Một cạnh từ $x$ đến $xs$ với $s \in \{ a, b \}$ được đưa đến cạnh từ $gx$ đến $gxs$, nên hướng được bảo toàn và không có phép đảo cạnh nào. Chỉ có $1$ giữ cố định một đỉnh. Vậy $F_2$ không có tính chất FA, và theo @cor:kazh-fa nó không có tính chất (T).
:::

::: solution exr:kazh-complete
Cho $f$ có tổng $0$. Khi đó $(Af)(x) = \frac{1}{n - 1}\sum_{y \neq x} f(y) = -\frac{f(x)}{n - 1}$. Vậy mọi trị riêng của $1 - A$, trừ trị riêng đơn $0$, đều là $1 + \frac{1}{n - 1} = \frac{n}{n - 1}$, và đây là khe phổ. Nó lớn hơn $1$ với mọi $n$. Nhưng số cạnh $n - 1$ tại một đỉnh không bị chặn, còn trong một họ đồ thị giãn nở thì nó là một số cố định $d$.
:::

::: solution exr:kazh-constant-one
Ta có $\varepsilon = \sqrt{2(2 - 1)} = \sqrt2$. Trong đồ thị hai phía đầy đủ, $(Af)(x)$ là trung bình cộng của $f$ trên phía bên kia. Vậy $A$ có hạng $2$, và nó bằng $0$ trên các hàm có trung bình cộng $0$ ở mỗi phía. Hàm hằng ứng với trị riêng $1$ của $A$. Hàm bằng $1$ ở một phía và $-1$ ở phía kia ứng với trị riêng $-1$. Vậy $1 - A$ có các trị riêng $0$, $1$ (với bội $2m - 2 \geq 2$) và $2$, và $\lambda_1 = 1$.
:::

::: solution exr:kazh-generators
Mỗi $s \in S$ là một tích của các phần tử của $S'$ và các nghịch đảo của chúng. Cho $m \geq 1$ là một số sao cho không quá $m$ nhân tử là đủ với mỗi $s \in S$. Lấy $\varepsilon' = \frac{\varepsilon}{m}$. Cho $v$ là một vectơ $(S', \varepsilon')$-bất biến của một biểu diễn $\pi$. Một nghịch đảo dịch chuyển $v$ cùng một khoảng: $\|\pi(t^{-1})v - v\| = \|v - \pi(t)v\|$. Với một tích, $\|\pi(gh)v - v\| \leq \|\pi(g)v - v\| + \|\pi(h)v - v\|$. Vậy mỗi $s \in S$ dịch chuyển $v$ một khoảng nhỏ hơn $m\varepsilon'\|v\| = \varepsilon\|v\|$. Do đó $\pi$ có một vectơ bất động $\neq 0$.
:::

::: solution exr:kazh-plane
Cho $B$ là ma trận có một hàng cho mỗi điểm và một cột cho mỗi đường thẳng, với phần tử $1$ nếu điểm nằm trên đường thẳng. Phần tử của $BB^{\mathsf T}$ ứng với hai điểm là số đường thẳng đi qua cả hai. Vậy $BB^{\mathsf T} = qI + J$, trong đó mọi phần tử của $J$ là $1$. Các trị riêng của nó là $q + (q^2 + q + 1) = (q + 1)^2$, một lần, với vectơ hằng, và $q$, với bội $q^2 + q$.

Mọi đỉnh có $q + 1$ đỉnh kề, nên $A = \frac{1}{q + 1}\begin{pmatrix} 0 & B \\ B^{\mathsf T} & 0 \end{pmatrix}$. Ma trận $B$ là vuông và khả nghịch. Nếu $BB^{\mathsf T}x = \sigma^2x$ với $\sigma > 0$ và $x \neq 0$, thì $\big( x, \pm\frac1\sigma B^{\mathsf T}x \big)$ là các vectơ riêng của ma trận khối ứng với $\pm\sigma$. Theo cách này, một cơ sở trực chuẩn gồm các vectơ riêng $x$ cho số vectơ độc lập bằng số đỉnh của đồ thị. Vậy các trị riêng của $A$ là $\pm1$, mỗi số một lần, và $\pm\frac{\sqrt q}{q + 1}$. Trị riêng $1$ là đơn, nên đồ thị liên thông, và
$$ \lambda_1 = 1 - \frac{\sqrt q}{q + 1} . $$
Bất đẳng thức $\frac{\sqrt q}{q + 1} < \frac12$ tương đương với $(\sqrt q - 1)^2 > 0$, và điều này đúng với mọi $q \geq 2$.
:::

::: solution exr:kazh-index
Theo @thm:kazh-generated, $G$ hữu hạn sinh, nên $H$ cũng vậy (@thm:wmet-finite-index). Theo @thm:kazh-delorme-guichardet, chỉ cần chứng tỏ rằng $H$ có tính chất (FH). Cho $\alpha$ là một tác động đẳng cự afin của $H$ lên một không gian Hilbert thực $\mathcal{H}$.

Cho $\mathcal{K}$ là tập các ánh xạ $f \colon G \to \mathcal{H}$ với $f(gh) = \alpha(h)^{-1}f(g)$ với mọi $g \in G$ và $h \in H$. Chọn $g_1, \dots, g_n$ với $G = g_1H \sqcup \dots \sqcup g_nH$. Một ánh xạ $f \in \mathcal{K}$ được xác định bởi các giá trị $f(g_1), \dots, f(g_n)$, và các giá trị này có thể tùy ý. Vậy $\mathcal{K}$ là một bản sao của không gian Hilbert $\mathcal{H}^n$.

Nhóm $G$ tác động lên $\mathcal{K}$ bởi $(\gamma f)(x) = f(\gamma^{-1}x)$. Trong các tọa độ của $\mathcal{H}^n$, viết $\gamma^{-1}g_i = g_jh$ với $h \in H$. Khi đó $(\gamma f)(g_i) = f(g_jh) = \alpha(h)^{-1}f(g_j)$. Ánh xạ $i \mapsto j$ là một hoán vị. Vậy $\gamma$ hoán vị $n$ tọa độ và áp dụng một phép đẳng cự afin cho mỗi tọa độ. Đây là một tác động đẳng cự afin của $G$ lên $\mathcal{H}^n$. Vì $G$ có tính chất (FH), có một $f \in \mathcal{K}$ được $G$ giữ cố định. Khi đó $f$ là một ánh xạ hằng với một giá trị $z$, và $z = f(h) = \alpha(h)^{-1}f(1) = \alpha(h)^{-1}z$ với mọi $h \in H$. Vậy $z$ là một điểm bất động của $\alpha$.
:::

::: solution exr:kazh-one-end
Cho $G$ là nhóm vô hạn có tính chất (T). Nó hữu hạn sinh, nên theo @thm:gend-number, nó có một, hai hoặc vô hạn đầu. Một nhóm vô hạn không thể có $0$ đầu.

Giả sử $G$ có hai đầu. Theo @thm:gend-two, nó có một nhóm con có chỉ số hữu hạn đẳng cấu với $\mathbb{Z}$. Theo @exr:kazh-index, $\mathbb{Z}$ sẽ có tính chất (T), và ta gặp mâu thuẫn.

Giả sử $G$ có vô hạn đầu. Theo @thm:bsth-stallings, $G$ là một tích hỗn hợp $A *_C B$ với $C \neq A$ và $C \neq B$, hoặc nó là một mở rộng HNN. Trong trường hợp thứ nhất, @thm:bsth-fa cho thấy rằng $G$ không có tính chất FA. Một mở rộng HNN có một toàn cấu lên $\mathbb{Z}$ đưa chữ cái ổn định đến $1$, nên ta áp dụng được cùng định lý đó. Cả hai trường hợp đều mâu thuẫn với @cor:kazh-fa.
:::

::: solution exr:kazh-extension
Cả hai nhóm đều hữu hạn sinh theo @thm:kazh-generated. Các phần tử sinh của $N$, cùng với một phần tử của $G$ cho mỗi phần tử sinh của $G/N$, sinh ra $G$. Theo @thm:kazh-delorme-guichardet, chỉ cần chứng tỏ rằng $G$ có tính chất (FH).

Cho $\alpha$ là một tác động đẳng cự afin của $G$ lên $\mathcal{H}$ với phần tuyến tính $\pi$. Nhóm $N$ có tính chất (FH), nên tập $\mathcal{F}$ gồm các điểm mà $N$ giữ cố định khác rỗng. Cho $z \in \mathcal{F}$. Với $y \in \mathcal{H}$ và $n \in N$, ta có $\alpha(n)y - \alpha(n)z = \pi(n)(y - z)$. Vậy $y \in \mathcal{F}$ khi và chỉ khi $y - z$ thuộc không gian con đóng $\mathcal{H}^N$ gồm các vectơ mà $\pi(N)$ giữ cố định, và $\mathcal{F} = z + \mathcal{H}^N$.

Vì $N$ là chuẩn tắc, $G$ biến $\mathcal{F}$ lên chính nó: với $y \in \mathcal{F}$, ta có $\alpha(n)\alpha(g)y = \alpha(g)\alpha(g^{-1}ng)y = \alpha(g)y$. Nhóm con $N$ tác động lên $\mathcal{F}$ như ánh xạ đồng nhất, nên $G/N$ tác động lên $\mathcal{F}$. Ta lấy $z$ làm gốc tọa độ của $\mathcal{F}$. Khi đó $\mathcal{F}$ là không gian Hilbert $\mathcal{H}^N$, và $G/N$ tác động lên nó bởi $x \mapsto \pi(g)x + (\alpha(g)z - z)$, một tác động đẳng cự afin. Nó có một điểm bất động theo tính chất (FH) của $G/N$, và đây là một điểm bất động của $G$.
:::

::: solution exr:kazh-embedding
Cho $V$ là tập đỉnh, $\varphi \colon V \to \mathcal{H}$, và $m = \frac1n\sum_x \varphi(x)$. Ta có thể lấy bao tuyến tính hữu hạn chiều của các giá trị thay cho $\mathcal{H}$, với các tọa độ trực chuẩn. Với mỗi tọa độ, và do đó với chính $\varphi$,
$$ \lambda_1 \sum_x \|\varphi(x) - m\|^2 \leq \frac1d \sum_{\{x,y\}} \|\varphi(x) - \varphi(y)\|^2 , $$
với tổng ở vế phải lấy trên các cạnh. Có $\frac{dn}{2}$ cạnh, và mỗi cạnh có độ dài không quá $b$ trong $\mathcal{H}$. Vậy vế phải không quá $\frac{nb^2}{2}$. Do đó trung bình cộng trên mọi cặp $(x, y) \in V \times V$ là
$$ \frac{1}{n^2} \sum_{x,y} \|\varphi(x) - \varphi(y)\|^2 = \frac2n \sum_x \|\varphi(x) - m\|^2 \leq \frac{b^2}{\lambda_1} . $$

Ở khoảng cách không quá $r$ từ một đỉnh, có không quá $1 + d + \dots + d^r < d^{r+1} \leq \frac n2$ đỉnh. Vậy với ít nhất một nửa số cặp, $d(x, y) > r$, và với các cặp này $\|\varphi(x) - \varphi(y)\| \geq ar$. Trung bình cộng ít nhất là $\frac12a^2r^2$. Do đó $\frac12a^2r^2 \leq b^2/\lambda_1$, và đây là bất đẳng thức $\frac ba \geq r\sqrt{\lambda_1/2}$.

Trong một họ đồ thị giãn nở, $\lambda_1 \geq c$ và $d$ cố định. Số $r$ lớn nhất vào khoảng $\log n/\log d$, nên tỉ số $\frac ba$ tăng ít nhất như một hằng số nhân với $\log n$. Không có số nào đủ lớn cho mọi đồ thị của họ này.
:::

::: solution exr:kazh-free-pair
Ta đi theo chứng minh của @thm:kazh-relative với hình vuông $Q$ gồm các điểm có $|x|, |y| < \frac16$. Với $|x| \geq \frac16$, ta có $|e(x) - 1|^2 = 4\sin^2\pi x \geq 1$. Vậy $\mu(|x| \geq \frac16) \leq \varepsilon^2$, và phần bù của $Q$ có độ đo không quá $2\varepsilon^2$.

Các tọa độ của $u^2(x, y) = (x + 2y, y)$ và $l^2(x, y) = (x, 2x + y)$ với $(x, y) \in Q$ có giá trị tuyệt đối nhỏ hơn $\frac36 = \frac12$, nên không có gì quấn vòng quanh xuyến. Với $x > 0$, $y \geq 0$, ảnh thứ nhất có tọa độ thứ nhất lớn hơn tọa độ thứ hai, và ở ảnh thứ hai thì ngược lại. Vậy $u^2E_+$ và $l^2E_+$ là các tập con rời nhau của $W_+$. Với $x \leq 0$, $y > 0$, các ảnh dưới các nghịch đảo là $(x - 2y, y)$ và $(x, y - 2x)$. Chúng nằm trong $W_-$, ảnh thứ nhất với $|x - 2y| > |y|$ và ảnh thứ hai với $|y - 2x| > |x|$. Vậy các ảnh này cũng rời nhau.

Ma trận chuyển vị của $u^2$ là $l^2$, nên cũng như trước, @eq:kazh-transpose và @lem:kazh-measure cho $\mu(E_\pm) \leq 2\varepsilon + r_\pm$, bây giờ với $r_+ + r_- \leq 2\varepsilon^2$. Kết hợp lại,
$$ 1 \leq 4\varepsilon + r_+ + r_- + 2\varepsilon^2 \leq 4\varepsilon + 4\varepsilon^2 . $$
Với $\varepsilon = \frac15$, vế phải là $0.96$, và ta gặp mâu thuẫn.
:::

::: solution exr:kazh-explicit
*Các phép chiếu cho các tập Borel.* Nhờ đẳng thức phân cực, @lem:kazh-measure cho các độ đo phức $\mu_{v,w}$ trên $\mathbb{T}^2$ với $\langle \pi(m)v, w \rangle = \int e(m \cdot \theta) \, d\mu_{v,w}(\theta)$. Chúng được xác định duy nhất, nên $\mu_{v,w}$ tuyến tính theo $v$ và tuyến tính liên hợp theo $w$, và $\mu_{v,v} = \mu_v$ có tổng khối lượng $\|v\|^2$. Do đó mỗi hàm Borel bị chặn $f$ trên $\mathbb{T}^2$ cho một toán tử bị chặn $E(f)$ với $\langle E(f)v, w \rangle = \int f \, d\mu_{v,w}$, và $E(\bar f) = E(f)^*$.

Ta có $E(fh) = E(f)E(h)$ nếu $f$ và $h$ là các tổ hợp tuyến tính của các hàm $e(m \cdot \theta)$. Với $h$ cố định, điều này nói rằng các độ đo $h\mu_{v,w}$ và $\mu_{E(h)v,w}$ cho cùng các tích phân của những hàm $f$ này. Vậy chúng bằng nhau, và công thức đúng với mọi hàm Borel bị chặn $f$. Bây giờ cố định một hàm $f$ như vậy. Công thức nói rằng $f\mu_{v,w}$ và $\mu_{v,E(f)^*w}$ trùng nhau trên các tổ hợp $h$. Vậy hai độ đo này cũng bằng nhau, và công thức đúng với mọi $f$ và $h$.

Với một tập Borel $B$, cho $E(B)$ là toán tử của hàm chỉ thị của nó. Khi đó $E(B)^2 = E(B) = E(B)^*$, nên $E(B)$ là một phép chiếu trực giao, và $\|E(B)v\|^2 = \mu_v(B)$. Với các tập rời nhau, tích của các phép chiếu là $0$, nên các phần của một vectơ trong chúng trực giao với nhau. Theo @eq:kazh-transpose,
$$ E(B)\pi(g) = \pi(g)E(g^{\mathsf T}B) , \qquad \text{nên} \qquad \|E(B)\pi(g)v\| = \|E(g^{\mathsf T}B)v\| . $$

*Bất đẳng thức.* Cho $v$ là một vectơ đơn vị mà $e_1, e_2, u, l$ dịch chuyển một khoảng không quá $\varepsilon < \frac12$, và giả sử $\mathbb{Z}^2$ không giữ cố định vectơ $\neq 0$ nào. Ta dùng $Q$ và $E_\pm = W_\pm \cap Q$ như trong bài. Cho $p_\pm = \|E(E_\pm)v\|$. Phần bù của $Q$ có độ đo không quá $\varepsilon^2$, nên
$$ p_+^2 + p_-^2 \geq 1 - \varepsilon^2 . $$
Đặt $w = \pi(l)v - v$. Khi đó $\|w\| \leq \varepsilon$. Vì $l^{\mathsf T} = u$, công thức trên với $B = E_+$ và với $B = u^{-1}E_-$ cho
$$ \begin{aligned} \|E(uE_+)v\| &= \|E(E_+)(v + w)\| \geq p_+ - \|E(E_+)w\| , \\ p_- = \|E(E_-)v\| &= \|E(u^{-1}E_-)(v + w)\| \leq \|E(u^{-1}E_-)v\| + \|E(u^{-1}E_-)w\| . \end{aligned} $$
Các tập $E_+ \subseteq W_+$ và $u^{-1}E_- \subseteq W_-$ rời nhau, nên các phần của $w$ trong chúng trực giao với nhau, và tổng các bình phương của độ dài của chúng không quá $\varepsilon^2$. Theo bất đẳng thức tam giác trong $\mathbb{R}^2$,
$$ \big( \|E(uE_+)v\|^2 + \|E(u^{-1}E_-)v\|^2 \big)^{1/2} \geq (p_+^2 + p_-^2)^{1/2} - \varepsilon \geq \sqrt{1 - \varepsilon^2} - \varepsilon > 0 . $$
Điều tương tự đúng với $lE_+$ và $l^{-1}E_-$ khi dùng $\pi(u)$. Bốn tập $uE_+$, $lE_+$, $u^{-1}E_-$, $l^{-1}E_-$ rời nhau. Vậy
$$ 1 \geq 2\big( \sqrt{1 - \varepsilon^2} - \varepsilon \big)^2 . $$

*Góc.* Cho $\varepsilon = \sin\varphi$ với $0 \leq \varphi < 30^\circ$. Khi đó $\sqrt{1 - \varepsilon^2} - \varepsilon = \cos\varphi - \sin\varphi = \sqrt2\cos(\varphi + 45^\circ)$. Bất đẳng thức nói rằng $\cos(\varphi + 45^\circ) \leq \frac12$, nên $\varphi \geq 15^\circ$.

Bây giờ cho $v$ là một vectơ đơn vị $(S, \sin 15^\circ)$-bất biến. Vì $S$ hữu hạn, có một số $\varepsilon < \sin 15^\circ$ sao cho mỗi phần tử của $S$ dịch chuyển nó một khoảng không quá $\varepsilon$. Vậy $\mathbb{Z}^2$ giữ cố định một vectơ $\neq 0$. Số trong [@shalom1999] là $\frac{1}{10}$.
:::

::: solution exr:kazh-frobenius
*Số tốt nhất.* Ma trận của phép nhân với $\Delta$ trên $\mathbb{R}[G]$ là đối xứng và giao hoán với các phép nhân từ phía bên kia. Nếu $\varepsilon$ không quá trị riêng dương nhỏ nhất $\varepsilon_0$ của nó, thì ma trận của $c = \Delta^2 - \varepsilon\Delta$ là nửa xác định dương. Căn bậc hai của ma trận này là một đa thức theo ma trận này, nên nó là phép nhân với một phần tử $q = q^*$ của $\mathbb{R}[G]$, và $c = q^*q$. Nếu $\varepsilon > \varepsilon_0$, thì $c$ có một trị riêng âm trong biểu diễn này, nên nó không phải là một tổng các bình phương. Chương trình cho $\varepsilon_0 = 1.835752$.

Ta có thể kiểm tra điều này bằng tay. Ngoài các biểu diễn với $a \mapsto 1$, vốn cho $0$ và $4 - 2 - 2\cos\frac{2\pi}{3} = 3$, có hai biểu diễn số chiều $3$. Trong chúng, $a$ là ma trận đường chéo với các phần tử $\zeta, \zeta^2, \zeta^4$, trong đó $\zeta = e^{2\pi i/7}$ hoặc nghịch đảo của số này, và $t$ hoán vị các tọa độ. Vậy $t + t^{-1} = J - I$, và $\Delta = 5 - (C + J)$ với ma trận đường chéo $C$ gồm các số $2\cos\frac{2\pi j}{7}$ với $j = 1, 2, 4$. Các số này là các nghiệm của $h(y) = y^3 + y^2 - 2y - 1$. Đa thức đặc trưng của $C + J$ là $h(y) - h'(y) = y^3 - 2y^2 - 4y + 1$. Nghiệm lớn nhất của nó là $3.164248$, và $\varepsilon_0 = 5 - 3.164248$.

*Các chứng chỉ.* Hàm `Certificate` cho

| mẫu số | $10^2$ | $10^3$ | $10^6$ |
|---|---|---|---|
| $\varepsilon'$ | 0.0864 | 1.6859 | 1.8348 |

Cả ba đều là các chứng minh với các phân số chính xác. Vậy ngay cả hai chữ số thập phân cũng chứng minh được tính chất (T), nhưng với một hằng số kém. Dù sao thì một nhóm hữu hạn cũng có tính chất này. Các bước đó, cùng với một chương trình cho việc tìm kiếm, cũng dùng được cho các nhóm vô hạn.
:::

::: solution exr:kazh-lean-gap
Bất đẳng thức này tương đương với $\sqrt2 < \frac32$, và điều này đúng vì $(\frac32)^2 = \frac94 > 2$.

```lean
theorem seven_generators_gap : (1 : ℝ) / 2 < 1 - √2 / 3 := by
  have h : √2 < 3 / 2 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
  linarith
```
:::
