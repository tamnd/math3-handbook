---
title: "Mô hình nguyên tố trên một tập"
source: content/F8-model-theory/11-morley-theorem/04-mcat-prime.md
source_hash: "aafe6726"
translator: agent
reviewed_by: ""
---

Một mô hình nguyên tố của $T$ có một phép nhúng sơ cấp vào mỗi mô hình của $T$ (@def:omty-prime). Với chứng minh của định lý Morley, ta cần nhiều hơn. Ta sẽ có một ánh xạ từ một tập lớn $A$, tập cực tiểu mạnh của một mô hình, vào một mô hình khác, và ta muốn mở rộng ánh xạ ấy lên cả mô hình.

::: definition def:mcat-prime-over (Mô hình nguyên tố trên một tập)
Cho $T$ là một lý thuyết đầy đủ. Một **mô hình nguyên tố trên một tập** $A$ là một mô hình $\mathfrak{M}$ của $T$ với $A \subseteq M$ và có tính chất sau. Với mỗi mô hình $\mathfrak{N}$ của $T$, mỗi ánh xạ sơ cấp bộ phận $f \colon A \to N$ từ $\mathfrak{M}$ tới $\mathfrak{N}$ mở rộng được thành một phép nhúng sơ cấp của $\mathfrak{M}$ vào $\mathfrak{N}$.
:::

Với $A = \emptyset$, đây chính là mô hình nguyên tố của $T$: vì $T$ đầy đủ, ánh xạ rỗng là sơ cấp bộ phận.

Trong mục này, “cô lập trên $A$” có nghĩa là được cô lập bởi một công thức có tham số trong $A$. Vậy một kiểu $p \in S_n(A)$ là cô lập nếu có một công thức $\theta \in p$ sao cho $\mathfrak{M} \models \forall x \, (\theta(x) \to \sigma(x))$ với mỗi $\sigma \in p$. Đó là @def:omty-isolated cho lý thuyết $\operatorname{Th}(\mathfrak{M}_A)$.

## Kiểu cô lập có ở khắp nơi

::: lemma lem:mcat-isolated-dense (Các kiểu cô lập trù mật)
Cho $T$ là một lý thuyết ω-ổn định trong một ngôn ngữ đếm được, $\mathfrak{M} \models T$ và $A \subseteq M$. Mỗi $\mathcal{L}(A)$-công thức $\psi(x)$ theo $n$ biến có nghiệm trong $\mathfrak{M}$ đều thuộc một kiểu cô lập $p \in S_n(A)$.
:::

::: proof
Xét tất cả các $\mathcal{L}(A)$-công thức $\theta(x)$ có nghiệm trong $\mathfrak{M}$ và thỏa mãn $\mathfrak{M} \models \forall x \, (\theta \to \psi)$. Mỗi công thức như vậy có hạng là một số thứ tự và có một bậc (@thm:morr-totally-transcendental, @thm:morr-degree). Trong số đó, ta chọn $\theta$ có hạng nhỏ nhất $\alpha$, và trong các công thức có hạng $\alpha$, ta chọn một công thức có bậc nhỏ nhất $d$.

Cho $\sigma(x)$ là một $\mathcal{L}(A)$-công thức tùy ý. Ta khẳng định rằng $\theta \wedge \sigma$ hoặc $\theta \wedge \neg \sigma$ không có nghiệm. Giả sử cả hai đều có nghiệm. Cả hai đều thuộc các công thức đang xét và có hạng không vượt quá $\alpha$, nên theo cách chọn $\theta$, cả hai có hạng $\alpha$ và bậc ít nhất là $d$. Nhưng chúng định nghĩa hai tập con rời nhau của tập mà $\theta$ định nghĩa, nên tổng các bậc của chúng không vượt quá $d$. Điều này không thể xảy ra, vì $d \geq 1$.

Vậy với mỗi $\sigma$, có đúng một trong hai công thức $\sigma$ và $\neg \sigma$ suy ra được từ $\theta$ trong $\mathfrak{M}$. Tập $p$ gồm mọi $\sigma$ với $\mathfrak{M} \models \forall x \, (\theta \to \sigma)$ là một kiểu trong $S_n(A)$. Kiểu này được $\theta$ cô lập và chứa $\psi$.
:::

Bổ đề đúng với mọi tập $A$, có cỡ bất kỳ. Với $A$ đếm được, ta cũng có thể dùng cây của @lem:omty-binary-tree: một công thức không thuộc kiểu cô lập nào thì tách đôi mãi mãi. Lập luận bằng hạng và bậc ngắn hơn, và ta dùng lại cách lập luận này trong Mục 11.7.

## Phép dựng theo từng bước

Bây giờ ta thêm vào $A$ từng phần tử một, mỗi phần tử có kiểu cô lập trên những gì đã có.

