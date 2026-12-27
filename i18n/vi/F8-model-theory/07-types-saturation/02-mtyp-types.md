---
title: "Kiểu"
source: content/F8-model-theory/07-types-saturation/02-mtyp-types.md
source_hash: "95320ba3"
translator: agent
reviewed_by: ""
---

Một kiểu gom lại những gì một cấu trúc nói được về một phần tử có thể tồn tại, với tham số trong một tập cho trước. Mục này định nghĩa các kiểu, chứng minh rằng mỗi kiểu được thực hiện trong một mở rộng sơ cấp, và liệt kê mọi kiểu trong ba ví dụ xuyên suốt chương.

## Kiểu bộ phận và kiểu đầy đủ

::: definition def:mtyp-type (Các kiểu)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc, cho $A \subseteq M$, cho $n \geq 1$, và đặt $x = (x_1, \dots, x_n)$.

1. Một **kiểu bộ phận** trên $A$ theo $x$ là một tập $p(x)$ gồm các $\mathcal{L}(A)$-công thức có các biến tự do nằm trong số $x_1, \dots, x_n$, sao cho mỗi tập con hữu hạn của $p$ đều có nghiệm trong $\mathfrak{M}$.
2. Một kiểu bộ phận $p$ là một **kiểu đầy đủ** nếu $\varphi \in p$ hoặc $\neg \varphi \in p$ với mỗi $\mathcal{L}(A)$-công thức $\varphi(x)$. Tập các kiểu đầy đủ trên $A$ theo $x$ là $S_n^{\mathfrak{M}}(A)$, hoặc viết là $S_n(A)$ khi $\mathfrak{M}$ đã cố định.
3. Một bộ $b \in M^n$ *thực hiện* $p$ nếu $\mathfrak{M} \models \varphi(b)$ với mỗi $\varphi \in p$. Nếu có một bộ trong $M$ thực hiện $p$, thì $p$ là một **kiểu được thực hiện** của $\mathfrak{M}$. Trong trường hợp ngược lại, $\mathfrak{M}$ *bỏ qua* $p$.
4. *Kiểu* của một bộ $b \in M^n$ trên $A$ là $\operatorname{tp}(b/A) = \{\varphi(x) : \varphi \text{ là một } \mathcal{L}(A)\text{-công thức sao cho } \mathfrak{M} \models \varphi(b)\}$. Ta viết $\operatorname{tp}^{\mathfrak{M}}(b/A)$ nếu cần nêu tên cấu trúc, và viết $\operatorname{tp}(b)$ thay cho $\operatorname{tp}(b/\emptyset)$.
:::

Kiểu $\operatorname{tp}(b/A)$ là một kiểu đầy đủ, và $b$ thực hiện kiểu này. Ngược lại, một kiểu đầy đủ $p$ mà $b$ thực hiện thì bằng $\operatorname{tp}(b/A)$: kiểu $p$ chứa mỗi công thức mà $b$ thỏa mãn, vì $p$ chứa công thức ấy hoặc phủ định của công thức ấy. Một kiểu đầy đủ $p$ đóng đối với phép hội, vì $\neg(\varphi \wedge \psi)$ và $\varphi, \psi$ không có nghiệm chung. Nếu $\varphi \in p$ và $\mathfrak{M} \models \forall x \, (\varphi \to \psi)$, thì $\psi \in p$.

Các tập $\Sigma$ và $\Sigma_0$ của Mục 7.1 là các kiểu bộ phận trên $\mathbb{Q}$ trong $(\mathbb{Q}, <)$, và $\mathbb{Q}$ bỏ qua cả hai. Tập $\Pi$ là một kiểu bộ phận trên $\emptyset$ trong trường sắp thứ tự $\mathbb{R}$, và $\mathbb{R}$ bỏ qua kiểu này.

## Các kiểu được thực hiện trong các mở rộng sơ cấp

Định nghĩa đòi hỏi các nghiệm nằm trong chính $\mathfrak{M}$. Kết quả sau chỉ ra rằng điều kiện này tương đương với việc $p$ phi mâu thuẫn với lý thuyết của $\mathfrak{M}_A$, và rằng toàn bộ kiểu có một nghiệm trong một mở rộng sơ cấp.

::: proposition prop:mtyp-realize (Thực hiện các kiểu)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc, $A \subseteq M$, và $p(x)$ là một tập $\mathcal{L}(A)$-công thức theo $x = (x_1, \dots, x_n)$. Cho $d = (d_1, \dots, d_n)$ là các ký hiệu hằng mới.

