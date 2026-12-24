---
title: "Tóm tắt"
source: content/N11-elliptic-equations/07-lp-estimates/summary.md
source_hash: "e72adfbd"
translator: agent
reviewed_by: ""
---

- Với $p = 2$, các tích phân của $|D^2 u|^2$ và $(\Delta u)^2$ bằng nhau. Với $p = 1$ và $p = \infty$, không hằng số nào chặn $\lVert \partial_{12} u \rVert_p$ theo $\lVert \Delta u \rVert_p$. Các ví dụ là $\Phi$ và $xy \log r$ (@prop:ecz-endpoint).
- Các hình lập phương dừng của $f$ ở mức $t$ có trung bình nằm giữa $t$ và $2^n t$, và $|f| \le t$ ở ngoài. Vậy $f = g + b$ với một phần bị chặn $g$ và một phần $b$ có trung bình $0$ trên mỗi hình lập phương (@lem:ecz-stopping-cubes).
- $T$ biến $-\Delta u$ thành $\partial_{ij} u$. Nó bị chặn trên $L^2$ theo định lý Plancherel, và các hàm có trung bình $0$ có ảnh nhỏ ở xa (@lem:ecz-cancellation). Từ đó ta được $|\{ |Tf| > t \}| \le C \lVert f \rVert_1 / t$ (@thm:ecz-weak-bound).
- Nội suy và đối ngẫu cho ta $\lVert D^2 u \rVert_p \le C \lVert \Delta u \rVert_p$ với $1 < p < \infty$ (@thm:ecz-inequality). Điều tương tự đúng với hệ số hằng và trong nửa không gian (@lem:ecz-half-space).
- Phép đóng băng dùng được nếu các hệ số cấp cao nhất liên tục. Ở bên trong, $\lVert u \rVert_{W^{2,p}(V)} \le C (\lVert u \rVert_p + \lVert f \rVert_p)$ (@thm:ecz-interior). Với biên thuộc lớp $C^2$ và vết $0$, điều này đúng trong toàn bộ $U$ (@thm:ecz-global). Khi không có tính liên tục, tính duy nhất có thể sai (@pit:ecz-discontinuous).
- $-\Delta$ là một đẳng cấu từ $W^{2,p}(U) \cap W_0^{1,p}(U)$ lên $L^p(U)$ với $U$ trơn và bị chặn (@thm:ecz-solvability). Một góc lớn hơn $\pi$ phá hỏng điều này.
- $T$ biến các hàm bị chặn thành các hàm có dao độ trung bình bị chặn (@prop:ecz-bounded-oscillation), và với các hàm này, hàm mũ của một bội đủ nhỏ của chúng là khả tích (@lem:ecz-exponential).
- Nếu trung bình của $g^q$ trên mỗi hình cầu không vượt quá một hằng số nhân với lũy thừa bậc $q$ của trung bình của $g$ trên hình cầu cùng tâm có bán kính gấp đôi, thì $g$ thuộc $L^{q + \varepsilon}$ (@lem:ecz-gehring). Vậy gradient của một nghiệm yếu thuộc $L^p$ với một số $p > 2$, với mọi hệ số bị chặn và đo được (@thm:ecz-meyers). Trong mặt phẳng, các nghiệm liên tục Hölder (@cor:ecz-plane).
- Trên một lưới, các hình lập phương dừng là một phép đệ quy ngắn (@alg:ecz-cubes), và biến đổi Fourier nhanh cho ta mọi đạo hàm cấp hai từ vế phải (@alg:ecz-symbol).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T$ | toán tử đưa $f$ tới một đạo hàm cấp hai của nghiệm $u$ của $-\Delta u = f$ | @sec:ecz-weak-bound |
| $K$ | nhân của $T$, một đạo hàm cấp hai của nghiệm cơ bản | @sec:ecz-weak-bound |
| $m$ | nhân tử của $T$, một hàm của hướng của tần số | @sec:ecz-weak-bound |
| $f_Q$ | trung bình của $f$ trên hình lập phương $Q$ | @sec:ecz-cubes |
| $\mathbb{R}^n_+$ | nửa không gian mở gồm các điểm của $\mathbb{R}^n$ có tọa độ cuối dương | @sec:ecz-inequality |
| $\omega$ | môđun liên tục của các hệ số cấp cao nhất | @sec:ecz-variable |
| $\Lambda$ | một cận cho các hệ số cấp thấp của một toán tử | @sec:ecz-variable |
| $M$ | một cận cho dao độ trung bình hoặc hằng số của một bất đẳng thức Hölder ngược | @sec:ecz-oscillation |
