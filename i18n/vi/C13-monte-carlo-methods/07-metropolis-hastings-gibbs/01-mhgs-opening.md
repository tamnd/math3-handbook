---
title: "Một quả chuối trong mặt phẳng"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/01-mhgs-opening.md
source_hash: "ae190394"
translator: agent
reviewed_by: ""
---

Xét phân phối $\pi$ trên $\mathbb{R}^2$ với mật độ
$$ \pi(x, y) = \frac{1}{2\pi} \exp\Bigl( -\frac{x^2}{2} - \frac{(y - x^2)^2}{2} \Bigr) . $$ {#eq:mhgs-banana}
Trong chương này chữ $\pi$ là phân phối mục tiêu, và số $3.14159\ldots$ chỉ xuất hiện trong các thừa số như $2\pi$ và $\sqrt{2\pi}$ của các mật độ chuẩn. Dưới $\pi$, tọa độ thứ nhất $x$ có phân phối chuẩn tắc, và khi biết $x$, tọa độ thứ hai $y$ có phân phối chuẩn với trung bình $x^2$ và phương sai $1$. Vậy $\mathbb{E}_\pi y = \mathbb{E} x^2 = 1$ và $\operatorname{Var}_\pi y = 1 + \operatorname{Var}(x^2) = 3$. Khối lượng nằm dọc theo parabol $y = x^2$, có hình một quả chuối (@fig:mhgs-opening).

Ở đây ta biết đáp số, và đó chính là mục đích: nó cho phép ta thử một phương pháp không biết đáp số. Giả sử một chương trình tính được $\pi(x, y)$ sai khác một thừa số hằng và không làm được gì khác. Phép loại bỏ với một hàm bao chuẩn thì lãng phí, vì quả chuối uốn cong ra khỏi mọi hình elip. Phương pháp của chương này dựng một xích Markov nhận $\pi$ làm phân phối bất biến và lấy trung bình dọc theo quỹ đạo của nó.

## Metropolis bước ngẫu nhiên

Từ điểm $z = (x, y)$, xích đề xuất $z' = z + h \xi$, trong đó $\xi$ là một vectơ chuẩn tắc trong $\mathbb{R}^2$ và $h > 0$ là *cỡ bước*. Nó đi tới $z'$ với xác suất $\min(1, \pi(z')/\pi(z))$, và nếu không thì ở lại $z$. Hằng số $1/(2\pi)$ bị triệt tiêu trong tỉ số. Một bước đi lên dốc luôn được chấp nhận, và một bước đi xuống dốc được chấp nhận với xác suất bằng tỉ số của các mật độ. Đây là thuật toán của Metropolis và các cộng sự [@metropolis1953], mà P1 đã nghiên cứu trên các tập hữu hạn (@alg:metropolis).

Chương trình trong `examples/C13/mcmc` chạy $10^5$ bước từ $(0, 0)$ với ba cỡ bước, mỗi cỡ bước với hạt giống $(2026, 71)$. Sai số chuẩn lấy từ $50$ trung bình theo lô, mỗi lô $2000$ bước.

| Bước $h$ | Tỉ lệ chấp nhận | Trung bình của $y$ | Sai số chuẩn |
| --- | --- | --- | --- |
| $0.1$ | $0.928$ | $1.161$ | $0.184$ |
| $2$ | $0.247$ | $1.043$ | $0.039$ |
| $30$ | $0.0018$ | $0.905$ | $0.113$ |

Theo cùng các trung bình theo lô đó, các tỉ lệ chấp nhận có các sai số chuẩn $0.003$, $0.0015$ và $0.0002$. Cả ba ước lượng của trung bình đều cách trung bình đúng $1$ không quá hai sai số chuẩn. Bước ở giữa cho sai số chuẩn nhỏ hơn ba đến năm lần so với hai bước kia. Bước nhỏ chấp nhận gần như mọi đề xuất, nhưng mỗi bước đi đều ngắn, nên xích bò chậm dọc theo quả chuối. Sau $1000$ bước, trung bình chạy của $y$ là $-1.51$. Bước lớn đề xuất các điểm ở xa bên ngoài quả chuối, và gần như tất cả đều bị loại bỏ. Trong $1000$ bước đầu tiên nó không di chuyển lần nào, và trung bình chạy của nó vẫn là $0$.

Vậy một tỉ lệ chấp nhận cao không phải là mục đích, và một tỉ lệ thấp cũng vậy. Các khung của @fig:mhgs-opening cho thấy ba quỹ đạo.

Bảng trên đặt ra ba câu hỏi, và chương này trả lời chúng.

1. Vì sao $\pi$ bất biến đối với xích này? Mục 7.2 chứng minh điều đó cho mọi đề xuất có mật độ.
2. Xích có đến được mọi phần của quả chuối không, để các trung bình hội tụ? Mục 7.3 chỉ ra rằng có, với một đề xuất bước ngẫu nhiên.
3. Bước nào tốt nhất? Mục 7.7 so sánh các xích theo phương sai tiệm cận của chúng, và Mục 7.8 tìm tỉ lệ chấp nhận tốt nhất trong số chiều cao: khoảng $0.234$.

Các Mục 7.4 đến 7.6 dựng một họ xích thứ hai, các bộ lấy mẫu Gibbs. Chúng cập nhật mỗi lần một tọa độ từ phân phối có điều kiện của tọa độ đó và không bao giờ loại bỏ.

::: check chk:mhgs-opening

1. Chỉ ra rằng $(x, y - x^2)$ là một vectơ chuẩn tắc dưới $\pi$, và suy ra $\operatorname{Var}_\pi y = 3$.
2. Cho $h = 2$. Từ $z = (0, 0)$, đề xuất $z' = (0, 1)$ có chắc chắn được chấp nhận không? Còn $z' = (2, 0)$ thì sao?
3. Xích với $h = 30$ không di chuyển trong $1000$ bước. Trong $10^5$ bước, nó đã di chuyển khoảng bao nhiêu lần?
:::