1. Các khẳng định sau tương đương: (a) $p$ là một kiểu bộ phận trên $A$ trong $\mathfrak{M}$; (b) $\operatorname{Th}(\mathfrak{M}_A) \cup p(d)$ có một mô hình; (c) một mở rộng sơ cấp nào đó của $\mathfrak{M}$ thực hiện $p$.
2. Cho $(p_i)_{i \in I}$ là các kiểu bộ phận trong $\mathfrak{M}$, trong đó $p_i$ là kiểu trên một tập $A_i \subseteq M$. Khi đó có một mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ thực hiện mỗi $p_i$ và thỏa mãn $\lvert N \rvert \leq \lvert M \rvert + \lvert \mathcal{L} \rvert + \lvert I \rvert$.
:::

::: proof
Trước hết ta chứng minh phần 2. Giả sử $p_i$ là kiểu theo các biến $x^i$, một bộ có độ dài $n_i$.

*Bước 1, các ký hiệu mới.* Với mỗi $i \in I$, lấy một bộ $d^i$ gồm $n_i$ ký hiệu hằng mới, sao cho các chỉ số $i$ khác nhau có các ký hiệu khác nhau.

*Bước 2, các câu.* Đặt $\Sigma = \operatorname{Diag}_{\mathrm{el}}(\mathfrak{M}) \cup \bigcup_{i \in I} p_i(d^i)$, một tập câu của $\mathcal{L}(M)$ có thêm các hằng mới.

*Bước 3, một phần hữu hạn.* Một tập hữu hạn $\Sigma' \subseteq \Sigma$ chỉ chứa công thức của $p_i(d^i)$ với hữu hạn $i$, và với mỗi $i$ như vậy chỉ chứa hữu hạn công thức.

*Bước 4, một mô hình của phần hữu hạn.* Với mỗi $i$ như vậy, hữu hạn công thức ấy của $p_i$ có một nghiệm chung $b^i \in M^{n_i}$, vì $p_i$ là một kiểu bộ phận. Trong $\mathfrak{M}_M$, cho $d^i$ giá trị $b^i$, và cho các hằng mới khác giá trị bất kỳ. Cấu trúc này là một mô hình của $\Sigma'$.

Theo tính compact, $\Sigma$ có một mô hình $\mathfrak{N}'$. Đặt $\kappa = \lvert M \rvert + \lvert \mathcal{L} \rvert + \lvert I \rvert$. Ngôn ngữ của $\Sigma$ có $\kappa$ công thức. Nếu $\lvert N' \rvert > \kappa$, thì @thm:mstr-downward cho ta một cấu trúc con sơ cấp của $\mathfrak{N}'$ có cỡ $\kappa$, và cấu trúc con này vẫn là một mô hình của $\Sigma$. Vậy ta có thể giả sử $\lvert N' \rvert \leq \kappa$. Thu hẹp của $\mathfrak{N}'$ về $\mathcal{L}(M)$ là một mô hình của sơ đồ sơ cấp. Theo @prop:mstr-diagram, ta có thể thay thu hẹp ấy bằng một bản sao đẳng cấu $\mathfrak{N}$ thỏa mãn $\mathfrak{M} \preccurlyeq \mathfrak{N}$. Giá trị của $d^i$ thực hiện $p_i$ trong $\mathfrak{N}$.

Bây giờ ta chứng minh phần 1. Phần 2 với một kiểu cho ta (a) $\Rightarrow$ (c). Với (c) $\Rightarrow$ (b), cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$ và giả sử $b$ thực hiện $p$ trong $\mathfrak{N}$. Khi đó $\operatorname{Th}(\mathfrak{N}_A) = \operatorname{Th}(\mathfrak{M}_A)$, nên $\mathfrak{N}_A$ với giá trị $b$ của $d$ là một mô hình của $\operatorname{Th}(\mathfrak{M}_A) \cup p(d)$. Với (b) $\Rightarrow$ (a), cho $\varphi_1, \dots, \varphi_k \in p$ và gọi $\sigma$ là $\mathcal{L}(A)$-câu $\exists x \, (\varphi_1 \wedge \dots \wedge \varphi_k)$. Một mô hình của $\operatorname{Th}(\mathfrak{M}_A) \cup p(d)$ thỏa mãn $\sigma$, với nhân chứng $d$. Vậy $\neg \sigma \notin \operatorname{Th}(\mathfrak{M}_A)$, do đó $\sigma \in \operatorname{Th}(\mathfrak{M}_A)$. Vậy các công thức ấy có một nghiệm chung trong $\mathfrak{M}$.
:::

