---
title: "Lời giải"
source: content/N24-integral-equations/12-numerical-methods/solutions.md
source_hash: "87ac434d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nyst-opening
1. Nút là $\frac12$ với trọng số 1. Phương trình là $z \big( 1 - \frac12 e^{1/4} \big) = g(\frac12) = .488158$, nên $z = 1.363619$. Giá trị đúng là $e^{1/2} = 1.648721$, và sai số là $.285$.
2. Phần tử ở hàng $i$ và cột $j$ chứa trọng số $w_j$, còn phần tử ở hàng $j$ và cột $i$ chứa $w_i$. Nếu ta nhân hàng $i$ với $\sqrt{w_i}$ và chia cột $j$ cho $\sqrt{w_j}$, thì các phần tử là $\delta_{ij} - \frac12 \sqrt{w_i w_j} \, e^{x_i x_j}$, và ma trận này đối xứng.
3. Sai số của công thức hình thang giảm như $n^{-2}$. Với 64 bước, sai số là $3.1 \cdot 10^{-4}$. Để được $3.4 \cdot 10^{-7}$, ta cần $64 \sqrt{3.1 \cdot 10^{-4} / (3.4 \cdot 10^{-7})} \approx 1900$ bước.
:::

::: answer chk:nyst-method
1. Các phương trình là $z_i - c \sum_j w_j z_j = 1$. Mọi $z_i$ bằng nhau, và $z = \frac{1}{1 - c(b - a)}$. Không có nghiệm khi $c(b - a) = 1$. Đây là cùng một số như đối với phương trình tích phân.
2. Với hai nút trùng nhau $x_i = x_j$, không có hàm $g$ nào với $g(x_i) = b_i$ và $g(x_j) = b_j$ nếu $b_i \ne b_j$. Ta viết nút đó một lần và cho nó trọng số bằng tổng của hai trọng số. Việc này không làm thay đổi $K_n$.
3. Các spline chỉ biết các số $z_i$. Công thức nội suy còn dùng các giá trị của $g$ và của $k(\cdot, x_j)$ ở giữa các nút. Theo @thm:nyst-anselone, sai số của nó có cỡ của sai số của công thức cầu phương, ở mọi nơi. Các spline cộng thêm sai số riêng của chúng, và sai số này có thể lớn hơn nhiều.
:::

::: answer chk:nyst-convergence
1. Trong chứng minh, các toán tử $K_n - K$ tác động lên một tập có bao đóng compact. Đối với $\lVert K_n - K \rVert$, tập này sẽ phải là hình cầu đơn vị của $X$, mà hình cầu đơn vị không compact nếu $X$ vô hạn chiều.
2. Ảnh của hình cầu đơn vị qua mọi $K_n$ nằm trong một tập bị chặn, và trong không gian hữu hạn chiều, bao đóng của tập này là compact. Bản thân hình cầu đơn vị cũng compact. Vậy lập luận của bổ đề với hình cầu đơn vị thay cho $\mathcal{S}$ cho $\lVert K_n - K \rVert \to 0$.
3. Trong Bước 3, định lý luân phiên được dùng để chỉ ra rằng $I - K_n$ là toàn ánh. Nếu không có tính compact, ta chỉ được rằng toán tử này là đơn ánh với miền giá trị đóng.
:::

::: answer chk:nyst-rates
1. Sai số vào khoảng $1.266 \, n^{-2}$. Vậy cần $n = \sqrt{1.266 \cdot 10^6} \approx 1125$ bước.
2. Cực điểm của $k(\cdot, y)$ là $-1 - y$. Với $y \in [0, 1]$, cực điểm gần nhất là $-1$, ứng với $y = 0$. Ánh xạ bậc nhất từ $[0, 1]$ lên $[-1, 1]$ biến $-1$ thành $-3$. Vậy $E_\rho$ không được chứa $-3$, và giá trị lớn nhất là $\rho = 3 + \sqrt8 = 5.83$. Với chính $\rho = 5.83$, nhân không bị chặn, nên định lý đúng với mỗi $\rho$ nhỏ hơn.
3. Nút là $\frac12$ với trọng số 1. Vậy $D_1(1) = 1 - 1 \cdot k(\frac12, \frac12) = 1 - 1 = 0$.
:::

::: answer chk:nyst-periodic
1. Theo @eq:nyst-aliasing, với mọi $m$ không phải là bội của 8, và với $m = 0$.
2. Sai số là $\frac{\pi}{3^N - 1}$. Sai số này nhỏ hơn $10^{-12}$ khi $3^N > \pi \cdot 10^{12}$, tức là khi $N > 26.2$. Vậy $N = 27$.
3. Ta có $a = \log \frac{11}{9} = .2007$, và mỗi nút mới chia sai số cho $\frac{11}{9} = 1.22$.
:::

::: answer chk:nyst-logarithm
1. Với $m \le 8$, vì $\cos 8s$ thuộc không gian $\mathcal{T}_8$. Mọi giá trị của $\sin 8s$ tại các nút bằng 0, nên công thức cho 0. Giá trị đúng là $-\frac{2\pi}{8} \sin 8t$, và tại một nút, giá trị này cũng bằng 0. Ở giữa các nút, công thức cho kết quả sai đối với hàm này.
2. Khi dung lượng bằng 1, phương trình $S_0 \psi = 0$ có một nghiệm $\psi \ne 0$. Khi đó $I - H$ trong chứng minh của @thm:nyst-log-convergence không phải là đơn ánh. Các ma trận suy biến hoặc có ma trận nghịch đảo với chuẩn lớn.
3. Bước đầu tiên dài $10^{-4}$, và bước cuối cùng dài $1 - .9^4 = .344$.
:::

::: answer chk:nyst-close
1. Với $d = .01$, mệnh đề cho $N \ge 100 \log(1 + 10^{10})$, nên $N = 2303$. Tại $|z| = .999$, ta được $N = 23026$. Số nút tỉ lệ với $\frac1d$.
2. $S_{100}(.999) = \frac{1}{1 - .999^{100}} = 10.5$. Với điểm kia, $z^{100} = -.999^{100}$, nên giá trị là $\frac{1}{1 + .999^{100}} = .525$. Giá trị đúng của tích phân là 1 tại cả hai điểm.
3. Cận là $M \cdot 2^{-p}$. Cận này nhỏ hơn $10^{-6} M$ khi $p \ge 20$, tức là cần 21 số hạng.
:::

::: answer chk:nyst-multipole
1. $Q = 0$, $a_1 = -\big( \frac12 + \frac12 \big) = -1$, $a_2 = -\frac12 \big( \frac14 - \frac14 \big) = 0$ và $a_3 = -\frac13 \big( \frac18 + \frac18 \big) = -\frac{1}{12}$.
2. Ở cả hai tầng, số này là 12. Ở tầng 2 có 16 hình vuông, tất cả các hình vuông cha của chúng gần nhau, và có 4 hình vuông gần hình vuông ở góc. Ở tầng 3, hình vuông cha ở góc có 4 hình vuông gần với 16 hình vuông con, và 4 trong số đó là gần.
3. Ở các tầng này, mọi hình vuông đều gần nhau. Không có cặp hình vuông nào xa nhau.
4. Cận thứ nhất của @eq:nyst-fast-error nhỏ hơn $10^{-6} A$ kể từ $p = 20$. Cận đơn giản $A c^{-p}$ đòi hỏi $p = 23$.
:::

::: answer chk:nyst-projection
1. Chuỗi của @ex:nyst-strip cho nhân $-\frac{1}{4\pi} \sum_m 3^{-|m|} e^{im(t + \tau)}$. Với $m \ge 1$, ta được $2K \cos mt = -3^{-m} \cos mt$ và $2K \sin mt = 3^{-m} \sin mt$, vì $\int_0^{2\pi} e^{im\tau} \sin m\tau \, d\tau = i\pi$ và $\int_0^{2\pi} e^{im\tau} \cos m\tau \, d\tau = \pi$. Ta cũng có $2K 1 = -1$.
2. Với $Kv = \ell(v) w$, ta có $K^2 = \ell(w) K$. Đa thức $p(z) = \frac{z (z - \mu)}{1 - \mu}$ với $\mu = \ell(w) \ne 1$ có $p(1) = 1$ và $p(K) = 0$. Vậy hai bước là đủ.
3. Toán tử $\frac12 I$ không compact. Phương trình @eq:nyst-projection là $u_n - \frac12 P_n u_n = P_n g$, nên $u_n = 2P_n g \to 2g = u$. Phương pháp hội tụ. Giả thiết này là điều kiện đủ, chứ không phải điều kiện cần.
:::

