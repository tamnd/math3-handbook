---
title: "Làm thế nào một tập biết rằng nó là một tầng"
source: content/F9-forcing/02-constructible-universe/06-cstr-recognition.md
source_hash: "ae3a2a4f"
translator: agent
reviewed_by: ""
---

Giả sử cho trước một tập bắc cầu đếm được $M$, và ta muốn biết nó có phải là một trong các tầng $L_\delta$ hay không. Từ bên ngoài, ta có thể so sánh nó với từng tầng. Có một phép thử nào mà $M$ có thể tự thực hiện, bằng cách nhìn vào các phần tử của chính nó không? Một câu đúng trong các tập cần tìm và sai trong mọi tập bắc cầu khác sẽ là một phép thử như vậy.

Chương 3 cần phép thử này. Ở đó ta lấy một mô hình con nhỏ của một tầng lớn và áp dụng phép co cho nó. Kết quả là một tập bắc cầu, và ta chỉ biết những câu nào đúng trong tập đó. Từ đó ta phải kết luận rằng nó lại là một tầng $L_\delta$, với $\delta$ nhỏ.

## Câu σ

Theo @prop:cstr-l-absolute, hữu hạn tiên đề $\Lambda_L$ của ZF, trong đó không có tiên đề tập lũy thừa, là đủ để hàm $\alpha \mapsto L_\alpha$ được tính đúng trong một lớp bắc cầu. Từ đây trở đi, ta cố định câu
$$ \sigma = \text{(hội của một danh sách hữu hạn } \Lambda_\sigma) \wedge (\mathbf{V} = \mathbf{L}) . $$ {#eq:cstr-sigma}
Danh sách $\Lambda_\sigma$ gồm $\Lambda_L$, tiên đề vô hạn, tiên đề tách cho ta tập $\omega$, và hữu hạn tiên đề chứng minh rằng không có số thứ tự lớn nhất. Để làm được điều này, chúng phải cho số thứ tự $\alpha \cup \{\alpha\}$ với mỗi $\alpha$. Ta cũng đưa vào $\Lambda_\sigma$ hữu hạn tiên đề mà phép đệ quy cho thứ tự của $\mathbf{L}$ trong Mục 3.2 cần đến. Tất cả đều là tiên đề của ZF, và không có tiên đề tập lũy thừa trong số đó. Các chứng minh của mục này giữ nguyên nếu danh sách có thêm các tiên đề như vậy.

Toàn bộ phần còn lại của cuốn này dùng cùng một $\sigma$. Ta không cần viết đầy đủ câu này ra. Ta chỉ cần ba điều mà nó nói: các tầng được tính đúng, không có số thứ tự lớn nhất, và mỗi tập thuộc một tầng.

::: theorem thm:cstr-recognition (Nhận ra các tầng)
1. Câu $\sigma$ đúng trong $\mathbf{L}$. Nó là hội của $\mathbf{V} = \mathbf{L}$ và hữu hạn tiên đề của ZF, trong đó không có tiên đề tập lũy thừa.
2. Nếu $M$ là một tập bắc cầu và $\sigma$ đúng trong $M$ thì $M = L_\delta$ với số thứ tự $\delta = M \cap \mathbf{Ord}$, và $\delta$ là một số thứ tự giới hạn với $\delta > \omega$.
:::

::: proof
*Phần 1.* Các tiên đề trong $\Lambda_\sigma$ đúng trong $\mathbf{L}$ theo @thm:cstr-zf, và $\mathbf{V} = \mathbf{L}$ đúng trong $\mathbf{L}$ theo @thm:cstr-minimal.

*Phần 2.* Vì $M$ bắc cầu, các số thứ tự trong $M$ tạo thành một đoạn đầu của các số thứ tự, nên $\delta = M \cap \mathbf{Ord}$ là một số thứ tự. Tiên đề vô hạn và tiên đề tách mà ta đã chọn đúng trong $M$, nên $\omega \in M$ như trong phần 7 của @prop:absm-axiom-tests. Vậy $\delta > \omega$. Nếu $\alpha \in M$ thì $M$ chứa tập mà $M$ gọi là $\alpha \cup \{\alpha\}$. Khái niệm này tuyệt đối, nên $\alpha + 1 \in M$. Vậy $\delta$ là một số thứ tự giới hạn.

*Bao hàm $L_\delta \subseteq M$.* Cho $\alpha < \delta$. Khi đó $\alpha \in M$, và $L_\alpha \in M$ theo @prop:cstr-l-absolute. Vì $M$ bắc cầu, $L_\alpha \subseteq M$. Hợp trên mọi $\alpha < \delta$ là $L_\delta$.

*Bao hàm $M \subseteq L_\delta$.* Cho $x \in M$. Câu $\mathbf{V} = \mathbf{L}$ đúng trong $M$. Vậy có một số thứ tự $\alpha \in M$ sao cho “$x \in L_\alpha$” đúng trong $M$. Vì $L_\alpha^M = L_\alpha$, điều này cho $x \in L_\alpha$, và $\alpha < \delta$.
:::

@fig:cstr-recognition cho thấy hai bao hàm của chứng minh.

::: figure fig:cstr-recognition {fig=f9-cstr-recognition width=0.95}
Một tập bắc cầu $M$ trong đó $\sigma$ đúng, và tầng $L_\delta$ có cùng các số thứ tự. Với $\alpha < \delta$, tập $L_\alpha$ thuộc $M$, nên $L_\delta \subseteq M$. Mỗi $x \in M$ thuộc một $L_\alpha$ nào đó với $\alpha \in M$, nên $M \subseteq L_\delta$.
:::

Định lý này nói về các tập bắc cầu. Tầng $L_\delta$ có nhiều bản sao đẳng cấu mà trong đó $\sigma$ cũng đúng, và ngoài chính $L_\delta$, không bản sao nào bắc cầu. Điều này không gây mất mát gì, vì phép co biến một bản sao bị chặn dưới tốt thành một tập bắc cầu.

Phần 2 không nói rằng $\sigma$ đúng trong mỗi $L_\delta$ với $\delta$ giới hạn. Câu này sai trong $L_\omega$, nơi tiên đề vô hạn sai. Với những $\delta$ nào thì nó đúng?

::: proposition prop:cstr-l-kappa (Các tầng mà trong đó σ đúng)
1. Với mỗi số thứ tự $\alpha$ có một số thứ tự giới hạn $\delta > \alpha$ sao cho $\sigma$ đúng trong $L_\delta$.
2. Cho $\kappa$ là một bản số chính quy không đếm được. Khi đó mỗi tiên đề của ZF, trừ tiên đề tập lũy thừa, đúng trong $L_\kappa$, và $\mathbf{V} = \mathbf{L}$ cũng vậy. Do đó $\sigma$ đúng trong $L_\kappa$.
:::

::: proof
*Phần 1.* Ta dùng @lem:cstr-reflection với $\theta = \mathbf{Ord}$ và công thức $\sigma$. Bổ đề cho một $\delta > \alpha$ giới hạn sao cho $\sigma^{L_\delta}$ tương đương với $\sigma^{\mathbf{L}}$, và $\sigma^{\mathbf{L}}$ đúng.

*Phần 2.* Tập $L_\kappa$ bắc cầu, và $\kappa$ là một số thứ tự giới hạn lớn hơn $\omega$. Các tiên đề ngoại diên, chính quy, cặp, hợp và vô hạn được chứng minh như trong @thm:cstr-zf, với các số thứ tự nhỏ hơn $\kappa$. Chứng minh của tiên đề tách cần một $\beta < \kappa$ sao cho $L_\beta$ phản chiếu một công thức cho trước trong $L_\kappa$. Đây là @lem:cstr-reflection với $\theta = \kappa$.

Với tiên đề thay thế, cho $A, \bar{p} \in L_\kappa$, và giả sử với mỗi $x \in A$ có đúng một $y \in L_\kappa$ với $\psi^{L_\kappa}(x, y, \bar{p})$. Cho $s(x) < \kappa$ là $\gamma$ nhỏ nhất với $y \in L_\gamma$. Ta có $A \subseteq L_\alpha$ với một $\alpha < \kappa$ nào đó, nên $|A| \le |L_\alpha| < \kappa$. Vì $\kappa$ chính quy, các số thứ tự $s(x)$ có một cận trên $\gamma < \kappa$. Vậy tập $L_\gamma \in L_\kappa$ chứa mọi giá trị $y$.

Bây giờ ta biết rằng các tiên đề của ZF, trừ tiên đề tập lũy thừa, đúng trong $L_\kappa$. Vậy có thể dùng @prop:cstr-l-absolute với $M = L_\kappa$. Mỗi $x \in L_\kappa$ thuộc một $L_\alpha$ nào đó với $\alpha < \kappa$, và “$x \in L_\alpha$” đúng trong $L_\kappa$. Điều này nói rằng $\mathbf{V} = \mathbf{L}$ đúng trong $L_\kappa$.
:::

Chứng minh của phần 2 thực hiện được trong ZF. Khi không có tiên đề chọn, có thể ta không biết rằng có các bản số chính quy không đếm được, nhưng phần 1 luôn cho các tầng nằm trên mỗi số thứ tự cho trước.

::: example ex:cstr-omega-one (Tầng $L_{\omega_1}$)
Trong ZFC, bản số $\omega_1$ chính quy. Vậy $\sigma$ đúng trong $L_{\omega_1}$, và tiên đề tập lũy thừa có thể sai ở đó. Nếu $\mathbf{V} = \mathbf{L}$ thì nó sai: mỗi tập con xây dựng được của $\omega$ xuất hiện trước $\omega_1$, như @exr:cstr-h-omega-one chỉ ra, và có không đếm được tập con như vậy. Một tập trong $L_{\omega_1}$ là một tập con của một $L_\alpha$ đếm được, nên không phần tử nào của $L_{\omega_1}$ chứa mọi tập con này.

Theo định lý Löwenheim-Skolem đi xuống, $L_{\omega_1}$ có một mô hình con đếm được $X \preccurlyeq L_{\omega_1}$. Ảnh của nó qua phép co là một tập bắc cầu đếm được trong đó $\sigma$ đúng. Vậy theo @thm:cstr-recognition, ảnh này là $L_\delta$ với một số thứ tự giới hạn đếm được $\delta$. Bằng cách này ta tìm được một tầng đếm được trong đó $\sigma$ đúng, và ta không tính gì trong tầng đó. Mục 3.3 biến lập luận này thành công cụ chính cho $\mathbf{L}$.
:::

::: check chk:cstr-recognition
1. Câu $\sigma$ có đúng trong $L_{\omega + 1}$ không? Nó có đúng trong $L_{\omega_1 + 1}$ không?
2. Cho $M$ là một tập bắc cầu trong đó $\Lambda_\sigma$ đúng, và $\mathbf{V} = \mathbf{L}$ sai. Chứng minh của @thm:cstr-recognition vẫn chỉ ra được điều gì về $M$ và $L_\delta$?
3. Chứng minh phần 2 của @prop:cstr-l-kappa dùng việc $\kappa$ không đếm được ở đâu?
4. Cho $\kappa$ chính quy và không đếm được. Tập $L_\kappa$ có phải là một mô hình của ZF không?
:::
