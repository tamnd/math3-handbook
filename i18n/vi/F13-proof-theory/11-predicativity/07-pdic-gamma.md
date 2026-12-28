---
title: "Tư duy có tính vị từ đạt tới được những gì"
source: content/F13-proof-theory/11-predicativity/07-pdic-gamma.md
source_hash: "2a00a06c"
translator: agent
reviewed_by: ""
---

Ngôn ngữ của các tầng có một tầng cho mỗi số thứ tự $\beta$. Ai nói cho ta biết có những số thứ tự nào? Giả sử một người chỉ chấp nhận các tập hợp theo từng tầng một. Để leo đến tầng $\beta$, người này phải biết rằng $\beta$ là một thứ tự tốt, vì nếu không thì rốt cuộc các định nghĩa dọc theo $\beta$ vẫn có thể luẩn quẩn. Nhưng “mỗi tập khác rỗng có một phần tử đầu tiên” lại nói về mọi tập hợp. Vì vậy việc leo cần một quy tắc nói khi nào được dùng một tầng.

## Chỉ những gì đã được chứng minh

G. Kreisel đề nghị một quy tắc như vậy: *chỉ dùng một số thứ tự làm tầng sau khi bạn đã chứng minh, với các tầng mà bạn có cho đến lúc ấy, rằng nó là một thứ tự tốt.* Điều này được gọi là *tính tự trị*. Người leo cũng phải tự dựng lấy cái thang.

Ta nghiên cứu một mô hình đơn giản của ý tưởng này bằng các phép suy dẫn của mục trước. Một phép suy dẫn $\vdash^{\alpha}_{\rho} \Gamma$ dùng các số thứ tự ở hai chỗ. Chiều cao $\alpha$ nói cây vô hạn của phép suy dẫn bị chặn dưới tốt đến đâu. Cận $\rho$ nói phép suy dẫn được dùng những tầng nào, vì một công thức cắt ở tầng $\beta \ge 1$ có hạng ít nhất là $\omega \cdot \beta$. Vậy $\omega \cdot \beta < \rho$ với mọi tầng $\beta$ trong các phép cắt. Ta đòi hỏi rằng cả hai số thứ tự ấy đã được đạt tới từ trước.

Cho $\sqsubset$ là một thứ tự tuyến tính đệ quy nguyên thủy của một tập số đệ quy nguyên thủy. Công thức $\mathrm{TI}_\sqsubset(X)$ của @eq:gent-ti nói rằng phép quy nạp dọc theo $\sqsubset$ dùng được cho tập $X$, và ở đây $X$ là tự do: nó đại diện cho một tập tùy ý, dù tầng của tập ấy là gì.

::: definition def:pdic-reachable (Các số thứ tự đạt tới được) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Tập các số thứ tự *đạt tới được* là tập nhỏ nhất trong các tập số thứ tự có hai tính chất sau:

1. mỗi số thứ tự $\alpha < \varepsilon_0$ thuộc tập ấy;
2. nếu $\vdash^{\alpha}_{\rho} \mathrm{TI}_\sqsubset(X)$ với một $\sqsubset$ nào đó như trên, và $\alpha$ cùng $\rho$ thuộc tập ấy, thì kiểu của $\sqsubset$ và mọi số thứ tự nhỏ hơn cũng thuộc tập ấy.
:::

Trong phần 2, thứ tự $\sqsubset$ quả thật có một kiểu. Theo @thm:pdic-predicative-elimination, có một phép suy dẫn không có phép cắt. Công thức cuối $\mathrm{TI}_\sqsubset(X)$ của nó không có lượng từ trên tập hợp, nên không công thức nào trong nó có lượng từ như vậy, và nó là một phép suy dẫn của Chương 4. Vậy $\mathrm{TI}_\sqsubset(X)$ đúng với mọi tập $X$. Theo @prop:gent-ti-truth, quan hệ $\sqsubset$ bị chặn dưới tốt.

Định nghĩa này được đặt ra cho cuốn sách này. Nó giữ ý tưởng của Kreisel và bỏ ra ngoài nhiều điều: nó không hỏi một người *bằng cách nào* đi đến được một phép suy dẫn vô hạn. Các hệ trong tài liệu được trình bày ở dưới đây. Ta bắt đầu với các số thứ tự dưới $\varepsilon_0$, vì số học Peano chứng minh cho mỗi số trong chúng rằng phép quy nạp dùng được (@thm:gent-lower).