## Bài tập

::: solution exr:nyst-two-nodes
1. Các phần tử của $A$ là $\frac12 \cdot \frac12 e^{x_i x_j}$, tức là $\frac14, \frac14, \frac14, \frac e4$. Các vế phải là $g(0) = 1 - \frac{e - 1}{2}$ và $g(1) = e - \frac{e^2 - 1}{4}$. Hệ là
$$ \begin{pmatrix} \frac34 & -\frac14 \\ -\frac14 & 1 - \frac e4 \end{pmatrix} \begin{pmatrix} z_0 \\ z_1 \end{pmatrix} = \begin{pmatrix} .140859 \\ 1.121018 \end{pmatrix} . $$
Định thức là $\frac34 - \frac{3e}{16} - \frac1{16} = .177822$. Quy tắc Cramer cho $z_0 = 1.829861$ và $z_1 = 4.926147$.
2. Các sai số là $.83$ tại 0 và $2.21$ tại 1. Công thức nội suy cho $u_1(\frac12) = g(\frac12) + \frac14 \big( z_0 + e^{1/2} z_1 \big) = 2.976$, trong khi $e^{1/2} = 1.649$. Một bước là quá thô. Theo @ex:nyst-bound, định lý không nói gì về công thức cầu phương này, vì $\delta_1 = 1.012$.
:::

::: solution exr:nyst-degenerate
1. $(K_n u)(x) = \sum_j w_j \sum_i a_i(x) b_i(x_j) u(x_j) = \sum_i Q_n(b_i u) \, a_i(x)$. Đặt $M = \big( Q_n(b_i a_j) \big)$. Nếu $u - K_n u = g$, thì các số $c_i = Q_n(b_i u)$ thỏa mãn $c_i - \sum_j Q_n(b_i a_j) c_j = Q_n(b_i g)$, vì $u = g + \sum_j c_j a_j$. Ngược lại, nếu $c$ là nghiệm của hệ này, thì $u = g + \sum_j c_j a_j$ có $Q_n(b_i u) = c_i$, và là nghiệm của phương trình. Vậy nếu ma trận $I - M$ khả nghịch, thì $I - K_n$ là một song ánh.

   Nếu $I - M$ không khả nghịch, lấy $c \ne 0$ thỏa mãn $c = Mc$, và đặt $u = \sum_j c_j a_j$. Khi đó $Q_n(b_i u) = c_i$. Vậy $u \ne 0$ và $K_n u = \sum_i c_i a_i = u$, và $I - K_n$ không phải là đơn ánh.
2. Với $K$, cũng phép tính này đúng khi thay $Q_n$ bằng tích phân $Q$. Theo giả thiết, cả hai hệ có cùng ma trận $M$ và cùng vế phải. Ma trận $I - M$ khả nghịch, vì chứng minh của phần 1 với $Q$ và với song ánh $I - K$ cho điều này. Vậy các số $c_i$ bằng nhau, và $u_n = g + \sum_j c_j a_j = u$.
3. Đặt $u = \alpha + \beta x$. Khi đó $Ku = \int_0^1 u \, dy + x \int_0^1 y u \, dy = \alpha + \frac\beta2 + x \big( \frac\alpha2 + \frac\beta3 \big)$. Phương trình $u - Ku = 1$ cho $-\frac\beta2 = 1$ và $\beta = \frac\alpha2 + \frac\beta3$. Vậy $\beta = -2$, $\alpha = -\frac83$ và $u = -\frac83 - 2x$. Các hàm $b_i a_j$ là $1$, $y$ và $y^2$. Công thức Gauss với hai nút tính đúng đến bậc 3, nên cho đúng $u$. Công thức hình thang không tính đúng tích phân của $y^2$, và với $n$ bước, công thức này cho $-\frac83 + \frac{2}{3n^2} - 2x$.
:::

::: solution exr:nyst-three-charges
1. $Q = 4$. Ta có $a_1 = -\big( 1 - \frac i2 - \frac32 \big) = \frac{1 + i}{2}$, $a_2 = -\frac12 \big( \frac12 + \frac14 + \frac34 \big) = -\frac34$, và $a_3 = -\frac13 \big( \frac14 + \frac i8 - \frac38 \big) = \frac{1 - i}{24}$.
2. Tổng trực tiếp là $2 \log 3.5 - \log |4 - \frac i2| + 3 \log 4.5 = 5.62371$. Khai triển cho $\operatorname{Re} \big( 4 \log 4 + \frac{a_1}{4} + \frac{a_2}{16} + \frac{a_3}{64} \big) = 5.62395$. Hiệu là $2.4 \cdot 10^{-4}$. Trong định lý, $R = \frac12$, $c = 8$ và $A = 6$, và cận là $\frac{6}{4 \cdot 7} \cdot 8^{-3} = 4.2 \cdot 10^{-4}$.
:::

::: solution exr:nyst-cosines
1. Đặt $\omega = e^{2\pi i k / N}$. Với $0 < k < N$, ta có $\omega \ne 1$ và $\omega^N = 1$. Vậy $\sum_{j=0}^{N-1} e^{ik t_j} = \sum_j \omega^j = \frac{\omega^N - 1}{\omega - 1} = 0$. Phần thực và phần ảo cho giá trị của công thức đối với $\cos kt$ và $\sin kt$, và các tích phân cũng bằng 0. Với $k = 0$, giá trị của công thức và tích phân của 1 đều là $2\pi$.
2. Tại mọi nút, $\cos Nt_j = 1$ và $\sin Nt_j = 0$. Vậy với $\cos Nt$, công thức cho $2\pi$, còn tích phân bằng 0. Với $\sin Nt$, công thức cho giá trị đúng là 0.
3. Cho $s_1, \dots, s_N$ là các nút. Hàm $f(t) = \prod_{j=1}^N \big( 1 - \cos(t - s_j) \big)$ là một đa thức lượng giác bậc $N$. Hàm này bằng 0 tại mọi nút, nên mỗi công thức với các nút này đều cho 0. Nhưng $f \ge 0$ liên tục và chỉ bằng 0 tại các nút, nên tích phân của nó dương.
:::

::: solution exr:nyst-positive
1. Với $\lVert u \rVert \le 1$, ta có $|(K_n u - Ku)(x)| \le (K_n 1)(x) + (K1)(x)$, vì nhân và các trọng số không âm. Từ đó ta được “$\le$”. Cho $x_0$ là một điểm mà tại đó vế phải đạt giá trị lớn nhất $m$. Với $\delta > 0$, cho $u$ là hàm liên tục bằng 1 tại các nút, bằng $-1$ ở ngoài các khoảng quanh các nút có tổng độ dài $\delta$, và tuyến tính ở những chỗ còn lại. Khi đó $(K_n u)(x_0) = (K_n 1)(x_0)$ và $(Ku)(x_0) \le -(K1)(x_0) + 2 \delta \max k$. Vậy $(K_n u - Ku)(x_0) \ge m - 2\delta \max k$, và $\delta$ là tùy ý.
2. Cả hai hàm $K_n 1$ và $K1$ đều tăng theo $x$, nên giá trị lớn nhất đạt tại $x = 1$. Ở đó $K1 = \frac{e - 1}{2} = .8591$ và $K_n 1 = \frac12 \big( \frac14 + \frac12 e^{1/2} + \frac14 e \big) = .8770$. Tổng là $1.7361$, và bảng ghi $1.74$.
3. $K_n 1 \to K1$ hội tụ đều theo @prop:nyst-collective. Vậy $\lVert K_n - K \rVert \to 2 \max K1 = 2 \lVert K \rVert$. Trong phần 2, giới hạn này là $e - 1 = 1.7183$. Vậy khoảng cách thậm chí còn lớn gấp hai lần cận mà @prop:nyst-no-norm cho.
:::

