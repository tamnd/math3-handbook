---
title: "Tóm tắt"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/summary.md
source_hash: "63ba6091"
translator: agent
reviewed_by: ""
---

- Độ đo $\mathcal{H}^s$ của cuốn sách này là độ đo của N6 nhân với $\omega_s 2^{-s}$ (@def:hcov-hausdorff). Các phép phủ chỉ bằng hình cầu cho một giá trị không quá $2^s$ lần giá trị này (@prop:hcov-spherical).
- Phép đối xứng hóa Steiner bảo toàn thể tích và không làm tăng đường kính (@lem:hcov-steiner). Vậy hình cầu có thể tích lớn nhất trong mọi tập có cùng đường kính với nó (@thm:hcov-isodiametric). Vậy $\mathcal{H}^n(A) = \mathcal{S}^n(A) = |A|$ trên $\mathbb{R}^n$ (@thm:hcov-lebesgue).
- Cho các hình cầu đóng có bán kính bị chặn và có tâm trong một tập bị chặn $A$, mỗi điểm của $A$ có ít nhất một hình cầu. Chúng chứa $9^n$ họ gồm các hình cầu rời nhau, cùng nhau phủ $A$ (@thm:hcov-besicovitch). Vậy các hình cầu nhỏ rời nhau lấp đầy một tập bất kỳ, sai khác một tập có độ đo không đối với một độ đo Radon (@thm:hcov-fill-radon).
- Đạo hàm $D_\mu \nu$ tồn tại $\mu$-hầu khắp nơi, và nó là mật độ của phần liên tục tuyệt đối của $\nu$ (@thm:hcov-differentiation). Hầu hết mọi điểm là điểm Lebesgue (@cor:hcov-lebesgue-points).
- Mật độ trên $\ge t$ trên $A$ cho $\mu(A) \ge t \, \mathcal{H}^s(A)$, và mật độ trên $\le t$ cho $\mu(A) \le 2^s t \, \mathcal{H}^s(A)$ (@thm:hcov-density-comparison).
- Một tập có độ đo hữu hạn địa phương có mật độ trên nằm giữa $2^{-s}$ và $1$ tại hầu hết mọi điểm của nó (@cor:hcov-density-bounds). Với dung tích, cận dưới đúng cho mọi tập (@prop:hcov-content-density).
- Một độ đo Radon vectơ là một trường vectơ đơn vị nhân với biến phân toàn phần của độ đo đó (@prop:hcov-polar). Nó cũng chính là một phiếm hàm bị chặn địa phương trên $C_c(\Omega; \mathbb{R}^N)$ (@thm:hcov-vector-riesz).
- Các cận địa phương cho một dãy con hội tụ yếu-sao (@thm:hcov-weak-compactness). Trong giới hạn, biến phân có thể mất đi, nhưng không thể xuất hiện thêm (@prop:hcov-weak-limits).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\omega_n$ | thể tích của hình cầu đơn vị trong $\mathbb{R}^n$ | @eq:hcov-omega |
| $\mathcal{H}^s$ | độ đo Hausdorff với hằng số $\omega_s 2^{-s}$ ở trước tổng của các $(\operatorname{diam} U_j)^s$, sao cho $\mathcal{H}^n$ là độ đo Lebesgue trên $\mathbb{R}^n$ | @eq:hcov-hausdorff |
| $\mathcal{H}^s_\delta$ | các tổng Hausdorff với hằng số $\omega_s 2^{-s}$ | @eq:hcov-hausdorff |
| $\mathcal{S}^s$ | độ đo Hausdorff cầu $s$ chiều, chỉ từ các phép phủ bằng hình cầu | @def:hcov-spherical |
| $A^s$ | kết quả của phép đối xứng hóa Steiner một tập $A$ theo một hướng cố định | @eq:hcov-steiner |
| $N(n)$ | số $9^n$ các họ hình cầu rời nhau, đủ dùng trong định lý phủ Besicovitch trong $\mathbb{R}^n$ | @thm:hcov-besicovitch |
| $D_\mu \nu$ | đạo hàm của một độ đo Radon $\nu$ theo một độ đo Radon $\mu$, giới hạn của $\nu(B(x, r))/\mu(B(x, r))$ khi $r \to 0$ | @def:hcov-derivative |
| $\mu \llcorner A$ | thu hẹp của một độ đo, một dạng hoặc một dòng vào một tập, với $(\mu \llcorner A)(B) = \mu(A \cap B)$ | @sec:hcov-densities |
| $\Theta^s(\mu, x)$ | mật độ $s$ chiều của một độ đo tại một điểm, giới hạn của $\mu(B(x, r))/(\omega_s r^s)$ khi $r \to 0$ | @def:hcov-density |
| $\Theta^{*s}(\mu, x)$ | mật độ trên $s$ chiều của một độ đo tại một điểm | @eq:hcov-density |
| $\Theta_*^s(\mu, x)$ | mật độ dưới $s$ chiều của một độ đo tại một điểm | @eq:hcov-density |
| $\lvert \nu \rvert$ | biến phân toàn phần của một độ đo Radon vectơ; với một tập, ký hiệu này là độ đo Lebesgue, và với một vectơ, nó là độ dài | @eq:hcov-variation |
| $C_c(\Omega; \mathbb{R}^N)$ | các ánh xạ liên tục có giá compact từ một tập mở $\Omega$ vào $\mathbb{R}^N$ | @thm:hcov-vector-riesz |
