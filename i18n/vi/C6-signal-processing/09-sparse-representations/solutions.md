---
title: "Lời giải"
source: content/C6-signal-processing/09-sparse-representations/solutions.md
source_hash: "f685de85"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sprs-opening
1. $\lVert x \rVert_0 = 2$, và $\sigma_1(x) = 3$: ta giữ thành phần $-4$.
2. Sai số chỉ phụ thuộc vào độ lớn của các thành phần, và một hoán vị không thay đổi chúng.
3. $\frac{6}{2 \sqrt k} \le \frac12$ đúng khi $\sqrt k \ge 6$, nên $36$ số hạng là đủ.
:::

::: answer chk:sprs-approximation
1. Cho $f = 1$ trên $[0, \frac12)$ và $0$ trên $[\frac12, 1)$. Số hạng hằng có hệ số $\frac12$, và $\psi_{0,0}$ có hệ số $\frac12$. Mọi hệ số khác là $0$, vì $f$ là hằng trên các khoảng của chúng.
2. Vế phải của @eq:sprs-fourier-jump là $0$. Vậy $K \lVert f - f_K \rVert^2 \to 0$, và sai số giảm nhanh hơn $K^{-1/2}$.
3. Bước nhảy giữa hai đầu, từ $3$ tại $t = 1$ xuống $0$ tại $t = 0$, có độ cao $3$.
:::

::: answer chk:sprs-denoising
1. Vectơ hằng có giá trị bằng trung bình của $y$.
2. Một lượng $\lambda$, về phía $0$.
3. Ước lượng của $\sigma$ lớn gấp mười lần, nên $\lambda = 18.5$. Kết quả cũng được nhân với $10$.
4. Các bước nhảy cho một vài hệ số lớn ở mức mịn nhất. Bình phương của chúng đi vào độ lệch chuẩn và có thể làm cho nó quá lớn. Trung vị chỉ đếm xem có bao nhiêu hệ số lớn.
:::

::: answer chk:sprs-dictionary
1. $\mu = 1$, vì $|\langle a, -a \rangle| = 1$, và spark là $2$.
2. Spark chỉ bảo đảm tính duy nhất khi có ít hơn $\frac{m+1}{2}$ thành phần khác không. Với ba vectơ trong mặt phẳng, từng đôi không cùng phương, spark là $3$. Một vectơ $y$ không cùng phương với vectơ nào trong số đó có ba biểu diễn với $2$ thành phần khác không.
3. $\frac12(1 + 10) = 5.5$, nên đến $k = 5$.
4. Không. Cận Welch là $\sqrt{\frac{90}{10 \cdot 99}} = 0.302$.
:::

::: answer chk:sprs-uncertainty
1. Khi đó $\mu = 1$, và định lý nói rằng $pq \ge 1$, điều này đúng với mọi $y \ne 0$. Vectơ chung có $p = q = 1$.
2. Ít nhất $25$, vì $\mu = \frac1{10}$ và $4p \ge 100$.
3. Đẳng thức $\sum_j |\beta_j|^2 = \lVert y \rVert^2$ ở cuối @eq:sprs-uncertainty-step.
:::

::: answer chk:sprs-hardness
1. Có $\frac{N(N-1)}{2}$ tập gồm hai cột, nên số các tập tăng khoảng $4$ lần.
2. $x = (\frac12, \frac12, \frac12, \frac12)$, vì mỗi phần tử nằm trong hai bộ ba.
3. Cộng $3q$ phương trình. Mỗi cột có ba số một, nên $3 \sum_j x_j = 3q$ và $\sum_j x_j = q$.
:::

::: answer chk:sprs-greedy
1. Các thành phần có độ lớn lớn nhất. Phần dư mất một hệ số trong mỗi bước, nên sau $n$ bước ta có một xấp xỉ tốt nhất với $n$ số hạng.
2. Nó là $0$, vì hình chiếu lên $\mathbb{K}^m$ chính là $y$.
3. $\frac12(1 + 20) = 10.5$, nên nhiều nhất $10$.
:::