Mỗi kiểu bộ phận là tập con của một kiểu đầy đủ: giả sử $b$ thực hiện kiểu ấy trong một $\mathfrak{N} \succcurlyeq \mathfrak{M}$ nào đó, và lấy $\operatorname{tp}^{\mathfrak{N}}(b/A)$. Nhận xét sau chỉ ra rằng đây là một kiểu đầy đủ theo nghĩa của $\mathfrak{M}$.

::: remark rem:mtyp-extension-types (Các kiểu không đổi trong một mở rộng sơ cấp)
Cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$ và $A \subseteq M$. Khi đó $\operatorname{Th}(\mathfrak{M}_A) = \operatorname{Th}(\mathfrak{N}_A)$. Theo phần 1(b) của @prop:mtyp-realize, hai cấu trúc có cùng các kiểu bộ phận trên $A$, nên $S_n^{\mathfrak{M}}(A) = S_n^{\mathfrak{N}}(A)$. Với $b \in M^n$, ta cũng có $\operatorname{tp}^{\mathfrak{M}}(b/A) = \operatorname{tp}^{\mathfrak{N}}(b/A)$. Một kiểu trên $A$ chỉ phụ thuộc vào $\mathfrak{M}$ thông qua $\operatorname{Th}(\mathfrak{M}_A)$.
:::

Với một $\mathcal{L}$-lý thuyết $T$, gọi $S_n(T)$ là tập các kiểu $\operatorname{tp}^{\mathfrak{M}}(b)$ với $\mathfrak{M} \models T$ và $b \in M^n$. Nếu $T$ đầy đủ, thì $S_n(T) = S_n^{\mathfrak{M}}(\emptyset)$ với mỗi mô hình $\mathfrak{M}$ của $T$, theo phần 1 của @prop:mtyp-realize, vì mọi mô hình của $T$ đều có lý thuyết là $\operatorname{Th}(\mathfrak{M})$.

## Kiểu bằng nhau và tự đẳng cấu

Không công thức nào trên $A$ phân biệt được hai bộ có cùng kiểu trên $A$. Kết quả sau chỉ ra rằng một tự đẳng cấu của một mở rộng sơ cấp có thể đưa bộ này tới bộ kia. Chứng minh xây dựng mở rộng ấy bằng một xích, một phương pháp mà Mục 7.6 và 7.7 dùng lại.

::: proposition prop:mtyp-same-type (Kiểu bằng nhau)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc, $A \subseteq M$, và $a, b \in M^n$. Các khẳng định sau tương đương.

1. Ta có $\operatorname{tp}(a/A) = \operatorname{tp}(b/A)$.
2. Có một ánh xạ sơ cấp bộ phận $f$ từ $\mathfrak{M}$ tới $\mathfrak{M}$ có miền xác định $A \cup \{a_1, \dots, a_n\}$, với $f(c) = c$ khi $c \in A$ và $f(a_i) = b_i$ với mỗi $i$.
3. Có một mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ và một tự đẳng cấu $\sigma$ của $\mathfrak{N}$ thỏa mãn $\sigma(c) = c$ với mọi $c \in A$ và $\sigma(a) = b$.
:::

::: proof
*Từ 1 suy ra 2.* Nếu $a_i = a_j$, thì $x_i = x_j$ thuộc $\operatorname{tp}(a/A)$, nên $b_i = b_j$. Nếu $a_i = c \in A$, thì $x_i = c$ thuộc kiểu ấy, nên $b_i = c$. Vậy $f$ được xác định tốt. Cho $\varphi$ là một $\mathcal{L}$-công thức và $e$ là một bộ trong $A \cup \{a_1, \dots, a_n\}$. Viết $\varphi(e)$ thành $\psi(a, c)$ với $c$ trong $A$. Khi đó $\mathfrak{M} \models \psi(a, c)$ khi và chỉ khi $\psi(x, c) \in \operatorname{tp}(a/A) = \operatorname{tp}(b/A)$, và điều kiện cuối đúng khi và chỉ khi $\mathfrak{M} \models \psi(b, c)$, mà $\psi(b, c)$ chính là $\varphi(f(e))$.

