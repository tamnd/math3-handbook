---
title: "Bất đẳng thức Berezin, Li và Yau"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/08-trid-li-yau.md
source_hash: "b35d0e10"
translator: agent
reviewed_by: ""
---

Định luật Weyl mô tả $\lambda_k$ khi $k$ lớn. Một cận đúng với mọi $k$ đến từ biến đổi Fourier của các hàm riêng. Cho $U \subset \mathbb{R}^n$ là một tập mở có $|U| < \infty$, và cho $\varphi_1, \varphi_2, \ldots$ là một cơ sở trực chuẩn gồm các hàm riêng thực của $-\Delta_U$ với $-\Delta_U \varphi_k = \lambda_k \varphi_k$. Khi được thác triển bởi $0$, $\varphi_k \in H^1(\mathbb{R}^n)$ với $\lVert \nabla \varphi_k \rVert^2 = \lambda_k$. Với $N \ge 1$, đặt $F(\xi) = \sum_{k \le N} |\hat\varphi_k(\xi)|^2$. Vì $\hat\varphi_k(\xi) = \langle e_\xi, \varphi_k \rangle$ với $e_\xi(x) = e^{2\pi i x \cdot \xi}$ trên $U$ nên bất đẳng thức Bessel (@prop:hilb-bessel) cho $0 \le F(\xi) \le \lVert e_\xi \rVert_{L^2(U)}^2 = |U|$. Theo định lý Plancherel,
$$ \int F \, d\xi = N , \qquad \int 4\pi^2 |\xi|^2 F(\xi) \, d\xi = \sum_{k \le N} \lambda_k . $$ {#eq:trid-ly-moments}
Tích phân $\int |\xi|^2 F$ có thể nhỏ đến mức nào khi $0 \le F \le |U|$ và $\int F = N$? Đáp án là dồn khối lượng vào nơi $|\xi|^2$ nhỏ nhất, như nước đổ đầy một bồn tắm.

::: lemma lem:trid-bathtub (Bổ đề bồn tắm)
Cho $m > 0$ và $0 \le F \le m$ trên $\mathbb{R}^n$ với $\int F = N$, và cho $R$ xác định bởi $m \omega_n R^n = N$. Khi đó $\int |\xi|^2 F(\xi) \, d\xi \ge m \int_{|\xi| \le R} |\xi|^2 \, d\xi = \frac{n \omega_n m R^{n+2}}{n + 2}$.
:::

::: proof
Đặt $G = m \mathbf{1}_{|\xi| \le R}$, nên $\int G = N$. Với $|\xi| < R$, $F - G \le 0$ và $|\xi|^2 - R^2 < 0$; với $|\xi| > R$, cả hai đều không âm. Vậy $(|\xi|^2 - R^2)(F - G) \ge 0$ khắp nơi, và lấy tích phân ta được $\int |\xi|^2 (F - G) \ge R^2 \int (F - G) = 0$. Giá trị của tích phân suy ra từ tọa độ cực, với diện tích $n\omega_n$ của mặt cầu đơn vị.
:::

::: theorem thm:trid-li-yau (Bất đẳng thức Berezin, Li và Yau)
Với mọi tập mở $U \subset \mathbb{R}^n$ có $|U| < \infty$ và mọi $N \ge 1$,
$$ \sum_{k \le N} \lambda_k \ge \frac{n}{n + 2} \, 4\pi^2 \, \omega_n^{-2/n} \, |U|^{-2/n} \, N^{1 + 2/n} . $$ {#eq:trid-li-yau}
:::

::: proof
Áp dụng @lem:trid-bathtub cho $F$ với $m = |U|$, nên $\omega_n |U| R^n = N$. Theo @eq:trid-ly-moments, $\sum_{k \le N} \lambda_k \ge 4\pi^2 \frac{n}{n + 2} N R^2$, và đó là @eq:trid-li-yau.
:::

Đây là **bất đẳng thức Berezin-Li-Yau** [@liyau1983]; Berezin đã chứng minh một dạng đối ngẫu tương đương từ năm 1972 [@berezin1972] (@exr:trid-liyau1983). Hằng số này là tốt nhất: theo định luật Weyl, $\lambda_k \sim 4\pi^2 (k / (\omega_n |U|))^{2/n}$, và lấy tổng ta được @eq:trid-li-yau với $\sim$ thay cho $\ge$ (@fig:trid-li-yau).

::: figure fig:trid-li-yau {fig=n12-trid-li-yau width=0.95}
Tổng $\sum_{k \le N} \lambda_k$ (nét liền) so với @eq:trid-li-yau (nét đứt): (a) cận $2N^2/\pi$ với hình vuông cạnh $\pi$, (b) cận $2N^2$ với hình tròn đơn vị.
:::

Vì $\lambda_N$ ít nhất bằng trung bình cộng của $\lambda_1, \ldots, \lambda_N$ nên @eq:trid-li-yau chặn dưới $\lambda_N$ bởi $\frac{n}{n + 2}$ nhân với giá trị tiệm cận của nó theo định luật Weyl. Pólya phỏng đoán rằng có thể bỏ thừa số này:
$$ \lambda_k \ge 4\pi^2 \Big( \frac{k}{\omega_n |U|} \Big)^{2/n} \qquad \text{với mọi } k \ge 1 . $$ {#eq:trid-polya}
Ông chứng minh điều đó cho các miền lát được mặt phẳng [@polya1961]. Phỏng đoán được chứng minh cho các hình cầu năm 2023 [@filonovlevitinpolterovichsher2023]. Trong trường hợp tổng quát, tính đến tháng 12 năm 2026 chưa có chứng minh nào đã được bình duyệt. Một bản thảo của Q. Tang và Z. Wang, đề ngày 9 tháng 10 năm 2026, khẳng định phỏng đoán cho mọi miền đơn liên bị chặn trong mặt phẳng [@tangwang2026]. Bản thảo này chưa được bình duyệt vào lúc viết, và chương này không dùng nó. Với hình tròn đơn vị, nó trở thành $\lambda_k \ge 4k$ (@fig:trid-polya).

::: figure fig:trid-polya {fig=n12-trid-polya width=0.95}
(a) Các trị riêng $\lambda_k$ của hình tròn đơn vị (chấm) so với cận Pólya $4k$ (nét liền) và cận $2k$ từ @eq:trid-li-yau (nét đứt). (b) Tỉ số $\lambda_k / (4k)$ luôn lớn hơn $1$.
:::

::: check chk:trid-li-yau
1. Chứng minh của @thm:trid-li-yau dùng việc $U$ có độ đo hữu hạn ở đâu?
2. Với hình vuông cạnh $\pi$, so sánh $\lambda_1 = 2$ với cận @eq:trid-li-yau khi $N = 1$.
:::
