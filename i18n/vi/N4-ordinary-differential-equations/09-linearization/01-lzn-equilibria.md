---
title: "Điểm cân bằng của các hệ"
source: content/N4-ordinary-differential-equations/09-linearization/01-lzn-equilibria.md
source_hash: "e1da7791"
translator: agent
reviewed_by: ""
---

Trong chương này $W \subseteq \mathbb{R}^n$ là tập mở và $\mathbf{f} : W \to \mathbb{R}^n$ thuộc lớp $C^1$. Hệ là
$$ \mathbf{x}' = \mathbf{f}(\mathbf{x}) , $$ {#eq:lzn-system}
và $\varphi_t$ là dòng của nó (@def:exu-flow). Một điểm $\mathbf{p} \in W$ với $\mathbf{f}(\mathbf{p}) = \mathbf{0}$ là một điểm cân bằng, như trong @def:foe-equilibrium với $n = 1$. Khi đó hàm hằng $\mathbf{x}(t) = \mathbf{p}$ là một nghiệm với mọi $t$, nên $\varphi_t(\mathbf{p}) = \mathbf{p}$ với mọi $t$, và tập $\{\mathbf{p}\}$ là bất biến (@def:exu-invariant). Tìm các điểm cân bằng nghĩa là giải $n$ phương trình với $n$ ẩn, đó là một bài toán đại số. Câu hỏi của chương này là các nghiệm làm gì ở gần một điểm cân bằng. Trước hết ta xem bốn hệ từ cơ học, sinh thái học và dịch tễ học.

## Con lắc

