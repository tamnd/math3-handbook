---
title: Tóm tắt
source: content/C23-mathematical-biology/02-competing-species/summary.md
source_hash: "145ee8c2"
translator: agent
reviewed_by: ""
---

- Hai loài cạnh tranh ở dạng đã đổi thang là $x' = x(1 - x - ay)$, $y' = \rho y(1 - y - bx)$ với $a, b, \rho > 0$ (@eq:lvco-scaling, @def:lvco-competition). Với $x(0), y(0) > 0$: nếu $a < 1 < b$ thì loài thứ nhất thắng, nếu $b < 1 < a$ thì loài thứ hai thắng, nếu $a, b < 1$ thì nghiệm dần tới $E$, và nếu $a, b > 1$ thì đường cong ổn định của điểm yên ngựa $E$ chia các điểm xuất phát (@thm:lvco-two-competitors). Tốc độ $\rho$ không có vai trò gì (@ex:lvco-slow-winner).
- Với một hệ cạnh tranh hoặc hợp tác lớp $C^1$ trên một tập mở của mặt phẳng, một nghiệm tồn tại với mọi $t \ge 0$ có cả hai tọa độ đơn điệu từ một thời điểm trở đi (@def:lvco-competitive-system, @thm:lvco-planar-monotone). Vậy một nghiệm bị chặn có giới hạn, giới hạn ấy là một điểm cân bằng tại đó trường mở rộng được một cách liên tục, và không có quỹ đạo tuần hoàn (@cor:lvco-planar-convergence).
- Cho $n$ loài có điểm xuất phát dương tăng trưởng theo $x_i' = x_i(\sum_j b_{ij} R_j(t) - m_i)$ với $R$ liên tục, và cho chúng bị chặn. Nếu $\mathbf{m}$ không thuộc không gian cột của $B$ thì $\min_i x_i(t) \to 0$ (@thm:lvco-exclusion). Lấy một tài nguyên với mọi $b_i, m_i > 0$, và cho $m_1/b_1 < m_i/b_i$ với mọi $i \ne 1$ (@thm:lvco-one-resource). Nếu $x_1$ bị chặn thì mọi loài khác dần tới $0$ với tốc độ mũ.
- Với $x_i' = x_i(\mathbf{r} + A\mathbf{x})_i$, một nghiệm với $0 < \delta \le x_i(t) \le M$ với mọi $i$ và mọi $t \ge 0$ có các trung bình theo thời gian mà các điểm giới hạn của chúng là điểm cân bằng trong, và các trung bình ấy dần tới $-A^{-1}\mathbf{r}$ nếu $A$ khả nghịch (@def:lvco-general, @prop:lvco-averages). Nếu không có điểm cân bằng trong, thì tồn tại một vectơ $\mathbf{c}$ với $\mathbf{c}^{\mathsf T}(\mathbf{r} + A\mathbf{x}) < 0$ trên $\mathbb{R}^n_{>0}$, và một nghiệm dương tồn tại với mọi $t \ge 0$ không có điểm giới hạn nào trong $\mathbb{R}^n_{>0}$ (@lem:lvco-separation, @thm:lvco-no-inner-equilibrium).
- Với một điểm cân bằng trong $\mathbf{x}^*$ và các trọng số $w_i > 0$, hàm $V$ của @eq:lvco-volterra-function có $\dot V = \frac12 (\mathbf{x} - \mathbf{x}^*)^{\mathsf T}(DA + A^{\mathsf T}D)(\mathbf{x} - \mathbf{x}^*)$. Nếu ma trận này xác định âm thì $\mathbf{x}^*$ hút toàn bộ $\mathbb{R}^n_{>0}$; nếu nó nửa xác định âm thì $\mathbf{x}^*$ ổn định và nguyên lý LaSalle áp dụng được (@thm:lvco-global-stability). Với một vật săn mồi có con mồi tăng trưởng logistic và các điểm xuất phát dương, vật săn mồi sống sót tại một điểm cân bằng trong ổn định khi và chỉ khi $K > d/\sigma$ (@cor:lvco-predator-capacity).
- Lấy mô hình Rosenzweig-MacArthur với $K > 0$, $m > d > 0$ và $\hat x = d/(m - d)$ (@def:lvco-rosenzweig-macarthur, @thm:lvco-rosenzweig). Với $\hat x \ge K$, mọi nghiệm với $x(0) > 0$ dần tới $(K, 0)$. Với $(K - 1)/2 \le \hat x < K$, điểm cân bằng $E$ hút góc phần tư mở. Với $\hat x < (K - 1)/2$, mọi điểm xuất phát dương khác $E$ đều dần tới một quỹ đạo tuần hoàn. Một $K$ lớn hơn chuyển hệ từ trạng thái nghỉ sang các chu trình, và đây là nghịch lý làm giàu (@ex:lvco-enrichment).
- Trong hệ May-Leonard, tỉ số $P/S^3$ có đạo hàm $(P/S^4)(1 - (\alpha + \beta)/2) \sum_{i<j}(x_i - x_j)^2$ (@def:lvco-may-leonard, @lem:lvco-cyclic-identity). Lấy một điểm xuất phát dương (@thm:lvco-may-leonard). Nếu $\alpha + \beta < 2$ thì nghiệm dần tới $\mathbf{x}^*$. Nếu $\alpha + \beta = 2$ và $\alpha \ne \beta$ thì một nghiệm nằm ngoài đường chéo dần tới quỹ đạo tuần hoàn $S = 1$, $P = c$. Nếu $\alpha + \beta > 2$ thì ngoài đường chéo $P \to 0$, và với $\beta < 1 < \alpha$, tập giới hạn là chu trình dị luân $\Gamma$. Với $\alpha = 1.4$ và $\beta = 0.8$, các thời gian chờ đã tính gần các điểm yên ngựa tăng theo các hệ số tiến tới $(\alpha - 1)/(1 - \beta) = 2$; @sec:lvco-may-leonard cho một lý do của điều này, không phải một chứng minh.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x, y$ | cỡ của hai loài tại thời điểm t, là các số thực | @sec:lvco-opening |
| $a, b$ | các số cạnh tranh đã đổi thang của hai loài cạnh tranh | @sec:lvco-opening |
| $\rho$ | tỉ số của các tốc độ tăng trưởng của hai loài cạnh tranh | @sec:lvco-opening |
| $E$ | điểm cân bằng trong của một mô hình phẳng | @sec:lvco-two-competitors |
| $R_j$ | mức của tài nguyên j tại thời điểm t | @sec:lvco-exclusion |
| $b_{ij}$ | tốc độ mà loài i biến tài nguyên j thành tăng trưởng | @sec:lvco-exclusion |
| $m$ | vectơ các tốc độ chết trong mô hình tài nguyên; trong mô hình săn mồi, tốc độ ăn lớn nhất | @sec:lvco-exclusion |
| $q$ | tốc độ pha loãng của một bình nuôi cấy liên tục | @sec:lvco-exclusion |
| $\mathbf{r}, A$ | các tốc độ tăng trưởng và ma trận tương tác của một hệ Lotka-Volterra n loài | @sec:lvco-averages |
| $\mathbf{x}^*$ | một điểm cân bằng trong, với mọi tọa độ dương | @sec:lvco-averages |
| $\mathbb{R}^n_{>0}$ | góc tọa độ mở, tập các điểm có mọi tọa độ dương | @sec:lvco-averages |
| $w_i$ | các trọng số của hàm Lyapunov, với $D$ là ma trận đường chéo của chúng | @sec:lvco-lyapunov |
| $\sigma$ | tốc độ mà con mồi bị ăn biến thành vật săn mồi | @sec:lvco-lyapunov |
| $d$ | tốc độ chết của một vật săn mồi | @sec:lvco-lyapunov |
| $h$ | đáp ứng chức năng $x/(1 + x)$ | @sec:lvco-rosenzweig-macarthur |
| $\hat x$ | mức con mồi hòa vốn của vật săn mồi | @sec:lvco-rosenzweig-macarthur |
| $\psi$ | hàm Dulac của mô hình Rosenzweig-MacArthur | @sec:lvco-rosenzweig-macarthur |
| $\alpha, \beta$ | ảnh hưởng của loài kế tiếp và ảnh hưởng của loài kế tiếp thứ hai trong hệ May-Leonard | @sec:lvco-may-leonard |
| $S, P$ | tổng và tích của ba cỡ | @sec:lvco-may-leonard |
| $\Gamma$ | chu trình dị luân của hệ May-Leonard | @sec:lvco-may-leonard |
