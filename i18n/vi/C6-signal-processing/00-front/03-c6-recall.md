---
title: "Những gì C6 nhắc lại từ các cuốn trước"
source: content/C6-signal-processing/00-front/03-c6-recall.md
source_hash: "408939c5"
translator: agent
reviewed_by: ""
---

Cuốn sách này không định nghĩa lại những gì N8, C3, P1, C4 và phần còn lại của bao đóng của nó đã định nghĩa. Trang này liệt kê những kết quả chính mà nó nhắc lại, mỗi nhóm ý tưởng một đoạn ngắn, theo thứ tự các chương dùng chúng lần đầu. Mỗi đoạn nêu các nhãn của những cuốn trước, nên bạn có thể mở chính định nghĩa hay định lý đó. Trang này kết thúc bằng bốn tín hiệu và một bộ lọc đi suốt cuốn sách. Một chương trình Python ngắn đã kiểm tra các con số của chúng.

## Dùng từ Chương 1 trở đi

**Biến đổi Fourier trên đường thẳng.** Với $f \in L^1(\mathbb{R})$, biến đổi Fourier là $\hat f(\xi) = \int f(x)\, e^{-2\pi i x\xi}\, dx$ (@def:ftr-fourier-transform). Dời $f$ đi một đoạn $h$ thì $\hat f(\xi)$ được nhân với $e^{-2\pi i h\xi}$, và một thừa số $e^{2\pi i x\eta}$ dời $\hat f$ đi một đoạn $\eta$ (@prop:ftr-rules). Biến đổi của tích chập của hai hàm khả tích là tích của hai biến đổi (@thm:ftr-convolution). Hàm Gauss $e^{-\pi x^2}$ là biến đổi của chính nó (@thm:ftr-gaussian). Nếu $f$ và $\hat f$ đều khả tích thì $f(x) = \int \hat f(\xi)\, e^{2\pi i x\xi}\, d\xi$ với hầu hết $x$ (@thm:ftr-inversion). Tất cả điều này cũng đúng trên $\mathbb{R}^n$, với $x \cdot \xi$ thay cho $x\xi$, và các Chương 6 đến 8 dùng nó trong mặt phẳng.

**Phép biến đổi trong $L^2$.** Phép biến đổi trên không gian Schwartz (@def:ftr-schwartz) có đúng một mở rộng liên tục lên $L^2(\mathbb{R})$ (@def:plch-transform-l2). Mở rộng này tuyến tính, là toàn ánh và giữ nguyên tích trong, nên $\|\mathcal{F}f\|_2 = \|f\|_2$ (@thm:plch-plancherel). Với $f \in L^2(\mathbb{R})$, tự tương quan tại $x$ bằng $\int |\mathcal{F}f(\xi)|^2 e^{2\pi i x\xi}\, d\xi$ (@prop:plch-autocorrelation).

**Chuỗi Fourier trong $L^2$.** Mỗi dãy $(c_n)$ có tổng bình phương hữu hạn là dãy hệ số Fourier của đúng một hàm trong $L^2(\mathbb{T})$, và ánh xạ giữa hai không gian giữ nguyên chuẩn (@thm:ltwo-riesz-fischer). Vậy một tín hiệu $x$ có năng lượng hữu hạn cho một hàm $\hat x(\omega) = \sum_n x[n]\, e^{-in\omega}$ trong $L^2$ của một chu kỳ. Số $x[n]$ là hệ số Fourier có chỉ số $-n$ của hàm đó.

**Không gian Hilbert.** Một phiếm hàm tuyến tính bị chặn trên một không gian Hilbert là tích trong với một vectơ cố định (@thm:hilb-riesz-frechet). Một họ trực chuẩn là một hệ trực chuẩn đầy đủ khi chỉ có $0$ trực giao với cả họ (@def:hilb-complete-system). Khi đó mỗi vectơ là tổng của các phần của nó dọc theo họ, và tổng bình phương các hệ số bằng bình phương chuẩn của nó (@thm:hilb-parseval).

