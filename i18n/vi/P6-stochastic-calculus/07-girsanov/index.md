---
title: "Định lý Girsanov"
source: content/P6-stochastic-calculus/07-girsanov/index.md
source_hash: "09181996"
translator: agent
reviewed_by: ""
---

Chuyển động Brown với độ trôi $-\frac12$ đạt tới mức $1$ với xác suất $e^{-1} = 0.3679$, còn chuyển động Brown không có độ trôi đạt tới mức đó với xác suất $1$ (@fig:girs-drift). Hai quá trình chạy trên cùng các quỹ đạo. Cái thay đổi là trọng số mà mỗi quỹ đạo nhận được: trên khoảng thời gian $[0, t]$, phân phối của $B_s - s/2$ có mật độ $e^{-B_t/2 - t/8}$ đối với phân phối của $B$. Chương này nghiên cứu những phép đổi độ đo như vậy trên một bộ lọc.

::: figure fig:girs-drift {fig=p6-girs-drift width=0.95}
(a) Hai mươi quỹ đạo của $B_t - t/2$ trên $[0, 20]$ và mức $1$. Bảy quỹ đạo đạt tới mức này (có màu), còn độ trôi kéo các quỹ đạo khác xuống dưới. (b) Xác suất để $B_s - s/2$ đạt tới $1$ trước hoặc tại thời điểm $t$, tăng dần tới $e^{-1} = 0.3679$ (nét đứt), và cùng xác suất đó khi không có độ trôi (nét chấm), tăng dần tới $1$.
:::

Mục 7.2 dùng martingale $Z_t = \mathbb{E}[d\mathbb{Q}/d\mathbb{P} \mid \mathcal{F}_t]$ để mô tả một độ đo $\mathbb{Q}$ có mật độ trên $\mathcal{F}_T$. Khi martingale này liên tục và dương, nó là một hàm mũ ngẫu nhiên $\mathcal{E}(L)$. Định lý Girsanov (Mục 7.3) cho biết điều gì xảy ra với một martingale địa phương $M$ dưới $\mathbb{Q}$: nó trở thành một martingale địa phương sau khi bỏ đi độ trôi $\langle M, L \rangle$. Với chuyển động Brown, $B - \int \theta \, ds$ là một chuyển động Brown dưới độ đo có mật độ $\mathcal{E}(\int \theta \, dB)$. Điều này cần trung bình $\mathbb{E} \, \mathcal{E}(L)_T = 1$, và tiêu chuẩn Novikov ở Mục 7.4 bảo đảm điều đó.

Ở đây định lý có bốn ứng dụng. Phân phối của $B$ và của $B + h$ trên $C[0, 1]$ tương đương với nhau khi hàm $h$ thuộc không gian Cameron-Martin, và nhờ đó ta tính được $\mathbb{E} \exp(-\frac12 \int_0^1 B_s^2 \, ds) = (\cosh 1)^{-1/2}$ (Mục 7.5). Phương trình $dX = b(X) \, dt + dB$ có nghiệm yếu với mọi độ trôi $b$ là hàm Borel bị chặn (Mục 7.6). Thời điểm chạm mức lần đầu của chuyển động Brown có độ trôi có phân phối Gauss nghịch đảo (Mục 7.7). Mật độ của một độ trôi là hàm hợp lý trong thống kê, và nó cho ước lượng $X_T/T$ của độ trôi (Mục 7.8).

## Mục tiêu

Sau chương này, bạn có thể:

- viết quá trình mật độ của một phép đổi độ đo và tính trung bình có điều kiện dưới độ đo mới;
- phát biểu và chứng minh định lý Girsanov, và tìm độ trôi mới của một semimartingale khi đổi độ đo;
- kiểm tra tiêu chuẩn Novikov, và nhận ra một hàm mũ ngẫu nhiên là martingale địa phương ngặt;
- tính mật độ của $B + h$ với $h$ trong không gian Cameron-Martin, và tính các phiếm hàm Gauss bằng một phép đổi độ đo;
- dựng nghiệm yếu của $dX = b(X) \, dt + dB$ với $b$ là hàm Borel bị chặn, và chứng minh rằng các nghiệm đó duy nhất theo phân phối;
- suy ra phân phối của thời điểm chạm mức lần đầu khi có độ trôi, và mô phỏng nó bằng các trọng số Girsanov.

