---
title: "Tóm tắt"
source: content/C8-classical-mechanics/04-small-oscillations/summary.md
source_hash: "f74a5d2c"
translator: agent
reviewed_by: ""
---

- Các vị trí cân bằng của một hệ tự nhiên là các điểm tới hạn của $U$ (@prop:sosc-equilibria). Một cực tiểu địa phương ngặt là ổn định (@thm:sosc-lagrange-dirichlet). Một điểm tới hạn có ma trận Hesse xác định âm là không ổn định (@prop:sosc-maximum-unstable).
- Các phần bậc hai của $T$ và $U$ cho các phương trình tuyến tính $T_0q'' + U_0q = 0$ (@prop:sosc-linearized). Chúng không chứng minh tính ổn định.
- Một cơ sở làm cho cả hai phần bậc hai thành dạng chéo (@thm:sosc-normal-modes). Một nghiệm dương của $\det(U_0 - \lambda T_0) = 0$ cho một dao động chuẩn với $\nu = \sqrt\lambda$, và nghiệm $0$ cho $a + bt$.
- Hai dao động chuẩn có tần số gần nhau cho hiện tượng phách với chu kỳ $2\pi/(\nu_2 - \nu_1)$. Các dao động chuẩn của một chuỗi là các sóng sin (@prop:sosc-chain).
- Các số $\lambda_k$ là các giá trị min-max của $U_2/T_2$ (@prop:sosc-minmax). Thêm độ cứng nâng chúng lên (@prop:sosc-stiffer). Một ràng buộc cho các số mới nằm giữa các số cũ, có thể có dấu bằng (@prop:sosc-interlace).
- Một lực tuần hoàn kích thích mỗi dao động chuẩn riêng rẽ. Không có ma sát thì không có chuyển động tuần hoàn tại cộng hưởng (@prop:sosc-forced).
- Với một hệ số tuần hoàn, vết của ma trận đơn đạo quyết định, trừ khi nó bằng $\pm2$ (@prop:sosc-trace). Con lắc dựng đứng trên một trụ chuyển động nhanh ổn định trong phương trình tuyến tính gần điều kiện $d^2\Omega^2 > 2g\ell$, với $d/\ell$ nhỏ (@prop:sosc-kapitza).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_0$, $U_0$ | các ma trận của các phần bậc hai tại một vị trí cân bằng | @sec:sosc-linearization |
| $T_2$, $U_2$, $L_2$ | các phần bậc hai và Lagrangian tuyến tính hóa | @sec:sosc-linearization |
| $\lambda_k$, $\nu_k$ | các nghiệm của @eq:sosc-secular và các tần số chuẩn | @sec:sosc-normal-modes |
| $s_k$, $y_k$ | các hình dạng và các tọa độ chuẩn | @sec:sosc-normal-modes |
| $R(x)$ | thương $U_2(x)/T_2(x)$ | @sec:sosc-rayleigh |
| $\Omega$, $\gamma$, $f$ | tốc độ của một lực hoặc một trụ, ma sát và lực | @sec:sosc-forced |
| $c$, $\tau$, $M$ | hệ số tuần hoàn, chu kỳ của nó và ma trận đơn đạo | @sec:sosc-parametric |
| $z$, $d$ | độ cao của trụ và biên độ của nó | @sec:sosc-parametric |