**Tích chập.** Với các hàm khả tích trên $\mathbb{R}^n$, tích chập là $(f * g)(x) = \int f(x - y)\, g(y)\, dy$ (@def:fub-convolution). Bất đẳng thức Young nói rằng $\|f * g\|_p \le \|f\|_1\, \|g\|_p$ với $f \in L^1$, $g \in L^p$ và $1 \le p \le \infty$ (@prop:lsp-young-convolution). Chương 1 chứng minh cùng bất đẳng thức đó cho các dãy.

**Giới hạn Banach.** Một giới hạn Banach là một phiếm hàm tuyến tính trên các dãy bị chặn $x_1, x_2, \dots$, không đổi khi bỏ số hạng đầu tiên. Nó không âm trên các dãy không âm và nhận giá trị $1$ tại dãy hằng $1$ (@def:hahn-banach-limit). Các giới hạn Banach tồn tại, và mỗi giới hạn như vậy trùng với giới hạn thông thường trên các dãy hội tụ (@thm:hahn-banach-limit-exists). Chương 1 dùng một giới hạn Banach để dựng một hệ mà không tích chập nào mô tả được.

**Kỳ vọng, phương sai và hiệp phương sai.** P1 đã định nghĩa kỳ vọng, cho các biến rời rạc (@def:expectation-discrete), cho các mật độ (@def:expectation-density) và trong trường hợp tổng quát (@def:expectation-general). Cuốn đó cũng định nghĩa phương sai (@def:variance), tính độc lập (@def:independent-random-variables), và hiệp phương sai cùng với từ không tương quan (@def:covariance). Phương sai của một tổng bằng tổng các phương sai khi các biến không tương quan từng đôi (@thm:variance-of-sum). Hệ số tương quan của hai biến ngẫu nhiên có phương sai hữu hạn và dương là hiệp phương sai của chúng chia cho tích hai độ lệch chuẩn (@def:correlation). Tương quan của hai tín hiệu trong Chương 1 là một khái niệm khác, và mỗi lần cuốn sách đều nói nó dùng khái niệm nào.

**Đêxiben.** Một công suất $P_1$ cao hơn một công suất $P_2$ là $10 \log_{10}(P_1/P_2)$ đêxiben (@def:lsc-decibel). Một bộ lọc nhân biên độ của một âm với $g$ thì nhân công suất của âm đó với $g^2$. Vì vậy độ lợi của nó là $20 \log_{10} g$ đêxiben.

## Dùng từ Chương 2 trở đi

**Định lý lấy mẫu.** Một hàm trong $L^2(\mathbb{R})$ có băng tần giới hạn trong $[-\frac W2, \frac W2]$ nếu biến đổi của nó bằng $0$ với hầu hết $\xi$ ngoài khoảng đó, và số $W$ nhỏ nhất như vậy là tốc độ Nyquist của nó (@def:psum-band-limited). Nếu $f$ còn liên tục thì $f(x) = \sum_n f(\frac nW) \operatorname{sinc}(Wx - n)$ với mọi $x$ (@thm:psum-sampling). Một chương trình cộng hữu hạn số hạng của chuỗi này với một sai số biết trước (@alg:psum-sampling).

**Công thức tổng Poisson và sự gập phổ.** Cho $f$ liên tục, và giả sử $|f(x)|$ và $|\hat f(x)|$ đều không vượt quá $C(1 + |x|)^{-1-\delta}$ với một $C, \delta > 0$ nào đó và mọi $x$ thực. Khi đó $\sum_n f(x + n) = \sum_k \hat f(k)\, e^{2\pi i kx}$ với mọi $x$ (@thm:psum-poisson). Dưới cùng các giả thiết đó, chuỗi lấy mẫu với tốc độ $W$ lệch khỏi $f$ không quá $2 \int_{|\xi| > W/2} |\hat f(\xi)|\, d\xi$ (@cor:psum-aliasing).

**Hệ lượng giác.** Các hàm $e^{inx}$, $n \in \mathbb{Z}$, lập thành một hệ trực chuẩn đầy đủ của $L^2[-\pi, \pi]$, với tích trong chia cho $2\pi$ (@thm:hilb-trig-complete). Chương 2 chuyển hệ này sang dải tần số và được một cơ sở của các hàm có băng tần giới hạn.