*Từ 2 suy ra 3.* Ta xây dựng một xích sơ cấp $\mathfrak{M} = \mathfrak{N}_0 \preccurlyeq \mathfrak{N}_1 \preccurlyeq \cdots$ và các ánh xạ sơ cấp bộ phận $f = f_0 \subseteq f_1 \subseteq \cdots$. Gọi $\mathfrak{N}$ là hợp của xích này. Theo @thm:mstr-elementary-chain, ta có $\mathfrak{N}_m \preccurlyeq \mathfrak{N}$ với mỗi $m$. Vậy một ánh xạ giữa các tập con của $N_m$ là sơ cấp bộ phận từ $\mathfrak{N}_m$ tới $\mathfrak{N}_m$ khi và chỉ khi ánh xạ ấy là sơ cấp bộ phận từ $\mathfrak{N}$ tới $\mathfrak{N}$. Trong cách xây dựng, ta luôn giữ miền xác định và tập giá trị của $f_m$ ở trong $N_m$.

Cho $m$ chẵn. Theo @thm:mstr-extend-map, áp dụng cho $f_m$ từ $\mathfrak{N}_m$ tới $\mathfrak{N}_m$, có một cấu trúc $\mathfrak{N}_{m+1} \succcurlyeq \mathfrak{N}_m$ và một phép nhúng sơ cấp $g \colon \mathfrak{N}_m \to \mathfrak{N}_{m+1}$ mở rộng ánh xạ $f_m$. Đặt $f_{m+1} = g$. Miền xác định của ánh xạ này là toàn bộ $N_m$. Với $m$ lẻ, ta làm tương tự với $f_m^{-1}$ thay cho $f_m$, và lấy $f_{m+1}$ là ánh xạ ngược của phép nhúng tìm được; tập giá trị của $f_{m+1}$ là toàn bộ $N_m$.

Đặt $\sigma = \bigcup_m f_m$. Đây là một ánh xạ, vì các $f_m$ tạo thành một xích. Miền xác định của $\sigma$ chứa mỗi $N_m$ với $m$ chẵn, và tập giá trị của $\sigma$ chứa mỗi $N_m$ với $m$ lẻ. Vậy $\sigma$ ánh xạ $N$ lên toàn bộ $N$. Mỗi bộ hữu hạn trong $N$ nằm trong miền xác định của một $f_m$, nên $\sigma$ là sơ cấp bộ phận. Một ánh xạ sơ cấp bộ phận từ $N$ lên toàn bộ $N$ là một tự đẳng cấu. Tự đẳng cấu này mở rộng ánh xạ $f$.

*Từ 3 suy ra 1.* Một tự đẳng cấu giữ nguyên chân trị của các công thức. Vậy $\mathfrak{N} \models \psi(a, c)$ khi và chỉ khi $\mathfrak{N} \models \psi(b, c)$, với $c$ trong $A$. Do đó $\operatorname{tp}^{\mathfrak{N}}(a/A) = \operatorname{tp}^{\mathfrak{N}}(b/A)$, và theo @rem:mtyp-extension-types, đẳng thức này cũng đúng trong $\mathfrak{M}$.
:::

Trong trường $\mathbb{C}$, các số $\sqrt{2}$ và $-\sqrt{2}$ có cùng kiểu trên $\emptyset$, theo @prop:mtyp-prime-ideals ở dưới. Vậy có một tự đẳng cấu của một mở rộng sơ cấp của $\mathbb{C}$ đưa $\sqrt{2}$ tới $-\sqrt{2}$.

## Tập vô hạn và không gian vectơ

::: example ex:mtyp-sets-spaces (Các kiểu trong hai ví dụ xuyên suốt)
*Một tập vô hạn.* Cho $\mathfrak{M} \models T_\infty$ và $A \subseteq M$. Theo @thm:qelm-examples, mỗi công thức trên $A$ theo $x$ tương đương trong $\mathfrak{M}$ với một tổ hợp Boole của các công thức $x = a$ với $a \in A$, của $x = x$, và của các câu trên $A$. Một kiểu đầy đủ chứa $x = a$ với nhiều nhất một $a$. Nếu kiểu ấy chứa $x = a$, thì đó là $\operatorname{tp}(a/A)$. Trong trường hợp còn lại, kiểu ấy chứa $x \neq a$ với mọi $a \in A$, và như vậy mỗi tổ hợp Boole đã được quyết định. Vậy $S_1(A)$ gồm các kiểu của các phần tử của $A$ và một kiểu nữa là $p_A$, kiểu của một phần tử mới. Mỗi phần hữu hạn của $p_A$ đều có nghiệm, vì $M$ vô hạn.

