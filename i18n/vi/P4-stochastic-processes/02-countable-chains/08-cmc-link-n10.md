---
title: "Liên kết: các xích dừng trong N10"
source: content/P4-stochastic-processes/02-countable-chains/08-cmc-link-n10.md
source_hash: "07500e09"
translator: agent
reviewed_by: ""
---

Mục này so sánh Mục 2.6 với lý thuyết ergodic của N10. Không phần nào về sau phụ thuộc vào nó.

## Các xích dừng như những hệ động lực {#sec:cmc-stationary-shift link=N10}

N10 nghiên cứu một ánh xạ liên tục $f$ của một không gian mêtric compact $X$, và các trung bình Birkhoff $A_n \varphi(x)$ của một hàm $\varphi$ dọc theo quỹ đạo của $x$ (@def:erg-birkhoff-average). Một xích trên một tập hữu hạn $S$ có ít nhất hai trạng thái cho một ánh xạ như vậy. Cho $X = S^{\mathbb{N}}$ là không gian quỹ đạo, với khoảng cách $2^{-k}$ giữa hai quỹ đạo khác nhau lần đầu tại thời điểm $k$. Không gian này compact. Phép dịch $\theta(\omega)_n = \omega_{n+1}$ là liên tục, và $\theta^k \omega$ là phần quỹ đạo từ thời điểm $k$ trở đi. Với $\varphi(\omega) = f(\omega_0)$, trung bình Birkhoff $A_n \varphi(\omega)$ chính là trung bình theo thời gian $\frac1n \sum_{k<n} f(\omega_k)$ của @thm:cmc-ergodic.

Cho $\pi$ là một phân phối dừng. Dưới $\mathbb{P}_\pi$, phần quỹ đạo từ thời điểm $1$ trở đi là một xích với phân phối ban đầu $\pi P = \pi$, nên $\theta$ không làm thay đổi phân phối $\mathbb{P}_\pi$ trên $X$. Vậy $J(\varphi) = \int \varphi \, d\mathbb{P}_\pi$ là một tích phân bất biến của $\theta$ (@def:erg-invariant-integral). Phép dịch có nhiều tích phân bất biến khác. Khối lượng điểm tại một quỹ đạo hằng $(x, x, \ldots)$ là một tích phân như vậy, và phân phối $\mathbb{P}_\nu$ của mỗi xích khác trên $S$ với một phân phối dừng $\nu$ cũng vậy. Vậy phép dịch không ergodic duy nhất (@def:erg-uniquely-ergodic), và các trung bình của nó không hội tụ đều. Với xích mưa, quỹ đạo không có ngày mưa nào có tỉ lệ ngày mưa bằng $0$, nhưng quỹ đạo này có xác suất $0$ dưới $\mathbb{P}_\pi$. Định lý ergodic cho xích đúng với hầu hết mọi quỹ đạo, không phải với mọi quỹ đạo.

N10 phát biểu định lý ergodic theo từng điểm của Birkhoff trong mục liên kết của nó với N6. Định lý này cho sự hội tụ hầu chắc chắn của $A_n \varphi$ dưới $\mathbb{P}_\pi$ với mỗi hàm khả tích $\varphi$ của toàn bộ quỹ đạo, về một giới hạn mà $\theta$ không làm thay đổi. Chứng minh bằng chuyến đi của @thm:cmc-ergodic chỉ xét các hàm của một trạng thái, hoặc của một vài trạng thái liên tiếp như trong @exr:cmc-pairs. Đổi lại, nó cho phép mọi phân phối ban đầu, không chỉ $\pi$, và nó chứng tỏ rằng giới hạn là hằng số $\pi(f)$. Theo ngôn ngữ của N10, $\mathbb{P}_\pi$ là ergodic đối với phép dịch khi xích tối giản. Công thức Kac @eq:cmc-kac là trường hợp riêng của bổ đề Kac trong mục liên kết đó, cho tập các quỹ đạo với $\omega_0 = x$, mà khối lượng là $\pi(x)$.

Định lý Krylov và Bogolyubov (@thm:erg-krylov-bogolyubov) cho một tích phân bất biến của phép dịch với mỗi xích trên một tập hữu hạn. Tích phân này là giới hạn của các trung bình dọc theo các quỹ đạo. Với một xích trên một tập đếm được vô hạn, không gian quỹ đạo không compact, và điều này không còn đúng. Bước ngẫu nhiên phản xạ với $p > \frac12$ trôi ra vô cùng. Các trung bình của các phân phối của $X_0, \ldots, X_{n-1}$ gán cho mỗi trạng thái một khối lượng tiến đến $0$, và không có phân phối dừng nào. Tính hồi quy dương là điều kiện giữ khối lượng lại trên $S$.