::: solution exr:nyst-weights-four
1. Với $n = 2$, tổng trong @eq:nyst-log-weights chỉ có số hạng $m = 1$, nên $R_j(0) = -\pi \cos t_j - \frac\pi4 \cos 2t_j$ với $t_j = \frac{\pi j}{2}$. Từ đó ta được $-\frac{5\pi}{4}$, $\frac\pi4$, $\frac{3\pi}{4}$ và $\frac\pi4$.
2. Các giá trị của $\cos s$ tại các nút là 1, 0, $-1$, 0. Công thức cho $-\frac{5\pi}{4} - \frac{3\pi}{4} = -2\pi$. Theo @eq:nyst-log-modes với $m = \pm 1$, tích phân là $-2\pi \cos 0 = -2\pi$. Công thức cho kết quả đúng, như phải thế, vì $\cos s \in \mathcal{T}_2$.
3. Các giá trị của $\cos 2s$ là 1, $-1$, 1, $-1$, và công thức cho $-\frac{5\pi}{4} - \frac\pi4 + \frac{3\pi}{4} - \frac\pi4 = -\pi$. Kết quả này đúng, vì $\cos 2s$ cũng thuộc $\mathcal{T}_2$. Tại các nút, $\cos 3s = \cos s$, nên công thức lại cho $-2\pi$. Tích phân là $-\frac{2\pi}{3}$, và công thức cho kết quả sai.
:::

::: solution exr:nyst-simpson
1. Công thức hình thang với $2n$ bước độ dài $\frac h2$ có các trọng số $\frac h2$ tại các nút trong và $\frac h4$ tại hai đầu. Công thức với $n$ bước có các trọng số $h$ và $\frac h2$, cứ cách một nút thì dùng một nút. Vậy $\frac13 (4T_{2n} - T_n)$ có các trọng số $\frac{2h}{3}$ tại các nút mới, $\frac{2h}{3} - \frac h3 = \frac h3$ tại các nút trong cũ, và $\frac h3 - \frac h6 = \frac h6$ tại hai đầu. Đây là công thức Simpson với bước $\frac h2$, có các trọng số $\frac{h/2}{3} (1, 4, 2, 4, \dots, 4, 1)$. Các toán tử phụ thuộc tuyến tính vào công thức cầu phương.
2. Với nhân này, mỗi $K_n u$ là một bội của $x$. Vậy nghiệm là $cx$ với $c - c \, q = 1$, trong đó $q$ là giá trị của công thức đối với $y^2$. Với một bước của công thức hình thang, $q = \frac12$ và $c = 2$. Với hai bước, $q = \frac12 \cdot \frac14 + \frac14 = \frac38$ và $c = \frac85$. Vậy $\frac13 (4u_2 - u_1) = \frac{22}{15} x$. Công thức Simpson có $q = \frac13$ và cho $c = \frac32$, tức là nghiệm đúng. Hai hàm này khác nhau.
3. Nghiệm phụ thuộc vào toán tử qua toán tử ngược của $I - K_n$, và sự phụ thuộc này không tuyến tính. Theo @exr:nyst-richardson và theo phần 2 của @thm:nyst-rates, cả hai hàm khác $u$ một lượng $O(h^4)$. Vậy chúng khác nhau một lượng $O(h^4)$, nhưng hiệu của chúng không nhất thiết bằng 0. Trong phương trình của @sec:nyst-opening, các sai số với 4 và 8 bước là $5.6 \cdot 10^{-4}$ đối với $\frac13 (4u_8 - u_4)$ và $6.9 \cdot 10^{-5}$ đối với công thức Simpson với 8 bước.
:::

::: solution exr:nyst-abs-sine
1. Đặt $\omega = \frac{2\pi}{N}$. Với $N$ chẵn, tổng trên một chu kỳ bằng hai lần tổng trên các nút trong $[0, \pi)$. Với $\sum_{j=0}^{M-1} \sin j\omega = \cot \frac\omega2$ khi $M\omega = \pi$, ta được $T_N |\sin t| = \frac{2\pi}{N} \cdot 2 \cot \frac\pi N$. (Để chứng minh công thức này, nhân tổng với $2 \sin \frac\omega2$: các số hạng là hiệu của các côsin, và còn lại $2 \cos \frac\omega2$.) Với $N$ lẻ, hàm $|\sin t|$ có chu kỳ $\pi$. Các số $2j$ chạy qua mọi lớp thặng dư modulo $N$, nên các giá trị $|\sin \frac{2\pi j}{N}|$ là các giá trị $\sin \frac{\pi j}{N}$ với $0 \le j < N$ theo một thứ tự khác. Tổng của chúng là $\cot \frac{\pi}{2N}$.
2. Từ $x \cot x = 1 - \frac{x^2}{3} + O(x^4)$, với $N$ chẵn ta được giá trị $4 \cdot \frac\pi N \cot \frac\pi N = 4 - \frac{4\pi^2}{3N^2} + O(N^{-4})$, và với $N$ lẻ ta được giá trị $4 \cdot \frac{\pi}{2N} \cot \frac{\pi}{2N} = 4 - \frac{\pi^2}{3N^2} + O(N^{-4})$. Chuỗi Fourier của $|\sin t|$ chỉ chứa các tần số chẵn. Trong @eq:nyst-aliasing, số hạng $c_{lN}$ với $N$ lẻ và $l$ lẻ bằng 0. Các số hạng còn lại là các số hạng của $2N$. Chẳng hạn, các sai số là $-.208$ với $N = 8$, $-.0515$ với $N = 16$ và $-.0407$ với $N = 9$.
3. Đạo hàm của $|\sin t|$ có bước nhảy tại 0 và tại $\pi$. Vậy các hệ số Fourier chỉ giảm như $m^{-2}$, và phần 1 của @thm:nyst-periodic không áp dụng được. Trên $[0, \pi]$ và trên $[\pi, 2\pi]$, hàm này bằng một hàm nguyên. Vậy ta dùng một công thức Gauss với $\frac N2$ nút trên mỗi đoạn trong hai đoạn này. Sai số của nó giảm nhanh hơn mọi cấp số nhân, theo @eq:nyst-gauss-error.
:::

::: solution exr:nyst-shift
1. Ta có $z_j = z_0 + s_j$ với $s_j = z_j - z_0$. Vậy $b_1 = -\sum_j q_j (z_0 + s_j) = -Qz_0 + a_1$, và
$$ b_2 = -\frac12 \sum_j q_j (z_0^2 + 2z_0 s_j + s_j^2) = -\frac{Q z_0^2}{2} + z_0 a_1 + a_2 . $$
Đây là các trường hợp $l = 1$ và $l = 2$ của @eq:nyst-shift.
2. Theo phần 1, hệ số đối với tâm $z_0$ là $a_1 = b_1 + Qz_0$. Hệ số này là như nhau với mọi $z_0$ khi và chỉ khi $Q = 0$. Khi đó số hạng lưỡng cực là một tính chất của đám điện tích.
3. Ta có $a_1 = b_1 + Qz_0 = 0$ khi $z_0 = -\frac{b_1}{Q} = \frac1Q \sum_j q_j z_j$, tức là trọng tâm của các điện tích. Với ba điện tích đã cho, đó là $-\frac{1 + i}{8}$. Tại $z = 4$, tâm này cho $4 \log |4 + \frac{1+i}{8}| = 5.6701$, còn tổng trực tiếp là $5.6237$. Với tâm 0, lôgarit cho $5.5452$. Tại $z = 40$, các sai số là $4.7 \cdot 10^{-4}$ và $1.2 \cdot 10^{-2}$. Với trọng tâm của các điện tích, sai số là $O(|z|^{-2})$, còn với một tâm khác, sai số chỉ là $O(|z|^{-1})$.
:::

