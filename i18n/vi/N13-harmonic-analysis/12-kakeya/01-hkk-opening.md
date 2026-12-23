---
title: "Một cây kim quay"
source: content/N13-harmonic-analysis/12-kakeya/01-hkk-opening.md
source_hash: "4bf6b352"
translator: agent
reviewed_by: ""
---

## Bài toán Kakeya

Câu hỏi ở trang đầu là **bài toán cây kim Kakeya**. Kakeya nêu nó năm 1917. Nói chính xác, ta tìm một tập $K \subseteq \mathbb{R}^2$ và một chuyển động liên tục của một đoạn thẳng đơn vị bên trong $K$. Cuối cùng đoạn thẳng trở về chỗ ban đầu, nhưng hai đầu của nó đã đổi chỗ cho nhau.

Trong một hình tròn đường kính $1$, cây kim quay quanh trung điểm của nó. Trong một tam giác đều có chiều cao $1$, nó quay lần lượt quanh từng đỉnh (@exr:hkk-triangle). Pál chứng minh rằng không có tập lồi nào với diện tích nhỏ hơn mà đủ cho việc này [@pal1921]. Nếu tập không cần lồi, nó có thể nhỏ hơn.

::: example ex:hkk-deltoid (Đường deltoid)
Cho một đường tròn bán kính $\frac14$ lăn bên trong một đường tròn bán kính $\frac34$. Một điểm của đường tròn nhỏ vạch ra đường cong
$$ z(\theta) = \tfrac12 e^{i\theta} + \tfrac14 e^{-2i\theta} \qquad (0 \le \theta \le 2\pi) , $$
gọi là *đường deltoid*. Các điểm $z(-\frac\theta2)$ và $z(-\frac\theta2 + \pi)$ là $\frac14 e^{i\theta} \pm \frac12 e^{-i\theta/2}$. Vậy đoạn thẳng giữa chúng có độ dài $1$ và hướng $e^{-i\theta/2}$. Nó nằm trên tiếp tuyến của đường cong tại $z(\theta)$. Khi $\theta$ chạy từ $0$ đến $2\pi$, đoạn thẳng quay một góc $\pi$ bên trong đường deltoid. Diện tích là $\frac\pi8$ (@exr:hkk-deltoid).
:::

Trong vài năm người ta tưởng rằng miền trong đường deltoid là miền tốt nhất. Nhưng bài toán cây kim không có diện tích nhỏ nhất.

## Hai tập

Chuyển động không phải là khó khăn chính. Đối tượng trung tâm là một tập nhỏ có các đoạn thẳng theo mọi phương.

::: definition def:hkk-besicovitch-set (Tập Besicovitch) {lean="none: Mathlib has no Besicovitch sets"}
Một **tập Besicovitch** trong $\mathbb{R}^n$ là một tập có độ đo $0$ chứa một đoạn thẳng đơn vị theo mỗi hướng $e \in S^{n-1}$.
:::

Besicovitch đã dựng một tập như vậy trong mặt phẳng trước khi ông biết câu hỏi của Kakeya. Sau đó ông giải bài toán cây kim năm 1928 bằng cùng ý tưởng ấy [@besicovitch1928]. Một tập chứa một đoạn thẳng đơn vị theo mọi phương, có độ đo tùy ý, thường được gọi là *tập Kakeya*. Với $n = 1$ nó chứa một khoảng độ dài $1$, nên trên đường thẳng không có tập Besicovitch nào. Với $n \ge 2$ sự tồn tại của chúng là một điều bất ngờ, vì các đoạn thẳng trong mặt phẳng cần đến hai chiều: một chiều cho phương và một chiều cho độ dài.

Ta dựng tập này theo hai bước. Mục 12.2 cắt một tam giác thành các tam giác mỏng và trượt chúng chồng lên nhau. Việc này giữ lại mọi phương và làm cho diện tích nhỏ đi. Mục 12.3 lặp lại điều đó ở những thang đo ngày càng nhỏ, và tính compact cho một tập có diện tích $0$.

Sau đó ta dùng phép dựng này trong giải tích. Một cận cho một toán tử trên $L^p$ thường có một phép thử hình học: ta áp dụng toán tử cho hàm chỉ thị của một hợp các ống mỏng. Khi đó sự chồng nhau của các ống chính là sự chồng nhau của các tam giác.

::: check chk:hkk-opening
1. Cây kim quay một góc bao nhiêu tại mỗi đỉnh của tam giác?
2. Vì sao hình tròn đường kính $1$ chứa một đoạn thẳng đơn vị theo mọi phương, còn hình tròn có đường kính nhỏ hơn thì không?
3. Cho $K$ chứa một đoạn thẳng đơn vị theo mỗi phương tạo với trục nằm ngang một góc trong $[0, \frac\pi2]$. Hãy dựng một tập có diện tích không quá $2|K|$ chứa một đoạn thẳng đơn vị theo mọi phương.
:::
