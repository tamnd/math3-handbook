---
title: Lời giải
source: content/C23-mathematical-biology/05-stochastic-epidemics/solutions.md
source_hash: "d80c7c40"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:epst-opening
1. Người đầu tiên gặp những người dễ nhiễm với tốc độ 2 và hồi phục với tốc độ 1. Trong hai thời gian mũ độc lập, thời gian có tốc độ 1 tới trước với xác suất $1/(1 + 2)$. Với thời gian cố định 1, đáp số là xác suất không có tiếp xúc nào trong một khoảng thời gian 1 với tốc độ 2, tức là $e^{-2} = 0.1353$.
2. $(0.5088 - 0.5)/0.005 = 1.76$.
3. Theo phần 3 của @thm:epst-threshold, một đợt bùng phát lớn có $T/n$ gần $z$. Nhưng một lần chạy lớn có độ phân tán khoảng 29 (@eq:epst-clt-variance với $\mu = 0$, một trường hợp mà chương này không chứng minh), nên trung bình của $4\,912$ lần chạy có sai số chuẩn khoảng $0.4$. Định lý không cho cận nào về độ chệch khi $n$ hữu hạn.
:::

::: answer chk:epst-sellke
1. Ta cần $0.25 (4.5 + I_5) \ge 1.60$, tức là $I_5 \ge 1.9$.
2. Hàm $A_k$ liên tục và không giảm, và $A_k(t_k) = A_{k-1}(t_k) = Q_{(k)}$. Các ngưỡng phân biệt, nên $A_k$ chỉ đạt tới $Q_{(k+1)} > Q_{(k)}$ sau $t_k$.
3. Quy tắc của @cor:epst-final-index so sánh $Q_{(k+1)}$ với $(\lambda/n) W_{k+m}$, và phép thay đổi giữ nguyên mỗi tích. Vậy $T'$ như nhau với mỗi kết cục, và hệ quả cho phân phối của $T$.
:::

::: answer chk:epst-exact-law
1. Ở đây $\theta_0 = \lambda$ và $\theta_1 = 0$, nên các dòng nói rằng $P_0/\varphi(\lambda) = 1$ và $P_0 + P_1 = 1$. Người đã nhiễm gặp người dễ nhiễm duy nhất với tốc độ $\lambda/1$. Khi biết $I$, không có tiếp xúc nào xảy ra với xác suất $e^{-\lambda I}$, và trung bình của nó là $\varphi(\lambda)$.
2. $Q_{(\ell+1)} = \infty > c W_{\ell+m}$, nên $k = \ell$ thuộc tập lấy cực tiểu. Chứng minh dùng định lý dừng tùy chọn cho các thời điểm dừng bị chặn, vì $M_k$ không bị chặn: thừa số $\varphi(\theta)^{-k}$ tăng.
3. Mọi ngưỡng và mọi thời gian lây nhiễm của cách dựng đều độc lập. $T_{\mathcal S}$ và $A_{\mathcal S}$ chỉ là hàm của các ngưỡng trong $\mathcal S$ và của các $I_j$.
:::

::: answer chk:epst-threshold
1. $q = 1/3$, nên xác suất là $1 - q^2 = 8/9$.
2. $n Q^n_{(j)} = \sum_{i \le j} E_i \, n/(n - i + 1)$, và mỗi thừa số $n/(n - i + 1)$ ít nhất bằng 1. Vậy nếu $\Gamma_{k+1} > \lambda W_{k+m}$, thì cũng có $n Q^n_{(k+1)} > \lambda W_{k+m}$. Do đó $T_n \le T_\infty$ với mỗi $n$ và mỗi kết cục: trên không gian này, dịch bệnh không bao giờ lớn hơn quá trình phân nhánh của nó.
3. Với $\varepsilon > z$, biến cố $T_n \le \varepsilon n$ chứa các đợt bùng phát lớn, và $|T_n/n - z| < \varepsilon$ chứa $T_n = 0$. Khi đó cả hai xác suất dần tới 1.
:::

