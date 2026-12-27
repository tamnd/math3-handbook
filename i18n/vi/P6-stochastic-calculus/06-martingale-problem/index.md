---
title: Nghiệm yếu và bài toán martingale
source: content/P6-stochastic-calculus/06-martingale-problem/index.md
source_hash: "a2902535"
translator: agent
reviewed_by: ""
---

Chương 5 đã giải một phương trình trên một không gian cho trước với một chuyển động Brown $B$ cho trước, và nghiệm được dựng từ $B$ bằng phép lặp Picard. Một số phương trình không có nghiệm như vậy, nhưng vẫn mô tả một quá trình một cách rõ ràng. Phương trình đơn giản nhất loại này là phương trình Tanaka $dX_t = \operatorname{sgn}(X_t) \, dB_t$ xuất phát từ $0$. Mọi nghiệm đều là chuyển động Brown, nên phân phối của nghiệm là xác định, nhưng không nghiệm nào là một hàm của $B$. Chương này coi không gian và chuyển động Brown là một phần của nghiệm. Một nghiệm yếu như vậy được đánh giá qua phân phối của nó. @fig:wsol-weak-strong cho thấy trong mỗi trường hợp cái gì được cho và cái gì phải tìm.

::: figure fig:wsol-weak-strong {fig=p6-wsol-weak-strong width=0.95}
Cái được cho và cái phải tìm. Với nghiệm mạnh, không gian, chuyển động Brown $B$ và giá trị ban đầu $\xi$ là dữ liệu, và phải tìm $X$ trên không gian đó. Với nghiệm yếu, chỉ các hệ số và phân phối của giá trị ban đầu là dữ liệu, còn không gian và $B$ là một phần của lời giải.
:::

Hai định lý nối các nghiệm yếu với các nghiệm mạnh. Nếu hai nghiệm trên cùng một không gian với cùng một $B$ luôn trùng nhau, thì một nghiệm yếu đã là nghiệm mạnh, và phân phối của nó là duy nhất (Mục 6.3). Theo hướng khác, một phân phối trên không gian quỹ đạo là phân phối của một nghiệm khi và chỉ khi một số quá trình, được dựng chỉ từ các hệ số, là martingale (Mục 6.4). Bài toán martingale này hoàn toàn không cần đến chuyển động Brown. Sau đó, sự hội tụ yếu của các phân phối cho nghiệm khi các hệ số chỉ liên tục (Mục 6.5), và một phương trình lùi cho tính duy nhất (Mục 6.6). Một bài toán martingale đặt chỉnh cho một quá trình Markov mạnh (Mục 6.7). Mục 6.8 trở lại với phương trình Tanaka.

## Mục tiêu

Sau chương này, bạn có thể:

- phân biệt nghiệm yếu với nghiệm mạnh, và tính duy nhất theo quỹ đạo với tính duy nhất theo phân phối;
- chứng minh định lý Yamada-Watanabe bằng cách đặt hai nghiệm trên cùng một không gian;
- phát biểu bài toán martingale của một phương trình, và chuyển qua lại giữa các nghiệm của nó và các nghiệm yếu;
- chứng minh rằng một phương trình có các hệ số liên tục và bị chặn, với hệ số khuếch tán khả nghịch, có nghiệm yếu, nhờ lược đồ Euler-Maruyama và tính chặt;
- chứng minh tính duy nhất theo phân phối từ một phương trình lùi, và tính Markov mạnh từ tính duy nhất;
- chứng tỏ rằng phương trình Tanaka có nghiệm yếu và tính duy nhất theo phân phối, nhưng không có tính duy nhất theo quỹ đạo.

## Kiến thức cần có

Từ Chương 1: martingale địa phương (@def:qvs-local-martingale), martingale địa phương có biến phân hữu hạn (@thm:qvs-fv-constant), móc và biến phân bậc hai chéo (@thm:qvs-bracket, @def:qvs-covariation, @cor:qvs-bracket-zero) và chuẩn của $\mathbb{H}^2$ (@prop:qvs-h2-bracket). Từ Chương 2: tích phân và các quy tắc của nó (@thm:itoi-integral, @prop:itoi-stopping, @eq:itoi-associativity, @cor:itoi-isometry) và tích phân theo một semimartingale (@def:itoi-semimartingale-integral). Từ Chương 3: công thức Itô (@thm:itof-ito, @cor:itof-time). Từ Chương 4: đặc trưng Lévy (@thm:bdg-levy) và các bất đẳng thức Burkholder-Davis-Gundy (@thm:bdg-bdg). Từ Chương 5: phương trình (@def:ssde-sde), nghiệm mạnh (@def:ssde-strong-solution), tính duy nhất theo quỹ đạo (@def:ssde-pathwise-uniqueness) và lược đồ Euler-Maruyama (@def:ssde-euler-maruyama). Từ P3: phân phối có điều kiện chính quy (@thm:cexp-regular-exists) và định lý Prokhorov (@thm:wconv-prokhorov). Từ P4: tính chặt trên không gian quỹ đạo (@thm:dnsk-tightness), định lý Kolmogorov-Chentsov (@thm:bmc-kolmogorov-chentsov), định lý dừng tùy chọn (@thm:ctm-optional-stopping) và tính Markov mạnh của chuyển động Brown (@thm:ctm-strong-markov).

Các hệ số không phụ thuộc vào thời gian: $b \colon \mathbb{R}^d \to \mathbb{R}^d$ và $\sigma \colon \mathbb{R}^d \to \mathbb{R}^{d \times m}$ là các hàm Borel, và phương trình là
$$ dX_t = b(X_t) \, dt + \sigma(X_t) \, dB_t . $$ {#eq:wsol-sde}
Không gian $C^d = C([0, \infty), \mathbb{R}^d)$ có mêtric $\rho(x, y) = \sum_{n \ge 1} 2^{-n} \min(1, \sup_{t \le n} \lvert x(t) - y(t) \rvert)$ của sự hội tụ đều trên các đoạn compact. Đây là một không gian mêtric đầy đủ và khả li, và σ-đại số Borel $\mathcal{C}$ của nó được sinh bởi các tọa độ $X_t(x) = x(t)$. Quá trình tọa độ $X$ có bộ lọc $\mathcal{C}_t = \sigma(X_s : s \le t)$, và $\mathbb{W}$ là độ đo Wiener trên $C^m$, tức là phân phối của một chuyển động Brown trong $\mathbb{R}^m$ xuất phát từ $0$. Các bộ lọc thỏa mãn các điều kiện thông thường (@def:ctm-usual-conditions), và $\operatorname{sgn}(x) = 1$ với $x > 0$, $\operatorname{sgn}(x) = -1$ với $x \le 0$, như trong Chương 4.