## Kiến thức cần có

Từ Chương 1: martingale địa phương và cách đưa chúng về martingale (@def:qvs-local-martingale, @lem:qvs-reduce, @prop:qvs-supermartingale), martingale địa phương có biến phân hữu hạn (@thm:qvs-fv-constant), móc và biến phân bậc hai chéo (@thm:qvs-bracket, @prop:qvs-covariation-properties, @thm:qvs-semimartingale-bracket, @prop:qvs-h2-bracket) và martingale địa phương ngặt (@def:qvs-strict). Từ Chương 2: tích phân và các quy tắc của nó (@eq:itoi-characterization, @prop:itoi-stopping, @def:itoi-semimartingale-integral, @prop:itoi-riemann, @thm:itoi-dominated) và tích phân Wiener (@prop:itoi-wiener-gaussian). Từ Chương 3: công thức Itô và quy tắc tích (@thm:itof-ito, @thm:itof-product), hàm mũ ngẫu nhiên (@thm:itof-exponential, @prop:itof-exp-bm, @exr:itof-exp-bounded) và nghịch đảo của khoảng cách (@prop:itof-inverse-strict). Từ Chương 4: đặc trưng Lévy (@thm:bdg-levy). Từ Chương 5: phương trình Ornstein-Uhlenbeck (@prop:ssde-ou). Từ Chương 6: nghiệm yếu, tính duy nhất theo phân phối và bài toán martingale (@def:wsol-weak-solution, @def:wsol-uniqueness-in-law, @def:wsol-martingale-problem, @thm:wsol-equivalence, @eq:wsol-generator, @eq:wsol-mf, @lem:wsol-law, @thm:wsol-existence, @thm:wsol-yamada-watanabe) và phương trình Tanaka (@prop:wsol-tanaka). Từ N6: định lý π-λ (@thm:salg-pi-lambda), định lý Vitali (@thm:mct-vitali), định lý Fubini (@thm:fub-fubini), các không gian $L^p$ (@thm:lsp-holder, @prop:lsp-jensen, @thm:lsp-dense, @prop:lsp-riesz-subsequence) và định lý Radon-Nikodym (@thm:radn-radon-nikodym). Từ P3: kỳ vọng có điều kiện (@thm:cexp-properties), martingale khả tích đều (@thm:mconv-ui, @prop:mconv-cexp-ui, @prop:mconv-radon-nikodym) và phép đổi xác suất (@def:pexp-change-measure). Từ P4: bản sửa đổi càdlàg (@thm:ctm-cadlag), định lý dừng tùy chọn (@thm:ctm-optional-stopping), định lý mở rộng Kolmogorov (@thm:kext-extension), nguyên lý phản xạ (@cor:ctm-maximum, @eq:ctm-bridge), cầu Brown (@def:gpr-bridge), chuyển động Brown có độ trôi thoát khỏi khoảng (@prop:ctm-wald, @eq:ctm-sup-drift) và các thời điểm chạm mức (@prop:ctm-first-passage). Mục liên hệ dùng phương pháp hợp lý cực đại của P2 (@def:mle-likelihood, @def:mle-mle, @def:mle-fisher-information, @thm:mle-cramer-rao, @def:mle-kl).

Bộ lọc $(\mathcal{F}_t)$ thỏa mãn các điều kiện thông thường (@def:ctm-usual-conditions), và $\mathcal{F}_\infty = \sigma(\bigcup_t \mathcal{F}_t)$. Các martingale địa phương đều liên tục. Hai độ đo tương đương trên một σ-đại số, viết là $\mathbb{Q} \sim \mathbb{P}$, nếu mỗi độ đo liên tục tuyệt đối đối với độ đo kia. $\mathbb{E}$ là trung bình dưới $\mathbb{P}$, và $\mathbb{E}_{\mathbb{Q}}$ là trung bình dưới $\mathbb{Q}$. Chữ $\theta$ là một độ trôi mà định lý Girsanov khử đi, và $\operatorname{sgn}(x) = 1$ với $x > 0$, $\operatorname{sgn}(x) = -1$ với $x \le 0$, như trong Chương 4.
