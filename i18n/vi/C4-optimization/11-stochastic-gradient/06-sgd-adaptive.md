---
title: "Các bước thích nghi và động lượng"
source: content/C4-optimization/11-stochastic-gradient/06-sgd-adaptive.md
source_hash: "499017bc"
translator: agent
reviewed_by: ""
---

SGD dùng một bước chung cho mọi tọa độ. Khi các tọa độ có thang đo khác nhau, một bước an toàn cho tọa độ dốc nhất lại quá ngắn cho tọa độ phẳng nhất, như với phương pháp hạ gradient ở Chương 6. Các phương pháp của mục này cho mỗi tọa độ một bước riêng, tính từ các gradient đã gặp cho đến lúc đó.

## AdaGrad

::: definition def:sgd-adagrad (AdaGrad)
Cho $g_0, g_1, \dots$ là các gradient ngẫu nhiên của một lần chạy, với các phần tử $g_{k,j}$. Phương pháp **AdaGrad** với bước $\eta > 0$ và một số nhỏ $\epsilon > 0$ cập nhật mỗi tọa độ $j$ theo
$$ x_{k+1,j} = x_{k,j} - \frac{\eta}{\sqrt{G_{k,j}} + \epsilon}\, g_{k,j} , \qquad G_{k,j} = \sum_{s=0}^{k} g_{s,j}^2 . $$ {#eq:sgd-adagrad}
:::

::: lean def:sgd-adagrad
:::

::: algorithm alg:sgd-adagrad (AdaGrad) {lean="none: thủ tục dùng các gradient ngẫu nhiên và các số dấu phẩy động, nên kết quả của nó không có giá trị chính xác để chứng minh"}
Đầu vào: một quy tắc tính gradient ngẫu nhiên, một điểm xuất phát $x_0$, bước $\eta$, số $\epsilon$, và một số bước $K$.
1. đặt $G_{-1,j} = 0$ với $j = 1, \dots, d$
2. với $k = 0, \dots, K - 1$:
3. | tính một gradient ngẫu nhiên $g_k$ tại $x_k$
4. | với $j = 1, \dots, d$, đặt $G_{k,j} = G_{k-1,j} + g_{k,j}^2$ và $x_{k+1,j} = x_{k,j} - \eta\, g_{k,j} / (\sqrt{G_{k,j}} + \epsilon)$
5. trả về $x_K$
:::

Hàm `AdaGrad` trong `examples/C4/stochastic/` làm theo các bước này.

Bước của tọa độ $j$ xấp xỉ $\eta / \sqrt{G_{k,j}}$. Một tọa độ có gradient lớn nhận một bước ngắn, và một tọa độ có gradient nhỏ nhận một bước dài. Nếu các phần tử $g_{s,j}$ có độ lớn gần như nhau với mọi $s$, thì $G_{k,j}$ tăng như $k$ và bước giảm như $1/\sqrt{k}$, gần với bậc $1/\sqrt{K}$ của bước trong @thm:sgd-convex-rate. Một tọa độ hiếm khi khác không, chẳng hạn một từ hiếm trong một mô hình văn bản, giữ được một bước dài.

Cận của [@duchi2011] đúng cho học trực tuyến, trong đó hàm có thể thay đổi ở mỗi bước. Ta phát biểu nó cho một hàm lồi cố định. Cận này dùng phiên bản có phép chiếu của phương pháp. Sau mỗi bước, nó đưa điểm lặp về điểm gần nhất của một tập $X$ theo chuẩn có trọng số với bình phương $\sum_j \sqrt{G_{k,j}}\, z_j^2$, chứ không theo chuẩn Euclid. Trên một hộp, đây là phép cắt ngọn, từng tọa độ một.

::: theorem thm:sgd-adagrad-rate (Tốc độ của AdaGrad) {lean="none: Mathlib không có tốc độ hội tụ cho các phương pháp thích nghi"}
Cho $f$ lồi, cho $X$ là một tập lồi đóng chứa một điểm cực tiểu $x^*$, và cho $D_\infty$ là một cận của $\lVert x - y \rVert_\infty$ với $x, y \in X$. Chạy AdaGrad, có chiếu lên $X$ theo chuẩn có trọng số này, với $\eta = D_\infty / \sqrt{2}$ trong $T$ bước với các gradient ngẫu nhiên không chệch, và đặt $\bar x_T$ là trung bình của $x_0, \dots, x_{T-1}$. Khi đó
$$ \mathbb{E} f(\bar x_T) - f^* \le \frac{\sqrt{2}\, D_\infty}{T}\, \mathbb{E} \sum_{j=1}^d \Big( \sum_{k=0}^{T-1} g_{k,j}^2 \Big)^{1/2} . $$ {#eq:sgd-adagrad-rate}
:::

Nếu mọi $\lVert g_k \rVert^2 \le G^2$, bất đẳng thức Cauchy-Schwarz chặn tổng bởi $\sqrt{d T}\, G$, và tốc độ là $O(1/\sqrt{T})$, như với SGD. Cận này có thể nhỏ hơn thế nhiều khi phần lớn các phần tử của gradient bằng không. Bước $\eta$ dùng $D_\infty$ nhưng không dùng cận nào của gradient.

Tổng $G_{k,j}$ chỉ tăng, nên các bước của AdaGrad chỉ giảm. Với một hàm không lồi, chẳng hạn hàm mất mát của một mạng nơ-ron, điều này có thể làm phương pháp dừng quá sớm. RMSProp, do T. Tieleman và G. Hinton đề xuất trong một bài giảng của một khóa học năm 2012, thay tổng bằng một trung bình với trọng số mũ, $v_{k,j} = \beta v_{k-1,j} + (1 - \beta) g_{k,j}^2$, để các gradient cũ bị quên đi.

## Adam

::: definition def:sgd-adam (Adam)
Cho $\alpha > 0$, $0 \le \beta_1 < 1$, $0 \le \beta_2 < 1$ và $\epsilon > 0$. Phương pháp **Adam** bắt đầu tại $m_0 = v_0 = 0$ và, ở bước $k = 1, 2, \dots$ với gradient ngẫu nhiên $g_k$ tại $x_{k-1}$, đặt cho mỗi tọa độ $j$
$$ m_{k,j} = \beta_1 m_{k-1,j} + (1 - \beta_1) g_{k,j} , \qquad v_{k,j} = \beta_2 v_{k-1,j} + (1 - \beta_2) g_{k,j}^2 , $$ {#eq:sgd-adam-moments}
$$ x_{k,j} = x_{k-1,j} - \alpha\, \frac{m_{k,j} / (1 - \beta_1^k)}{\sqrt{v_{k,j} / (1 - \beta_2^k)} + \epsilon} . $$ {#eq:sgd-adam-step}
:::

::: lean def:sgd-adam
:::

Phần lớn các chương trình dùng các giá trị $\beta_1 = 0.9$, $\beta_2 = 0.999$ và $\epsilon = 10^{-8}$ của [@kingma2015]. Số $m_k$ là một trung bình của các gradient trước đó với trọng số mũ, nên nó đem lại động lượng. Số $v_k$ là trung bình các bình phương của RMSProp. Các số chia $1 - \beta_1^k$ và $1 - \beta_2^k$ hiệu chỉnh việc bắt đầu tại không: nếu mọi $g_k$ đều bằng $g$, thì $m_k = (1 - \beta_1^k) g$, nên trung bình đã hiệu chỉnh bằng $g$.

::: algorithm alg:sgd-adam (Adam) {lean="none: thủ tục dùng các gradient ngẫu nhiên và các số dấu phẩy động, nên kết quả của nó không có giá trị chính xác để chứng minh"}
Đầu vào: một quy tắc tính gradient ngẫu nhiên, một điểm xuất phát $x_0$, bước $\alpha$, các trọng số $\beta_1$ và $\beta_2$, số $\epsilon$, và một số bước $K$.
1. đặt $m = 0$ và $v = 0$
2. với $k = 1, \dots, K$:
3. | tính một gradient ngẫu nhiên $g$ tại $x_{k-1}$
4. | đặt $m = \beta_1 m + (1 - \beta_1) g$ và $v = \beta_2 v + (1 - \beta_2) g^2$, theo từng phần tử
5. | đặt $\hat m = m / (1 - \beta_1^k)$ và $\hat v = v / (1 - \beta_2^k)$
6. | đặt $x_k = x_{k-1} - \alpha\, \hat m / (\sqrt{\hat v} + \epsilon)$, theo từng phần tử
7. trả về $x_K$
:::

Hàm `Adam` trong `examples/C4/stochastic/` đếm các bước từ $0$, nên các phép hiệu chỉnh của nó dùng lũy thừa $k + 1$.

@fig:sgd-adaptive so sánh ba phương pháp trên một bài toán bình phương tối thiểu hai biến, trong đó cột thứ hai của dữ liệu nhỏ hơn cột thứ nhất hai mươi lần. Ma trận Hesse có các trị riêng $0.000819$ và $0.344$, tức số điều kiện khoảng $420$. SGD với bước $0.5$ cần khoảng $1000$ bước trước khi bắt đầu tiến theo hướng phẳng. AdaGrad cho tọa độ phẳng một bước dài hơn và gần hơn khoảng $600$ lần sau $1000$ bước. Adam cũng nhanh ở lúc đầu. Bước $\alpha$ của nó không giảm, nên khoảng cách giá trị của nó sau đó tăng lên tới một mức nền, như với SGD có cỡ bước hằng.

::: figure fig:sgd-adaptive {fig=c4-sgd-adaptive width=1}
Khoảng cách giá trị trung bình $f(x_k) - f^*$ qua $50$ lần chạy trên bài toán bình phương tối thiểu với $n = 1000$ hàng trong $\mathbb{R}^2$, các thang đo cột $1$ và $0.05$ và số điều kiện $420$, từ $x_0 = 0$, trên các thang lôgarit. SGD với bước $0.5$ ở mức $2.0 \cdot 10^{-2}$ sau $1000$ bước và đạt mức nền $4.4 \cdot 10^{-5}$ của nó gần $k = 10^4$. AdaGrad với $\eta = 0.5$ ở mức $3.2 \cdot 10^{-5}$ sau $1000$ bước. Adam với $\alpha = 0.05$, $\beta_1 = 0.9$ và $\beta_2 = 0.999$ ở mức $6.7 \cdot 10^{-5}$ sau $1000$ bước rồi tăng lên $3.3 \cdot 10^{-4}$ tại $k = 20000$.
:::

## Những điều đã biết

Adam với các trọng số cố định không có cận nào thuộc loại này cho mọi bài toán lồi. S. Reddi, S. Kale và S. Kumar đưa ra một bài toán lồi một biến mà trên đó nó thất bại [@reddi2018]. Tập là $X = [-1, 1]$, và mất mát ở bước $t$ là $Cx$ khi $t$ lớn hơn một bội của $3$ đúng $1$ đơn vị, và là $-x$ trong các trường hợp còn lại, với $C > 2$. Qua ba bước, tổng các mất mát là $(C - 2)x$, nên điểm tốt nhất là $x = -1$. Với $\beta_1 = 0$ và $\beta_2 = 1/(1 + C^2)$, phép co giãn chia gradient lớn hiếm hoi $C$ cho một đại lượng cùng cỡ. Khi đó mỗi bước dịch chuyển $x$ một lượng cùng bậc, và hai bước sang phải trong mỗi ba bước thắng thế. Adam đi tới $x = 1$, điểm tệ nhất của $X$, ngay cả với các bước giảm dần $\alpha/\sqrt{t}$. Chính các tác giả này cũng đề xuất AMSGrad, phương pháp chia cho $v$ lớn nhất cho đến lúc đó, để các bước chỉ có thể giảm.

Trong thực hành, các phương pháp này được dùng trên các bài toán không lồi, nơi các định lý của chương này không áp dụng được. Ở đó, Adam với các trọng số mặc định và SGD với động lượng là hai lựa chọn thông dụng. Dạng ngẫu nhiên của phương pháp quả cầu nặng trong @def:nest-heavy-ball bước theo
$$ x_{k+1} = x_k - \alpha g_k + \beta (x_k - x_{k-1}) , $$ {#eq:sgd-heavy-ball}
với một gradient ngẫu nhiên $g_k$ tại $x_k$. Khi có nhiễu, động lượng nói chung không giữ được sự tăng tốc của @thm:nest-heavy-ball-quadratic. Trong giai đoạn mà nhiễu chiếm ưu thế, phương pháp hành xử gần giống SGD với bước $\alpha / (1 - \beta)$, vì một gradient hằng dịch chuyển $x$ một lượng $\alpha g / (1 - \beta)$ cho mỗi bước ở giới hạn. Các bước và các trọng số được điều chỉnh bằng thử nghiệm, thường với một bước giảm sau một số epoch, như trong @sec:sgd-minibatch [@bottou2018].

::: check chk:sgd-adaptive
Lấy $\epsilon = 0$. Chứng minh rằng bước đầu tiên của AdaGrad dịch chuyển mỗi tọa độ có $g_{0,j} \neq 0$ một lượng $-\eta\, \operatorname{sign}(g_{0,j})$, và bước đầu tiên của Adam dịch chuyển nó một lượng $-\alpha\, \operatorname{sign}(g_{1,j})$, bất kể độ lớn của gradient.
:::
