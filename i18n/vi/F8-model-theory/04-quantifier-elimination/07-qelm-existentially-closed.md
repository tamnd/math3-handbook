---
title: "Các mô hình có mọi nghiệm có thể có"
source: content/F8-model-theory/04-quantifier-elimination/07-qelm-existentially-closed.md
source_hash: "6a47a82f"
translator: agent
reviewed_by: ""
---

Phương trình $y^2 = 2$ không có nghiệm trong $\mathbb{Q}$, nhưng có nghiệm trong một trường lớn hơn. Các nhà đại số mở rộng một trường cho tới khi mỗi phương trình như vậy đều có nghiệm. Mục này làm điều tương tự với các mô hình của một lý thuyết quy nạp bất kỳ.

## Các thứ tự có khe

Nhắc lại rằng một mô hình $\mathfrak{M}$ của $T$ là đóng tồn tại nếu mỗi công thức nguyên thủy có tham số trong $M$, đúng trong một mô hình lớn hơn nào đó của $T$, thì đã đúng trong $\mathfrak{M}$ (@def:qelm-existentially-closed). Điều này phụ thuộc vào $T$: chỉ các mô hình của $T$ mới được xét làm cấu trúc lớn hơn.

::: example ex:qelm-existential-orders (Các thứ tự đóng tồn tại)
Cho $T$ là lý thuyết các thứ tự tuyến tính. *Các thứ tự tuyến tính đóng tồn tại đúng là các thứ tự tuyến tính trù mật không có điểm đầu mút.*

Cho $\mathfrak{M}$ là một thứ tự đóng tồn tại. Giả sử có $a < b$ trong $M$ mà không có điểm nào nằm giữa. Ta có thể thêm một điểm $c$, đặt điểm này trên $a$ và trên mọi điểm nằm dưới $a$, đồng thời dưới $b$ và dưới mọi điểm nằm trên $b$. Kết quả là một thứ tự tuyến tính trong đó $\exists y \, (a < y \wedge y < b)$ đúng, nhưng công thức này sai trong $\mathfrak{M}$, mâu thuẫn. Tương tự, $\mathfrak{M}$ không có điểm cuối cùng và không có điểm đầu tiên, vì ta có thể thêm một điểm ở mỗi đầu.

Ngược lại, cho $\mathfrak{M}$ là một thứ tự trù mật không có điểm đầu mút, cho $\mathfrak{N} \supseteq \mathfrak{M}$ là một thứ tự tuyến tính, và giả sử $\mathfrak{N} \models \varphi(a)$ với một công thức nguyên thủy $\varphi$ và $a$ trong $M$. Thứ tự từ điển $\mathfrak{N}' = N \times \mathbb{Q}$ là trù mật và không có điểm đầu mút, và chứa $\mathfrak{N}$ dưới dạng các điểm $(b, 0)$. Một công thức tồn tại truyền sang cấu trúc lớn hơn, nên $\mathfrak{N}' \models \varphi(a)$. Vì $\operatorname{DLO}$ đầy đủ theo mô hình, ta có $\mathfrak{M} \preccurlyeq \mathfrak{N}'$, và $\mathfrak{M} \models \varphi(a)$.
:::

@fig:qelm-existential cho thấy nửa đầu của ví dụ.

::: figure fig:qelm-existential {fig=f8-qelm-existential width=0.95}
Phía trên: tập $[0, 1] \cup [2, 3]$ với thứ tự của các số thực. Thứ tự này có một khe giữa $1$ và $2$, và có hai điểm đầu mút. Phía dưới: một thứ tự lớn hơn với một điểm $c$ trong khe, một điểm trước $0$ và một điểm sau $3$. Ba công thức nguyên thủy sai ở phía trên và đúng ở phía dưới. Hình vẽ không cho thấy rằng thứ tự lớn hơn lại có các khe.
:::

Một bước là không đủ: điểm mới $c$ tạo ra các khe mới. Ta cần một xích.

Các ví dụ xuyên suốt khác cũng giống như vậy. Các tập đóng tồn tại là các tập vô hạn. Đối với lý thuyết của tất cả các không gian vectơ trên $K$, đó là các không gian vô hạn. Một trường đóng tồn tại thì đóng đại số (@exr:qelm-fields), và Chương 5 chứng minh chiều ngược lại.

## Cách xây dựng

::: theorem thm:qelm-existentially-closed (Các mở rộng đóng tồn tại)
Cho $T$ là một $\mathcal{L}$-lý thuyết quy nạp và $\mathfrak{M}$ là một mô hình của $T$. Khi đó có một mô hình đóng tồn tại $\mathfrak{N}$ của $T$ thỏa mãn $\mathfrak{M} \subseteq \mathfrak{N}$ và $\lvert N \rvert \leq \lvert M \rvert + \lvert \mathcal{L} \rvert$.
:::

::: proof
Đặt $\kappa = \lvert M \rvert + \lvert \mathcal{L} \rvert$. Đây là một bản số vô hạn. Chứng minh có hai bước. Bước thứ nhất giải mọi hệ có tham số trong $M$, và bước thứ hai lặp lại việc này.

*Bước 1. Có một mô hình $\mathfrak{M}' \supseteq \mathfrak{M}$ của $T$, có cỡ không vượt quá $\kappa$, với tính chất sau. Nếu một công thức nguyên thủy $\varphi(a)$ với $a$ trong $M$ đúng trong một mô hình nào đó của $T$ mở rộng $\mathfrak{M}'$, thì công thức ấy đúng trong $\mathfrak{M}'$.*

