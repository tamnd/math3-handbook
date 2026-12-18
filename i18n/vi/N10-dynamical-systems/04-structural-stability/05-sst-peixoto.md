---
title: Các dòng trong mặt phẳng
source: content/N10-dynamical-systems/04-structural-stability/05-sst-peixoto.md
source_hash: "5d597465"
translator: agent
reviewed_by: ""
---

Với các dòng, các câu hỏi giống như với các ánh xạ, với một thay đổi trong điều được coi là “cùng một động lực”. Mục này đưa ra khái niệm đúng và chỉ ra hai cách mà một dòng phẳng có thể không ổn định. Sau đó nó phát biểu định lý Andronov, Pontryagin và Peixoto, liệt kê mọi cách như vậy trên một mặt.

## Sự tương đương của các dòng

Một phép liên hợp của các dòng, như trong @def:lzn-conjugate nhưng trên toàn miền, giữ thời gian. Nó ánh xạ nghiệm đi qua $x$ tại thời điểm $t$ tới nghiệm đi qua $h(x)$ tại thời điểm $t$. Vậy nó giữ các chu kỳ của các quỹ đạo tuần hoàn. Một thay đổi nhỏ của một trường vectơ làm thay đổi các chu kỳ này, nên không dòng nào có một quỹ đạo tuần hoàn có thể ổn định sai khác một phép liên hợp. Khái niệm đúng quên thời gian và giữ các quỹ đạo cùng với hướng của chúng. Hai dòng là *tương đương tô pô* nếu một phép đồng phôi $h$ ánh xạ mỗi quỹ đạo của dòng thứ nhất lên một quỹ đạo của dòng thứ hai, giữ nguyên chiều của thời gian.

Một phép tương đương ánh xạ điểm cân bằng thành điểm cân bằng, vì đó là các quỹ đạo chỉ gồm một điểm, và quỹ đạo tuần hoàn thành quỹ đạo tuần hoàn, vì đó là các quỹ đạo là đường cong đóng. Nó giữ các tập giới hạn của @def:pbt-omega-limit: $h(\omega(x)) = \omega(h(x))$ và $h(\alpha(x)) = \alpha(h(x))$, vì $h$ ánh xạ nửa thuận của một quỹ đạo lên nửa thuận của quỹ đạo ảnh. Với các trường vectơ $X$ và $Y$, $d_1(X, Y)$ là khoảng cách lớn nhất giữa các giá trị của chúng và giữa các đạo hàm của chúng, như trong @def:sst-c1-distance; trên một mặt đóng nó được đo trong hữu hạn bản đồ phủ mặt đó. Cho $X$ là một trường vectơ trên một miền compact của mặt phẳng hoặc trên một mặt đóng. Nó là ổn định cấu trúc nếu có một $\varepsilon > 0$ sao cho mọi trường $C^1$ $Y$ với $d_1(X, Y) < \varepsilon$ đều có một dòng tương đương tô pô với dòng của $X$.

## Các đường nối yên ngựa

::: definition def:sst-saddle-connection (Đường nối yên ngựa)
Một quỹ đạo của một dòng phẳng nằm trong đa tạp không ổn định của một điểm yên ngựa $p$ và trong đa tạp ổn định của một điểm yên ngựa $q$ là một **đường nối yên ngựa**. Khi $p = q$, nó là một quỹ đạo đồng luân.
:::

Một đường nối yên ngựa là một quỹ đạo có giới hạn $\alpha$ và giới hạn $\omega$ là các điểm yên ngựa. Một phép tương đương ánh xạ nó thành một quỹ đạo cùng loại. Hình mở đầu @fig:sst-opening gợi ý vì sao các đường nối yên ngựa dễ vỡ. Đa tạp không ổn định của một điểm yên ngựa và đa tạp ổn định của điểm yên ngựa kia là hai đường cong trong mặt phẳng, và một thay đổi nhỏ đẩy chúng ra xa nhau.