::: answer chk:sprs-basis-pursuit
1. Biểu diễn duy nhất, $x = A^* y$.
2. Cho mọi vectơ có giá $S$ và có cùng các dấu như $x$. Độ lớn của các thành phần không quan trọng.
3. Giả sử $A_S h = 0$ với $h \ne 0$, và mở rộng $h$ bằng các số không. Với $|t|$ nhỏ, các thành phần $x_j + t h_j$ với $j \in S$ có cùng dấu với các $x_j$. Vậy $\lVert x + th \rVert_1 = \lVert x \rVert_1 + t \sum_{j \in S} \operatorname{sign}(x_j) h_j$. Với $t > 0$ hoặc với $t < 0$, số này không vượt quá $\lVert x \rVert_1$, và $A(x + th) = Ax$. Vậy $x$ không phải là nghiệm duy nhất.
:::

::: answer chk:sprs-learning
1. Không có điều kiện này, ta có thể nhân $D$ với một số và chia $X$ cho số đó. Ngoài ra, lựa chọn tham lam so sánh các số $|\langle d_j, r \rangle|$, và điều này chỉ có nghĩa với các cột có độ dài bằng nhau.
2. $D$ có các cột $\frac{y_i}{\lVert y_i \rVert}$, và $X$ là ma trận đường chéo với các phần tử $\lVert y_i \rVert$. Sai số là $0$.
3. Bước 1. Phương pháp tham lam không nhất thiết tìm ra mã tốt nhất với $k$ thành phần khác không, nên một mã mới có thể kém hơn mã cũ.
:::

::: answer chk:sprs-link-d12
1. Ma trận có các hàng $(1,0,0)$, $(1,0,0)$, $(1,1,0)$, $(0,1,1)$, $(0,1,1)$, $(0,0,1)$. Vectơ là $\mathbf{1} \in \mathbb{R}^6$ và số là $k = 2$. Câu trả lời là có, với $x = (1, 0, 1)$.
2. Số $k = q$ tăng theo đầu vào. Với $k$ cố định, một chương trình có thể kiểm tra mọi tập gồm nhiều nhất $k$ cột, và có nhiều nhất $(N+1)^k$ tập như vậy.
3. Tích vô hướng lớn nhất là $\frac13$, nên $\mu = \frac13$ và $\frac12(1 + 3) = 2$. Các định lý chỉ áp dụng được cho $k = 1$.
:::

## Lời giải

::: solution exr:sprs-two-entries
Giữ các thành phần có độ lớn lớn nhất: $(5, 0, 0, 3, 0)$. Sai số là $\sqrt{1 + 4} = \sqrt5 = 2.236$. Chuẩn 1 là $11$, và cận là $\frac{11}{2\sqrt2} = 3.889$.
:::

::: solution exr:sprs-soft
$S_1(c) = (2, 0, -1, 0.2)$. Tại $u = c$ giá trị là $\lVert c \rVert_1 = 6.7$. Tại kết quả nó là $\frac12(1 + 0.25 + 1 + 1) + 3.2 = 4.825$. Vậy nó giảm $1.875$.
:::

::: solution exr:sprs-three-vectors
Mỗi tích vô hướng là $\cos 120^\circ = -\frac12$, nên $\mu = \frac12$. Đây là cận Welch với $m = 2$, $N = 3$. Không có hai vectơ nào cùng phương, và cả ba phụ thuộc tuyến tính (tổng của chúng là $0$). Vậy spark là $3$, và $1 + \frac1\mu = 3$ cũng là một đẳng thức.
:::

::: solution exr:sprs-equality
Sai số là $\sqrt{k a^2} = a \sqrt k$, và cận là $\frac{2ka}{2\sqrt k} = a \sqrt k$.

