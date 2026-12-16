---
title: Tóm tắt
source: content/N3-real-analysis/12-bounded-variation/summary.md
source_hash: "a9bf9e5f"
translator: agent
reviewed_by: ""
---

- Biến phân toàn phần $V_a^b(f)$ là cận trên đúng của các tổng $\sum |f(x_i) - f(x_{i-1})|$ trên mọi phân hoạch (@def:bv-variation), và $f$ có biến phân bị chặn khi nó hữu hạn (@def:bv-bounded-variation). Các hàm đơn điệu và các hàm Lipschitz có biến phân bị chặn, và $V_a^b(f) = \int_a^b |f'|$ với $f$ có đạo hàm liên tục (@prop:bv-lipschitz). Hàm $x \sin(1/x)$ liên tục trên $[0, 1]$ nhưng có biến phân vô hạn (@ex:bv-xsin). Biến phân cộng tính theo khoảng (@prop:bv-additive), và nó là giới hạn của các tổng khi đường kính dần tới $0$ nếu $f$ liên tục (@prop:bv-mesh-limit, @alg:bv-variation).
- Hàm biến phân $v(x) = V_a^x(f)$ (@def:bv-variation-function) cho phân tích Jordan: một hàm có biến phân bị chặn đúng khi nó là hiệu của hai hàm tăng, $p = \frac12 (v + f - f(a))$ và $n = \frac12 (v - f + f(a))$ (@thm:bv-jordan). Hàm $v$ liên tục tại những chỗ $f$ liên tục (@prop:bv-variation-continuous).
- Một hàm tăng có nhiều nhất đếm được bước nhảy, và tổng của chúng không vượt quá lượng tăng của hàm (@lem:bv-jump-sum). Nó là tổng của hàm bước nhảy của nó và một hàm liên tục tăng (@def:bv-jump-function, @thm:bv-jumps).
- Hàm Cantor là điểm bất động của một ánh xạ co của $C[0, 1]$ (@eq:bv-cantor-equation). Nó liên tục và tăng từ $0$ tới $1$, nhưng là hằng trên mỗi khoảng bị bỏ đi khi dựng tập Cantor (@prop:bv-cantor-function).
- Tích phân Riemann-Stieltjes $\int_a^b f \, d\alpha$ là giới hạn của các tổng $\sum f(t_i)(\alpha(x_i) - \alpha(x_{i-1}))$ khi đường kính dần tới $0$ (@def:bv-rs-sum, @def:bv-rs-integral). Một hàm tích phân theo dạng bậc thang cho một tổng hữu hạn (@prop:bv-step-integrator), và một hàm tích phân theo có đạo hàm liên tục cho $\int f \alpha' \, dx$ (@prop:bv-smooth-integrator). Với $\alpha$ tăng, tổng trên và tổng dưới quyết định sự tồn tại (@prop:bv-darboux-criterion).
- Tích phân tồn tại với $f$ liên tục và $\alpha$ có biến phân bị chặn (@thm:bv-rs-exists), với $|\int f \, d\alpha| \le \lVert f \rVert_\infty V_a^b(\alpha)$ (@prop:bv-rs-bound). Nó cộng tính theo khoảng (@prop:bv-rs-additive), nó thỏa mãn $\int f \, d\alpha + \int \alpha \, df = f(b)\alpha(b) - f(a)\alpha(a)$ (@thm:bv-parts), và nó cho phép đổi biến (@prop:bv-change-variables).
- Giá trị trung bình của một đại lượng ngẫu nhiên có hàm phân phối $F$ là $\int g \, dF$, cho các phân phối rời rạc, liên tục và hỗn hợp như nhau (@eq:bv-mean, @ex:bv-mixed-distribution). Công thức lấy tổng của Abel là tích phân từng phần với một hàm tích phân theo dạng bậc thang (@prop:bv-abel-summation), và nó cho $0 \le H_N - \ln N - \gamma \le 1/N$ (@ex:bv-harmonic). Định lý giá trị trung bình thứ hai chặn $\int_a^b \sin(x)/x \, dx$ bởi $4/a$ (@prop:bv-second-mean-value).
- Một phiếm hàm tuyến tính dương $\Lambda$ trên $C[a, b]$ là tích phân theo một hàm tăng có biến phân $\Lambda(1)$ (@prop:bv-riesz-positive). Định lý biểu diễn Riesz: mỗi phiếm hàm tuyến tính bị chặn trên $C[a, b]$ là tích phân theo một hàm có biến phân bị chặn, với biến phân bằng chuẩn (@thm:bv-riesz).
