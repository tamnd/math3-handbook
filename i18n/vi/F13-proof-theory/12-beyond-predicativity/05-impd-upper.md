---
title: "Cận trên: một phác thảo"
source: content/F13-proof-theory/12-beyond-predicativity/05-impd-upper.md
source_hash: "51d6af09"
translator: agent
reviewed_by: ""
---

Lý thuyết $\mathsf{ID}_1$ không đạt tới được những số thứ tự nào? Mục này kể người ta tìm ra câu trả lời như thế nào, và không chứng minh một cận trên nào. Hai định lý của mục được phát biểu kèm theo nguồn, và không chứng minh nào trong cuốn sách dùng đến chúng. Phương pháp là của Buchholz, và ta theo Freund [@freund2022, Mục 5 đến 7].

## Chỗ Chương 4 dừng lại

Giả sử $\mathsf{ID}_1$ chứng minh $\mathrm{TI}_\sqsubset(X)$. Đặt ký hiệu $\mathrm{Acc}$ của quan hệ $\sqsubset$ vào chỗ của $X$. Theo @eq:impd-id-closed, $\mathrm{Acc}$ là lũy tiến, nên $\mathsf{ID}_1$ chứng minh rằng mọi số đều thuộc $\mathrm{Acc}$. Ta muốn đọc ra một cận cho giai đoạn của các số này từ một phép suy dẫn vô hạn, như trong @sec:gent-boundedness.

Ký hiệu $I_A$ nhận những quy tắc nào? Tiên đề @eq:impd-id-closed gợi ý quy tắc “từ $A(I_A, t)$ suy ra $I_A(t)$”. Bây giờ hãy xét một phép cắt trên $I_A(t)$. Phương pháp của @lem:gent-reduction thay nó bằng một phép cắt trên $A(I_A, t)$, một công thức *dài hơn* lại chứa $I_A$. Hạng tăng lên, và phép quy nạp đổ vỡ.

Vì vậy ta đặt tên cho các giai đoạn. Với mỗi $\alpha \le \Omega$ có một ký hiệu $I^{< \alpha}$, và $I^{< \Omega}$ thay cho $I_A$. Theo @prop:impd-stages, có hai quy tắc:

1. từ $A(I^{< \gamma}, t)$ với *một* $\gamma < \alpha$, suy ra $I^{< \alpha}(t)$;
2. từ $\neg A(I^{< \gamma}, t)$ với *mọi* $\gamma < \alpha$, suy ra $\neg I^{< \alpha}(t)$.

Nếu $I^{< \alpha}(t)$ có hạng $\omega \cdot \alpha$ thì mọi tiền đề đều có hạng nhỏ hơn, và $I_A(t)$ có hạng $\Omega$. Nhưng bây giờ một phép suy dẫn của $\neg I_A(t)$ có một tiền đề với mỗi $\gamma < \Omega$. Chiều cao của nó có thể lớn hơn $\Omega$, và một cận như vậy không nói gì về các thứ tự đếm được. Tiên đề @eq:impd-id-closed cần thêm một quy tắc nữa:

3. từ $A(I^{< \Omega}, t)$, suy ra $I^{< \Omega}(t)$, nhưng chỉ ở chiều cao ít nhất bằng $\Omega$.

Tiền đề của quy tắc này có thể có hạng lớn hơn hạng của kết luận. Vì vậy phương pháp cũ hạ được hạng cắt xuống đến $\Omega + 1$ và không xuống thêm được nữa.

## Một phép cắt cần ít tiền đề

Một phép suy dẫn như vậy có buộc phải lớn mãi như thế không?

::: example ex:impd-collapse-cut (Một phép cắt trên “7 nghe được tin đồn”)
Cho $A$ là công thức @eq:impd-rumor-formula và $t = 7$. Ở bên trái là một phép suy dẫn của $\Gamma, I^{< \Omega}(7)$. Nó dùng việc 1, 2 và 7 được đưa vào ở các vòng 0, 1 và 2. Vậy nó chỉ cần $A(I^{< 2}, 7)$, và cùng phép suy dẫn ấy cho ta $\Gamma, I^{< 3}(7)$.