Có nhiều nhất $\kappa$ cặp gồm một công thức nguyên thủy và một bộ trong $M$. Viết các cặp này thành một danh sách $(\varphi_\alpha, a_\alpha)$ với $\alpha < \lambda$, trong đó $\lambda \leq \kappa$ là một số thứ tự. Với $\alpha \leq \lambda$, ta định nghĩa các mô hình $\mathfrak{M}_\alpha$ của $T$ có cỡ không vượt quá $\kappa$, sao cho $\mathfrak{M}_\alpha \subseteq \mathfrak{M}_\beta$ với $\alpha < \beta$.

- Đặt $\mathfrak{M}_0 = \mathfrak{M}$.
- Nếu $\varphi_\alpha(a_\alpha)$ đúng trong một mô hình $\mathfrak{K} \supseteq \mathfrak{M}_\alpha$ nào đó của $T$, hãy chọn một mô hình như vậy. Nếu $\lvert K \rvert > \kappa$, thay $\mathfrak{K}$ bằng một cấu trúc con sơ cấp có cỡ $\kappa$ chứa $M_\alpha$ (@thm:mstr-downward). Đặt $\mathfrak{M}_{\alpha + 1} = \mathfrak{K}$. Nếu không có mô hình nào như vậy, đặt $\mathfrak{M}_{\alpha + 1} = \mathfrak{M}_\alpha$.
- Với một số thứ tự giới hạn $\beta \leq \lambda$, gọi $\mathfrak{M}_\beta$ là hợp của các $\mathfrak{M}_\alpha$ với $\alpha < \beta$. Đó là một mô hình của $T$, theo @thm:cpct-chang-los-suszko, vì $T$ là lý thuyết quy nạp. Cỡ của mô hình này không vượt quá $\kappa \cdot \kappa = \kappa$.

Đặt $\mathfrak{M}' = \mathfrak{M}_\lambda$. Giả sử $\varphi_\alpha(a_\alpha)$ đúng trong một mô hình $\mathfrak{K}' \supseteq \mathfrak{M}'$ của $T$. Vì $\mathfrak{K}' \supseteq \mathfrak{M}_\alpha$, tại $\alpha$ ta đã ở trong trường hợp thứ nhất, và $\mathfrak{M}_{\alpha + 1} \models \varphi_\alpha(a_\alpha)$. Một công thức nguyên thủy vẫn đúng trong các cấu trúc lớn hơn, nên $\mathfrak{M}' \models \varphi_\alpha(a_\alpha)$.

*Bước 2.* Đặt $\mathfrak{N}_0 = \mathfrak{M}$, và gọi $\mathfrak{N}_{i + 1}$ là cấu trúc $(\mathfrak{N}_i)'$ của Bước 1 với $i \in \mathbb{N}$. Gọi $\mathfrak{N}$ là hợp của xích này. Đó là một mô hình của $T$, cũng vì $T$ là lý thuyết quy nạp, và cỡ của mô hình này không vượt quá $\aleph_0 \cdot \kappa = \kappa$. Cho $\varphi(a)$ là một công thức nguyên thủy với $a$ trong $N$, đúng trong một mô hình $\mathfrak{K} \supseteq \mathfrak{N}$ của $T$. Bộ $a$ là hữu hạn, nên nằm trong một $N_i$ nào đó. Ta có $\mathfrak{K} \supseteq \mathfrak{N}_{i + 1}$, do đó $\mathfrak{N}_{i + 1} \models \varphi(a)$ theo Bước 1. Vậy $\mathfrak{N} \models \varphi(a)$.
:::

Chứng minh dùng tiên đề chọn, cho các danh sách và cho các mô hình $\mathfrak{K}$. Kết quả không nhất thiết duy nhất. Ví dụ, $\mathbb{Z}$ với thứ tự thông thường là một cấu trúc con của $\mathbb{Q}$ và của $\mathbb{R}$, và cả hai thứ tự này đều đóng tồn tại.

::: example ex:qelm-no-closed-model (Một lý thuyết không quy nạp)
Cho $T$ là lý thuyết các thứ tự tuyến tính rời rạc không có điểm đầu mút: mỗi điểm có một điểm kề sau và một điểm kề trước. Cho $\mathfrak{M}$ là một mô hình, và cho $b$ là điểm kề sau của $a$. Trong $M \times \{0, 1\}$ với thứ tự từ điển, mỗi điểm lại có hai điểm kề. Ta đồng nhất $m \in M$ với $(m, 0)$. Mô hình lớn hơn có điểm $(a, 1)$ nằm giữa $a$ và $b$, do đó $\exists y \, (a < y \wedge y < b)$ trở thành đúng. Vậy không mô hình nào của $T$ là đóng tồn tại. Định lý không áp dụng được, vì $T$ không phải là lý thuyết quy nạp (@ex:cpct-discrete).
:::

Một mô hình đóng tồn tại không chỉ thỏa mãn các tiên đề của $T$ mà còn thỏa mãn những câu khác. Mục tiếp theo hỏi xem ta có thể viết ra các câu ấy hay không.

::: check chk:qelm-existentially-closed

1. Chỉ ra rằng một thứ tự tuyến tính đóng tồn tại là vô hạn, mà không dùng kết quả của @ex:qelm-existential-orders.
2. Cho $T$ là một lý thuyết đầy đủ theo mô hình. Các mô hình đóng tồn tại của $T$ là những mô hình nào?
3. Những không gian vectơ nào trên $\mathbb{F}_2$ là đóng tồn tại đối với lý thuyết các không gian vectơ trên $\mathbb{F}_2$ có nhiều nhất $8$ phần tử?
:::