Bây giờ giả sử có dấu bằng với một $x \ne 0$ nào đó. Khi đó trong chứng minh của @thm:sprs-stechkin ta có $\alpha = \beta > 0$, và mỗi $c_j > 0$ với $j > k$ bằng trung bình $\frac\alpha k$ của $c_1, \dots, c_k$. Có một $j$ như vậy, nên $c_k \ge c_{k+1} = \frac\alpha k$, và không số nào trong $c_1, \dots, c_k$ có thể lớn hơn trung bình của chúng. Vậy mọi thành phần khác không có cùng độ lớn $a$. Cuối cùng, $\beta = \alpha = ka$ cho đúng $k$ thành phần khác không sau $k$ thành phần đầu. Vậy dấu bằng chỉ xảy ra với các $x$ này và với $x = 0$.
:::

::: solution exr:sprs-vandermonde
Ba cột với $t_i, t_j, t_l$ khác nhau từng đôi lập thành một ma trận Vandermonde có định thức $(t_j - t_i)(t_l - t_i)(t_l - t_j) \ne 0$ (@prop:itp-vandermonde-det). Vậy ba cột bất kỳ độc lập tuyến tính, còn bốn vectơ trong $\mathbb{R}^3$ thì phụ thuộc tuyến tính. Spark là $4$. Với các cột $(1, t_j, \dots, t_j^{m-1})$ và $N > m$, cùng lập luận ấy cho $m + 1$, giá trị lớn nhất có thể.
:::

::: solution exr:sprs-sum
Từ $(p - q)^2 \ge 0$ ta có $(p + q)^2 \ge 4pq \ge \frac{4}{\mu^2}$. Lấy căn bậc hai. Cả hai là đẳng thức khi và chỉ khi $p = q = \frac1\mu$. Nếu $p + q = \frac2\mu$, chuỗi bất đẳng thức này cho $p = q$ và $pq = \frac1{\mu^2}$. Răng lược là một ví dụ.
:::

::: solution exr:sprs-two-steps
Các tích vô hướng của $y$ với các cột là $2, 1, 4$ và $\frac13(4 + 1 + 8) = \frac{13}{3}$. Số cuối là lớn nhất, nên $x^{(1)} = (0, 0, 0, \frac{13}3)$ và
$$ r_1 = (2, 1, 4) - \tfrac{13}{9} (2, 1, 2) = \tfrac19 (-8, -4, 10) . $$
Tích vô hướng lớn nhất của $r_1$ ứng với $a_3$. Bài toán bình phương tối thiểu với $a_3$ và $a_4$ có nghiệm chính xác $y = 2 a_3 + 3 a_4$. Vậy $r_2 = 0$ và $x^{(2)} = (0, 0, 2, 3)$.
:::

::: solution exr:sprs-lp
Ẩn là $(u, v) \in \mathbb{R}^{2N}$, vectơ chi phí là $(1, \dots, 1)$, ma trận là $(A \ -A)$ và vế phải là $y$.

Với một $(u, v)$ chấp nhận được, vectơ $x = u - v$ thỏa mãn $Ax = y$ và $|x_j| \le u_j + v_j$, nên $\lVert x \rVert_1$ không vượt quá chi phí. Đảo lại, với $Ax = y$ cho $u_j = \max(x_j, 0)$ và $v_j = \max(-x_j, 0)$. Cặp này chấp nhận được với chi phí $\lVert x \rVert_1$. Vậy hai bài toán có cùng giá trị nhỏ nhất. Nếu $(u, v)$ là một nghiệm, thì $\lVert u - v \rVert_1$ không vượt quá giá trị nhỏ nhất, nên $u - v$ là nghiệm của theo đuổi cơ sở. Nếu $x$ là nghiệm của theo đuổi cơ sở, cặp ở trên là nghiệm của quy hoạch tuyến tính.

Nếu một quy hoạch tuyến tính ở dạng chuẩn có nghiệm, thì nó có một nghiệm là nghiệm cơ sở chấp nhận được. Theo @prop:lpsx-bfs-extreme, các cột của $(A \ -A)$ ứng với các thành phần dương của nghiệm đó độc lập tuyến tính, nên có nhiều nhất $m$ cột như vậy, và $x = u - v$ có nhiều nhất $m$ thành phần khác không.
:::