*Một không gian vectơ.* Cho $\mathfrak{M} \models T_K$ và $A \subseteq M$. Một công thức nguyên tử trên $A$ theo $x$ nói rằng $\lambda x + v = 0$, trong đó $\lambda \in K$ và $v$ là một tổ hợp tuyến tính của các phần tử của $A$. Với $\lambda \neq 0$, công thức này nói rằng $x = -\lambda^{-1} v$. Theo @thm:qelm-examples, cùng lập luận ấy cho ta kết quả sau: tập $S_1(A)$ gồm các kiểu của các phần tử của bao tuyến tính $\langle A \rangle$ và một kiểu nữa là $q_A$, kiểu này nói rằng $x \neq v$ với mỗi $v \in \langle A \rangle$. Một phần tử thực hiện $q_A$ là một vectơ nằm ngoài $\langle A \rangle$.
:::

## Lát cắt trong một thứ tự trù mật

Cho $A$ là một tập sắp thứ tự tuyến tính. Một *lát cắt* của $A$ là một cặp tập $(L, U)$ thỏa mãn $L \cup U = A$ và $L \cap U = \emptyset$, sao cho mỗi phần tử của $L$ nằm dưới mỗi phần tử của $U$.

::: proposition prop:mtyp-cuts (Các kiểu trong một thứ tự trù mật là các lát cắt)
Cho $\mathfrak{M}$ là một thứ tự tuyến tính trù mật không có điểm đầu mút và $A \subseteq M$. Với một lát cắt $(L, U)$ của $A$, đặt
$$ \Sigma_{L, U}(x) = \{a < x : a \in L\} \cup \{x < a : a \in U\} . $$
Khi đó $\Sigma_{L, U}$ là tập con của đúng một kiểu đầy đủ $p_{L, U} \in S_1(A)$. Tập $S_1(A)$ gồm các kiểu $\operatorname{tp}(a/A)$ với $a \in A$ và các kiểu $p_{L, U}$ ứng với các lát cắt của $A$, và tất cả các kiểu này khác nhau.
:::

::: proof
*Tập $\Sigma_{L, U}$ là một kiểu bộ phận.* Một phần hữu hạn chỉ nêu tên hữu hạn $a \in L$ và hữu hạn $a' \in U$. Nếu cả hai loại đều xuất hiện, lấy $a$ lớn nhất và $a'$ nhỏ nhất trong số đó. Khi đó $a < a'$, và có một phần tử nằm giữa hai phần tử này, vì $\mathfrak{M}$ là trù mật. Nếu thiếu một loại, ta dùng việc $\mathfrak{M}$ không có điểm đầu mút, còn nếu thiếu cả hai, ta dùng $M \neq \emptyset$.

*Có nhiều nhất một kiểu đầy đủ chứa tập này.* Theo @thm:dfn-dlo-qe, mỗi công thức $\varphi(x)$ trên $A$ tương đương trong $\mathfrak{M}$ với một công thức $\theta(x)$ không có lượng từ trên $A$. Các phần nguyên tử của $\theta$ là các câu trên $A$, các công thức $x = x$ và $x < x$, và các công thức $x = a$, $x < a$ và $a < x$ với $a \in A$. Tập $\Sigma_{L, U}$ cùng với các tiên đề của thứ tự xác định chân trị của mỗi phần này. Chẳng hạn, $x < a$ đúng với $a \in U$ và sai với $a \in L$, còn $x = a$ luôn sai. Vậy hai kiểu đầy đủ bất kỳ chứa $\Sigma_{L, U}$ thì chứa cùng các công thức $\theta$, do đó chứa cùng các công thức $\varphi$.

*Có ít nhất một kiểu như vậy.* Mỗi kiểu bộ phận là tập con của một kiểu đầy đủ, như đã chỉ ra sau @prop:mtyp-realize.

*Không có kiểu nào khác.* Cho $p \in S_1(A)$. Nếu $x = a$ thuộc $p$ với một $a \in A$ nào đó, thì $p = \operatorname{tp}(a/A)$. Trong trường hợp còn lại, đặt $L = \{a \in A : a < x \in p\}$ và $U = \{a \in A : x < a \in p\}$. Với mỗi $a$, đúng một trong các công thức $x = a$, $a < x$ và $x < a$ thuộc $p$, nên $L \cup U = A$ và $L \cap U = \emptyset$. Nếu $a \in L$ và $a' \in U$, thì $a < x < a'$ có nghiệm trong $\mathfrak{M}$, nên $a < a'$. Vậy $(L, U)$ là một lát cắt và $p \supseteq \Sigma_{L, U}$.