*Bước đầu tiên.* Gọi $\prec$ là thứ tự của các mã dưới $\varepsilon_0$. Trong @exr:pdic-epsilon-reachable, bạn tìm một phép suy dẫn của $\mathrm{TI}_\prec(X)$ với chiều cao nhỏ hơn $\omega \cdot 4$, và mọi hạng cắt đều nhỏ hơn $\omega + 1$. Phép suy dẫn này dùng các tập ở tầng 0 và lượng từ $\forall X^1$. Chiều cao và cận của các hạng đều nhỏ hơn $\varepsilon_0$, nên $\varepsilon_0$ đạt tới được. Trong chính $\mathsf{PA}$, ta không thể đến được đó. Một lượng từ trên các tập hợp là đủ.

## Một cận cho mọi bước

::: theorem thm:pdic-gamma-upper (Từ dưới Γ₀ ta vẫn ở lại dưới Γ₀) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Mỗi số thứ tự đạt tới được đều nhỏ hơn $\Gamma_0$.
:::

::: proof
Tập mọi số thứ tự dưới $\Gamma_0$ có tính chất 1, vì $\varepsilon_0 = \varphi_1(0) < \Gamma_0$. Ta chỉ ra rằng nó có tính chất 2. Khi đó tập nhỏ nhất có cả hai tính chất là một phần của nó.

Cho $\alpha, \rho < \Gamma_0$ và $\vdash^{\alpha}_{\rho} \mathrm{TI}_\sqsubset(X)$.

1. *Khử các phép cắt.* Ta có $\rho \le \omega^{\rho} = 0 + \omega^{\rho}$. Vậy @thm:pdic-predicative-elimination với $\beta = 0$ và $\gamma = \rho$ cho $\vdash^{\eta}_{0} \mathrm{TI}_\sqsubset(X)$ với $\eta = \varphi_{\rho}(\alpha)$. Theo @prop:pdic-gamma-closed, $\eta < \Gamma_0$.
2. *Các tập hợp đã biến mất.* Trong một phép suy dẫn không có phép cắt, mỗi công thức trong một tiền đề là một phần, hoặc một trường hợp riêng của một phần, của một công thức trong kết luận. Công thức $\mathrm{TI}_\sqsubset(X)$ không có lượng từ trên tập hợp. Vì vậy không có lượng từ trên tập hợp nào xuất hiện ở bất cứ đâu, và ta có một phép suy dẫn trong phép tính của Chương 4.
3. *Đọc ra kiểu.* Gọi $P$ là công thức $\mathrm{Prog}_\sqsubset(X)$. Theo @lem:gent-inversion, ta được $\vdash^{\eta}_{0} \neg P, X(n)$ với mỗi số $n$. @thm:gent-boundedness với $k = 0$ và $\beta = 0$ nói rằng vị trí của $n$ trong thứ tự nhỏ hơn $2^{\eta}$. Điều này đúng với mọi $n$, nên kiểu của $\sqsubset$ nhiều nhất là $2^{\eta} \le \omega^{\eta} = \varphi_0(\eta)$. Theo @prop:pdic-gamma-closed, số này cũng nhỏ hơn $\Gamma_0$.
:::

Bước 1 và bước 3 là nơi các hàm Veblen xuất hiện. Các tầng cho chỉ số, chiều cao cho đối số, và không lần dùng $\varphi$ nào trên các số thứ tự dưới $\Gamma_0$ dẫn ra ngoài $\Gamma_0$.

Trong bước đầu tiên ở trên, hãy lấy hai lần dùng định lý ở cuối @ex:pdic-heights, với $\alpha > \omega$ ở chỗ của $\omega$. Chúng cho chiều cao $\varphi_1(\omega^{\alpha})$. Số này lớn hơn $\varepsilon_0$ rất nhiều. Vậy cận cho kiểu không sát, nhưng không điều gì trong việc leo cần một cận sát.

## Các hệ của Feferman và Schütte

Một con người viết các chứng minh hữu hạn. Với một số thứ tự $\alpha$, được cho bởi một mã, có một lý thuyết $\mathsf{RA}_{\alpha}$ với các biến $X^{\beta}$ cho $\beta \le \alpha$. Ở đây $\beta = 0$ cũng được phép. Các tiên đề nói rằng các tập thuộc mỗi loại đóng dưới một số cách định nghĩa nhất định. Trong mô hình nhỏ nhất, $X^{\beta}$ đại diện cho các tập ở những tầng dưới $\beta$, như trong @sec:pdic-ramified, và không có tập $X^0$ nào. Nhưng các tiên đề cũng đúng với những họ tập lớn hơn. Vì vậy điều được chứng minh cho $X^0$ có thể dùng cho các tập ở mỗi tầng mà ta đi đến chỗ chấp nhận.