**Bất đẳng thức Wirtinger.** Cho $g$ liên tục và thuộc $C^1$ từng khúc trên một khoảng có độ dài $\ell$, với giá trị $0$ ở cả hai đầu. Khi đó $\int |g|^2 \le (\ell/\pi)^2 \int |g'|^2$ (@prop:fwrk-wirtinger-interval). Định lý trên đường tròn đòi hỏi trung bình bằng $0$ thay cho các giá trị $0$ ở hai đầu (@thm:fwrk-wirtinger). Chương 2 dùng dạng thứ nhất giữa các mẫu ở những thời điểm không cách đều.

## Dùng từ Chương 3 trở đi

**Biến đổi Fourier rời rạc.** A2 đã định nghĩa nó với thừa số $1/\sqrt N$ (@def:cip-dft). Ở dạng đó nó là một ma trận unita (@prop:cip-dft-unitary), nên nó giữ nguyên tổng bình phương các độ lớn. N8 đặt thừa số $1/|G|$ vào phép biến đổi trên một nhóm abel hữu hạn $G$, và ở đó $\frac{1}{|G|} \sum_x |f(x)|^2 = \sum_\chi |\hat f(\chi)|^2$ (@thm:fagr-plancherel). Cuốn sách này viết phép biến đổi không có thừa số, nên $\sum_k |X[k]|^2 = N \sum_n |x[n]|^2$.

**Phép biến đổi nhanh.** Với $N$ chẵn, một phép biến đổi có độ dài $N$ được lấy từ hai phép biến đổi có độ dài $N/2$, cho các số hạng có chỉ số chẵn và có chỉ số lẻ (@thm:fagr-fft, @alg:fagr-fft). Với $N = 2^p$, việc này cần $\frac N2 \log_2 N$ phép toán cánh bướm, mỗi phép gồm một phép nhân phức và hai phép cộng phức (@def:tgi-butterfly, @thm:tgi-fft-count).

**Tích chập vòng.** Biến đổi của tích chập vòng (@def:tgi-circular-convolution) của hai danh sách có độ dài $N$ là tích của hai biến đổi, theo từng phần tử (@thm:tgi-convolution). Nếu hai danh sách có độ dài $L$ và $M$, và ta thêm các số không để cả hai có độ dài $N \ge L + M - 1$, thì tích chập vòng chứa tích chập thông thường (@prop:tgi-zero-padding). Một ánh xạ tuyến tính của các hàm trên một nhóm abel hữu hạn giao hoán với mọi phép tịnh tiến đúng khi nó là một tích chập, và khi đó mọi đặc trưng là một vectơ riêng (@prop:fagr-circulant).

**Chồng phổ trong các hệ số.** Cho $f(x) = \sum_k c_k e^{ikx}$ với tổng các $|c_k|$ hữu hạn. Lấy $N$ mẫu của $f$ tại các điểm $2\pi j/N$, và gọi $X[k]$ là biến đổi rời rạc của chúng. Khi đó $\frac1N X[k] = \sum_m c_{k + mN}$ (@thm:tgi-aliasing).

**Nhân Dirichlet.** Nhân này là $D_N(t) = \sum_{n=-N}^{N} e^{int}$ (@def:fejr-dirichlet-kernel). Chương 3 gặp các bản sao đã dời của những tổng như vậy trong biến đổi của các cửa sổ.

**Gradient liên hợp.** Số điều kiện của một ma trận khả nghịch là $\kappa = \|A\|_2\, \|A^{-1}\|_2$ (@def:condition-number). Với một ma trận đối xứng xác định dương có $\kappa > 1$, sai số theo chuẩn năng lượng sau $k$ bước không vượt quá $2\sigma^k$ lần sai số ban đầu, với $\sigma = (\sqrt\kappa - 1)/(\sqrt\kappa + 1)$ (@alg:cgm-cg, @cor:cgm-kappa-bound). Các trị riêng tụ thành cụm thì có lợi. Giả sử mỗi trị riêng $\lambda$ thỏa $|\lambda - c_i| \le \delta c_i$ với một trong $m$ tâm $c_i > 0$, trong đó $0 < \delta < 1$. Khi đó sau $m$ bước, sai số không vượt quá $C\delta$ lần sai số ban đầu, và $C$ phụ thuộc vào các trị riêng và các tâm (@prop:cgm-cluster). Một bộ tiền điều kiện $M$ thay các trị riêng của $A$ bằng các trị riêng của $M^{-1}A$ (@def:itm-preconditioner, @alg:pcd-pcg). Nếu $c_1\, x^{\mathsf T}Mx \le x^{\mathsf T}Ax \le c_2\, x^{\mathsf T}Mx$ với mọi $x$, trong đó $0 < c_1 \le c_2$ và $A$, $M$ đối xứng xác định dương, thì các trị riêng này nằm trong $[c_1, c_2]$ (@thm:pcd-equivalence).

