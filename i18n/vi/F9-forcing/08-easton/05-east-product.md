---
title: "Tích Easton"
source: content/F9-forcing/08-easton/05-east-product.md
source_hash: "a1125f64"
translator: agent
reviewed_by: ""
---

Bây giờ ta xét nhiều bản số cùng một lúc. Trước hết ta nói chính xác một kế hoạch là gì.

::: definition def:east-function (Hàm Easton)
Một **hàm Easton** là một hàm $E$ có các tính chất sau.

- Miền xác định của $E$ là một tập các bản số chính quy vô hạn, và các giá trị của $E$ là các bản số.
- Nếu $\kappa \le \mu$ thuộc miền xác định, thì $E(\kappa) \le E(\mu)$.
- Ta có $\operatorname{cf}(E(\kappa)) > \kappa$ với mỗi $\kappa \in \operatorname{dom}(E)$.
:::

Tính chất thứ ba suy ra $E(\kappa) > \kappa$. Khi cưỡng bức trên $M$, ta lấy $E \in M$, và mọi từ trong định nghĩa đều được hiểu trong $M$. Danh sách $(3, 5, 5, 7)$ của Mục 8.1 là hàm Easton có miền xác định $\{\aleph_0, \aleph_1, \aleph_2, \aleph_3\}$ và các giá trị $\aleph_3, \aleph_5, \aleph_5, \aleph_7$.

Với mỗi $\kappa$ trong miền xác định, ta đã biết một poset làm cho $2^\kappa = E(\kappa)$. Ta muốn lấy tích của tất cả các poset này. Với hai bản số, một điều kiện là một cặp. Với vô hạn bản số, ta phải quyết định xem một điều kiện có thể nói ở bao nhiêu vị trí. Câu trả lời của Easton phụ thuộc vào vị trí.

::: definition def:east-product (Tích Easton)
Cho $E$ là một hàm Easton. *Tích Easton* $\mathbb{P}_E$ là tập mọi hàm $p$ có các tính chất sau.

- Ta có $\operatorname{dom}(p) \subseteq \operatorname{dom}(E)$, và $p(\kappa) \in \operatorname{Fn}(E(\kappa) \times \kappa, 2, \kappa)$ với mỗi $\kappa \in \operatorname{dom}(p)$.
- Ta có $|\operatorname{dom}(p) \cap \theta| < \theta$ với mỗi bản số chính quy $\theta$.

Thứ tự là $p \le q$ nếu $\operatorname{dom}(p) \supseteq \operatorname{dom}(q)$ và $p(\kappa) \supseteq q(\kappa)$ với mỗi $\kappa \in \operatorname{dom}(q)$. Tập $\operatorname{dom}(p)$ là giá của $p$. Một tập các bản số chính quy thỏa mãn điều kiện thứ hai được gọi là một **giá Easton**.
:::

Điều kiện lớn nhất là hàm rỗng. Nếu $\kappa \notin \operatorname{dom}(p)$, thì $p$ không nói gì về các tập con của $\kappa$. Vậy trường hợp này có cùng ý nghĩa với $p(\kappa) = \emptyset$.

::: example ex:east-condition (Những giá nào được phép?)
Cho $\operatorname{dom}(E)$ là tập mọi bản số chính quy nhỏ hơn một bản số đủ lớn nào đó, và cho $X \subseteq \operatorname{dom}(E)$. Khi nào $X$ là một giá Easton? Ta lần lượt xét các bản số chính quy $\theta$.

- Trường hợp $\theta = \omega$. Không có bản số vô hạn nào nhỏ hơn $\omega$, nên $X \cap \omega = \emptyset$.
- Trường hợp $\theta = \aleph_{\alpha + 1}$. Các bản số vô hạn nhỏ hơn $\theta$ là các $\aleph_\beta$ với $\beta \le \alpha$. Có $|\alpha + 1| \le \aleph_\alpha$ bản số như vậy. Vậy $|X \cap \theta| < \theta$ đúng với mỗi $X$.
- Trường hợp $\theta$ là một bản số giới hạn chính quy không đếm được. Có $\theta$ bản số chính quy nhỏ hơn $\theta$. Lúc này điều kiện về giá thật sự đòi hỏi một điều: $X \cap \theta$ phải có lực lượng nhỏ hơn $\theta$. Vì $\theta$ là chính quy, điều kiện này đúng khi và chỉ khi $X \cap \theta$ bị chặn trong $\theta$.

Vậy $X = \{\aleph_n : n \in \omega\}$ được phép, và tập mọi $\aleph_{\alpha + 1}$ với $\alpha < \omega_1$ cũng được phép. Nếu không có bản số giới hạn chính quy không đếm được $\theta$ nào thỏa mãn $\theta \le \sup \operatorname{dom}(E)$, thì mỗi điều kiện có thể nói ở mọi vị trí. GCH làm cho mỗi bản số giới hạn chính quy không đếm được là không đạt tới được, vì khi đó bản số này là một bản số giới hạn mạnh. Vậy khi có GCH, điều kiện về giá chỉ nói về các bản số không đạt tới được (@fig:east-support).
:::

