---
title: Các hệ Morse-Smale
source: content/N10-dynamical-systems/04-structural-stability/06-sst-morse-smale.md
source_hash: "2524ef23"
translator: agent
reviewed_by: ""
---

Trên một mặt, một dòng ổn định có hữu hạn điểm cân bằng và quỹ đạo tuần hoàn, tất cả đều hyperbolic, và không có đường nối yên ngựa. Trong số chiều cao hơn, một đa tạp ổn định và một đa tạp không ổn định có thể gặp nhau mà không dễ vỡ, miễn là chúng gặp nhau một cách hoành. Mục này phát biểu các điều kiện một cách tổng quát, kiểm tra chúng cho một dòng gradient trên mặt xuyến, và giải thích vì sao các hệ ổn định vẫn có thể phức tạp.

## Các điều kiện

::: definition def:sst-morse-smale (Hệ Morse-Smale)
Một dòng trên một mặt compact hoặc một miền compact của $\mathbb{R}^n$ là một **hệ Morse-Smale** nếu

1. các điểm không lang thang của nó là các điểm của hữu hạn điểm cân bằng và quỹ đạo tuần hoàn, tất cả đều hyperbolic;
2. với hai đối tượng bất kỳ trong số này, đa tạp không ổn định của đối tượng thứ nhất và đa tạp ổn định của đối tượng thứ hai gặp nhau một cách hoành (@def:stm-transverse) tại mọi điểm chung.

Một vi phôi là một hệ Morse-Smale nếu điều tương tự đúng với hữu hạn điểm tuần hoàn hyperbolic thay cho các điểm cân bằng và các quỹ đạo tuần hoàn.
:::

Trên một mặt, điều kiện 2 nói rằng không có đường nối yên ngựa nào. Thật vậy, đa tạp không ổn định của một điểm yên ngựa và đa tạp ổn định của một điểm yên ngựa là các đường cong, và nếu chúng gặp nhau tại một điểm $x$ thì chúng chứa quỹ đạo của $x$. Khi đó cả hai đều tiếp xúc với trường vectơ tại $x$, nên các tiếp tuyến của chúng trùng nhau và không sinh ra mặt phẳng. Các cách gặp nhau khác, chẳng hạn một đường cong không ổn định đi vào lưu vực mở của một điểm hút, là hoành. Vậy trên một mặt compact định hướng được, các điều kiện của @thm:sst-peixoto nói đúng rằng dòng là Morse-Smale. Các vi phôi của @thm:sst-interval là các vi phôi Morse-Smale tăng của một khoảng.

## Các dòng gradient

Cho $V$ là một hàm $C^2$ trên mặt xuyến, tức là một hàm trên $\mathbb{R}^2$ có chu kỳ $1$ theo mỗi biến. Dòng gradient của nó là $x' = -\nabla V(x)$, như trong @def:lyap-gradient-system. Dọc một nghiệm, $\frac{d}{dt} V(x(t)) = -|\nabla V(x(t))|^2$, nên $V$ giảm ngặt trừ tại các điểm tới hạn, đó là các điểm cân bằng. Phép tuyến tính hóa tại một điểm tới hạn là $-\operatorname{Hess} V$, một ma trận đối xứng có các trị riêng thực. Một điểm tới hạn là *không suy biến* nếu ma trận Hesse khả nghịch, và khi đó điểm cân bằng là hyperbolic: một điểm đẩy tại một điểm cực đại, một điểm hút tại một điểm cực tiểu và một điểm yên ngựa tại một điểm yên ngựa của $V$.

Một dòng gradient không có quỹ đạo tuần hoàn, vì $V$ giảm. Các điểm không lang thang của nó là các điểm tới hạn. Thật vậy, nếu $x$ không phải điểm tới hạn thì $V(\varphi_1(x)) < V(x)$, và theo tính liên tục có một lân cận $U$ của $x$ với $V(\varphi_1(y)) < \inf_U V$ khi $y \in U$. Vì $V$ giảm dọc các quỹ đạo, $\varphi_t(U)$ không gặp $U$ với mọi $t \ge 1$. Vậy một dòng gradient có các điểm tới hạn không suy biến thỏa điều kiện 1, và nó là Morse-Smale khi các đa tạp ổn định và không ổn định của nó gặp nhau một cách hoành.