**Sai số làm tròn.** Đơn vị làm tròn $u$ chặn sai số tương đối của một phép toán (@def:flp-unit-roundoff). Một tích của $n$ thừa số $(1 + \delta_i)^{\pm 1}$ với $|\delta_i| \le u$ và $nu < 1$ có dạng $1 + \theta$ với $|\theta| \le nu/(1 - nu)$ (@lem:bks-gamma-rules). Một thuật toán ổn định ngược khi đầu ra của nó là đáp án đúng cho dữ liệu với một thay đổi tương đối nhỏ (@def:nla-backward-stable).

**Phân phối chuẩn và phân phối mũ.** Nếu $X$ có phân phối chuẩn với trung bình $\mu$ và phương sai $\sigma^2$, và $a \ne 0$, thì $aX + b$ có phân phối chuẩn với trung bình $a\mu + b$ và phương sai $a^2\sigma^2$ (@def:normal-law, @thm:normal-affine). Phân phối mũ với tham số $\lambda$ có mật độ $\lambda e^{-\lambda x}$ với $x \ge 0$ (@def:exponential-law). Chương 3 tìm thấy nó trong phổ của nhiễu trắng có các giá trị chuẩn.

**Đại số Wiener.** Đó là tập các hàm $\sum_n c_n e^{int}$ với $\sum_n |c_n| < \infty$ (N7, Mục 11.1). Nếu một hàm như vậy không có không điểm thì $1/f$ cũng thuộc tập đó (@thm:gelf-wiener). Chương 3 dùng tập này cho các hệ Toeplitz.

## Dùng từ Chương 4 trở đi

**Hiện tượng Gibbs.** Sóng vuông nhảy từ $-1$ lên $1$. Giá trị lớn nhất của các tổng riêng Fourier của nó dần đến $1.17898$ khi số số hạng tăng, chứ không dần đến $1$ (@thm:fejr-gibbs). Vậy phần vọt lố luôn ở gần 9 phần trăm của bước nhảy. Chương 4 gặp nó trong mọi bộ lọc bị cắt đột ngột.

**Tích chập trên đường tròn.** Với $f$ và $g$ khả tích trên đường tròn, đặt $(f * g)(x) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(x - y)\, g(y)\, dy$. Khi đó các hệ số Fourier của $f * g$ là tích của các hệ số của $f$ và của $g$ (@def:fser-convolution, @thm:fser-convolution).

**Định lý đồng nhất.** Hai hàm chỉnh hình trên một miền mà trùng nhau trên một tập có điểm giới hạn trong miền đó thì bằng nhau (@thm:cif-identity). Chương 4 dùng nó để chỉ ra rằng một bộ lọc nhân quả ổn định loại bỏ cả một dải tần thì là bộ lọc không.

**Đa thức tốt nhất.** Cho $f$ liên tục trên $[a, b]$, và cho $p$ là một đa thức bậc không quá $n$. Sai số lớn nhất $|f - p|$ nhỏ nhất có thể đúng khi $f - p$ đạt độ lớn cực đại với dấu xen kẽ tại $n + 2$ điểm của đoạn đó, và $p$ như vậy là duy nhất (@thm:bap-equioscillation). Một sai số có dấu xen kẽ tại $n + 2$ điểm cho một cận dưới đúng với mọi đa thức bậc đó (@prop:bap-de-la-vallee-poussin). Thuật toán Remez tìm các điểm này theo từng bước (C1, Mục 4.4). Chương 4 mở rộng cả ba cho một hợp các đoạn và cho các trọng số.