Ở bên phải là một phép suy dẫn của $\Gamma, \neg I^{< \Omega}(7)$, và bước cuối của nó là quy tắc 2. Nó có một tiền đề $\Gamma, \neg A(I^{< \gamma}, 7)$ với mỗi $\gamma < \Omega$. Ta giữ các tiền đề ứng với $\gamma = 0, 1, 2$ và bỏ mọi tiền đề khác. Ba tiền đề còn lại cho ta $\Gamma, \neg I^{< 3}(7)$. Bây giờ một phép cắt trên $I^{< 3}(7)$ cho ta $\Gamma$ (@fig:impd-operator). Hạng của công thức cắt trước đó là $\Omega$, và bây giờ là $\omega \cdot 3$.
:::

::: figure fig:impd-operator {fig=f13-impd-operator width=0.95}
Phép cắt trên $I^{< \Omega}(7)$ ở bên trái, với một tiền đề cho mỗi $\gamma < \Omega$, và phép cắt trên $I^{< 3}(7)$ thay vào chỗ của nó. Tiền đề bên trái cho biết cần bao nhiêu tiền đề ở bên phải.
:::

Toàn bộ chứng minh đi theo cách này. Công thức $I^{< \Omega}(t)$ ở bên trái là dương, nên trong đó không có gì đòi hỏi quy tắc 2 với $\alpha = \Omega$. Vì vậy ta có thể làm cho phép suy dẫn này trở thành đếm được, với một chiều cao $\delta < \Omega$. Nếu các nhân chứng của nó cho quy tắc 1 nhỏ hơn $\delta$ thì nó chứng minh $I^{< \delta}(t)$. Sau đó, bên phải chỉ cần các tiền đề có chỉ số dưới $\delta$. Công thức $\neg I^{< \Omega}(t)$ đã biến mất, và ta có thể tiếp tục với bên này.

## Các số thứ tự được kiểm soát

Số $\delta$ lớn đến đâu? Không có hàm nào đưa các chiều cao đến các chiều cao đếm được mà giữ nguyên thứ tự của chúng, vì có quá nhiều chiều cao. Nhưng $\psi$ giữ nguyên thứ tự của những số thứ tự *dựng được*: nếu $\xi < \alpha$ thuộc $C(\alpha)$ thì $\psi(\xi) < \psi(\alpha)$. Vì vậy ta chỉ cho phép những phép suy dẫn trong đó mỗi số thứ tự được dựng từ những gì đã biết tại chỗ của nó.

Một *toán tử* $\mathcal{H}$ đưa một tập $X$ gồm các số thứ tự đến một tập $\mathcal{H}(X)$, gồm các số thứ tự có thể dựng từ $X$ theo một cách nhất định. Ta viết $\mathcal{H} \vdash^{\alpha}_{\rho} \Gamma$ cho một phép suy dẫn có chiều cao $\alpha$ và hạng cắt $\rho$ *được kiểm soát* bởi $\mathcal{H}$. Điều này có nghĩa là $\alpha$ và mọi $\gamma$ trong các ký hiệu $I^{< \gamma}$ của $\Gamma$ đều thuộc $\mathcal{H}(\emptyset)$. Điều tương tự đúng tại các tiền đề, với một thay đổi. Tại tiền đề thứ $\gamma$ của một quy tắc có nhiều tiền đề, $\gamma$ cũng đã biết, và các số thứ tự phải thuộc $\mathcal{H}(\{ \gamma \})$. Trong quy tắc 1, nhân chứng $\gamma$ phải thuộc $\mathcal{H}(\emptyset)$, và phải nhỏ hơn chiều cao.

Hàm $\vartheta$ của Freund có các giá trị đếm được và có cùng nhiệm vụ như hàm $\psi$ của ta, nhưng nó là một hàm khác. Tập $\mathcal{H}_\eta(X)$ của ông chứa mọi thứ mà ta có thể dựng từ $X$ và $\Omega$ bằng các tổng, các lũy thừa của $\omega$, và $\vartheta(\xi)$ với $\xi \le \eta$ [@freund2022, Định nghĩa 3.10]. Mọi số thứ tự ở đây đều là ký hiệu số thứ tự dưới $\varepsilon_{\Omega + 1}$.