::: solution exr:nyst-far-lists
1. Danh sách xa gồm các hình vuông con của những hình vuông gần hình vuông cha, trừ đi các hình vuông gần chính hình vuông đang xét. Một hình vuông ở góc, trên cạnh hoặc ở bên trong tầng của nó có 4, 6 hoặc 9 hình vuông gần. Vậy nếu hình vuông cha ở góc thì các hình vuông gần nó có $4 \cdot 4 = 16$ hình vuông con, nếu hình vuông cha ở trên cạnh thì có 24, và nếu hình vuông cha ở bên trong thì có 36.

   - Hình vuông cha ở góc: một hình vuông con ở góc, hai ở trên cạnh, và một ở bên trong. Các số là $16 - 4 = 12$, $16 - 6 = 10$ (hai lần) và $16 - 9 = 7$.
   - Hình vuông cha ở trên cạnh: hai hình vuông con ở trên cạnh và có $24 - 6 = 18$, còn hai hình kia có $24 - 9 = 15$.
   - Hình vuông cha ở bên trong: cả bốn hình vuông con có $36 - 9 = 27$.

   Vậy số này bằng 27 khi và chỉ khi hình vuông cha có đủ tám hình vuông kề.
2. Có 4 hình vuông cha ở góc, mỗi hình ứng với $12 + 10 + 10 + 7 = 39$ phần tử, $4(m - 2)$ hình vuông cha ở trên cạnh, mỗi hình ứng với $2 \cdot 18 + 2 \cdot 15 = 66$, và $(m - 2)^2$ hình ở bên trong, mỗi hình ứng với 108. Tổng là
$$ 156 + 264 (m - 2) + 108 (m - 2)^2 = 108 m^2 - 168 m + 60 = 12 (m - 1)(9m - 5) . $$
3. Với $l = 2, 3, 4, 5$, các số là 156, 1116, 5628 và 25 020. Các tổng cho đến $L$ là 156, 1272, 6900 và 31 920. Đây là số các phép dời tâm trong bảng.
:::

::: solution exr:nyst-step-collocation
1. Đặt $y_i = \hat u_m(ih) = 1 + h \sum_{j \le i} c_j$, vậy $y_0 = 1$. Tại trung điểm của đoạn thứ $i$, phương trình là $c_i = 1 + h \sum_{j < i} c_j + \frac h2 c_i = y_{i-1} + \frac h2 c_i$. Vậy $c_i = \frac{y_{i-1}}{1 - h/2}$ và $y_i = y_{i-1} + hc_i = \rho \, y_{i-1}$. Bằng quy nạp, $y_i = \rho^i$.
2. Chuỗi của lôgarit cho $\log \rho = 2 \sum_{k \ge 0} \frac{(h/2)^{2k+1}}{2k + 1}$. Số hạng đầu là $h$. Với $h \le 1$, các số hạng khác dương và có tổng không vượt quá $\frac23 \big( \frac h2 \big)^3 \frac{1}{1 - h^2/4} \le \frac{h^3}{12} \cdot \frac43 = \frac{h^3}{9}$. Với $t = ih \le 1$, ta được $1 \le \rho^i e^{-t} \le e^{h^2 t / 9}$. Vậy sai số tại các đầu đoạn không vượt quá $e \, (e^{h^2/9} - 1) = O(h^2)$.

   Cho $t = (i - \frac12)h$ là một trung điểm. Khi đó $\log(c_i e^{-t}) = (i - 1)(\log \rho - h) - \frac h2 - \log \big( 1 - \frac h2 \big)$. Số hạng thứ nhất nằm giữa 0 và $\frac{h^2}{9}$. Phần còn lại là $\sum_{k \ge 2} \frac1k \big( \frac h2 \big)^k$, nằm giữa 0 và $\frac{h^2}{8} \cdot \frac{1}{1 - h/2} \le \frac{h^2}{4}$. Vậy $0 \le c_i - e^t \le e \, (e^{13 h^2 / 36} - 1) = O(h^2)$.
3. Các số hạng tiếp theo của các chuỗi là $\log \rho - h = \frac{h^3}{12} + O(h^5)$ và $-\frac h2 - \log(1 - \frac h2) = \frac{h^2}{8} + O(h^3)$. Vậy ở gần $t = 1$, sai số là $\frac{e}{12} h^2 = .2265 \, h^2$ đối với $\hat u_m$ tại các đầu đoạn và $e \big( \frac1{12} + \frac18 \big) h^2 = \frac{5e}{24} h^2 = .566 \, h^2$ đối với $u_m$ tại các trung điểm, sai khác $O(h^3)$. Với $m = 64$, các số này là $5.53 \cdot 10^{-5}$ và $1.38 \cdot 10^{-4}$, còn chương trình cho $5.53 \cdot 10^{-5}$ và $1.37 \cdot 10^{-4}$.
:::

::: solution exr:nyst-subtract
1. Cho $D_N \varphi$ là tổng thường tại $x$. Tổng này tuyến tính theo $\varphi$, và $D_N 1 = -1 + e_N$. Vậy $\hat u_N = -\varphi(\zeta_0) + D_N \varphi - \varphi(\zeta_0) D_N 1 = u_N - \varphi(\zeta_0) \, e_N$.
2. Theo @eq:nyst-double-cauchy và @eq:nyst-close-sum, $D_N 1 = -\operatorname{Re} \frac{1}{1 - z^N}$. Cộng thêm 1, ta được $e_N = \operatorname{Re} \big( 1 - \frac{1}{1 - z^N} \big) = -\operatorname{Re} \frac{z^N}{1 - z^N}$.
3. Trên đường tròn, $\cos t = \frac12 (\zeta + \zeta^{-1})$. Như trong chứng minh của @prop:nyst-close-example, với $|z| < 1$, chuỗi hình học cho
$$ \frac1N \sum_j \frac{\zeta_j}{\zeta_j - z} \, \zeta_j = \frac{z}{1 - z^N} , \qquad \frac1N \sum_j \frac{\zeta_j}{\zeta_j - z} \, \zeta_j^{-1} = \frac{z^{N-1}}{1 - z^N} . $$
Tích phân Cauchy đúng của $\varphi$ là $\frac z2$. Vậy các sai số tại $z = x$ là
$$ u_N - u = -\frac{x^{N+1} + x^{N-1}}{2 (1 - x^N)} , \qquad \hat u_N - u = u_N - u + \frac{x^N}{1 - x^N} = -\frac{x^{N-1} (1 - x)^2}{2 (1 - x^N)} . $$
Phép trừ nhân sai số với $\frac{(1 - x)^2}{1 + x^2}$. Hệ số này không phụ thuộc vào $N$. Với $x = .9$, hệ số là $.0055$. Với $N = 32$, các sai số là $-.0358$ và $-.000198$. Tốc độ $x^N$ giữ nguyên.
:::

::: solution exr:nyst-richardson
1. Theo @eq:nyst-expansion, $u_n = u + h^2 v + O(h^4)$ và $u_{2n} = u + \frac{h^2}{4} v + O(h^4)$ theo chuẩn cực đại. Trong $\frac13 (4u_{2n} - u_n)$, các số hạng với $h^2$ triệt tiêu nhau.
2. $u_{2n} - u_n = -\frac34 h^2 v + O(h^4)$, nên $\frac13 (u_{2n} - u_n) = -\frac{h^2}{4} v + O(h^4) = u - u_{2n} + O(h^4)$.
3. Như trong chứng minh của @thm:nyst-rates, $u$ có sáu đạo hàm liên tục. Công thức Euler-Maclaurin cho các hàm $y \mapsto k(x, y) u(y)$ cho
$$ K_n u - Ku = h^2 w_1 + h^4 w_2 + O(h^6) , \qquad w_i(x) = \beta_i \Big[ \frac{\partial^{2i-1}}{\partial y^{2i-1}} \big( k(x, y) u(y) \big) \Big]_{y=a}^{y=b} , $$
với $\beta_1 = \frac1{12}$ và $\beta_2 = -\frac{1}{720}$. Nếu $k$ có các đạo hàm riêng liên tục với tổng cấp đến 6, thì $w_1$ có năm đạo hàm liên tục, và $w_2$ có ba. Theo @eq:nyst-error-equation, $u_n - u = (I - K_n)^{-1} (h^2 w_1 + h^4 w_2) + O(h^6)$.

   Đặt $v_1 = (I - K)^{-1} w_1$. Hàm này có năm đạo hàm liên tục. Lại theo @eq:nyst-error-equation,
