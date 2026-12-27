---
title: "Không gian kiểu"
source: content/F8-model-theory/07-types-saturation/03-mtyp-space.md
source_hash: "85071681"
translator: agent
reviewed_by: ""
---

Tập $S_n(A)$ mang một tôpô, và trong tôpô này định lý compact trở thành tính compact của một không gian. Ta nêu vài kiến thức về tôpô mà mục này cần tới.

## Các từ của tôpô

Trên con đường của ta, chưa có tập sách nào trước đây định nghĩa tôpô. Một *tôpô* trên một tập $X$ là một họ các tập con của $X$, gọi là các tập *mở*, sao cho họ ấy chứa $\emptyset$ và $X$, đóng đối với phép lấy hợp của bao nhiêu tập cũng được, và đóng đối với phép lấy giao hữu hạn. Một tập là *đóng* nếu phần bù của tập ấy là mở, và là *vừa mở vừa đóng* (clopen) nếu có cả hai tính chất. Một họ $\mathcal{B}$ gồm các tập con của $X$ là một *cơ sở* nếu họ ấy chứa $X$ và đóng đối với phép lấy giao hữu hạn. Khi đó các tập là hợp của những thành viên của $\mathcal{B}$ tạo thành một tôpô, gọi là tôpô *sinh bởi* $\mathcal{B}$.

Không gian $X$ là *compact* nếu mỗi phủ của $X$ bằng các tập mở đều có một phủ con hữu hạn. Nếu $\mathcal{B}$ là một cơ sở, thì chỉ cần kiểm tra các phủ bằng những thành viên của $\mathcal{B}$. Thật vậy, một phủ bằng các tập mở cho ta một phủ bằng các tập cơ sở, mỗi tập là tập con của một trong những tập mở ấy, và một phủ con hữu hạn của phủ thứ hai cho ta một phủ con hữu hạn của phủ thứ nhất. Một tập con đóng $C$ của một không gian compact là compact: thêm $X \setminus C$ vào một phủ mở của $C$. Không gian là *Hausdorff* nếu hai điểm khác nhau bất kỳ nằm trong hai tập mở rời nhau. Không gian là *hoàn toàn không liên thông* nếu với hai điểm khác nhau bất kỳ $p, q$, có một tập vừa mở vừa đóng chứa $p$ mà không chứa $q$. Một điểm $p$ là *cô lập* nếu $\{p\}$ là mở.

## Tôpô trên các kiểu

::: definition def:mtyp-space (Không gian kiểu)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc, $A \subseteq M$ và $n \geq 1$. Với một $\mathcal{L}(A)$-công thức $\varphi(x)$ theo $x = (x_1, \dots, x_n)$, đặt
$$ [\varphi] = \{p \in S_n(A) : \varphi \in p\} . $$
**Không gian kiểu** $S_n(A)$ là tập $S_n(A)$ với tôpô sinh bởi các tập $[\varphi]$.
:::

Các tập $[\varphi]$ tạo thành một cơ sở, theo phần 1 của định lý tiếp theo. Với một lý thuyết $T$, không gian $S_n(T)$ có cơ sở gồm các tập $\{p \in S_n(T) : \varphi \in p\}$, trong đó $\varphi$ là một $\mathcal{L}$-công thức, và ta cũng viết $[\varphi]$ cho các tập này. Khi $T$ đầy đủ, đó là không gian $S_n^{\mathfrak{M}}(\emptyset)$ với mỗi mô hình $\mathfrak{M}$.

::: theorem thm:mtyp-space (Không gian kiểu là compact)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc, $A \subseteq M$ và $n \geq 1$.

