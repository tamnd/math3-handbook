---
title: Mô hình Black-Scholes
source: content/P6-stochastic-calculus/11-black-scholes/index.md
source_hash: "d2440181"
translator: agent
reviewed_by: ""
---

Một cổ phiếu hôm nay có giá $100$, và một ngân hàng trả lãi với lãi suất $0.05$. Một quyền chọn mua cho quyền mua cổ phiếu với giá $100$ sau một năm. Nếu cổ phiếu biến động như một chuyển động Brown hình học với độ biến động $0.2$, thì giá hợp lý của quyền chọn mua là $10.4506$. Giá này như nhau với mọi tỉ suất sinh lợi trung bình của cổ phiếu (@fig:bsm-call). Chương này chứng minh điều đó và tìm giá của mọi quyền lợi tài chính thuộc loại này.

::: figure fig:bsm-call {fig=p6-bsm-call width=0.95}
Giá của quyền chọn mua với giá thực hiện $100$ theo giá cổ phiếu $S$ từ $60$ đến $140$, khi thời gian còn lại đến ngày đáo hạn là $1$ (đường trên cùng), $0.5$ và $0.1$, cùng với khoản chi trả $(S - 100)^+$ (nét đứt). Lãi suất là $0.05$ và độ biến động là $0.2$. Tại $S = 100$, ba giá là $10.4506$, $6.8887$ và $2.7737$. Khi thời gian còn lại giảm, các đường cong hạ dần xuống khoản chi trả.
:::

Phương pháp là sao chép quyền lợi tài chính bằng một danh mục đầu tư gồm cổ phiếu và trái phiếu. Mục 11.2 thiết lập thị trường và các chiến lược không cần thêm tiền sau thời điểm ban đầu. Mục 11.3 dùng định lý Girsanov để tìm một độ đo $\mathbb{Q}$ mà dưới nó giá chiết khấu của cổ phiếu là một martingale, rồi nhờ độ đo này chứng minh rằng thị trường không có cơ hội kinh doanh chênh lệch giá. Mục 11.4 dùng định lý biểu diễn Itô dưới $\mathbb{Q}$ để sao chép mọi quyền lợi tài chính bình phương khả tích, nên giá của quyền lợi đó là trung bình chiết khấu của nó dưới $\mathbb{Q}$. Mục 11.5 biến trung bình này thành một phương trình đạo hàm riêng và, với quyền chọn mua, thành công thức của Black và Scholes. Mục 11.6 tính các độ nhạy của giá và sai số của một phép phòng hộ, còn Mục 11.7 giải ngược công thức để tìm độ biến động. Mục 11.8 xem sự vắng mặt của cơ hội kinh doanh chênh lệch giá trong một thị trường một kỳ như một quan hệ đối ngẫu của quy hoạch tuyến tính.

## Mục tiêu

Sau chương này bạn có thể:

- thiết lập một thị trường gồm một trái phiếu và một cổ phiếu, và kiểm tra điều kiện tự tài trợ của một chiến lược;
- dựng độ đo martingale bằng định lý Girsanov, và chứng minh rằng thị trường không có cơ hội kinh doanh chênh lệch giá;
- sao chép một quyền lợi tài chính bằng định lý biểu diễn Itô, và chứng minh rằng độ đo martingale là duy nhất;
- suy ra phương trình và công thức của Black và Scholes, và tính các giá, hệ thức ngang giá mua-bán cùng các hệ số Hy Lạp;
- tính phần lãi của một phép phòng hộ dùng độ biến động sai, và mô phỏng sai số của một phép phòng hộ với thời gian rời rạc;
- tính một độ biến động ngụ ý, và giải thích một độ lệch của độ biến động bằng một độ biến động địa phương.

## Kiến thức cần có

Từ Chương 1: martingale địa phương bị chặn dưới và martingale địa phương bị trội (@prop:qvs-supermartingale), martingale địa phương có biến phân hữu hạn (@thm:qvs-fv-constant) và móc bằng không (@cor:qvs-bracket-zero). Từ Chương 2: tích phân địa phương (@eq:itoi-local-condition), tích phân theo một semimartingale (@def:itoi-semimartingale-integral) và các quy tắc của chúng (@prop:itoi-stopping, @eq:itoi-associativity). Từ Chương 3: quy tắc tích (@thm:itof-product), công thức Itô có thời gian (@cor:itof-time) và hàm mũ ngẫu nhiên (@thm:itof-exponential, @prop:itof-exp-bm). Từ Chương 5: chuyển động Brown hình học (@prop:ssde-gbm). Từ Chương 7: mật độ trên một bộ lọc (@def:girs-density-process, @prop:girs-bayes, @prop:girs-exponential-form) và định lý Girsanov (@thm:girs-girsanov, @cor:girs-brownian). Từ Chương 8: bộ lọc Brown (@def:mrep-brownian-filtration) và các định lý biểu diễn (@thm:mrep-ito, @thm:mrep-martingale). Từ N6: hội tụ đơn điệu và hội tụ bị trội (@thm:mct-monotone, @thm:mct-dominated), đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative) và định lý Radon-Nikodym (@thm:radn-radon-nikodym). Từ P3: kỳ vọng có điều kiện (@thm:cexp-properties, @prop:cexp-convergence). Từ P4: các điều kiện thông thường và các bản sửa đổi càdlàg (@def:ctm-usual-conditions, @thm:ctm-cadlag), bất đẳng thức Doob (@eq:ctm-doob-lp) và định lý dừng tùy chọn (@thm:ctm-optional-stopping).

Thời gian chạy trên $[0, T]$ với $T \in (0, \infty)$ cố định. Các chữ $r$, $\mu$ và $\sigma > 0$ lần lượt là lãi suất, tỉ suất sinh lợi và độ biến động, và $\theta = (\mu - r)/\sigma$. Chiến lược là $(\xi, \psi)$: $\xi_t$ cổ phiếu và $\psi_t$ đơn vị trái phiếu. Dấu ngã đánh dấu một giá chiết khấu, $\widetilde S_t = e^{-rt} S_t$. Như trong P3, $\Phi$ là hàm phân phối chuẩn tắc và $\varphi$ là mật độ của nó. Ta viết $x^+ = \max(x, 0)$.
