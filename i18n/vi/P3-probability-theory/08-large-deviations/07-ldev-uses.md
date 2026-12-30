---
title: Biến cố hiếm trong thực tế
source: content/P3-probability-theory/08-large-deviations/07-ldev-uses.md
source_hash: "37767ddf"
translator: agent
reviewed_by: ""
---

Độ lệch lớn trả lời các câu hỏi thực tế. Một mô phỏng biến cố hiếm cần bao nhiêu lần chạy? Bao nhiêu vốn thì giữ cho một công ty bảo hiểm an toàn? Bao nhiêu quan sát thì phân biệt được hai giả thuyết? Mục này đưa ra một câu trả lời cho mỗi câu hỏi, với hàm tốc độ là công cụ chung.

## Lấy mẫu theo trọng số

Hãy xem lại bảng ở cuối @sec:ldev-tilting. Ước lượng nghiêng có sai số tương đối vài phần trăm với $10^4$ lần chạy, cho $n = 100$ và cho $n = 1000$, trong khi $p$ giảm đi $10^8$ lần. Mệnh đề tiếp theo giải thích điều này. Nó chặn phương sai của một giá trị ghi lại bằng hàm tốc độ. Viết $W = e^{-\theta S_n + n\Lambda(\theta)}$ như trong phần 3 của @prop:ldev-tilted-mean, sao cho $\mathbb{E}_\theta[W \mathbf{1}_A] = \mathbb{P}(A)$ với mỗi biến cố $A$ xác định bởi $X_1, \ldots, X_n$.