::: figure fig:east-support {fig=f9-east-support width=0.92}
Một điều kiện của tích Easton. Các cột là các bản số chính quy, và phần tô đậm là mẩu $p(\kappa)$. Dưới các bản số không đạt tới được $\theta_0$ và $\theta_1$, giá bị chặn, nên trước mỗi bản số này có một đoạn rỗng. Tại chính $\theta_0$, điều kiện lại có thể nói.
:::

## Cắt tích

Bổ đề Easton cần một tích của hai nhân tử. Với mỗi $\lambda$ chính quy, ta cắt $\mathbb{P}_E$ tại $\lambda$. Với $p \in \mathbb{P}_E$, cho $p^{\le \lambda}$ là thu hẹp của $p$ trên các bản số $\kappa \le \lambda$, và cho $p^{> \lambda}$ là thu hẹp của $p$ trên các bản số $\kappa > \lambda$. Đặt
$$ \mathbb{P}_E^{\le \lambda} = \{p \in \mathbb{P}_E : \operatorname{dom}(p) \subseteq \lambda \cup \{\lambda\}\}, \qquad \mathbb{P}_E^{> \lambda} = \{p \in \mathbb{P}_E : \operatorname{dom}(p) \cap (\lambda \cup \{\lambda\}) = \emptyset\} . $$
Đó là phần dưới và phần trên tại $\lambda$ (@fig:east-split). Tọa độ $\lambda$ thuộc phần dưới.

::: lemma lem:east-split (Cắt tại λ)
Giả sử GCH đúng, cho $E$ là một hàm Easton, và cho $\lambda$ là một bản số chính quy vô hạn.

1. Ánh xạ $p \mapsto (p^{\le \lambda}, p^{> \lambda})$ là một đẳng cấu từ $\mathbb{P}_E$ lên $\mathbb{P}_E^{\le \lambda} \times \mathbb{P}_E^{> \lambda}$.
2. Poset $\mathbb{P}_E^{> \lambda}$ là $\lambda^+$-đóng.
3. Poset $\mathbb{P}_E^{\le \lambda}$ có điều kiện $\lambda^+$-xích.
:::

::: proof
*Phần 1.* Ánh xạ ngược là $(p, q) \mapsto p \cup q$. Hàm $p \cup q$ thỏa mãn điều kiện về giá, vì với mỗi bản số vô hạn $\theta$, hợp của hai tập có lực lượng nhỏ hơn $\theta$ cũng có lực lượng nhỏ hơn $\theta$. Cả hai ánh xạ đều bảo toàn thứ tự.

*Phần 2.* Cho $(p_\xi)_{\xi < \beta}$ là một dãy giảm trong phần trên, với $\beta < \lambda^+$. Ta lấy hợp tại mỗi tọa độ. Cho $q$ có miền xác định $\bigcup_{\xi < \beta} \operatorname{dom}(p_\xi)$, và cho $q(\kappa)$ là hợp của các $p_\xi(\kappa)$ với mọi $\xi$ thỏa mãn $\kappa \in \operatorname{dom}(p_\xi)$. Ta kiểm tra rằng $q$ là một điều kiện.

- *Các tọa độ.* Cho $\kappa \in \operatorname{dom}(q)$. Các tập $p_\xi(\kappa)$ tăng, nên $q(\kappa)$ là một hàm. Hàm này là hợp của nhiều nhất $\lambda$ tập có lực lượng nhỏ hơn $\kappa$. Vì $\kappa > \lambda$ là chính quy, ta có $|q(\kappa)| < \kappa$.
- *Giá.* Cho $\theta$ là chính quy. Nếu $\theta \le \lambda$, thì $\operatorname{dom}(q) \cap \theta = \emptyset$. Nếu $\theta > \lambda$, thì $\operatorname{dom}(q) \cap \theta$ là hợp của nhiều nhất $\lambda$ tập có lực lượng nhỏ hơn $\theta$. Vậy lực lượng của tập này nhỏ hơn $\theta$, vì $\theta$ là chính quy.

Vậy $q$ thuộc phần trên, và $q$ là một cận dưới của dãy.

*Phần 3.* Ta viết một điều kiện $p$ của phần dưới dưới dạng một hàm duy nhất. Cho $I$ là tập mọi bộ ba $(\kappa, \alpha, \xi)$ với $\kappa \in \operatorname{dom}(E)$, $\kappa \le \lambda$, $\alpha < E(\kappa)$ và $\xi < \kappa$. Cho $\hat p$ là hàm thỏa mãn $\hat p(\kappa, \alpha, \xi) = p(\kappa)(\alpha, \xi)$ mỗi khi vế phải xác định.

