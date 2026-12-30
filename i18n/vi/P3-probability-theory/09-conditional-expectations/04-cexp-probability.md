---
title: Xác suất có điều kiện theo σ-đại số
source: content/P3-probability-theory/09-conditional-expectations/04-cexp-probability.md
source_hash: "a6504fe2"
translator: agent
reviewed_by: ""
---

Một biến cố là một biến nhận các giá trị $0$ và $1$, nên lấy điều kiện cho biến cố là một trường hợp riêng của lấy điều kiện cho biến. Điểm mới là một câu hỏi về mọi biến cố cùng lúc: với một $\omega$ cố định, $A \mapsto \mathbb{P}(A \mid \mathcal{G})(\omega)$ có phải là một xác suất không?

::: definition def:cexp-conditional-probability (Xác suất có điều kiện theo σ-đại số)
Với $A \in \mathcal{F}$, **xác suất có điều kiện theo σ-đại số** $\mathcal{G}$ là $\mathbb{P}(A \mid \mathcal{G}) = \mathbb{E}[\mathbf{1}_A \mid \mathcal{G}]$. Với một phần tử ngẫu nhiên $Z$, ta viết $\mathbb{P}(A \mid Z) = \mathbb{P}(A \mid \sigma(Z))$.
:::

::: lean def:cexp-conditional-probability
:::

Vậy $\mathbb{P}(A \mid \mathcal{G})$ là một biến $\mathcal{G}$-đo được với $\mathbb{P}(A \cap G) = \mathbb{E}[\mathbb{P}(A \mid \mathcal{G}) \mathbf{1}_G]$ với mọi $G \in \mathcal{G}$. Với một phân hoạch có các ô $B_i$ xác suất dương, @prop:cexp-partition cho công thức sơ cấp: trên $B_i$, $\mathbb{P}(A \mid \mathcal{G}) = \mathbb{P}(A \cap B_i)/\mathbb{P}(B_i)$. Với con xúc xắc và phân hoạch thành các kết quả lẻ và chẵn, $\mathbb{P}(X \le 2 \mid \mathcal{G})$ bằng $\frac13$ trên mỗi ô.

Các quy tắc của @thm:cexp-properties và @prop:cexp-convergence cho các tiên đề của xác suất, mỗi tiên đề đúng hầu chắc chắn:

1. $0 \le \mathbb{P}(A \mid \mathcal{G}) \le 1$, và $\mathbb{P}(\Omega \mid \mathcal{G}) = 1$, $\mathbb{P}(\emptyset \mid \mathcal{G}) = 0$;
2. nếu $A_1, A_2, \ldots$ rời nhau thì $\mathbb{P}\big(\bigcup_n A_n \bigm| \mathcal{G}\big) = \sum_n \mathbb{P}(A_n \mid \mathcal{G})$.

Với phần 2, các hàm chỉ thị của $A_1 \cup \cdots \cup A_n$ tăng tới hàm chỉ thị của hợp, và ta áp dụng định lý hội tụ đơn điệu có điều kiện.

## Các tập có độ đo không không khớp với nhau

Mỗi khẳng định ở trên đúng bên ngoài một tập có độ đo không, và tập có độ đo không trong phần 2 phụ thuộc vào dãy $(A_n)$. Nói chung có không đếm được dãy, nên các tập ngoại lệ có thể phủ toàn bộ $\Omega$. Điều này xảy ra ngay cả khi $\mathcal{G} = \mathcal{F}$, trường hợp mà $\mathbf{1}_A$ là câu trả lời hiển nhiên.

::: example ex:cexp-bad-versions (Các phiên bản không bao giờ là một xác suất)
Cho $\Omega = [0, 1)$ với các tập Borel và xác suất đều, và $\mathcal{G} = \mathcal{F}$. Khi đó $\mathbf{1}_A$ là một phiên bản của $\mathbb{P}(A \mid \mathcal{G})$ với mỗi $A$. Mỗi biến bằng $\mathbf{1}_A$ hầu chắc chắn là một phiên bản khác. Chọn phiên bản $0$ cho mỗi tập một điểm $A = \{x\}$, và $\mathbf{1}_A$ cho mỗi $A$ khác. Cố định $\omega$, và xét các tập rời nhau $\{\omega\}$ và $(\omega, 1)$. Hợp của chúng $[\omega, 1)$ có phiên bản bằng $1$ tại $\omega$, còn hai mảnh có các phiên bản bằng $0$ và $0$ tại $\omega$. Vậy $A \mapsto \mathbb{P}(A \mid \mathcal{G})(\omega)$ không cộng tính, với bất kỳ $\omega$ nào.
:::

Mỗi phiên bản trong ví dụ đều đúng, chỉ có cách chọn đồng thời là tồi. Một cách chọn đồng thời tốt là $\mathbb{P}(A \mid \mathcal{G})(\omega) = \mathbf{1}_A(\omega)$ với mọi $A$, tức là khối lượng điểm tại $\omega$. @sec:cexp-regular chứng minh rằng với các biến ngẫu nhiên thực, luôn tồn tại một cách chọn đồng thời tốt. Có những σ-đại số trên các không gian lớn mà không có cách chọn nào như vậy, nhưng chúng không xuất hiện trong cuốn sách này.

## Lấy điều kiện theo một biến cố có xác suất bằng không

Một xác suất có điều kiện theo $\mathcal{G}$ không chia cho $\mathbb{P}(G)$, nên nó không quan tâm đến việc các biến cố của $\mathcal{G}$ có xác suất $0$ hay không. Đây là thế mạnh của nó. P1 đã gặp cái giá phải trả trong nghịch lý Borel-Kolmogorov (@rem:ce-borel-kolmogorov). Một điểm phân phối đều trên một mặt cầu, với điều kiện nằm trên một đường tròn lớn, có các phân phối khác nhau trên đường tròn ứng với các cách mô tả khác nhau của đường tròn. Trong ngôn ngữ hiện tại, $\mathbb{P}(\cdot \mid \Phi)$ và $\mathbb{P}(\cdot \mid \Lambda)$ là hai xác suất có điều kiện khác nhau. Giá trị của chúng trên biến cố không đáng kể là đường tròn lớn có thể được thay đổi tùy ý. @sec:cexp-regular chỉ ra những giá trị nào là tự nhiên.

::: check chk:cexp-probability
1. Với con xúc xắc, tìm $\mathbb{P}(X \ge 4 \mid \mathcal{G})$ cho phân hoạch $\{1, 2\}, \{3, 4, 5, 6\}$.
2. Chứng minh rằng $\mathbb{E}\big[\mathbb{P}(A \mid \mathcal{G})\big] = \mathbb{P}(A)$.
3. Cho $A$ độc lập với $\mathcal{G}$. Tìm $\mathbb{P}(A \mid \mathcal{G})$.
:::