::: solution exr:sprs-risk-limit
Theo chứng minh của @thm:sprs-oracle, $R(\theta) = \mathbb{E}(w - b_\theta(w))^2$, trong đó $b_\theta(w)$ là $\theta + w$ được cắt tại $\pm\lambda$. Với mỗi $w$ cố định và mọi $\theta \ge \lambda - w$ ta có $b_\theta(w) = \lambda$. Ngoài ra $(w - b_\theta(w))^2 \le (|w| + \lambda)^2$, và vế phải có trung bình hữu hạn. Theo định lý hội tụ bị trội, $R(\theta) \to \mathbb{E}(w - \lambda)^2 = 1 + \lambda^2$. Vậy không thể cải thiện cận @eq:sprs-risk-large. Với $N = 1024$, rủi ro tại $\theta = 8$ đã khớp với giới hạn $14.8629$ đến bốn chữ số thập phân.
:::

::: solution exr:sprs-symmetry
Cho $P$ là một ma trận hoán vị các cột và đổi dấu một số cột. Khi đó $P P^{\mathsf T} = I$, nên $(DP)(P^{\mathsf T}X) = DX$. Các cột của $DP$ có chuẩn $1$, và các cột của $P^{\mathsf T} X$ có cùng số phần tử khác không như các cột của $X$. Vậy $(DP, P^{\mathsf T} X)$ là một nghiệm. Có $2^N N!$ ma trận $P$ như vậy. Hai ma trận trong số đó cho cùng một $DP$ chỉ khi hai cột của $D$ bằng nhau hoặc đối nhau. Với $N = 8$, số này là $256 \cdot 40320 = 10\,321\,920$.
:::

::: solution exr:sprs-welch
Cho $G = A^* A$. Đây là ma trận Hermite có các trị riêng không âm, và hạng của nó nhiều nhất là $m$. Cho $\lambda_1, \dots, \lambda_m \ge 0$ là các trị riêng của nó, bỏ đi $N - m$ số không. Vết của $G$ là tổng của các số $\langle a_i, a_i \rangle = 1$, nên $\sum_l \lambda_l = N$. Vết của $G^2$ là $\sum_l \lambda_l^2$, và nó cũng là $\sum_{i,j} |\langle a_i, a_j \rangle|^2$. Theo bất đẳng thức Cauchy-Schwarz
$$ N^2 = \Big( \sum_{l=1}^{m} \lambda_l \Big)^2 \le m \sum_{l=1}^{m} \lambda_l^2 = m \sum_{i,j} |\langle a_i, a_j \rangle|^2 \le m \big( N + N(N-1) \mu^2 \big) . $$
Giải theo $\mu^2$, ta được $\mu^2 \ge \frac{N^2/m - N}{N(N-1)} = \frac{N - m}{m(N-1)}$.

Dấu bằng xảy ra khi và chỉ khi cả hai bước là đẳng thức. Bước thứ hai là đẳng thức khi và chỉ khi mọi tích vô hướng với $i \ne j$ có độ lớn $\mu$. Bước thứ nhất là đẳng thức khi và chỉ khi mọi $\lambda_l$ bằng nhau, tức là $\lambda_l = \frac Nm$. Ma trận $AA^*$ có cùng các trị riêng khác không như $G$ và có cỡ $m \times m$. Vậy điều này có nghĩa là $AA^* = \frac Nm I$.
:::