1. Ta có $[\varphi \wedge \psi] = [\varphi] \cap [\psi]$, $[\varphi \vee \psi] = [\varphi] \cup [\psi]$, $[\neg \varphi] = S_n(A) \setminus [\varphi]$, và $[x_1 = x_1] = S_n(A)$. Hơn nữa, $[\varphi] = [\psi]$ khi và chỉ khi $\mathfrak{M}_A \models \forall x \, (\varphi \leftrightarrow \psi)$.
2. Không gian $S_n(A)$ là compact, Hausdorff và hoàn toàn không liên thông.
3. Các tập con vừa mở vừa đóng của $S_n(A)$ là đúng các tập $[\varphi]$.
4. Các tập con đóng của $S_n(A)$ là đúng tập rỗng và các tập $[\Sigma] = \{p \in S_n(A) : \Sigma \subseteq p\}$, trong đó $\Sigma$ là một kiểu bộ phận trên $A$ theo $x$.
:::

::: proof
1. Một kiểu đầy đủ $p$ chứa $\varphi$ hoặc $\neg \varphi$. Kiểu này không chứa cả hai, vì hai công thức ấy không có nghiệm chung. Từ đó ta có quy tắc cho $\neg$, và cũng vì lý do này, $[x_1 = x_1]$ là toàn bộ không gian. Như đã chỉ ra sau @def:mtyp-type, $p$ chứa $\varphi \wedge \psi$ khi và chỉ khi $p$ chứa cả hai công thức. Vì $\varphi \vee \psi$ tương đương với $\neg(\neg \varphi \wedge \neg \psi)$, ta suy ra quy tắc cho $\vee$. Nếu $\mathfrak{M}_A \models \forall x \, (\varphi \leftrightarrow \psi)$, thì một kiểu đầy đủ chứa $\varphi$ khi và chỉ khi kiểu ấy chứa $\psi$. Trong trường hợp ngược lại, có một $b \in M^n$ thỏa mãn một công thức mà không thỏa mãn công thức kia, và $\operatorname{tp}(b/A)$ thuộc một trong hai tập $[\varphi], [\psi]$ mà không thuộc tập còn lại.

2. *Hausdorff và hoàn toàn không liên thông.* Cho $p \neq q$. Có một $\varphi$ thuộc $p$ mà không thuộc $q$, nên $\neg \varphi \in q$. Theo phần 1, tập $[\varphi]$ là vừa mở vừa đóng, chứa $p$ mà không chứa $q$, còn $[\neg \varphi]$ là một tập mở rời với $[\varphi]$ và chứa $q$.

*Compact.* Chỉ cần xét một phủ $S_n(A) = \bigcup_{i \in I} [\varphi_i]$ bằng các tập cơ sở. Giả sử không họ con hữu hạn nào là một phủ. Đặt $\Sigma = \{\neg \varphi_i : i \in I\}$. Với hữu hạn chỉ số $i_1, \dots, i_k$, có một kiểu $p$ nằm ngoài $[\varphi_{i_1}] \cup \dots \cup [\varphi_{i_k}]$. Kiểu này chứa $\neg \varphi_{i_1}, \dots, \neg \varphi_{i_k}$, và các công thức ấy có một nghiệm chung trong $\mathfrak{M}$ vì $p$ là một kiểu bộ phận. Vậy $\Sigma$ là một kiểu bộ phận. Tập $\Sigma$ là tập con của một kiểu đầy đủ $q$, như đã chỉ ra sau @prop:mtyp-realize. Khi đó $q$ không thuộc $[\varphi_i]$ nào, mâu thuẫn.

3. Mỗi $[\varphi]$ là vừa mở vừa đóng theo phần 1. Cho $C$ là một tập vừa mở vừa đóng. Tập $C$ mở, nên là một hợp của các tập cơ sở. Tập $C$ đóng trong một không gian compact, nên là compact, và hữu hạn tập $[\varphi_1], \dots, [\varphi_k]$ trong số các tập cơ sở ấy phủ $C$. Khi đó $C = [\varphi_1 \vee \dots \vee \varphi_k]$. Nếu $k = 0$, thì $C = \emptyset = [x_1 \neq x_1]$.