::: proposition prop:sst-saddle-connection (Một đường nối yên ngựa bị đứt)
Với mỗi $\varepsilon \in \mathbb{R}$, hệ
$$ x' = 1 - x^2 , \qquad y' = xy + \varepsilon $$ {#eq:sst-connection-system}
có đúng hai điểm cân bằng, các điểm yên ngựa $(-1, \varepsilon)$ và $(1, -\varepsilon)$. Với $\varepsilon = 0$, đoạn $\{ (x, 0) : -1 < x < 1 \}$ là một đường nối yên ngựa. Với $\varepsilon \ne 0$, hệ không có đường nối yên ngựa nào, và dòng của nó không tương đương tô pô với dòng ứng với $\varepsilon = 0$.
:::

::: proof
Các điểm cân bằng có $x = \pm 1$ và khi đó $y = \mp \varepsilon$. Tại $(-1, \varepsilon)$ ma trận Jacobi là $\left(\begin{smallmatrix} 2 & 0 \\ \varepsilon & -1 \end{smallmatrix}\right)$, và tại $(1, -\varepsilon)$ nó là $\left(\begin{smallmatrix} -2 & 0 \\ -\varepsilon & 1 \end{smallmatrix}\right)$, nên cả hai đều là điểm yên ngựa. Các đường thẳng $x = \pm 1$ là bất biến, và trên chúng các quỹ đạo khác các điểm yên ngựa rời khỏi mọi tập bị chặn. Trong dải $|x| < 1$, $x$ tăng từ $-1$ tới $1$ dọc mọi quỹ đạo, và trong các miền $|x| > 1$ các quỹ đạo chạy ra vô cùng theo một chiều thời gian. Vậy một đường nối yên ngựa phải nằm trong dải, và nó chạy từ $(-1, \varepsilon)$ tới $(1, -\varepsilon)$.

Dọc một quỹ đạo trong dải ta có thể lấy $x = \tanh t$. Khi đó $y' = y \tanh t + \varepsilon$ là tuyến tính, và với $\gamma(t) = 2\arctan e^t$, hàm Gudermann cộng $\frac\pi2$, có đạo hàm là $\operatorname{sech} t$, các nghiệm của nó là
$$ y(t) = \cosh t \, \big( C + \varepsilon \gamma(t) \big) . $$
Khi $t \to -\infty$, $\cosh t \to \infty$ và $\gamma(t) \to 0$, nên $y$ bị chặn chỉ khi $C = 0$, và khi đó $y \to \varepsilon$. Khi $t \to \infty$, $\gamma(t) \to \pi$, nên $y$ bị chặn chỉ khi $C = -\pi\varepsilon$, và khi đó $y \to -\varepsilon$. Vậy nhánh của $W^u(-1, \varepsilon)$ trong dải và nhánh của $W^s(1, -\varepsilon)$ trong dải là
$$ y = \varepsilon \cosh t \gamma(t) , \qquad y = -\varepsilon \cosh t \, \big( \pi - \gamma(t) \big) , $$ {#eq:sst-connection-branches}
cắt đường thẳng $x = 0$ tại $y = \frac{\pi}{2}\varepsilon$ và tại $y = -\frac{\pi}{2}\varepsilon$. Chúng là cùng một quỹ đạo chỉ khi $\varepsilon = 0$, khi cả hai đều là $y = 0$. Một phép tương đương từ dòng ứng với $\varepsilon = 0$ tới dòng ứng với $\varepsilon \ne 0$ sẽ ánh xạ đường nối yên ngựa thành một đường nối yên ngựa, và không có đường nào như vậy.
:::

Khe hở giữa hai nhánh tại $x = 0$ là $\pi\varepsilon$, còn thay đổi của trường vectơ là $\varepsilon$ theo khoảng cách $C^1$, trên mọi miền bị chặn. Với $\varepsilon > 0$, nhánh không ổn định đi phía trên nhánh ổn định, và với $\varepsilon < 0$ thì đi phía dưới, như trong @fig:sst-opening. Các quỹ đạo giữa hai nhánh đổi phía. Với $\varepsilon > 0$, một quỹ đạo bắt đầu hơi phía trên điểm yên ngựa bên trái, gần đường ổn định $x = -1$ của nó, kết thúc gần đường thẳng $x = 1$ phía trên điểm yên ngựa bên phải. Với $\varepsilon < 0$, nó kết thúc phía dưới.

## Một tâm bị phá vỡ

Một tâm của một hệ tuyến tính được bao quanh bởi các quỹ đạo đóng. Một thay đổi nhỏ của ma trận biến nó thành một điểm tiêu, và các quỹ đạo đóng biến mất.

::: proposition prop:sst-center (Một tâm không ổn định)
Với $\varepsilon \in \mathbb{R}$ cho
$$ x' = -y + \varepsilon x , \qquad y' = x + \varepsilon y . $$ {#eq:sst-center-family}
Với $\varepsilon = 0$, mọi quỹ đạo khác $0$ là một đường tròn. Với $\varepsilon \ne 0$, không quỹ đạo nào đóng ngoại trừ điểm cân bằng $0$. Trên hình tròn bán kính $R$, khoảng cách $C^1$ giữa các trường ứng với $\varepsilon$ và với $0$ là $|\varepsilon|(R + 1)$, và hai dòng không tương đương tô pô.
:::

::: proof
Trong tọa độ cực, hệ là $r' = \varepsilon r$, $\theta' = 1$, nên $r(t) = r_0 e^{\varepsilon t}$. Với $\varepsilon = 0$, bán kính không đổi và mọi quỹ đạo là một đường tròn. Với $\varepsilon \ne 0$, bán kính đơn điệu ngặt dọc mọi quỹ đạo khác $0$, nên không quỹ đạo nào như vậy trở về điểm xuất phát. Hiệu của các trường là $\varepsilon(x, y)$, có chuẩn không quá $|\varepsilon| R$ trên hình tròn, và đạo hàm của nó là $\varepsilon I$, có chuẩn $|\varepsilon|$. Một phép tương đương ánh xạ quỹ đạo đóng thành quỹ đạo đóng, nên các dòng không tương đương.
:::

@fig:sst-center cho thấy ba chân dung pha.

::: figure fig:sst-center {fig=n10-sst-center panels=3 width=1.0}
Họ @eq:sst-center-family. (a) Với $\varepsilon = -0.1$, một điểm tiêu ổn định: hai quỹ đạo xoắn vào từ bán kính $1$ trong bốn vòng. (b) Với $\varepsilon = 0$, một tâm: các đường tròn bán kính $0.3$, $0.6$ và $0.9$. (c) Với $\varepsilon = 0.1$, một điểm tiêu không ổn định: hai quỹ đạo xoắn ra tới bán kính $1$ trong bốn vòng.
:::

Điều tương tự xảy ra với các tâm phi tuyến. Các chu trình Lotka-Volterra của N4 bao quanh một tâm, và thêm sự cạnh tranh giữa các con mồi phá hủy tất cả chúng (@pit:phpl-lv-fragile). Trong @prop:lzn-center-fails, một số hạng phi tuyến cỡ $\varepsilon$ biến một tâm thành một điểm tiêu; ở đó phép tuyến tính hóa vẫn là một tâm, còn ở đây chính phần tuyến tính thay đổi.

## Định lý Andronov, Pontryagin và Peixoto

Một quỹ đạo tuần hoàn $\Gamma$ của một dòng phẳng là hyperbolic nếu nhân tử của nó, tức là đạo hàm của ánh xạ Poincaré tại điểm của $\Gamma$ trên một đoạn cắt ngang, khác $1$ (@prop:hgr-cycle-multipliers). Một điểm $x$ là *không lang thang* nếu với mọi lân cận $U$ của $x$ và mọi $T > 0$ có một $t > T$ với $\varphi_t(U) \cap U \ne \emptyset$. Các điểm cân bằng và các điểm của các quỹ đạo tuần hoàn là không lang thang.

::: theorem thm:sst-peixoto (Các dòng ổn định cấu trúc trên các mặt)
Cho $X$ là một trường vectơ $C^1$ trên một mặt đóng định hướng được, hoặc trên một hình tròn đóng trong mặt phẳng với $X$ hướng vào trong trên đường tròn biên. Khi đó $X$ là ổn định cấu trúc khi và chỉ khi

1. các điểm cân bằng của nó là hyperbolic, và các quỹ đạo tuần hoàn của nó là hyperbolic;
2. không có đường nối yên ngựa nào;
3. các điểm không lang thang là các điểm cân bằng và các điểm của hữu hạn quỹ đạo tuần hoàn.

Các trường ổn định cấu trúc tạo thành một tập mở và trù mật theo khoảng cách $C^1$.
:::

Định lý được phát biểu ở đây không có chứng minh. Andronov và Pontryagin [@andronov1937] công bố trường hợp hình tròn năm 1937. Ở đó, với một trường có hữu hạn điểm cân bằng, mọi tập giới hạn là một điểm cân bằng, một quỹ đạo tuần hoàn hoặc các điểm cân bằng được nối bởi các quỹ đạo (@cor:pbt-general). Peixoto [@peixoto1962] chứng minh định lý trên các mặt đóng định hướng được năm 1962, kể cả tính trù mật. Trên hình tròn, điều kiện 3 suy ra từ 1 và 2. Trên mặt xuyến thì không: một dòng có hệ số góc vô tỉ không có điểm cân bằng, không có quỹ đạo tuần hoàn và không có đường nối yên ngựa, nhưng mọi điểm đều không lang thang và mọi quỹ đạo đều trù mật.

Các điều kiện là điển hình theo nghĩa của câu cuối. Một trường vectơ điển hình thỏa chúng, và một trường vi phạm chúng có thể được đưa, bằng một thay đổi nhỏ tùy ý, thành một trường thỏa chúng. Chứng minh chiều “nếu” dựng phép tương đương từng mảnh một, gần các điểm cân bằng bằng định lý Hartman-Grobman, gần các quỹ đạo tuần hoàn bằng các ánh xạ Poincaré của chúng, và ở giữa thì dọc theo các quỹ đạo. Chứng minh tính trù mật loại bỏ các đường nối yên ngựa bằng các phép xoay nhỏ của trường, như trong @prop:sst-saddle-connection.

Với các chân dung pha của N4, Chương 11, định lý cho một phép thử. Con lắc $x'' = -\sin x$ có các tâm tại $(2k\pi, 0)$, và các đường phân lưu nối các điểm yên ngựa tại $(\pm\pi, 0)$, nên nó không đạt hai lần. Con lắc tắt dần (@ex:lyap-damped-pendulum) có một điểm hút tại $0$ và các điểm yên ngựa tại $(\pm\pi, 0)$, và các đường phân lưu đi tới các điểm hút, nên phần này của chân dung pha của nó còn nguyên qua các thay đổi nhỏ. Một hệ gradient không có quỹ đạo tuần hoàn (@prop:phpl-gradient-no-cycle), và @sec:sst-morse-smale chỉ ra khi nào nó ổn định.

::: check chk:sst-peixoto
1. Tính $\gamma(0)$, và dùng @eq:sst-connection-branches để tìm nơi hai nhánh cắt $x = 0$ với $\varepsilon = 0.15$.
2. Các dòng của $x' = -y$, $y' = x$ và $x' = -2y$, $y' = 2x$ có liên hợp không? Chúng có tương đương tô pô không?
3. Trường $x' = x - x^3$, $y' = -y$ trên hình vuông $|x|, |y| \le 2$ có thỏa các điều kiện 1 và 2 của @thm:sst-peixoto không? Tìm các điểm yên ngựa của nó và các quỹ đạo rời khỏi chúng.
:::