**Bình phương tối thiểu.** Một vectơ $x$ làm cho $\|Ax - b\|_2$ nhỏ nhất đúng khi nó thỏa hệ phương trình chuẩn $A^{\mathsf T}Ax = A^{\mathsf T}b$ (@def:normal-equations, @thm:normal-equations). Nếu các cột của $A$ độc lập tuyến tính thì có đúng một vectơ như vậy. C3 tính nó bằng một phân tích QR mà không lập $A^{\mathsf T}A$ (@alg:qrl-lsq).

**Các bước theo một gradient có nhiễu.** Phương pháp hạ gradient ngẫu nhiên đi mỗi bước theo gradient của một số hạng của một tổng, chọn ngẫu nhiên (@def:sgd-method). Bộ lọc biết học của Chương 4 cũng làm như vậy, mỗi lần với một mẫu.

## Dùng từ Chương 5 trở đi

**Chuỗi Laurent.** Một hàm chỉnh hình trên một hình vành khăn là tổng của một chuỗi Laurent trên đó (@def:laur-laurent-series, @thm:laur-laurent), và các hệ số là duy nhất (@prop:laur-uniqueness). Một thương của hai đa thức không có không điểm chung bằng một đa thức cộng với hữu hạn số hạng $A/(z - a)^n$, trong đó $a$ là một không điểm của mẫu (@cor:laur-partial-fractions). Một cực điểm là một điểm kỳ dị cô lập mà chuỗi Laurent của nó có hữu hạn, nhưng ít nhất một, lũy thừa âm (@def:laur-pole). Một hàm phân hình trên một tập mở không có điểm kỳ dị nào ở đó ngoài các cực điểm (@def:laur-meromorphic).

**Thặng dư và không điểm.** Cho $f$ chỉnh hình trên một tập mở chứa một hình tròn đóng, trừ hữu hạn điểm bên trong hình tròn. Tích phân của nó dọc theo đường tròn biên, đi một vòng ngược chiều kim đồng hồ, bằng $2\pi i$ lần tổng các thặng dư tại các điểm này (@thm:res-residue-theorem). Cho $f$ và $g$ chỉnh hình trên một tập mở chứa hình tròn đóng, với $|f - g| < |f|$ trên đường tròn. Khi đó $f$ và $g$ có cùng số không điểm bên trong, đếm cả bội (@thm:argp-rouche). Chương 5 nghịch đảo biến đổi z bằng kết quả thứ nhất và chứng minh một phép thử tính ổn định bằng kết quả thứ hai.

**Phương trình sai phân.** C1, Mục 11.4 đã giải các phương trình sai phân tuyến tính với hệ số hằng. Các nghiệm kết hợp các lũy thừa của các nghiệm của một đa thức, với các thừa số là đa thức theo $n$ khi có nghiệm bội. Chương 5 thêm một đầu vào cho phương trình và đọc các nghiệm của đa thức như các cực điểm.

## Dùng từ Chương 6 trở đi

**Đổi thứ tự lấy tích phân.** Nếu $f$ khả tích đối với tích của hai độ đo σ-hữu hạn thì có thể tính tích phân của nó theo thứ tự nào cũng được (@thm:fub-fubini). Chương 6 dùng điều này để nghịch đảo biến đổi Fourier thời gian ngắn.

**Biến đổi Hilbert.** Trên $L^2(\mathbb{R})$, nó nhân biến đổi Fourier với $-i \operatorname{sgn}(\xi)$ (@def:plch-hilbert). Nó là một toán tử unita, và nó đưa hàm thực đến hàm thực (@thm:plch-hilbert-unitary). Chương 6 cộng $i$ lần biến đổi Hilbert vào một tín hiệu thực và đọc tần số tại mỗi thời điểm từ tổng đó.

**Tính bất định.** Độ trải $\Delta(f)$ của một hàm $f \ne 0$ trong $L^2(\mathbb{R})$ là độ lệch chuẩn của mật độ $|f|^2/\|f\|^2$ (@def:uncp-spread). Bất đẳng thức Heisenberg nói rằng $\Delta(f)\, \Delta(\hat f) \ge \frac{1}{4\pi}$ (@thm:uncp-heisenberg). Đẳng thức xảy ra đúng khi hàm là một hàm Gauss được dời chỗ và nhân với một sóng thuần (@prop:uncp-equality).