::: solution exr:sprs-largest-noise
Với $s \ge t > 0$ ta có $1 \le \frac st$, nên
$$ \mathbb{P}(w > t) = \frac{1}{\sqrt{2\pi}} \int_t^\infty e^{-s^2/2} \, ds \le \frac{1}{t\sqrt{2\pi}} \int_t^\infty s e^{-s^2/2} \, ds = \frac{1}{t \sqrt{2\pi}} e^{-t^2/2} . $$
Với $t = \sqrt{2 \log N}$ ta có $e^{-t^2/2} = \frac1N$. Theo cận hợp (@thm:union-bound), áp dụng cho $2N$ biến cố $w_i > t$ và $-w_i > t$,
$$ \mathbb{P}\big( \max_i |w_i| > t \big) \le 2N \cdot \frac{1}{\sqrt{2 \log N} \sqrt{2\pi}} \cdot \frac1N = \frac{1}{\sqrt{\pi \log N}} . $$
:::

::: solution exr:sprs-certificate
Cho $Az = y$. Vì $|\langle a_j, \nu \rangle| \le 1$ với mọi $j$,
$$ \langle \nu, y \rangle = \sum_j z_j \langle a_j, \nu \rangle \le \sum_j |z_j| |\langle a_j, \nu \rangle| \le \lVert z \rVert_1 . $$
Với $z = x$ chỉ các chỉ số $j \in S$ đóng góp, và $x_j \langle a_j, \nu \rangle = x_j \operatorname{sign}(x_j) = |x_j|$. Vậy $\langle \nu, y \rangle = \lVert x \rVert_1$, và $x$ là một nghiệm.

Cho $z$ là một nghiệm bất kỳ. Khi đó mọi bước ở trên là đẳng thức với $z$. Nếu $z_j \ne 0$ với một $j \notin S$ nào đó, thì bước cuối là bất đẳng thức ngặt, vì $|\langle a_j, \nu \rangle| < 1$. Vậy $z$ có giá trong $S$, và $A_S z_S = y = A_S x_S$. Các cột của $A_S$ độc lập tuyến tính, nên $z = x$.

Với ví dụ, lấy các cột $a_1 = (1, 0)$, $a_2 = (0, 1)$, $a_3 = (0, -1)$ và $x = (1, 1, 0)$. Vectơ $\nu = (1, 1)$ có các tích vô hướng $1, 1, -1$. Với $y = (1, 1) = a_1 + a_2 = a_1 - a_3$, các vectơ $(1, 1, 0)$ và $(1, 0, -1)$ đều là nghiệm, với chuẩn 1 bằng $2$.
:::

::: solution exr:sprs-greedy-fails
1. Các tích vô hướng của $y = (1, 1, 0)$ với các cột là $1, 1, \frac43, -\frac13$, nên lựa chọn đầu tiên là $a_3$. Khi đó $r_1 = y - \frac49(2, 2, 1) = \frac19(1, 1, -4)$, với các tích vô hướng $\frac19, \frac19, 0, \frac{7}{27}$. Lựa chọn thứ hai là $a_4$. Phần dư $r_2$ trực giao với $a_3$ và $a_4$, nên nó là một bội của $(-2, 5, -6)$, và lựa chọn thứ ba là $a_2$. Ba cột này độc lập tuyến tính, và $y = \frac35 a_2 + \frac65 a_3 + \frac35 a_4$. Vậy phương pháp trả về $(0, \frac35, \frac65, \frac35)$ với ba thành phần khác không. Nó không tìm ra $(1, 1, 0, 0)$.
2. Ta cần $\nu_1 = \nu_2 = 1$. Khi đó $\langle a_3, \nu \rangle = \frac13(4 + \nu_3)$ và $\langle a_4, \nu \rangle = \frac13(-1 - 2\nu_3)$. Với $\nu_3 = -\frac32$ các số này là $\frac56$ và $\frac23$. Vậy $\nu = (1, 1, -\frac32)$ là một chứng chỉ đối ngẫu, và theo @prop:sprs-dual-certificate, theo đuổi cơ sở trả về $(1, 1, 0, 0)$. Chuẩn 1 của nó là $2$, còn chuẩn 1 của kết quả tham lam là $\frac{12}5$.
:::

::: solution exr:sprs-exact-recovery
Cho $\rho = \max_{j \notin S} \lVert A_S^+ a_j \rVert_1 < 1$.