$$ (I - K_n)^{-1} w_1 = v_1 + (I - K_n)^{-1} (K_n v_1 - Kv_1) , \qquad K_n v_1 - Kv_1 = h^2 w' + O(h^4) , $$
trong đó $w'$ là hàm ứng với $k(x, y) v_1(y)$ theo cùng một cách như $w_1$ ứng với $k(x, y) u(y)$. Các hàm $w'$ và $w_2$ có hai đạo hàm liên tục. Vậy phần 1 của @thm:nyst-rates cho $(I - K_n)^{-1} (w' + w_2) = v_2 + O(h^2)$ với $v_2 = (I - K)^{-1} (w' + w_2)$. Kết hợp lại, $u_n = u + h^2 v_1 + h^4 v_2 + O(h^6)$.

   Từ đó $r_n = u + \frac13 \big( \frac{4}{16} - 1 \big) h^4 v_2 + O(h^6) = u - \frac{h^4}{4} v_2 + O(h^6)$. Vậy $\frac{1}{15} (16 r_{2n} - r_n) = u + O(h^6)$.
4. Bảng cho các sai số lớn nhất tại 201 điểm của $[0, 1]$. Cột thứ hai là ước lượng $\max \frac13 |u_{2n} - u_n|$ của sai số trong cột thứ ba.

| $n$ | ước lượng | sai số của $u_{2n}$ | sai số của $r_n$ | sai số của $\frac{1}{15}(16 r_{2n} - r_n)$ |
| --- | --- | --- | --- | --- |
| 2 | $.0913$ | $.0814$ | $9.9 \cdot 10^{-3}$ | $6.3 \cdot 10^{-5}$ |
| 4 | $.0205$ | $.0199$ | $5.6 \cdot 10^{-4}$ | $8.8 \cdot 10^{-7}$ |
| 8 | $.00499$ | $.00495$ | $3.4 \cdot 10^{-5}$ | $1.3 \cdot 10^{-8}$ |
| 16 | $.00124$ | $.00124$ | $2.1 \cdot 10^{-6}$ | $2.1 \cdot 10^{-10}$ |

Ở dòng cuối, các sai số trong hai cột cuối được chia cho $16.1$ và $64.4$, đúng như $2^4$ và $2^6$ cho biết.
:::

::: solution exr:nyst-graded
1. Trên $[0, t_1]$, mọi giá trị của $\Pi_m u$ nằm giữa $u(0)$ và $u(t_1)$. Vậy $|\Pi_m u - u| \le |u(t_1) - u(0)| + |u(t) - u(0)| \le 2C t_1^\beta = 2C m^{-r\beta}$. (Với $u$ phức, các giá trị nằm trên một đoạn thẳng, và cùng một cận vẫn đúng.)
2. Trên $[t_{i-1}, t_i]$, sai số của phép nội suy tuyến tính không vượt quá $\frac{h_i^2}{8} \max |u''|$ với $h_i = t_i - t_{i-1}$. Theo định lý giá trị trung bình, $h_i \le \frac rm \big( \frac im \big)^{r-1}$. Với $i \ge 2$, ta có $\frac{i-1}{i} \ge \frac12$, nên $t_{i-1} \ge 2^{-r} t_i$ và $|u''| \le C t_{i-1}^{\beta - 2} \le C \, 2^{r(2 - \beta)} \big( \frac im \big)^{r(\beta - 2)}$. Tích của ba cận là $C' m^{-2} \big( \frac im \big)^{2(r-1) + r(\beta - 2)}$, và số mũ bằng $r\beta - 2$.
3. Nếu $r\beta \ge 2$, thì $\big( \frac im \big)^{r\beta - 2} \le 1$ và $m^{-r\beta} \le m^{-2}$. Nếu $r\beta < 2$, thì $m^{-2} \big( \frac im \big)^{r\beta - 2} = i^{r\beta - 2} m^{-r\beta} \le m^{-r\beta}$.
4. Ta có $u' = u - \frac{1}{\sqrt{\pi t}}$, do đó $u'' = u' + \frac{1}{2\sqrt\pi} t^{-3/2} = u - \frac{1}{\sqrt{\pi t}} + \frac{1}{2\sqrt\pi} t^{-3/2}$. Với $0 < t \le 1$, hàm $u$ có giá trị trong $(0, 1]$: hàm này dương, $u(0) = 1$, và $u'< 0$ theo cận $\operatorname{erfc} x < \frac{e^{-x^2}}{x \sqrt\pi}$. Vậy $|u''| \le \big( 1 + \frac{1}{\sqrt\pi} + \frac{1}{2\sqrt\pi} \big) t^{-3/2} \le 2 t^{-3/2}$, và $|u(t) - 1| \le \int_0^t \frac{ds}{\sqrt{\pi s}} = 2 \sqrt{t / \pi}$. Các giả thiết đúng với $\beta = \frac12$ và $C = 2$.

   Trong @ex:nyst-graded, $h(t, s)$ là hằng số. Vậy @prop:nyst-product-integration chặn sai số của $u_m$ bởi một hằng số nhân với $\lVert \Pi_m u - u \rVert$. Đại lượng này là $O(m^{-2})$ với $r = 4$, $O(m^{-1})$ với $r = 2$ và $O(m^{-1/2})$ với $r = 1$. Một chương trình cho các sai số nội suy sau:

| $m$ | 10 | 20 | 40 | 80 |
| --- | --- | --- | --- | --- |
| $r = 1$ | $.087$ | $.062$ | $.044$ | $.031$ |
| $r = 2$ | $.028$ | $.014$ | $.0071$ | $.0035$ |
| $r = 4$ | $5.4 \cdot 10^{-3}$ | $1.4 \cdot 10^{-3}$ | $3.5 \cdot 10^{-4}$ | $8.8 \cdot 10^{-5}$ |

Các tốc độ này phù hợp với phần 3. Với $r = 1$ và $r = 2$, các giá trị của $u_m$ tại các điểm của lưới trong @ex:nyst-graded tốt hơn cận này.
:::

::: solution exr:nyst-bounded-inverses
1. Với các $n$ này và mỗi $v$, ta có $\lVert v \rVert \le C \lVert v - K_n v \rVert$. Khi $n$ tiến ra vô cùng, vế phải tiến đến $C \lVert v - Kv \rVert$. Vậy $\lVert v \rVert \le C \lVert v - Kv \rVert$ với mọi $v$, và $I - K$ là đơn ánh. Theo @lem:nyst-product, $K$ là compact. Theo @thm:fred-alternative, $I - K$ là một song ánh.
2. Nếu các chuẩn không tiến ra vô cùng, thì có một số $C$ và vô hạn $n$ với $\lVert (I - K_n)^{-1} \rVert \le C$. Theo phần 1, $I - K$ là một song ánh, và 1 không phải là trị riêng.
3. Đặt $s(x) = \sin \frac{\pi x}{2}$. Hàm $v(x) = \int_0^1 \min(x, y) s(y) \, dy$ có $v'' = -s$, $v(0) = 0$ và $v'(1) = 0$. Hàm $\frac{4}{\pi^2} s$ có cùng ba tính chất này, nên $v = \frac{4}{\pi^2} s$ và $Ks = s$.

   Với công thức cầu phương, đặt $s_i = s(ih)$ và $v_i = \sum_j w_j \min(ih, jh) s_j$. Khi đó $v_0 = 0$. Với $0 < i < n$, sai phân cấp hai của $\min(ih, jh)$ theo $i$ là $-h$ khi $i = j$ và bằng 0 trong các trường hợp khác. Vậy $v_{i+1} - 2v_i + v_{i-1} = -h w_i s_i = -h^2 s_i$. Tương tự, $v_n - v_{n-1} = h w_n s_n = \frac{h^2}{2}$. Các số $\lambda s_i$ với $\lambda = \frac{h^2}{4 \sin^2 y}$ thỏa mãn cùng các phương trình đó, vì $s_{i+1} - 2s_i + s_{i-1} = -4 \sin^2 y \, s_i$ và $s_n - s_{n-1} = 1 - \cos 2y = 2 \sin^2 y$. Vậy $v_i = \lambda s_i$. Ma trận $A$ có thừa số $\frac{\pi^2}{4}$, và trị riêng của nó là $\mu_n = \frac{\pi^2 h^2}{16 \sin^2 y} = \big( \frac{y}{\sin y} \big)^2$.

   Số này lớn hơn 1. Vậy $\lVert (I - A)^{-1} \rVert \ge \frac{1}{\mu_n - 1}$. Vì $\big( \frac{y}{\sin y} \big)^2 = 1 + \frac{y^2}{3} + O(y^4)$, cận này tăng như $\frac{3}{y^2} = \frac{48 n^2}{\pi^2}$. Một chương trình cho các kết quả sau:

