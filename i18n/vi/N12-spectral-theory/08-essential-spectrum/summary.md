---
title: "Tóm tắt"
source: content/N12-spectral-theory/08-essential-spectrum/summary.md
source_hash: "12fc63a9"
translator: agent
reviewed_by: ""
---

- Phổ rời rạc là tập các trị riêng cô lập có bội hữu hạn, và phổ cốt yếu là phần còn lại (@def:essp-discrete, @def:essp-essential). $\lambda \in \sigma_{ess}$ khi và chỉ khi mọi $E((\lambda - \varepsilon, \lambda + \varepsilon))$ có hạng vô hạn (@prop:essp-characterization).
- Tiêu chuẩn Weyl: $\lambda \in \sigma_{ess}$ khi và chỉ khi có một dãy Weyl, hoặc một dãy Weyl kỳ dị (@thm:essp-weyl-criterion). Các sóng được cắt ở những thang ngày càng lớn cho $\sigma_{ess}(H_0) = [0, \infty)$ (@ex:essp-cutoff-waves).
- Định lý Weyl: một hiệu compact của các giải thức, hay một nhiễu loạn compact tương đối, không làm thay đổi $\sigma_{ess}$ (@thm:essp-weyl). Giải thức compact có nghĩa là $\sigma_{ess} = \emptyset$ (@cor:essp-compact-resolvent).
- Với $V \in L^2 + L^\infty_\varepsilon$ trong số chiều $n \le 3$, $\sigma_{ess}(-\Delta + V) = [0, \infty)$, và phổ âm là một tập các trị riêng chỉ có thể tụ lại tại $0$ (@thm:essp-schrodinger). Một thế dần tới $\infty$ cho giải thức compact (@thm:essp-confining).
- $\lambda \notin \sigma_{ess}(A)$ khi và chỉ khi $A - \lambda$ là một toán tử Fredholm từ $D_A$ (@prop:essp-fredholm), từ đó có một chứng minh thứ hai của định lý Weyl.
- Một ma trận Jacobi tuần hoàn trở thành phép nhân với $H(\theta)$ sau phân tích Floquet-Bloch, và phổ của nó là hợp của nhiều nhất $p$ dải, tức là tập $|\Delta(E)| \le 2$ (@thm:essp-floquet-bloch, @eq:essp-discriminant). Mô hình Kronig-Penney có điều kiện dải @eq:essp-kronig-penney.
- Các trị riêng trong hộp ở dưới $0$ ổn định dần, các trị riêng ở trên $0$ rơi vào $[0, \infty)$ như $L^{-2}$; phép chia đôi Sturm tìm ra chúng, và biệt thức tìm ra các dải (@alg:essp-box-eigenvalues, @alg:essp-bands).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\sigma_d(A)$ | phổ rời rạc của A | @sec:essp-parts |
| $\sigma_{ess}(A)$ | phổ cốt yếu của A | @sec:essp-parts |
| $L^2 + L^\infty_\varepsilon$ | các hàm V là tổng của một hàm L^2 và một hàm bị chặn bởi epsilon bất kỳ cho trước | @sec:essp-schrodinger |
| $H(\theta)$ | ma trận p x p của một toán tử Jacobi tuần hoàn tại chuẩn động lượng theta, viết là H(theta) | @sec:essp-periodic |
| $\Delta(E)$ | biệt thức của một toán tử Jacobi tuần hoàn, vết của ma trận đơn đạo qua một chu kỳ, viết là Delta(E) | @sec:essp-periodic |
