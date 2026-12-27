---
title: "Biểu diễn martingale"
source: content/P6-stochastic-calculus/08-martingale-representation/index.md
source_hash: "97e9a359"
translator: agent
reviewed_by: ""
---

Chương 2 đã xây dựng tích phân $\int H \, dB$ từ một quá trình $H$. Chương này đi theo chiều ngược lại. Lấy một biến $F$ phụ thuộc vào quỹ đạo của một chuyển động Brown $B$ cho đến thời điểm $T$, chẳng hạn $B_T^3$ hay dấu của $B_T$. Có phải $F$ là một hằng số cộng với một tích phân $\int_0^T H \, dB$ không, và $H$ là quá trình nào? Với bộ lọc của $B$, câu trả lời là có cho mọi $F$ bình phương khả tích, với một $H$ duy nhất. Mục 8.1 tìm $H$ cho $B_1^3$ bằng cách tính tay.

Đó là nội dung của định lý Itô trong Mục 8.2. Chứng minh của nó ngắn: nhờ phép đẳng cự, các biến biểu diễn được lập thành một không gian con đóng, còn các hàm mũ của Chương 3 nằm trong không gian con đó và có bao tuyến tính trù mật (@fig:mrep-dense).

::: figure fig:mrep-dense {fig=p6-mrep-dense width=0.95 panels=2}
(a) Các biến biểu diễn được $R$ lập thành một không gian con đóng của $L^2(\mathcal{F}_T)$, ở đây được vẽ là một mặt phẳng, trong đó có các hàm mũ của các hàm bậc thang. Một biến $Z$ trực giao với $R$ vuông góc với mặt phẳng. (b) Các bước của chứng minh: các hàm mũ nằm trong $R$ theo công thức Itô, $R$ đóng nhờ phép đẳng cự, và một $Z$ trực giao với các hàm mũ thì bằng $0$.
:::

Mục 8.3 chứng tỏ rằng mọi martingale đối với bộ lọc của $B$ là một tích phân theo $B$, và do đó liên tục. Mục 8.4 tách không gian các biến bình phương khả tích thành các hỗn loạn Wiener trực giao gồm các tích phân bội; trên $[0, 1]$, các thành phần của một hàm của $B_1$ cho các hệ số Hermite của hàm đó. Mục 8.5 chỉ rõ hàm dưới dấu tích phân bằng một đạo hàm dọc theo quỹ đạo, đó là công thức Clark-Ocone. Mục 8.6 chứng tỏ rằng các thời điểm dừng của bộ lọc Brown là khả đoán, và việc thêm một đồng xu vào bộ lọc làm cho định lý biểu diễn không còn đúng.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm hàm dưới dấu tích phân của một phiếm hàm của $B_1$ từ $\mathbb{E}[F \mid \mathcal{F}_s]$ và công thức Itô;
- chứng minh định lý biểu diễn Itô, và chứng minh rằng mọi martingale địa phương của bộ lọc Brown là một tích phân;
- khai triển một biến theo các hỗn loạn Wiener, và nối $I_n$ trên $[0, 1]$ với $\mathrm{He}_n(B_1)$;
- tính một đạo hàm Malliavin và hàm dưới dấu tích phân của công thức Clark-Ocone;
- chứng tỏ rằng các thời điểm dừng của bộ lọc Brown là khả đoán, và một bộ lọc lớn hơn có thể có những martingale không phải là tích phân theo $B$.

## Kiến thức cần có

Từ Chương 1: martingale địa phương (@def:qvs-local-martingale) và $\mathbb{H}^2$ (@prop:qvs-h2-bracket). Từ Chương 2: tích phân và phép đẳng cự của nó (@thm:itoi-integral, @cor:itoi-isometry), phép dừng (@prop:itoi-stopping), phép địa phương hóa (@eq:itoi-localization) và tính kết hợp (@eq:itoi-associativity). Từ Chương 3: công thức Itô có biến thời gian (@cor:itof-time), phương trình truyền nhiệt ngược (@prop:itof-heat), các đa thức $H_n(t, x)$ (@ex:itof-space-time) và hàm mũ ngẫu nhiên (@thm:itof-exponential). Từ P3: @prop:chf-vector-uniqueness. Từ P4: @def:ctm-usual-conditions, @thm:ctm-cadlag, @prop:ctm-doob và @thm:ctm-optional-stopping. Từ N6: @thm:salg-pi-lambda, @thm:mct-dominated, @thm:mct-parameter-derivative và @thm:lsp-dense. Từ N7: @thm:hilb-decomposition.

Trong suốt chương, $T > 0$, $B$ là một chuyển động Brown trong $\mathbb{R}$ xuất phát từ $0$ trên một không gian xác suất đầy đủ $(\Omega, \mathcal{F}, \mathbb{P})$, và $(\mathcal{F}_t)$ là bộ lọc Brown của nó (@def:mrep-brownian-filtration). Mục 8.1 chỉ cần $B$ là một chuyển động Brown đối với $(\mathcal{F}_t)$. $L^2(\mathcal{F}_T)$ là không gian các biến bình phương khả tích và $\mathcal{F}_T$-đo được. $L^2(B^T)$ là không gian $L^2(M)$ của @eq:itoi-l2-norm với $M = B^T$: các quá trình $H$ đo được lũy tiến trên $[0, T]$ với $\mathbb{E} \int_0^T H_s^2 \, ds < \infty$. $\varphi$ và $\Phi$ là mật độ và hàm phân phối của $N(0, 1)$, còn $H_n(t, x)$ là các đa thức của @eq:itof-space-time.