**Thời gian và tần số cùng lúc.** Biến đổi Fourier thời gian ngắn của $f$ với cửa sổ $g$ là $V_g f(x, \xi) = \int f(t)\, \overline{g(t - x)}\, e^{-2\pi i t\xi}\, dt$ (@def:uncp-stft). Với $f, g \in L^2(\mathbb{R})$, tích phân của $|V_g f|^2$ trên mặt phẳng là $\|f\|^2 \|g\|^2$ (@prop:uncp-stft-inversion). N8 chủ yếu làm việc với một cửa sổ Gauss, và Chương 6 lấy một cửa sổ tổng quát.

## Dùng từ Chương 7 trở đi

**Giới hạn dưới dấu tích phân.** Bổ đề Fatou nói rằng với các hàm đo được $f_n \ge 0$, tích phân của $\liminf f_n$ không vượt quá giới hạn dưới của các tích phân (@thm:mct-fatou). Nếu $f_n \to f$ hầu khắp nơi và một hàm khả tích chặn mọi $|f_n|$, thì $\int f_n \to \int f$ (@thm:mct-dominated). Chương 7 dùng cả hai khi dựng một hàm từ một bộ lọc, như giới hạn của một tích.

**Đạo hàm và mômen.** Nếu $f$ và $x f$ khả tích trên đường thẳng, thì $\hat f$ có đạo hàm liên tục là $\widehat{g}$ với $g(x) = -2\pi i x f(x)$ (@prop:ftr-derivative). Một hàm khả tích trên đường tròn được xác định hầu khắp nơi bởi các hệ số Fourier của nó (@thm:fser-uniqueness).

**Hệ Haar.** Các hàm Haar lập thành một hệ trực chuẩn đầy đủ của $L^2[0, 1]$, và một tổng riêng đến một thang mịn cho các trung bình trên những khoảng ngắn (@prop:hilb-haar-complete). Chương 7 chuyển chúng ra cả đường thẳng.

**Tính liên tục Hölder.** Một hàm liên tục Hölder với số mũ $\alpha \in (0, 1]$ khi $|f(x) - f(y)| \le C|x - y|^\alpha$ với một hằng số $C$ và mọi $x, y$ (@def:mcont-holder). Chương 7 chứng minh rằng các hệ số sóng con của một hàm như vậy giảm với một tốc độ phụ thuộc vào $\alpha$, và phát biểu một chiều ngược lại không hoàn toàn.

## Dùng từ Chương 8 trở đi

**Toán tử Laplace và nhiệt.** Toán tử Laplace của một hàm $C^2$ là tổng các đạo hàm cấp hai theo hướng các trục (@def:laplacian). Trong phương trình truyền nhiệt, tốc độ thay đổi theo thời gian là một hằng số nhân với toán tử Laplace theo không gian (N2, Mục 15.6). Chương 8 làm trơn một bức ảnh bằng phương trình đó.

**Biểu đồ và trung vị.** Biểu đồ tần số ghép nhóm vẽ tần số của mỗi lớp bằng một cột (@def:dph-histogram). Một trung vị của một biến ngẫu nhiên có xác suất ít nhất $\frac12$ ở mỗi phía của nó, với chính nó được tính cho cả hai phía (@def:quantile-function). Chương 8 tính cả hai từ các mức xám của một bức ảnh.

**Các hàm côsin.** Biến đổi côsin rời rạc của C1 dùng các điểm $jk\pi/n$ và lấy một nửa hai số hạng ở hai đầu (@def:tgi-dct). Chương 8 dùng một loại khác, với các điểm dời đi nửa bước.

**Chỉnh hóa Tikhonov.** Phương pháp này làm cho $\|Ax - b\|_2^2 + \lambda^2 \|x\|_2^2$ nhỏ nhất với $\lambda > 0$ (@def:svdc-tikhonov). Trong phân tích giá trị kỳ dị, nó nhân phần thứ $i$ của nghiệm với $\sigma_i^2/(\sigma_i^2 + \lambda^2)$, nên nó hoạt động như một bộ lọc (@thm:svdc-filter). Nó có ích khi dữ liệu thỏa điều kiện Picard rời rạc (@def:svdc-picard).

