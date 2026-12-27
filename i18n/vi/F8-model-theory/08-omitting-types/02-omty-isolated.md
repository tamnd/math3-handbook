---
title: "Các kiểu cô lập"
source: content/F8-model-theory/08-omitting-types/02-omty-isolated.md
source_hash: "b6fb2444"
translator: agent
reviewed_by: ""
---

Trong Mục 8.1, công thức $x = \bar{5}$ kéo theo toàn bộ kiểu của $5$, và không công thức nào kéo theo tập $\Sigma$. Mục này biến sự khác nhau ấy thành một định nghĩa và chứng minh nửa dễ của câu trả lời: một kiểu thuộc loại thứ nhất được thực hiện trong mỗi mô hình của một lý thuyết đầy đủ.

## Định nghĩa

Trong chương này, $T$ là một tập $\mathcal{L}$-câu có mô hình, và $x = (x_1, \dots, x_n)$ là một bộ biến với $n \geq 1$. Ta không đòi hỏi $T$ là đầy đủ. Chương 7 đã định nghĩa các kiểu trên một tập ở bên trong một cấu trúc. Ở đây ta cần các kiểu của một lý thuyết, và ta viết $d = (d_1, \dots, d_n)$ cho một bộ hằng mới.

::: definition def:omty-isolated (Kiểu cô lập, kiểu bị bỏ qua)
Cho $T$ là một tập $\mathcal{L}$-câu có mô hình.

1. Một *kiểu bộ phận của $T$* theo $x$ là một tập $\Sigma(x)$ gồm các $\mathcal{L}$-công thức có các biến tự do nằm trong số các biến của $x$, sao cho $T \cup \Sigma(d)$ có một mô hình.
2. Một $\mathcal{L}$-công thức $\varphi(x)$ *cô lập* $\Sigma$ trên $T$ nếu $T \cup \{\exists x \, \varphi\}$ có một mô hình và $T \models \forall x \, (\varphi \to \sigma)$ với mỗi $\sigma \in \Sigma$. Kiểu bộ phận $\Sigma$ là một **kiểu cô lập** của $T$ nếu có một công thức cô lập $\Sigma$.
3. Một cấu trúc $\mathfrak{M}$ *thực hiện* $\Sigma$ nếu có một bộ $b \in M^n$ thỏa mãn mỗi công thức của $\Sigma$. Trong trường hợp ngược lại, $\mathfrak{M}$ *bỏ qua* $\Sigma$, và $\Sigma$ là một **kiểu bị bỏ qua** của $\mathfrak{M}$.
:::

Theo tính compact, $\Sigma$ là một kiểu bộ phận của $T$ khi và chỉ khi $T \cup \Sigma_0(d)$ có một mô hình với mỗi tập hữu hạn $\Sigma_0 \subseteq \Sigma$. Theo phần 2 của @lem:mstr-new-constants, điều kiện này nói rằng $T \cup \{\exists x \, \bigwedge \Sigma_0\}$ có một mô hình với mỗi tập hữu hạn $\Sigma_0$. Một công thức cô lập $\Sigma$ không nhất thiết thuộc $\Sigma$. Chẳng hạn, $x = \bar{5}$ cô lập $\{\bar{4} < x, x < \bar{6}\}$ trên số học đúng. Một công thức cô lập $\Sigma$ cũng cô lập mỗi tập con của $\Sigma$.

Nếu $T$ đầy đủ và $\mathfrak{M} \models T$, thì một kiểu bộ phận của $T$ cũng chính là một kiểu bộ phận trên $\emptyset$ trong $\mathfrak{M}$, như @def:mtyp-type định nghĩa. Thật vậy, cả hai khái niệm đều nói rằng mỗi phần hữu hạn có một nghiệm trong một mô hình nào đó của $T$, và một câu $\exists x \, \bigwedge \Sigma_0$ đúng trong một mô hình của một lý thuyết đầy đủ thì đúng trong mọi mô hình.

Các kiểu có tham số cũng nằm trong khuôn khổ này. Cho $\mathfrak{M}$ là một cấu trúc và $A \subseteq M$. Một kiểu trên $A$ trong $\mathfrak{M}$ là một kiểu bộ phận của lý thuyết đầy đủ $\operatorname{Th}(\mathfrak{M}_A)$ trong ngôn ngữ $\mathcal{L}(A)$. Ta nói rằng một công thức $\varphi(x, a)$ với $a$ trong $A$ *cô lập* kiểu ấy trên $A$ nếu công thức này cô lập kiểu ấy trên $\operatorname{Th}(\mathfrak{M}_A)$. Điều kiện này có nghĩa là $\varphi(x, a)$ có một nghiệm trong $\mathfrak{M}$ và $\mathfrak{M} \models \forall x \, (\varphi(x, a) \to \sigma)$ với mỗi $\sigma$ thuộc kiểu ấy.