| $n$ | 4 | 8 | 16 | 32 |
| --- | --- | --- | --- | --- |
| $\frac{1}{\mu_n - 1}$ | 77.2 | 310.7 | 1244 | 4980 |
| $\lVert (I - A)^{-1} \rVert$ theo chuẩn cực đại | 97.4 | 394.6 | 1584 | 6339 |
:::

::: solution exr:nyst-eigenvalue
1. Cho $\mathcal{A}(v, s) = 0$. Khi đó $su = -(\mu - K)v$. Vì $u$ không thuộc miền giá trị của $\mu - K$, ta có $s = 0$. Vậy $v = cu$, và $\ell(v) = c = 0$. Do đó $\mathcal{A}$ là đơn ánh. Ta có $\mathcal{A} = \mu (I - \mathcal{K})$ với $\mathcal{K}(v, s) = \big( \mu^{-1} (Kv - su) , \; s - \mu^{-1} \ell(v) \big)$. Toán tử này là compact, vì $K$ compact và các số hạng khác có hạng hữu hạn. Theo @thm:fred-alternative, $\mathcal{A}$ là một song ánh.
2. Tương tự, $\mathcal{A}_n(\mu) = \mu (I - \mathcal{K}_n)$, trong đó $K_n$ thay cho $K$. Các toán tử $\mathcal{K}_n$ là compact chung và hội tụ đến $\mathcal{K}$ tại mỗi điểm. Theo @thm:nyst-anselone, tồn tại $n_0$ và $C_0$ sao cho $\mathcal{A}_n(\mu)$ là một song ánh với $n \ge n_0$ và ánh xạ ngược có chuẩn không vượt quá $C_0$. Chuẩn của $\mathcal{A}_n(z) - \mathcal{A}_n(\mu)$ không vượt quá $|z - \mu|$. Với $r = \frac{1}{2C_0}$, chuỗi Neumann (@prop:cmap-neumann) cho khẳng định với $C = 2C_0$.
3. Nếu $s_n = 0$, thì $(z - K_n)v_n = 0$ và $\ell(v_n) = 1$. Vậy $v_n \ne 0$, và $z$ là một trị riêng. Ngược lại, cho $(z - K_n)v = 0$ với $v \ne 0$. Nếu $\ell(v) = 0$, thì $\mathcal{A}_n(z)(v, 0) = 0$, và đó là điều không thể xảy ra. Vậy ta có thể giả sử $\ell(v) = 1$. Khi đó $\mathcal{A}_n(z)(v, 0) = (0, 1)$, và $s_n = 0$. (Vậy không gian riêng có số chiều 1.)

   Với khẳng định thứ hai, ta tính $\mathcal{A}_n(z)(u, \mu - z) = (zu - K_n u + (\mu - z)u , \, 1) = (Ku - K_n u , \, 1)$. Lấy $\mathcal{A}_n(z)(v_n, s_n) = (0, 1)$ trừ đi đẳng thức này:
$$ \mathcal{A}_n(z) \big( v_n - u , \; s_n - (\mu - z) \big) = (K_n u - Ku , \; 0) . $$
Vậy $|s_n(z) - (\mu - z)|$ và $\lVert v_n - u \rVert$ không vượt quá $C \varepsilon_n$ với $\varepsilon_n = \lVert K_n u - Ku \rVert$.
4. Hàm $s_n$ chỉnh hình với $|z - \mu| < r$, vì ánh xạ ngược của $\mathcal{A}_n(z)$ là một chuỗi lũy thừa của $z$ ở lân cận mỗi điểm. Lấy $n$ đủ lớn để $C\varepsilon_n < r$, và lấy $C\varepsilon_n < \rho < r$. Trên đường tròn $|z - \mu| = \rho$, ta có $|s_n(z) - (\mu - z)| < |\mu - z|$. Theo định lý Rouché (@thm:argp-rouche), $s_n$ có cùng số không điểm trong hình tròn như $\mu - z$, và số đó là một. Điều này đúng với mỗi $\rho$ như vậy. Vậy $K_n$ có đúng một trị riêng $\mu_n$ với $|\mu_n - \mu| < r$, và $|\mu_n - \mu| \le C\varepsilon_n$. Vectơ riêng $v_n$ với $\ell(v_n) = 1$ thỏa mãn $\lVert v_n - u \rVert \le C\varepsilon_n$.
5. Nhân này đối xứng, nên $u = \sin \frac{\pi x}{2}$ không thuộc miền giá trị của $\mu - K$, vì miền giá trị này trực giao với $u$. Theo phần 3 của @exr:nyst-bounded-inverses, trị riêng của $K_n$ là $\mu_n = \frac{h^2}{4 \sin^2 (\pi h / 4)}$. Vậy $\mu_n - \mu = \frac{h^2}{12} + O(h^4)$. Với $n = 4$, 8, 16 và 32, chương trình cho $.410533$, $.406589$, $.405610$ và $.405366$, còn $\mu = .405285$. Hàm $y \mapsto \min(x, y) u(y)$ bị gãy tại $y = x$, nhưng mỗi mảnh của hàm này đều trơn. Tại một nút $x$, chỗ gãy cũng là một nút. Vậy sai số của công thức cầu phương là $O(h^2)$, và định lý cho đúng lũy thừa của $h$.
:::

::: solution exr:nyst-two-discs
Trong lời giải này, $C$ là một số không phụ thuộc vào $\delta$, $N$, $f$ và $\varepsilon$. Số này có thể khác nhau ở mỗi chỗ.

1. *Phương trình.* Lôgarit $\lambda(x) = \log \frac{|x - c_1|}{|x - c_2|}$ điều hòa trong $\Omega'$ và tiến đến 0 ở vô cùng. Thế vị $D\varphi$ là tổng của các thế vị $D_1 \varphi$ và $D_2 \varphi$ của hai đường tròn. Trên $\Gamma_1$ chỉ thế vị thứ nhất có bước nhảy. Vậy các giá trị lấy từ $\Omega'$ là $(K + \frac12)\varphi$ trên cả hai đường tròn, và phương trình là
$$ \big( K + \tfrac12 \big) \varphi + \int_\Gamma \varphi \, ds + m(\varphi) \lambda = f , \qquad m(\varphi) = \int_{\Gamma_1} \varphi \, ds - \int_{\Gamma_2} \varphi \, ds . $$
Phương trình này có dạng $\varphi - K'\varphi = 2f$ với một toán tử compact $K'$. Theo @thm:fred-alternative, ta phải chỉ ra rằng từ $f = 0$ suy ra $\varphi = 0$.

   Cho $f = 0$. Khi đó $u$ bị chặn và điều hòa trong $\Omega'$ với giá trị biên 0. Theo chứng minh của tính duy nhất trong @thm:layr-exterior, $u = 0$. Thông lượng của $u$ qua một đường cong bao quanh hình tròn thứ nhất bằng 0. Thông lượng của một thế vị lớp kép qua một đường cong kín không cắt $\Gamma$ bằng 0: với một đường cong bao quanh đường tròn, điều này suy ra từ @eq:layr-double-decay trên các đường tròn lớn. Thông lượng của $\lambda$ là $2\pi$. Vậy $m(\varphi) = 0$. Giới hạn của $u$ ở vô cùng cho $\int_\Gamma \varphi \, ds = 0$. Vậy cả hai tích phân $\int_{\Gamma_i} \varphi \, ds$ bằng 0, và $D_1 \varphi + D_2 \varphi = 0$ trong $\Omega'$.

   Đặt $w = D_1 \varphi$ ở ngoài hình tròn đóng thứ nhất và $w = -D_2 \varphi$ ở ngoài hình tròn đóng thứ hai. Trên phần chung $\Omega'$, hai định nghĩa này trùng nhau. Vì hai hình tròn đóng không có điểm chung, $w$ điều hòa trong toàn mặt phẳng. Hàm này tiến đến 0 ở vô cùng, nên $w = 0$ theo nguyên lý cực đại (@thm:harm-maximum) trên các hình tròn lớn. Do đó $D_1 \varphi = 0$ ở ngoài hình tròn thứ nhất. Theo @sec:layr-double, các giá trị của $D_1 \varphi$ trên đường tròn khi lấy từ phía ngoài là $\frac12 (\varphi - \overline{\varphi}_1)$, trong đó $\overline{\varphi}_1$ là giá trị trung bình của $\varphi$ trên $\Gamma_1$. Giá trị trung bình này bằng 0, nên $\varphi = 0$ trên $\Gamma_1$, và tương tự trên $\Gamma_2$.
