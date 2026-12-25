---
title: Tích phân trên $\mathbb{H}^2$
source: content/P6-stochastic-calculus/02-ito-integral/03-itoi-l2.md
source_hash: "5ffc5831"
translator: agent
reviewed_by: ""
---

Cố định $M \in \mathbb{H}^2$. Phép đẳng cự @eq:itoi-elementary-isometry nói rằng $H \mapsto H \cdot M$ bảo toàn một chuẩn, nên nó mở rộng được ra bao đóng của các quá trình sơ cấp. Mục này xác định bao đóng đó và đặc trưng phép mở rộng bằng các biến phân bậc hai chéo.

Cho $\mathcal{P}$ là σ-đại số lũy tiến trên $[0, \infty) \times \Omega$, và cho $\mu_M(A) = \mathbb{E} \int_0^\infty \mathbf{1}_A(s, \cdot) \, d\langle M \rangle_s$ với $A \in \mathcal{P}$. Tích phân bên trong là một biến ngẫu nhiên, vì nó là giới hạn khi $t \to \infty$ của quá trình thích nghi $\int_0^t \mathbf{1}_A \, d\langle M \rangle$ của @prop:qvs-continuous-progressive, phần 2. $L^2(M)$ là không gian các quá trình đo được lũy tiến $H$ với
$$ \lVert H \rVert_{L^2(M)}^2 = \mathbb{E} \int_0^\infty H_s^2 \, d\langle M \rangle_s < \infty , $$ {#eq:itoi-l2-norm}
trong đó hai quá trình được đồng nhất khi chúng bằng nhau $\mu_M$-hầu khắp nơi. Vậy $L^2(M) = L^2([0, \infty) \times \Omega, \mathcal{P}, \mu_M)$, một không gian Hilbert theo @thm:lsp-riesz-fischer. Mỗi quá trình sơ cấp thuộc $L^2(M)$, vì $|H| \le C$ cho $\lVert H \rVert_{L^2(M)}^2 \le C^2 \mathbb{E} \langle M \rangle_\infty$. Với $M = B$ dừng tại thời điểm $T$, độ đo $\mu_M$ là $ds \otimes \mathbb{P}$ trên $[0, T] \times \Omega$.

::: lemma lem:itoi-dense (Các quá trình sơ cấp trù mật)
Các quá trình sơ cấp trù mật trong $L^2(M)$.
:::

::: proof
Các quá trình sơ cấp lập thành một không gian con, nên theo @thm:hilb-decomposition chỉ cần chứng minh rằng phần bù trực giao của nó là $\{0\}$. Cho $K \in L^2(M)$ với $\mathbb{E} \int_0^\infty K_s H_s \, d\langle M \rangle_s = 0$ với mọi quá trình sơ cấp $H$. Theo bất đẳng thức Cauchy-Schwarz cho độ đo $d\langle M \rangle$ rồi theo $\omega$,
$$ \mathbb{E} \int_0^\infty |K_s| \, d\langle M \rangle_s \le \lVert K \rVert_{L^2(M)} \, (\mathbb{E} \langle M \rangle_\infty)^{1/2} < \infty . $$
Vậy $X_t = \int_0^t K_s \, d\langle M \rangle_s$ là một quá trình thích nghi liên tục có biến phân hữu hạn (@prop:qvs-continuous-progressive, phần 2), với $X_0 = 0$ và $\mathbb{E} \sup_t |X_t| < \infty$. Với $s < t$ và $A \in \mathcal{F}_s$, quá trình $H = \mathbf{1}_A \mathbf{1}_{(s, t]}$ là sơ cấp, và giả thiết cho $\mathbb{E}[\mathbf{1}_A (X_t - X_s)] = 0$. Vậy $X$ là một martingale, và @thm:qvs-fv-constant cho $X = 0$. Khi đó, với hầu hết $\omega$, độ đo có dấu $K \, d\langle M \rangle$ triệt tiêu trên mọi khoảng $(s, t]$ có đầu mút hữu tỉ, do đó trên mọi tập Borel theo @thm:salg-pi-lambda. Áp dụng cho $\{K > 0\}$ và cho $\{K < 0\}$, điều này cho $\int_0^\infty |K_s| \, d\langle M \rangle_s = 0$, nên $K = 0$ trong $L^2(M)$.
:::

Bây giờ ta có thể định nghĩa phép mở rộng là giới hạn của $H^n \cdot M$ với các quá trình sơ cấp $H^n \to H$. Một đặc trưng bằng các biến phân bậc hai chéo có ích hơn, vì nó xác định tích phân mà không cần chọn $H^n$, và nó chứng minh mỗi quy tắc của Mục 2.4 trong hai dòng.

::: theorem thm:itoi-integral (Tích phân Itô)
Cho $M \in \mathbb{H}^2$ và $H \in L^2(M)$. Có duy nhất một $H \cdot M \in \mathbb{H}^2$ sao cho với mọi $N \in \mathbb{H}^2$
$$ \langle H \cdot M, N \rangle_t = \int_0^t H_s \, d\langle M, N \rangle_s \quad (t \ge 0). $$ {#eq:itoi-characterization}
:::

Vế phải tồn tại: theo @thm:qvs-kunita-watanabe, $\int_0^\infty |H_s| \, d|\langle M, N \rangle|_s \le (\int_0^\infty H_s^2 \, d\langle M \rangle_s)^{1/2} \langle N \rangle_\infty^{1/2}$, và vế phải của bất đẳng thức này khả tích theo bất đẳng thức Cauchy-Schwarz.

::: proof
*Sự tồn tại.* Trên $\mathbb{H}^2$, đặt $\Phi(N) = \mathbb{E} \int_0^\infty H_s \, d\langle M, N \rangle_s$. Nó tuyến tính, vì biến phân bậc hai chéo là song tuyến tính, và cận ở trên cùng với bất đẳng thức Cauchy-Schwarz cho
$$ |\Phi(N)| \le \lVert H \rVert_{L^2(M)} \, (\mathbb{E} \langle N \rangle_\infty)^{1/2} \le \lVert H \rVert_{L^2(M)} \, \lVert N \rVert . $$
$\mathbb{H}^2$ là một không gian Hilbert với tích trong $\mathbb{E}[X_\infty N_\infty]$ (@thm:qvs-h2-complete), nên @thm:hilb-riesz-frechet cho một $X \in \mathbb{H}^2$ với
$$ \mathbb{E}[X_\infty N_\infty] = \mathbb{E} \int_0^\infty H_s \, d\langle M, N \rangle_s \quad (N \in \mathbb{H}^2). $$ {#eq:itoi-riesz}
Vì $X \in \mathbb{H}^2$, ta có $X_0 = 0$.

Với $N \in \mathbb{H}^2$ và một thời điểm dừng $T$, quá trình được dừng $N^T$ thuộc $\mathbb{H}^2$, và $\langle M, N^T \rangle = \langle M, N \rangle^T$. Thật vậy, các tổng tích của $M$ và $N^T$ trên một phân hoạch của $[0, t]$ trùng với các tổng tích của $M$ và $N$ trên $[0, t \wedge T]$, trừ số hạng của đoạn chứa $T$. Số hạng đó dần tới $0$ do tính liên tục của các quỹ đạo, và các tổng dần tới các biến phân bậc hai chéo (@prop:qvs-covariation-properties, phần 2).

Bây giờ cố định $N \in \mathbb{H}^2$ và một thời điểm dừng bị chặn $T \le n$. Theo @thm:ctm-optional-stopping, $X_T = \mathbb{E}[X_n \mid \mathcal{F}_T]$, và $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$ vì $X \in \mathbb{H}^2$, nên $X_T = \mathbb{E}[X_\infty \mid \mathcal{F}_T]$. Do $N_T \in L^2(\mathcal{F}_T)$, điều này và @eq:itoi-riesz cho $N^T$ dẫn đến
$$ \mathbb{E}[X_T N_T] = \mathbb{E}[X_\infty N_T] = \mathbb{E} \int_0^T H_s \, d\langle M, N \rangle_s . $$
Đặt $Z = X N - \int_0^{\cdot} H \, d\langle M, N \rangle$. Quá trình này liên tục và thích nghi, $Z_0 = 0$, $\sup_t |Z_t|$ khả tích theo bất đẳng thức Doob (@prop:ctm-doob), và $\mathbb{E} Z_T = 0$ với mọi thời điểm dừng bị chặn $T$. Với $s < t$ và $A \in \mathcal{F}_s$, thời điểm lấy $T = s$ trên $A$ và $T = t$ ngoài $A$ là một thời điểm dừng, và $\mathbb{E} Z_T = \mathbb{E} Z_t$ trở thành $\mathbb{E}[\mathbf{1}_A (Z_t - Z_s)] = 0$. Vậy $Z$ là một martingale. Vì $X N - \langle X, N \rangle$ là một martingale địa phương (@prop:qvs-covariation-properties, phần 1), hiệu $\langle X, N \rangle - \int H \, d\langle M, N \rangle$ là một martingale địa phương liên tục có biến phân hữu hạn với giá trị ban đầu $0$, và nó triệt tiêu theo @thm:qvs-fv-constant. Vậy $X$ thỏa mãn @eq:itoi-characterization.

*Tính duy nhất.* Nếu cả $X$ và $X'$ đều thỏa mãn đẳng thức đó, thì $\langle X - X', N \rangle = 0$ với mọi $N$. Với $N = X - X'$, ta được $\langle X - X' \rangle = 0$, và @prop:qvs-h2-bracket cho $\mathbb{E}(X_\infty - X'_\infty)^2 = 0$, nên $X = X'$.
:::

@fig:itoi-riesz minh họa ý nghĩa hình học của chứng minh. Quá trình $H \cdot M$ là điểm của $\mathbb{H}^2$ biểu diễn phiếm hàm $\Phi$, và các tích phân sơ cấp tiến gần đến nó.

::: figure fig:itoi-riesz {fig=p6-itoi-riesz width=0.6}
Mặt phẳng đại diện cho $\mathbb{H}^2$. Các đường thẳng là các tập mức $\Phi(N) = c$ của phiếm hàm $N \mapsto \mathbb{E} \int_0^\infty H \, d\langle M, N \rangle$. Mũi tên $H \cdot M$ vuông góc với chúng, và các tích phân $H^n \cdot M$ của các quá trình sơ cấp $H^n \to H$ tiến gần đến đầu mũi tên.
:::

::: corollary cor:itoi-isometry (Phép đẳng cự Itô)
Ánh xạ $H \mapsto H \cdot M$ là một phép đẳng cự tuyến tính từ $L^2(M)$ vào $\mathbb{H}^2$, và $\langle H \cdot M \rangle = \int_0^{\cdot} H_s^2 \, d\langle M \rangle_s$. Nói riêng,
$$ \mathbb{E} (H \cdot M)_\infty^2 = \mathbb{E} \int_0^\infty H_s^2 \, d\langle M \rangle_s . $$ {#eq:itoi-isometry}
Với một quá trình sơ cấp $H$, $H \cdot M$ là quá trình của @eq:itoi-elementary-integral. Nếu các quá trình sơ cấp $H^n$ dần tới $H$ trong $L^2(M)$, thì $\mathbb{E} \sup_t |(H^n \cdot M)_t - (H \cdot M)_t|^2 \to 0$.
:::

::: proof
Nếu $X = H \cdot M$ và $X' = H' \cdot M$, thì $aX + bX'$ thỏa mãn @eq:itoi-characterization với $aH + bH'$, nên tính tuyến tính suy ra từ tính duy nhất. Đặc trưng ấy với $N = M$ cho $\langle M, H \cdot M \rangle = \int H \, d\langle M \rangle$, và với $N = H \cdot M$ nó cho $\langle H \cdot M \rangle = \int H^2 \, d\langle M \rangle$, như trong chứng minh của @prop:itoi-elementary-isometry. Khi đó @prop:qvs-h2-bracket cho @eq:itoi-isometry. Với một quá trình sơ cấp $H$, quá trình của @eq:itoi-elementary-integral thuộc $\mathbb{H}^2$ và thỏa mãn @eq:itoi-characterization theo @prop:itoi-elementary-isometry, nên nó là $H \cdot M$. Khẳng định cuối suy ra từ phép đẳng cự cho $H^n - H$ và bất đẳng thức Doob $\mathbb{E} \sup_t Y_t^2 \le 4 \mathbb{E} Y_\infty^2$.
:::

Tích phân Itô còn được viết là $\int_0^t H_s \, dM_s = (H \cdot M)_t$. Tên **tích phân Itô** dùng cho quá trình này và các mở rộng của nó trong Mục 2.5, và @eq:itoi-isometry là **phép đẳng cự Itô**.

Với một $H$ thích nghi, liên tục và bị chặn, $|H| \le C$, phép xấp xỉ là tường minh, và các tổng trái lại xuất hiện. Đặt
$$ H^n = \sum_{k=0}^{n 2^n - 1} H_{k 2^{-n}} \mathbf{1}_{(k 2^{-n}, (k+1) 2^{-n}]} . $$
Mỗi $H^n$ là sơ cấp, $H^n_s \to H_s$ với mọi $s > 0$ do tính liên tục của $H$, và $|H^n - H| \le 2C$. Độ đo $\mu_M$ hữu hạn, với tổng khối lượng $\mathbb{E} \langle M \rangle_\infty$, và nó không đặt khối lượng nào lên $\{0\} \times \Omega$, vì $\langle M \rangle$ liên tục. Vậy $H^n \to H$ trong $L^2(M)$ theo định lý hội tụ bị trội (@thm:mct-dominated), và @cor:itoi-isometry cho
$$ \mathbb{E} \sup_t \Bigl| \sum_{k=0}^{n 2^n - 1} H_{k 2^{-n}} \bigl( M_{t \wedge (k+1) 2^{-n}} - M_{t \wedge k 2^{-n}} \bigr) - (H \cdot M)_t \Bigr|^2 \to 0 . $$
Vậy với $H$ như thế, tích phân là giới hạn trong $L^2$ của các tổng trái nhị phân. Mục 2.5 bỏ giả thiết $H$ bị chặn và điều kiện $M \in \mathbb{H}^2$, đổi lại ta chỉ có giới hạn theo xác suất.

::: example ex:itoi-bdb-square (Mômen bậc hai của $\int_0^1 B \, dB$)
Quá trình được dừng $B^1$ thuộc $\mathbb{H}^2$, với $\langle B^1 \rangle_t = t \wedge 1$. Quá trình $H = B$ liên tục và thích nghi, do đó đo được lũy tiến, và $\mathbb{E} \int_0^\infty B_s^2 \, d(s \wedge 1) = \int_0^1 s \, ds = 1/2$. Vậy $\int_0^1 B \, dB = (B \cdot B^1)_\infty$ tồn tại, và
$$ \mathbb{E} \Bigl( \int_0^1 B_s \, dB_s \Bigr)^2 = \int_0^1 \mathbb{E} B_s^2 \, ds = \frac12 . $$ {#eq:itoi-bdb-square}
Mục 2.5 cho thấy tích phân này bằng $(B_1^2 - 1)/2$, và quả thật $\mathbb{E}(B_1^2 - 1)^2/4 = (3 - 2 + 1)/4 = 1/2$. Với $200$ bước và $20000$ quỹ đạo, trung bình của bình phương các tổng trái là $0.4935$ với sai số chuẩn $0.0124$, và @fig:itoi-isometry vẽ biểu đồ tần suất của các tổng.
:::

::: figure fig:itoi-isometry {fig=p6-itoi-isometry width=0.95}
(a) Biểu đồ tần suất của $20000$ tổng trái cho $\int_0^1 B \, dB$ với $200$ bước, và mật độ của $(Z^2 - 1)/2$ với $Z \sim N(0, 1)$. (b) Trung bình chạy của bình phương các tổng theo số quỹ đạo, cùng giá trị $1/2$ của @eq:itoi-bdb-square.
:::

::: example ex:itoi-sign (Một hàm dưới dấu tích phân có bước nhảy)
Cho $H_s = \mathbf{1}_{\{B_s > 0\}}$. Quá trình này đo được lũy tiến, vì $B$ đo được lũy tiến và $\mathbf{1}_{(0, \infty)}$ là một hàm Borel, nhưng quỹ đạo của nó nhảy mỗi khi $B$ đi qua $0$, nên $H$ không liên tục và cũng không sơ cấp. Nó thuộc $L^2(B^1)$, vì $H^2 \le 1$, và @thm:itoi-integral định nghĩa $\int_0^1 H \, dB$. Phép đẳng cự cho
$$ \mathbb{E} \Bigl( \int_0^1 \mathbf{1}_{\{B_s > 0\}} \, dB_s \Bigr)^2 = \int_0^1 \mathbb{P}(B_s > 0) \, ds = \frac12 . $$
Tương tự, với $\operatorname{sgn}(0) = -1$ và một $T$ cố định, quá trình $Y = \operatorname{sgn}(B) \cdot B^T$ có móc $\langle Y \rangle_t = \int_0^{t \wedge T} \operatorname{sgn}(B_s)^2 \, ds = t \wedge T$, như với một chuyển động Brown dừng tại $T$. Vậy $Y^2 - t \wedge T$ là một martingale địa phương (@thm:qvs-bracket), và vì $Y \in \mathbb{H}^2$, áp dụng @prop:qvs-h2-bracket cho $Y^t$, ta được $\mathbb{E} Y_t^2 = t \wedge T$. Chương 4 cho thấy $Y$ là một chuyển động Brown dừng tại $T$, và Chương 9 liên hệ $Y$ với $|B|$ và thời gian địa phương của $B$ tại $0$.
:::

::: check chk:itoi-l2
1. Với những $p$ nào thì $H_s = s^{-p}$ thuộc $L^2(B^1)$?
2. Tính $\mathbb{E} (\int_0^2 B_s \, dB_s)^2$.
:::