**Đối ngẫu.** Cho $f$ trên $\mathbb{R}^n$ và $g$ trên $\mathbb{R}^m$ là các hàm lồi nhận giá trị thực, và cho $A$ là một ma trận $m \times n$. Hàm liên hợp của $f$ là $f^*(y) = \sup_x (\langle y, x\rangle - f(x))$ (@def:cvxf-conjugate). Nếu cận dưới đúng của $f(x) + g(Ax)$ hữu hạn thì nó bằng giá trị lớn nhất của $-f^*(A^{\mathsf T}y) - g^*(-y)$ (@thm:ldual-fenchel). C4 cũng chứng minh tính đối ngẫu mạnh dưới điều kiện Slater (@thm:ldual-strong-duality).

**Các phương pháp gần kề.** Toán tử gần kề của $\lambda f$ đưa $v$ đến điểm làm cho $f(x) + \frac{1}{2\lambda}\|x - v\|^2$ nhỏ nhất (@def:prox-operator). Với một hàm $f$ chính thường, lồi và đóng, vectơ $v$ là tổng các giá trị tại $v$ của các toán tử gần kề của $f$ và của $f^*$ (@prop:prox-moreau-decomposition). Phương pháp gradient gần kề đi một bước gradient cho phần trơn và một bước gần kề cho phần còn lại (@def:prox-gradient-method, @alg:prox-ista). FISTA thêm quán tính (@def:prox-fista), và chương trình của C4 còn khởi động lại quán tính khi giá trị tăng (@alg:prox-fista). Cho $f$ lồi và $L$-trơn, cho $g$ chính thường, lồi và đóng, và giả sử $f + g$ có một điểm cực tiểu $x^*$. Khi đó sai số về giá trị của FISTA không có các lần khởi động lại này, sau $k \ge 1$ bước, không vượt quá $2L\|x_0 - x^*\|^2/(k + 1)^2$ (@thm:prox-fista-rate). Phương pháp nhân tử hướng luân phiên tách một bài toán thành hai bài toán dễ hơn (@def:prox-admm, @thm:prox-admm-convergence).

**Biến phân toàn phần.** Biến phân toàn phần của một hàm trên một đoạn là cận trên đúng của các tổng thay đổi $|f(x_{i+1}) - f(x_i)|$ trên mọi phép chia đoạn (@def:bv-variation). Chương 8 định nghĩa một dạng rời rạc cho các bức ảnh.

## Dùng từ Chương 9 trở đi

**Dưới gradient.** Một vectơ $g$ là một dưới gradient của $f$ tại $x$ nếu $f(y) \ge f(x) + \langle g, y - x\rangle$ với mọi $y$ (@def:cvxf-subgradient). Một điểm là điểm cực tiểu của $f$ đúng khi $0$ là một dưới gradient tại đó (@prop:cvxf-optimality-subgradient).

**Chuẩn 1 trong tối ưu hóa.** Phép lấy ngưỡng mềm tại $\lambda$ dời một số về phía $0$ một đoạn $\lambda$ và cho $0$ khi độ lớn của số đó không quá $\lambda$ (@def:prox-soft-thresholding). Nó là toán tử gần kề của $\lambda\|x\|_1$, theo từng phần tử (@prop:prox-soft-thresholding). Lasso làm cho $\frac12\|Ax - b\|^2 + \lambda\|x\|_1$ nhỏ nhất (@def:prox-lasso).

**Quy hoạch tuyến tính.** Một quy hoạch tuyến tính làm cho một hàm tuyến tính nhỏ nhất dưới hữu hạn phương trình và bất phương trình tuyến tính (@def:lpsx-linear-program). Với các ràng buộc $Ax = b$, $x \ge 0$, một điểm của tập chấp nhận được là một điểm cực biên đúng khi các cột của $A$ tại các phần tử dương của nó độc lập tuyến tính (@prop:lpsx-bfs-extreme). Chương 9 viết việc tìm chuẩn 1 nhỏ nhất thành một quy hoạch tuyến tính.

**Các cận cho biến ngẫu nhiên.** Xác suất của một hợp không vượt quá tổng các xác suất (@thm:union-bound). Một biến không âm nhận giá trị ít nhất $a > 0$ với xác suất không quá $\mathbb{E}[X]/a$ (@thm:markov-inequality). Một biến có phương sai hữu hạn lệch khỏi trung bình của nó từ $t > 0$ trở lên với xác suất không quá $\operatorname{Var}(X)/t^2$ (@thm:chebyshev-inequality).

