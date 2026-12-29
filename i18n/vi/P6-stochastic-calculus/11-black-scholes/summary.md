---
title: Tóm tắt
source: content/P6-stochastic-calculus/11-black-scholes/summary.md
source_hash: "ce217eea"
translator: agent
reviewed_by: ""
---

- Một quyền chọn mua với giá thực hiện $100$ và còn một năm, trên một cổ phiếu ở mức $100$ với lãi suất $0.05$ và độ biến động $0.2$, có giá $10.4506$, dù tỉ suất sinh lợi trung bình của cổ phiếu là bao nhiêu (@ex:bsm-opening-price). Trung bình chiết khấu của khoản chi trả dưới $\mathbb{P}$ với $\mu = 0.1$ sẽ cho $13.950$.
- Một chiến lược $(\xi, \psi)$ là tự tài trợ khi giá trị của nó chỉ thay đổi theo các khoản lãi của cổ phiếu và trái phiếu (@def:bsm-self-financing), và khi đó giá trị chiết khấu của nó là $V_0 + \int \xi \, d\widetilde S$ (@prop:bsm-discounted). Một cơ hội kinh doanh chênh lệch giá là một chiến lược chấp nhận được, bắt đầu từ $0$, có giá trị cuối $\ge 0$ và dương với xác suất dương (@def:bsm-arbitrage).
- Với $\theta = (\mu - r)/\sigma$, độ đo $\mathbb{Q} = \mathcal{E}(-\theta B)_T \cdot \mathbb{P}$ làm cho giá chiết khấu của cổ phiếu trở thành một martingale (@prop:bsm-emm), do đó thị trường không có cơ hội kinh doanh chênh lệch giá (@thm:bsm-no-arbitrage). Dưới $\mathbb{Q}$, trung bình của $S_1$ là $105.13$ (@ex:bsm-mean-q).
- Mọi quyền lợi tài chính trong $L^2(\mathbb{Q})$ đều là giá trị cuối của một chiến lược tự tài trợ (@thm:bsm-complete), giá của nó là $e^{-rT} \mathbb{E}_{\mathbb{Q}} H$ (@cor:bsm-price), và $\mathbb{Q}$ là độ đo martingale tương đương duy nhất (@prop:bsm-unique-emm).
- Giá $v(t, x)$ của $h(S_T)$ là nghiệm của phương trình Black-Scholes, và phép phòng hộ giữ $\partial_x v$ cổ phiếu (@thm:bsm-pde). Với quyền chọn mua, điều này cho công thức $x \Phi(d_1) - K e^{-r \tau} \Phi(d_2)$ (@thm:bsm-formula), và quyền chọn bán có giá $5.5735$ theo hệ thức ngang giá (@prop:bsm-parity).
- Các hệ số Hy Lạp của quyền chọn mua là $\Delta = \Phi(d_1) = 0.6368$, $\Gamma = 0.01876$, $\nu = 37.524$ và $\Theta = -6.414$ (@prop:bsm-greeks). Một phép phòng hộ với độ biến động sai $s$ kết thúc với sai số $\frac12 \int_0^T e^{r(T - t)} \Gamma^s_t S_t^2 (s^2 - \sigma^2) \, dt$ (@prop:bsm-wrong-volatility), và trong chương trình, một phép phòng hộ tại $n$ thời điểm có sai số cỡ $n^{-1/2}$ (@ex:bsm-hedge-path).
- Giá quyền chọn mua tăng ngặt theo $\sigma$ từ $(x - K e^{-r \tau})^+$ đến $x$, nên mỗi giá nằm giữa có đúng một độ biến động ngụ ý (@prop:bsm-implied-unique). Một độ biến động địa phương khớp với một độ lệch của các độ biến động ngụ ý (@ex:bsm-cev), và công thức Dupire tìm lại nó từ các giá quyền chọn mua.
- Trong một thị trường một kỳ, không có cơ hội kinh doanh chênh lệch giá khi và chỉ khi có các giá trạng thái dương (@prop:bsm-state-prices). Một cổ phiếu đi từ $100$ đến $120$ hoặc $90$ cho các giá trạng thái $1/3$ và $2/3$, và giá quyền chọn mua $6.6667$ (@ex:bsm-binomial).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_t$ | giá của một cổ phiếu tại thời điểm $t$ | @sec:bsm-market |
| $\mu$ | tỉ suất sinh lợi của cổ phiếu | @sec:bsm-market |
| $r$ | lãi suất | @sec:bsm-market |
| $\sigma$ | một thời điểm dừng trong các Chương 1 đến 4 và 7 đến 9, hệ số khuếch tán trong các Chương 5, 6, 10 và 12, và độ biến động trong các Chương 10 và 11 | @sec:bsm-market |
| $\theta$ | giá thị trường của rủi ro $(\mu - r)/\sigma$ | @sec:bsm-emm |
| $V_t$ | giá trị của một danh mục đầu tư tự tài trợ tại thời điểm $t$ | @sec:bsm-market |
| $\mathbb{Q}$ | một độ đo xác suất thứ hai trên cùng một không gian, thường tương đương với $\mathbb{P}$ | @sec:bsm-emm |
| $\Delta$ | delta của một quyền chọn, đạo hàm của giá quyền chọn theo giá cổ phiếu | @sec:bsm-greeks |
| $\Gamma$ | gamma của một quyền chọn, đạo hàm bậc hai của giá quyền chọn theo giá cổ phiếu | @sec:bsm-greeks |
| $\nu$ | vega của một quyền chọn, đạo hàm của giá quyền chọn theo độ biến động | @sec:bsm-greeks |
| $\Theta$ | theta của một quyền chọn, đạo hàm của giá quyền chọn theo thời gian | @sec:bsm-greeks |
| $\Phi$ | hàm phân phối của phân phối chuẩn tắc | @sec:bsm-opening |
| $\varphi$ | mật độ chuẩn tắc | @sec:bsm-pde |