4. Với một kiểu bộ phận $\Sigma$, ta có $[\Sigma] = \bigcap_{\sigma \in \Sigma} [\sigma]$, một giao của các tập đóng, nên là một tập đóng. Ngược lại, cho $C$ là một tập đóng và không rỗng. Phần bù của $C$ là mở, tức là một hợp $\bigcup_{i \in I} [\varphi_i]$. Theo phần 1, ta có $C = \bigcap_{i \in I} [\neg \varphi_i] = [\Sigma]$ với $\Sigma = \{\neg \varphi_i : i \in I\}$. Mỗi phần hữu hạn của $\Sigma$ là tập con của một kiểu $p \in C$, nên có một nghiệm chung, và $\Sigma$ là một kiểu bộ phận.
:::

## Các kiểu cô lập

Một kiểu $p \in S_n(A)$ là cô lập khi và chỉ khi $\{p\} = [\varphi]$ với một công thức $\varphi$ nào đó. Thật vậy, nếu $\{p\}$ là mở, thì tập này là một hợp của các tập cơ sở, và một trong các tập cơ sở ấy chứa $p$; khi đó tập cơ sở này bằng $\{p\}$. Ta nói rằng $\varphi$ *cô lập* $p$. Khi đó $\varphi \in p$, và $\mathfrak{M}_A \models \forall x \, (\varphi \to \psi)$ với mỗi $\psi \in p$, vì trong trường hợp ngược lại $\varphi \wedge \neg \psi$ sẽ có một nghiệm, mà kiểu của nghiệm ấy thuộc $[\varphi]$ và khác $p$. Một kiểu trên $A$ chứa $x = a$ với một $a \in A$ nào đó thì được công thức này cô lập. Chương sau nghiên cứu các kiểu cô lập và những mô hình chỉ thực hiện các kiểu ấy.

::: example ex:mtyp-space-examples (Hai không gian kiểu)
*Một trường đóng đại số.* Cho $K$ là một trường đóng đại số. Theo @ex:mtyp-acf-types, không gian $S_1(K)$ gồm các kiểu $\operatorname{tp}(a/K)$ với $a \in K$ và kiểu tổng quát $p_{\mathrm{gen}}$. Theo chứng minh của @prop:mtyp-prime-ideals, mỗi công thức trên $K$ theo $x$ tương đương với một tổ hợp Boole của các công thức $f(x) = 0$ với $f \in K[x]$. Một công thức $f(x) = 0$ như vậy định nghĩa một tập hữu hạn hoặc toàn bộ $K$, nên mỗi công thức $\varphi$ định nghĩa một tập con $D$ của $K$ là hữu hạn hoặc có phần bù hữu hạn. Nếu $D$ hữu hạn, thì $[\varphi]$ là tập hữu hạn gồm các kiểu của các điểm của $D$. Nếu $D$ có phần bù hữu hạn, thì $[\varphi]$ gồm $p_{\mathrm{gen}}$ và các kiểu của các điểm của $D$, vì $p_{\mathrm{gen}}$ không chứa phương trình nào trong số hữu hạn phương trình $x = a$ với $a \notin D$, và do đó chứa $\varphi$. Vậy mỗi kiểu được thực hiện là cô lập, nhờ công thức $x = a$. Kiểu $p_{\mathrm{gen}}$ không cô lập, và các lân cận mở của kiểu này là các tập chứa $p_{\mathrm{gen}}$ và chứa mọi điểm trừ hữu hạn điểm. Trong tôpô học, một không gian như vậy được gọi là compact hóa một điểm của không gian rời rạc $K$.