**Không gian null.** Không gian null của một ma trận gồm các $x$ với $Ax = 0$ (@def:null-space). Chương 9 hỏi nó chứa những vectơ thưa nào.

## Dùng trong Chương 10

**Các cận dạng mũ.** Hàm sinh mômen của $X$ là $M(t) = \mathbb{E}[e^{tX}]$, với mỗi $t$ mà giá trị này hữu hạn (@def:mgf). Với các biến độc lập, hàm sinh mômen của tổng là tích các hàm sinh mômen (@thm:mgf-sum-independent), vì kỳ vọng của một tích các biến độc lập khả tích là tích các kỳ vọng (@thm:expectation-product-independent). Với phân phối chuẩn, nó bằng $e^{\mu t + \sigma^2t^2/2}$ (@prop:mgf-normal). Chặn Chernoff là $\mathbb{P}(X \ge a) \le e^{-ta}M(t)$ với mỗi $t \ge 0$ mà $M(t) < \infty$ (@thm:chernoff-bound). Với $a \le X \le b$ và trung bình $0$, ta có $M(t) \le e^{t^2(b - a)^2/8}$ (@lem:lln-hoeffding-lemma). Bất đẳng thức Hoeffding chặn các tổng của những biến độc lập bị chặn (@thm:hoeffding).

**Phân phối khi bình phương.** Đó là phân phối gamma với các tham số $\frac k2$ và $\frac12$ (@def:cl-chi-squared), và tổng bình phương của $k$ biến chuẩn tắc độc lập có phân phối này. Chương 10 cần một cận cho các đuôi của nó.

**Lưới.** Một ε-lưới của một tập là một tập điểm sao cho mỗi điểm của tập ban đầu cách một trong các điểm đó một khoảng nhỏ hơn $\varepsilon$ (@def:cpt-epsilon-net). Chương 10 kiểm tra một ma trận ngẫu nhiên trên một lưới rồi chuyển cận đó sang cả mặt cầu.

**Ma trận Vandermonde.** Ma trận với các phần tử $x_i^j$ khả nghịch đúng khi các nút của nó khác nhau từng đôi (@def:itp-vandermonde, @prop:itp-vandermonde-det). Phương pháp Prony ở Mục 10.7 dựa trên điều này.

## Các tín hiệu đi suốt cuốn sách

Bốn tín hiệu nhỏ và một bộ lọc đi suốt cuốn sách.

- **Âm thuần** 440 Hz, lấy mẫu 8000 lần mỗi giây. Các mẫu của nó lặp lại sau 200 số, tức 11 chu kỳ. Trong một bản ghi gồm 1024 mẫu, nó nằm ở $440 \cdot 1024/8000 = 56.32$ bước của phép biến đổi rời rạc, giữa hai tần số của phép biến đổi. Chương 3 đọc nó từ phép biến đổi.
- **Bộ lọc đệ quy** $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$. Nó giữ nguyên một hằng số, làm trễ các tín hiệu chậm 9 mẫu, và độ lợi của nó tại $\omega = \pi$ là $1/19$, tức $-25.575$ đêxiben. Chương 1 làm trơn một bản ghi có nhiễu bằng bộ lọc này.
- **Tín hiệu khối** $(3, 5, 4, 8, 13, 11, 7, 5)$. Trung bình của nó là 7, và năng lượng của nó, tức tổng bình phương, là 478. Các trung bình của hai số cạnh nhau là $(4, 6, 12, 6)$, và các nửa hiệu là $(-1, -2, 1, 1)$. Chương 7 mô tả nó bằng sóng con.
- **Bản ghi có nhiễu.** Tín hiệu có hiệp phương sai $0.9^{|k|}$ giữa hai mẫu cách nhau $k$ bước, và nhiễu trắng có phương sai 1 được cộng vào nó. Chương 4 tìm bộ lọc tốt nhất cho nó.
- **Vectơ thưa** có độ dài 256 với 8 thành phần khác không. Có $\binom{256}{8} = 409663695276000$ cách chọn vị trí cho chúng. Chương 10 khôi phục nó từ 64 phép đo ngẫu nhiên.
