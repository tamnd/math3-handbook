---
title: Cơ sở lý thuyết ergodic
source: content/N10-dynamical-systems/11-ergodic-basics/index.md
source_hash: "d82eac0a"
translator: agent
reviewed_by: ""
---

Hãy theo một quỹ đạo của một ánh xạ trong một thời gian dài và ghi lại trung bình của một hàm dọc theo nó. @fig:erg-opening làm điều này cho $\varphi(x) = \cos 2\pi x$ dọc theo ba quỹ đạo. Với phép quay theo số vàng, các trung bình ổn định tại $0$ trong vòng một trăm bước. Với ánh xạ nhân đôi, chúng lang thang và trôi dần về $0$. Với ánh xạ logistic $L(x) = 4x(1 - x)$, chúng ổn định gần $0.304$, một số mà thoạt nhìn không công thức nào của ánh xạ cho thấy.

::: figure fig:erg-opening {fig=n10-erg-opening panels=1 width=1.0}
Các trung bình $A_n = \frac1n \sum_{k < n} \cos(2\pi x_k)$ theo $n$ trên thang lôgarit, dọc theo ba quỹ đạo. Đó là phép quay $x \mapsto x + \alpha \bmod 1$ với $\alpha = \frac{\sqrt5 - 1}{2}$ từ $x_0 = 0$ (màu nhấn), ánh xạ nhân đôi từ $x_0 = \sqrt2 - 1$ trong số học chính xác (nét chấm), và $L$ từ $x_0 = 0.3$ (nét liền). Đường nét đứt ở mức $0.30424$. Tại $n = 10^4$ các trung bình nhỏ hơn $10^{-4}$, $0.0103$ và $0.3010$.
:::

Lý thuyết ergodic hỏi khi nào một trung bình theo thời gian như vậy tồn tại, nó bằng bao nhiêu, và nó có phụ thuộc vào điểm xuất phát hay không. Môn học lấy tên từ giả thuyết của Boltzmann rằng trung bình theo thời gian của một chất khí bằng trung bình trên mọi trạng thái của nó. Chương này làm việc với các ánh xạ liên tục của các không gian mêtric compact, và với tích phân thay cho độ đo. Một tích phân bất biến là một cách lấy trung bình mà ánh xạ không làm thay đổi. Mọi ánh xạ đều có một tích phân như vậy. Khi nó chỉ có một, mọi trung bình theo thời gian hội tụ về nó, một cách đều. Các phép quay vô tỉ là ví dụ đầu tiên, và chúng cho sự phân bố đều của $n\alpha$ theo Weyl và các chữ số đầu của $2^n$. Các mục cuối chuyển từ trung bình sang sự quay lại. Mục Liên kết phát biểu các định lý ergodic của Birkhoff và von Neumann.

## Mục tiêu

Sau chương này bạn có thể:

- tính các trung bình Birkhoff bằng phép cộng có bù, và nhận ra khi nào chúng phụ thuộc vào điểm xuất phát;
- định nghĩa các tích phân bất biến, tìm chúng tại các quỹ đạo tuần hoàn và cho ánh xạ logistic, và chứng minh rằng mọi ánh xạ liên tục của một không gian mêtric compact đều có một tích phân như vậy;
- chứng minh rằng một ánh xạ ergodic duy nhất có các trung bình hội tụ đều, và rằng các phép quay vô tỉ là ergodic duy nhất;
- phát biểu và chứng minh tiêu chuẩn Weyl, tính độ lệch của một dãy hữu hạn bằng cách sắp xếp, và dùng cả hai cho $n\alpha$, $n^2\alpha$ và $\sqrt n$;
- suy ra luật Benford cho các chữ số đầu của $2^n$, và giải thích vì sao một đồng phôi đường tròn với số quay vô tỉ là ergodic duy nhất;
- tìm các tập cực tiểu, chứng minh định lý hồi quy Birkhoff bằng bổ đề Zorn, và phát biểu bổ đề Kac cho xích Markov.

## Kiến thức cần có

Từ Chương 1 bạn cần quỹ đạo, các tập giới hạn $\omega$ và các tính chất của chúng (@def:orb-forward-orbit, @def:orb-omega-limit, @eq:orb-omega-intersection), ánh xạ nhân đôi, các phép quay của đường tròn (@thm:orb-irrational-rotation) và phép liên hợp của ánh xạ lều với $L$ (@prop:orb-tent-logistic). Từ Chương 6 bạn cần số quay và phép nửa liên hợp của Poincaré (@def:rotn-rotation-number, @thm:rotn-poincare), và từ Chương 8 phép dịch (@def:symb-shift). N3, Chương 14 cho tính trù mật của các đa thức lượng giác và tính khả li của $C(X)$ (@cor:sw-trigonometric, @cor:sw-separable). A2, Chương 1 cho bổ đề Zorn (@thm:fld-zorn), và A1, Chương 9 cho xích Markov và các trạng thái dừng của chúng (@def:stochastic-matrix, @def:steady-state).