::: definition def:mcat-constructed (Mô hình được dựng)
Cho $\mathfrak{M} \models T$ và $A \subseteq M$. Ta nói rằng $\mathfrak{M}$ *được dựng trên* $A$ nếu có một số thứ tự $\delta$ và các phần tử $a_\alpha \in M$ với $\alpha < \delta$ có các tính chất sau. Đặt $A_\alpha = A \cup \{a_\beta : \beta < \alpha\}$ với $\alpha \leq \delta$. Khi đó $M = A_\delta$, và $\operatorname{tp}(a_\alpha / A_\alpha)$ là cô lập với mỗi $\alpha < \delta$.
:::

::: theorem thm:mcat-prime-over (Các mô hình nguyên tố trên các tập)
Cho $T$ là một lý thuyết ω-ổn định trong một ngôn ngữ đếm được, $\mathfrak{M} \models T$ và $A \subseteq M$.

1. Có một cấu trúc con sơ cấp $\mathfrak{M}_1$ của $\mathfrak{M}$ chứa $A$ và được dựng trên $A$.
2. Mỗi mô hình được dựng trên $A$ là một mô hình nguyên tố trên $A$.
3. Cho $\mathfrak{M}_1$ được dựng trên $A$. Khi đó $\operatorname{tp}(b / A)$ là cô lập với mỗi bộ hữu hạn $b$ trong $M_1$.
4. Mỗi mô hình nguyên tố trên $A$ có nhiều nhất $\lvert A \rvert + \aleph_0$ phần tử.
:::

::: proof
1. Ta chọn các phần tử bằng đệ quy theo $\alpha$. Khi đã có $A_\alpha$, lấy $a_\alpha$ là một phần tử bất kỳ của $M \setminus A_\alpha$ có kiểu cô lập trên $A_\alpha$. Nếu không có phần tử nào như vậy, ta dừng và đặt $\delta = \alpha$. Các $a_\alpha$ là các phần tử khác nhau của $M$, nên phép đệ quy phải dừng. Ta chỉ ra rằng $A_\delta$ thỏa mãn tiêu chuẩn Tarski-Vaught trong $\mathfrak{M}$. Cho $\psi(y)$ là một $\mathcal{L}(A_\delta)$-công thức có nghiệm trong $\mathfrak{M}$. Theo @lem:mcat-isolated-dense, nó thuộc một kiểu cô lập $p \in S_1(A_\delta)$. Công thức cô lập $p$ có một nghiệm $c$ trong $\mathfrak{M}$, và $c$ thực hiện $p$. Vậy $\operatorname{tp}(c / A_\delta)$ là cô lập. Vì phép đệ quy đã dừng ở $\delta$, ta có $c \in A_\delta$. Vậy $\psi$ có một nghiệm trong $A_\delta$. Nói riêng, $A_\delta$ không rỗng, chứa các hằng và đóng đối với các hàm của $\mathfrak{M}$: lấy $\psi$ là $y = y$, $y = c_0$ và $y = g(a)$. Vậy $A_\delta$ là miền của một cấu trúc con sơ cấp $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$. Các kiểu trên $A_\alpha$ là như nhau trong cả hai mô hình, nên $\mathfrak{M}_1$ được dựng trên $A$.
2. Cho $\mathfrak{M}$ được dựng trên $A$ bởi $(a_\alpha)_{\alpha < \delta}$, và cho $f \colon A \to N$ là một ánh xạ sơ cấp bộ phận. Ta xây dựng các ánh xạ sơ cấp bộ phận $f_\alpha \colon A_\alpha \to N$ với $\alpha \leq \delta$, sao cho mỗi ánh xạ mở rộng các ánh xạ trước đó, và $f_0 = f$. Tại một số thứ tự giới hạn, ta lấy hợp. Hợp này là sơ cấp bộ phận, vì một công thức chỉ dùng hữu hạn phần tử. Với bước từ $\alpha$ tới $\alpha + 1$, cho $\theta(x, d)$ với $d$ trong $A_\alpha$ là công thức cô lập $\operatorname{tp}(a_\alpha / A_\alpha)$. Câu $\exists x \, \theta(x, d)$ đúng trong $\mathfrak{M}$, nên $\exists x \, \theta(x, f_\alpha(d))$ đúng trong $\mathfrak{N}$. Lấy $f_{\alpha + 1}(a_\alpha)$ là một nghiệm $c$. Bây giờ giả sử $\mathfrak{M} \models \sigma(a_\alpha, e)$ với $e$ trong $A_\alpha$. Khi đó
   $$ \mathfrak{M} \models \forall x \, (\theta(x, d) \to \sigma(x, e)), \quad\text{nên}\quad \mathfrak{N} \models \forall x \, (\theta(x, f_\alpha(d)) \to \sigma(x, f_\alpha(e))) , $$
   và $\mathfrak{N} \models \sigma(c, f_\alpha(e))$. Điều tương tự đúng với $\neg \sigma$. Vậy $f_{\alpha + 1}$ là sơ cấp bộ phận. Ánh xạ $f_\delta$ xác định trên toàn bộ $M$ và là một phép nhúng sơ cấp.
