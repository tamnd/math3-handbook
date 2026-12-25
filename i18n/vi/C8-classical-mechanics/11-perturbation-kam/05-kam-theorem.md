---
title: "Định lý KAM"
source: content/C8-classical-mechanics/11-perturbation-kam/05-kam-theorem.md
source_hash: "94734d00"
translator: agent
reviewed_by: ""
---

Năm 1954 Kolmogorov công bố rằng phần lớn các xuyến bất biến tồn tại qua một nhiễu nhỏ [@kolmogorov1954]. Arnold đưa ra một chứng minh cho các hàm Hamilton giải tích [@arnold1963], và Moser chứng minh một định lý cho các ánh xạ trơn của một hình vành khăn [@moser1962]. Ta phát biểu định lý, giải thích các giả thiết của nó, và cho thấy ý tưởng của chứng minh.

## Phát biểu

Định lý bám vào các tần số, chứ không vào các tác dụng. Ta cố định một vectơ tần số tốt và tìm xuyến có vectơ ấy. Muốn vậy tần số phải thay đổi theo tác dụng.

::: definition def:kam-nondegenerate (Điều kiện không suy biến Kolmogorov)
Hàm Hamilton khả tích $H_0(I)$ thỏa mãn **điều kiện không suy biến Kolmogorov** trên $D$ nếu
$$ \det\frac{\partial^2H_0}{\partial I^2}(I) \ne 0 \qquad \text{với mọi } I \in D . $$ {#eq:kam-nondegenerate}
:::

::: lean def:kam-nondegenerate
:::

Ma trận này là đạo hàm của ánh xạ tần số $\nu = \partial H_0/\partial I$. Vậy theo @thm:inverse-function ánh xạ là một vi phôi địa phương, và gần mỗi vectơ tần số có các vectơ Diophantus thuộc về một xuyến nào đó.

::: theorem thm:kam-kam (Định lý KAM) {lean="none: sách trích dẫn định lý mà không chứng minh, và Mathlib không có nó"}
Cho $D \subseteq \mathbb{R}^n$ mở, cho $H_0$ giải tích thực trên $D$ và $H_1$ giải tích thực trên $T^n \times D$, và cho $H_0$ thỏa mãn điều kiện @eq:kam-nondegenerate. Cho $D_0 \subset D$ compact, $\tau > n - 1$ và $\gamma > 0$. Khi đó tồn tại một $\varepsilon_0 > 0$ sao cho với $0 < \varepsilon < \varepsilon_0$ các điều sau đúng với $H = H_0 + \varepsilon H_1$.

1. Cho $I_* \in D_0$ có vectơ tần số $\nu_* = \nu(I_*)$ thỏa mãn @eq:kam-diophantine với $\gamma$ và $\tau$. Khi đó $H$ có một xuyến bất biến là một ảnh giải tích của $T^n$. Trong các góc thích hợp $\theta$ trên nó, chuyển động là $\theta' = \nu_*$. Khi $\varepsilon \to 0$ xuyến này dần tới $T^n \times \{I_*\}$.
2. Bây giờ cho phép mọi $\gamma > 0$ trong khẳng định 1. Độ đo của tập mọi điểm của $T^n \times D_0$ không nằm trên xuyến bất biến nào trong số này dần tới $0$ khi $\varepsilon \to 0$.
:::

Đây là **định lý KAM**, mang tên Kolmogorov, Arnold và Moser. Ở đây ta không chứng minh nó. Các chứng minh có trong [@arnold1963] và, với các ánh xạ của một hình vành khăn, trong [@moser1962]. Một bài tổng quan với nhiều mở rộng có trong [@arnold1989, Appendix 8].

Hãy đọc phát biểu thật chậm. Nó nói về mọi thời gian, từ $-\infty$ đến $\infty$. Trên một xuyến còn tồn tại các tác dụng ở gần $I_*$ mãi mãi, và chuyển động là tựa tuần hoàn. Vậy với phần lớn các điểm ban đầu, câu trả lời cho câu hỏi thứ hai của ta là không có gì dữ dội xảy ra. Định lý không nói gì về các điểm khác. Chúng tạo thành một tập có độ đo nhỏ. Nhưng với một $\gamma$ cố định các xuyến của khẳng định 1 lấp đầy một tập đóng không có điểm trong, nên phần còn lại mở và trù mật.

@prop:kam-diophantine-measure giải thích về tinh thần vì sao khẳng định 2 suy ra từ khẳng định 1. Với $\gamma$ nhỏ phần lớn các vectơ tần số là Diophantus với $\gamma$ và $\tau$, và theo điều kiện không suy biến các vectơ tần số của phần lớn các tác dụng cũng vậy.

## Những hệ nào không suy biến?

::: example ex:kam-degenerate (Bốn hệ khả tích)
- Với các rôto tự do, $H_0 = \frac12\sum I_j^2$, ma trận là ma trận đơn vị. Điều kiện đúng.
- Với các dao động tử điều hòa, $H_0 = \sum\nu_jI_j$, ma trận bằng $0$. Mọi xuyến có cùng các tần số, và định lý không nói gì.
- Với bài toán Kepler trong không gian, $H_0$ chỉ phụ thuộc vào một tác dụng, theo @prop:hjac-delaunay. Ma trận có hạng $1$. Vậy định lý không áp dụng trực tiếp được cho các hành tinh. Arnold đã mở rộng định lý cho mục đích này [@arnold1963b].
- Với một lực tuần hoàn, $\hat H_0 = H_0(I) + P$ trong @eq:kam-extended, và ma trận có một hàng bằng không. Ở đây một biến thể của định lý chỉ cần $\det(\partial^2H_0/\partial I^2) \ne 0$, vì tần số thứ hai là $1$ và không bao giờ thay đổi. Với $n = 1$ đây là @thm:kam-twist.
:::

## Vì sao chứng minh thành công

Phần này là một phác thảo, không phải một chứng minh. Kolmogorov không biến đổi cả hàm $H$. Ông nhìn vào một xuyến, và ông muốn có dạng
$$ H(\varphi, I) = E + \langle\nu_*, I\rangle + O(\lvert I\rvert^2) $$ {#eq:kam-normal-form}
trong đó số hạng cuối có thể phụ thuộc vào $\varphi$. Nếu $H$ có dạng này, thì xuyến $I = 0$ là bất biến và có vectơ tần số $\nu_*$. Lúc đầu $H$ khác dạng này bởi các số hạng cỡ $\varepsilon$, cụ thể là bởi một hàm của $\varphi$ và một phần tuyến tính theo $I$.

Một bước là một phép đổi biến symplectic loại bỏ các số hạng này ở bậc $\varepsilon$. Nó dùng ba điều.

1. Phương trình đồng điều, giải hai lần với vectơ cố định $\nu_*$. Nó làm mất một thừa số do các mẫu số nhỏ và một phần tính trơn, nhưng @eq:kam-diophantine kiểm soát sự mất mát.
2. Một phép tịnh tiến nhỏ của các tác dụng. Nó giữ tần số ở $\nu_*$, và ở đây điều kiện không suy biến được dùng đến.
3. Một ánh xạ symplectic thay cho một phép thế hình thức. Vậy hệ mới lại là hệ Hamilton, và bước có thể được lặp lại.

Bạn thực hiện một bước trong @exr:kam-kolmogorov. Sai số mới có cỡ $\varepsilon^2$ chứ không phải $\varepsilon$. Vậy phương pháp hoạt động như phương pháp Newton.

::: example ex:kam-newton (Newton thắng các mẫu số nhỏ)
Ở bước $j$ các mẫu số nhỏ làm mất một thừa số tăng như $b^j$, vì miền thu hẹp ở mỗi bước. Vậy các sai số thỏa mãn $\varepsilon_{j + 1} \le Cb^j\varepsilon_j^2$ với $C \ge 1$ và $b > 1$. Đặt $e_j = Cb^{j + 1}\varepsilon_j$. Khi đó
$$ e_{j + 1} = Cb^{j + 2}\varepsilon_{j + 1} \le C^2b^{2j + 2}\varepsilon_j^2 = e_j^2 . $$ {#eq:kam-newton}
Nếu $e_0 = Cb\,\varepsilon_0 < 1$, thì $e_j \le e_0^{2^j}$, và các sai số dần tới $0$ nhanh hơn mỗi lũy thừa $b^{-kj}$. Với một phương pháp tuyến tính, $\varepsilon_{j + 1} \le Cb^j\varepsilon_{j}\,\varepsilon_0$, thừa số $b^j$ cuối cùng sẽ thắng.
:::

::: pitfall pit:kam-theorem (Điều định lý không nói)
Số $\varepsilon_0$ của một chứng minh tổng quát nhỏ hơn rất nhiều so với các giá trị trong tự nhiên. Định lý không chứng minh rằng hệ mặt trời ổn định. Ngoài ra, các xuyến còn tồn tại không lấp đầy một tập mở. Một điểm xuất phát với các số chính xác từ một thí nghiệm không thể cho bạn biết nó nằm trên một xuyến hay trong một khe.
:::

::: check chk:kam-theorem
1. $H_0 = \frac12I_1^2 + I_2$ có thỏa mãn điều kiện @eq:kam-nondegenerate không? Còn $H_0 = \frac12I_1^2 - \frac12I_2^2$ thì sao?
2. Với $H_1 = 0$ mọi xuyến đều tồn tại. Khẳng định 1 của @thm:kam-kam cho những xuyến nào?
3. Cho $n = 1$. Chứng tỏ mà không dùng định lý rằng mọi quỹ đạo với $\nu \ne 0$ đều tồn tại.
:::