::: answer chk:epst-final-size-clt
1. Cho $\varepsilon = R_0 - 1$. Theo @exr:sirm-near-one, $z \to 0$ và $\varepsilon/z \to 1/2$. Khi đó $1 - R_0 \rho = R_0 z - \varepsilon = z (R_0 - \varepsilon/z)$ có dáng điệu như $z/2$. Vậy $\sigma^2 \ge \rho z/(1 - R_0 \rho)^2$ có dáng điệu như $4/z \to \infty$. Nguyên nhân là thừa số $(1 - R_0 \rho)^{-2}$: hệ số góc $h'(z)$ tại nghiệm dần tới 0.
2. Quy tắc không dừng tại $T - 1$, nên $T$ ngưỡng nhỏ nhất đều nhiều nhất bằng $a_{T-1}$.
3. $\sigma^2 = (0.19653 \cdot 0.80347 + 4 \cdot 0.19653^2 \cdot 0.81347 \cdot 0.5)/0.60694^2 = 0.59924$, nên độ lệch chuẩn là $\sqrt{10\,000 \, \sigma^2} = 77.41$.
:::

::: answer chk:epst-kurtz
1. $d = 1$, $E_n = \{0, \dots, n\}$, $L = \{1, -1\}$, $\beta_1(x) = \lambda x (1 - x)$, $\beta_{-1}(x) = x$ và $b(x) = \lambda x (1 - x) - x$.
2. Bổ đề cần một tập trạng thái hữu hạn, và cận của nó dùng tốc độ lớn nhất trên tập này. Tập $E_n$ có thể vô hạn, và các cận cho các tốc độ cùng hằng số Lipschitz chỉ đúng trên $K$.
3. Với $\Delta_n(0) = 0$ và $\Lambda_n = 0$, cận cho $E \sup \Delta_n^2$ giảm đi 100 lần. Vì $E \sup \Delta_n \le (E \sup \Delta_n^2)^{1/2}$, cận cho $E \sup \Delta_n$ giảm đi 10 lần.
:::

::: answer chk:epst-sis
1. Với $n = 2$, tổng bằng $1 + \lambda/4$. Từ 1, một ca nhiễm tới với tốc độ $\lambda/2$ và một ca hồi phục với tốc độ 1. Từ 2, xích trở về 1 sau một thời gian trung bình $1/2$. Vậy $E_1 = 1/(1 + \lambda/2) + p (1/2 + E_1)$ với $p = \lambda/(2 + \lambda)$, và $E_1 = 1 + \lambda/4$.
2. Tổng của $n$ số hạng nhiều nhất bằng $n$ lần số hạng lớn nhất của nó. Thừa số này thêm $(\ln n)/n \to 0$ vào $\frac1n \ln E_1 \tau_n$.
3. $\kappa(2) = \ln 2 - 1/2 = 0.19315$. Thời gian trung bình tăng lên 10 lần khi $n$ tăng thêm khoảng $\ln 10/\kappa(2) = 11.9$, tức là khoảng 12 người nữa.
:::

## Bài tập

::: solution exr:epst-nobody
Dòng $\ell = 0$ của @eq:epst-final-law cho $P_0 = \varphi(\lambda)^m$ với $\lambda = 2$. Phân phối mũ cho $1/3$ và $1/9$, phân phối hằng số cho $e^{-2} = 0.1353$ và $e^{-4} = 0.0183$, và phân phối gamma cho $1/4$ và $1/16$. Mỗi người đầu tiên gặp mỗi người trong $n$ người với tốc độ $\lambda/n$, nên với tổng tốc độ $\lambda$, dù $n$ bằng bao nhiêu.
:::

::: solution exr:epst-q-three
Với phân phối mũ, phương trình là $1/(1 + 3(1 - s)) = s$, tức là $3 s^2 - 4 s + 1 = (s - 1)(3 s - 1) = 0$, nên $q = 1/3$. Với phân phối hằng số, phép lặp tăng tới $q = 0.059520$, và $1 - q = 0.940480$ là nghiệm của $1 - z = e^{-3 z}$, như phần 2 của @cor:epst-extinction nói. Một đợt bùng phát lớn có xác suất $2/3$ hoặc $0.9405$.
:::

::: solution exr:epst-sellke-rule
1. Ở đây $\lambda/n = 0.4$, và $W_1, \dots, W_5 = 1.0, 1.5, 2.25, 4.25, 4.5$. Các áp lực $0.4 W_{k+1}$ là $0.4$, $0.6$, $0.9$, $1.7$ và $1.8$. Các ngưỡng $0.3$, $0.5$, $0.8$, $1.6$ nằm dưới chúng, và $2.5 > 1.8$. Vậy $T = 4$, và người có ngưỡng $2.5$ thoát.
2. Bây giờ $W_4 = 2.75$ và $0.4 W_4 = 1.1 < 1.6$. Vậy $T = 3$, và các ngưỡng $1.6$ và $2.5$ thoát.
:::