3. Ta chỉ ra bằng quy nạp theo $\alpha$ rằng mỗi bộ hữu hạn trong $A_\alpha$ có kiểu cô lập trên $A$. Với $\alpha = 0$, công thức $y = b$ cô lập $\operatorname{tp}(b / A)$ (đó là một câu đúng, nếu $b$ rỗng). Tại một số thứ tự giới hạn, mỗi bộ hữu hạn nằm trong một $A_\beta$ trước đó. Với bước quy nạp, cho $b$ là một bộ trong $A_\alpha$ chứa các tham số thuộc $A_\alpha \setminus A$ của một công thức cô lập $\operatorname{tp}(a_\alpha / A_\alpha)$. Ta có thể thêm vào $b$ các phần tử tùy ý cho trước của $A_\alpha$. Vậy công thức này là $\theta(x, b)$ với một $\mathcal{L}(A)$-công thức $\theta(x, y)$ nào đó. Theo giả thiết quy nạp, có một $\mathcal{L}(A)$-công thức $\chi(y)$ cô lập $\operatorname{tp}(b / A)$.

   *Công thức $\theta(x, y) \wedge \chi(y)$ cô lập $\operatorname{tp}(a_\alpha, b / A)$.* Cho $\sigma(x, y)$ là một $\mathcal{L}(A)$-công thức với $\mathfrak{M}_1 \models \sigma(a_\alpha, b)$. Vì $\theta(x, b)$ cô lập kiểu của $a_\alpha$, công thức $\forall x \, (\theta(x, y) \to \sigma(x, y))$ đúng với $b$. Vậy nó suy ra được từ $\chi(y)$. Do đó $\sigma$ suy ra được từ $\theta \wedge \chi$.

   *Một phần của một bộ.* Nếu $\rho(u, v)$ cô lập kiểu của $(b', b'')$ trên $A$, thì $\exists v \, \rho(u, v)$ cô lập kiểu của $b'$. Mỗi bộ hữu hạn trong $A_{\alpha + 1}$ là một phần của một bộ $(a_\alpha, b)$ như trên, nếu không kể thứ tự và sự lặp lại của các thành phần.
4. Cho $\mathfrak{M}$ là một mô hình nguyên tố trên $A$. Theo @thm:mstr-downward, có $\mathfrak{N} \preccurlyeq \mathfrak{M}$ với $A \subseteq N$ và $\lvert N \rvert \leq \lvert A \rvert + \aleph_0$. Phép bao hàm $A \to N$ là sơ cấp bộ phận, nên $\mathfrak{M}$ nhúng được vào $\mathfrak{N}$.
:::

@fig:mcat-prime cho thấy phép dựng và sự mở rộng của một ánh xạ.

::: figure fig:mcat-prime {fig=f8-mcat-prime width=0.95}
Phép dựng một mô hình trên $A$ theo từng bước, và sự mở rộng của một ánh xạ $f$ dọc theo các bước. Mỗi phần tử mới $a_\alpha$ có kiểu cô lập trên phần ở bên trái nó, nên có thể tìm được ảnh của nó trong $\mathfrak{N}$. Hình vẽ cho thấy ba bước. Phép dựng có thể tiếp tục qua các số thứ tự giới hạn.
:::

Hàng dưới của hình có thể bỏ sót một phần của $\mathfrak{N}$: ánh xạ là một phép nhúng, và không nhất thiết là toàn ánh. Cũng lưu ý rằng phần 1 tìm mô hình được dựng *bên trong* một mô hình cho trước. Nếu $\mathfrak{M}$ không có cấu trúc con sơ cấp thực sự nào chứa $A$, thì chính $\mathfrak{M}$ được dựng trên $A$. Mục 11.8 dùng điều này.

::: example ex:mcat-acf-prime (Các số độc lập trong một trường)
Cho $K$ là một trường đóng đại số có đặc số $0$, và cho $A = \{t_1, \dots, t_n\} \subseteq K$ là một tập độc lập đại số. Đặt $k = \mathbb{Q}(t_1, \dots, t_n)$, và gọi $k^{\mathrm{alg}}$ là bao đóng đại số của $k$ trong $K$.

*Mỗi bước.* Cho $b \in k^{\mathrm{alg}}$ có đa thức tối tiểu $m(X)$ trên $k$. Sau khi ta nhân đa thức này với một mẫu số chung, đẳng thức $m(b) = 0$ trở thành một công thức $\theta(x)$ có các tham số $t_1, \dots, t_n$. Tập $\{h \in k[X] : h(b) = 0\}$ là iđêan sinh bởi $m$. Theo @prop:mtyp-prime-ideals, một kiểu trên $k$ được xác định bởi một iđêan như vậy, nên $\theta$ cô lập $\operatorname{tp}(b / A)$. Chẳng hạn, $x^2 = t_1$ cô lập kiểu của một căn bậc hai của $t_1$, và hai căn có cùng kiểu.

*Mô hình.* Trường $k^{\mathrm{alg}}$ đóng đại số, nên nó là một cấu trúc con sơ cấp của $K$. Trường này đếm được. Liệt kê các phần tử của nó ở ngoài $A$ thành $a_0, a_1, a_2, \dots$. Mỗi $a_i$ là đại số trên $k$, nên cũng đại số trên trường lớn hơn sinh bởi $A \cup \{a_0, \dots, a_{i-1}\}$. Lập luận ở trên cho thấy kiểu của $a_i$ là cô lập trên tập này. Vậy $k^{\mathrm{alg}}$ được dựng trên $A$, và nó là mô hình nguyên tố trên $A$.

*Những gì không có mặt.* Nếu $s \in K$ siêu việt trên $k$, thì $s$ không thuộc tập hữu hạn nào định nghĩa được trên $A$ (@thm:acfm-closure). Vậy mỗi công thức trên $A$ đúng với $s$ định nghĩa một tập có phần bù hữu hạn (@cor:acfm-line). Công thức ấy cũng đúng với một số phần tử của $k^{\mathrm{alg}}$, nên không công thức nào cô lập kiểu của $s$.
:::

## Các mô hình bão hòa

Số các kiểu cũng cho ta một cận của cỡ các mô hình bão hòa. Ở các cỡ chính quy không đếm được, luôn có một mô hình bão hòa.

::: theorem thm:mcat-saturated (Các mô hình bão hòa)
Cho $T$ là một lý thuyết ω-ổn định trong một ngôn ngữ đếm được, và cho $\kappa$ là một bản số chính quy không đếm được. Khi đó $T$ có một mô hình bão hòa cỡ $\kappa$.
:::

::: proof
Theo @thm:morr-totally-transcendental, $T$ là $\kappa$-ổn định. Ta xây dựng một xích sơ cấp $(\mathfrak{M}_\alpha)_{\alpha < \kappa}$ gồm các mô hình cỡ $\kappa$. Cho $\mathfrak{M}_0$ là một mô hình bất kỳ có cỡ $\kappa$. Khi đã có $\mathfrak{M}_\alpha$, ta có $\lvert S_1(M_\alpha) \rvert \leq \kappa$. Vậy theo phần 2 của @prop:mtyp-realize, có một mở rộng sơ cấp $\mathfrak{M}_{\alpha + 1}$ cỡ $\kappa$ thực hiện mọi kiểu trong $S_1(M_\alpha)$. Tại một số thứ tự giới hạn, ta lấy hợp. Hợp này có cỡ không vượt quá $\kappa \cdot \kappa = \kappa$.

Gọi $\mathfrak{M}$ là hợp của xích. Đó là một mô hình cỡ $\kappa$ của $T$ (@thm:mstr-elementary-chain). Cho $B \subseteq M$ với $\lvert B \rvert < \kappa$, và cho $p \in S_1(B)$. Mỗi $b \in B$ thuộc một $M_{\alpha(b)}$ nào đó. Vì $\kappa$ chính quy, các số thứ tự $\alpha(b)$ có một cận $\alpha < \kappa$ (@lem:cof-bounded). Vậy $B \subseteq M_\alpha$. Kiểu $p$ mở rộng được thành một kiểu trong $S_1(M_\alpha)$, và kiểu này được thực hiện trong $\mathfrak{M}_{\alpha + 1}$. Vậy $\mathfrak{M}$ là bão hòa.
:::

Nếu $T$ là $\kappa$-phạm trù với một $\kappa$ chính quy không đếm được, thì mô hình duy nhất cỡ $\kappa$ của nó là bão hòa. Chứng minh của định lý Morley dưới đây không cần định lý này. Chứng minh ấy phải xét mọi $\kappa$ không đếm được, kể cả những $\kappa$ không chính quy.

::: check chk:mcat-prime

1. Cho $T$ là lý thuyết các tập vô hạn và cho $A$ là một tập con vô hạn của một mô hình. Mô hình nguyên tố trên $A$ là gì?
2. Để mở rộng các ánh xạ, vì sao kiểu của $a_\alpha$ phải cô lập trên $A_\alpha$, chứ không chỉ trên $A$?
3. Chứng minh của @thm:mcat-saturated dùng ở chỗ nào việc $\kappa$ là chính quy?
:::
