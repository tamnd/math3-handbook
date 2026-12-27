---
title: "Tóm tắt"
source: content/N24-integral-equations/04-abel-radon/summary.md
source_hash: "7289948f"
translator: agent
reviewed_by: ""
---

- Phương trình Abel $\int_0^t (t - s)^{-\alpha} u(s) \, ds = f(t)$ với $0 < \alpha < 1$ có nhiều nhất một nghiệm trong $L^1$. Ta nhân với $(x - t)^{\alpha - 1}$ và lấy tích phân, và chỉ còn lại $\int_0^x u$. Phương trình có nghiệm khi và chỉ khi $\int_0^x f(t) (x - t)^{\alpha - 1} \, dt$ liên tục tuyệt đối và có giá trị 0 tại 0 (@thm:abeq-inversion).
- Với $f$ liên tục tuyệt đối, nghiệm là một tích phân của $f'$ cộng với một số hạng chứa $f(0) \, t^{\alpha - 1}$ (@cor:abeq-smooth-data).
- Tích phân $J^\beta$ cấp $\beta$ cho thêm $\beta$ cấp độ trơn (@prop:abeq-smoothing). Các giá trị kỳ dị của $J^\beta$ nằm giữa hai bội của $n^{-\beta}$ (@thm:abeq-singular-values). Vậy phép nghịch đảo của $J^{1/2}$ chỉ xấu bằng một nửa phép lấy đạo hàm.
- Với một thừa số $k(t, s)$ có $k(t, t) \ne 0$, cũng lần lấy tích phân thứ hai ấy cho một phương trình loại một có nhân trơn. Vậy nghiệm vẫn duy nhất, và nghiệm tồn tại với dữ kiện trơn (@thm:abeq-general).
- Đường cong mà trên đó thời gian trượt xuống không phụ thuộc vào độ cao là đường cycloid (@thm:abeq-tautochrone).
- Với một hàm xuyên tâm, các tích phân trên các đường thẳng là $F(p) = 2 \int_p^\infty f(r) \frac{r \, dr}{\sqrt{r^2 - p^2}}$. Các biến $b^2 - r^2$ và $b^2 - p^2$ biến đẳng thức này thành phương trình Abel với $\alpha = \frac12$, và $f(r) = -\frac1\pi \int_r^\infty \frac{F'(p) \, dp}{\sqrt{p^2 - r^2}}$ (@thm:abeq-radial-inversion).
- Trung bình $F_x(q)$ của các tích phân trên mọi đường thẳng ở khoảng cách $q$ đến $x$ là biến đổi theo đường thẳng của một hàm xuyên tâm có giá trị $f(x)$ ở tâm. Từ đó có công thức Radon $f(x) = -\frac1\pi \int_0^\infty \frac{F_x'(q)}{q} \, dq$ (@thm:abeq-radon). Công thức này cần cả các đường thẳng ở xa $x$ (@ex:abeq-interior).
- Các hệ số Fourier theo góc thỏa mãn các phương trình loại Abel với một đa thức Chebyshev trong nhân (@thm:abeq-cormack). Vậy các đường thẳng không cắt một hình tròn xác định một hàm liên tục có giá compact ở ngoài hình tròn (@thm:abeq-support). Nếu không có một điều kiện về sự giảm của hàm, thì kết quả này sai (@ex:abeq-power-counterexample).
- Ta có $\lVert f \rVert_2^2 = \int_0^\pi \int |\sigma| \, |\hat g(\varphi, \sigma)|^2 \, d\sigma \, d\varphi$, và vì vậy phép nghịch đảo của biến đổi Radon làm mất nửa đạo hàm (@thm:abeq-stability).
- Tích phân $\int p^m \, Rf(\varphi, p) \, dp$ là một đa thức thuần nhất bậc $m$ của $\cos \varphi$ và $\sin \varphi$ (@prop:abeq-moments).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T(h)$ | thời gian trượt xuống từ độ cao $h$ | @sec:abeq-opening |
| $S(y)$ | độ dài của đường cong lên đến độ cao $y$ | @sec:abeq-opening |
| $J^\beta$ | tích phân cấp $\beta$, với nhân $\frac{(t - s)^{\beta - 1}}{\Gamma(\beta)}$ | @sec:abeq-inversion |
| $L(x, s)$ | nhân sau lần lấy tích phân thứ hai | @sec:abeq-general |
| $Rf$ | tích phân của $f$ trên đường thẳng $x \cdot \theta = p$ với $\theta = (\cos \varphi, \sin \varphi)$, viết là $Rf(\varphi, p)$ | @sec:abeq-radial |
| $F(p)$ | biến đổi theo đường thẳng của một hàm xuyên tâm | @sec:abeq-radial |
| $F_x(q)$ | trung bình của các tích phân trên các đường thẳng ở khoảng cách $q$ đến $x$ | @sec:abeq-radon |
| $f_l(r)$, $g_l(p)$ | các hệ số Fourier của $f$ và $Rf$ theo góc | @sec:abeq-support |
| $T_n$ | đa thức Chebyshev với $T_n(\cos \psi) = \cos n\psi$ | @sec:abeq-support |
| $\hat g(\varphi, \sigma)$ | biến đổi Fourier của $Rf(\varphi, p)$ theo $p$ | @sec:abeq-stability |