::: example ex:lzn-pendulum (Con lắc tắt dần)
Một con lắc với góc $x_1$ tính từ vị trí thấp nhất, vận tốc góc $x_2$, và ma sát tỉ lệ với vận tốc, thỏa mãn
$$ x_1' = x_2 , \qquad x_2' = -\sin x_1 - c \, x_2 $$ {#eq:lzn-pendulum}
với một hằng số $c \ge 0$, trong một hệ đơn vị mà ở đó chiều dài và trọng lực cho thừa số $1$. Các điểm cân bằng là các điểm với $x_2 = 0$ và $\sin x_1 = 0$, tức là $(k\pi, 0)$ với $k$ nguyên. Với $k$ chẵn con lắc treo xuống, và với $k$ lẻ nó dựng đứng lên.
:::

Góc chỉ được xác định theo modulo $2\pi$, nên $(0, 0)$ và $(2\pi, 0)$ là cùng một vị trí. Trong mặt phẳng chúng là hai điểm khác nhau, điều này giữ lại số vòng quay. @fig:lzn-opening cho thấy các quỹ đạo với $c = \frac12$. Các điểm cân bằng với $k$ chẵn hút các điểm lân cận, và các điểm với $k$ lẻ đẩy mọi quỹ đạo trừ hai quỹ đạo. Khi không có ma sát, $c = 0$, năng lượng $E = \frac12 x_2^2 - \cos x_1$ là một tích phân đầu (@def:exu-first-integral, @ex:exu-pendulum-energy), và các quỹ đạo gần $(0, 0)$ là các đường cong đóng. Với $c > 0$ năng lượng giảm: $E' = x_2 x_2' + \sin x_1 \, x_1' = -c \, x_2^2$.

## Hai loài

Cho $x$ và $y$ là kích thước của hai quần thể, đo bằng các đơn vị thích hợp. Mỗi quần thể tăng tỉ lệ với kích thước của nó khi không có quần thể kia, và tốc độ phụ thuộc vào cả hai kích thước. Có hai mô hình chuẩn thuộc loại này.

::: example ex:lzn-predator-prey (Vật săn mồi và con mồi)
Trong hệ Lotka-Volterra
$$ x' = x (1 - y) , \qquad y' = y (x - 1) , $$
con mồi $x$ tăng lên khi không có vật săn mồi, và vật săn mồi $y$ chết dần khi không có con mồi. Các cuộc chạm trán, được đếm bằng tích $x y$, làm giảm con mồi và nuôi vật săn mồi. Các điểm cân bằng là nghiệm của $x (1 - y) = 0$ và $y (x - 1) = 0$. Hoặc $x = 0$, và khi đó $y = 0$, hoặc $y = 1$, và khi đó $x = 1$. Vậy có hai điểm cân bằng: $(0, 0)$, ở đó cả hai đều vắng mặt, và $(1, 1)$, ở đó chúng cùng tồn tại. Chương 11 nghiên cứu hệ này trên toàn bộ góc phần tư.
:::

::: example ex:lzn-competition (Hai loài cạnh tranh)
Hai loài cạnh tranh một nguồn sống tuân theo
$$ x' = x (3 - x - 2y) , \qquad y' = y (2 - x - y) . $$ {#eq:lzn-competition}
Khi không có loài kia, $x$ tăng theo quy luật logistic tới $3$ và $y$ tới $2$. Mỗi loài làm giảm tốc độ tăng trưởng của loài kia. Các điểm cân bằng thỏa $x = 0$ hoặc $x + 2y = 3$, cùng với $y = 0$ hoặc $x + y = 2$. Điều này cho bốn điểm: $(0, 0)$, $(3, 0)$, $(0, 2)$, và nghiệm $(1, 1)$ của $x + 2y = 3$, $x + y = 2$.
:::

@fig:lzn-competition cho thấy các quỹ đạo trong góc phần tư đóng, là tập bất biến vì các trục là bất biến. Hầu hết mọi quỹ đạo kết thúc tại $(3, 0)$ hoặc tại $(0, 2)$, nên một loài bị tuyệt chủng. Loài nào bị tuyệt chủng phụ thuộc vào điểm xuất phát. Một đường cong qua $(1, 1)$ tách hai kết cục, và các quỹ đạo trên nó dần tới $(1, 1)$. @sec:lzn-stable-manifold chứng tỏ rằng đường cong này là đa tạp ổn định của điểm yên ngựa $(1, 1)$.

::: figure fig:lzn-competition {fig=n4-lzn-competition width=0.62}
Hai loài cạnh tranh @eq:lzn-competition trong góc phần tư $0 \le x \le 3.6$, $0 \le y \le 2.5$. Các vòng tròn rỗng là điểm nút không ổn định $(0, 0)$ và điểm yên ngựa $(1, 1)$, và các chấm là các điểm nút ổn định $(3, 0)$ và $(0, 2)$. Các quỹ đạo dần tới điểm yên ngựa (màu nhấn) tách các quỹ đạo kết thúc tại $(3, 0)$ khỏi các quỹ đạo kết thúc tại $(0, 2)$. Các quỹ đạo rời điểm yên ngựa (nét đứt màu nhấn) kết thúc tại hai điểm nút.
:::

## Một dịch bệnh

Trong một dịch bệnh, dân số chia thành nhóm dễ nhiễm, nhóm đang nhiễm và nhóm đã loại ra, với các tỉ lệ $S$, $I$ và $R$ và $S + I + R = 1$. Một người đang nhiễm gặp những người khác với một tần suất cố định và lây cho một người dễ nhiễm với một xác suất cố định. Điều này cho các ca nhiễm mới với tốc độ $\beta S I$. Những người đang nhiễm hồi phục, hoặc tử vong, với tốc độ $\gamma I$. **Mô hình SIR** là hệ
$$ S' = -\beta S I , \qquad I' = \beta S I - \gamma I , \qquad R' = \gamma I $$ {#eq:lzn-sir}
với các hằng số $\beta, \gamma > 0$. W. O. Kermack và A. G. McKendrick đã thiết lập nó năm 1927 [@kermack1927]. Tổng $S + I + R$ không đổi, nên $R = 1 - S - I$, và hai phương trình đầu tạo thành một hệ phẳng cho $(S, I)$ trong tam giác $S, I \ge 0$, $S + I \le 1$.

::: example ex:lzn-sir (Ngưỡng của một dịch bệnh)
Các điểm cân bằng của hệ phẳng là các điểm với $I = 0$: nếu không có người đang nhiễm thì không có gì thay đổi. Vậy mỗi điểm của đoạn thẳng $\{ (S, 0) : 0 \le S \le 1 \}$ là một điểm cân bằng, và các điểm cân bằng này không cô lập. Đặt $\rho = \gamma / \beta$. Vì $I' = \beta I (S - \rho)$, số người đang nhiễm tăng đúng trong khi $S > \rho$. Vậy một dịch bệnh chỉ có thể bùng phát nếu tỉ lệ người dễ nhiễm vượt quá ngưỡng $\rho$. Trên một quỹ đạo với $I > 0$,
$$ \frac{dI}{dS} = \frac{\beta S I - \gamma I}{-\beta S I} = -1 + \frac{\rho}{S} , $$
nên $I + S - \rho \ln S$ là một tích phân đầu với $S > 0$. Với $\beta = 0.3$ và $\gamma = 0.1$, nên $\rho = \frac13$, và điểm xuất phát $S = 0.99$, $I = 0.01$, tỉ lệ đang nhiễm đạt đỉnh tại nơi $S = \rho$, với giá trị
$$ I_{\max} = 1 - \rho \ln 0.99 - \rho + \rho \ln \rho = 0.3038 . $$
Dịch bệnh kết thúc trên đường thẳng các điểm cân bằng tại giá trị $S_\infty$ với $S_\infty - \rho \ln S_\infty = 1 - \rho \ln 0.99$, tức là $S_\infty = 0.0588$. Vậy khoảng $94\%$ dân số bị nhiễm vào một thời điểm nào đó. @fig:lzn-sir cho thấy nghiệm này và một số nghiệm khác.
:::

::: figure fig:lzn-sir {fig=n4-lzn-sir width=1.0}
Mô hình SIR @eq:lzn-sir với $\beta = 0.3$ và $\gamma = 0.1$. Trái: $S$, $I$ và $R$ theo $t$ từ $S = 0.99$, $I = 0.01$. Tỉ lệ đang nhiễm đạt đỉnh $0.3038$ gần $t = 26.6$. Phải: các quỹ đạo trong mặt phẳng của $S$ và $I$. Mỗi quỹ đạo đi lên trong khi $S > \gamma/\beta = \frac13$ (nét đứt), có đỉnh trên đường thẳng đó, và kết thúc trên trục $I = 0$, trục này gồm các điểm cân bằng.
:::

Các ví dụ cho thấy các câu hỏi. Một điểm cân bằng có hút các nghiệm gần nó không, và nhanh đến đâu? Những nghiệm nào dần tới nó khi nó không hút tất cả? Một thay đổi nhỏ của hệ có làm thay đổi các câu trả lời không? Mục tiếp theo tuyến tính hóa trường tại điểm cân bằng, điều này biến các câu hỏi trên thành các câu hỏi về một ma trận.

::: check chk:lzn-equilibria
1. Tìm các điểm cân bằng của $x' = y$, $y' = x - x^3$.
2. Với con lắc @eq:lzn-pendulum với $c = 0$, hãy kiểm tra rằng $E = \frac12 x_2^2 - \cos x_1$ không đổi dọc theo các nghiệm.
3. Trong mô hình SIR với $\beta = 0.5$ và $\gamma = 0.2$, với những giá trị nào của $S$ thì $I$ tăng?
:::