2. *Các nhân.* Trên một đường tròn, nhân của $K$ là hằng số $-\frac{1}{4\pi}$. Cho $x = c_1 + e^{it}$ và $y = c_2 + e^{i\tau}$, viết dưới dạng số phức, và đặt $\xi(t) = x - c_2 = -(2 + \delta) + e^{it}$. Pháp tuyến tại $y$ là $e^{i\tau}$, nên nhân giữa hai đường tròn là
$$ \frac{1}{2\pi} \operatorname{Re} \frac{e^{i\tau}}{\xi(t) - e^{i\tau}} = \frac{1}{4\pi} \Big( \frac{e^{i\tau}}{\xi(t) - e^{i\tau}} + \frac{e^{-i\tau}}{\xi(-t) - e^{-i\tau}} \Big) . $$
Với $t$ thực, ta có $|\xi(\pm t)| \ge 1 + \delta$. Vế phải chỉnh hình theo $\tau$ với $|\operatorname{Im} \tau| < \log(1 + \delta)$, và khi $t = 0$ có một cực điểm ở đúng khoảng cách này. Ta lấy một nửa độ rộng này, để có một cận:
$$ a = \tfrac12 \log(1 + \delta) \ge \tfrac\delta3 , \qquad q = e^a = \sqrt{1 + \delta} . $$
Với $t$ thực và $|\operatorname{Im} \tau| < a$, các mẫu số ít nhất là $1 + \delta - q = q(q - 1)$, và các tử số không vượt quá $q$. Với $\tau$ thực và $|\operatorname{Im} t| < a$, ta có $|\xi(\pm t)| \ge 2 + \delta - q$, và các mẫu số lại ít nhất là $1 + \delta - q$. Vậy nhân không vượt quá $\frac{1}{2\pi (q - 1)} \le \frac C\delta$, vì $q - 1 = \frac{\delta}{q + 1} \ge .4 \delta$. Hàm $\lambda$ trên $\Gamma_1$ là $-\frac12 \big( \operatorname{Log}(-\xi(t)) + \operatorname{Log}(-\xi(-t)) \big)$. Trong dải, $-\xi(\pm t)$ có phần thực ít nhất là $2 + \delta - q \ge 1$, nên $\lambda$ chỉnh hình ở đó với một cận $C$. Đường tròn $\Gamma_2$ cũng như vậy, do tính đối xứng. Vậy toàn bộ nhân $\kappa$ của $K'$ chỉnh hình theo mỗi biến trong dải có nửa độ rộng $a$, với $|\kappa| \le \frac C\delta$ khi biến kia là thực.
3. *Số nút.* Ta theo @cor:nyst-closed-curve và ghi lại sự phụ thuộc vào $\delta$. Trước hết, $\lVert \varphi \rVert \le 2 \Lambda F$. Phương trình $\varphi = 2f + K'\varphi$ thác triển $\varphi$ lên dải, với $|\varphi| \le 2F + \frac{C}{\delta} \cdot 2 \Lambda F \le \frac{C \Lambda F}{\delta}$. Đặt $\eta = \frac{1}{e^{aN} - 1}$. Theo @eq:nyst-periodic-bound trên mỗi đường tròn,
$$ \lVert K'_N \varphi - K'\varphi \rVert \le \frac{C \Lambda F}{\delta^2} \, \eta , \qquad \lVert (K'_N - K') K'_N \rVert \le \frac{C}{\delta^2} \, \eta . $$
Với cận thứ hai, ta dùng @eq:nyst-defect, trong đó công thức cầu phương được áp dụng cho $\tau \mapsto \kappa(t, \tau) \kappa(\tau, s)$. Ta cũng có $\lVert K'_N \rVert \le \frac C\delta$. Nếu $\frac{C\Lambda}{\delta^2} \eta \le \frac12$, thì @eq:nyst-anselone-inverse cho $\lVert (I - K'_N)^{-1} \rVert \le 2 \big( 1 + \frac{C\Lambda}{\delta} \big) \le \frac{C\Lambda}{\delta}$, và
$$ \lVert \varphi_N - \varphi \rVert \le \frac{C \Lambda^2 F}{\delta^3} \, \eta . $$
Với $0 < \varepsilon \le 1$, đại lượng này không vượt quá $\varepsilon F$, và điều kiện trên được thỏa mãn, nếu $e^{aN} - 1 \ge \frac{C \Lambda^2}{\delta^3 \varepsilon}$. Vậy chỉ cần
$$ N \ge \frac3\delta \log \Big( 1 + \frac{C \Lambda^2}{\delta^3 \varepsilon} \Big) . $$
Nếu $\Lambda$ tăng nhiều nhất như một lũy thừa của $\frac1\delta$, thì $N$ tỉ lệ với $\frac1\delta \log \frac{1}{\delta \varepsilon}$. Ta chưa chứng minh một cận nào cho $\Lambda$. Chương trình cho các chuẩn 4.7, 5.8, 10.6 và 23.5 của các ma trận nghịch đảo với $\delta = 1$, $.3$, $.1$ và $.03$.
4. *Chương trình.* Để kiểm tra, ta lấy hàm đã biết $u = 2 + \frac{x_1 - c_1}{|x - c_1|^2} - \frac{3 x_2}{|x - c_2|^2} + \lambda(x)$, trong đó $x_1 - c_1$ ở tử số chỉ tọa độ thứ nhất của $x - c_1$. Hàm này cho $f$, và $\max |\varphi|$ vào khoảng 6. Bảng thứ nhất cho sai số lớn nhất của $\varphi$ tại các nút với $\delta = .1$. Nghiệm với 1024 nút trên mỗi đường tròn được dùng thay cho $\varphi$.

| $N$ trên mỗi đường tròn | 16 | 32 | 64 | 128 | 256 |
| --- | --- | --- | --- | --- | --- |
| sai số của $\varphi$, $\delta = .1$ | $2.2$ | $.54$ | $.016$ | $3.1 \cdot 10^{-5}$ | $1.4 \cdot 10^{-10}$ |

Từ 128 đến 256 nút, sai số giảm như $e^{-.0963 N}$. Độ rộng đầy đủ của dải là $\log 1.1 = .0953$. Với $\delta = .01$, các sai số lớn hơn 2 cho đến $N = 256$, và bằng $.16$ với $N = 512$. Đây là tác động của hệ số $\frac1\delta$ trong số nút của phần 3. Bảng thứ hai cho sai số của $u$ tại $(0, 2)$.