1. Cho $r \ne 0$ là một phần dư nằm trong bao tuyến tính của các cột của $A_S$. Ma trận $A_S A_S^+$ là phép chiếu trực giao lên bao tuyến tính này, nên $r = (A_S A_S^+)^* r = (A_S^+)^* A_S^* r$. Với $j \notin S$ suy ra $\langle a_j, r \rangle = \langle A_S^+ a_j, A_S^* r \rangle$, nên
$$ |\langle a_j, r \rangle| \le \lVert A_S^+ a_j \rVert_1 \max_{i \in S} |\langle a_i, r \rangle| \le \rho \max_{i \in S} |\langle a_i, r \rangle| . $$
Giá trị lớn nhất này dương, vì $r \ne 0$ nằm trong bao tuyến tính. Vậy phương pháp chọn một chỉ số của $S$, và phần dư tiếp theo lại nằm trong bao tuyến tính. Các chỉ số được chọn khác nhau. Vì các cột của $A_S$ độc lập tuyến tính, $y$ chỉ có một biểu diễn có giá trong $S$, và cả $|S|$ thành phần của $x_S$ khác không. Vậy phần dư khác $0$ trước khi mọi chỉ số của $S$ được chọn, và sau $|S|$ bước kết quả là $x$.
2. Cho $Az = Ax$ và $z \ne x$. Khi đó $z_j \ne 0$ với một $j \notin S$ nào đó, vì các cột của $A_S$ độc lập tuyến tính. Ta có $x_S = A_S^+ A z = \sum_j z_j A_S^+ a_j$. Với $j \in S$, vectơ $A_S^+ a_j$ là một vectơ đơn vị của cơ sở chính tắc với chuẩn 1 bằng $1$, và với $j \notin S$ chuẩn 1 của nó không vượt quá $\rho < 1$. Vậy $\lVert x \rVert_1 \le \sum_j |z_j| \lVert A_S^+ a_j \rVert_1 < \lVert z \rVert_1$.
3. Cho $k = |S|$ và $A_S^* A_S = I + H$. Đường chéo của $H$ bằng $0$ và các phần tử khác của nó có độ lớn không vượt quá $\mu$. Vậy $\lVert Hc \rVert_1 \le (k-1)\mu \lVert c \rVert_1$, và $\lVert (I + H) c \rVert_1 \ge (1 - (k-1)\mu) \lVert c \rVert_1$. Ở đây $(k-1)\mu < 1$, nên $I + H$ khả nghịch và các cột của $A_S$ độc lập tuyến tính. Với $j \notin S$, $\lVert A_S^* a_j \rVert_1 \le k\mu$, nên
$$ \lVert A_S^+ a_j \rVert_1 = \lVert (I + H)^{-1} A_S^* a_j \rVert_1 \le \frac{k\mu}{1 - (k-1)\mu} . $$
Số này nhỏ hơn $1$ khi và chỉ khi $(2k-1)\mu < 1$.
:::

::: solution exr:sprs-donoho-elad
1. Cho $Az = Ax$, $h = z - x \ne 0$, và cho $S$ là một tập gồm $k$ chỉ số chứa $\operatorname{supp} x$. Như trong chứng minh của @lem:sprs-null-vector, $|h_i| \le \sum_{j \ne i} |g_{ij}| |h_j|$. Ta cộng theo $i \in S$ và đổi thứ tự các tổng. Một chỉ số $j \in S$ nhận thừa số $\sum_{i \in S, i \ne j} |g_{ij}| \le M(k-1)$, và $j \notin S$ nhận thừa số $\sum_{i \in S} |g_{ij}| \le M(k)$. Cho $s = \sum_{j \in S} |h_j|$ và $t = \sum_{j \notin S} |h_j|$. Khi đó
$$ s \le M(k-1) s + M(k) t , \quad \text{nên} \quad (1 - M(k-1)) s \le M(k) t . $$
Theo giả thiết $M(k) < 1 - M(k-1)$. Nếu $t = 0$ thì $s = 0$ và $h = 0$, điều này đã bị loại trừ. Vậy $t > 0$ và $s < t$. Như trong @eq:sprs-bp-step, $\lVert z \rVert_1 \ge \lVert x \rVert_1 + t - s > \lVert x \rVert_1$.
2. Mỗi số $|g_{ij}|$ không vượt quá $\mu$, nên $M(k) + M(k-1) \le (2k-1)\mu$. Số này nhỏ hơn $1$ với $k < \frac12(1 + \frac1\mu)$. Cùng lập luận ấy với $k = \lVert x \rVert_0$ cho định lý.
3. Điều kiện này là $M(k) < \frac12$. Vì $M(k-1) \le M(k)$, tổng $M(k) + M(k-1)$ nhỏ hơn $1$.
:::

