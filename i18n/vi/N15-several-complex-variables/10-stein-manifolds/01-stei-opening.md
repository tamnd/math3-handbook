---
title: "Một định lý cho nhiều bài toán"
source: content/N15-several-complex-variables/10-stein-manifolds/01-stei-opening.md
source_hash: "9031664a"
translator: agent
reviewed_by: ""
---

Cho $\Omega$ là một tập mở trong $\mathbb{C}^n$. Chương 6 có những bài toán thuộc loại sau đây trên $\Omega$. Hai bài toán đầu nằm ở @sec:lvpb-cousin, và bài toán thứ ba là @exr:lvpb-two-functions. Bài toán về không điểm ở @sec:lvpb-cousin-two trở lại trong @sec:stei-consequences.

1. *Cực điểm.* Trên các tập $U_i$ của một phủ mở, cho trước các hàm phân hình $m_i$, trong đó mỗi hiệu $m_i - m_j$ chỉnh hình trên $U_i \cap U_j$. Tìm một hàm phân hình $m$ trên $\Omega$ sao cho mọi hiệu $m - m_i$ đều chỉnh hình.
2. *Thác triển.* Đặt $A = \Omega \cap \{z_n = 0\}$, và cho $g$ là một hàm chỉnh hình trên $A$. Tìm $f \in \mathcal{O}(\Omega)$ với $f = g$ trên $A$.
3. *Phép chia.* Cho $f_1, f_2 \in \mathcal{O}(\Omega)$ không có không điểm chung. Tìm $a_1, a_2 \in \mathcal{O}(\Omega)$ với $a_1f_1 + a_2f_2 = 1$.

Mỗi bài toán đều dễ ở gần một điểm. Trong bài toán thứ hai, ta lấy $f$ là hàm $g(z_1, \dots, z_{n - 1})$. Trong bài toán thứ ba, một hàm $f_i$ nào đó khác $0$ tại điểm này, và ta có một nghiệm với $a_i = 1/f_i$ và hàm còn lại bằng $0$. Vấn đề là ghép các nghiệm lại.

Mỗi bài toán là một dãy khớp các [[sheaf|bó]]. Trong bài toán thứ nhất, $\mathcal{M}$ là bó các hàm phân hình, và dữ kiện $(m_i)$ là một lát cắt toàn cục của $\mathcal{M}/\mathcal{O}$. Trong bài toán thứ hai, các hàm trên $A$ là các lát cắt của $\mathcal{O}/z_n\mathcal{O}$. Trong bài toán thứ ba, ánh xạ $\mathcal{O}^2 \to \mathcal{O}$ là $(a_1, a_2) \mapsto a_1f_1 + a_2f_2$, và $\mathcal{R}$ là bó các quan hệ của ánh xạ này. Bạn thấy các dãy này trong @fig:stei-problems.

::: figure fig:stei-problems {fig=n15-stei-problems width=1.0}
Ba bài toán và các dãy khớp của chúng. Trong mỗi hàng, dữ kiện là một lát cắt của bó thứ ba. Câu hỏi là lát cắt đó có đến từ một lát cắt của bó thứ hai hay không. Câu trả lời nằm trong $H^1$ của bó thứ nhất.
:::

Cho $0 \to \mathcal{K} \to \mathcal{G} \to \mathcal{Q} \to 0$ là một trong các dãy này. Theo dãy khớp dài @eq:drvf-sheaf-long, một lát cắt $s \in \mathcal{Q}(\Omega)$ có ảnh $\delta(s)$ trong $H^1(\Omega, \mathcal{K})$, và $s$ đến từ $\mathcal{G}(\Omega)$ khi và chỉ khi $\delta(s) = 0$. Vậy nếu $H^1(\Omega, \mathcal{K}) = 0$ thì bài toán có nghiệm với mọi dữ kiện. Đây là một điều kiện chung cho cả ba bài toán, và các bó $\mathcal{K}$ trong đó đều mạch lạc.

::: example ex:stei-obstruction (Một trở ngại khác 0)
Cho $\Omega = \mathbb{C}^2 \setminus \{0\}$ với $f_1 = z$ và $f_2 = w$. Hai hàm này không có không điểm chung trên $\Omega$. Giả sử $a_1z + a_2w = 1$ với $a_1, a_2 \in \mathcal{O}(\Omega)$. Theo @cor:hart-isolated, cả hai hàm thác triển được lên $\mathbb{C}^2$, và tại gốc tọa độ ta được $0 = 1$. Vậy bài toán không có nghiệm.

Trở ngại nằm ở đâu? Trên $\{z \ne 0\}$ ta lấy nghiệm $(1/z, 0)$, và trên $\{w \ne 0\}$ ta lấy nghiệm $(0, 1/w)$. Hiệu của hai nghiệm là
$$ \Bigl(\frac{1}{z}, \, -\frac{1}{w}\Bigr) = \frac{1}{zw}\,(w, -z) . $$ {#eq:stei-obstruction}
Mỗi quan hệ giữa $z$ và $w$ là một bội của $(w, -z)$, nên $\mathcal{R} \cong \mathcal{O}$, và trở ngại là một lớp trong $H^1(\Omega, \mathcal{O})$, được cho bởi hàm $1/(zw)$ trên $\{zw \ne 0\}$. Ta tính nhóm này trong @sec:stei-dolbeault, và ta sẽ thấy lớp này trong đó.
:::

Vậy câu hỏi là với những không gian $X$ nào và những bó nào thì nhóm $H^1$ bằng $0$. Chương này trả lời câu hỏi đó cho các bó mạch lạc. Ta cần chuẩn bị hai thứ: một lớp các đa tạp có đủ nhiều hàm toàn cục, và các công cụ để tính đối đồng điều.

::: check chk:stei-opening
1. Viết dãy khớp cho bài toán sau. Cho trước $f_1, f_2, f_3 \in \mathcal{O}(\Omega)$ không có không điểm chung. Tìm $a_1, a_2, a_3 \in \mathcal{O}(\Omega)$ với $\sum_i a_if_i = 1$.
2. Với $\Omega = \mathbb{C}$ và các cực điểm cho bởi $m_1 = 1/z$ ở gần $0$ và $m_2 = 0$ trên $\mathbb{C} \setminus \{0\}$, đưa ra một nghiệm $m$.
:::