Bây giờ ta gọi một số thứ tự là *chứng minh được một cách vị từ* nếu nó được sinh ra từ 0 bằng quy tắc sau. Cho $\alpha$ là một số thứ tự chứng minh được một cách vị từ, và giả sử với một thứ tự tuyến tính tính được, $\mathsf{RA}_{\alpha}$ chứng minh rằng mỗi tập khác rỗng $X^0$ có một phần tử đầu tiên. Khi đó kiểu của thứ tự này chứng minh được một cách vị từ. Đây là quy tắc của Kreisel, theo cách Feferman phát biểu nó [@feferman2005].

::: theorem thm:pdic-gamma-lower (Feferman và Schütte: giới hạn chính xác) {lean="none: phát biểu không kèm chứng minh"}
Số thứ tự đầu tiên không chứng minh được một cách vị từ là $\Gamma_0$.
:::

Định lý này không được chứng minh ở đây. S. Feferman [@feferman1964] và K. Schütte [@schutte1965] tìm ra nó, độc lập với nhau, và Chương VIII trong cuốn sách của Schütte có một trình bày đầy đủ [@schutte1977]. Một nửa là một phép khử cắt như ở trên. Nửa kia cần, với mỗi $\alpha < \Gamma_0$, một chứng minh ở bên trong các hệ mà đi được xa hơn. @exr:pdic-epsilon-numbers cho thấy, đối với mô hình của ta, một chứng minh như vậy trông ra sao: nó đạt tới mọi số thứ tự dưới $\varphi_2(0)$. Ta không khẳng định cho mô hình của ta rằng mỗi số thứ tự dưới $\Gamma_0$ đều đạt tới được.

::: theorem thm:pdic-atr (Số thứ tự của ATR₀) {lean="none: phát biểu không kèm chứng minh"}
Số thứ tự chứng minh của $\mathsf{ATR}_0$ là $\Gamma_0$.
:::

Định lý này cũng không được chứng minh ở đây. Nó là Định lý 5.10 trong bài tổng quan của M. Rathjen và W. Sieg [@rathjensieg2024], và nó là dòng cho $\mathsf{ATR}_0$ trong bảng của @sec:soar-five. Nó không nói rằng $\mathsf{ATR}_0$ là một lý thuyết có tính vị từ. Tiên đề của lý thuyết này nói về mọi thứ tự tốt, và “thứ tự tốt” lại nói về mọi tập hợp. Định lý nói rằng đối với các thứ tự thuộc loại này, lý thuyết ấy chứng minh được nhiều bằng tất cả các hệ có tính vị từ gộp lại.

## Một định lý và một luận đề

@thm:pdic-gamma-lower là một định lý về một số hệ nhất định. “Toán học có tính vị từ kết thúc ở $\Gamma_0$” là một câu thuộc loại khác. Câu này nói rằng các hệ ấy nắm bắt được ý nghĩa của từ *có tính vị từ*, nếu các số tự nhiên đã được cho. Không chứng minh nào giải quyết được điều này, cũng như không chứng minh nào giải quyết được rằng các hàm tính được chính là các hàm của máy Turing. Ta chỉ có thể đưa ra các lý do.

Bài tổng quan của Feferman [@feferman2005] kể lịch sử của khái niệm này từ Russell và Poincaré trở đi, và đưa ra các lý do ủng hộ luận đề. Bài ấy cũng nêu tên những hệ khác, được dựng không có tầng cho cùng ý tưởng, mà có cùng giới hạn. N. Weaver phản đối luận đề. Ông nói rằng $\Gamma_0$ “không liên quan gì đến chủ nghĩa vị từ”, và rằng những số thứ tự lớn hơn có thể đạt tới bằng các phương tiện có tính vị từ [@weaver2005]. Bài viết của ông ở trên arXiv, được gửi lên đó lần đầu năm 2005 và được sửa lần cuối năm 2009. Trang ấy không nêu tên tạp chí nào (ngày 28 tháng 12 năm 2026). Cuốn sách này không đứng về phía nào. Điều mà nó chứng minh là @thm:pdic-gamma-upper, cho mô hình mà ta đã định nghĩa.

::: check chk:pdic-gamma

1. Giả sử $\alpha = \varepsilon_0$ và $\rho = \omega$ đã được đạt tới. Chứng minh của @thm:pdic-gamma-upper cho cận nào đối với kiểu của $\sqsubset$, nếu bạn lấy $\gamma = 1$?
2. Giả sử $\vdash^{\alpha}_{\rho} \forall X^1 \, \mathrm{TI}_\sqsubset(X^1)$ với $\alpha$ và $\rho$ đạt tới được. Vì sao kiểu của $\sqsubset$ đạt tới được?
3. Giả sử ai đó chỉ ra rằng mọi số thứ tự đạt tới được đều nhỏ hơn $\varphi_3(0)$. Điều này có mâu thuẫn với @thm:pdic-gamma-lower không?
:::