::: solution exr:epst-seir-rates
$d = 3$, $L = \{(-1, 1, 0), (0, -1, 1), (0, 0, -1)\}$, $E_n = \{ (S, E, I) \in \mathbb{Z}^3 : S, E, I \ge 0, \ S + E + I \le n + m \}$, và $\beta_{(-1,1,0)} = \lambda s i$, $\beta_{(0,-1,1)} = \alpha e$, $\beta_{(0,0,-1)} = \gamma i$. Độ trôi là $b = (-\lambda s i, \ \lambda s i - \alpha e, \ \alpha e - \gamma i)$. Phần 2 áp dụng được với $D = \{ s, e, i \ge 0, \ s + e + i \le 2 \}$ khi $n \ge m$: trên đó tổng tốc độ nhiều nhất bằng $\lambda + 2\alpha + 2\gamma$, đa thức $b$ là Lipschitz, và $\Lambda_n = 0$.
:::

::: solution exr:epst-p0-p1
1. Dòng $\ell = 0$ là $P_0/\varphi_0^m = 1$. Dòng $\ell = 1$ là $n P_0/\varphi_1^m + P_1/\varphi_1^{m+1} = n$, nên $P_1 = \varphi_1^{m+1} (n - n \varphi_0^m/\varphi_1^m) = n \varphi_1 (\varphi_1^m - \varphi_0^m)$.
2. $n = 2$, $m = 1$, $\varphi_1 = \varphi(1) = 1/2$ và $\varphi_0 = 1/3$ cho $2 \cdot \frac12 (\frac12 - \frac13) = \frac16$.
3. Với $\theta > 0$, định lý hội tụ bị trội cho $\varphi'(\theta) = -E[I e^{-\theta I}]$, vì $x e^{-\theta x} \le 1/(e \theta)$. Vậy $n(\varphi(\lambda - \lambda/n) - \varphi(\lambda)) \to -\lambda \varphi'(\lambda)$, và $\varphi_1 \to \varphi(\lambda)$. Ngoài ra $P(\xi = 1) = E[\lambda I e^{-\lambda I}] = -\lambda \varphi'(\lambda)$ và $P(\xi = 0) = \varphi(\lambda)$. Theo phần 1 của @thm:epst-threshold, $P_1 \to P(N = 2)$, và $N = 2$ có nghĩa là cá thể gốc có một con và con đó không có con nào.
:::

::: solution exr:epst-household-list
Từ $(2, 1)$, các tốc độ là 2 cho một ca nhiễm và 1 cho một sự loại khỏi quá trình lây. Vậy $(2, 0)$ tới với xác suất $1/3$, và khi đó $T = 0$. Nếu không, xích đi tới $(1, 2)$, với các tốc độ 2 và 2. Từ đó nó đi tới $(0, 3)$ hoặc tới $(1, 1)$, mỗi trạng thái với xác suất $1/2$. Từ $(1, 1)$, với các tốc độ 1 và 1, nó đi tới $(0, 2)$ hoặc tới $(1, 0)$. Khi $S = 0$, không có ca nhiễm nào theo sau. Vậy $P_0 = 1/3$, $P_1 = \frac23 \cdot \frac12 \cdot \frac12 = \frac16$ và $P_2 = \frac23 \cdot \frac12 + \frac16 = \frac12$.
:::

::: solution exr:epst-reed-frost
1. Theo @def:epst-standard, $\tau_i$ hữu hạn khi và chỉ khi có một đường đi nào đó từ một người đầu tiên mà mọi số $w$ trên đó đều hữu hạn.
2. $w(j, i) < \infty$ khi và chỉ khi $E_{j,i} < c$. Các $E_{j,i}$ độc lập và có phân phối mũ tốc độ $\lambda/n$, nên các mũi tên độc lập, mỗi mũi tên với xác suất $p$. Trong mô hình Reed-Frost, hãy tung đồng xu cho mọi cặp có thứ tự ngay từ đầu. Một người đang lây nhiễm $j$ chỉ dùng các đồng xu của mình một lần, trong thế hệ của chính mình, nên những người đã nhiễm là những người mà một đường đi gồm các mũi tên tới được. Hai tập mũi tên có cùng phân phối, nên hai quy mô cuối cùng có cùng phân phối.
3. Với các đồng xu đã tung từ đầu, quy nạp theo $g$ cho thấy thế hệ $g$ là tầng $g$.
4. Cho $c = 1$ và $m = 1$, với người đầu tiên là 0. Cho $E_{0,A} = 0.1$, $E_{0,i} = 0.8$ và $E_{A,i} = 0.3$. Khi đó $A$ và $i$ ở tầng 1. Nhưng $i$ bị nhiễm tại thời điểm $\min(0.8, \ 0.1 + 0.3) = 0.4$, bởi $A$. Vậy theo thời gian, $i$ thuộc thế hệ thứ hai của các ca nhiễm.
:::

