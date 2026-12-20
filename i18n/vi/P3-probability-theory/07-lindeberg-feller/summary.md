---
title: Tóm tắt
source: content/P3-probability-theory/07-lindeberg-feller/summary.md
source_hash: "cc51a2f8"
translator: agent
reviewed_by: ""
---

- Số chu trình của một hoán vị ngẫu nhiên của $n$ phần tử là một tổng của các biến chỉ thị độc lập với $\mathbb{P}(I_k = 1) = 1/k$ (@prop:lind-cycles). Các tổng của các số hạng độc lập có phân phối khác nhau là các hàng của một mảng tam giác (@def:lind-array).
- Tổng Lindeberg $L_n(\varepsilon) = \sum_k \mathbb{E}[X_{n,k}^2 \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon\}]$ là phần của phương sai nằm trên $\varepsilon$ (@def:lind-lindeberg). Điều kiện Lyapunov kéo theo điều kiện Lindeberg, và điều kiện này kéo theo điều kiện Feller $\max_k \sigma_{n,k}^2 \to 0$ (@prop:lind-lyapunov-implies). @alg:lind-lindeberg tính chính xác $L_n(\varepsilon)$ với các phân phối rời rạc.
- Định lý Lindeberg-Feller (@thm:lind-lindeberg-feller): điều kiện Lindeberg cho $S_n \Rightarrow Z$, và dưới điều kiện Feller nó cũng là điều kiện cần. Chứng minh so sánh các tích trong đĩa đơn vị (@lem:chf-power-gap).
- Phương pháp thay thế của Lindeberg (@thm:lind-replacement) đổi các số hạng thành các số hạng chuẩn, lần lượt từng số hạng một, và chặn $\lvert \mathbb{E} f(S) - \mathbb{E} f(Z) \rvert$ với $f$ có ba đạo hàm bị chặn. Nó cho một chứng minh thứ hai (@cor:lind-replacement-clt).
- Các chu trình thỏa mãn điều kiện Lindeberg, nên $(K_n - \log n)/\sqrt{\log n} \Rightarrow Z$, nhưng sai số chỉ giảm như $1/\sqrt{\log n}$ (@ex:lind-cycles-clt). Một số hạng nặng cho một giới hạn là hỗn hợp, và các giá trị lớn hiếm gặp cho giới hạn $0$.
- Một vectơ Gauss $N(\mu, \Sigma)$ có hàm đặc trưng $e^{i \langle t, \mu \rangle - \langle t, \Sigma t \rangle / 2}$ với $\Sigma$ nửa xác định dương (@def:lind-gaussian-vector). Ảnh qua ánh xạ tuyến tính vẫn là vectơ Gauss, một vectơ là Gauss khi mọi phép chiếu của nó đều có phân phối chuẩn (@prop:lind-gaussian-linear), và các tọa độ Gauss không tương quan thì độc lập (@prop:lind-uncorrelated-independent).
- Định lý giới hạn trung tâm trong $\mathbb{R}^d$ (@thm:lind-multivariate) suy ra từ phương pháp Cramér-Wold. Nó cho giới hạn $\chi^2(k - 1)$ của thống kê Pearson (@prop:lind-pearson), thông qua phép chiếu $I - q q^{\mathsf T}$.
- Bất đẳng thức làm trơn (@prop:lind-smoothing) chặn $\sup \lvert F - G \rvert$ bởi một tích phân của $\lvert \varphi - \gamma \rvert / \lvert t \rvert$ trên $[-T, T]$ cộng với $24m/(\pi T)$. Với $T = 4\sqrt{n}/(3\rho)$, nó cho định lý Berry-Esseen với hằng số $3$ (@thm:lind-berry-esseen). @alg:lind-berry-esseen tính sai số chính xác cho phân phối nhị thức.
- Các tổng Pareto đối xứng với chỉ số $\alpha < 2$ cần thang đo $n^{1/\alpha}$, và chúng tiến tới phân phối có hàm đặc trưng $e^{-c_\alpha \lvert t \rvert^\alpha}$ (@thm:lind-stable). Các phân phối ổn định như vậy (@def:lind-stable) không có phương sai (@prop:lind-stable-moments). Các phân phối khả phân vô hạn là các giới hạn của tổng các số hạng độc lập nhỏ, và công thức Lévy-Khinchin @eq:lind-levy-khinchin mô tả chúng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X_{n,k}$ | số hạng thứ $k$ của hàng thứ $n$ của một mảng tam giác | @sec:lind-arrays |
| $\sigma_{n,k}^2$ | phương sai của $X_{n,k}$ | @sec:lind-arrays |
| $s_n$ | độ phân tán $\sqrt{\operatorname{Var} S_n}$ của một tổng trước khi chuẩn hóa | @sec:lind-arrays |
| $L_n(\varepsilon)$ | tổng Lindeberg | @sec:lind-condition |
| $K_n$ | số chu trình của một hoán vị ngẫu nhiên của $n$ phần tử | @sec:lind-arrays |
| $H_n$ | số điều hòa $\sum_{k \le n} 1/k$ | @sec:lind-arrays |
| $\rho_n$ | tỉ số Lyapunov $\sum_k \mathbb{E} \lvert X_{n,k} \rvert^3$ của một mảng đã chuẩn hóa | @sec:lind-berry-esseen |
| $N(\mu, \Sigma)$ | vectơ Gauss với trung bình $\mu$ và hiệp phương sai $\Sigma$ | @sec:lind-multivariate |
| $d_n$ | khoảng cách $\sup_x \lvert F_n(x) - \Phi(x) \rvert$ | @sec:lind-examples |
| $h_T$, $\omega_T$ | hàm mật độ làm trơn và hàm đặc trưng của nó | @sec:lind-berry-esseen |
| $c_\alpha$ | hằng số $\alpha \int_0^\infty (1 - \cos u) u^{-\alpha - 1} \, du$ | @sec:lind-stable |
