---
title: "Tóm tắt"
source: content/N11-elliptic-equations/03-weak-solutions/summary.md
source_hash: "b817cef5"
translator: agent
reviewed_by: ""
---

- Một toán tử $Lu = -\operatorname{div}(A \nabla u) + b \cdot \nabla u + cu$ là eliptic đều nếu $A \xi \cdot \xi \ge a_0 |\xi|^2$ và $|A \xi| \le a_1 |\xi|$ (@def:ewk-elliptic). Một nghiệm yếu thỏa mãn $a(u, v) = \ell(v)$ với mọi $v \in H_0^1(U)$ (@def:ewk-weak-solution).
- Trên một mặt mà tại đó $A$ có bước nhảy, phương trình yếu chứa hai điều kiện: $u$ và thông lượng $A \nabla u \cdot \nu$ liên tục (@prop:ewk-transmission).
- Các vế phải là các phần tử $f_0 - \operatorname{div} F$ của $H^{-1}(U)$ với $f_0, F$ trong $L^2$ (@prop:ewk-dual). Một điện tích trên một mặt là một trong số chúng (@ex:ewk-surface-charge).
- Dạng song tuyến tính cưỡng bức nếu cộng thêm một bội của $\lVert u \rVert^2$ (@lem:ewk-energy). Vậy $Lu + \mu u = \ell$ có đúng một nghiệm trong $H_0^1(U)$ với $\mu$ lớn. Với $U$ bị chặn, $b = 0$ và $c \ge 0$, không cần cộng thêm $\mu u$ (@thm:ewk-existence).
- Với $U$ bị chặn, tính duy nhất kéo theo sự tồn tại. Nói chung, $Lu = \ell$ có một nghiệm khi và chỉ khi $\ell$ triệt tiêu trên không gian hữu hạn chiều $N^*$ (@thm:ewk-fredholm). Các số ngoại lệ $\mu$ của $Lu = \mu u$ không có điểm tụ hữu hạn (@cor:ewk-spectrum).
- Các điều kiện Dirichlet được đưa vào không gian. Các điều kiện Neumann và Robin là tự nhiên: chúng suy ra khi thử với toàn bộ $H^1(U)$ (@thm:ewk-neumann, @prop:ewk-robin). Bài toán Neumann cần dữ liệu có tổng bằng $0$.
- Với $A$ đối xứng, nghiệm là điểm cực tiểu của một năng lượng (@prop:ewk-minimum).
- Nếu $A_k \to A$ hầu khắp nơi với cùng các cận, các nghiệm hội tụ trong $H^1(U)$ (@prop:ewk-stability). Nếu các hệ số dao động, giới hạn có các hệ số khác: theo hướng vuông góc với các lớp, các lớp mỏng tác động qua trung bình điều hòa của chúng (@prop:ewk-harmonic-mean).
- Cùng phương pháp đó giải $\Delta^2 u = f$ trong $H_0^2(U)$, vì ở đó $\int_U |D^2 u|^2 \, dx = \int_U |\Delta u|^2 \, dx$ (@lem:ewk-hessian, @prop:ewk-plate).
- Phần tử hữu hạn tuyến tính có sai số năng lượng không vượt quá $C h \lVert D^2 u \rVert$ nếu $u \in H^2(U)$ và các góc không tới gần $0$. Sai số tiến tới $0$ với mọi nghiệm yếu (@thm:ewk-fem).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | một toán tử eliptic cấp hai | @sec:ewk-definition |
| $a_0$, $a_1$ | cận dưới và cận trên của một ma trận eliptic đều A, viết là a_0 và a_1 | @sec:ewk-definition |
| $a(u, v)$ | dạng song tuyến tính của một toán tử eliptic, viết là a(u, v) | @sec:ewk-definition |
| $\ell$ | một phiếm hàm tuyến tính bị chặn, vế phải của một phương trình yếu | @sec:ewk-definition |
| $D(u, v)$ | tích phân của tích các gradient của u và v, viết là D(u, v) | @sec:ewk-definition |
| $H^{-1}(U)$ | không gian đối ngẫu của H_0^1(U), gồm các phiếm hàm tuyến tính bị chặn trên nó | @sec:ewk-dual |
| $\Sigma$ | tập các số thực mu sao cho Lu = mu u có một nghiệm yếu khác 0 | @sec:ewk-fredholm |
| $J(v)$ | năng lượng của v, có cực tiểu tại nghiệm yếu, viết là J(v) | @sec:ewk-energy |
| $D^2 u$ | ma trận các đạo hàm cấp hai của u, viết là D^2 u | @sec:ewk-plate |
| $\mathcal{T}$ | một phép tam giác phân của một đa giác | @sec:ewk-fem |
| $V_\mathcal{T}$ | các hàm liên tục, tuyến tính trên mỗi tam giác của một phép tam giác phân và bằng 0 trên biên | @sec:ewk-fem |