::: solution exr:epst-latent
Phần 1 của @exr:epst-reed-frost vẫn đúng mà không cần thay đổi: $T$ là số người $i \le n$ mà một đường đi gồm các mũi tên từ những người đầu tiên tới được. Khi biết mọi cặp $(\Lambda^{(j)}, I^{(j)})$, mũi tên $j \to i$ có mặt khi $\Pi_{j,i}$ có một điểm trong một khoảng có độ dài $I^{(j)}$. Các quá trình độc lập, nên khi biết các cặp, các mũi tên độc lập, với các xác suất $1 - e^{-\lambda I^{(j)}/n}$. Đây là các xác suất khi không có thời gian tiềm ẩn. Vậy đồ thị các mũi tên, và do đó $T$, có cùng phân phối trong cả hai mô hình.
:::

::: solution exr:epst-monotone
Dùng cùng các $Q_{(k)}$ và $I_j$ cho $\lambda$ và $\lambda'$. Với $k < T(\lambda)$ ta có $Q_{(k+1)} \le (\lambda/n) W_{k+m} \le (\lambda'/n) W_{k+m}$, nên quy tắc cho $\lambda'$ không dừng trước $T(\lambda)$. Do đó $T(\lambda) \le T(\lambda')$ với mỗi kết cục, và bất đẳng thức cho các phân phối suy ra từ đó.
:::

::: solution exr:epst-float
Phép kiểm tra `TestFloatFails` của gói tìm ra lần thất bại đầu tiên tại $n = 60$. Tổng vẫn qua được phép kiểm tra, nhưng số nhỏ nhất là $-0.00159$. Một thứ tự khác của các phép tính làm tròn theo cách khác và cho một số sai khác. Với $n = 40$, mọi số đều qua được. Các phân số chính xác với $n = 60$ có tổng bằng 1 và đều dương. Vậy lỗi đến từ việc các số hạng lớn triệt tiêu lẫn nhau, không phải từ bản thân hệ phương trình.
:::

::: solution exr:epst-travellers
Xác suất là $q^5$. Với phân phối mũ, $q = 2/3$ và $q^5 = 0.1317$. Với phân phối hằng số, $q = 1 - z$ với $1 - z = e^{-1.5 z}$, điều này cho $z = 0.582812$, $q = 0.417188$ và $q^5 = 0.01264$. Điều kiện $q^m < 0.01$ có nghĩa là $m > \ln 100/\ln(1/q)$, tức là $m > 11.36$ hay $m \ge 12$ với phân phối mũ, và $m > 5.27$ hay $m \ge 6$ với phân phối hằng số.
:::

::: solution exr:epst-variance-limit
1. Cho $h_\mu(x) = 1 - e^{-R_0 (x + \mu)} - x$, với nghiệm $z(\mu)$. Hàm $h_0$ đổi dấu tại $z_0$, nên với $\mu$ nhỏ cũng có $h_\mu(z_0 - \delta) > 0 > h_\mu(z_0 + \delta)$, và $z(\mu) \to z_0$. Thay nó vào @eq:epst-clt-variance với $\lambda^2 \operatorname{Var} I = R_0^2 r^2$. Tính lõm ngặt cho $1 - R_0 \rho = -h_0'(z_0) > 0$.
2. Cho $\varepsilon = R_0 - 1$. Như trong đáp án cho câu tự kiểm tra của @sec:epst-final-size-clt, $z/(2\varepsilon) \to 1$ và $1 - R_0 \rho$ có dáng điệu như $z/2$, trong khi $\rho \to 1$. Vậy giới hạn trong phần 1 có dáng điệu như $z(1 + r^2)/(z^2/4) = 4(1 + r^2)/z$, tức là như $2(1 + r^2)/\varepsilon$. Phân phối mũ có $r^2 = 1$, và phân phối hằng số có $r^2 = 0$.
3. Theo @eq:epst-slope, $1 - R_0 \rho \ge h(0)/z \ge 1 - e^{-\mu}$ với $R_0 \ge 1$. Tử số nhiều nhất bằng $1 + R_0^2 (1 + \mu) r^2$. Vậy $\sigma^2$ vẫn bị chặn với $R_0 \in [1, 2]$. Một tỉ phần cố định $\mu$ các ca đầu tiên khởi động dịch bệnh ngay lập tức, và sự tăng trưởng gần ngưỡng không đóng vai trò gì. Việc phương sai tăng vô hạn trong phần 2 là đặc điểm của một dịch bệnh bắt đầu từ vài ca.
:::