::: theorem thm:impd-collapsing (Phép thu gọn) {lean="none: phát biểu không kèm chứng minh"}
Cho $\Gamma$ là một dãy suy diễn trong đó không công thức nào chứa $\neg I^{< \Omega}(t)$. Nếu $\mathcal{H}_0 \vdash^{\beta}_{\Omega + 1} \Gamma$ thì
$$ \mathcal{H}_{\eta} \vdash^{\vartheta(\eta)}_{\vartheta(\eta)} \Gamma \qquad \text{với } \eta = \omega^{\beta} . $$ {#eq:impd-collapsing}
:::

Định lý này không được chứng minh ở đây. Nó là trường hợp $\alpha = 0$, $X = \emptyset$ của [@freund2022, Định lý 6.7]. Chứng minh ở đó là một phép quy nạp theo $\beta$ cho trường hợp tổng quát, và bước chính của nó là bước trong ví dụ của ta.

## Cận

Ta hãy ghép các bước lại với nhau. Giả sử $\mathsf{ID}_1$ chứng minh rằng mỗi số đều thuộc $\mathrm{Acc}$. Chứng minh này trở thành một phép suy dẫn có chiều cao dưới $\varepsilon_{\Omega + 1}$ và có hạng cắt $\Omega + m$. Phương pháp cũ hạ hạng cắt xuống $\Omega + 1$, và chiều cao vẫn ở dưới $\varepsilon_{\Omega + 1}$. Khi đó @thm:impd-collapsing cho ta một phép suy dẫn có chiều cao đếm được $\delta = \vartheta(\eta)$. Vậy mọi số đều có giai đoạn dưới $\delta$, và kiểu của $\sqsubset$ không vượt quá $\delta$. Mọi $\delta$ như vậy đều nhỏ hơn [[bachmann-howard-ordinal|số thứ tự Bachmann-Howard]].

::: theorem thm:impd-upper (Số thứ tự của $\mathsf{ID}_1$) {lean="none: phát biểu không kèm chứng minh"}
Số thứ tự chứng minh của $\mathsf{ID}_1$ là số thứ tự Bachmann-Howard $\psi(\varepsilon_{\Omega + 1})$.
:::

@sec:impd-lower chứng minh một nửa, đó là @thm:impd-lower. Nửa kia nói rằng số thứ tự ấy không lớn hơn, và không được chứng minh ở đây. Bài tổng quan phát biểu định lý này với một hàm $\psi_{\Omega_1}$ [@rathjensieg2024, Định nghĩa 5.11 và Định lý 5.12]. Định nghĩa của hàm ấy có thêm các ký hiệu $\Omega_2, \Omega_3, \dots$, nhưng mọi số mà chúng cho đều ít nhất bằng $\varepsilon_{\Omega + 1}$ và không giúp dựng được một số thứ tự nào nhỏ hơn. Vậy $\psi_{\Omega_1}(\alpha) = \psi(\alpha)$ với mọi $\alpha \le \varepsilon_{\Omega + 1}$. Phân tích đầu tiên là của Howard, năm 1972. Freund chứng minh dạng sau đây của nửa trên [@freund2022, Định lý 7.3]: lý thuyết ấy không chứng minh rằng các ký hiệu số thứ tự của ông dưới $\Omega$ được sắp thứ tự tốt. Định lý của ông nói về tiên đề nội hàm Π¹₁ không có tham số, và Định lý 4.5 của ông chuyển kết quả này từ $\mathsf{ID}_1$ sang. Cả hai nguồn đều định nghĩa $\mathsf{ID}_1$ mà không có ký hiệu $X$. Phép thế ở đầu mục này là bước đi từ định nghĩa của ta đến định nghĩa của họ.

::: check chk:impd-upper

1. Vì sao quy tắc 3 không xuất hiện trong các phép suy dẫn mà @thm:impd-collapsing cho ta?
2. Làm lại ví dụ với $t = 28$. Công thức cắt nào thay vào chỗ của $I^{< \Omega}(28)$, và bao nhiêu tiền đề ở bên phải được giữ lại?
3. Vì sao $\Gamma$ trong @thm:impd-collapsing không được chứa $\neg I^{< \Omega}(t)$?
:::