| $N$ | $\delta = 1$ | $\delta = .3$ | $\delta = .1$ | $\delta = .03$ | $\delta = .01$ |
| --- | --- | --- | --- | --- | --- |
| 16 | $3.3 \cdot 10^{-6}$ | $1.2 \cdot 10^{-4}$ | $2.0 \cdot 10^{-4}$ | $9.8 \cdot 10^{-6}$ | $1.2 \cdot 10^{-4}$ |
| 32 | $4.9 \cdot 10^{-13}$ | $1.7 \cdot 10^{-7}$ | $3.5 \cdot 10^{-6}$ | $1.2 \cdot 10^{-5}$ | $1.7 \cdot 10^{-5}$ |
| 64 | $< 10^{-13}$ | $1.0 \cdot 10^{-11}$ | $2.2 \cdot 10^{-8}$ | $1.2 \cdot 10^{-7}$ | $2.0 \cdot 10^{-7}$ |
| 128 | $< 10^{-13}$ | $< 10^{-13}$ | $8.4 \cdot 10^{-12}$ | $6.2 \cdot 10^{-10}$ | $1.5 \cdot 10^{-9}$ |

Với $\delta = .01$ và $N = 128$, mật độ hoàn toàn sai ở gần khe, vậy mà $u(0, 2)$ có chín chữ số đúng. Các sai số lớn của $\varphi$ tập trung ở gần khe, và ở đó chúng triệt tiêu nhau trong tích phân đối với một điểm ở xa. Chứng minh của ta không giải thích điều này. Ví dụ cho thấy sai số của mật độ không phải lúc nào cũng là thước đo đúng cho câu trả lời.

   Với $\delta$ nhỏ, các bước bằng nhau lãng phí phần lớn số nút. Mật độ chỉ thay đổi nhanh ở gần khe, trên một độ dài trở nên nhỏ cùng với $\delta$. Ta lấy các cung con ngắn dần về phía khe, mỗi cung con với một công thức Gauss, như trong @sec:nyst-logarithm. Nếu mỗi cung con mới dài bằng một nửa cung con trước nó, thì số cung con chỉ tăng như $\log \frac1\delta$. Ta cũng có thể đổi ẩn hàm: một tổng với các điện tích tại các điểm ảnh gương của hai đường tròn chứa phần khó của nghiệm.
:::

::: solution exr:nyst-fast-ellipse
1. Ta xét một điện tích $q$ tại $z_0 + s$ với $|s| \le R$ như trong chứng minh của bổ đề. Các số hạng của khai triển đa cực với $k > p$ có đạo hàm $q \sum_{k > p} s^k (z - z_0)^{-k-1}$. Vì $|z - z_0| \ge cR$, giá trị tuyệt đối của đạo hàm này không vượt quá
$$ |q| \sum_{k > p} \frac{R^k}{(cR)^{k+1}} = \frac{|q| \, c^{-p-1}}{(c - 1) R} . $$
Các hệ số Taylor của $m(z)$ có giá trị tuyệt đối không vượt quá $\frac{|q|}{l (cR)^l}$. Vậy đạo hàm của các số hạng với $l > p$ có giá trị tuyệt đối không vượt quá
$$ \sum_{l > p} \frac{|q| \, R^{l-1}}{(cR)^l} = \frac{|q| \, c^{-p}}{(c - 1)R} . $$
Tổng của hai cận không vượt quá $\frac{2|q| c^{-p}}{(c-1)R}$. Ta cộng lại theo các điện tích. Trong phương pháp, mỗi điện tích tác động qua nhiều nhất một phép dời từ đa cực sang địa phương, trong một hình vuông có bán kính ít nhất bằng bán kính của các hình vuông nhỏ nhất. Các phép dời tâm loại thứ ba là những đẳng thức giữa các đa thức, nên giữ nguyên các đạo hàm. Như trong chứng minh của @thm:nyst-cost, tổng các sai số không vượt quá $\frac{2A c^{-p}}{(c - 1) R}$. Ở đây không có lôgarit nhiều giá trị, nên các điện tích có thể là số phức.
2. Hàm `apply` của @sec:nyst-multipole cho các tích. Một lần chạy trên máy thử của ta với $N = 10000$, $p = 30$, ngưỡng sai số $10^{-12}$ và hình vuông có một đỉnh $(-2.1, -2.1)$ và cạnh $4.2$ cần 7 bước GMRES với mỗi $L$. Với $L = 8$, mỗi tích có $582\,568$ cặp trực tiếp và 6100 phép dời từ đa cực sang địa phương, và toàn bộ việc giải mất $.57$ giây. Với $L = 4$, việc này mất $3.8$ giây. Sai số là $6 \cdot 10^{-15}$ tại $(.5, .3)$ và $4 \cdot 10^{-14}$ tại $(1.9, 0)$.
3. Với $p = 20$ và các giá trị của $L$ mà ta đã thử, các sai số nằm giữa $1 \cdot 10^{-12}$ và $6 \cdot 10^{-12}$ tại $(.5, .3)$, và giữa $2 \cdot 10^{-11}$ và $5 \cdot 10^{-11}$ tại $(1.9, 0)$. Trong cận này, $c^{-20} = 5.7 \cdot 10^{-6}$ và $c^{-30} = 1.4 \cdot 10^{-8}$. Vậy cận này quá lớn: nó gấp sai số thật đến nhiều lũy thừa của mười. Cận giả sử rằng mọi điện tích nằm ở góc xấu nhất của hình vuông chứa chúng và mọi sai số có cùng dấu. Để được 14 chữ số đúng, $p = 30$ là đủ trong ví dụ này.
:::

::: solution exr:nyst-lean-unit
Đặt $x = 1 - ab$. Khi đó $\lVert x \rVert < 1$, và $1 - x = ab$ khả nghịch theo chuỗi Neumann. Tương tự, $ba$ khả nghịch. Từ khẳng định thứ nhất, ta có $a \, (b (ab)^{-1}) = 1$, và từ khẳng định thứ hai, $((ba)^{-1} b) \, a = 1$. Một phần tử có nghịch đảo trái và nghịch đảo phải thì khả nghịch.

```lean
import Mathlib.Analysis.Normed.Ring.Units

theorem isUnit_of_two_products {R : Type*} [NormedRing R] [CompleteSpace R]
    {a b : R} (h1 : ‖a * b - 1‖ < 1) (h2 : ‖b * a - 1‖ < 1) : IsUnit a := by
  have hab : IsUnit (a * b) := by
    have h := isUnit_one_sub_of_norm_lt_one (x := 1 - a * b)
      (by rwa [norm_sub_rev])
    rwa [sub_sub_cancel] at h
  have hba : IsUnit (b * a) := by
    have h := isUnit_one_sub_of_norm_lt_one (x := 1 - b * a)
      (by rwa [norm_sub_rev])
    rwa [sub_sub_cancel] at h
  obtain ⟨u, hu⟩ := hab
  obtain ⟨v, hv⟩ := hba
  have hr : a * (b * ↑u⁻¹) = 1 := by
    rw [← mul_assoc, ← hu, Units.mul_inv]
  have hl : (↑v⁻¹ * b) * a = 1 := by
    rw [mul_assoc, ← hv, Units.inv_mul]
  have hc : (↑v⁻¹ * b : R) = b * ↑u⁻¹ := left_inv_eq_right_inv hl hr
  exact ⟨⟨a, b * ↑u⁻¹, hr, hc ▸ hl⟩, rfl⟩
```

Bây giờ lấy $a = I - K_n$ và $b = I + LK_n$. Theo @eq:nyst-left-inverse, $ba - I = -L(K_n - K)K_n$. Với tích kia, ta dùng $L = I + KL$, nên $LK_n = K_n + KLK_n$ và
$$ ab - I = LK_n - K_n - K_n L K_n = -(K_n - K) L K_n = -(K_n - K) K_n - (K_n - K) K L K_n . $$
Theo @lem:nyst-product, các chuẩn của $(K_n - K)K_n$ và $(K_n - K)K$ tiến đến 0, và $\lVert K_n \rVert$ bị chặn. Vậy cả hai tích ở gần $I$ với $n$ đủ lớn, và khẳng định của bài tập này chứng minh rằng $I - K_n$ khả nghịch. Chứng minh của @thm:nyst-anselone dùng định lý luân phiên Fredholm thay cho tích thứ hai. Khi đó chỉ một điều kiện $\delta_n < 1$ là đủ, và ta không cần một cận nào cho $(K_n - K)K$.
:::
