---
title: "Các phép nhúng sơ cấp"
source: content/F9-forcing/10-measurable-cardinals/05-msbl-embedding.md
source_hash: "fa701b25"
translator: agent
reviewed_by: ""
---

Mục trước đã tạo ra từ một siêu lọc một lớp $M$ và một ánh xạ $j : \mathbf{V} \to M$. Ở đây ta nghiên cứu chính các ánh xạ như vậy. Ta sẽ thấy rằng $j$ và siêu lọc có cùng thông tin về $\kappa$, và rằng $j$ thường dễ dùng hơn.

## Các phép nhúng và số thứ tự đầu tiên bị dời

::: definition def:msbl-embedding (Phép nhúng sơ cấp của vũ trụ)
Cho $M$ là một lớp bắc cầu và $j : \mathbf{V} \to M$ là một hàm lớp, cả hai được cho bởi các công thức với tham số. Ta gọi $j$ là một **phép nhúng sơ cấp của vũ trụ** vào $M$ nếu với mỗi công thức $\varphi$ và mọi tập $x_1, \dots, x_n$,
$$ \varphi(x_1, \dots, x_n) \iff \varphi^M(j(x_1), \dots, j(x_n)) . $$ {#eq:msbl-elementary-general}
Phép nhúng này là *không tầm thường* nếu nó không phải là hàm đồng nhất. **Điểm tới hạn của phép nhúng sơ cấp** $j$ là số thứ tự $\alpha$ nhỏ nhất với $j(\alpha) \ne \alpha$. Ta viết $\operatorname{crit}(j)$ cho số thứ tự này.
:::

Cụm từ “với mỗi công thức” làm cho định nghĩa này thành một sơ đồ. Khi nói rằng có một $j$ như vậy, ta luôn muốn nói đến một $j$ xác định, hoặc ta chỉ dùng hữu hạn công thức $\varphi$ và nói rõ điều đó. Các công thức $x = y$ và $x \in y$ cho thấy $j$ là đơn ánh, và $x \in y$ khi và chỉ khi $j(x) \in j(y)$. Nhưng ảnh $j(x)$ thường có nhiều phần tử hơn, chứ không chỉ có các tập $j(y)$ với $y \in x$.

::: lemma lem:msbl-critical (Có một số thứ tự đầu tiên bị dời)
Cho $j : \mathbf{V} \to M$ là một phép nhúng sơ cấp của vũ trụ.

1. Với mỗi số thứ tự $\alpha$, tập $j(\alpha)$ là một số thứ tự và $j(\alpha) \ge \alpha$. Vậy $M$ chứa mọi số thứ tự.
2. Nếu $j$ không tầm thường, thì $j(\alpha) > \alpha$ với một số thứ tự $\alpha$ nào đó.
3. Nếu $\operatorname{crit}(j) = \kappa$, thì $j(x) = x$ với mỗi $x \in V_\kappa$.
:::

::: proof
Phát biểu “$\alpha$ là một số thứ tự” là một công thức $\Delta_0$, nên theo @thm:absm-delta-zero, $j(\alpha)$ là một số thứ tự. Giả sử $j(\alpha) < \alpha$ với một số thứ tự nào đó, và cho $\alpha$ là số thứ tự nhỏ nhất như vậy. Ta áp dụng $j$ vào $j(\alpha) < \alpha$ và được $j(j(\alpha)) < j(\alpha)$. Vậy $j(\alpha)$ là một số thứ tự nhỏ hơn thuộc cùng loại, và đây là một mâu thuẫn. Bây giờ $\alpha \le j(\alpha) \in M$ cho $\alpha \in M$.

Đối với phần 2 và phần 3, cho $\theta$ là một số thứ tự sao cho $j(\alpha) = \alpha$ với mỗi $\alpha < \theta$. Ta chỉ ra rằng $j(x) = x$ với mọi tập $x$ có hạng nhỏ hơn $\theta$. Nếu điều này sai, cho $x$ là một phản ví dụ có hạng nhỏ nhất $\rho$. Theo tính sơ cấp, $j(x)$ có hạng $j(\rho) = \rho$ trong $M$, và hạng là tuyệt đối đối với mô hình trong $M$ (@thm:absm-recursion). Vậy mọi phần tử của $x$ và của $j(x)$ đều có hạng nhỏ hơn $\rho$, và $j$ không dời chúng. Với $y \in x$, ta được $y = j(y) \in j(x)$. Với $z \in j(x)$, ta được $j(z) = z \in j(x)$, nên $z \in x$. Do đó $j(x) = x$, và đây là một mâu thuẫn. Nếu $j$ không dời số thứ tự nào, thì điều này đúng với mọi $\theta$, và $j$ là hàm đồng nhất.
:::

## Từ một siêu lọc đến một phép nhúng, và ngược lại

Cho $\kappa$ là một bản số đo được, và cho $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$. Cho $M$ và $j$ là lớp và ánh xạ của Mục 10.4 với $S = \kappa$. Vậy mỗi phần tử của $M$ là $[f]$ với một hàm $f$ có tập xác định $\kappa$. Ta viết $\mathrm{id}$ cho hàm đồng nhất trên $\kappa$.

::: proposition prop:msbl-identity (Số thứ tự đầu tiên bị dời là κ)
1. Ta có $j(\alpha) = \alpha$ với mỗi $\alpha < \kappa$, và $\kappa \le [\mathrm{id}] < j(\kappa)$. Vậy $\operatorname{crit}(j) = \kappa$.
2. Siêu lọc $U$ chuẩn tắc khi và chỉ khi $[\mathrm{id}] = \kappa$.
3. Với mỗi $X \subseteq \kappa$, ta có $X \in U$ khi và chỉ khi $[\mathrm{id}] \in j(X)$.
:::

::: proof
*Phần 1.* Ta chỉ ra $j(\alpha) = \alpha$ bằng quy nạp theo $\alpha < \kappa$. Theo tính sơ cấp, $j(\beta) \in j(\alpha)$ với $\beta < \alpha$. Ngược lại, cho $[f] \in j(\alpha)$. Khi đó $f(\xi) < \alpha$ với mọi $\xi$ trong một tập lớn. Tập này là hợp của $|\alpha| < \kappa$ tập, trên mỗi tập đó $f$ có một giá trị không đổi $\beta < \alpha$. Vậy một trong các tập đó là tập lớn, và $[f] = j(\beta)$. Do đó $j(\alpha) = \{j(\beta) : \beta < \alpha\} = \{\beta : \beta < \alpha\} = \alpha$.

Với mỗi $\alpha < \kappa$, tập $\{\xi < \kappa : \alpha < \xi\}$ là tập lớn, nên $\alpha = j(\alpha) < [\mathrm{id}]$. Do đó $\kappa \le [\mathrm{id}]$. Mặt khác, $\xi < \kappa$ với mọi $\xi$ cho $[\mathrm{id}] < j(\kappa)$.

*Phần 2.* Các số thứ tự nhỏ hơn $[\mathrm{id}]$ là các $[f]$ với những hàm $f : \kappa \to \kappa$ có $f(\xi) < \xi$ trên một tập lớn. Một hàm $f$ như vậy là hàm hằng trên một tập lớn khi và chỉ khi $[f] = j(\gamma) = \gamma$ với một $\gamma < \kappa$ nào đó, tức là $[f] < \kappa$. Vậy $U$ chuẩn tắc khi và chỉ khi mỗi số thứ tự nhỏ hơn $[\mathrm{id}]$ đều nhỏ hơn $\kappa$. Vì $\kappa \le [\mathrm{id}]$, điều này có nghĩa là $[\mathrm{id}] = \kappa$.

*Phần 3.* Theo @eq:msbl-brackets, $[\mathrm{id}] \in [c_X]$ khi và chỉ khi $\{\xi : \xi \in X\} \in U$.
:::

Vậy với một siêu lọc chuẩn tắc, hàm đồng nhất đại diện cho $\kappa$. Nói chung, $\kappa = [h]$ với một hàm $h : \kappa \to \kappa$ nào đó, và $h$ này là hàm nhỏ nhất nằm trên mọi hàm hằng, tức là hàm trong chứng minh của @thm:msbl-normal.

::: theorem thm:msbl-embedding (Bản số đo được và phép nhúng)
1. Cho $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên một bản số không đếm được $\kappa$. Khi đó $j : \mathbf{V} \to M$, được định nghĩa từ $U$ trong Mục 10.4, là một phép nhúng sơ cấp của vũ trụ vào một mô hình trong, và $\operatorname{crit}(j) = \kappa$.
2. Ngược lại, cho $j : \mathbf{V} \to M$ là một hàm lớp vào một lớp bắc cầu, sao cho @eq:msbl-elementary-general đúng với mọi công thức $\Delta_0$. Giả sử $j(\alpha) = \alpha$ với mỗi $\alpha < \kappa$ và $j(\kappa) > \kappa$, trong đó $\kappa$ là một số thứ tự và $\kappa > \omega$. Khi đó $\kappa$ là một bản số đo được, và
$$ U_j = \{X \subseteq \kappa : \kappa \in j(X)\} $$ {#eq:msbl-ultrafilter-from-j}
là một siêu lọc chuẩn tắc trên $\kappa$.
:::

::: proof
Phần 1 là @eq:msbl-elementary, @thm:msbl-ultrapower-wf và phần 1 của @prop:msbl-identity.

*Phần 2.* Ý tưởng như sau. Số thứ tự $\kappa$ là một phần tử của $j(\kappa)$, và nó không có dạng $j(\alpha)$ với $\alpha < \kappa$. Vậy nó là một điểm mới, và ta đo một tập $X$ bằng cách hỏi xem $j(X)$ có chứa điểm này hay không.

Ta chỉ dùng các công thức $\Delta_0$, và theo @thm:absm-delta-zero, chúng có cùng một nghĩa trong $M$ và trong $\mathbf{V}$. Vậy $j$ giữ mỗi khái niệm có một định nghĩa $\Delta_0$: ta có $j(X \cap Y) = j(X) \cap j(Y)$, $j(X \setminus Y) = j(X) \setminus j(Y)$, và $X \subseteq Y$ kéo theo $j(X) \subseteq j(Y)$. Nếu $f$ là một hàm có tập xác định $A$, thì $j(f)$ là một hàm có tập xác định $j(A)$, và $j(f)(j(a)) = j(f(a))$ với $a \in A$.

*Họ $U_j$ là một siêu lọc.* Ta có $\kappa \in j(\kappa)$, nên $\kappa \in U_j$. Tập $j(\emptyset) = \emptyset$ không chứa $\kappa$. Các quy tắc trên cho thấy $U_j$ đóng lên trên và đóng với các giao. Với $X \subseteq \kappa$, số thứ tự $\kappa$ thuộc đúng một trong hai tập $j(X)$ và $j(\kappa \setminus X) = j(\kappa) \setminus j(X)$. Vậy $U_j$ là một siêu lọc. Với $\alpha < \kappa$, ta có $j(\{\alpha\}) = \{j(\alpha)\} = \{\alpha\}$, nên $\{\alpha\} \notin U_j$.

*Họ $U_j$ đóng với giao của ít hơn $\kappa$ tập.* Cho $\gamma < \kappa$, và cho $s$ là một hàm có tập xác định $\gamma$ và các giá trị $X_\alpha = s(\alpha) \in U_j$. Đặt $X = \bigcap_{\alpha < \gamma} X_\alpha$. Khi đó $j(s)$ là một hàm có tập xác định $j(\gamma) = \gamma$. Với $\alpha < \gamma$, ta có $j(s)(\alpha) = j(s)(j(\alpha)) = j(X_\alpha)$. Phát biểu “$X$ là giao của các giá trị của $s$” là $\Delta_0$. Vậy $j(X) = \bigcap_{\alpha < \gamma} j(X_\alpha)$. Mỗi tập trong số này chứa $\kappa$, nên $X \in U_j$.

*Số thứ tự $\kappa$ là một bản số không đếm được.* Nếu không, thì $|\kappa| = \gamma < \kappa$, và $\kappa$ là hợp của $\gamma$ tập một phần tử. Phần bù của các tập này thuộc $U_j$ và có giao rỗng, trái với bước trước. Vậy $\kappa$ là một bản số, và nó không đếm được vì $\kappa > \omega$.

*Siêu lọc $U_j$ chuẩn tắc.* Cho $f : \kappa \to \kappa$ và $A = \{\alpha < \kappa : f(\alpha) < \alpha\} \in U_j$. Khi đó $j(A) = \{\alpha < j(\kappa) : j(f)(\alpha) < \alpha\}$ chứa $\kappa$. Vậy $\gamma = j(f)(\kappa) < \kappa$. Đặt $B = \{\alpha < \kappa : f(\alpha) = \gamma\}$. Khi đó $j(B) = \{\alpha < j(\kappa) : j(f)(\alpha) = j(\gamma)\}$, và $j(\gamma) = \gamma$. Vậy $\kappa \in j(B)$ và $B \in U_j$.
:::

Chứng minh của phần 2 chỉ cần một danh sách nhỏ và xác định các công thức $\Delta_0$. Vậy với một cặp công thức định nghĩa cho trước, sự tồn tại của một lớp $j$ thuộc loại này là một phát biểu của lý thuyết tập hợp. Định lý nói rằng số thứ tự đầu tiên bị dời bởi một ánh xạ *bất kỳ* như vậy là đo được, dù ánh xạ đó đến từ đâu. @fig:msbl-embedding là hình ảnh nên nhớ.

::: figure fig:msbl-embedding {fig=f9-msbl-embedding width=0.75}
Vũ trụ $\mathbf{V}$, mô hình trong $M$ và phép nhúng $j$. Dưới $\kappa$ không có gì bị dời. Số thứ tự đầu tiên bị dời là $\kappa$, và $j(\kappa)$ nằm trên nó. Hai lớp có cùng các tập có hạng không vượt quá $\kappa$, và ở phía trên, $\mathbf{V}$ có nhiều tập hơn.
:::

## M gần V đến mức nào?

Ta trở lại với $M$ và $j$ của một siêu lọc không chính $\kappa$-đầy đủ $U$ trên $\kappa$.

::: proposition prop:msbl-closure (Các dãy có độ dài κ)
1. Nếu $(a_\alpha)_{\alpha < \kappa}$ là một dãy các phần tử của $M$, thì dãy này là một phần tử của $M$. Nói riêng, mỗi tập con của $\kappa$ đều thuộc $M$.
2. Ta có $2^\kappa \le (2^\kappa)^M < j(\kappa) < (2^\kappa)^+$.
3. Ta có $U \notin M$. Vậy $M \ne \mathbf{V}$.
:::

::: proof
Đây là chứng minh khó nhất của mục này. Khi đọc lần đầu, bạn có thể bỏ qua nó.

*Phần 1.* Cho $a_\alpha = [f_\alpha]$ và $\kappa = [h]$ với $h : \kappa \to \kappa$. Với $\xi < \kappa$, cho $F(\xi)$ là hàm có tập xác định $h(\xi)$ và các giá trị $F(\xi)(\alpha) = f_\alpha(\xi)$ với $\alpha < h(\xi)$. Theo @thm:msbl-los, $[F]$ là một hàm trong $M$ có tập xác định $[h] = \kappa$. Cho $\alpha < \kappa$. Với mọi $\xi$ trong tập lớn $\{\xi : h(\xi) > \alpha\}$, ta có $F(\xi)(\alpha) = f_\alpha(\xi)$. Vậy giá trị của $[F]$ tại $j(\alpha) = \alpha$ là $[f_\alpha] = a_\alpha$. Do đó $[F]$ chính là dãy đã cho. Với $X \subseteq \kappa$, ta lấy dãy các số không và số một mô tả $X$.

*Phần 2.* Theo phần 1, $M$ và $\mathbf{V}$ có cùng các tập con của $\kappa$. Trong $M$ có một song ánh giữa $\mathcal{P}(\kappa)$ và số thứ tự $(2^\kappa)^M$. Vậy $2^\kappa \le (2^\kappa)^M$ trong $\mathbf{V}$. Vì $\kappa$ không đạt tới được trong $\mathbf{V}$, số thứ tự $j(\kappa)$ không đạt tới được trong $M$. Nói riêng, trong $M$ nó là một bản số giới hạn mạnh, và $\kappa < j(\kappa)$. Vậy $(2^\kappa)^M < j(\kappa)$. Mỗi số thứ tự nhỏ hơn $j(\kappa)$ là $[f]$ với một hàm $f : \kappa \to \kappa$, và có $\kappa^\kappa = 2^\kappa$ hàm như vậy. Vậy $|j(\kappa)| \le 2^\kappa$, tức là $j(\kappa) < (2^\kappa)^+$.

*Phần 3.* Giả sử $U \in M$. Theo phần 1, mọi hàm từ $\kappa$ vào $\kappa$ đều thuộc $M$, nên chúng tạo thành một tập $W \in M$. Quan hệ $f <_U g$ trên $W$ được định nghĩa từ $U$, nên nó thuộc $M$. Ánh xạ $f \mapsto [f]$ trên $W$ là phép co của quan hệ này lên số thứ tự $j(\kappa)$. Theo @thm:absm-recursion, ánh xạ này thuộc $M$. Vậy trong $M$ có một ánh xạ từ $W$ lên $j(\kappa)$, và $W$ có $(2^\kappa)^M$ phần tử ở đó. Theo phần 2, số thứ tự này nhỏ hơn $j(\kappa)$, và $j(\kappa)$ là một bản số trong $M$. Đây là một mâu thuẫn.
:::

Phần 2 cho ta biết chính xác $j(\kappa)$ nằm ở đâu, xét theo lực lượng của nó. Trong $M$, nó là một bản số lớn: không đạt tới được, và đo được theo tính sơ cấp. Trong $\mathbf{V}$, nó thậm chí không phải là một bản số, vì nó nằm giữa $2^\kappa$ và bản số tiếp theo. Vậy $\mathbf{V}$ biết một ánh xạ từ $2^\kappa$ lên $j(\kappa)$, còn $M$ thì không.

## Phản chiếu

Phép nhúng đưa các sự kiện về $\kappa$ từ $M$ xuống các số thứ tự nhỏ hơn $\kappa$. Chứng minh tiếp theo là ví dụ tiêu chuẩn.

::: proposition prop:msbl-many-inaccessibles (Các bản số không đạt tới được nhỏ hơn κ)
Cho $\kappa$ là một bản số đo được. Khi đó có $\kappa$ bản số không đạt tới được nhỏ hơn $\kappa$. Nếu $U$ là một siêu lọc chuẩn tắc trên $\kappa$, thì $\{\alpha < \kappa : \alpha \text{ không đạt tới được}\} \in U$.
:::

::: proof
Cho $U$ là chuẩn tắc, và cho $M$ và $j$ như trước. Bản số $\kappa$ không đạt tới được trong $\mathbf{V}$. Nó cũng không đạt tới được trong $M$: một ánh xạ đồng cuối ngắn trong $M$ cũng sẽ là một ánh xạ như vậy trong $\mathbf{V}$, và một ánh xạ từ $\mathcal{P}(\mu)^M$ lên $\kappa$ với một $\mu < \kappa$ nào đó cũng thế. Theo @prop:msbl-identity, $\kappa = [\mathrm{id}]$. Vậy “$[\mathrm{id}]$ không đạt tới được” đúng trong $M$. Theo @thm:msbl-los, điều này có nghĩa là $\{\alpha < \kappa : \alpha \text{ không đạt tới được}\} \in U$. Tập lớn này có $\kappa$ phần tử.
:::

Vậy bản số không đạt tới được nhỏ nhất không phải là bản số đo được, bản số thứ hai cũng không, và bản số thứ $\aleph_1$ cũng không. Cùng phương pháp đó cho nhiều hơn: nếu một tính chất của $\kappa$ vẫn còn đúng trong $M$, thì tính chất đó đúng với một tập lớn các $\alpha < \kappa$ (@exr:msbl-limits).

Ta cũng có thể đọc chứng minh này mà không cần siêu lọc. Với $\alpha < \kappa$, câu “có một bản số không đạt tới được nằm giữa $\alpha$ và $j(\kappa)$” đúng trong $M$, vì $\kappa$ là một bản số như vậy. Vì $j(\alpha) = \alpha$, tính sơ cấp cho câu “có một bản số không đạt tới được nằm giữa $\alpha$ và $\kappa$” trong $\mathbf{V}$.

::: pitfall
Vì sao cùng lập luận đó không chứng minh được rằng có một bản số đo được nhỏ hơn $\kappa$? Trong $\mathbf{V}$, bản số $\kappa$ là đo được. Nhưng $U \notin M$, và có thể không có siêu lọc không chính $\kappa$-đầy đủ nào khác trên $\kappa$ thuộc $M$. Khi đó $\kappa$ không đo được trong $M$, và không có gì để phản chiếu. Đối với bản số đo được nhỏ nhất, đây chính là điều xảy ra.
:::

::: check chk:msbl-embedding
1. Cho $\operatorname{crit}(j) = \kappa$ và $X \subseteq \kappa$. Chỉ ra rằng $j(X) \cap \kappa = X$. Tập $j(X)$ là gì khi $X$ bị chặn?
2. Hàm nào đại diện cho số thứ tự $\kappa + 1$ trong siêu lũy thừa theo một siêu lọc chuẩn tắc? Hàm nào đại diện cho $2^\kappa$ của $M$?
3. Hàm $j$ có liên tục tại $\kappa$ không, tức là $j(\kappa)$ có phải là cận trên nhỏ nhất của các $j(\alpha)$ với $\alpha < \kappa$ không?
4. Cho $j : \mathbf{V} \to M$ là một phép nhúng sơ cấp của vũ trụ có điểm tới hạn $\kappa$. Bản số $\kappa$ có thể là $\omega$ hoặc $\omega_1$ không?
:::
