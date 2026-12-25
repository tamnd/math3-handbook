---
title: Công thức Itô
source: content/P6-stochastic-calculus/03-ito-formula/index.md
source_hash: "685c8cfe"
translator: agent
reviewed_by: ""
---

Quy tắc dây chuyền của phép tính vi tích phân thông thường không còn đúng dọc theo một quỹ đạo Brown. Với một hàm $f$ thuộc $C^2$, quá trình $f(B_t)$ không bằng $f(B_0) + \int_0^t f'(B_s) \, dB_s$: nó có thêm số hạng $\frac12 \int_0^t f''(B_s) \, ds$, vì tổng các bình phương số gia của $B$ bằng thời gian đã trôi qua chứ không bằng $0$. Với $f(x) = x^2$, đây là đẳng thức $B_t^2 = 2 \int_0^t B \, dB + t$ của Chương 2, và @fig:itof-taylor cho thấy khoảng chênh lệch với $f(x) = e^x$ dọc theo một quỹ đạo. Công thức Itô cho số hạng thêm này với mọi hàm thuộc $C^2$ và mọi semimartingale liên tục, với số chiều tùy ý. Đó là quy tắc tính toán của cả cuốn sách.

::: figure fig:itof-taylor {fig=p6-itof-taylor width=0.95}
(a) Quỹ đạo của @ex:itof-exp. (b) Độ thay đổi $e^{B_t} - 1$ (nét liền), dự đoán $\int_0^t e^{B} \, dB$ của quy tắc dây chuyền (nét đứt), và dự đoán đó cộng với $\frac12 \int_0^t e^{B} \, ds$ (nét chấm, gần như khuất dưới đường nét liền), đường này bám theo đường nét liền. Khoảng cách giữa đường nét liền và đường nét đứt tăng như $\frac12 \int_0^t e^{B_s} \, ds$.
:::

Chương này chứng minh quy tắc tích trước, từ các tổng dọc theo phân hoạch (Mục 3.2). Trường hợp đa thức suy ra bằng quy nạp, và trường hợp mọi hàm thuộc $C^2$ suy ra bằng xấp xỉ (Mục 3.3). Thời gian xuất hiện trong Mục 3.4, mục này nối chuyển động Brown với phương trình truyền nhiệt và với các hàm điều hòa. Mục 3.5 giải phương trình tuyến tính $Z = 1 + \int Z \, dX$ bằng hàm mũ ngẫu nhiên. Mục 3.6 viết khoảng cách từ một chuyển động Brown trong $\mathbb{R}^d$ tới $0$ dưới dạng nghiệm của một phương trình, và Mục 3.7 tính các mômen của chuyển động Brown mà không cần đến mật độ nào.

## Mục tiêu

Sau chương này, bạn có thể:

- tính vi phân của tích hai semimartingale liên tục;
- áp dụng công thức Itô nhiều biến, với bảng $dB^i \, dB^j = \delta_{ij} \, dt$;
- xác định khi nào $f(t, B_t)$ là một martingale địa phương, và tìm các đa thức không-thời gian;
- giải $Z = 1 + \int Z \, dX$, và xác định khi nào nghiệm là một martingale;
- rút ra phương trình của một quá trình Bessel, và chứng minh rằng các điểm là tập cực khi $d \ge 2$;
- tính các mômen của $B_t$ và các mômen mũ của nó từ các phương trình cho trung bình.

## Kiến thức cần có

Từ Chương 1: các martingale địa phương và tính chất siêu martingale (@def:qvs-local-martingale, @prop:qvs-supermartingale), các martingale địa phương ngặt (@def:qvs-strict) và @ex:qvs-inverse-norm, các martingale địa phương có biến phân hữu hạn (@thm:qvs-fv-constant), biến phân bậc hai chéo (@def:qvs-covariation) và móc của một semimartingale (@thm:qvs-semimartingale-bracket). Từ Chương 2: tích phân theo một semimartingale (@def:itoi-semimartingale-integral), các quy tắc của nó (@prop:itoi-stopping), hội tụ bị trội (@thm:itoi-dominated), các tổng trái (@prop:itoi-riemann) và quy tắc bình phương (@eq:itoi-square). Từ P4: chuyển động Brown trong $\mathbb{R}^d$ (@def:bmc-brownian-rd), công thức Dynkin (@thm:ctm-dynkin) và tính hồi quy của chuyển động Brown (@prop:ctm-recurrence). Từ N3: các nhân Landau (@lem:sw-landau-kernel).

Bộ lọc $(\mathcal{F}_t)$ thỏa mãn các điều kiện thông thường (@def:ctm-usual-conditions), và $B$ là một chuyển động Brown đối với $(\mathcal{F}_t)$, trong $\mathbb{R}$ hoặc trong $\mathbb{R}^d$ với các thành phần $B^1, \dots, B^d$. Các semimartingale đều được hiểu là liên tục, và $X = X_0 + M + A$ là phân tích của @def:qvs-semimartingale. Với một hàm $f$ trên một tập mở của $\mathbb{R}^d$, $\partial_i f$ và $\partial_{ij} f$ là các đạo hàm riêng cấp một và cấp hai của nó, $\nabla f$ là gradient và $\Delta f = \sum_i \partial_{ii} f$ là Laplacian.
