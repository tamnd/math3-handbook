---
title: "Một xích không bao giờ quay lại"
source: content/C13-monte-carlo-methods/06-general-state-chains/01-gssc-opening.md
source_hash: "47c709a7"
translator: agent
reviewed_by: ""
---

Lấy một số $\rho \in (-1, 1)$, đặt $s = \sqrt{1 - \rho^2}$, và cho $\xi_1, \xi_2, \ldots$ là các biến chuẩn tắc i.i.d. *Xích AR(1)* là
$$ X_{n+1} = \rho X_n + s \, \xi_{n+1} , \qquad n \ge 0 . $$ {#eq:gssc-ar1}
Đây là xích của @ex:mkv-ar1 với phương sai của nhiễu là $1 - \rho^2$, để phân phối $\mathcal{N}(0, 1)$ là bất biến. Trong chương này $\rho = 0.9$ nếu không nói khác, và khi đó $s = 0.43589$.

## Không trạng thái nào được thăm hai lần

Cố định một điểm $x$. Khi biết $X_0, \ldots, X_n$, trạng thái kế tiếp $X_{n+1}$ có phân phối chuẩn với trung bình $\rho X_n$ và phương sai $s^2 > 0$. Một phân phối chuẩn không gán khối lượng nào cho điểm $x$, nên $\mathbb{P}(X_{n+1} = x) = 0$ với mỗi $n$. Một hợp đếm được của các biến cố có xác suất $0$ có xác suất $0$, nên
$$ \mathbb{P}(X_n = x \text{ với ít nhất một } n \ge 1) = 0 \quad \text{với mọi } x \in \mathbb{R} . $$
Theo ngôn ngữ của P4, mọi trạng thái đều tạm thời. Các thời điểm quay lại $\tau_x^+$ bằng vô cùng với xác suất $1$, không có chuyến đi nào, và các chứng minh của @thm:cmc-invariant-measure và @thm:cmc-ergodic không có gì để bắt đầu.

## Dù vậy các trung bình vẫn hội tụ

@fig:gssc-opening cho thấy một quỹ đạo xuất phát từ $X_0 = 3$. Nó quên điểm xuất phát sau khoảng 30 bước, rồi dao động quanh $0$. Chương trình `examples/C13/chains` chạy một quỹ đạo dài hơn từ $X_0 = 3$ với hạt giống $(2026, 61)$. Bảng dưới đây cho trung bình chạy của $X_k^2$ và tỉ lệ các thời điểm $k < n$ có $X_k \in [-1, 1]$.

| $n$ | $\frac1n \sum_{k<n} X_k^2$ | tỉ lệ trong $[-1, 1]$ |
| --- | --- | --- |
| $10^2$ | $1.9461$ | $0.5600$ |
| $10^3$ | $1.0272$ | $0.6880$ |
| $10^4$ | $0.9490$ | $0.7024$ |
| $10^5$ | $0.9968$ | $0.6829$ |
| $10^6$ | $1.0083$ | $0.6809$ |

Các giới hạn có vẻ là $1$ và $0.6827$, tức là trung bình của $Z^2$ và xác suất $\mathbb{P}(\lvert Z \rvert \le 1) = 2\Phi(1) - 1 = 0.682689$ với một biến chuẩn tắc $Z$. Ở đây $\Phi$ là hàm phân phối của $Z$. Vậy xích hành xử như một xích hồi quy dương với phân phối bất biến $\mathcal{N}(0, 1)$, dù không trạng thái nào được thăm lại.

## Cái gì thay cho một trạng thái hồi quy

Xích không quay lại một điểm, nhưng nó quay lại khoảng $C = [-1, 1]$ hết lần này đến lần khác. Từ mọi $x \in C$, mật độ của trạng thái kế tiếp không nhỏ hơn một hàm cố định $g$ có khối lượng $\varepsilon = 0.03895$ (@sec:gssc-irreducible). Vậy ở mỗi lần thăm $C$ ta có thể tung một đồng xu: với xác suất $\varepsilon$, trạng thái kế tiếp được rút từ một phân phối $\nu$ không phụ thuộc vào $x$. Tại một thời điểm như vậy xích bắt đầu lại, giống như một xích đếm được bắt đầu lại khi quay về một trạng thái. Các thời điểm của những lần bắt đầu lại này cắt quỹ đạo thành các chu kỳ i.i.d., và các chứng minh của P4 vẫn đi qua được với các chu kỳ thay cho các chuyến đi.

Chương này thực hiện kế hoạch đó. @sec:gssc-kernels xây dựng khái niệm phân phối bất biến cho các hạch, và @sec:gssc-irreducible định nghĩa các tập nhỏ. @sec:gssc-splitting đưa đồng xu vào một xích, và @sec:gssc-regeneration chứng minh rằng các chu kỳ là i.i.d. @sec:gssc-harris và @sec:gssc-ergodic chứng minh sự tồn tại của phân phối bất biến và định lý ergodic, dưới một cận cho thời điểm quay lại $C$. @sec:gssc-doeblin chứng minh một tốc độ hình học khi toàn bộ không gian là tập nhỏ, và @sec:gssc-next giải thích vì sao sự hội tụ của các phân phối cần thêm một điều kiện nữa.

::: check chk:gssc-opening

1. Vì sao $\mathbb{P}(X_{n+1} = x \mid X_n) = 0$ đối với xích AR(1), và vì sao cùng lập luận đó không đúng cho một xích trên $\mathbb{Z}$?
2. Cho $\rho = 0$. Các $X_n$ là gì, và các trung bình trong bảng hội tụ về đâu?
3. Tỉ lệ trong $[-1, 1]$ tại $n = 10^4$ là $0.7024$. Các trạng thái liên tiếp tương quan mạnh với nhau. Để ước lượng thô, hãy lấy phương sai của tỉ lệ bằng $19$ lần giá trị i.i.d. $p(1 - p)/n$ với $p = 0.6827$. Thừa số $19$ là thừa số mà @exr:gssc-cycle-variance tìm được cho $f(x) = x$. Giá trị $0.7024$ có cách xa $0.6827$ không?
:::