## Sự phù hợp với tôpô

Chương 7 gọi một kiểu đầy đủ $p \in S_n(T)$ là cô lập nếu $\{p\}$ là mở trong không gian kiểu, và chỉ ra rằng điều kiện này có nghĩa là $\{p\} = [\varphi]$ với một công thức $\varphi$ nào đó. Hai nghĩa này trùng nhau.

::: proposition prop:omty-isolated-point (Kiểu cô lập là điểm cô lập)
Cho $T$ là một tập $\mathcal{L}$-câu có mô hình, cho $p \in S_n(T)$, và cho $\varphi(x)$ là một $\mathcal{L}$-công thức. Khi đó $\varphi$ cô lập $p$ trên $T$ khi và chỉ khi $\{p\} = [\varphi]$.
:::

::: proof
Giả sử $\varphi$ cô lập $p$. Một mô hình $\mathfrak{M}$ nào đó của $T$ có một nghiệm $b$ của $\varphi$, và $\operatorname{tp}^{\mathfrak{M}}(b) \in [\varphi]$. Cho $q \in [\varphi]$, và giả sử $c$ thực hiện $q$ trong một mô hình $\mathfrak{K}$ của $T$. Khi đó $\mathfrak{K} \models \varphi(c)$, nên $c$ thỏa mãn mỗi công thức của $p$, và $p \subseteq q$. Cả hai kiểu đều đầy đủ, nên một công thức không thuộc $p$ có phủ định thuộc $p \subseteq q$, và do đó công thức ấy không thuộc $q$. Vậy $p = q$, và $[\varphi] = \{p\}$.

Ngược lại, giả sử $\{p\} = [\varphi]$. Khi đó $[\varphi]$ khác rỗng, nên $T \cup \{\exists x \, \varphi\}$ có một mô hình. Cho $\psi \in p$, và giả sử $T \not\models \forall x \, (\varphi \to \psi)$. Khi đó một mô hình nào đó của $T$ có một nghiệm $c$ của $\varphi \wedge \neg \psi$. Kiểu của $c$ thuộc $[\varphi]$ và không chứa $\psi$, nên khác $p$. Kết quả này mâu thuẫn với $[\varphi] = \{p\}$.
:::

Vậy một kiểu đầy đủ là cô lập theo nghĩa của @def:omty-isolated khi và chỉ khi kiểu ấy là một điểm cô lập của không gian $S_n(T)$. Một công thức $\varphi$ cô lập một kiểu đầy đủ $p$ thì thuộc $p$, vì $[\varphi] = \{p\}$.

## Các kiểu cô lập được thực hiện

::: proposition prop:omty-isolated-realized (Các kiểu cô lập được thực hiện)
Cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ, và cho $\Sigma(x)$ là một kiểu bộ phận của $T$ cô lập trên $T$. Khi đó mỗi mô hình của $T$ thực hiện $\Sigma$.
:::

::: proof
Giả sử $\varphi$ cô lập $\Sigma$ trên $T$, và cho $\mathfrak{M} \models T$. Vì $T \cup \{\exists x \, \varphi\}$ có một mô hình và $T$ đầy đủ, ta có $\exists x \, \varphi \in T$. Vậy trong $\mathfrak{M}$ có một bộ $b$ thỏa mãn $\mathfrak{M} \models \varphi(b)$. Với mỗi $\sigma \in \Sigma$, ta có $T \models \forall x \, (\varphi \to \sigma)$, nên $\mathfrak{M} \models \sigma(b)$. Vậy $b$ thực hiện $\Sigma$.
:::

::: pitfall pit:omty-complete (Cần có tính đầy đủ)
Mệnh đề trên sai với các lý thuyết không đầy đủ. Cho $\mathcal{L} = \{P\}$ với một ký hiệu quan hệ một ngôi $P$, cho $T = \emptyset$ và $\Sigma(x) = \{P(x)\}$. Công thức $P(x)$ cô lập $\Sigma$, vì $T \cup \{\exists x \, P(x)\}$ có một mô hình. Cấu trúc có một phần tử và có $P$ rỗng là một mô hình của $T$ bỏ qua $\Sigma$.
:::