*Các kiểu này khác nhau.* Hai lát cắt khác nhau thì khác nhau ở một $a$ nào đó, phần tử này thuộc $L$ của một lát cắt và thuộc $U$ của lát cắt kia. Kiểu $\operatorname{tp}(a/A)$ chứa $x = a$, và không $p_{L, U}$ nào chứa công thức này.
:::

::: example ex:mtyp-dlo-types (Mọi kiểu trên các số hữu tỉ)
Cho $\mathfrak{M} = (\mathbb{Q}, <)$ và $A = \mathbb{Q}$. Ta phân loại các lát cắt $(L, U)$ của $\mathbb{Q}$.

1. Trường hợp $L = \emptyset$ hoặc $L = \mathbb{Q}$. Hai lát cắt này cho ta các kiểu $-\infty$ và $+\infty$, lần lượt là kiểu của một phần tử nằm dưới mọi số hữu tỉ và kiểu của một phần tử nằm trên mọi số hữu tỉ.
2. Tập $L$ có phần tử lớn nhất $q$; khi đó $U$ không có phần tử nhỏ nhất, vì luôn có một số hữu tỉ nằm giữa hai số hữu tỉ. Khi đó $L = \{s : s \leq q\}$, và kiểu $q^+$ đòi hỏi một phần tử nằm trên $q$ và nằm dưới mỗi số hữu tỉ lớn hơn $q$.
3. Tập $U$ có phần tử nhỏ nhất $q$. Ta được kiểu $q^-$ của một phần tử nằm dưới $q$ và nằm trên mỗi số hữu tỉ nhỏ hơn $q$.
4. Các tập $L$ và $U$ không rỗng, $L$ không có phần tử lớn nhất và $U$ không có phần tử nhỏ nhất. Gọi $r$ là cận trên nhỏ nhất của $L$ trong $\mathbb{R}$. Nếu $r$ là số hữu tỉ, thì $r$ sẽ là phần tử lớn nhất của $L$ hoặc là phần tử nhỏ nhất của $U$. Vậy $r$ là số vô tỉ và $L = \{s \in \mathbb{Q} : s < r\}$. Ta được một kiểu ứng với mỗi số vô tỉ $r$.

Tập $\Sigma$ của Mục 7.1 là tập con của kiểu thuộc trường hợp 4 với $r = \sqrt{2}$. Tập $\Sigma_0$ là $\Sigma_{L, U}$ của lát cắt thuộc trường hợp 2 với $q = 0$, nên là tập con của kiểu $0^+$. Các kiểu được thực hiện trong $\mathbb{R}$ là đúng các kiểu của trường hợp 4 và các kiểu $\operatorname{tp}(q/\mathbb{Q})$.
:::

@fig:mtyp-cuts cho thấy bốn loại lát cắt.

::: figure fig:mtyp-cuts {fig=f8-mtyp-cuts width=0.9}
Các loại kiểu trên $\mathbb{Q}$ không được thực hiện trong một thứ tự trù mật, vẽ dưới dạng các lát cắt của đường thẳng hữu tỉ. Chấm đặc là một phần tử thuộc tập dưới $L$, chấm rỗng là một phần tử thuộc tập trên $U$. Hình vẽ bỏ qua các kiểu được thực hiện và chỉ cho thấy vài điểm hữu tỉ.
:::

## Iđêan nguyên tố trong một trường đóng đại số

Trong một trường đóng đại số, các kiểu là các iđêan nguyên tố. Một công thức $f(x) = 0$ với $f \in k[x]$ là một phương trình giữa hai hạng thức có các hằng trong $k$. Hai hạng thức có cùng một đa thức cho ta hai công thức tương đương theo các luật của trường, nên ta có thể nói về công thức $f(x) = 0$.

::: proposition prop:mtyp-prime-ideals (Các kiểu trong một trường đóng đại số)
Cho $\mathfrak{M}$ là một trường đóng đại số, $k$ là một trường con của $\mathfrak{M}$, $n \geq 1$ và $x = (x_1, \dots, x_n)$. Với $p \in S_n(k)$, đặt
$$ I_p = \{f \in k[x] : (f(x) = 0) \in p\} . $$
Khi đó $p \mapsto I_p$ là một song ánh từ $S_n(k)$ lên tập các iđêan nguyên tố của $k[x]$.
:::