::: example ex:sst-torus-gradient (Một dòng gradient trên mặt xuyến)
Cho $V(x, y) = \cos 2\pi x + \cos 2\pi y$ trên mặt xuyến. Dòng gradient của nó là
$$ x' = 2\pi \sin 2\pi x , \qquad y' = 2\pi \sin 2\pi y . $$ {#eq:sst-torus-flow}
Các điểm tới hạn là các điểm với $\sin 2\pi x = \sin 2\pi y = 0$: điểm cực đại $(0, 0)$ với $V = 2$, điểm cực tiểu $(\frac12, \frac12)$ với $V = -2$, và các điểm yên ngựa $(\frac12, 0)$ và $(0, \frac12)$ với $V = 0$. Phép tuyến tính hóa tại $(a, b)$ là $\operatorname{diag}(4\pi^2 \cos 2\pi a, \, 4\pi^2 \cos 2\pi b)$, nên cả bốn điểm đều hyperbolic. Hai phương trình tách rời nhau, và $\tan \pi x(t) = e^{4\pi^2 t} \tan \pi x(0)$, nên các quỹ đạo là các đường cong $\tan \pi y = k \tan \pi x$.

Tại điểm yên ngựa $(\frac12, 0)$, hướng $x$ co lại và hướng $y$ giãn ra. Đa tạp không ổn định của nó là đường tròn $x = \frac12$ bỏ đi điểm cực tiểu, và đa tạp ổn định của nó là đường tròn $y = 0$ bỏ đi điểm cực đại. Với điểm yên ngựa $(0, \frac12)$ các vai trò được đổi chỗ: đa tạp không ổn định là đường tròn $y = \frac12$ và đa tạp ổn định là đường tròn $x = 0$, bỏ đi điểm cực tiểu và điểm cực đại. Đa tạp không ổn định của mỗi điểm yên ngựa không gặp đa tạp ổn định của điểm kia, và mọi cách gặp nhau khác đều là với tập ổn định mở của điểm cực tiểu hoặc tập không ổn định mở của điểm cực đại. Vậy dòng là Morse-Smale (@fig:sst-morse-smale).
:::

::: figure fig:sst-morse-smale {fig=n10-sst-morse-smale width=0.55}
Dòng gradient @eq:sst-torus-flow của $V = \cos 2\pi x + \cos 2\pi y$ trên mặt xuyến, vẽ trên hình vuông đơn vị với các cạnh đối diện được dán lại. Bốn góc là một điểm, điểm cực đại (chấm rỗng), và tâm hình vuông là điểm cực tiểu (chấm). Các đa tạp không ổn định của các điểm yên ngựa $(\frac12, 0)$ và $(0, \frac12)$ là các đường thẳng $x = \frac12$ và $y = \frac12$ (màu nhấn), và các đa tạp ổn định của chúng là các cạnh (nét đứt). Các quỹ đạo màu xám chạy từ điểm cực đại tới điểm cực tiểu.
:::

Không phải mọi dòng gradient đều là Morse-Smale. Dựng đứng một mặt xuyến tròn xoay trên mặt bàn, và cho $V$ là độ cao. Bốn điểm tới hạn của nó là đáy và đỉnh của mặt xuyến và đáy và đỉnh của lỗ. Hai điểm tới hạn trên lỗ là các điểm yên ngựa, và đường tròn trong của lỗ gồm hai quỹ đạo chạy từ điểm yên ngựa trên xuống điểm yên ngựa dưới. Đây là các đường nối yên ngựa, nên dòng không phải là Morse-Smale, và một độ nghiêng nhẹ của mặt xuyến phá vỡ chúng (@exr:sst-upright-torus).

## Định lý Palis và Smale

::: theorem thm:sst-palis-smale (Các hệ Morse-Smale là ổn định)
Một dòng Morse-Smale trên một đa tạp compact, và một vi phôi Morse-Smale của một đa tạp compact, là ổn định cấu trúc.
:::

Định lý là của Palis và Smale [@palis1970], và nó được phát biểu ở đây không có chứng minh. Chứng minh mở rộng chứng minh của Peixoto cho @thm:sst-peixoto. Gần mỗi điểm cân bằng và mỗi quỹ đạo tuần hoàn, định lý Hartman-Grobman cho một phép liên hợp. Tính hoành cho phép mở rộng nó dọc theo các đa tạp ổn định và không ổn định, từ các điểm đẩy về phía các điểm hút, trong khi các đa tạp của một hệ gần đó vẫn hoành. Trong mặt phẳng và trên các mặt định hướng được, các dòng Morse-Smale là trù mật, theo định lý Peixoto.

Trong số chiều cao hơn thì không, và các hệ ổn định có thể phức tạp hơn nhiều. Ánh xạ con mèo ổn định cấu trúc theo @thm:sst-cat-map, nhưng các điểm tuần hoàn của nó trù mật, nên mọi điểm đều không lang thang và nó không phải là Morse-Smale. Nó là ví dụ đơn giản nhất của một vi phôi hyperbolic tại mọi điểm. Anosov [@anosov1967] chứng minh rằng mọi vi phôi và dòng như vậy đều ổn định cấu trúc, trong đó có các dòng trắc địa của các mặt có độ cong âm. Một điểm đồng luân hoành (@sec:stm-homoclinic) còn tồn tại qua một thay đổi nhỏ của một ánh xạ, và Chương 9 chỉ ra rằng gần nó có một móng ngựa với vô hạn điểm tuần hoàn. Vậy các ánh xạ có một điểm đồng luân hoành tạo thành một tập mở, và không ánh xạ nào trong số đó là Morse-Smale. Bài tổng quan của Smale [@smale1967] đề xuất tính hyperbolic của tập các điểm không lang thang, chứ không phải tính hữu hạn, làm điều kiện cho tính ổn định, và chương trình này định hình ngành trong những thập kỷ tiếp theo.

::: check chk:sst-morse-smale
1. Tìm các điểm tới hạn của $V(x, y) = \cos 2\pi x$ trên mặt xuyến. Chúng có không suy biến không?
2. Với @eq:sst-torus-flow, quỹ đạo nào đi qua $(\frac14, \frac14)$, và nó bắt đầu và kết thúc ở đâu?
3. Vì sao một điểm hút và một điểm đẩy không bao giờ có thể tạo thành một đường nối yên ngựa theo nghĩa của @def:sst-saddle-connection?
:::