Ta chỉ ra rằng $|\hat p| < \lambda$. Phần tại tọa độ $\lambda$ là $p(\lambda)$, và có lực lượng nhỏ hơn $\lambda$. Dưới $\lambda$ có $|\operatorname{dom}(p) \cap \lambda| < \lambda$ tọa độ $\kappa$, theo điều kiện về giá với $\theta = \lambda$. Mỗi tọa độ này cho một tập $p(\kappa)$ có lực lượng nhỏ hơn $\kappa$, do đó nhỏ hơn $\lambda$. Vì $\lambda$ là chính quy, hợp của ít hơn $\lambda$ tập có lực lượng nhỏ hơn $\lambda$ cũng có lực lượng nhỏ hơn $\lambda$. Vậy $\hat p \in \operatorname{Fn}(I, 2, \lambda)$.

Nếu $\hat p \cup \hat q$ là một hàm, thì $p$ và $q$ tương thích: điều kiện $r$ với $r(\kappa) = p(\kappa) \cup q(\kappa)$ nằm dưới cả hai điều kiện đó. (Ở chỗ mà một trong hai giá trị không xác định, ta lấy giá trị kia.) Vậy nếu $p$ và $q$ không tương thích, thì $\hat p$ và $\hat q$ không tương thích trong $\operatorname{Fn}(I, 2, \lambda)$. Một phản xích trong phần dưới cho một phản xích có cùng lực lượng trong $\operatorname{Fn}(I, 2, \lambda)$. Theo @cor:pcar-fn, lực lượng này không vượt quá $2^{<\lambda}$, và $2^{<\lambda} = \lambda$ do GCH.
:::

Phần 3 gồm ba loại $\lambda$. Với $\lambda = \omega$, có nhiều nhất một tọa độ, và với một bản số kế tiếp, điều kiện về giá không đòi hỏi gì thêm. Với $\lambda$ không đạt tới được, điều kiện này làm cho $\hat p$ nhỏ. Đằng sau @cor:pcar-fn là bổ đề hệ Δ, và bổ đề này cần $\lambda^{<\lambda} = \lambda$. Đây là chỗ dùng đến giả thiết GCH trong mô hình nền.

::: figure fig:east-split {fig=f9-east-split width=0.92}
Tích $\mathbb{P}_E$ được cắt tại $\lambda$. Phần dưới có các tọa độ $\kappa \le \lambda$, và các điều kiện của phần này có lực lượng nhỏ hơn $\lambda$. Phần dưới có $\lambda^+$-cc. Phần trên có các tọa độ $\kappa > \lambda$, và là $\lambda^+$-đóng. Mọi tập con của $\lambda$ trong $M[G]$ đều đến từ phần dưới.
:::

::: example ex:east-full-support (Vì sao không lấy giá đầy đủ?)
Giả sử ta cho phép mọi tập $X \subseteq \operatorname{dom}(E)$ làm giá. Khi đó phần 2 của bổ đề vẫn đúng. Còn phần 3 thì sao?

Giả sử GCH đúng, cho $\theta$ là bản số không đạt tới được đầu tiên, và đặt $E(\kappa) = \kappa^{++}$ với mọi $\kappa < \theta$ chính quy. Khi đó $\operatorname{dom}(E)$ có $\theta$ phần tử. Với mỗi $d : \operatorname{dom}(E) \to 2$, cho $p_d$ là hàm thỏa mãn
$$ p_d(\kappa) = \{((0, 0), d(\kappa))\} \quad \text{với mọi } \kappa \in \operatorname{dom}(E) . $$
Vậy $p_d$ nói một bit tại mỗi tọa độ. Nếu $d \ne e$, thì có một $\kappa$ thỏa mãn $d(\kappa) \ne e(\kappa)$, và tại tọa độ đó $p_d$ và $p_e$ mâu thuẫn với nhau. Vậy các $p_d$ tạo thành một phản xích có lực lượng $2^\theta = \theta^+$. Tích với giá đầy đủ không có điều kiện $\theta^+$-xích, và phần 3 không đúng với $\lambda = \theta$. Lập luận này không chứng tỏ rằng có một bản số bị mất. Điều mà lập luận cho thấy là chứng minh của ta không có cách nào bảo vệ $\theta^+$.
:::

::: check chk:east-product
1. Cho $E$ có miền xác định $\{\aleph_0, \aleph_1\}$ và các giá trị $\aleph_3$ và $\aleph_5$. Mô tả $\mathbb{P}_E$ bằng các poset của Mục 8.3.
2. Hàm $E(\aleph_n) = \aleph_\omega$ với mọi $n \ge 1$ có là một hàm Easton không? Hàm $E(\aleph_n) = \aleph_{\omega_n}$ có là một hàm Easton không?
3. Cho $E(\aleph_n) = \aleph_{n + 2}$ với mọi $n$. Mô tả phần dưới tại $\aleph_1$. Phần này có điều kiện xích nào?
4. Vì sao bổ đề đặt tọa độ $\lambda$ vào phần dưới, mà không đặt vào phần trên?
:::