::: proof
*Tập $I_p$ là một iđêan nguyên tố.* Theo @prop:mtyp-realize, có một bộ $b$ trong một mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ thực hiện $p$. Khi đó $I_p$ là hạt nhân của đồng cấu $k[x] \to N$, $f \mapsto f(b)$. Ảnh của đồng cấu này là một vành con của một trường, nên là một miền nguyên, và $I_p$ là nguyên tố theo @thm:rquo-prime-maximal.

*Ánh xạ là đơn ánh.* Theo @thm:acfm-elimination, mỗi công thức $\varphi(x)$ trên $k$ tương đương trong $\mathfrak{M}$ với một công thức $\theta(x)$ không có lượng từ trên $k$. Một công thức nguyên tử $t_1 = t_2$ chính là $f(x) = 0$ với $f = t_1 - t_2$. Vậy $\theta$ là một tổ hợp Boole của các công thức $f(x) = 0$, và $I_p$ quyết định những công thức nào trong số đó thuộc $p$. Vậy từ $I_p = I_q$ suy ra $p = q$.

*Ánh xạ là toàn ánh.* Cho $P$ là một iđêan nguyên tố của $k[x]$. Vành $D = k[x]/P$ là một miền nguyên (@thm:rquo-prime-maximal). Gọi $F$ là trường các thương của $D$ (@thm:idom-fraction-field) và $\mathfrak{N}$ là một bao đóng đại số của $F$ (@thm:aclo-existence). Ánh xạ $c \mapsto c + P$ nhúng $k$ vào $\mathfrak{N}$, vì $P$ không chứa hằng số nào ngoài $0$. Ta đồng nhất $k$ với ảnh của $k$. Đặt $b = (x_1 + P, \dots, x_n + P)$. Khi đó $f(b) = f + P$ với $f \in k[x]$, nên $f(b) = 0$ khi và chỉ khi $f \in P$. Các trường $\mathfrak{M}$ và $\mathfrak{N}$ đóng đại số và có cùng đặc số với $k$, và $k$ là một vành con chung. Lý thuyết $\operatorname{ACF}_p$ của đặc số ấy có tính chất khử lượng từ (@cor:acfm-complete). Vậy theo @prop:qelm-elementary, các câu trên $k$ đúng trong $\mathfrak{M}$ cũng là các câu trên $k$ đúng trong $\mathfrak{N}$. Do đó $q = \operatorname{tp}^{\mathfrak{N}}(b/k)$ phi mâu thuẫn với $\operatorname{Th}(\mathfrak{M}_k)$, và $q \in S_n^{\mathfrak{M}}(k)$ theo @prop:mtyp-realize. Iđêan của kiểu này là $I_q = P$.
:::

Nếu $A \subseteq M$ sinh ra trường con $k$, thì mỗi phần tử của $k$ định nghĩa được trên $A$. Vậy một kiểu trên $A$ mở rộng được theo đúng một cách thành một kiểu trên $k$, và mệnh đề cũng mô tả $S_n(A)$.

::: example ex:mtyp-acf-types (Các kiểu của một phần tử trên một trường)
*Trên một trường đóng đại số.* Cho $\mathfrak{M} = K$ và $k = K$. Theo @cor:ufd-polynomial-field, các iđêan nguyên tố của $K[x]$ là $(0)$ và các iđêan $(f)$ với $f$ bất khả quy. Trên một trường đóng đại số, các đa thức bất khả quy có bậc $1$. Vậy các iđêan nguyên tố là $(0)$ và các iđêan $(x - a)$ với $a \in K$. Iđêan $(x - a)$ ứng với $\operatorname{tp}(a/K)$. Iđêan $(0)$ ứng với một kiểu nữa là $p_{\mathrm{gen}}$, *kiểu tổng quát* (generic type), kiểu này nói rằng $f(x) \neq 0$ với mỗi $f \in K[x]$ khác không. Đó là kiểu của một phần tử siêu việt trên $K$. Vậy $S_1(K)$ là $K$ cùng với một điểm nữa.

*Trên các số hữu tỉ.* Cho $\mathfrak{M} = \mathbb{C}$ và $k = \mathbb{Q}$. Các kiểu trong $S_1(\mathbb{Q})$ là kiểu tổng quát và một kiểu ứng với mỗi $f \in \mathbb{Q}[x]$ monic bất khả quy. Kiểu ứng với $f$ là kiểu của mỗi nghiệm của $f$. Vậy $\operatorname{tp}(\sqrt{2}/\mathbb{Q}) = \operatorname{tp}(-\sqrt{2}/\mathbb{Q})$, và $\operatorname{tp}(i/\mathbb{Q}) = \operatorname{tp}(-i/\mathbb{Q})$. Tập $S_1(\mathbb{Q})$ đếm được.
:::

