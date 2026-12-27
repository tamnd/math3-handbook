---
title: Độ đo và các định lý ergodic
source: content/N10-dynamical-systems/11-ergodic-basics/07-erg-link-n6.md
source_hash: "abfb3763"
translator: agent
reviewed_by: ""
---

## Độ đo và các định lý ergodic {#sec:erg-measures link=N6}

Định lý biểu diễn Riesz của N6, Chương 12, biến mỗi phiếm hàm tuyến tính dương $J$ trên $C(X)$ với $J(1) = 1$ thành một độ đo xác suất Borel $\mu$ với $J(\varphi) = \int \varphi \, d\mu$. Phiếm hàm là một tích phân bất biến đúng khi $\mu(f^{-1} B) = \mu(B)$ với mọi tập Borel $B$, và khi đó $f$ bảo toàn $\mu$. Các tích phân bất biến của chương này trở thành độ đo Lebesgue với các phép quay và ánh xạ nhân đôi, độ đo có mật độ $\rho$ của @eq:erg-logistic-density với $L$, và các khối lượng điểm trên các chu trình. Một độ đo được bảo toàn $\mu$ là ergodic khi mọi tập Borel $B$ với $f^{-1} B = B$ có $\mu(B) = 0$ hoặc $1$. Độ đo bất biến duy nhất của một ánh xạ ergodic duy nhất là ergodic.

Định lý ergodic theo từng điểm của Birkhoff cho phép $\varphi$ là một hàm khả tích bất kỳ. Nếu $f$ bảo toàn $\mu$ thì $A_n \varphi(x)$ hội tụ với $\mu$-hầu hết mọi $x$ tới một hàm bất biến $\varphi^*$ với $\int \varphi^* \, d\mu = \int \varphi \, d\mu$. Nếu $\mu$ ergodic thì $\varphi^* = \int \varphi \, d\mu$ hầu khắp nơi. Định lý ergodic trung bình của von Neumann nói rằng với $\varphi \in L^2(\mu)$ các trung bình hội tụ theo chuẩn của $L^2(\mu)$, tới phép chiếu trực giao của $\varphi$ lên các hàm bất biến. Các độ đo của $L$ và của ánh xạ nhân đôi với các mật độ $\rho$ và $1$ là ergodic, và các mật độ này dương. Vậy hầu hết mọi điểm xuất phát theo nghĩa độ dài cho các trung bình $\int \varphi \rho \, dx$ của @sec:erg-averages với $L$, và $\int_0^1 \varphi \, dx$ với ánh xạ nhân đôi. Với $\varphi$ là hàm chỉ thị của một khoảng nhị phân, đây là định lý Borel rằng hầu hết mọi số đều chuẩn tắc trong cơ số $2$.

Sự hồi quy cũng có một dạng độ đo. Định lý hồi quy Poincaré nói rằng nếu $f$ bảo toàn $\mu$ và $\mu(B) > 0$ thì hầu hết mọi điểm của $B$ quay lại $B$ vô hạn lần. Với $\mu$ ergodic, bổ đề Kac cho thời gian quay lại trung bình về $B$, lấy trung bình trên các điểm của $B$, là $1/\mu(B)$. Dạng xích Markov của @sec:erg-recurrence là trường hợp phép dịch với một độ đo Markov.

Ánh xạ Gauss $G(x) = 1/x - \lfloor 1/x \rfloor$ của $(0, 1)$ đọc các liên phân số, chủ đề của T1 và của @sec:rotn-link-t1. Nếu $x = [0; a_1, a_2, \ldots]$ thì $a_1 = \lfloor 1/x \rfloor$ và $G(x) = [0; a_2, a_3, \ldots]$. Ánh xạ này không liên tục tại các điểm $1/k$, nên các mục trước không áp dụng được. Nó bảo toàn độ đo có mật độ $1/((1 + x) \log 2)$, do Gauss tìm ra. Các nghịch ảnh của $[a, b]$ là các khoảng $[1/(k + b), 1/(k + a)]$, và khối lượng của chúng có tổng bằng $\log_2 \frac{1 + b}{1 + a}$. Độ đo này là ergodic. Khi đó định lý Birkhoff cho tần suất $\log_2\bigl(1 + 1/(k(k + 2))\bigr)$ của chữ số $k$ với hầu hết mọi $x$, bằng $\log_2 \frac43 = 0.4150$ với $k = 1$. @fig:erg-gauss kiểm tra mật độ và tần suất này trên một quỹ đạo của $\pi - 3$.

::: figure fig:erg-gauss {fig=n10-erg-gauss panels=2 width=1.0}
(a)~Ánh xạ Gauss $G(x) = 1/x - \lfloor 1/x \rfloor$, với các nhánh của nó trên $(\frac1{k+1}, \frac1k]$ với $k \le 12$. (b)~Biểu đồ tần suất của $10^6$ điểm của một quỹ đạo dấu phẩy động của $\pi - 3$, trong $40$ ô và chuẩn hóa để có diện tích $1$, dưới mật độ $1/((1 + x) \log 2)$. Mỗi cột sai khác không quá $3$ phần trăm so với mật độ, và chữ số $1$ có tần suất cách $0.4150$ không quá $0.003$.
:::

N16 có chứng minh của các định lý này, và trình bày entropy của một độ đo cùng tính trộn.