Khi $n = 1$, một kiểu trên một tập $A$ chứa công thức $x_1 = a$ với một $a \in A$ thì được công thức ấy cô lập. Trong một trường đóng đại số, mọi $1$-kiểu trên trường ấy đều cô lập theo cách này, trừ kiểu tổng quát, theo @prop:mtyp-prime-ideals. Ví dụ sau tìm một kiểu mà không công thức nào cô lập.

::: example ex:omty-successor (Các kiểu cô lập của các số nguyên với hàm kế tiếp)
Đặt $\mathfrak{Z} = (\mathbb{Z}, S)$ với $S(k) = k + 1$, và viết $S^k(x)$ cho hạng thức $S(S(\cdots S(x)))$ có $k$ ký hiệu $S$. Theo @exr:mtyp-successor, $S_1(\{0\})$ gồm các kiểu $\operatorname{tp}(k/\{0\})$ với $k \in \mathbb{Z}$, đôi một khác nhau, và một kiểu nữa là $p_\infty$. Kiểu $p_\infty$ chứa $x \neq S^k(0)$ và $S^k(x) \neq 0$ với mọi $k \geq 0$.

*Mỗi kiểu $\operatorname{tp}(k/\{0\})$ là cô lập.* Với $k \geq 0$, công thức $x = S^k(0)$ có nghiệm duy nhất $k$ trong $\mathbb{Z}$, nên cô lập kiểu của $k$. Với $k < 0$, công thức $S^{-k}(x) = 0$ cũng làm được như vậy.

*Kiểu $p_\infty$ không cô lập.* Cho $\varphi(x, 0) \in p_\infty$, và gọi $D \subseteq \mathbb{Z}$ là tập mà công thức này định nghĩa. Giả sử $D$ hữu hạn, nên $D \subseteq \{-m, \dots, m\}$ với một $m$ nào đó. Khi đó $\mathfrak{Z}_{\{0\}}$ thỏa mãn
$$ \forall x \, \Big( \varphi(x, 0) \to \bigvee_{k=0}^{m} x = S^k(0) \vee \bigvee_{k=1}^{m} S^k(x) = 0 \Big) , $$
nên công thức tuyển này thuộc $p_\infty$. Một kiểu đầy đủ chứa một công thức tuyển thì chứa một trong các thành phần của công thức ấy, mà $p_\infty$ không chứa thành phần nào trong số đó. Vậy $D$ vô hạn. Với $k \in D$, kiểu $\operatorname{tp}(k/\{0\})$ thuộc $[\varphi]$ và khác $p_\infty$. Vậy không tập cơ sở $[\varphi]$ nào bằng $\{p_\infty\}$. Mô hình $\mathbb{Z}$ bỏ qua $p_\infty$, vì mỗi $k \in \mathbb{Z}$ thực hiện kiểu $\operatorname{tp}(k/\{0\})$.
:::

@fig:omty-isolated vẽ không gian $S_1(\{0\})$ của ví dụ này.

::: figure fig:omty-isolated {fig=f8-omty-isolated width=0.85}
Không gian $S_1(\{0\})$ của $(\mathbb{Z}, S)$. Các kiểu của các số nguyên $k$ là các điểm cô lập. Từ cả hai đầu của $\mathbb{Z}$, các điểm ấy tiến dần tới $p_\infty$, kiểu duy nhất không cô lập. Mỗi tập mở cơ sở chứa $p_\infty$ thì chứa kiểu của mọi số nguyên $k$ với $|k|$ đủ lớn.
:::

Mỗi mở rộng sơ cấp thực sự của $\mathfrak{Z}$ thực hiện $p_\infty$. Thật vậy, một phần tử mới $b$ không phải là nghiệm của công thức $x = S^k(0)$ hay $S^k(x) = 0$ nào, vì mỗi công thức ấy có đúng một nghiệm trong $\mathbb{Z}$, và do đó cũng có đúng một nghiệm trong mở rộng. Vậy kiểu của $b$ trên $\{0\}$ là $p_\infty$. Trong Mục 8.3, ta chỉ ra rằng với một ngôn ngữ đếm được, luôn có một mô hình bỏ qua một kiểu không cô lập cho trước.

::: check chk:omty-isolated

1. Trong $(\mathbb{Q}, <)$, những kiểu nào trên $A = \{0\}$ là cô lập?
2. Cho $T$ là một lý thuyết đầy đủ và $\Sigma$ là một kiểu bộ phận của $T$ mà mỗi mô hình của $T$ đều thực hiện. Từ đó có suy ra được rằng $\Sigma$ là cô lập không? Mục 8.3 bổ sung điều gì cho câu trả lời của bạn?
3. Chỉ ra rằng $\{x \neq \bar{n} : n \in \mathbb{N}\}$ không cô lập trên số học đúng.
:::