::: example ex:mtyp-plane (Các kiểu của hai phần tử trên các số đại số)
Cho $K = \overline{\mathbb{Q}}$ và $n = 2$, với các biến $x$ và $y$. Cho $p \in S_2(K)$ và giả sử $(b_1, b_2)$ thực hiện $p$ trong một mở rộng sơ cấp $\mathfrak{N}$. Bậc siêu việt $d$ của $K(b_1, b_2)$ trên $K$ là $0$, $1$ hoặc $2$ (@thm:aclo-degree-invariant).

1. *Một điểm*, $d = 0$. Một phần tử của $N$ đại số trên $K$ thì nằm trong $K$, vì đa thức tối tiểu của phần tử ấy trên $K$ có bậc $1$. Vậy $(b_1, b_2) \in K^2$, kiểu $p$ được thực hiện, và $I_p = (x - b_1, y - b_2)$.
2. *Một điểm tổng quát của một đường cong*, $d = 1$. Giả sử $b_1$ siêu việt trên $K$; trường hợp kia cũng tương tự. Khi đó $b_2$ có một đa thức tối tiểu trên $K(b_1)$. Viết đa thức này với $x$ thay cho $b_1$, nhân với một mẫu chung và chia cho nội dung. Ta được một đa thức nguyên bản $f \in K[x][y]$ thỏa mãn $f(b_1, b_2) = 0$. Nếu $g(b_1, b_2) = 0$, thì $f$ chia hết $g$ trong $K(x)[y]$, nên $f$ cũng chia hết $g$ trong $K[x][y]$, theo @lem:pring-divides-primitive. Vậy $I_p = (f)$, và $f$ bất khả quy vì $I_p$ là nguyên tố.
3. *Một điểm tổng quát của mặt phẳng*, $d = 2$. Khi đó $b_1$ và $b_2$ độc lập đại số trên $K$, và $I_p = (0)$.

Ngược lại, với mỗi $f \in K[x, y]$ bất khả quy, iđêan $(f)$ là nguyên tố, vì $K[x, y]$ là một miền phân tích duy nhất (@cor:pring-z-ufd, @prop:ufd-ufd-irreducible-prime). Vậy mỗi đường cong $f = 0$ với $f$ bất khả quy có đúng một kiểu tổng quát, và mặt phẳng có đúng một kiểu tổng quát. Trong $\mathbb{C}$, một mở rộng sơ cấp của $K$ (@cor:acfm-complete, @prop:qelm-elementary), cặp $(t, t^2)$ thực hiện kiểu tổng quát của đường cong $y = x^2$ với mỗi $t$ siêu việt trên $\mathbb{Q}$, chẳng hạn hằng số Liouville (@ex:aclo-liouville-constant). Một số $t$ như vậy cũng siêu việt trên $K$, vì $K$ đại số trên $\mathbb{Q}$. Hai số phức độc lập đại số trên $K$ thực hiện kiểu tổng quát của mặt phẳng; những cặp số như vậy tồn tại, vì $K(t)$ đếm được, nên chỉ có đếm được số phức đại số trên trường này.
:::

@fig:mtyp-plane cho thấy ba loại kiểu.

::: figure fig:mtyp-plane {fig=f8-mtyp-plane width=0.7}
Ba loại kiểu theo hai biến trên một trường đóng đại số, vẽ trong mặt phẳng thực. Một điểm là một kiểu được thực hiện. Đường cong $y = x^2$ mang một kiểu tổng quát, kiểu của một điểm trên đường cong không thỏa mãn phương trình nào khác. Mặt phẳng mang một kiểu tổng quát, kiểu này không nằm trên đường cong nào. Hình vẽ chỉ cho thấy các điểm thực và bỏ qua các đường cong khác.
:::

::: check chk:mtyp-types

1. Cho $\mathfrak{M}$ là một tập vô hạn và $A = \{a, b\}$ với $a \neq b$. Liệt kê các phần tử của $S_1(A)$.
2. Trong $(\mathbb{Q}, <)$ với $A = \{0, 1\}$, liệt kê các phần tử của $S_1(A)$ dưới dạng các lát cắt.
3. Iđêan nguyên tố nào của $\mathbb{Q}[x]$ ứng với $\operatorname{tp}(\sqrt[3]{2}/\mathbb{Q})$ trong $\mathbb{C}$? Nêu hai số phức khác có cùng kiểu.
:::