::: solution exr:sprs-compute
Phép thử `TestRecovery` trong `examples/C6/sparse/sparse_test.go` chạy thí nghiệm này, và với `SPARSE_ALL=1` nó in ra mọi tỉ lệ. Bảng cho biết mỗi phương pháp tìm được bao nhiêu trong số $50$ vectơ.

| $k$ | tham lam, độ lớn từ $1$ đến $2$ | theo đuổi cơ sở, độ lớn từ $1$ đến $2$ | tham lam, độ lớn giảm dần | theo đuổi cơ sở, độ lớn giảm dần |
| --- | --- | --- | --- | --- |
| $9$ | $50$ | $50$ | $50$ | $50$ |
| $12$ | $49$ | $50$ | $50$ | $50$ |
| $15$ | $46$ | $50$ | $50$ | $50$ |
| $17$ | $33$ | $50$ | $50$ | $50$ |
| $18$ | $34$ | $50$ | $50$ | $49$ |
| $19$ | $22$ | $50$ | $50$ | $49$ |
| $20$ | $23$ | $50$ | $50$ | $46$ |
| $21$ | $17$ | $47$ | $50$ | $43$ |
| $22$ | $8$ | $45$ | $50$ | $41$ |
| $23$ | $5$ | $43$ | $50$ | $38$ |
| $24$ | $5$ | $32$ | $50$ | $29$ |
| $25$ | $0$ | $26$ | $50$ | $31$ |
| $26$ | $1$ | $23$ | $50$ | $24$ |
| $28$ | $0$ | $10$ | $50$ | $13$ |
| $30$ | $0$ | $5$ | $50$ | $12$ |

Với các độ lớn từ $1$ đến $2$, cả hai phương pháp tìm được mọi vectơ đến $k = 9$. Tỉ lệ của phương pháp tham lam xuống dưới một nửa tại $k = 19$, và của theo đuổi cơ sở tại $k = 26$.

Với các độ lớn $1, \frac45, (\frac45)^2, \dots$ thứ tự bị đảo ngược. Phương pháp tham lam tìm được mọi vectơ đến $k = 30$, còn theo đuổi cơ sở xuống dưới một nửa tại $k = 26$. Thành phần lớn nhất nổi bật trong mỗi bước, nên lựa chọn tham lam là dễ. Theo đuổi cơ sở chỉ phụ thuộc vào giá và các dấu của $x$, không phụ thuộc vào các độ lớn (xem @prop:sprs-dual-certificate).
:::

::: solution exr:sprs-lean
Mathlib có bất đẳng thức này cho các tổng hữu hạn trên một tập dưới tên `sq_sum_le_card_mul_sum_sq`.

```lean
import Mathlib

example (n : ℕ) (x : Fin n → ℝ) :
    (∑ i, x i) ^ 2 ≤ n * ∑ i, x i ^ 2 := by
  simpa using sq_sum_le_card_mul_sum_sq (s := Finset.univ) (f := x)
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.

Đây là bất đẳng thức Cauchy-Schwarz với một vectơ gồm các số một. Ta dùng nó trong @eq:sprs-uncertainty-step cho $q$ số $|\beta_j|$, và trong chứng minh của cận Welch cho $m$ trị riêng.
:::
