---
title: Tóm tắt
source: content/N4-ordinary-differential-equations/02-linear-systems/summary.md
source_hash: "ff5879f0"
translator: agent
reviewed_by: ""
---

- Một hệ tuyến tính hệ số hằng là $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$ (@def:lsys-linear-system). Một phương trình cấp $n$ trở thành một hệ với ma trận đồng hành (@eq:lsys-companion), và lò xo, mạch RLC và hai vật nặng ghép với nhau là các ví dụ (@ex:lsys-spring, @ex:lsys-rlc, @ex:lsys-coupled).
- Chuỗi của $e^{tA}$ hội tụ theo chuẩn toán tử, $e^{(t + s)A} = e^{tA}e^{sA}$, và $\frac{d}{dt}e^{tA} = Ae^{tA}$ (@lem:lsys-exp-commute, @prop:lsys-exp-derivative). Nghiệm duy nhất của $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x}(0) = \mathbf{x}_0$ là $e^{tA}\mathbf{x}_0$, và các nghiệm tạo thành một không gian có số chiều $n$ (@thm:lsys-exp-solution, @cor:lsys-solution-space). Với một ma trận phụ thuộc vào $t$, hàm mũ của tích phân nói chung không phải là một nghiệm (@pit:lsys-variable-coefficients).
- Một vectơ riêng cho nghiệm $e^{\lambda t}\mathbf{v}$, và một cặp $a \pm ib$ cho một phép quay với thừa số $e^{at}$ trong một cơ sở thực (@prop:lsys-real-pair). Một khối Jordan thêm các thừa số đa thức theo $t$ (@eq:lsys-jordan-exp). Phương pháp Putzer viết $e^{tA}$ từ các trị riêng, không cần dạng Jordan (@prop:lsys-putzer), và với các ma trận $2 \times 2$ có một dạng đóng dùng vết và định thức (@alg:lsys-expm2).
- Một hệ phẳng với $\det A \ne 0$ có một điểm yên ngựa, một điểm nút, một điểm tiêu hoặc một tâm tại $\mathbf{0}$ (@def:lsys-saddle, @def:lsys-node, @def:lsys-focus, @def:lsys-center). Loại chỉ phụ thuộc vào $T = \operatorname{tr} A$ và $D = \det A$: $D < 0$ cho một điểm yên ngựa, và với $D > 0$ parabol $D = T^2/4$ tách các điểm nút khỏi các điểm tiêu, với các tâm nằm trên $T = 0$ (@thm:lsys-classification, @alg:lsys-classify).
- Biến thiên hằng số giải hệ cưỡng bức: $\mathbf{x}(t) = e^{tA}\mathbf{x}_0 + \int_0^t e^{(t - s)A}\mathbf{b}(s) \, ds$ (@thm:lsys-variation-constants). Với $A$ ổn định, đáp ứng với một lực bậc thang dần tới một điểm cân bằng, và một lực tuần hoàn có một đáp ứng tuần hoàn duy nhất, trạng thái dừng (@prop:lsys-periodic).
- Các nghiệm của phương trình đặc trưng $p(\lambda) = 0$ cho cơ sở $t^k e^{\lambda t}$ của các nghiệm của $p(D)y = 0$ (@thm:lsys-order-n-basis). Với một lực $q(t)e^{\mu t}$, phương pháp hệ số bất định cho một nghiệm riêng, với thừa số bổ sung $t^m$ khi $\mu$ là một nghiệm bội $m$ (@prop:lsys-undetermined). Lò xo cưỡng bức có một đỉnh cộng hưởng đúng khi $c^2 < 2\omega_0^2$ (@prop:lsys-resonance), và khi không có giảm chấn, các tần số gần nhau tạo ra hiện tượng phách (@fig:lsys-beats).
- Phép biến đổi Laplace biến đạo hàm thành tích, $\mathcal{L}\{y'\} = sY - y(0)$, nên một bài toán giá trị ban đầu trở thành một phương trình đại số (@def:lsys-laplace, @thm:lsys-laplace-derivative). Tích chập trở thành tích, và đáp ứng với một lực là tích chập với đáp ứng xung, có phép biến đổi là hàm truyền $1/p(s)$ (@prop:lsys-convolution, @eq:lsys-transfer).