::: proposition prop:ldev-importance (Sai số của ước lượng nghiêng)
Cho $\Lambda$ hữu hạn gần $\theta \ge 0$, cho $x = \Lambda'(\theta)$, cho $A = \{S_n \ge nx\}$ và cho $p = \mathbb{P}(A) > 0$. Giá trị ghi lại $R = W \mathbf{1}_A$ dưới $\mathbb{P}_\theta$ có kỳ vọng $p$ và
$$ \frac{\operatorname{Var}_\theta(R)}{p^2} \le \frac{e^{-n I(x)}}{p} - 1 . $$ {#eq:ldev-importance}
Trung bình của $N$ giá trị ghi lại độc lập có độ lệch chuẩn tương đối $\sqrt{\operatorname{Var}_\theta(R)/N}/p$.
:::

::: proof
Theo phần 2 của @prop:ldev-tilted-mean, $\mathbb{P}_\theta$ có hàm mật độ $1/W$ đối với $\mathbb{P}$. Vậy $\mathbb{E}_\theta[R^2] = \mathbb{E}_\theta[W \cdot W \mathbf{1}_A] = \mathbb{E}[W \mathbf{1}_A]$. Trên $A$, $-\theta S_n \le -\theta n x$, nên $W \le e^{-n(\theta x - \Lambda(\theta))} = e^{-nI(x)}$, vì $\theta$ đạt cận trên đúng trong @eq:ldev-rate khi $\Lambda'(\theta) = x$. Vậy $\mathbb{E}_\theta[R^2] \le e^{-nI(x)} \mathbb{P}(A) = e^{-nI(x)} p$, và $\operatorname{Var}_\theta(R) = \mathbb{E}_\theta[R^2] - p^2$. Khẳng định cuối cùng là phương sai của trung bình các biến độc lập cùng phân phối.
:::

::: lean prop:ldev-importance
:::

Với ước lượng thông thường, một giá trị ghi lại là $\mathbf{1}_A$ dưới $\mathbb{P}$, và tỉ số là $(1 - p)/p$. Tỉ số này tăng như $e^{nI(x)}$. Với giá trị ghi lại nghiêng, cận dưới của @eq:ldev-coin-bounds cho $e^{-nI(x)}/p \le n + 1$ với đồng xu khi $nx$ là một số nguyên. Vậy tỉ số tăng không nhanh hơn $n$, chứ không theo cấp mũ. Với $N = 10^4$ và $x = 0.6$, @eq:ldev-importance cho:

| $n$ | $e^{-nI(x)}/p$ | cận của sai số nghiêng | quan sát | sai số thông thường |
| --- | --- | --- | --- | --- |
| $100$ | $4.694$ | $0.0192$ | $0.015$ | $0.058$ |
| $500$ | $9.49$ | $0.0291$ | $0.022$ | $4.7$ |
| $1000$ | $13.19$ | $0.0349$ | $0.026$ | $856$ |

Sai số thông thường là $\sqrt{(1 - p)/(Np)}$. Các sai số quan sát là các ước lượng của chương trình Go, và chúng nằm dưới cận. @fig:ldev-importance vẽ hai sai số cho $n$ từ $10$ đến $1000$.

::: figure fig:ldev-importance {fig=p3-ldev-importance width=1.0 panels=2}
Lấy mẫu theo trọng số cho $\mathbb{P}(S_n \ge 0.6n)$ với đồng xu cân đối, với $N = 10^4$ lần chạy. (a) Sai số tương đối trên thang lôgarit: Monte Carlo thông thường (nét đứt, từ công thức $\sqrt{(1-p)/(Np)}$), cận của @eq:ldev-importance (nét liền), và các sai số ước lượng của các lần chạy nghiêng (các chấm, hạt giống numpy $3$). (b) Các ước lượng nghiêng chia cho giá trị chính xác $p$ (các chấm), với dải $1 \pm 2b$ (tô bóng), trong đó $b$ là cận của sai số tương đối.
:::

Phép nghiêng với $\Lambda'(\theta) = x$ là phép nghiêng tốt nhất trên thang mũ. Với một phép nghiêng khác $\eta$, mômen bậc hai là $\mathbb{E}[W_\eta \mathbf{1}_A]$, với $W_\eta = e^{-\eta S_n + n\Lambda(\eta)}$. Trên cửa sổ $nx \le S_n < n(x + \delta)$ của @sec:ldev-cramer, $W_\eta$ xấp xỉ $e^{-n(\eta x - \Lambda(\eta))}$. Vậy mômen bậc hai giảm không nhanh hơn $e^{-n(I(x) + \eta x - \Lambda(\eta))}$. Vì $\theta$ là điểm cực đại duy nhất của $\eta x - \Lambda(\eta)$, số mũ này nhỏ hơn $2I(x)$, và phương sai tương đối tăng theo cấp mũ. @exr:ldev-tilted-sim kiểm tra điều này bằng mô phỏng. Ý tưởng tương tự xuất hiện trong @exr:sim-importance, ở đó phép nghiêng của một phân phối chuẩn là một phép tịnh tiến.

## Sự phá sản của một công ty bảo hiểm

Một công ty bảo hiểm bắt đầu với vốn $u$. Phí bảo hiểm được thu với mức $c$ trên một đơn vị thời gian. Các khoản bồi thường đến tại các thời điểm của một quá trình Poisson với cường độ $\lambda$, và các độ lớn $Y_1, Y_2, \ldots$ độc lập cùng phân phối, dương, và độc lập với các thời điểm đến. Vốn tại thời điểm $t$ là
$$ U(t) = u + ct - \sum_{j \le N(t)} Y_j , $$
trong đó $N(t)$ là số khoản bồi thường tính đến thời điểm $t$. Phá sản là biến cố $U(t) < 0$ với một $t$ nào đó, và $\psi(u)$ là xác suất của nó. Đây là mô hình Cramér-Lundberg [@lundberg1903].

Hình (a) của @fig:ldev-ruin cho thấy các quỹ đạo với các khoản bồi thường có phân phối $\operatorname{Exp}(1)$, $\lambda = 1$ và $c = 1.2$. Phí bảo hiểm vượt khoản bồi thường trung bình trên một đơn vị thời gian $20\%$. Phần lớn các quỹ đạo trôi lên trên. Một vài quỹ đạo rơi xuống dưới $0$ sớm, trước khi độ trôi kịp giúp.

::: figure fig:ldev-ruin {fig=p3-ldev-ruin width=1.0 panels=2}
Mô hình Cramér-Lundberg với các khoản bồi thường $\operatorname{Exp}(1)$, $\lambda = 1$ và $c = 1.2$. (a) Mười quỹ đạo của vốn $U(t)$ từ $u = 5$ (hạt giống numpy $11$); các quỹ đạo đạt vốn âm được vẽ bằng màu thứ hai và dừng tại đó, ở một chấm. (b) Xác suất phá sản $\psi(u)$ trên thang lôgarit: mô phỏng (các chấm, từ các cực đại của $20\,000$ bước ngẫu nhiên gồm $2000$ bước, hạt giống numpy $12$), giá trị chính xác $\frac{\lambda}{c} e^{-Ru}$ (nét liền) và cận Lundberg $e^{-Ru}$ (nét đứt), với $R = \frac16$.
:::

Vốn chỉ giảm tại các khoản bồi thường, nên phá sản chỉ có thể xảy ra tại một khoản bồi thường. Cho $T_j$ là thời gian giữa khoản bồi thường $j - 1$ và khoản bồi thường $j$, nên các $T_j$ độc lập cùng phân phối $\operatorname{Exp}(\lambda)$. Ngay sau khoản bồi thường thứ $k$, vốn là $u - (Z_1 + \cdots + Z_k)$ với $Z_j = Y_j - cT_j$. Vậy phá sản là biến cố bước ngẫu nhiên với các bước $Z_j$ có lúc vượt lên trên $u$. Khi $c/\lambda > \mathbb{E}[Y_1]$, các bước có kỳ vọng âm, và đây là một độ lệch lớn của bước ngẫu nhiên.

::: proposition prop:ldev-lundberg (Bất đẳng thức Lundberg)
Trong mô hình Cramér-Lundberg, cho $R > 0$ thỏa mãn
$$ \lambda \big( \mathbb{E}[e^{R Y_1}] - 1 \big) = cR . $$ {#eq:ldev-lundberg}
Khi đó $\psi(u) \le e^{-Ru}$ với mỗi $u \ge 0$.
:::

::: proof
Các bước $Z_j$ độc lập cùng phân phối, và
$$ \mathbb{E}[e^{RZ_1}] = \mathbb{E}[e^{RY_1}] \, \mathbb{E}[e^{-RcT_1}] = \mathbb{E}[e^{RY_1}] \frac{\lambda}{\lambda + cR} = 1 $$
theo @eq:ldev-lundberg. Cho $\psi_k(u)$ là xác suất để bước ngẫu nhiên vượt lên trên $u$ trong $k$ bước đầu tiên của nó. Ta chứng minh $\psi_k(u) \le e^{-Ru}$ với mọi $u$ bằng quy nạp theo $k$. Với $k = 0$, $\psi_0 = 0$. Sau bước đầu tiên, bước ngẫu nhiên $Z_2, Z_2 + Z_3, \ldots$ độc lập với $Z_1$ và có cùng phân phối với cả bước ngẫu nhiên ban đầu. Vậy
$$ \psi_{k+1}(u) = \mathbb{P}(Z_1 > u) + \mathbb{E}\big[ \psi_k(u - Z_1) \mathbf{1}\{Z_1 \le u\} \big] . $$
Trên $\{Z_1 > u\}$, $1 \le e^{-R(u - Z_1)}$. Trên $\{Z_1 \le u\}$, $\psi_k(u - Z_1) \le e^{-R(u - Z_1)}$ theo giả thiết quy nạp. Vậy $\psi_{k+1}(u) \le \mathbb{E}[e^{-R(u - Z_1)}] = e^{-Ru}$. Các biến cố tăng theo $k$, nên $\psi(u) = \lim_k \psi_k(u) \le e^{-Ru}$ theo tính liên tục của $\mathbb{P}$.
:::

::: lean prop:ldev-lundberg
:::

Phương trình @eq:ldev-lundberg nói rằng $\Lambda_Z(R) = 0$, trong đó $\Lambda_Z$ là hàm sinh tích lũy của một bước. Nó lồi với $\Lambda_Z(0) = 0$ và $\Lambda_Z'(0) = \mathbb{E}[Z_1] < 0$, nên nó có nhiều nhất một nghiệm dương. Với các khoản bồi thường $\operatorname{Exp}(1)$, $\mathbb{E}[e^{RY_1}] = 1/(1 - R)$, và phương trình trở thành $\lambda/(1 - R) = c$, tức là $R = 1 - \lambda/c$. Với $c = 1.2$ ta được $R = \frac16$. Với các khoản bồi thường có phân phối mũ, giá trị chính xác là $\psi(u) = \frac{\lambda}{c} e^{-Ru}$ [@feller1971], nên cận chỉ sai lệch một thừa số hằng $\frac{\lambda}{c}$. Hàm Go `Ruined` mô phỏng bước ngẫu nhiên với hạt giống $7$:

| $u$ | mô phỏng | chính xác | cận Lundberg |
| --- | --- | --- | --- |
| $0$ | $0.8304$ | $0.8333$ | $1$ |
| $5$ | $0.3615$ | $0.3622$ | $0.4346$ |
| $10$ | $0.1575$ | $0.1574$ | $0.1889$ |
| $20$ | $0.0289$ | $0.0297$ | $0.0357$ |

Mô phỏng dừng một quỹ đạo khi vốn của nó vượt quá $u + 150$, vì từ đó xác suất phá sản nhỏ hơn $e^{-25}$. Để có $\psi(u) \le 10^{-3}$, cận đòi hỏi vốn $u \ge 6 \log 1000 = 41.4$ lần khoản bồi thường trung bình. Chương 10 chứng minh lại bất đẳng thức Lundberg bằng một martingale và định lý dừng tùy chọn.

## Phân biệt hai đồng xu

Một đồng xu có xác suất ra mặt ngửa là $0.5$ hoặc $0.6$, và ta quan sát $n$ lần tung. Kiểm định tỉ số hợp lý chọn $0.6$ khi hàm hợp lý dưới $0.6$ ít nhất bằng hàm hợp lý dưới $0.5$. Cho $\mu_0 = (0.5, 0.5)$ và $\mu_1 = (0.4, 0.6)$ là hai phân phối trên $\{\text{sấp}, \text{ngửa}\}$. Dưới $\mu_0$, lôgarit của tỉ số hợp lý là $S_n = \sum_i X_i$ với $X_i = \log(\mu_1(\xi_i)/\mu_0(\xi_i))$, trong đó $\xi_i$ là kết quả của lần tung thứ $i$. Hàm sinh tích lũy của $X_1$ dưới $\mu_0$ là
$$ \Lambda(t) = \log \sum_a \mu_0(a)^{1 - t} \mu_1(a)^t . $$
Sai lầm dưới $\mu_0$ là $\{S_n \ge 0\}$. Kỳ vọng của mỗi số hạng là $\mathbb{E}_0[X_1] = -H(\mu_0 \mid \mu_1) < 0$, nên đây là một độ lệch lớn. Theo cận Chernoff và @thm:ldev-cramer, xác suất của nó là $e^{-nC + o(n)}$, trong đó
$$ C = I(0) = -\min_{0 \le t \le 1} \log \sum_a \mu_0(a)^{1 - t} \mu_1(a)^t . $$ {#eq:ldev-chernoff-information}
Số $C$ là thông tin Chernoff của hai phân phối [@chernoff1952]. Sai lầm dưới $\mu_1$ có cùng số mũ, vì tổng trong @eq:ldev-chernoff-information đối xứng khi đổi chỗ $\mu_0$ với $\mu_1$ và $t$ với $1 - t$. Cực tiểu nằm trong $[0, 1]$ vì $\Lambda(0) = \Lambda(1) = 0$ và $\Lambda$ lồi. Hàm Go `ChernoffInformation` cho $C = 0.005077$ tại $t = 0.4983$. Vậy cả hai sai lầm đều không quá $e^{-0.005077 n}$, và $n = 908$ lần tung làm cho cả hai không quá $1\%$. Tập P5 về lý thuyết thông tin đi xa hơn theo hướng này.

::: check chk:ldev-uses
1. Trong @prop:ldev-importance, cận của sai số tương đối của trung bình nghiêng với $n = 100$ và $N = 10^6$ lần chạy là bao nhiêu?
2. Tìm $R$ trong @eq:ldev-lundberg cho các khoản bồi thường có độ lớn cố định $1$, với $\lambda = 1$ và $c = 2$, chính xác đến ba chữ số.
3. Vì sao $C$ không quá $H(\mu_0 \mid \mu_1)$ và không quá $H(\mu_1 \mid \mu_0)$?
:::

## Entropy tương đối trong thống kê {#sec:ldev-link-p2 link=P2}

Trong P2, entropy tương đối là [[kullback-leibler-divergence|độ phân kỳ Kullback-Leibler]]. [[maximum-likelihood-estimator|Ước lượng hợp lý cực đại]] cực đại hóa $\frac1n \sum_i \log p_\vartheta(X_i)$, và theo luật mạnh đại lượng này tiến tới $-H(\mu \mid p_\vartheta) - h(\mu)$ khi dữ liệu có phân phối $\mu$. Vậy ước lượng này tìm phân phối của mô hình gần $\mu$ nhất theo entropy tương đối. Khi tập tham số hữu hạn và $\mu = p_{\vartheta_0}$, một tham số sai chỉ thắng khi có một độ lệch lớn, và @eq:ldev-chernoff-information chặn xác suất của nó. Một ước lượng như vậy là một [[consistent-estimator|ước lượng vững]], và xác suất sai của nó giảm theo cấp mũ. [[neyman-pearson-lemma|Bổ đề Neyman-Pearson]] nói rằng kiểm định tỉ số hợp lý của mục này là kiểm định tốt nhất trong các kiểm định cùng kích thước, và [[likelihood-ratio-test|kiểm định tỉ số hợp lý]] của P2 mở rộng nó cho các giả thuyết hợp.