*Đường thẳng hữu tỉ.* Cho $\mathfrak{M} = (\mathbb{Q}, <)$. Kiểu $0^+$ của @ex:mtyp-dlo-types chứa tập $\Sigma_0$ của Mục 7.1, và theo @prop:mtyp-cuts, đó là kiểu duy nhất chứa tập này. Vậy $\{0^+\} = [\Sigma_0]$ là đóng. Tập này không mở. Cho $\varphi \in 0^+$, và gọi $c$ là bộ hữu hạn gồm các tham số của $\varphi$. Lấy một số hữu tỉ $\varepsilon > 0$ nằm dưới mỗi thành phần dương của $c$, và giả sử $d$ thực hiện $0^+$ trong một mở rộng sơ cấp. Khi đó $d$ và $\varepsilon/2$ nằm trong cùng một lát cắt của tập hữu hạn $c \cup \{0\}$, nên có cùng kiểu trên tập này theo @prop:mtyp-cuts. Do đó $\varphi(\varepsilon/2)$ đúng, và $[\varphi]$ chứa kiểu được thực hiện của $\varepsilon/2$. Vậy $0^+$ không cô lập, và Bài tập 7 đòi hỏi nhiều hơn thế.
:::

@fig:mtyp-space vẽ không gian thứ nhất.

::: figure fig:mtyp-space {fig=f8-mtyp-space width=0.85}
Không gian $S_1(K)$ của một trường đóng đại số $K$. Mỗi phần tử của $K$ cho ta một điểm cô lập, và kiểu tổng quát là điểm duy nhất không cô lập. Một tập mở cơ sở quanh kiểu tổng quát chứa mọi điểm trừ hữu hạn điểm. Hình vẽ chỉ cho thấy vài điểm của $K$.
:::

## Không gian Stone của một đại số Boole

Gọi $B_n(A)$ là tập các $\mathcal{L}(A)$-công thức theo $x$, xét modulo quan hệ tương đương $\mathfrak{M}_A \models \forall x \, (\varphi \leftrightarrow \psi)$. Với các phép toán $\wedge$, $\vee$ và $\neg$, đây là một đại số Boole, gọi là *đại số Lindenbaum* của $\operatorname{Th}(\mathfrak{M}_A)$ theo $n$ biến. Một kiểu đầy đủ $p$ cho ta tập các lớp của các thành viên của $p$. Tập này là một siêu lọc của $B_n(A)$, vì $p$ đóng đối với phép $\wedge$, đóng đối với phép suy ra, và chứa đúng một trong hai công thức $\varphi$ và $\neg \varphi$. Ngược lại, các thành viên của các lớp trong một siêu lọc tạo thành một kiểu đầy đủ. Vậy $S_n(A)$ là tập các siêu lọc của $B_n(A)$, và theo phần 1 của @thm:mtyp-space, ánh xạ $\varphi \mapsto [\varphi]$ là ánh xạ $s$ của biểu diễn Stone (@thm:bool-stone).

Mỗi lọc thực sự $F$ của $B_n(A)$ là tập con của một siêu lọc: các thành viên của các lớp trong $F$ tạo thành một kiểu bộ phận, và một kiểu đầy đủ chứa kiểu bộ phận này cho ta siêu lọc cần tìm. Ở đây tính compact giữ vai trò mà tiên đề chọn giữ đối với các lọc trên một tập (@thm:club-ultrafilter-exists). Theo phần 3 của @thm:mtyp-space, ảnh của $s$ là tập tất cả các tập vừa mở vừa đóng, nên $B_n(A)$ đẳng cấu với đại số các tập con vừa mở vừa đóng của không gian các siêu lọc của $B_n(A)$.

::: check chk:mtyp-space

1. Chỉ ra rằng $[\varphi] \subseteq [\psi]$ khi và chỉ khi $\mathfrak{M}_A \models \forall x \, (\varphi \to \psi)$.
2. Cho $K$ là một trường đóng đại số. Tập $\{p_{\mathrm{gen}}\}$ có phải là một tập con đóng của $S_1(K)$ không? Nêu một kiểu bộ phận $\Sigma$ thỏa mãn $[\Sigma] = \{p_{\mathrm{gen}}\}$.
3. Cho $A$ là một tập hữu hạn và $\mathfrak{M}$ là một tập vô hạn. Chỉ ra rằng mỗi điểm của $S_1(A)$ là cô lập.
:::
