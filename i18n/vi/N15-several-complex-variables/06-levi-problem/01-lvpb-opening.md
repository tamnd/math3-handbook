---
title: "Ba mươi năm"
source: content/N15-several-complex-variables/06-levi-problem/01-lvpb-opening.md
source_hash: "dc1db2d5"
translator: agent
reviewed_by: ""
---

Chương 4 kết thúc bằng một phép kiểm tra. Với một miền có biên thuộc lớp $C^2$, ta xét các đạo hàm cấp hai của một hàm xác định tại mỗi điểm biên, và kiểm tra dấu trong @eq:plsh-levi-condition. E. E. Levi tìm ra điều kiện này năm 1910 [@levi1910]. Theo @thm:plsh-holomorphy và @thm:plsh-levi, mỗi miền chỉnh hình có biên như vậy đều vượt qua phép kiểm tra.

Bây giờ giả sử một miền vượt qua phép kiểm tra. Miền này có là miền chỉnh hình không? Chương 3 và Chương 4 không trả lời câu hỏi này. Có thể xảy ra trường hợp một miền vượt qua phép kiểm tra, mà mỗi hàm chỉnh hình trên miền đó vẫn thác triển được qua cùng một phần cố định của biên. Câu hỏi này là **bài toán Levi**, và lời giải đầu tiên, cho $n = 2$, được Oka công bố năm 1941 [@noguchi2018].

## Một hàm ở gần một điểm biên

Ta hãy xem khó khăn nằm ở đâu. Cho $p$ là một điểm biên giả lồi mạnh của $\Omega$. Theo @prop:plsh-narasimhan, có một ánh xạ song chỉnh hình $\Psi$ trên một lân cận $U$ của $p$ sao cho $\Psi(\Omega \cap U)$ lồi. Một tập mở lồi nằm về một phía của một siêu phẳng thực đi qua một điểm biên cho trước. Vậy có một hàm tuyến tính phức $\ell$ với
$$ \operatorname{Re} \ell\bigl( \Psi(z) - \Psi(p) \bigr) < 0 \qquad \text{với } z \in \Omega \cap U . $$ {#eq:lvpb-support}
Hàm $g(z) = 1 / \ell(\Psi(z) - \Psi(p))$ chỉnh hình trên $\Omega \cap U$, và dần tới $\infty$ khi $z \to p$. Hàm này không thác triển được lên một lân cận của $p$. Vậy bài toán đã được giải ở gần $p$.

::: example ex:lvpb-lucky (Một hàm địa phương xác định trên toàn miền)
Cho $\Omega = \{ (z, w) \in \mathbb{C}^2 : \lvert w - \bar z \rvert < 1 \}$ và $p = (0, 1)$. Ở đây $\rho = \lvert w - \bar z \rvert^2 - 1 = \lvert z \rvert^2 + \lvert w \rvert^2 - 2 \operatorname{Re}(zw) - 1$ là một hàm xác định với dạng Levi $\lvert w_1 \rvert^2 + \lvert w_2 \rvert^2$. Đặt $q(z, w) = w - 1 - zw$. Tính trực tiếp, ta được
$$ 2 \operatorname{Re} q = \rho - \lvert z \rvert^2 - \lvert w - 1 \rvert^2 . $$
Trong $\Omega$, vế phải âm, nên $q \ne 0$ ở đó, và $q(p) = 0$. Vậy $1/q$ chỉnh hình trên toàn bộ $\Omega$ và dừng lại tại $p$. Chẳng hạn $q(0, \frac12) = -\frac12$, còn ở vế phải ta có $-\frac34 - 0 - \frac14 = -1$.
:::

Ở đây, hàm địa phương xác định trên toàn miền ngay từ đầu, vì $\rho$ là một đa thức bậc 2. Trong trường hợp tổng quát, $g$ chỉ tồn tại trên $\Omega \cap U$.

Điều ta cần là một cách đi từ một hàm địa phương đến một hàm toàn cục. Lấy một hàm trơn $\chi$ bằng 1 ở gần $p$ và bằng 0 ở ngoài một phần compact của $U$. Khi đó $\chi g$ là một hàm trên toàn bộ $\Omega$, nhưng không chỉnh hình. Sai số của hàm này là $\bar\partial(\chi g) = g \, \bar\partial \chi$. Nếu ta giải được phương trình
$$ \bar\partial u = g \, \bar\partial \chi $$ {#eq:lvpb-correct}
trên $\Omega$ với một hàm $u$ bị chặn ở gần $p$ thì $\chi g - u$ chỉnh hình trên $\Omega$ và dần tới $\infty$ tại $p$.

Có hai trở ngại. Ta cần một cận cho $u$ ở gần một điểm biên, trong khi các đánh giá của Chương 5 là các tích phân trên $\Omega$. Và tại một điểm giả lồi yếu, có thể không có hàm $g$ nào thuộc loại này, như miền @eq:plsh-kohn-nirenberg cho thấy. Vì vậy ta không làm việc ở biên. Theo @thm:dhol-cartan-thullen, chỉ cần chỉ ra rằng $\Omega$ lồi chỉnh hình, và đây là một khẳng định về các điểm và các tập compact ở bên trong $\Omega$.

## Một phương pháp, nhiều bài toán

Phương pháp có ba bước. Ta dựng một hàm trơn từ dữ kiện địa phương bằng một hàm cắt hoặc một phân hoạch đơn vị. Ta tính sai số của hàm này, là một dạng trơn $f$ kiểu $(0, 1)$ với $\bar\partial f = 0$. Sau đó ta giải $\bar\partial u = f$ trên $\Omega$ và trừ đi $u$.

Trọng quyết định $u$ nhỏ hoặc bằng 0 ở đâu. Bảng sau cho thấy các cách dùng trong chương này. Chỉ cách dùng cuối cùng gặp một trở ngại mà không trọng nào loại bỏ được.

| Mục | Dữ kiện địa phương | Hàm toàn cục | Trọng |
|---|---|---|---|
| @sec:lvpb-separate | giá trị 1 ở gần một điểm | lớn tại điểm đó, nhỏ trên một tập compact | lớn ở ngoài tập compact, có một cực điểm tại điểm đó |
| @sec:lvpb-runge | một hàm ở gần một tập compact | gần với hàm đó trên tập compact | lớn ở ngoài tập compact |
| @sec:lvpb-cousin | giá trị trên một siêu phẳng, cực điểm, giá trị tại các điểm | có các giá trị hoặc cực điểm này | tự do, hoặc có cực điểm tại các điểm |
| @sec:lvpb-cousin-two | không điểm | có các không điểm này | tự do, nhưng tôpô của $\Omega$ có thể không cho phép |

Hai bước đầu thực hiện được trên mỗi tập mở. Bước thứ ba cần một giả thiết: trên vỏ cầu của @ex:dbar-shell, bước này thất bại.

::: check chk:lvpb-opening
1. Trong trường hợp một biến, mỗi tập mở đều là miền chỉnh hình. Hàm nào dừng lại tại một điểm biên cho trước $p$ của $\Omega \subset \mathbb{C}$? Hàm này có xác định trên toàn bộ $\Omega$ không?
2. Cho $\chi$ là hàm cắt trong @eq:lvpb-correct. Dạng $g \, \bar\partial\chi$ bằng 0 ở đâu? Dạng này có giá compact trong $\Omega$ không?
:::