::: solution exr:epst-critical-mean
1. $P(\xi = j) = \int_0^\infty e^{-x} e^{-x} x^j/j! \, dx = 2^{-j-1}$. Một tổng $S_j$ của $j$ bản sao nhận giá trị $k$ theo $\binom{k + j - 1}{j - 1}$ cách, mỗi cách có xác suất $2^{-k-j}$. Công thức Dwass với $k = j - 1$ cho phân phối của $N$.
2. $N = \sum_{k \ge 0} Z_k$, và mỗi thế hệ có trung bình $E Z_k = R_0^k = 1$. Định lý hội tụ đơn điệu cho $E N = \infty$.
3. Phần 2 của @thm:epst-threshold cho $T_n \Rightarrow N - 1$. Với mỗi $K$, $E T_n \ge \sum_{k \le K} k P(T_n = k) \to \sum_{k \le K} k P(N - 1 = k)$. Khi $K \to \infty$, vế phải dần tới $\infty$, nên $E T_n \to \infty$.
4. Giới hạn là $P(N \le 11) = \sum_{j=1}^{11} \binom{2j-2}{j-1}/(j \, 2^{2j-1}) = 0.8318$. Theo công thức Stirling, $P(N = j)$ có dáng điệu như $j^{-3/2}/(2\sqrt\pi)$, nên $P(N > K)$ chỉ giảm như $K^{-1/2}$. Giá trị trung bình phụ thuộc vào phần đuôi này, và phần đuôi vươn xa hơn khi $n$ tăng.
5. Với $I = 1$, phân phối số con là phân phối Poisson có trung bình 1, và $N$ có phân phối Borel của @cor:brp-borel với $m = 1$, $P(N = j) = e^{-j} j^{j-1}/j!$.
:::

::: solution exr:epst-kurtz-competitors
1. $d = 2$, $E_n = \mathbb{Z}^2_{\ge 0}$, $L = \{(\pm 1, 0), (0, \pm 1)\}$, $\beta_{(1,0)} = x$, $\beta_{(-1,0)} = x(x + a y)$, $\beta_{(0,1)} = \rho y$ và $\beta_{(0,-1)} = \rho y (y + b x)$. Một lần chết có tốc độ 0 khi loài của nó vắng mặt. Độ trôi là $(x - x(x + a y), \ \rho y - \rho y (y + b x))$.
2. Lấy $U = \mathbb{R}^2$. Nghiệm tồn tại theo @thm:lvco-two-competitors. Độ trôi là một đa thức, các tốc độ liên tục, và chúng không phụ thuộc vào $n$, nên $\Lambda^K_n = 0$. Phần 2 cần một cận $B$ duy nhất trên toàn bộ $E_n/n$, nhưng các tốc độ chết tăng như $x^2$.
3. Từ $(0, 0)$ mọi tốc độ đều bằng 0. Từ $(X, Y)$, một dãy gồm $X + Y$ lần chết dẫn tới $(0, 0)$, và mỗi lần có một xác suất dương trong xích nhảy. Định lý đúng trên một khoảng cố định $[0, t_1]$ và không nói gì về các thời điểm về sau, như trong @pit:epst-sis-forever.
:::

::: solution exr:epst-sis-from-n
$E_n \tau_n = D_1 + \dots + D_n$. Số hạng $j = i$ của $D_i$ là $1/d_i = 1/i$, nên $E_n \tau_n \ge H_n$. Vì $b_k \le \lambda k$, số hạng thứ $j$ nhiều nhất bằng $\lambda^{j-i} \, i (i + 1) \cdots (j - 1)/(i (i + 1) \cdots j) = \lambda^{j-i}/j \le \lambda^{j-i}/i$. Vậy $D_i \le 1/(i (1 - \lambda))$, và phép lấy tổng cho cận trên.
:::

::: solution exr:epst-sis-quasi
1. Sắp các trạng thái theo thứ tự $0, 1, \dots, n$. Dòng của trạng thái 0 trong $Q$ chỉ gồm các số 0, nên mọi lũy thừa $Q^k$ có khối $Q_T^k$ trên $\{1, \dots, n\}$. Theo @thm:mkv-matrix-exponential, ma trận chuyển $e^{tQ}$ có khối $e^{tQ_T}$. Vì 0 là trạng thái hấp thụ, $\tau_n > t$ khi và chỉ khi $I(t) \ge 1$. Vậy $P_\pi(I(t) = j, \ \tau_n > t) = (\pi e^{tQ_T})_j$. Từ $\pi Q_T^k = (-\theta)^k \pi$, chuỗi cho $\pi e^{tQ_T} = e^{-\theta t} \pi$.
2. Lấy tổng theo $j$, rồi chia.
3. Các dòng của $Q_T$ với $i \ge 2$ có tổng bằng 0, vì các trạng thái này không nhảy tới 0. Dòng của 1 có tổng bằng $-d_1 = -1$. Vậy tổng các phần tử của $\pi Q_T$ là $-\pi_1$, và nó cũng bằng $-\theta$. Cuối cùng $E_\pi \tau_n = \int_0^\infty e^{-\theta t} \, dt = 1/\pi_1$. Ở đây $\pi_1 > 0$, vì $\theta = 0$ sẽ cho $P_\pi(\tau_n > t) = 1$ với mọi $t$, trái với @prop:epst-sis-exact.
:::

::: solution exr:epst-max-peak
Cho $t^*$ là thời điểm của đỉnh, nên $s(t^*) = 1/\lambda$ và $s < 1/\lambda$ sau đó. Như trong @ex:epst-sir-kurtz, phần 2 của @thm:epst-kurtz cho $\sup_{t \le t_1} \Delta_n(t) \to 0$ theo xác suất với mỗi $t_1$. Vậy $M_n \ge I(t^*)/n \ge i_{\max} - \Delta_n(t^*)$ cho cận dưới.

Để có cận trên, cố định $\eta > 0$ và $t_1 > t^*$ với $i(t_1) < \eta \, i_{\max}$. Cố định $\varepsilon > 0$ với $s(t_1) + \varepsilon < 1/\lambda$, và cho $G_n = \{ \sup_{t \le t_1} \Delta_n < \varepsilon \}$. Trên $G_n$, giá trị lớn nhất của $I/n$ trên $[0, t_1]$ nằm dưới $i_{\max} + \varepsilon$, và $S(t)/n < 1/\lambda$ với mọi $t \ge t_1$, vì $S$ không tăng. Trong xích nhảy sau $t_1$, $I$ tăng với xác suất $\lambda (S/n)/(\lambda (S/n) + 1) < 1/2$. Vậy $I$, khi bị dừng tại thời điểm đầu tiên $\sigma$ mà nó đạt tới $a = n \, i_{\max}$, có trung bình không tăng dọc theo các bước nhảy. Do đó $a \, P(\sigma < \infty, G_n) \le E[I(t_1) 1_{G_n}] \le n(\eta \, i_{\max} + \varepsilon)$. Vậy $\limsup_n P(M_n > i_{\max} + \varepsilon) \le \eta + \varepsilon/i_{\max}$. Một $\varepsilon$ nhỏ hơn chỉ làm cận này thấp đi, và sau đó $\eta \to 0$ cho khẳng định.
:::

::: solution exr:epst-lean-choose
Chọn $\mathcal I$ trước, theo $\binom nk$ cách, rồi chọn $\ell - k$ phần tử còn lại của $\mathcal S$, theo $\binom{n-k}{\ell-k}$ cách. Hoặc chọn $\mathcal S$ trước, theo $\binom n\ell$ cách, rồi chọn $\mathcal I \subset \mathcal S$, theo $\binom \ell k$ cách. Trong Mathlib, `Nat.choose_mul` phát biểu rằng $\binom nk \binom ks = \binom ns \binom{n-s}{k-s}$ với $s \le k$ [@mathlib2026, `Mathlib/Data/Nat/Choose/Basic.lean`]. Khi đặt $k, \ell$ vào chỗ của $s, k$, nó là đẳng thức của ta đọc theo chiều ngược lại. Tệp đã được kiểm tra với Mathlib; nó chỉ dùng các tiên đề `propext`, `Classical.choice` và `Quot.sound`.

```lean
import Mathlib

theorem epst_choose (n k l : ℕ) (hkl : k ≤ l) :
    n.choose k * (n - k).choose (l - k) = n.choose l * l.choose k :=
  (Nat.choose_mul hkl).symm
```
:::
